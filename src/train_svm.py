"""Latih pengklasifikasi kategori aduan warga: TF-IDF + LinearSVC."""
import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC
from sklearn.feature_extraction.text import TfidfVectorizer
from preprocess_id import clean_text

ROOT = Path(__file__).resolve().parents[1]


def build_pipeline():
    return Pipeline([
        ("tfidf", TfidfVectorizer(preprocessor=clean_text, ngram_range=(1, 2), min_df=2, sublinear_tf=True)),
        ("svm", LinearSVC(C=1.5, class_weight="balanced")),
    ])


def train(seed=42, test_size=0.2):
    df = pd.read_csv(ROOT / "data/lapor_samples.csv")
    Xtr, Xte, ytr, yte = train_test_split(df["text"], df["category"], test_size=test_size, random_state=seed, stratify=df["category"])
    pipe = build_pipeline().fit(Xtr, ytr)
    pred = pipe.predict(Xte)
    cv = cross_val_score(build_pipeline(), df["text"], df["category"], cv=5, scoring="f1_macro")
    metrics = {"accuracy": round(float(accuracy_score(yte, pred)), 4),
               "f1_macro": round(float(f1_score(yte, pred, average="macro")), 4),
               "f1_macro_cv5": round(float(cv.mean()), 4),
               "report": classification_report(yte, pred, output_dict=True),
               "categories": sorted(df["category"].unique().tolist()), "n": int(len(df))}
    (ROOT / "models").mkdir(exist_ok=True)
    joblib.dump({"pipeline": pipe, "categories": metrics["categories"]}, ROOT / "models/svm_aduan.joblib")
    (ROOT / "models/metrics.json").write_text(json.dumps(metrics, indent=2))
    return pipe, metrics


if __name__ == "__main__":
    pipe, m = train()
    print("akurasi:", m["accuracy"], "| F1 makro:", m["f1_macro"], "| CV F1:", m["f1_macro_cv5"])
    print("kategori:", m["categories"])
