# klasifikasi-aduan-warga

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Digital%2C%20NLP%20%26%20Keamanan-A855F7?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Klasifikasi aduan warga (Lapor!) ke kategori jalan rusak, sampah, penerangan, air bersih, banjir, keamanan, lainnya: preprocessing Indonesia, TF-IDF + LinearSVC, dan API FastAPI.

![Preview klasifikasi-aduan-warga](assets/preview.png)

## Struktur Proyek

```
klasifikasi-aduan-warga/
├── .gitignore
├── requirements.txt
├── data/
│   ├── lapor_samples.csv
├── models/
├── src/
│   ├── api.py
│   ├── preprocess_id.py
│   ├── train_svm.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/train_svm.py
python src/api.py  # demo CLI
uvicorn src.api:app --port 8000  # server API
```

Model tersimpan di `models/svm_aduan.joblib`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
