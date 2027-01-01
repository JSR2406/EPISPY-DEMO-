# EpiSPY — fictional epidemic dynamics research reviewer

EpiSPY is a research prototype for examining hypothetical epidemic model dynamics. The active reviewer is a small **offline illustration**, not a clinical system, live health surveillance service, calibrated epidemic forecast, or public-health operational decision tool.

## Current demonstration

- Compare three arbitrary SEIR transmission-rate presets over 7–90 relative days in a closed fictional population of 1,000.
- Exact deterministic compartment trajectories, explicitly named mathematical assumptions, and matching Python/browser fixtures.
- Synthetic data only. Missing, stale or unknown-age scenarios withhold the trajectory. Actual observation timestamp is always absent, and no outbreak probability, clinical risk or recommendation is generated.
- No medical report/symptom/mental-health intake, patient authentication, real location, provider model, weather feed, alerts, appointment or resource assignment. Legacy features and provider startup are disabled.

See [research reviewer safety and evidence](docs/RESEARCH-REVIEWER.md) for the observed legacy issues, tests, and release blockers. Historical research implementations and guides remain in source or Git history for future separately authorized validation; they are not verified functionality.

## Run offline reviewer

Node 24.x, Python 3.12.

```bash
cd frontend
npm ci --include=dev --ignore-scripts --no-audit
npm test
npm audit
npm run build
npm run dev
```

Open the local Vite URL (normally http://127.0.0.1:5173). The React viewer uses locally bundled fictional fixtures; no API or personal data is needed.

Optional separate reviewer-only API:

```bash
python -m venv .venv
# Activate .venv (shell specific), then:
python -m pip install -r requirements-test.txt
python -m pytest reviewer_tests -q
python run_api.py
```

Example fictional request only:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/research/simulate \
  -H 'Content-Type: application/json' \
  -d '{"state":"synthetic","scenario":"baseline","days":30}'
```

Set state to stale, unavailable or unknown_age to verify abstention. No other inputs are accepted. Process liveness is at /api/v1/health and does not imply source or database connectivity. Do not submit medical or identifying information.

Regenerate the browser fixture from the pure Python implementation:

```bash
python scripts/generate_research_fixtures.py
```

The optional local Docker reviewer API is configured without legacy services or data mounts; Docker startup and Streamlit alternative have not been runtime-verified. Do not run historical worker, patient-ingestion, production/deploy or training scripts. The Vercel frontend config prepares a static reviewer build only; deployment has not been performed.

## Evidence

39 backend synthetic contracts and 8 frontend contracts pass; strict TypeScript and Vite production build passed, with no known vulnerabilities reported by the reviewer npm or pip dependency audits at the time checked. These tests do not establish epidemiological prediction quality, clinical efficacy, privacy certification, public-health authority, or production readiness. Real-world deployment requires independent clinical/public-health and privacy/security validation, calibrated evidence, authorized data and operational release gates.

