"""Flask adapter. Run:  python flask_app/app.py   (http://localhost:5000)"""
import csv
import io
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from flask import Flask, jsonify, render_template, request  # noqa: E402

from shared.demo_logic import run_model  # noqa: E402
from shared.theme import THEME  # noqa: E402

app = Flask(
    __name__,
    template_folder=str(ROOT / "shared" / "templates"),
    static_folder=str(ROOT / "shared" / "static"),
    static_url_path="/static",
)
BASE_CTX = {"theme": THEME, "framework": "Flask"}


def parse_csv(file_storage):
    if not file_storage or not file_storage.filename:
        return None
    text = file_storage.read().decode("utf-8", errors="ignore")
    return list(csv.DictReader(io.StringIO(text)))


@app.get("/")
def index():
    return render_template("index.html", result=None, form={"text": "", "intensity": 5}, **BASE_CTX)


@app.post("/run")
def run():
    text = request.form.get("text", "").strip()
    intensity = int(request.form.get("intensity", 5))
    rows = parse_csv(request.files.get("csv_file"))
    result = run_model(text, intensity, rows) if text else None
    return render_template("index.html", result=result, form={"text": text, "intensity": intensity}, **BASE_CTX)


@app.post("/api/run")
def api_run():
    """JSON endpoint so a teammate's frontend can call the same model."""
    data = request.get_json(force=True, silent=True) or {}
    return jsonify(run_model(str(data.get("text", "")), int(data.get("intensity", 5))))


@app.get("/health")
def health():
    return {"ok": True, "framework": "flask"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=os.getenv("DEBUG", "1") == "1")
