# Depression Detection NLP

> Detect depression-related signals in text. **Screening aid — not a diagnosis.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white) ![Gradio](https://img.shields.io/badge/Gradio-F97316?logo=gradio&logoColor=white)

## 🧩 Problem
Early signs of depression surface in language before clinical contact, but manual screening doesn't scale.

## 💡 Solution
A text classifier that flags depression-related signal, with an explicit screening-only framing and a Gradio demo. Baseline runs on CPU; a RoBERTa fine-tuning path reaches the headline accuracy on real, consented data.

## 🛠️ Tech Stack
Python · scikit-learn (baseline) · HuggingFace Transformers/RoBERTa (optional) · Gradio

## ▶️ How to Run
```bash
pip install -r requirements.txt
python train.py     # trains the baseline
python app.py       # launches the screener demo
```

## 📊 Results
- Baseline runs instantly on the bundled sample.
- RoBERTa on a real dataset: **89%** accuracy target.

## ⚠️ Ethics
Educational screening aid ONLY. Never use for diagnosis or crisis triage. Use consented, de-identified data and follow ethical-review requirements for any real deployment.

— Built by SaadUllah · [skprimetech.com](https://www.skprimetech.com)
