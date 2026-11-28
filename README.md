# Hackathon UI Kit

One model function. Four ready-made UIs. Pick the framework your team already
knows, replace `run_model`, and you have a demo the judges can click.

| Streamlit | Flask |
|---|---|
| ![Streamlit](docs/streamlit.jpg) | ![Flask](docs/flask.jpg) |
| **Gradio** | **FastAPI** |
| ![Gradio](docs/gradio.jpg) | ![FastAPI](docs/fastapi.jpg) |

Every UI has the same parts: a text box, a 1-10 slider, an optional CSV
upload, a Run button, then a headline label, a confidence percent, a summary,
a table and a bar chart. All four call the same function, so you change the
model once and every UI follows.

## Scan to open this repo

<img src="docs/qr.png" alt="QR code that opens this repository" width="200">

https://github.com/Kiruthika162003/hackathon-ui-kit

Put the QR on a slide or a poster; the file is `docs/qr.png`.

## Quickstart (3 commands)

```powershell
git clone https://github.com/Kiruthika162003/hackathon-ui-kit.git; cd hackathon-ui-kit
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
.\run.ps1 streamlit
```

On macOS / Linux use `source .venv/bin/activate` and `./run.sh streamlit`.

Only want one framework? Install just its file, for example
`pip install -r flask_app/requirements.txt`.

## Pick your framework

| Framework | Run | Opens at | Best for |
|---|---|---|---|
| Streamlit | `.\run.ps1 streamlit` | http://localhost:8501 | Fastest to build, data-app feel, free hosting on Streamlit Community Cloud |
| Flask | `.\run.ps1 flask` | http://localhost:5000 | Classic web app, full control of HTML, easy to add pages |
| Gradio | `.\run.ps1 gradio` | http://localhost:7860 | ML demos, one-click Hugging Face Space |
| FastAPI | `.\run.ps1 fastapi` | http://localhost:8000 | Same page as Flask plus a typed JSON API and `/docs` for free |

Flask and FastAPI also expose `POST /api/run` (JSON in, JSON out) and
`GET /health`, so a teammate building a separate frontend can hit your model
directly:

```powershell
curl -X POST http://localhost:8000/api/run -H "Content-Type: application/json" -d "{\"text\": \"great team, slow wifi\", \"intensity\": 6}"
```

## Plug in your model (the only file you must touch)

Open [`shared/demo_logic.py`](shared/demo_logic.py) and replace the body of
`run_model`. Keep the contract:

```python
def run_model(text: str, intensity: int = 5, rows: list[dict] | None = None) -> dict:
    ...
    return {
        "label":   "Positive",                 # headline, shown big
        "score":   0.87,                       # 0..1, shown as a percent
        "summary": "One or two sentences.",    # under the headline
        "details": [{"word": "great", "count": 2}],   # list of dicts -> table
        "chart":   {"positive": 2, "negative": 1},    # dict -> bar chart
    }
```

Typical swaps:

- **Your own model**: load it once at module import (above the function), call it inside.
- **An HTTP API**: `requests.post(URL, json={"text": text})` inside the function, map the response onto the five keys.
- **A CSV-driven app**: `rows` is the uploaded CSV as a list of dicts; ignore `text` if you want.

Test it without any UI:

```powershell
python shared/demo_logic.py
```

## Brand it (one file, or just environment variables)

[`shared/theme.py`](shared/theme.py) holds the app name, tagline, team name,
accent colour and footer. Edit it, or override at run time:

```powershell
$env:APP_NAME="Team Rocket"; $env:ACCENT="#e11d48"; $env:HUE="pink"; .\run.ps1 flask
```

- `ACCENT` is a hex colour used by Streamlit, Flask and FastAPI.
- `HUE` is a named colour for Gradio's theme (red, orange, amber, green, blue, indigo, violet, purple, pink).
- Streamlit's own slider colour comes from [`.streamlit/config.toml`](.streamlit/config.toml); keep `primaryColor` in sync with `ACCENT`.
- Flask and FastAPI share one stylesheet, [`shared/static/style.css`](shared/static/style.css), and one set of Jinja templates in `shared/templates/`. Restyle there and both update.

## Folder layout

```
hackathon-ui-kit/
├── shared/
│   ├── demo_logic.py      <- replace run_model here
│   ├── theme.py           <- name, colours, team
│   ├── static/style.css   <- look of the Flask + FastAPI pages
│   └── templates/         <- Jinja pages shared by Flask + FastAPI
├── streamlit_app/app.py
├── flask_app/app.py
├── gradio_app/app.py
├── fastapi_app/main.py
├── .streamlit/config.toml <- Streamlit colour + headless settings
├── requirements.txt       <- everything; each app folder also has its own
├── run.ps1 / run.sh       <- run.ps1 streamlit|flask|gradio|fastapi
├── PROMPT.md              <- the prompt that built this, plus follow-up prompts
└── docs/                  <- screenshots
```

Each adapter is under 90 lines on purpose. Read one, and you have read them all.

## Copy-paste this prompt into Antigravity and you get the same UI

Open Antigravity, add an empty folder as a project, paste the prompt below into
the chat box and send it. The agent builds the same four UIs from scratch. Then
use the follow-up prompts in [`PROMPT.md`](PROMPT.md) to make it yours.

```text
Build me a reusable hackathon UI kit in Python.

Goal: a team should be able to clone it, replace ONE function with their model,
and get a clean demo UI in whichever framework they already know.

Requirements:
- A shared/ folder with:
  - theme.py: app name, tagline, team, accent colour, footer. Read from
    environment variables with sensible defaults so branding is a one-line change.
  - demo_logic.py: a single function run_model(text, intensity, rows) that returns
    a dict with label, score (0..1), summary, details (list of dicts for a table)
    and chart (dict of category to value). Ship a dependency-free toy
    implementation so the UIs work out of the box, and document the contract in
    the docstring.
- Four thin UI adapters that all call that one function and look the same:
  - streamlit_app/app.py (sidebar for settings, two-column input/result, metrics,
    dataframe, bar chart)
  - flask_app/app.py (HTML form + /api/run JSON endpoint + /health)
  - fastapi_app/main.py (same page as Flask, typed /api/run with pydantic, /docs
    for free)
  - gradio_app/app.py (Blocks layout, ready for a Hugging Face Space)
- Flask and FastAPI must share the same Jinja templates and CSS from
  shared/templates and shared/static, so there is one place to restyle.
- Every UI has: a text box, a 1-10 slider, an optional CSV upload, a Run button,
  then a headline label, a confidence percent, a one-line summary, a table and a
  bar chart.
- run.ps1 and run.sh that take streamlit|flask|gradio|fastapi.
- Per-framework requirements.txt plus one root requirements.txt.
- A README with: quickstart, a table of the four run commands and ports, how to
  plug in your model, how to brand it, and a deploy cheat-sheet.
- Keep each adapter under 100 lines. No build step, no JavaScript framework,
  no database. Python 3.10+.

Then start all four servers, hit each one over HTTP, and fix anything that fails
before you report back.
```

## How this kit was made, and how to extend it with Antigravity

The code in this repo was generated by an AI coding agent from the prompt in
[`PROMPT.md`](PROMPT.md), then every app was started and exercised over HTTP
before it was committed. You can regenerate or extend it the same way inside
Google Antigravity, the agent app we use for the hackathon. New to it?
[`docs/ANTIGRAVITY_WALKTHROUGH.md`](docs/ANTIGRAVITY_WALKTHROUGH.md) tours the
whole app in ten short steps.

**1. Install Antigravity** (Windows, one command; macOS and Linux installers
are at https://antigravity.google):

```powershell
winget install --id Google.Antigravity -e
```

**2. Open this folder as a project.** Launch Antigravity from the Start menu
and sign in with your Google account when it asks. In the chat box at the
bottom, click the project selector next to "This Computer" (it reads
"No Project" at first), choose **New Project**, then **Add Folder**, and pick
this repo. Passing the folder on the command line is ignored, so use the
selector.

**3. Run a simple command through the agent.** Type this into the chat box:

> Run `python shared/demo_logic.py` and explain the output to me in two lines.

If the agent runs it and reports a `Positive` label, your setup works.

![Antigravity running the check on this repo](docs/antigravity.jpg)

**4. Start the UI you want.** Ask the agent:

> Start the Streamlit app with `.\run.ps1 streamlit` and give me the local URL.

**5. Make it yours.** Use the follow-up prompts in [`PROMPT.md`](PROMPT.md)
to swap in your model, add inputs, add a chat page, or prepare a deploy.

## Deploy cheat-sheet

| Target | App | Steps |
|---|---|---|
| Streamlit Community Cloud | Streamlit | Push to GitHub, go to share.streamlit.io, New app, main file `streamlit_app/app.py`. Root `requirements.txt` is picked up. |
| Hugging Face Spaces | Gradio | New Space with the Gradio SDK, push this repo, add `app_file: gradio_app/app.py` to the Space README front matter. |
| Render / Railway | FastAPI | Start command `uvicorn fastapi_app.main:app --host 0.0.0.0 --port $PORT`. |
| Render / Railway | Flask | `pip install gunicorn`, start command `gunicorn flask_app.app:app --bind 0.0.0.0:$PORT`. |

## Troubleshooting

- `ModuleNotFoundError`: the virtual environment is not active. Run `.\.venv\Scripts\Activate.ps1` (or `source .venv/bin/activate`) and `pip install -r requirements.txt`.
- Port already in use: Flask and Gradio read `PORT`; for Streamlit and FastAPI change `--port` in `run.ps1` / `run.sh`.
- Streamlit asks for an email: `.streamlit/config.toml` already turns that off; if you run from another folder pass `--server.headless true`.
- Python version: tested on 3.13. Anything 3.10+ should work; if a wheel refuses to build on a very new Python, use 3.12 or 3.13.

## License

MIT. Take it, rename it, win with it.
