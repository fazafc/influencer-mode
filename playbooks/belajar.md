# Loop belajar

Jalankan saat pengguna berkata "belajar lagi", "cek akun acuan", atau memberi akun baru. Ritme yang disarankan: seminggu sekali.

1. **Rekam.** Buka akun publik di browser. Catat semua postingan akun itu yang tampil, sekitar 12 sampai 24, termasuk yang gagal, dalam `observasi.csv` di folder brand privat: kode, tanggal, format, hook sampul, mekanisme, jenis, CTA, suka, komentar. Metrik yang tidak tampil dikosongkan. Postingan akun lain di grid (kolaborasi) tidak dihitung. Jangan melewati halaman login atau mengambil data massal.
2. **Lihat isinya.** Buka seluruh slide dari 2 postingan terkuat dan 2 yang terlemah. Catat tugas setiap slide.
3. **Hitung.** `python3 scripts/belajar.py referensi <folder brand>/observasi.csv`. Isi label `mekanisme` dan `jenis` tanpa melihat angka, kalau bisa oleh agen terpisah. Hanya baris POLA yang boleh disebut pola dalam sampel, bukan bukti sebab-akibat; BELUM TERBUKTI dan DUGAAN adalah bahan uji. Jika observasi saling bergantung, hasil uji acak tidak boleh disebut bukti inferensial. Postingan berumur kurang dari 7 hari masih bertambah; yang disematkan mendapat paparan lebih.
4. **Kunci hipotesis sebelum tayang.** "Kalau [satu variabel] diubah, [satu metrik] naik, karena [mekanisme]." Salin `data/eksperimen.csv` ke folder brand, isi `metrik` sekarang. Metrik tidak boleh diganti setelah hasilnya terlihat.
   Tulis juga tebakan "atas" atau "bawah" median akun di `<folder brand>/tebakan.csv` (kolom `kode,ditebak,terbit,tebakan,hasil`; tanggal ISO 8601) sebelum tayang. Nilai dengan `belajar.py tebakan <folder brand>/tebakan.csv` setelah hari ke-7; skor tebakan hanya diagnostik, dan uji koin hanya bermakna bagi percobaan independen.
5. **Tayangkan bergantian.** Satu variabel berbeda, topik dan jam setara. Pengguna yang menerbitkan.
6. **Ukur di 48 jam (sinyal awal) dan hari ke-7 (evaluasi)** dari Insights dengan umur observasi sebanding. Pakai snapshot terpisah; jangan campur data keduanya. Lalu di hari ke-7 `python3 scripts/belajar.py eksperimen <folder brand>/eksperimen.csv`.
   Cara membaca Insights akun sendiri (pengguna yang login; hanya baca):
   - Catat tepat di hari ke-7. Pada postingan lama, angka Penonton bisa lebih kecil dari akun yang berinteraksi. Kalau begitu, jangan dipakai sebagai jangkauan.
   - Pisahkan tayangan dari Profil dan dari Beranda. Yang disematkan menumpuk tayangan dari Profil, jadi tayangan total bukan tanda viral.
   - Untuk dikenal orang baru, lihat interaksi bukan pengikut dan bagikan. Suka terutama datang dari pengikut lama.
   - Bandingkan yang disematkan terpisah dari yang lain, juga iklan.
   - Suka yang disembunyikan tetap terlihat di sini.
7. **Jelaskan angkanya.** Sebelum percaya UNGGUL, singkirkan: iklan, kolaborasi, disematkan, dibagikan akun besar, isu yang sedang ramai, jam tayang, dan topik yang memang lebih populer.
8. **Pertahankan atau kembalikan.** UNGGUL dan tidak ada penjelasan lain: simpan di `pelajaran` pada `brand.json` dengan tanggal dan jumlah data. Selain itu, kembali ke versi lama. Jangan menumpuk perubahan yang belum teruji.
9. **Kalau mentok.** Dua ide dengan asumsi sama gagal: tulis asumsinya dan uji asumsi itu, bukan membuat versi ketiga. Coba kategori lain: format, topik, atau penonton.

## Koreksi menjadi aturan

- Setelah pengguna mengoreksi naskah, catat di `pelajaran`: sebelum, sesudah, alasannya.
- Koreksi yang sama untuk kedua kali menjadi `aturan` di `brand.json`: `{"pola": "\\bsaya\\b", "ganti": "Pakai aku."}`. `cek_konten.py naskah.md brand.json` akan menolaknya. Uji bahwa aturan itu gagal pada naskah yang salah dulu.
- Yang tidak bisa diperiksa skrip tetap di `pelajaran`. Buang yang hanya berlaku sekali atau sudah dibantah pengguna.

Data akun sendiri selalu mengalahkan data akun acuan.
