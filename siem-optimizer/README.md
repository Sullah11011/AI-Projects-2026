# SIEM Optimizer

> Cut SIEM false positives with smarter log correlation.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🧩 Problem
SIEMs drown analysts in alerts — mostly false positives. Alert fatigue buries real incidents.

## 💡 Solution
A correlation pipeline that allow-lists trusted infra/service accounts, drops isolated low-value rules, deduplicates within a time window, and caps runaway frequencies — leaving only high-signal alerts, with a before/after report.

## 🛠️ Tech Stack
Python · pandas · NumPy

## ▶️ How to Run
```bash
pip install -r requirements.txt
python siem_optimizer.py                      # synthetic demo
python siem_optimizer.py --input alerts.csv   # columns: timestamp,source_ip,user,rule,severity
```
Outputs `high_signal_alerts.csv` + `reduction_summary.csv`.

## 📊 Results
- **~40%** false-positive reduction on the demo stream (tune rules for your environment).

— Built by SaadUllah · [skprimetech.com](https://www.skprimetech.com)
