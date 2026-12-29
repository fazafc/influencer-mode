# Story gate: suara penulis + argumen visual

Adaptasi prinsip umum dari book-mode (ingatan penulis, suara, versi) dan deck-mode (storyline sebelum desain, bukti, render, debrief). Gunakan untuk konten berbasis pengalaman dan carousel/Reel yang punya beberapa bagian. Gerbang teks terlihat (bagian 3) berlaku juga untuk satu foto. Ini bukan deck mini dan bukan tambahan wajib approval untuk setiap draf.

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

### Album jejak nyata (personal brand; opsional)

Jika tujuan unggahan adalah mengenang pengalaman, bukan mengajar, pilih album visual alih-alih memaksa format artikel edukasi. Jadikan foto, tangkapan layar, tiket, atau dokumen asli yang diizinkan sebagai bukti cerita. Pilih sedikit artefak berbeda yang menunjukkan perubahan waktu, tempat, pencapaian, atau hubungan; satu foto utama atau maksimal dua yang saling melengkapi lebih baik daripada banyak foto kecil. Crop hanya untuk fokus dan keterbacaan, jangan mengubah bukti atau menulis ulang angka yang sudah terbaca. Jika artefak memuat data orang lain, cek izin, sisihkan atau tutup bagian yang tidak diperlukan.

Uji lima kemungkinan pembuka sebagai **visual** (misalnya momen manusia, artefak lama, perbandingan waktu, detail khas, atau hasil yang terdokumentasi); pilih lewat uji pembaca yang tersedia. Buat urutan sederhana: momen pembuka, bukti, momen penutup. Tidak wajib menambahkan cover berjudul, CTA di gambar, atau kesimpulan seperti laporan jika niatnya memang kenangan. Tindakan penonton (menikmati, mengenali, atau berbagi ingatan) cukup alami dan tidak perlu dipaksakan.

Ambil prinsip komposisi, bukan identitas desain acuan: dasar tenang, margin konsisten, bingkai foto sederhana jika membantu, rasio visual yang tidak memotong subjek, ruang kosong yang cukup, dan teks tangan opsional jika merupakan suara pengguna. Pertahankan keaslian warna/foto. Jangan tiru susunan, font khas, cerita, atau artefak orang lain. Catatan yang menjelaskan makna pribadi boleh di caption; angka, tanggal, dan konteks tidak boleh direka.

Uji manual: jika foto asli sendiri cukup, tanpa judul = PASS; jika satu screenshot sudah menunjukkan hasil, label yang mengulang skor = FAIL; jika sumber lama tidak dapat dibaca pada ponsel, crop lebih dekat atau ganti aset = FAIL sampai diperbaiki. Album personal tetap mengikuti izin materi pribadi, atribusi, persetujuan konten/tindakan dan gerbang teks terlihat. Jangan pakai pola album untuk menghilangkan batas bukti atau sumber dalam edukasi.

## 3. Critic sebelum piksel dan setelah render
- Sebelum desain: baca dengan kacamata penonton baru, skeptis yang wajar, dan pemilik akun. Jawab: apa pesan 1 kalimat? bukti mana mendukung? apa yang berubah antara awal dan akhir? apa yang dilakukan? Jika bingung, revisi storyline dulu. Uji hook sesuai uji-naskah.md; simulasi AI tidak sama dengan manusia independen.
- Setelah render: lihat **semua** slide pada ukuran ponsel; Reel lihat frame pertama, teks layar, cut dan audio/caption jika ada. Pastikan judul, visual, kontras, ketepatan angka/sumber, tubuh/anggota badan ilustrasi, atribusi/izin, serta safe margin. Cocokkan caption dengan gambar dan data. Pemeriksa struktur bukan verifikasi bidang/fakta.
- Jalankan cek_konten.py dan cek lain yang relevan, catat ERROR/WARN/UNVERIFIED. Max dua putaran per problem; jika masih gagal ganti pendekatan, bukan melonggarkan kriteria. Jangan menyatakan sudah diuji pembaca/ditonton jika tidak. Tidak ada izin publikasi dari hasil cek.

### Gerbang teks terlihat (wajib, juga untuk satu foto)

Tinjau setiap teks yang benar-benar dirender, termasuk judul, label kecil, watermark, footer, badge, angka, dan catatan. Baca pada ukuran layar ponsel; jangan hanya memeriksa naskah. Setiap elemen harus punya satu tugas yang jelas:

- Menyampaikan subjek atau kejadian yang belum dapat dipahami dari visual.
- Menambah fakta, data, keputusan, atau tindakan yang bermakna bagi penonton.
- Memberi atribusi, satuan, konteks, atau batas yang diperlukan agar visual tetap jujur, aman, dan tidak disalahpahami.

Uji hapus: jika elemen dihilangkan dan penonton masih memahami pesan yang sama dengan benar, hapus. Jangan menambah judul yang hanya menyebut apa yang sudah tampak, label generik, kalimat pengisi, tag berulang, dekorasi berbentuk teks, disclaimer proses produksi, atau catatan kecil bergaya laporan. Jangan mengecilkan tulisan demi memasukkannya. Untuk foto personal, jika foto asli berizin sudah mengungkap cerita, pilih tanpa overlay; caption dapat menambah cerita.

Atribusi atau batas bukti bisa dipindah ke caption **hanya** jika gambar tetap benar ketika dilihat sendiri, tidak menyiratkan kejadian/identitas yang berbeda, dan syarat sumber/izin tetap dipenuhi. Jika visual pengganti atau ilustrasi bisa disangka dokumentasi kejadian asli, gunakan visual asli yang sesuai, ubah komposisi agar jelas, atau nyatakan konteks yang diperlukan secara terbaca pada gambar. Jangan menyembunyikan informasi material demi estetika. Catatan proses yang tidak dibutuhkan penonton tetap privat.

Catat hasil `pertahankan | hapus | pindahkan ke caption | ganti visual` beserta alasan untuk elemen yang diragukan, di checklist privat. FAIL jika masih ada teks tanpa fungsi atau konteks hilang sehingga visual menyesatkan; UNVERIFIED jika hasil render belum diperiksa. Revisi sampai lolos sebelum mengajukan draf. Gate tidak mengubah persetujuan konten/tindakan publikasi.

Contoh audit sintetis (uji manual, bukan aturan frasa):

| Kasus | Putusan | Alasan |
|---|---|---|
| Foto asli dua orang di meja; overlay "Dua orang bersama" | Hapus | Mengulang gambar |
| Foto asli kegiatan; footer "Dokumentasi visual, versi final 2" | Hapus | Catatan proses privat |
| Grafik tanpa satuan; angka menjadi ambigu | Pertahankan satuan | Fakta tidak boleh kehilangan konteks |
| Foto stok tampak seperti dokumentasi momen personal | Ganti foto atau tandai ilustrasi secara jelas | Caption saja tidak cukup bila gambar menyesatkan |
| Ilustrasi jelas, kredit sumber tidak menentukan pemahaman gambar dan lisensi mengizinkan kredit di caption | Pindahkan kredit ke caption | Tetap berikan atribusi, kurangi distraksi |
| Foto asli sudah utuh tanpa teks | Lulus tanpa overlay | Tidak wajib menambah label |

## 4. Versi dan debrief
- Simpan versi draf pribadi, versi yang disetujui, dan versi tayang (ID, format, hook, CTA; data/visual hanya jika berizin). Jangan menimpa yang disetujui. Perubahan isi/jadwal/collab setelah setuju perlu persetujuan sesuai aturan publikasi.
- Bandingkan versi final dengan yang dirancang; tandai perubahan isi, fakta, panjang, visual, dan hook. Metrik 48h/7d menurut evaluasi.md. Tanya hanya jika ada koreksi penting yang tidak jelas. Jadikan satu perbaikan yang benar-benar terbukti sebagai eksperimen berikutnya, simpan pelajaran yang dikonfirmasi; jangan memasukkan data pengguna ke repo publik.
- Ketika hanya diminta konsep atau review, kerjakan bagian yang bisa dibatalkan secara mandiri dan laporkan. Jika bukti personal tidak ada, beri draf netral/tandai placeholder, bukan mengarang. Tidak ada perubahan di luar lingkup konten yang diminta.
