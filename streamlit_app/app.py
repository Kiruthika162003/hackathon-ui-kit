"""Streamlit adapter. Run:  streamlit run streamlit_app/app.py"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import pandas as pd  # noqa: E402
import streamlit as st  # noqa: E402

from shared.demo_logic import run_model  # noqa: E402
from shared.theme import THEME  # noqa: E402

st.set_page_config(page_title=THEME["app_name"], page_icon=":rocket:", layout="wide")

# Pull the accent colour into Streamlit's primary colour without a config file.
st.markdown(
    f"""<style>
    :root {{ --accent: {THEME['accent']}; }}
    .stButton > button[kind="primary"] {{ background: var(--accent); border-color: var(--accent); }}
    [data-testid="stMetricValue"] {{ color: var(--accent); }}
    </style>""",
    unsafe_allow_html=True,
)

st.title(THEME["app_name"])
st.caption(f"{THEME['tagline']}  ·  {THEME['team']}")

with st.sidebar:
    st.header("Settings")
    intensity = st.slider("Intensity", 1, 10, 5, help="Passed to run_model as the knob.")
    uploaded = st.file_uploader("Optional CSV", type="csv")
    st.divider()
    st.markdown("Swap the model in `shared/demo_logic.py`. This page will not change.")

left, right = st.columns([1, 1.4], gap="large")

with left:
    st.subheader("Input")
    text = st.text_area(
        "Your text",
        height=180,
        placeholder="I love this hackathon, the wifi is slow but the team is great",
        label_visibility="collapsed",
    )
    run = st.button("Run", type="primary", width="stretch")

with right:
    st.subheader("Result")
    if run and text.strip():
        rows = pd.read_csv(uploaded).to_dict("records") if uploaded else None
        result = run_model(text, intensity, rows)

        m1, m2 = st.columns(2)
        m1.metric("Label", result["label"])
        m2.metric("Confidence", f"{result['score']:.0%}")
        st.write(result["summary"])

        st.dataframe(pd.DataFrame(result["details"]), width="stretch", hide_index=True)
        chart_df = pd.DataFrame({"value": result["chart"]})
        st.bar_chart(chart_df, color=THEME["accent"])
    elif run:
        st.warning("Type something first.")
    else:
        st.info("Results show up here after you press Run.")

st.caption(THEME["footer"])
