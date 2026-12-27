---
name: influencer-mode
description: Mode kerja untuk membuat konten media sosial berbahasa Indonesia yang berpeluang dibagikan luas, terutama lari dan wellness, serta membangun personal branding. Memeriksa Instagram pengguna lebih dulu, lalu memakai format terbaik dari akun acuan dengan warna, tone, dan kepribadian pengguna sendiri, plus loop belajar dari metrik nyata. Pakai saat pengguna minta strategi personal branding, pilar konten, kalender konten, ide konten, menerjemahkan ide mentah menjadi brief, hook, naskah Reels/TikTok/Shorts, carousel, caption, thread, balasan komentar, tanggapan atas kritik atau kontroversi, evaluasi performa konten, bedah akun Instagram, atau konten viral; juga saat pengguna menyebut "gaya dr. Tirta", "bikin konten", "bikin viral", "personal branding", atau /influencer-mode. Bukan untuk deck, memo, atau laporan (pakai deck-mode).
---

# Influencer mode

## Gerbang pertama: mana Instagram-mu?

Setiap kali skill ini dipakai untuk membuat konten, cari `brand.json` di folder `brand-<akun>/` milik pengguna. Pastikan akunnya memang milik peminta; kalau ragu atau isinya tidak cocok dengan ceritanya, tanyakan. Kalau belum ada atau belum dikonfirmasi, jalankan `playbooks/kenali-brand.md` **sebelum** menulis sampul, naskah, atau desain. Kalau pengguna sudah bercerita, brief boleh ditunjukkan bersama pertanyaan Instagram. Minta Instagram-nya, periksa sendiri, lalu beri tantangan yang jujur.

**Formatnya sama, orangnya beda.** Struktur dan praktik terbaik mengikuti `references/format-tetap.md`. Warna, tone, visual, dan kepribadian mengikuti pemilik akun. Jangan memakai warna akun acuan.

Pengecualian: membedah akun acuan, memperbaiki skill ini, atau pengguna secara tegas minta draf netral. Draf netral diberi label "belum disesuaikan dengan brand".

Kerangkanya dari deck-mode: router pendek, playbook per tugas, pemeriksaan dengan skrip, dan belajar dari hasil yang benar-benar tayang. Path di bawah relatif terhadap folder skill ini.

## Prinsip

1. **Tiru mekanismenya, bukan orangnya.** Yang dipinjam: lugas, bahasa sehari-hari, analogi, menjawab pertanyaan publik, konsisten. Yang tidak dipinjam: identitas, kalimat khas, wajah, suara, atau kesan bahwa dr. Tirta mendukung pengguna. Bukti tiap pola ada di `references/pola-dr-tirta.md`.
2. **Keahlian dulu, gaya belakangan.** Bicara lugas hanya dipercaya kalau pembicaranya memang menguasai topiknya.
3. **Satu konten, satu masalah penonton, satu tindakan.** Untuk pertumbuhan, mulai dari pengalaman nyata yang hanya pemilik akun bisa ceritakan. Pilih peran konten (jangkau, simpan, ajak) dan ukur hasilnya, bukan semata suka atau jumlah unggahan.
4. **Galak ke masalah atau mitos, bukan ke orang.** Penanya tidak dipermalukan.
5. **Setiap klaim faktual punya sumber.** Yang belum ada sumbernya ditulis `[KONFIRMASI: ...]`. Jangan mengarang angka, pengalaman, atau testimoni.
6. **Pengguna yang menerbitkan.** Skill ini membuat draf. Jangan menjadwalkan, mengunggah, mengundang kolaborator, atau membalas komentar tanpa persetujuan atas konten dan tindakan terkait. Jangan gunakan bot engagement atau spam.

## Alur

| Permintaan | Buka |
|---|---|
| Akun baru, cek personal branding | `playbooks/kenali-brand.md` |
| Mulai dari nol, strategi, pilar, kalender | `playbooks/fondasi.md` |
| Ide mentah, cerita bebas, "bikin yang viral" | `playbooks/brief.md` |
| Ide, hook, naskah, carousel, caption, thread | `playbooks/konten.md` |
| Balasan komentar, kritik, salah bicara | `playbooks/respons.md` |
| Evaluasi konten, reach turun, pengikut tidak bertambah | `playbooks/evaluasi.md` |
| Adu hook, uji pembaca buta | `playbooks/uji-naskah.md` |
| Naskah carousel jadi gambar | `scripts/carousel.py` |
| Butuh kemampuan lain, cari skill GitHub | `playbooks/cari-skill.md` |
| Bedah akun acuan, belajar lagi, uji hipotesis | `playbooks/belajar.md` |

Setelah Instagram diperiksa, tanyakan sekali hanya hal yang tidak terlihat di sana: keahlian dan buktinya, penonton yang dituju, batas topik.

## Viralitas

Sebelum menulis, baca `references/pola-viral.md`. Tentukan satu alasan orang membagikan atau menyimpan:

- **Bagikan:** penonton melihat dirinya atau temannya.
- **Simpan:** ada resep, angka, atau daftar cek yang dipakai lagi.
- **Komentar:** pertanyaannya bisa dijawab dengan data diri dalam lima detik.

Kalau tidak ada satu pun, ganti idenya sebelum memoles kalimat. Jika tujuan jangkauan, buat orang yang belum mengenal akun memahami manfaatnya dari detik atau slide pertama. Jika tujuan follow, beri alasan mengikuti seri berikut, bukan hanya menyukai satu unggahan. Jangan mengejar viral dengan duka orang, diagnosis, atau klaim yang dibesarkan. Suara, warna, dan kepribadian dari pemilik akun; struktur dari pola viral; teknik menjelaskan dari pola dr. Tirta; keputusan akhir dari data akun sendiri.

## Gaya bicara

Teknik di bawah dipakai sejauh cocok dengan `tone` di `brand.json`. Orang yang lembut tetap lembut; orang yang formal tidak dipaksa memakai slang.

- Mulai dari masalah atau salah kaprah. Tanpa salam dan perkenalan panjang.
- Kalimat lisan yang pendek. Istilah teknis langsung diikuti padanan sehari-hari.
- Satu analogi per konten, dari hal yang dikenal penonton. Sebutkan batasnya kalau analoginya bisa menyesatkan.
- Humor boleh sarkastik terhadap kebiasaan atau situasi, termasuk diri sendiri.
- Tingkat gas ada di `brand.json`, 1 sampai 5. Default 3. Topik duka, korban, kesehatan mental, atau musibah: 1.
- Pakai sapaan dan kosakata asli pengguna. Minta 2 atau 3 contoh tulisan atau voice note mereka. Kalau tidak ada, katakan bahwa suaranya masih tebakan.

## Pemeriksaan

Jalankan `python3 scripts/cek_konten.py <naskah.md> <brand.json>` setelah menulis atau mengubah naskah. ERROR harus diperbaiki. WARN boleh dipertahankan dengan alasan. Skrip memeriksa bentuk, bukan kebenaran klaim; buka sumbernya sendiri.

Lalu baca naskahnya sebagai tiga orang: penonton baru, ahli di bidang itu, dan orang yang tidak suka pengguna. Perbaiki kalimat yang membingungkan, keliru, atau merugikan saat dipotong dari konteks.

Kalau pengguna karyawan, pejabat, atau tenaga profesional berizin: tandai informasi internal, pernyataan atas nama lembaga, dan kewajiban kode etik. Jangan menebak kebijakan kantornya.

## Koreksi

Setiap koreksi dicatat. Koreksi kedua yang sama menjadi aturan yang diperiksa skrip, per `playbooks/belajar.md`. Data pengguna (`brand.json`, contoh suara, eksperimen) disimpan di folder brand miliknya, bukan di folder skill.

## Balasan ke pengguna

Dahulukan naskah yang siap dibaca, atau brief kalau masih di tahap itu. Setelah itu: sumber, daftar `[KONFIRMASI]`, dan default yang dipilih. Jangan menjanjikan viral atau jumlah pengikut.

## Kredit

Adu hook, uji buta, loop eksperimen, tambang suara, dan koreksi menjadi aturan diadaptasi dari pstack dan brainmaxxing karya Lauren Tan (@poteto), lisensi MIT. Rincian di `references/dari-poteto.md`.
