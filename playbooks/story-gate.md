# Story gate: suara penulis + argumen visual

Adaptasi prinsip umum dari book-mode (ingatan penulis, suara, versi) dan deck-mode (storyline sebelum desain, bukti, render, debrief). Gunakan untuk konten berbasis pengalaman dan carousel/Reel yang punya beberapa bagian. Ini bukan deck mini dan bukan tambahan wajib approval untuk setiap draf.

## 1. Ledger cerita privat (book-mode)
Di folder brand, simpan rujukan ke bahan asli pemilik akun, bukan menyalin seluruh naskah atau isi DM. Untuk setiap konten/episode: `kejadian | kata asli/ID rujukan | tanggal dan cakupan | yang belum diketahui | izin data/visual | pesan | apa yang penonton bisa lakukan`.
- Fakta dari pengalaman pemilik adalah pengalaman, bukan penelitian atau bukti kausal. Data sensitif (misalnya kesehatan, finansial, pekerjaan atau keluarga) hanya dipakai jika pengguna mengizinkan isi spesifiknya; cek angka, satuan, tanggal dan batas bukti. Klaim ilmiah cocokkan sumber primer dengan kalimat yang benar-benar ingin dipublikasikan, bukan hanya daftar pustaka.
- Simpan kalimat yang ditulis/dikunci pengguna sebagai teks tetap. Bedakan koreksi satu kali dan aturan brand; koreksi terulang menjadi aturan teruji, bukan gaya yang dipaksakan. Jangan mengarang dialog, rasa, orang, kejadian atau data. Yang belum diketahui ditandai/hapus, jangan menghalangi bagian lain.
- Satu seri punya janji bagi penonton. Simpan urutan episode yang sudah tayang dan callback yang relevan; setiap post tetap utuh bagi orang yang baru melihat. Jangan bergantung pada penonton pernah membaca episode sebelumnya.

## 2. Ghost storyboard (deck-mode)
Sebelum membuka alat gambar, tulis satu kalimat untuk setiap slide/beat beserta visual dan durasi jika Reel. Baca hanya kalimat-kalimat itu, berurutan. Pilih bentuk yang pas (masalah → kejadian → pelajaran → satu tindakan; atau hasil → proses → batas → tindakan). Uji:
1. Frame/slide pertama langsung menjawab untuk siapa dan mengapa penting, bahkan tanpa suara.
2. Slide berikut membuktikan atau melanjutkan yang sebelumnya, bukan mengulang judul. Hapus yang tidak menambah makna.
3. Satu hero visual per slide: foto asli berizin, ilustrasi, chart kecil, atau teks; visual punya tugas, bukan dekorasi. Tidak mengada-adakan anatomy, angka atau artefak alat.
4. Ending membayar janji pembuka dan memberi satu tindakan (share, save, atau follow yang memang ada alasannya).
Gunakan 4–5 slide jika cukup; jangan memaksa jumlah. Jika penuh, pecah/kurangi, jangan mengecilkan huruf. Untuk caption cek apakah satu paragraf dapat berdiri sendiri tanpa mengulang semua slide; jangan memperpanjang hanya untuk terlihat ilmiah.

## 3. Critic sebelum piksel dan setelah render
- Sebelum desain: baca dengan kacamata penonton baru, skeptis yang wajar, dan pemilik akun. Jawab: apa pesan 1 kalimat? bukti mana mendukung? apa yang berubah antara awal dan akhir? apa yang dilakukan? Jika bingung, revisi storyline dulu. Uji hook sesuai uji-naskah.md; simulasi AI tidak sama dengan manusia independen.
- Setelah render: lihat **semua** slide pada ukuran ponsel; Reel lihat frame pertama, teks layar, cut dan audio/caption jika ada. Pastikan judul, visual, kontras, ketepatan angka/sumber, tubuh/anggota badan ilustrasi, atribusi/izin, serta safe margin. Cocokkan caption dengan gambar dan data. Pemeriksa struktur bukan verifikasi bidang/fakta.
- Jalankan cek_konten.py dan cek lain yang relevan, catat ERROR/WARN/UNVERIFIED. Max dua putaran per problem; jika masih gagal ganti pendekatan, bukan melonggarkan kriteria. Jangan menyatakan sudah diuji pembaca/ditonton jika tidak. Tidak ada izin publikasi dari hasil cek.

## 4. Versi dan debrief
- Simpan versi draf pribadi, versi yang disetujui, dan versi tayang (ID, format, hook, CTA; data/visual hanya jika berizin). Jangan menimpa yang disetujui. Perubahan isi/jadwal/collab setelah setuju perlu persetujuan sesuai aturan publikasi.
- Bandingkan versi final dengan yang dirancang; tandai perubahan isi, fakta, panjang, visual, dan hook. Metrik 48h/7d menurut evaluasi.md. Tanya hanya jika ada koreksi penting yang tidak jelas. Jadikan satu perbaikan yang benar-benar terbukti sebagai eksperimen berikutnya, simpan pelajaran yang dikonfirmasi; jangan memasukkan data pengguna ke repo publik.
- Ketika hanya diminta konsep atau review, kerjakan bagian yang bisa dibatalkan secara mandiri dan laporkan. Jika bukti personal tidak ada, beri draf netral/tandai placeholder, bukan mengarang. Tidak ada perubahan di luar lingkup konten yang diminta.
