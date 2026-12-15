#!/usr/bin/env bash
# Deploy dashboard ke Hugging Face Spaces (SDK Streamlit).
# Pakai:  bash scripts/deploy_space.sh <username-hf>/<nama-space>
# Syarat: sudah buat Space kosong (SDK: Streamlit) di huggingface.co/new-space,
#         dan punya token HF dengan akses write (huggingface.co/settings/tokens).
set -euo pipefail

SPACE="${1:?Isi dengan <username-hf>/<nama-space>}"
SRC="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"

git clone "https://huggingface.co/spaces/${SPACE}" "$TMP/space"
cd "$TMP/space"

mkdir -p app results docs
cp "$SRC/app/app.py" app/
cp "$SRC"/results/channel_results_*.csv "$SRC"/results/summary_*.json "$SRC/results/comparison_models.csv" results/
cp "$SRC/requirements.txt" .

# README Space = konfigurasi Hugging Face (berbeda dari README GitHub)
cat > README.md <<'EOF'
---
title: MMM Kahf Indonesia
emoji: 📊
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.50.0
app_file: app/app.py
pinned: false
---

Dashboard Marketing Mix Modeling untuk brand simulasi Kahf (data simulasi).
Kode lengkap: https://github.com/Ricy-Labs/mmm-kahf-indonesia
EOF

git add -A
git commit -m "Deploy dashboard MMM Kahf Indonesia" || echo "Tidak ada perubahan"
git push
echo "Selesai. Buka: https://huggingface.co/spaces/${SPACE}"
