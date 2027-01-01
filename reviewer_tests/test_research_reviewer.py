"""Synthetic research-only endpoint/model contracts. No real data or services."""
import json
from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.research.simulator import simulation, SCENARIOS, MAX_DAYS

client = TestClient(app)

@pytest.mark.parametrize("name", SCENARIOS)
@pytest.mark.parametrize("days", [1, 7, 30, 90])
def test_conservation_and_determinism(name, days):
    result = simulation(name,days,"synthetic")
    assert result == simulation(name,days,"synthetic")
    assert len(result["trajectory"]) == days+1
    assert result["observed_at"] is None and result["simulated_observed_at"] is None
    assert result["forecast"] is None and result["risk"] is None
    assert result["recommendations"] == []
    assert not result["calibrated"] and not result["clinical_advice"] and not result["operational_use_allowed"]
    previous = None
    for day,row in enumerate(result["trajectory"]):
        assert row["day"] == day
        values = [row[k] for k in ["susceptible","exposed","infectious","recovered"]]
        assert all(0 <= x <= 1000 for x in values)
        assert sum(values) == pytest.approx(1000, abs=1e-5)
        if previous:
            assert row["susceptible"] <= previous["susceptible"]
            assert row["recovered"] >= previous["recovered"]
        previous = row

@pytest.mark.parametrize("state", ["stale","unavailable","unknown_age"])
def test_unusable_evidence_abstains(state):
    response = client.post("/api/v1/research/simulate",json={"state":state,"scenario":"baseline","days":30})
    assert response.status_code == 200
    result = response.json()
    assert result["trajectory"] is None and result["assumptions"] is None
    assert result["observed_at"] is None and result["forecast"] is None and result["risk"] is None
    assert not result["clinical_advice"] and not result["operational_use_allowed"]
    assert bool(result["simulated_observed_at"]) == (state == "stale")
    assert response.headers["cache-control"] == "no-store"

def test_missing_synthetic_preset_abstains():
    r=client.post("/api/v1/research/simulate",json={"state":"synthetic"})
    assert r.status_code==200 and r.json()["data_state"]=="unavailable" and r.json()["trajectory"] is None

@pytest.mark.parametrize("payload",[
    {"state":"synthetic","scenario":"baseline","days":91},
    {"state":"synthetic","scenario":"baseline","days":0},
    {"state":"synthetic","scenario":"baseline","days":True},
    {"state":"synthetic","scenario":"baseline","days":"10"},
    {"state":"synthetic","scenario":"SYNTHETIC_PRIVATE_VALUE"},
    {"state":"live","scenario":"baseline"},
    {"state":"synthetic","scenario":"baseline","patient_id":"SYNTHETIC_PRIVATE_VALUE"},
])
def test_validation_is_bounded_and_does_not_echo(payload):
    r=client.post("/api/v1/research/simulate",json=payload)
    assert r.status_code==422
    assert "SYNTHETIC_PRIVATE_VALUE" not in r.text

def test_content_type_and_body_limits():
    assert client.post("/api/v1/research/simulate",content="bad").status_code == 415
    assert client.post("/api/v1/research/simulate",json={"state":"synthetic","data":"a"*5000}).status_code == 413
    def chunks():
        yield b'{"state":"synthetic","scenario":"baseline","invalid":"'
        yield b'a'*4200
        yield b'"}'
    assert client.post("/api/v1/research/simulate",content=chunks(),headers={"Content-Type":"application/json"}).status_code == 413

@pytest.mark.parametrize("method,path",[
    ("POST","/api/v1/prediction/analyze"),("GET","/api/v1/prediction/risk-assessment"),
    ("POST","/api/v1/prediction/continuous-monitoring"),("POST","/api/v1/health-guardian/predict"),
    ("POST","/api/v1/data/patients"),("POST","/api/v1/data/patients/upload"),
    ("POST","/api/v1/mental-health/crisis-hotline"),("POST","/api/v1/alerts"),
    ("POST","/api/auth/login"),("POST","/api/reports/upload"),("GET","/api/weather"),
    ("POST","/api/v1/policy/recommend"),("POST","/api/v1/marketplace/request"),
])
def test_legacy_endpoints_fail_closed_without_echo(method,path):
    r=client.request(method,path,json={"patient":"SYNTHETIC_PRIVATE_VALUE"},headers={"Authorization":"Bearer pretend"})
    assert r.status_code == 503
    assert r.json()["forecast"] is None and r.json()["risk"] is None and r.json()["sent"] is False
    assert "SYNTHETIC_PRIVATE_VALUE" not in r.text

def test_health_is_process_only_and_no_provider_assertion():
    r=client.get("/api/v1/health").json()
    assert r["scope"]=="process_only"
    assert r["database"]=="not_checked" and r["providers"]=="not_connected"
    assert not r["live_surveillance"] and not r["operational_use_allowed"]

def test_browser_fixture_matches_python_simulator():
    root=Path(__file__).resolve().parents[1]
    fixtures=json.loads((root/"frontend/src/researchFixtures.json").read_text())
    assert fixtures == {name:simulation(name,MAX_DAYS,"synthetic") for name in SCENARIOS}
