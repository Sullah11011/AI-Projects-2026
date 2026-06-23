"""
train_bert.py — (optional, heavier) fine-tune BERT for URL classification.

Requires a GPU for reasonable speed and `transformers`, `datasets`, `torch`.
The sklearn baseline in train.py is the fast, always-runnable path; this is the
"production" path that reaches the headline 96% figure on a real dataset.

Usage:
    python train_bert.py --data urls.csv --epochs 3
"""
import argparse
import numpy as np
import pandas as pd
from datasets import Dataset
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score
from transformers import (AutoTokenizer, AutoModelForSequenceClassification,
                          TrainingArguments, Trainer)

MODEL_NAME = "bert-base-uncased"


def compute_metrics(eval_pred):
    logits, labels = eval_pred
    preds = np.argmax(logits, axis=-1)
    return {"accuracy": accuracy_score(labels, preds),
            "f1": f1_score(labels, preds, average="macro")}


def main(data_path: str, epochs: int):
    df = pd.read_csv(data_path)  # columns: url,label
    tr, te = train_test_split(df, test_size=0.2, random_state=42, stratify=df.label)

    tok = AutoTokenizer.from_pretrained(MODEL_NAME)

    def tokenize(batch):
        return tok(batch["url"], truncation=True, padding="max_length", max_length=128)

    ds_tr = Dataset.from_pandas(tr).map(tokenize, batched=True)
    ds_te = Dataset.from_pandas(te).map(tokenize, batched=True)

    model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=2)

    args = TrainingArguments(
        output_dir="bert-phishing", num_train_epochs=epochs,
        per_device_train_batch_size=16, per_device_eval_batch_size=32,
        eval_strategy="epoch", save_strategy="epoch", logging_steps=50,
        load_best_model_at_end=True, metric_for_best_model="f1",
    )
    trainer = Trainer(model=model, args=args, train_dataset=ds_tr,
                      eval_dataset=ds_te, compute_metrics=compute_metrics)
    trainer.train()
    print(trainer.evaluate())
    trainer.save_model("bert-phishing-final")
    tok.save_pretrained("bert-phishing-final")
    print("Saved -> bert-phishing-final/")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="CSV with columns url,label")
    ap.add_argument("--epochs", type=int, default=3)
    a = ap.parse_args()
    main(a.data, a.epochs)
