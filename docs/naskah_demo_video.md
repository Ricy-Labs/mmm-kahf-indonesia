# Naskah demo video (target 3 menit)

Rekam layar dashboard yang sudah live. Bicara santai, jangan baca mentah. Tiap bagian ditandai waktu kasar.

**0:00 - 0:20 | Pembuka (layar: judul dashboard + kotak kuning "data simulasi")**
"Halo, ini proyek Marketing Mix Modeling untuk brand simulasi Kahf, hasil kerja bareng Samuel sebagai Data Scientist dan saya sebagai AI Engineer. Tujuannya mengukur seberapa besar tiap channel marketing berkontribusi ke penjualan, tanpa tracking per orang. Datanya simulasi, jadi kita bisa membandingkan hasil model dengan jawaban yang benar."

**0:20 - 0:50 | Cara kerja singkat (layar: tab Limitasi & istilah, bagian Istilah)**
"Modelnya regresi Bayesian dengan PyMC-Marketing. Ada dua penyesuaian: adstock, karena efek iklan memudar pelan, dan saturasi, karena makin besar budget tambahan hasilnya makin kecil. Output-nya bukan satu angka, tapi rentang yang disebut interval kredibel."

**0:50 - 1:30 | Hasil share dan ROI (layar: tab Share kontribusi, lalu ROI)**
"Titik gelap adalah estimasi model, garisnya intervalnya, dan berlian kuning adalah nilai benar dari simulasi. Marketplace, TikTok, dan Influencer nilai benarnya tertangkap interval. TikTok intervalnya sangat lebar, jadi estimasinya belum bisa diandalkan."

**1:30 - 2:15 | Error analysis (layar: tab Estimasi vs benar)**
"Di sini kelihatan model belum sempurna. Total share media terbaca sekitar 10 poin lebih kecil dari sebenarnya, dan hampir semuanya dari Instagram dan Influencer. Dugaan kami, efek Instagram hampir konstan sepanjang tahun, jadi sulit dibedakan dari baseline. Dari empat kriteria kelayakan, dua lolos dan dua belum. Artinya peringkat antar-channel belum bisa dipercaya."

**2:15 - 2:40 | Perbandingan model (layar: tab Perbandingan model)**
"Kami mencoba tujuh varian. Yang dipilih multiplikatif dengan tren dan target_accept 0,97, karena diagnostiknya sehat dan paling akurat. Varian saturasi Hill tidak konvergen, jadi tidak dipakai."

**2:40 - 3:00 | Penutup (layar: tab Limitasi)**
"Dashboard ini hanya membaca hasil yang sudah disimpan, tidak fit ulang model, karena hosting gratis tidak cocok untuk MCMC. Kode dan cara menjalankan ulang ada di GitHub. Terima kasih."

## Sebelum rekam
- Angka di naskah dicek lagi ke dashboard live (naskah ini ditulis dari `docs/error_analysis.md` di branch Samuel).
- Kalau Samuel mengubah error analysis, sesuaikan bagian 1:30 - 2:15.
