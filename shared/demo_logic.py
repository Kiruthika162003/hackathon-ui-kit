"""THE ONE FUNCTION YOU REPLACE.

Every UI in this kit (Streamlit, Flask, Gradio, FastAPI) calls `run_model`.
Swap the body for your own model, API call, or pipeline and all four UIs
show your results without touching any UI code.

Contract
--------
Input
    text:       str  - whatever the user typed
    intensity:  int  - a 1..10 knob (use it for temperature, top-k, threshold, ...)
    rows:       list[dict] | None - optional table parsed from an uploaded CSV

Output: a dict with exactly these keys
    label:    str              - headline answer, shown big
    score:    float (0..1)     - confidence, shown as a percent
    summary:  str              - one or two sentences under the headline
    details:  list[dict]       - rendered as a table (keep keys consistent)
    chart:    dict[str, float] - category -> value, rendered as a bar chart
"""
from __future__ import annotations

import re
from collections import Counter

POSITIVE = {"good", "great", "love", "nice", "win", "fast", "clean", "happy", "best", "cool"}
NEGATIVE = {"bad", "slow", "hate", "bug", "broken", "fail", "worst", "sad", "ugly", "crash"}


def run_model(text: str, intensity: int = 5, rows: list[dict] | None = None) -> dict:
    """Toy sentiment + word-stats demo. Replace me."""
    words = re.findall(r"[a-zA-Z']+", text.lower())
    pos = sum(w in POSITIVE for w in words)
    neg = sum(w in NEGATIVE for w in words)
    total = max(len(words), 1)

    raw = (pos - neg) / total
    score = min(1.0, 0.5 + abs(raw) * intensity / 5)  # confidence in the label, 0.5..1.0
    label = "Positive" if raw > 0 else "Negative" if raw < 0 else "Neutral"

    top = Counter(words).most_common(6)
    details = [{"word": w, "count": c, "share": f"{c / total:.0%}"} for w, c in top]

    chart = {"positive": pos, "negative": neg, "other": total - pos - neg}
    if rows:
        chart["csv_rows"] = len(rows)

    summary = (
        f"{len(words)} words, {pos} positive and {neg} negative. "
        f"Intensity {intensity}/10 scaled the confidence."
    )
    return {"label": label, "score": round(score, 3), "summary": summary,
            "details": details, "chart": chart}


if __name__ == "__main__":
    from pprint import pprint
    pprint(run_model("I love this hackathon, the wifi is slow but the team is great", 7))
