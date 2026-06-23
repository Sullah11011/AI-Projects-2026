"""
train.py — Phishing URL Detector

Runnable baseline: character n-gram TF-IDF + Logistic Regression.
Runs on CPU in seconds. A heavier BERT fine-tuning path is in train_bert.py.

Usage:
    python train.py                 # trains on the bundled sample data
    python train.py --data urls.csv # train on your own CSV (columns: url,label)
"""
import argparse
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, f1_score

from sample_data import load_sample_urls

MODEL_PATH = "phishing_model.joblib"


def build_pipeline() -> Pipeline:
    """URL-aware classifier: char n-grams catch obfuscation and look-alikes."""
    return Pipeline([
        ("tfidf", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=1)),
        ("clf", LogisticRegression(max_iter=1000, class_weight="balanced")),
    ])


def main(data_path: str | None):
    if data_path:
        df = pd.read_csv(data_path)
    else:
        df = load_sample_urls()
    print(f"Loaded {len(df)} URLs ({df.label.mean():.0%} phishing).")

    X_train, X_test, y_train, y_test = train_test_split(
        df["url"], df["label"], test_size=0.25, random_state=42, stratify=df["label"]
    )

    pipe = build_pipeline()
    pipe.fit(X_train, y_train)

    preds = pipe.predict(X_test)
    print(f"\nAccuracy: {accuracy_score(y_test, preds):.2%}")
    print(f"F1 (macro): {f1_score(y_test, preds, average='macro'):.3f}\n")
    print(classification_report(y_test, preds, target_names=["legitimate", "phishing"]))

    joblib.dump(pipe, MODEL_PATH)
    print(f"Saved model -> {MODEL_PATH}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=None, help="CSV with columns url,label (1=phishing)")
    main(ap.parse_args().data)
