# Windows:  .\run.ps1 streamlit | flask | gradio | fastapi
param([Parameter(Mandatory = $true)][ValidateSet("streamlit", "flask", "gradio", "fastapi")][string]$App)

$py = if (Test-Path ".venv\Scripts\python.exe") { ".venv\Scripts\python.exe" } else { "python" }

switch ($App) {
  "streamlit" { & $py -m streamlit run streamlit_app/app.py --server.headless true --server.port 8501 }
  "flask"     { & $py flask_app/app.py }
  "gradio"    { & $py gradio_app/app.py }
  "fastapi"   { & $py -m uvicorn fastapi_app.main:app --reload --port 8000 }
}
