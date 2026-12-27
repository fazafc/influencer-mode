# Loop belajar

Jalankan saat pengguna berkata "belajar lagi", "cek akun acuan", atau memberi akun baru. Ritme yang disarankan: seminggu sekali.

1. **Rekam.** Buka akun publik di browser. Catat 10 sampai 12 postingan yang tampil di `data/observasi.csv`: kode, tanggal, format, hook sampul, mekanisme, CTA, suka, komentar. Metrik yang tidak tampil dikosongkan. Postingan akun lain di grid (kolaborasi) tidak dihitung. Jangan melewati halaman login atau mengambil data massal.
2. **Lihat isinya.** Buka seluruh slide dari 2 postingan terkuat dan 1 yang terlemah. Catat tugas setiap slide.
3. **Hitung.** `python3 scripts/belajar.py referensi`. Bandingkan dengan median akun itu sendiri. Postingan berumur kurang dari 7 hari masih bertambah; yang disematkan mendapat paparan lebih.
4. **Kunci hipotesis sebelum tayang.** "Kalau [satu variabel] diubah, [satu metrik] naik, karena [mekanisme]." Salin `data/eksperimen.csv` ke folder brand, isi `metrik` sekarang. Metrik tidak boleh diganti setelah hasilnya terlihat.
5. **Tayangkan bergantian.** Satu variabel berbeda, topik dan jam setara. Pengguna yang menerbitkan.
6. **Ukur di 48 jam (sinyal awal) dan hari ke-7 (evaluasi)** dari Insights dengan umur observasi sebanding. Pakai snapshot terpisah; jangan campur data keduanya. Lalu di hari ke-7 `python3 scripts/belajar.py eksperimen <folder brand>/eksperimen.csv`.
7. **Jelaskan angkanya.** Sebelum percaya UNGGUL, singkirkan: iklan, kolaborasi, disematkan, dibagikan akun besar, isu yang sedang ramai, jam tayang, dan topik yang memang lebih populer.
8. **Pertahankan atau kembalikan.** UNGGUL dan tidak ada penjelasan lain: simpan di `pelajaran` pada `brand.json` dengan tanggal dan jumlah data. Selain itu, kembali ke versi lama. Jangan menumpuk perubahan yang belum teruji.
9. **Kalau mentok.** Dua ide dengan asumsi sama gagal: tulis asumsinya dan uji asumsi itu, bukan membuat versi ketiga. Coba kategori lain: format, topik, atau penonton.

## Koreksi menjadi aturan

- Setelah pengguna mengoreksi naskah, catat di `pelajaran`: sebelum, sesudah, alasannya.
- Koreksi yang sama untuk kedua kali menjadi `aturan` di `brand.json`: `{"pola": "\\bsaya\\b", "ganti": "Pakai aku."}`. `cek_konten.py naskah.md brand.json` akan menolaknya. Uji bahwa aturan itu gagal pada naskah yang salah dulu.
- Yang tidak bisa diperiksa skrip tetap di `pelajaran`. Buang yang hanya berlaku sekali atau sudah dibantah pengguna.

Data akun sendiri selalu mengalahkan data akun acuan.
