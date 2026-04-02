"""
model.py - Model training, saving, and prediction logic
AI-Based Crop & Fertilizer Recommendation System

Run this file directly once to generate model.pkl:
    python model.py
"""

import os
import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ─────────────────────────────────────────────
# Path configuration
# ─────────────────────────────────────────────
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")


# ─────────────────────────────────────────────
# Synthetic training data generator
# (Replace with real dataset like Kaggle Crop Recommendation Dataset)
# ─────────────────────────────────────────────
CROP_PROFILES = {
    #              N      P      K    Temp    Hum     pH    Rain
    "rice":       (80,   40,   40,   25.0,   82.0,  6.5,  200),
    "maize":      (75,   55,   35,   22.0,   65.0,  6.0,   85),
    "chickpea":   (40,   67,   80,   18.0,   16.0,  7.2,   72),
    "kidneybeans":(20,   65,   20,   20.0,   21.0,  5.7,  105),
    "pigeonpeas": (20,   67,   20,   28.0,   48.0,  6.0,  150),
    "mothbeans":  (21,   47,   45,   28.0,   53.0,  6.9,   51),
    "mungbean":   (21,   47,   45,   28.5,   85.0,  6.7,   55),
    "blackgram":  (40,   67,   19,   29.0,   65.0,  7.0,   70),
    "lentil":     (19,   67,   19,   18.0,   65.0,  6.5,   46),
    "pomegranate":(18,   18,   40,   22.0,   90.0,  6.5,  107),
    "banana":     (100,  82,   50,   27.0,   80.0,  6.0,  105),
    "mango":      (20,   27,   30,   31.0,   50.0,  6.5,   95),
    "grapes":     (23,   132, 200,   23.0,   81.0,  6.0,   69),
    "watermelon": (99,   17,   50,   25.0,   85.0,  6.5,   51),
    "muskmelon":  (100,  17,   50,   28.0,   92.0,  6.5,   25),
    "apple":      (21,   134, 200,   21.0,   92.0,  5.8,  113),
    "orange":     (20,   16,   10,   22.0,   92.0,  7.0,  110),
    "papaya":     (50,   59,   50,   33.0,   92.0,  6.7,  143),
    "coconut":    (21,   16,   30,   27.0,   94.0,  5.9,  176),
    "cotton":     (118,  46,   20,   24.0,   80.0,  6.8,   80),
    "jute":       (78,   46,   40,   24.0,   80.0,  6.5,  175),
    "coffee":     (101,  28,   29,   25.0,   58.0,  6.8,  158),
}

NOISE = {
    # N,   P,   K,  Temp, Hum, pH, Rain
    "std": [15,  12,  12,   2.5, 8.0, 0.5,  30]
}


def _generate_synthetic_dataset(samples_per_crop: int = 200) -> pd.DataFrame:
    """Generate a synthetic crop dataset based on agronomic profiles."""
    rng = np.random.default_rng(42)
    rows = []
    std = NOISE["std"]
    for crop, (n, p, k, temp, hum, ph, rain) in CROP_PROFILES.items():
        for _ in range(samples_per_crop):
            row = {
                "N":         max(0,   n    + rng.normal(0, std[0])),
                "P":         max(0,   p    + rng.normal(0, std[1])),
                "K":         max(0,   k    + rng.normal(0, std[2])),
                "temperature": max(5, temp + rng.normal(0, std[3])),
                "humidity":  np.clip(hum  + rng.normal(0, std[4]), 10, 100),
                "ph":        np.clip(ph   + rng.normal(0, std[5]),  3,  10),
                "rainfall":  max(10,  rain + rng.normal(0, std[6])),
                "label":     crop,
            }
            rows.append(row)
    return pd.DataFrame(rows)


# ─────────────────────────────────────────────
# Training pipeline
# ─────────────────────────────────────────────
def train_and_save_model(model_path: str = MODEL_PATH) -> float:
    """
    Train a RandomForest model and persist it to disk.
    Returns test-set accuracy.

    Replace _generate_synthetic_dataset() with pd.read_csv("Crop_recommendation.csv")
    if you have the real Kaggle dataset.
    """
    print("⏳  Generating dataset …")
    df = _generate_synthetic_dataset(samples_per_crop=250)

    feature_cols = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
    X = df[feature_cols].values
    y = df["label"].values

    le = LabelEncoder()
    y_enc = le.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y_enc, test_size=0.15, random_state=42, stratify=y_enc
    )

    print("🌲  Training RandomForestClassifier …")
    clf = RandomForestClassifier(
        n_estimators=200,
        max_depth=None,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
    )
    clf.fit(X_train, y_train)

    acc = accuracy_score(y_test, clf.predict(X_test))
    print(f"✅  Test accuracy: {acc:.2%}")

    bundle = {"model": clf, "label_encoder": le, "features": feature_cols}
    with open(model_path, "wb") as f:
        pickle.dump(bundle, f)
    print(f"💾  Model saved → {model_path}")
    return acc


# ─────────────────────────────────────────────
# Prediction API
# ─────────────────────────────────────────────
def load_model(model_path: str = MODEL_PATH) -> dict:
    """Load model bundle from disk. Trains automatically if not found."""
    if not os.path.exists(model_path):
        print("Model not found — training now …")
        train_and_save_model(model_path)
    with open(model_path, "rb") as f:
        return pickle.load(f)


def predict_crop(feature_array: list, model_bundle: dict) -> str:
    """
    Predict the best crop for given soil/environmental features.

    Parameters
    ----------
    feature_array : list  [[N, P, K, temp, humidity, ph, rainfall]]
    model_bundle  : dict  loaded via load_model()

    Returns
    -------
    str  crop name (lower-case)
    """
    clf = model_bundle["model"]
    le  = model_bundle["label_encoder"]
    pred_enc = clf.predict(np.array(feature_array))
    return le.inverse_transform(pred_enc)[0]


def predict_proba_top3(feature_array: list, model_bundle: dict) -> list[tuple[str, float]]:
    """Return top-3 crop predictions with probabilities."""
    clf = model_bundle["model"]
    le  = model_bundle["label_encoder"]
    probs = clf.predict_proba(np.array(feature_array))[0]
    top3_idx = np.argsort(probs)[::-1][:3]
    return [(le.inverse_transform([i])[0], float(probs[i])) for i in top3_idx]


# ─────────────────────────────────────────────
# Standalone training entry point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    acc = train_and_save_model()
    print(f"\nDone! Accuracy = {acc:.2%}")
