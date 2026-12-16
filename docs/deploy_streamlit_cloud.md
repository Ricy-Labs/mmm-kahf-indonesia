# Deploy dashboard ke Streamlit Community Cloud

Dashboard hanya membaca file di `results/`, jadi tidak perlu token, secret, atau fit ulang model.

## Deploy pertama
1. Buka https://share.streamlit.io dan login dengan akun GitHub pemilik repo.
2. **Create app** > **Deploy a public app from GitHub**.
3. Isi:
   - Repository: `Ricy-Labs/mmm-kahf-indonesia`
   - Branch: `main`
   - Main file path: `app/app.py`
   - App URL: `mmm-kahf-indonesia`
4. **Deploy**. Build sekitar 2-5 menit. Dependency dibaca dari `requirements.txt` di root repo.

## Update
Setiap push ke branch yang dipilih otomatis memperbarui app. Kalau hasil model berubah (`results/*.csv`), commit file barunya.

## Pindah branch
Di dashboard https://share.streamlit.io, buka menu app > **Settings** > ubah **Branch**.

## Catatan
- App di paket gratis bisa "tidur" kalau lama tidak dibuka. Buka linknya dulu dan tunggu bangun sebelum demo atau rekam video.
- Hugging Face Spaces gratis tidak dipakai: akun gratis hanya dapat Space Gradio di ZeroGPU, sedangkan CPU Basic dan Docker perlu PRO.
