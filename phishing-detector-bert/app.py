"""
app.py — live Phishing URL Scanner (Gradio).

Loads the trained model if present; otherwise trains the quick baseline on the fly.
Run:  python app.py     then open the printed local URL.
"""
import os
import joblib
import gradio as gr

from train import build_pipeline, MODEL_PATH
from sample_data import load_sample_urls


def _get_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    # train a quick model so the demo always works
    df = load_sample_urls()
    pipe = build_pipeline()
    pipe.fit(df["url"], df["label"])
    joblib.dump(pipe, MODEL_PATH)
    return pipe


MODEL = _get_model()


def scan(url: str):
    url = (url or "").strip()
    if not url:
        return "Enter a URL to scan."
    proba = MODEL.predict_proba([url])[0][1]  # P(phishing)
    verdict = "🔴 PHISHING" if proba >= 0.5 else "🟢 LIKELY SAFE"
    conf = proba if proba >= 0.5 else 1 - proba
    return f"{verdict}\nConfidence: {conf:.0%}\n\n(Phishing probability: {proba:.0%})"


demo = gr.Interface(
    fn=scan,
    inputs=gr.Textbox(label="URL", placeholder="http://paypal-secure-login.xyz/verify"),
    outputs=gr.Textbox(label="Result"),
    title="🛡️ Phishing URL Scanner",
    description="Paste a URL to get a phishing/safe verdict with a confidence score. "
                "Educational demo — combine with reputation and sandboxing layers in production.",
    examples=[["https://github.com/login"], ["http://paypal-secure-login.xyz/verify"],
              ["http://192.168.10.5/amazon/login.php"]],
)

if __name__ == "__main__":
    demo.launch()
