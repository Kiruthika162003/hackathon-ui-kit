"""FastAPI adapter. Run:  uvicorn fastapi_app.main:app --reload --port 8000
Interactive API docs come free at http://localhost:8000/docs
"""
import csv
import io
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from fastapi import FastAPI, File, Form, Request, UploadFile  # noqa: E402
from fastapi.responses import HTMLResponse  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402
from fastapi.templating import Jinja2Templates  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402

from shared.demo_logic import run_model  # noqa: E402
from shared.theme import THEME  # noqa: E402

app = FastAPI(title=THEME["app_name"], description=THEME["tagline"])
app.mount("/static", StaticFiles(directory=ROOT / "shared" / "static"), name="static")
templates = Jinja2Templates(directory=ROOT / "shared" / "templates")
BASE_CTX = {"theme": THEME, "framework": "FastAPI"}


class RunRequest(BaseModel):
    text: str = Field(..., examples=["I love this hackathon, the wifi is slow but the team is great"])
    intensity: int = Field(5, ge=1, le=10)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request, "index.html", {"result": None, "form": {"text": "", "intensity": 5}, **BASE_CTX}
    )


@app.post("/run", response_class=HTMLResponse)
async def run(
    request: Request,
    text: str = Form(""),
    intensity: int = Form(5),
    csv_file: UploadFile | None = File(None),
):
    rows = None
    if csv_file and csv_file.filename:
        content = (await csv_file.read()).decode("utf-8", errors="ignore")
        rows = list(csv.DictReader(io.StringIO(content)))
    text = text.strip()
    result = run_model(text, intensity, rows) if text else None
    return templates.TemplateResponse(
        request, "index.html", {"result": result, "form": {"text": text, "intensity": intensity}, **BASE_CTX}
    )


@app.post("/api/run")
async def api_run(req: RunRequest):
    """JSON endpoint so a teammate's frontend can call the same model."""
    return run_model(req.text, req.intensity)


@app.get("/health")
async def health():
    return {"ok": True, "framework": "fastapi"}
