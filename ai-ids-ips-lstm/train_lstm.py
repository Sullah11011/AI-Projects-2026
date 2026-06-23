"""
train_lstm.py — LSTM network intrusion detector.

Runs out of the box on synthetic sequence data so you can see the full pipeline
without downloading NSL-KDD. Point --data at real NSL-KDD CSVs for real results.

Usage:
    python train_lstm.py                 # synthetic demo (fast)
    python train_lstm.py --data nsl_kdd_train.csv --epochs 15
"""
import argparse
import numpy as np

SEQ_LEN = 10
N_FEATURES = 8
CLASSES = ["normal", "dos", "probe", "r2l", "u2r"]


def synth_sequences(n=6000, seed=42):
    """Make class-separable synthetic flow sequences so the model can learn."""
    rng = np.random.default_rng(seed)
    X, y = [], []
    for _ in range(n):
        c = rng.integers(0, len(CLASSES))
        # each class gets a distinct mean signature + noise over the sequence
        base = rng.normal(loc=c * 1.5, scale=0.5, size=(SEQ_LEN, N_FEATURES))
        base[:, 0] += c                       # feature 0 trends with class
        base[:, 1] += np.sin(np.arange(SEQ_LEN)) * c
        X.append(base)
        y.append(c)
    return np.array(X, dtype="float32"), np.array(y)


def load_real(path):
    import pandas as pd
    df = pd.read_csv(path)
    # NOTE: adapt these column names to your NSL-KDD export.
    label_col = df.columns[-1]
    y = df[label_col].astype("category").cat.codes.values
    feats = df.select_dtypes(include="number").drop(columns=[label_col], errors="ignore").values
    # reshape flat features into (samples, SEQ_LEN, n) windows
    n = (len(feats) // SEQ_LEN) * SEQ_LEN
    X = feats[:n].reshape(-1, SEQ_LEN, feats.shape[1]).astype("float32")
    y = y[:n].reshape(-1, SEQ_LEN)[:, -1]
    return X, y


def build_model(n_features, n_classes):
    from tensorflow import keras
    from tensorflow.keras import layers
    return keras.Sequential([
        layers.Input(shape=(SEQ_LEN, n_features)),
        layers.LSTM(64, return_sequences=True),
        layers.Dropout(0.3),
        layers.LSTM(32),
        layers.Dropout(0.3),
        layers.Dense(32, activation="relu"),
        layers.Dense(n_classes, activation="softmax"),
    ])


def main(data, epochs):
    from tensorflow import keras
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import classification_report

    if data:
        X, y = load_real(data); n_classes = len(np.unique(y))
    else:
        X, y = synth_sequences(); n_classes = len(CLASSES)

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    model = build_model(X.shape[2], n_classes)
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    model.summary()
    model.fit(Xtr, ytr, validation_split=0.15, epochs=epochs, batch_size=64, verbose=2)

    loss, acc = model.evaluate(Xte, yte, verbose=0)
    print(f"\nTest accuracy: {acc:.2%}")
    preds = model.predict(Xte, verbose=0).argmax(1)
    names = CLASSES[:n_classes] if not data else [str(i) for i in range(n_classes)]
    print(classification_report(yte, preds, target_names=names, zero_division=0))

    model.save("ids_lstm.keras")
    print("Saved -> ids_lstm.keras")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=None, help="NSL-KDD CSV (optional)")
    ap.add_argument("--epochs", type=int, default=12)
    a = ap.parse_args()
    main(a.data, a.epochs)
