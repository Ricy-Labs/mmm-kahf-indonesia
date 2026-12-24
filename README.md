# mmm-kahf-indonesia
Marketing Mix Modeling untuk brand skincare pria (Kahf) di konteks Indonesia. Data simulasi, model Bayesian, dashboard Streamlit.

**Demo live:** https://mmm-kahf-indonesia.streamlit.app

**Laporan naratif:** [docs/laporan_naratif.md](docs/laporan_naratif.md)



## Sumber Data & Asumsi

### Data simulasi
Proyek ini memakai **data simulasi** (periode 1 Jan - 31 Des 2025, frekuensi
harian), bukan data marketing riil, karena data spend perusahaan bersifat
rahasia. Karena itu, hasil model **tidak boleh dibaca sebagai temuan tentang
bisnis nyata**. Fungsinya untuk menunjukkan alur kerja MMM dan menguji apakah
model mampu menemukan kembali parameter yang sengaja ditanam di data.
Data ini sepenuhnya simulasi dan tidak berasal dari, atau berafiliasi dengan, brand mana pun.

### Flag kalender
Variabel kontrol kalender dibuat dari referensi publik:

| Variabel | Definisi | Sumber / dasar |
|---|---|---|
| `ramadan_flag` | 1 - 30 Maret 2025 | Penetapan awal Ramadan oleh Kemenag dan SKB libur nasional (Idul Fitri 31 Maret 2025) |
| `harbolnas_flag` | 10 - 16 Desember 2025 (puncak 12.12) | Jadwal resmi Harbolnas 2025 dari idEA dan Kemenkomdigi |
| `payday_flag` | Tanggal 25 sampai tanggal 1 bulan berikutnya | Keputusan tim: konsumsi cenderung naik di sekitar gajian dan awal bulan |
| `weekend_flag` | Sabtu dan Minggu | Belanja online cenderung naik di akhir pekan |

### Asumsi efek (parameter simulasi)
Besaran efek Ramadan, Harbolnas, payday, dan akhir pekan, serta kecepatan adstock dan
saturasi tiap channel, adalah **asumsi tim**, bukan hasil riset atau
pengukuran. Nilainya didokumentasikan di `docs/asumsi.md` beserta alasannya,
dan dapat diubah di `src/config.py`.

## Limitasi

- **Bukan inferensi kausal.** Model mempelajari pola dari data historis, jadi
  selalu ada ketidakpastian statistik. Hasil dilaporkan sebagai rentang
  (credible interval), bukan satu angka pasti.
- **Data simulasi.** Pola yang ditemukan model mencerminkan asumsi yang kami
  tanam, bukan perilaku pasar sebenarnya.
- **Periode hanya satu tahun.** Ramadan dan Harbolnas muncul satu kali, sehingga
  efek musiman sulit dipisahkan dari tren atau efek channel yang kebetulan
  naik pada waktu yang sama.
- **Kualitas hasil bergantung pada variabel kontrol.** Faktor yang tidak
  dimasukkan ke model (misalnya promo dan diskon, atau kondisi ekonomi) dapat
  menggeser kontribusi channel secara keliru.
- **Struktur simulasi dan model tidak identik.** Simulasi memakai saturasi Hill
  dan efek musim multiplikatif, sedangkan model memakai saturasi logistik dan
  efek aditif, sehingga parameter yang ditemukan model tidak akan persis sama
  dengan yang ditanam.


## Bagian Teknis

### Arsitektur

```
src/simulate_data.py ──► data/raw/*.csv        (data simulasi + flag kalender)
                              │
src/data_loader.py  ──► src/modeling.py        (PyMC-Marketing: adstock + saturasi + kontrol + tren)
                              │
scripts/run_experiments.py ──► results/*.csv, *.json   (share, ROI, HDI 94%, diagnostik)
scripts/build_tables.py    ──► results/comparison_models.csv
                              │
app/app.py (Streamlit) ◄──────┘   dashboard HANYA membaca CSV/JSON, tidak ada sampling
```

| Folder | Isi |
|---|---|
| `src/` | Konfigurasi (`config.py`), simulasi data, loader, transformasi adstock/saturasi, helper fit dan evaluasi model |
| `scripts/` | Fit ulang model dan merangkum hasil |
| `notebooks/` | EDA (Samuel), model pertama, refit + backtest (Ricy) |
| `results/` | Hasil tiap varian model. Model final: `multiplicative_trend_ta97` |
| `app/` | Dashboard Streamlit |
| `docs/` | Asumsi simulasi, error analysis, laporan naratif, panduan deploy, naskah demo |

**Kenapa dashboard tidak fit ulang model?** Sampling MCMC butuh sekitar 5 menit di mesin biasa dan terlalu berat untuk CPU gratis. Hosting gratis
tidak cocok untuk itu, jadi model di-fit sekali di Colab/lokal, hasilnya disimpan sebagai CSV,
dan dashboard hanya menampilkannya.

### Menjalankan dashboard

```bash
pip install -r requirements.txt
streamlit run app/app.py
```

### Menjalankan ulang model (opsional)

```bash
pip install -r requirements-model.txt
python -m scripts.run_experiments --mode multiplicative --trend 1 --target_accept 0.97 --suffix _ta97
python -m scripts.build_tables
```

Fit model final butuh sekitar 5 menit (2 chain, 1000 draws). Hasilnya menimpa file di `results/`.

### Deploy

Dashboard di-host gratis di Streamlit Community Cloud, langsung dari repo ini (branch `main`, file `app/app.py`).
Rencana awal memakai Hugging Face Spaces, tetapi opsi gratis di sana berubah, jadi kami memakai Streamlit Community Cloud.
Langkah lengkapnya ada di `docs/deploy_streamlit_cloud.md`.
