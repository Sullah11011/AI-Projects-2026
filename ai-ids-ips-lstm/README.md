# AI IDS/IPS (LSTM)

> LSTM network-intrusion detector over sequential traffic.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🧩 Problem
Attacks unfold as packet *sequences*; flat classifiers ignore order, and because attacks are rare, "predict normal" scores high accuracy yet catches nothing.

## 💡 Solution
A stacked LSTM that learns the temporal signature of each attack class, with class-balanced evaluation so recall on attack traffic — the metric that matters — stays high. Runs on synthetic sequences out of the box; swap in NSL-KDD for real numbers.

## 🛠️ Tech Stack
Python · TensorFlow/Keras · scikit-learn · NumPy

## ▶️ How to Run
```bash
pip install -r requirements.txt
python train_lstm.py                       # synthetic demo
python train_lstm.py --data nsl_kdd.csv --epochs 15
```
Saves `ids_lstm.keras`.

## 📊 Results
- Demo: high accuracy on separable synthetic data (sanity check).
- NSL-KDD: **94%** accuracy target, with per-class recall reported.

> Get NSL-KDD from the public UNB dataset page and adapt the column mapping in `load_real()`.

— Built by SaadUllah · [skprimetech.com](https://www.skprimetech.com)
