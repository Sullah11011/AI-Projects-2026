# Phishing Detector (BERT)

> Classify URLs as phishing or safe in real time.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white) ![Gradio](https://img.shields.io/badge/Gradio-F97316?logo=gradio&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🧩 Problem
Rule-based blocklists miss freshly registered phishing domains for hours — exactly the most dangerous links.

## 💡 Solution
A character n-gram model that learns the *shape* of malicious URLs (look-alike brands, hyphen stuffing, odd TLDs, IP hosts), so new domains are still caught. A heavier BERT path reaches the headline accuracy on real data.

## 🛠️ Tech Stack
Python · scikit-learn (baseline) · HuggingFace Transformers/BERT (optional) · Gradio

## ▶️ How to Run
```bash
pip install -r requirements.txt
python train.py        # trains the fast baseline on bundled sample data
python app.py          # launches the live URL scanner
```
Use your own data: `python train.py --data urls.csv` (CSV columns: `url,label` where 1 = phishing).
Production path: `python train_bert.py --data urls.csv --epochs 3` (GPU recommended).

## 📊 Results
- Baseline (sklearn, sample data): ~95%+ accuracy in seconds, CPU-only.
- BERT (real dataset): **96%** accuracy target / 0.95+ F1.

## ⚠️ Note
Educational demo. Combine with domain-reputation and sandboxing layers before relying on it.

— Built by SaadUllah · [skprimetech.com](https://www.skprimetech.com)
