"""API klasifikasi aduan warga (FastAPI) + demo CLI saat dijalankan langsung."""
import sys
from pathlib import Path
import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from preprocess_id import clean_text

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="Klasifikasi Aduan Warga API", version="1.0")
_BUNDLE = None


def load_bundle(path=ROOT / "models/svm_aduan.joblib"):
    global _BUNDLE
    if _BUNDLE is None:
        _BUNDLE = joblib.load(path)
    return _BUNDLE


def predict(text, bundle=None):
    bundle = bundle or load_bundle()
    pipe = bundle["pipeline"]
    pred = pipe.predict([text])[0]
    scores = pipe.decision_function([text])[0]
    classes = list(pipe.classes_)
    order = scores.argsort()[::-1]
    top = [{"kategori": classes[i], "skor": round(float(scores[i]), 3)} for i in order[:3]]
    return {"text": text, "kategori": str(pred), "top3": top, "clean_text": clean_text(text)}


class AduanIn(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/klasifikasi")
def klasifikasi(payload: AduanIn):
    if not payload.text.strip():
        raise HTTPException(status_code=400, detail="text wajib diisi")
    return predict(payload.text)


if __name__ == "__main__":
    samples = [
        "Lampu jalan di RT 05 sudah seminggu mati, malam gelap sekali",
        "Sampah menumpuk di depan pasar dan tidak diangkut tiga hari",
        "Jalan berlubang parah di depan sekolah, sudah banyak motor jatuh",
        "Air keran di rumah warga tidak mengalir sejak dua hari lalu",
    ]
    for s in samples:
        r = predict(s)
        print(f"{r['kategori']:15s} | {s}")
    print("Jalankan server: uvicorn src.api:app --port 8000")
