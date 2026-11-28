"""Gradio adapter. Run:  python gradio_app/app.py   (http://localhost:7860)
Gradio is the fastest path to a Hugging Face Space demo.
"""
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import gradio as gr  # noqa: E402
import pandas as pd  # noqa: E402

from shared.demo_logic import run_model  # noqa: E402
from shared.theme import THEME  # noqa: E402


def predict(text: str, intensity: float, csv_path: str | None):
    text = (text or "").strip()
    if not text:
        raise gr.Error("Type something first.")
    rows = pd.read_csv(csv_path).to_dict("records") if csv_path else None
    r = run_model(text, int(intensity), rows)
    details = pd.DataFrame(r["details"])
    chart = pd.DataFrame({"category": list(r["chart"]), "value": list(r["chart"].values())})
    return r["label"], f"{r['score']:.0%}", r["summary"], details, chart


with gr.Blocks(title=THEME["app_name"]) as demo:
    gr.Markdown(f"# {THEME['app_name']}\n{THEME['tagline']}  ·  {THEME['team']}")
    with gr.Row():
        with gr.Column(scale=1):
            text = gr.Textbox(
                label="Input", lines=7,
                placeholder="I love this hackathon, the wifi is slow but the team is great",
            )
            intensity = gr.Slider(1, 10, value=5, step=1, label="Intensity")
            csv_file = gr.File(label="Optional CSV", file_types=[".csv"])
            btn = gr.Button("Run", variant="primary")
            gr.Markdown("Swap the model in `shared/demo_logic.py`. This page will not change.")
        with gr.Column(scale=2):
            with gr.Row():
                label = gr.Textbox(label="Label", interactive=False)
                score = gr.Textbox(label="Confidence", interactive=False)
            summary = gr.Markdown()
            table = gr.Dataframe(label="Details", interactive=False)
            chart = gr.BarPlot(x="category", y="value", label="Chart")
    btn.click(predict, [text, intensity, csv_file], [label, score, summary, table, chart])
    gr.Markdown(f"<small>{THEME['footer']}</small>")

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
        theme=gr.themes.Soft(primary_hue=THEME["hue"]),
    )
