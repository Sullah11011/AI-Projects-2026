"""
train.py — Depression-signal text classifier (screening aid, NOT a diagnosis).

Runnable baseline: TF-IDF + Logistic Regression on a small bundled sample.
For real results, fine-tune a transformer (RoBERTa) on a properly consented,
de-identified clinical/forum dataset — see README.

⚠️ This is an educational screening aid only and must never be used for
   clinical diagnosis or crisis triage.
"""
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

MODEL_PATH = "depression_model.joblib"

# Tiny illustrative sample. 1 = depression signal, 0 = no signal.
SAMPLES = [
    ("I feel hopeless and nothing brings me joy anymore", 1),
    ("I can't sleep and I'm exhausted all the time", 1),
    ("Everything feels pointless lately", 1),
    ("I don't see the point in getting out of bed", 1),
    ("I feel so alone even around people", 1),
    ("I keep crying for no reason", 1),
    ("I'm worthless and a burden to everyone", 1),
    ("I lost interest in things I used to love", 1),
    ("I'm so tired of feeling empty", 1),
    ("Nothing matters anymore and I feel numb", 1),
    ("Had a great workout this morning, feeling strong", 0),
    ("Looking forward to the weekend trip with friends", 0),
    ("Just finished a fun project at work, pretty proud", 0),
    ("The weather is lovely, went for a nice walk", 0),
    ("Excited to start learning a new language", 0),
    ("Cooked a delicious dinner and relaxed tonight", 0),
    ("Caught up with family today, it was wonderful", 0),
    ("Feeling motivated and ready for the week", 0),
    ("Enjoyed a good book and a cup of coffee", 0),
    ("Grateful for a productive and happy day", 0),
    # --- additional samples for a more stable demo ---
    ("I feel like a failure and can't do anything right", 1),
    ("There's a heavy weight on my chest that won't lift", 1),
    ("I don't enjoy anything the way I used to", 1),
    ("I just want to sleep and never wake up to this", 1),
    ("I feel disconnected from everyone around me", 1),
    ("My motivation is completely gone these days", 1),
    ("I can't stop the negative thoughts in my head", 1),
    ("Some days getting up feels impossible", 1),
    ("I feel empty and hollow inside", 1),
    ("Nothing I do seems to matter to anyone", 1),
    ("Started a new hobby and I'm really enjoying it", 0),
    ("Met up with old friends, laughed all evening", 0),
    ("Proud of finishing the marathon today", 0),
    ("The garden is blooming and it makes me smile", 0),
    ("Got a promotion at work, feeling accomplished", 0),
    ("Relaxing weekend, recharged and content", 0),
    ("Learning guitar has been so much fun", 0),
    ("Had a heartfelt chat with my mentor, felt seen", 0),
    ("Planning a holiday and I'm genuinely excited", 0),
    ("Cooked with the kids, such a joyful afternoon", 0),
]


def build_pipeline() -> Pipeline:
    return Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1, stop_words="english")),
        ("clf", LogisticRegression(max_iter=1000, class_weight="balanced")),
    ])


def main():
    df = pd.DataFrame(SAMPLES, columns=["text", "label"])
    X_tr, X_te, y_tr, y_te = train_test_split(
        df.text, df.label, test_size=0.3, random_state=1, stratify=df.label)
    pipe = build_pipeline()
    pipe.fit(X_tr, y_tr)
    preds = pipe.predict(X_te)
    print(f"Accuracy: {accuracy_score(y_te, preds):.0%}")
    print(classification_report(y_te, preds, target_names=["no-signal", "depression-signal"],
                                zero_division=0))
    # refit on all data for the demo model
    pipe.fit(df.text, df.label)
    joblib.dump(pipe, MODEL_PATH)
    print(f"Saved -> {MODEL_PATH}")


if __name__ == "__main__":
    main()
