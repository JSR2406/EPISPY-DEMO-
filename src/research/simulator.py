"""Pure, deterministic, uncalibrated classroom SEIR illustration.

No clinical inputs, sources, dates, surveillance feeds, forecast probabilities,
contact/notification tools or model/provider calls. Only reviewed fictional seeds.
"""
from typing import Literal

Scenario = Literal["baseline", "lower_rate", "higher_rate"]
DataState = Literal["synthetic", "stale", "unavailable", "unknown_age"]
SCENARIOS = {
    "baseline": {"beta": 0.32, "sigma": 0.20, "gamma": 0.10},
    "lower_rate": {"beta": 0.18, "sigma": 0.20, "gamma": 0.10},
    "higher_rate": {"beta": 0.50, "sigma": 0.20, "gamma": 0.10},
}
POPULATION = 1000
MAX_DAYS = 90


def simulation(scenario: Scenario | None, days: int, state: DataState) -> dict:
    """Relative-day trajectories of fictional compartments; not a forecast."""
    if type(days) is not int or not 1 <= days <= MAX_DAYS:
        raise ValueError("Scenario duration must be a whole number from 1 to 90")
    if state not in ("synthetic", "stale", "unavailable", "unknown_age"):
        raise ValueError("Unknown fixture data state")
    if scenario is not None and scenario not in SCENARIOS:
        raise ValueError("Unknown fictional scenario")
    if state == "synthetic" and scenario is None:
        state = "unavailable"

    response = {
        "schema_version": 1,
        "data_state": state,
        "source_kind": "fictional_preset",
        "source": "EpiSPY classroom scenario (fictional)",
        "observed_at": None,
        "simulated_observed_at": "2000-01-01T00:00:00Z" if state == "stale" else None,
        "calibrated": False,
        "clinical_advice": False,
        "operational_use_allowed": False,
        "forecast": None,
        "risk": None,
        "recommendations": [],
        "scenario": None,
        "days": days,
        "assumptions": None,
        "trajectory": None,
        "notice": "Research illustration only. Not an actual outbreak forecast, clinical advice or public-health decision."
    }
    if state != "synthetic":
        return response
    rates = SCENARIOS[scenario]
    s, e, i, r = 985.0, 10.0, 5.0, 0.0
    trajectory = []
    for day in range(days + 1):
        trajectory.append({"day": day, "susceptible": round(s, 6), "exposed": round(e, 6),
                           "infectious": round(i, 6), "recovered": round(r, 6)})
        new_e = min(s, rates["beta"] * s * i / POPULATION)
        new_i = min(e, rates["sigma"] * e)
        new_r = min(i, rates["gamma"] * i)
        s, e, i, r = s-new_e, e+new_e-new_i, i+new_i-new_r, r+new_r
    response.update(scenario=scenario, trajectory=trajectory,
                    assumptions={"population": POPULATION, "initial": trajectory[0],
                                 **rates, "time_step_days": 1,
                                 "description": "Fixed hypothetical rates, closed uniform-mixing population"})
    return response
