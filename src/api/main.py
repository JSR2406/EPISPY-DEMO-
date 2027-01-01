"""Public research-only API. Legacy clinical and live workflows are quarantined."""
from typing import Literal
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from src.research.simulator import simulation

app = FastAPI(title="EpiSPY — fictional research reviewer",
              description="Hypothetical SEIR illustration only; no patient intake, clinical advice, live feeds or operational forecast.",
              version="1.0.0-research-reviewer", debug=False)

MAX_BODY = 4096

class BoundedSimulationBody:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["method"] != "POST" or scope["path"] != "/api/v1/research/simulate":
            return await self.app(scope, receive, send)
        headers = dict(scope.get("headers", []))
        # No provider/log/data access; never report the actual input or body.
        if not headers.get(b"content-type", b"").lower().split(b";")[0].strip() == b"application/json":
            return await JSONResponse({"error": "JSON fictional scenario required"}, status_code=415)(scope, receive, send)
        length = headers.get(b"content-length")
        if length is not None:
            if not length.isdigit():
                return await JSONResponse({"error": "Invalid body length"}, status_code=400)(scope, receive, send)
            if len(length) > 8 or int(length) > MAX_BODY:
                return await JSONResponse({"error": "Research input exceeds size limit"}, status_code=413)(scope, receive, send)
        parts = []
        total = 0
        while True:
            event = await receive()
            if event["type"] == "http.disconnect":
                return
            chunk = event.get("body", b"")
            total += len(chunk)
            if total > MAX_BODY:
                return await JSONResponse({"error": "Research input exceeds size limit"}, status_code=413)(scope, receive, send)
            parts.append(chunk)
            if not event.get("more_body", False):
                break
        sent = False
        async def replay():
            nonlocal sent
            if not sent:
                sent = True
                return {"type": "http.request", "body": b"".join(parts), "more_body": False}
            return await receive()
        await self.app(scope, replay, send)


app.add_middleware(BoundedSimulationBody)

class ResearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    state: Literal["synthetic", "stale", "unavailable", "unknown_age"]
    scenario: Literal["baseline", "lower_rate", "higher_rate"] | None = None
    days: int = Field(default=30, ge=1, le=90)


@app.exception_handler(RequestValidationError)
async def invalid_input(request: Request, exc: RequestValidationError):
    # FastAPI's default validation response includes the submitted value.
    # The reviewer accepts only preset names and duration; never echo other input.
    return JSONResponse({"error": "Invalid fictional scenario input",
                         "message": "Only an approved data state, preset and duration are accepted."},
                        status_code=422, headers={"Cache-Control": "no-store"})


@app.exception_handler(Exception)
async def generic_error(request: Request, exc: Exception):
    return JSONResponse({"error": "Research illustration unavailable"}, status_code=500,
                        headers={"Cache-Control": "no-store"})


@app.get("/")
def root():
    return {"service": "EpiSPY fictional research reviewer", "clinical_advice": False,
            "operational_use_allowed": False, "live_surveillance": False,
            "research_endpoint": "/api/v1/research/simulate"}

@app.get("/health")
@app.get("/api/v1/health")
def health():
    return {"status": "ok", "scope": "process_only", "database": "not_checked",
            "providers": "not_connected", "data_state": "unavailable",
            "live_surveillance": False, "clinical_advice": False, "operational_use_allowed": False}

@app.post("/api/v1/research/simulate")
def simulate(req: ResearchRequest):
    return JSONResponse(simulation(req.scenario, req.days, req.state),
                        headers={"Cache-Control": "no-store"})

@app.api_route("/{legacy_path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"], include_in_schema=False)
def disabled(legacy_path: str):
    # No legacy route imports, no DB/Redis/LLM/SMS/storage initialization,
    # no parsing of old patient uploads, symptoms or counseling transcripts.
    return JSONResponse({"error": "Operational and patient workflows disabled",
                         "data_state": "unavailable", "observed_at": None,
                         "forecast": None, "risk": None, "clinical_advice": False,
                         "operational_use_allowed": False, "sent": False},
                        status_code=503, headers={"Cache-Control": "no-store"})
