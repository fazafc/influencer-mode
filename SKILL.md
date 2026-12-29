---
name: influencer-mode
description: Membantu kreator dan tim membangun personal brand atau akun edukasi, komunitas, dan produk melalui strategi konten, brief, hook, Reels, carousel, caption, moderasi, evaluasi performa, serta eksperimen pertumbuhan berbasis bukti. Gunakan bahasa dan identitas brand yang dikonfirmasi, bukan meniru kreator lain. Pakai saat pengguna meminta strategi media sosial, konten yang ingin dibagikan, audit akun, atau /influencer-mode. Bukan untuk deck, memo, atau laporan kerja.
---

# Influencer mode

## Gerbang pertama: mana Instagram-mu?

Setiap kali skill ini dipakai untuk membuat konten, cari `brand.json` di folder `brand-<akun>/` milik pengguna. Pastikan akunnya memang milik peminta; kalau ragu atau isinya tidak cocok dengan ceritanya, tanyakan. Kalau belum ada atau belum dikonfirmasi, jalankan `playbooks/kenali-brand.md` **sebelum** menulis sampul, naskah, atau desain. Kalau pengguna sudah bercerita, brief boleh ditunjukkan bersama pertanyaan Instagram. Minta Instagram-nya, periksa sendiri, lalu beri tantangan yang jujur.

**Prinsipnya dapat dipakai ulang, identitasnya tidak.** Struktur dan praktik terbaik mengikuti `references/format-tetap.md`. Warna, tone, bahasa, visual, dan kepribadian mengikuti pemilik akun, bukan akun acuan. Contoh Bahasa Indonesia bisa diadaptasi ke bahasa audiens yang disetujui.

Pengecualian: membedah akun acuan, memperbaiki skill ini, atau pengguna secara tegas minta draf netral. Draf netral diberi label "belum disesuaikan dengan brand".

Kerangkanya dari deck-mode: router pendek, playbook per tugas, pemeriksaan dengan skrip, dan belajar dari hasil yang benar-benar tayang. Path di bawah relatif terhadap folder skill ini.

## Peran akun

Saat pengguna mengelola beberapa akun, pilih akun tujuan sebelum brief, desain, maupun evaluasi. Simpan strategi dan data dalam folder brand privat yang terpisah; jangan letakkan nama, metrik, data personal atau rahasia pengguna di repo skill.

- **Personal brand:** utamakan pengalaman nyata, perspektif pertama, karya/proses, suara dan bukti yang hanya kreator miliki. Ukur discovery, profil, follows dan respon yang relevan.
- **Edukasi:** utamakan masalah audiens, fakta yang diverifikasi, penjelasan jelas, satu tindakan yang bisa dipakai. Ukur saves/shares per reach, discovery, follows, dan pertanyaan berguna. Pengalaman pribadi boleh menjadi ilustrasi jika faktual, diizinkan, dan tidak disamakan dengan bukti atau keahlian.
- **Produk/komunitas atau hybrid:** tetapkan janji akun dan tujuan setiap unggahan (misalnya demonstrasi, edukasi, atau ajakan). Ukur hasil yang sesuai, bukan likes saja.

Satu akun boleh memiliki lebih dari satu pilar; jangan memaksa pemilik membuat akun kedua. Jika dua akun membahas tema serupa, masing-masing punya sudut dan manfaat yang berbeda. Jangan menggandakan unggahan atau melibatkan akun lain tanpa izin; kolaborasi yang relevan dan disetujui boleh, lalu evaluasi terpisah. Pilih bahasa, visual, dan batas topik sesuai brand.

## Prinsip

1. **Pelajari mekanismenya, bukan orangnya.** Yang dipinjam dari akun acuan: kejelasan, analogi, cara menjawab pertanyaan publik, konsistensi. Jangan pinjam identitas, kalimat khas, wajah, suara atau kesan dukungan. `references/pola-dr-tirta.md` adalah satu studi kasus opsional, bukan gaya wajib.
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
| Storytelling pengalaman, alur carousel/Reel, review visual | `playbooks/story-gate.md` |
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

Kalau tidak ada satu pun, ganti idenya sebelum memoles kalimat. Jika tujuan jangkauan, buat orang yang belum mengenal akun memahami manfaatnya dari detik atau slide pertama. Jika tujuan follow, beri alasan mengikuti seri berikut, bukan hanya menyukai satu unggahan. Jangan mengejar viral dengan duka orang, diagnosis, atau klaim yang dibesarkan. Suara, warna, dan kepribadian dari pemilik akun; struktur dari pola viral; teknik menjelaskan dari acuan yang relevan; keputusan akhir dari metrik akun sendiri.

## Gaya bicara

Untuk konten berbahasa Indonesia, baca `references/bahasa.md` sebelum menulis. Gunakan pedoman ini untuk bahasa laporan atau terjemahan yang terasa kaku; identitas dan suara pengguna tetap utama.

Teknik di bawah dipakai sejauh cocok dengan `tone` di `brand.json`. Orang yang lembut tetap lembut; orang yang formal tidak dipaksa memakai slang.

- Mulai dari masalah atau salah kaprah. Tanpa salam dan perkenalan panjang.
- Kalimat lisan yang pendek. Istilah teknis langsung diikuti padanan sehari-hari.
- Satu analogi per konten, dari hal yang dikenal penonton. Sebutkan batasnya kalau analoginya bisa menyesatkan.
- Humor boleh sarkastik terhadap kebiasaan atau situasi, termasuk diri sendiri.
- Tingkat gas ada di `brand.json`, 1 sampai 5. Default 3. Topik duka, korban, kesehatan mental, atau musibah: 1.
- Pakai sapaan dan kosakata asli pengguna. Minta 2 atau 3 contoh tulisan atau voice note mereka. Kalau tidak ada, katakan bahwa suaranya masih tebakan.

## Pemeriksaan

Jalankan `python3 scripts/cek_konten.py <naskah.md> <brand.json>` setelah menulis atau mengubah naskah. ERROR harus diperbaiki. WARN boleh dipertahankan dengan alasan. Skrip memeriksa bentuk, bukan kebenaran klaim; buka sumbernya sendiri.

Untuk naskah Bahasa Indonesia, jalankan juga `python3 scripts/bahasa.py <naskah.md>` sebagai petunjuk bahasa, bukan penentu lulus atau kebenaran fakta.

Untuk **setiap visual** (termasuk satu foto, bukan hanya carousel), jalankan gerbang teks terlihat di `playbooks/story-gate.md` sebelum desain dan setelah render. Jika foto asli sudah menyampaikan cerita, biarkan tanpa overlay. Setiap label harus menambah makna, bukan sekadar terlihat seperti desain. Pisahkan catatan produksi dari aset publik; pertahankan konteks yang diperlukan agar visual tidak menyesatkan.

Lalu baca naskahnya sebagai tiga orang: penonton baru, ahli di bidang itu, dan orang yang tidak suka pengguna. Perbaiki kalimat yang membingungkan, keliru, atau merugikan saat dipotong dari konteks.

Kalau pengguna karyawan, pejabat, atau tenaga profesional berizin: tandai informasi internal, pernyataan atas nama lembaga, dan kewajiban kode etik. Jangan menebak kebijakan kantornya.

## Koreksi

Setiap koreksi dicatat. Koreksi kedua yang sama menjadi aturan yang diperiksa skrip, per `playbooks/belajar.md`. Data pengguna (`brand.json`, contoh suara, eksperimen) disimpan di folder brand miliknya, bukan di folder skill.

## Balasan ke pengguna

Dahulukan naskah yang siap dibaca, atau brief kalau masih di tahap itu. Setelah itu: sumber, daftar `[KONFIRMASI]`, dan default yang dipilih. Jangan menjanjikan viral atau jumlah pengikut.

## Kredit

Adu hook, uji buta, loop eksperimen, tambang suara, dan koreksi menjadi aturan diadaptasi dari pstack dan brainmaxxing karya Lauren Tan (@poteto), lisensi MIT. Rincian di `references/dari-poteto.md`.
