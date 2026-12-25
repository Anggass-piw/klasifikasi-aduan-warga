# klasifikasi-aduan-warga

Klasifikasi aduan warga (Lapor!) ke kategori jalan rusak, sampah, penerangan, air bersih, banjir, keamanan, lainnya: preprocessing Indonesia, TF-IDF + LinearSVC, dan API FastAPI.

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
