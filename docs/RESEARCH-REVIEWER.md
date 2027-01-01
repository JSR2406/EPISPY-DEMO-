# Research reviewer safety and evidence

## Observed legacy risks (baseline d5bf1864417b5eed65dfff0e37daffd4b952d0cd)

- Original prediction routes return deterministic fallback outbreak probability 0.3, peak day 14 and assumed confidence when models/feeds unavailable; risk endpoint fabricates fallback cases and STABLE trend, monitoring endpoint claims activation without starting a job.
- Legacy SEIR computes an uncalibrated sigmoid of exposed plus infectious share and presents it as outbreak probability. Shared mutable initial infected count can break mass consistency if susceptible count is not recomputed. The historical Streamlit dashboard generated random forecasts and 91% confidence.
- Frontend preview bypasses auth protection and includes medical report upload/symptom intake, synthetic hotspot and environmental risk claims, and canned medical assistant recommendations presented as tailored. Legacy API starts DB/Redis/LLM/cache and logs configuration/raw errors; ingestion and health workflows can accept sensitive data.
- Repository contains tracked runtime app.log, epidemic_data.db and Chroma sqlite artifacts plus committed local node_modules/Windows venv. Their contents were **not opened or inspected**. Removal in this draft is current-source hygiene only; history remains. Owner must assess access/exposure, rotate credentials if appropriate, and arrange any authorized history remediation. No actual personal data or runtime storage was accessed or deleted.

## Active research workflow

The backend exposes process-only health and a typed POST /api/v1/research/simulate accepting an approved fixture data state, preset, whole-day horizon <=90. All patient/clinical/alert/live ingestion/LLM/notification/auth/marketplace and historical paths return 503 without echoing inputs or importing their workflows. Request JSON is capped at 4 KiB by declared and streamed length, validation errors redact supplied values, and no DB/LLM/Redis/providers start. A safe loopback runner and reviewer-only Docker configuration disable URL access logging and never copy datasets or mount user data. Legacy worker/deploy launchers fail closed; original implementations are recoverable in Git history.

Minimal deterministic discrete-step SEIR has fixed fictional population 1,000 (S=985 E=10 I=5 R=0), relative days, three hypothetical transmission rates, transition/recovery parameters and one-day flow equations. It is not calibrated to any actual disease, place or surveillance observation. Mass is conserved to rounding tolerance. It produces no outbreak likelihood, clinical diagnosis, advice, resource decision or future dated forecast. Missing preset or stale/unavailable/unknown-age fixture abstains without trajectory. Actual observed_at is always null; stale example timestamp is explicitly fictional and separate.

React root is a self-contained offline research reviewer using Python-generated fictional fixtures; legacy page modules are not mounted or typechecked in the reviewer build. All active source still has strict TypeScript and unused-check flags. Browser state gate withholds unsafe/unverified/invalid fixture metadata or inconsistent counts. No input of identifying or medical data, no HTTP provider calls, no auth/token/storage/medical file forms, and no fake alert delivery. The legacy Axios adapter also refuses network operations. Frontend Vercel static config specifies local-only assets, no runtime connections, denied sensors and forms. Actual hosted headers and deployment remain unverified. Optional Streamlit Home uses same simulator; all auto-discovered legacy pages are quarantined; the old dashboard container is disabled. Streamlit/Docker not runtime-tested.

## Offline evidence

- Python 3.12.16/FastAPI 0.160.0: 39/39 reviewer contracts pass, including deterministic conserved trajectories across 12 scenarios/durations, missing/stale/unknown abstention, body cap/typed input/no input echo, old endpoint blocks, process-only health and browser fixture exact parity. Reviewer tests are isolated from historical DB/provider conftests.
- Node 24.24.0: 8/8 frontend contracts pass, including all presets, unavailable states, hostile provenance/invalid fixture data and active UI source boundary. Vite 8.4.6/TypeScript strict production build passed. No browser integration or real data tested.
- Minimal reviewer npm audit: 0 known findings; strict pip-audit of requirements-test.txt: 0 known findings (22 resolved packages). Point-in-time audit only; legacy stack not audited. Dependency manifests and Node lock regenerated using only public package metadata. CI checks target reviewer only, not historical clinical/research experiments.

## Remaining acceptance gates

Before any operational or patient-facing use, independent qualified clinical/public-health review and validated representative data, disease/location/time/source-specific calibration, uncertainty and prospectively evaluated forecasts, missing/stale/conflicting source handling, secure consent and privacy retention, authorization for any clinical/alert action, model governance, robust load/recovery tests, independent deployment and compliance checks. No actual public-health recommendation, real personal data, provider/network surveillance, diagnosis, notification, merge or deployment was performed.

