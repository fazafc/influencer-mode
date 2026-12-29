# Membuat konten

Syarat: `python3 scripts/cek_brand.py brand.json` mencetak SIAP. Kalau idenya masih mentah, mulai dari `playbooks/brief.md`; naskah mengikuti brief yang sudah dikonfirmasi. Contoh naskah di folder ini menunjukkan struktur, bukan suara yang harus ditiru.

1. **Pilih pertanyaan.** Ambil dari komentar, DM, rekan kerja, atau pencarian. Pilih yang mewakili banyak orang. Hapus identitas penanya.
2. **Tulis jawabannya dalam satu kalimat.** Kalau tidak bisa, topiknya masih terlalu lebar. Untuk jangkauan, cari satu bukti nyata milik kreator (kejadian, catatan latihan, eksperimen, footage asli yang berizin) dan mengapa pembaca baru akan peduli. Jangan mengubah pengalaman kesehatan menjadi klaim medis; tidak ada bukti, jangan mengarang. Tentukan satu tindakan yang memang pantas dibagikan, disimpan atau diikuti.
3. **Periksa fakta.** Pakai sumber utama lebih dulu. Beri nomor `[S1]` di naskah dan rincinya di bagian Sumber.
4. **Adu 5 hook** per `playbooks/uji-naskah.md`. Mekanismenya:
   - Koreksi: "Prompt panjang belum tentu bagus."
   - Pertanyaan warga: "Ada yang nanya, ..."
   - Akibat: "Ini sebabnya laporan kamu dibaca dua menit, terus ditutup."
   - Pengakuan: "Saya pernah salah soal ini." Hanya kalau benar terjadi.
   - Demo: langsung tunjukkan hasil atau kesalahannya.
5. **Susun naskah:** untuk Bahasa Indonesia, gunakan `references/bahasa.md` sebagai pemeriksaan keterbacaan.  hook, jawaban, alasan dengan satu analogi, langkah, pengecualian, satu tindakan. Untuk cerita pengalaman dan konten multi-slide/beat, jalankan ghost storyboard dan ledger bukti di `playbooks/story-gate.md` sebelum desain. Cek judul/beat sebagai satu alur, bukan sekadar kumpulan fakta.
6. **Sesuaikan platform:**
   - Reels, TikTok, Shorts: pilih durasi sekecil yang cukup (uji 15–35 detik sebagai kandidat discovery, lebih panjang jika perlu). Frame pertama langsung menunjukkan masalah/hasil; footage asli, suara kreator bila tersedia, teks inti terbaca tanpa suara. Uji satu hook pada seri setara; jangan otomatis unggah atau auto-share.
   - Carousel, 6 halaman: hook, gambaran inti, rasanya di keseharian, resep, alasan atau batasnya, ajakan. Satu gagasan per halaman.
   - Kemasan kejadian: foto milik sendiri atau berizin, judul 3 atau 4 baris, bagian kejutan ditebalkan. Penjelasan bersumber di slide berikutnya.
   - X, Threads: kalimat pertama harus utuh tanpa membuka utas.
   - LinkedIn: mulai dari kejadian atau keputusan kerja, kurangi tingkat gas satu angka.
7. **Kurangi.** Hapus slide yang tidak mengubah apa yang diketahui penonton. Jangan mengulang satu fakta di dua slide. Teks layar video tampil minimal satu detik per tiga kata.
8. **Periksa:** `cek_konten.py naskah.md brand.json`, `suara.py contoh-suara.txt naskah.md`, untuk Bahasa Indonesia `bahasa.py naskah.md`, lalu uji pembaca. Baca keras-keras. Setelah render, inspeksi hasil visual pada ukuran ponsel per story-gate; sesuaikan isi dan caption, jangan klaim lolos bila belum melihat hasil aktual. Simpan versi yang disetujui dan tawarkan satu perbaikan berikutnya berdasarkan debrief.

Contoh: `contoh/carousel-lari-pelan.md`, `contoh/carousel-wellness-pulang-kerja.md`, dan video `contoh/naskah-prompt-panjang.md`.
