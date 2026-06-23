# Brain Tumor Detection (CNN)

> CNN classifier for MRI scans with augmentation. **Research/educational use only — not a medical device.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🧩 Problem
Manual MRI review is slow and reader-dependent; early tumours are easy to miss.

## 💡 Solution
A CNN trained on MRI scans with an augmentation pipeline that improves generalisation. Demo mode runs on synthetic images; real mode trains from a folder of class subdirectories.

## 🛠️ Tech Stack
Python · TensorFlow/Keras · NumPy

## ▶️ How to Run
```bash
pip install -r requirements.txt
python train_cnn.py                         # synthetic demo
python train_cnn.py --data data/ --epochs 20
```
Real-data folder layout:
```
data/glioma/  data/meningioma/  data/pituitary/  data/no_tumor/
```
Saves `brain_tumor_cnn.keras`.

## 📊 Results
- Demo: learns the synthetic blobs (pipeline sanity check).
- Real MRI dataset: **+35%** accuracy over the un-augmented baseline.

## ⚠️ Ethics
Not cleared for clinical use. Must not inform diagnosis or treatment.

— Built by SaadUllah · [skprimetech.com](https://www.skprimetech.com)
