# Laporan Naratif: Mengukur Kontribusi Channel Marketing dengan Marketing Mix Modeling

Laporan ini ditulis untuk pembaca non-teknis. Seluruh angka berasal dari **data simulasi**, bukan dari bisnis nyata, dan tidak berasal dari atau berafiliasi dengan brand mana pun. Detail teknis ada di `README.md`, `docs/asumsi.md`, dan `docs/error_analysis.md`.

## 1. Pertanyaan bisnis

Perusahaan makin sulit melacak pembeli satu per satu: cookie pihak ketiga hilang dan iOS membatasi pelacakan. Padahal budget marketing tetap harus dibagi ke beberapa channel, dan manajer perlu tahu mana yang benar-benar menambah penjualan.

Proyek ini menjawab dua pertanyaan:

1. Channel mana (influencer, Instagram, marketplace, TikTok, aktivasi offline) yang paling berkontribusi terhadap penjualan?
2. Budget channel mana yang sebaiknya ditambah atau dikurangi?

Pendekatannya adalah Marketing Mix Modeling (MMM): membaca hubungan antara pengeluaran iklan harian dan penjualan harian dari data agregat, tanpa melacak individu.

## 2. Data dan asumsi

Data perusahaan yang nyata bersifat rahasia, jadi kami membuat **data simulasi harian untuk tahun 2025** (365 hari) bagi sebuah brand skincare pria. Keuntungannya: kami tahu jawaban yang benar, sehingga bisa menguji apakah model mampu menemukannya kembali.

Data memuat pengeluaran harian lima channel, penjualan harian, dan faktor yang memengaruhi penjualan di luar iklan: Ramadan (1-30 Maret), Harbolnas (10-16 Desember), periode gajian (tanggal 25 sampai 1), akhir pekan, dan penjualan kompetitor. Tanggal Ramadan dan Harbolnas bersumber dari penetapan Kemenag dan jadwal idEA.

Besar efek tiap faktor adalah **asumsi tim**, bukan hasil riset. Rinciannya ada di `docs/asumsi.md`.

## 3. Pendekatan, versi sederhana

Model mempelajari hubungan pengeluaran dan penjualan dengan dua penyesuaian yang masuk akal secara bisnis:

- **Efek iklan bertahan beberapa hari (adstock).** Iklan yang tayang hari ini masih memengaruhi penjualan besok dan lusa, dengan pengaruh yang memudar pelan.
- **Hasil tambahan makin kecil (saturation).** Menaikkan budget dua kali lipat tidak menggandakan penjualan, karena audiens mulai jenuh.

Modelnya Bayesian, sehingga hasilnya bukan satu angka pasti, melainkan **rentang dengan tingkat keyakinan** (interval kredibel 94%). Rentang yang sempit berarti model cukup yakin, rentang yang lebar berarti model belum bisa memastikan.

Kami mencoba tujuh varian model, lalu memilih yang paling akurat dengan diagnostik statistik yang sehat: **model multiplikatif dengan komponen tren** (penjualan memang naik sepanjang tahun).

## 4. Temuan

**Model sehat secara statistik.** Sampling berjalan tanpa masalah (0 divergences, r_hat 1,005, ESS minimum 515). Model juga mengikuti pola penjualan dengan baik pada data yang dipakai untuk melatihnya (R² 0,945, rata-rata kesalahan sekitar 2,1%). Angka ini diukur pada data latih, jadi tidak membuktikan prediksi di data baru.

**Total kontribusi iklan terbaca terlalu kecil.** Model memperkirakan iklan menyumbang 31,9% penjualan, padahal yang sebenarnya 39,5% sampai 41,9% (tergantung apakah efek musim ikut dihitung), selisih sekitar 8 sampai 10 poin.

| Channel | Kontribusi benar | Estimasi model (rentang 94%) | Jawaban benar di dalam rentang? |
|---|---|---|---|
| Influencer | 12,4% | 8,4% (2,3 - 16,1) | Ya |
| Instagram | 8,2% | 2,7% (0,03 - 6,1) | Tidak |
| Marketplace | 10,2% | 11,0% (4,8 - 18,5) | Ya |
| TikTok | 9,2% | 8,8% (0,03 - 22,0) | Ya, tapi rentangnya sangat lebar |
| Aktivasi offline | 1,9% | 1,0% (0,4 - 1,5) | Tidak (tipis) |

**Sekitar 94% dari selisih total berasal dari dua channel:** Instagram dan influencer. Efek harian keduanya hampir konstan sepanjang tahun, sehingga sulit dibedakan dari penjualan dasar. Hasil Instagram paling meleset: ROI-nya terbaca 0,8 padahal sebenarnya 2,5.

**Menambahkan komponen tren memperbaiki hasil.** Rata-rata kesalahan kontribusi per channel turun dari 3,7 ke 2,3 poin, dan estimasi marketplace yang tadinya terlalu tinggi menjadi hampir tepat (+0,7 poin).

**Dari empat kriteria kelayakan kami, dua lolos dan dua belum:** diagnostik sehat dan urutan ROI channel ekstrem lolos, sedangkan jumlah channel yang jawaban benarnya masuk rentang (3 dari 5, target minimal 4) dan kedekatan total kontribusi (selisih lebih dari 5 poin, target maksimal 5) belum.

## 5. Rekomendasi

Berdasarkan hasil ini, kesimpulannya sengaja dibuat hati-hati:

1. **Marketplace adalah satu-satunya channel dengan bukti cukup kuat.** ROI-nya di atas 1 (rentang 1,2 - 4,6), jadi mempertahankannya masuk akal.
2. **Jangan menggeser budget antara Instagram, influencer, dan TikTok berdasarkan model ini.** Rentang TikTok terlalu lebar, dan hasil Instagram meleset jauh sehingga rekomendasi "kurangi Instagram" akan keliru.
3. **Perlakukan hasil model sebagai arah awal, bukan keputusan akhir.** Peringkat antar-channel belum bisa dipercaya.
4. **Sebelum keputusan budget besar di bisnis nyata,** uji langsung lewat eksperimen kecil (misalnya menaikkan atau menghentikan satu channel selama beberapa minggu di satu wilayah) untuk mengkalibrasi model.

## 6. Limitasi dan langkah berikutnya

**Limitasi**

- **Data simulasi.** Hasil mencerminkan asumsi yang kami tanam, bukan perilaku pasar sebenarnya.
- **Bukan bukti sebab-akibat.** Model menemukan pola dari data historis, selalu ada ketidakpastian.
- **Satu tahun data.** Ramadan dan Harbolnas hanya muncul sekali, sehingga efek musiman sulit dipisahkan dari efek channel.
- **Channel yang berjalan konstan sepanjang tahun** sulit dipisahkan dari penjualan dasar. Ini masalah umum di MMM, dan dugaan penyebab utama Instagram dan influencer meleset. Dugaan ini konsisten dengan data tetapi belum teruji.
- **Struktur simulasi dan model tidak identik** (bentuk saturasi dan efek musim berbeda), sehingga parameter yang ditemukan tidak akan persis sama dengan yang ditanam.

**Langkah berikutnya**

- Simulasi dengan variasi pengeluaran yang lebih besar, untuk menguji dugaan di atas secara langsung.
- Data lebih dari satu tahun, supaya efek musiman lebih mudah diidentifikasi.
- Memperbaiki varian model dengan saturasi Hill, yang belum konvergen.
- Pengujian dengan data nyata dan eksperimen untuk kalibrasi.
