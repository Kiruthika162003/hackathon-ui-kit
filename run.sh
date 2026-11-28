#!/usr/bin/env bash
# macOS / Linux:  ./run.sh streamlit | flask | gradio | fastapi
set -euo pipefail
APP="${1:-}"
PY="python"; [ -x .venv/bin/python ] && PY=".venv/bin/python"

case "$APP" in
  streamlit) exec "$PY" -m streamlit run streamlit_app/app.py --server.headless true --server.port 8501 ;;
  flask)     exec "$PY" flask_app/app.py ;;
  gradio)    exec "$PY" gradio_app/app.py ;;
  fastapi)   exec "$PY" -m uvicorn fastapi_app.main:app --reload --port 8000 ;;
  *) echo "usage: ./run.sh streamlit|flask|gradio|fastapi"; exit 1 ;;
esac
