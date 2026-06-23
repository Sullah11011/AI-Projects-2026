# GDPR Anonymizer

> k-anonymity de-identification with a before/after compliance report.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🧩 Problem
Sharing personal datasets risks re-identification and GDPR violations. Teams need a repeatable, defensible way to anonymise data.

## 💡 Solution
Generalises quasi-identifiers (age → bands, zip → prefixes), suppresses what can't be generalised, and enforces that every record shares its quasi-identifier combo with at least k-1 others. Drops direct identifiers and emits a compliance report.

## 🛠️ Tech Stack
Python · pandas · NumPy

## ▶️ How to Run
```bash
pip install -r requirements.txt
python anonymize.py                                  # demo dataset
python anonymize.py --input people.csv --k 5 --quasi age,zipcode,gender
```
Outputs `anonymized.csv` + `compliance_report.txt`.

## 📊 Results
- Configurable **k** guarantee enforced end-to-end.
- Auto-generated before/after compliance report.

— Built by SaadUllah · [skprimetech.com](https://www.skprimetech.com)
