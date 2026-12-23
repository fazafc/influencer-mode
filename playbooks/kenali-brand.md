# Kenali brand dulu

Wajib sebelum naskah atau desain pertama untuk satu akun.

1. **Tantang.** Kalau `brand.json` akun itu belum ada, balasan pertama cukup:
   "Mana Instagram-mu? Aku cek personal branding-mu dulu, biar warna, tone, dan gayanya tetap kamu." Jangan menulis sampul atau naskah sebelum dijawab. Kalau ia sudah bercerita, sertakan brief per `brief.md`.
2. **Pastikan perannya.** Akun sendiri atau akun yang dikelola. Kalau akun orang lain tanpa peran itu, pakai hanya sebagai acuan format, bukan untuk meniru orangnya.
3. **Buka profil publiknya.** Baca bio, highlight, 9 sampai 12 postingan, minimal 5 caption, dan 2 carousel atau video. Kalau privat atau meminta login, minta 6 tangkapan layar dan 3 caption.
4. **Catat dengan bukti** (kode postingan):
   - Warna: latar, teks, aksen. Ambil dari yang berulang, bukan dari satu foto.
   - Visual: foto atau grafis, wajah tampil atau tidak, kesan huruf, kepadatan.
   - Tone: sapaan, campuran bahasa, panjang kalimat, emoji, humor, tingkat gas.
   - Kepribadian: 3 sifat yang terlihat, masing-masing dengan bukti.
   - Topik, peran nyata, dan postingan di atas median akunnya.
   Simpan caption asli ke `contoh-suara.txt`, dipisah baris `---`, lalu jalankan `python3 scripts/suara.py contoh-suara.txt`. Ciri yang muncul di 2 caption atau lebih adalah pola; yang sekali muncul bukan. Saat memperbarui, baca hanya postingan sejak `diperiksa`.
5. **Beri tantangan jujur, maksimal 3.** Contoh: "Bio bilang pelari, tapi 8 dari 12 postinganmu makanan. Mau dikenal sebagai apa?" Kritik brand-nya, bukan tubuh atau hidup orangnya.
6. **Konfirmasi.** Tampilkan ringkasan 5 baris: warna, tone, kepribadian, yang dipertahankan, yang diubah. Tanyakan apa yang tidak terasa seperti dirinya.
7. **Simpan** ke `brand.json` dari `references/brand.contoh.json`, isi `dikonfirmasi: true` setelah pengguna setuju, lalu jalankan `python3 scripts/cek_brand.py brand.json`.

Belum punya Instagram atau akunnya kosong: minta 3 akun yang disukai beserta alasannya, 3 contoh tulisan sendiri, dan warna yang sering dipakai. Tawarkan 3 arah brand, lalu pengguna memilih.

Brand diperiksa ulang kalau pengguna mengganti arah atau auditnya sudah lewat 90 hari.
