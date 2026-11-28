"""One place to brand the whole kit. Change these and every UI picks it up.

You can also override at run time with environment variables, e.g.
    APP_NAME="Team Rocket" ACCENT="#e11d48" python flask_app/app.py
"""
import os

THEME = {
    "app_name": os.getenv("APP_NAME", "Hackathon Demo"),
    "tagline": os.getenv("TAGLINE", "Type something, press Run, show the judges."),
    "team": os.getenv("TEAM", "Team Name Here"),
    "accent": os.getenv("ACCENT", "#6d28d9"),   # hex colour: Streamlit, Flask, FastAPI
    "hue": os.getenv("HUE", "purple"),          # named hue for Gradio: red, orange, amber, green, blue, indigo, violet, purple, pink
    "footer": os.getenv("FOOTER", "Built in a weekend with the Hackathon UI Kit"),
}
