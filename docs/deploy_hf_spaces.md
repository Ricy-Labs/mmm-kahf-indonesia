# Deploy dashboard ke Hugging Face Spaces

1. Buat akun di huggingface.co, lalu **New Space**: SDK **Streamlit**, hardware **CPU basic (gratis)**, visibility **Public**.
2. Buat token di Settings > Access Tokens, tipe **Write**.
3. Jalankan dari root repo:
   ```bash
   bash scripts/deploy_space.sh <username-hf>/<nama-space>
   ```
   Saat git minta login: username = username HF, password = token tadi.
4. Tunggu build selesai (sekitar 1-3 menit), lalu buka `https://huggingface.co/spaces/<username-hf>/<nama-space>`.
5. Tempel link Space ke README GitHub (bagian atas) dan ke repo "About".

Yang ikut ter-upload hanya `app/app.py`, `requirements.txt`, dan isi `results/` (CSV dan JSON). Tidak ada data mentah atau model yang di-upload.

## Update setelah ada perubahan
Jalankan ulang script yang sama. Script clone Space, menimpa file, lalu push.

## Cek sebelum deploy
- `streamlit run app/app.py` jalan lokal tanpa error, kedua pilihan pembanding (dengan/tanpa musim) dicoba.
- Semua klaim di teks dashboard sesuai `docs/error_analysis.md`.
