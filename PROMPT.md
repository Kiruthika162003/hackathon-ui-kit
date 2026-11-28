# The prompt

This file holds the prompt that produced this kit, plus the follow-up prompts
you will actually use during the hackathon. Paste them into **Antigravity's
agent panel** (or any coding agent: Claude Code, Cursor, Copilot) with this
folder open.

---

## 1. The prompt that built this kit

Copy-paste this into Antigravity (or any coding agent) with an empty folder
open as the project, and you get the same UI kit.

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

---

## 2. Follow-up prompts for your team

Copy, edit the bits in `<angle brackets>`, paste.

**Swap in your model**

> Replace the body of `run_model` in `shared/demo_logic.py` with a call to
> `<my model / API / pipeline>`. Keep the exact return contract from the
> docstring. Load any heavy model once at import time, not per call. Add a
> `requirements.txt` line for anything new. Then run `python
> shared/demo_logic.py` to prove it works.

**Add a second input**

> Add a dropdown called `<mode>` with options `<a, b, c>` to all four UIs and
> pass it through to `run_model` as a new keyword argument with a default, so
> existing calls still work.

**Make the output richer**

> In all four UIs, render `result["details"]` as a sortable table and add a
> download button that saves it as CSV.

**Add a chat layout**

> Add `streamlit_app/chat.py`: a chat-style page where each user message
> calls `run_model` and the reply shows the label and summary. Keep history
> in session state. Reuse the theme.

**Ship it**

> Prepare this repo for deployment to `<Streamlit Community Cloud |
> Hugging Face Spaces | Render>` using the `<streamlit | gradio | fastapi>`
> app. Add the config files that platform needs, pin versions in
> requirements, and write the exact click-by-click steps into DEPLOY.md.

**Add tests before the demo**

> Write `tests/test_logic.py` with pytest covering the `run_model` contract
> (keys, score range, empty input) and one HTTP smoke test each for the Flask
> and FastAPI apps using their test clients. Add a `pytest` line to the
> README.

---

## 3. Tips for prompting an agent well

- Say what "done" looks like ("all four servers return 200 on `/`").
- Name the files. Agents guess less when you point at paths.
- Ask it to run the thing, not just write it.
- One change per prompt during the hackathon. Big prompts hide big mistakes.
