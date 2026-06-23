"""app.py — Depression-signal screening demo (Gradio). Educational use only."""
import os, joblib, gradio as gr
from train import build_pipeline, SAMPLES, MODEL_PATH
import pandas as pd

DISCLAIMER = ("\u26a0\ufe0f This is an educational screening aid, NOT a medical diagnosis. "
              "If you or someone you know is struggling, please reach out to a qualified "
              "professional or a local crisis line.")

def _model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    df = pd.DataFrame(SAMPLES, columns=["text", "label"])
    p = build_pipeline(); p.fit(df.text, df.label); joblib.dump(p, MODEL_PATH); return p

MODEL = _model()

def analyse(text):
    if not (text or "").strip():
        return "Enter some text."
    p = MODEL.predict_proba([text])[0][1]
    flag = "\U0001f7e1 Possible depression signal" if p >= 0.5 else "\U0001f7e2 No strong signal"
    return f"{flag}  (signal score: {p:.0%})\n\n{DISCLAIMER}"

demo = gr.Interface(fn=analyse,
    inputs=gr.Textbox(label="Text", lines=3, placeholder="How have you been feeling lately?"),
    outputs=gr.Textbox(label="Result"),
    title="\U0001f9e0 Depression Signal Screener (educational)",
    description=DISCLAIMER)

if __name__ == "__main__":
    demo.launch()
