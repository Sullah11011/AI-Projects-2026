"""
train_cnn.py — Brain-tumor MRI classifier (CNN).

⚠️ Research/educational use only — NOT a medical device.

Demo mode generates synthetic images so the full pipeline runs without data.
For real results, point --data at a folder of class subdirectories:
    data/
      glioma/   meningioma/   pituitary/   no_tumor/

Usage:
    python train_cnn.py                      # synthetic demo
    python train_cnn.py --data data/ --epochs 20
"""
import argparse
import numpy as np

IMG = 64
CLASSES = ["no_tumor", "glioma", "meningioma", "pituitary"]


def synth_images(n_per=300, seed=42):
    """Synthetic grayscale 'scans' with class-distinct blobs so a CNN can learn."""
    rng = np.random.default_rng(seed)
    X, y = [], []
    for ci, _ in enumerate(CLASSES):
        for _ in range(n_per):
            img = rng.normal(0.2, 0.05, (IMG, IMG, 1)).clip(0, 1)
            if ci > 0:  # tumor classes get a bright blob in a class-specific region
                cx, cy = [(16, 16), (48, 16), (32, 48)][ci - 1]
                yy, xx = np.ogrid[:IMG, :IMG]
                mask = (xx - cx) ** 2 + (yy - cy) ** 2 < (8 + ci) ** 2
                img[mask] = np.clip(img[mask] + 0.6, 0, 1)
            X.append(img); y.append(ci)
    X = np.array(X, dtype="float32"); y = np.array(y)
    idx = rng.permutation(len(X))
    return X[idx], y[idx]


def build_model(n_classes):
    from tensorflow import keras
    from tensorflow.keras import layers
    return keras.Sequential([
        layers.Input((IMG, IMG, 1)),
        layers.Conv2D(32, 3, activation="relu"), layers.MaxPooling2D(),
        layers.Conv2D(64, 3, activation="relu"), layers.MaxPooling2D(),
        layers.Conv2D(64, 3, activation="relu"), layers.GlobalAveragePooling2D(),
        layers.Dense(64, activation="relu"), layers.Dropout(0.4),
        layers.Dense(n_classes, activation="softmax"),
    ])


def load_folder(path, epochs):
    """Train from an image folder with augmentation (real-data path)."""
    from tensorflow import keras
    aug = keras.preprocessing.image.ImageDataGenerator(
        rescale=1/255., rotation_range=15, zoom_range=0.1,
        width_shift_range=0.1, height_shift_range=0.1, validation_split=0.2)
    common = dict(target_size=(IMG, IMG), color_mode="grayscale", class_mode="sparse", batch_size=32)
    tr = aug.flow_from_directory(path, subset="training", **common)
    va = aug.flow_from_directory(path, subset="validation", **common)
    model = build_model(tr.num_classes)
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(tr, validation_data=va, epochs=epochs)
    model.save("brain_tumor_cnn.keras")
    print("Saved -> brain_tumor_cnn.keras")


def main(data, epochs):
    if data:
        load_folder(data, epochs); return
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import classification_report
    X, y = synth_images()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    model = build_model(len(CLASSES))
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    model.summary()
    model.fit(Xtr, ytr, validation_split=0.15, epochs=epochs, batch_size=64, verbose=2)
    acc = model.evaluate(Xte, yte, verbose=0)[1]
    print(f"\nTest accuracy: {acc:.2%}")
    preds = model.predict(Xte, verbose=0).argmax(1)
    print(classification_report(yte, preds, target_names=CLASSES, zero_division=0))
    model.save("brain_tumor_cnn.keras")
    print("Saved -> brain_tumor_cnn.keras")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=None, help="folder of class subdirectories")
    ap.add_argument("--epochs", type=int, default=15)
    a = ap.parse_args()
    main(a.data, a.epochs)
