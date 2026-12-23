# Penerjemah brief

Untuk ide yang masih mentah, voice note, atau "bikin yang viral dong". Lewati kalau pengguna sudah memberi tujuan, penonton, sudut, dan bukti; langsung ke `konten.md`.

1. **Biarkan bercerita.** Ajak pengguna bicara bebas, boleh berantakan: apa yang terjadi, siapa yang ada di situ, angka, rasa saat itu, apa yang mengganjal. Ajukan maksimal 3 pertanyaan per balasan, termasuk pertanyaan Instagram. Mulai dari kejadian nyata, karena permintaan umum menghasilkan konten umum.
2. **Simpan kata aslinya** di bagian `## Cerita mentah`, tanpa dirapikan. Hapus hanya data pribadi orang lain.
3. **Terjemahkan** ke bentuk di bawah, memakai `references/istilah.md`. Idenya tetap milik pengguna. Jangan menambah kejadian, angka, atau perasaan. Yang belum ada ditulis `[TANYA: ...]`.
4. **Ajarkan 2 atau 3 istilah** yang paling mengubah hasil brief ini, masing-masing satu kalimat, dikaitkan dengan ceritanya. Di pesan, sebutkan juga satu hal penting yang tidak ia sebut.
5. **Periksa:** `python3 scripts/cek_brief.py brief.md`.
6. **Tunjukkan brief dan minta konfirmasi.** Berhenti di sini. Setelah pengguna setuju, isi `dikonfirmasi: ya`, lalu ganti tiap `[TANYA]` dengan jawabannya atau hapus bagian yang tidak terjawab. Koreksinya dicatat per `belajar.md`.
7. **Buat 5 sampul kasar:** teks sampul dan slide 2 saja, dengan mekanisme berbeda, per `uji-naskah.md`. Tanpa desain. Rekomendasikan satu, pengguna memilih.
8. **Selesaikan satu** per `konten.md`. Jangan mengerjakan kelimanya.

Brief boleh dibuat sambil menunggu audit Instagram. Sampul dan naskah menunggu `brand.json` SIAP.

## Bentuk

```markdown
---
tugas: jangkau
penonton: karyawan 30-an yang menunda membuka hasil tes kesehatan
sudut: yang membuatku bergerak adalah surat dari kantor, bukan niat hidup sehat
bukti: surat dari kantor dan hasil tes tahun berikutnya
format: carousel 6 slide
alasan_dibagikan: dikirim ke teman kantor yang menunda tes
ukuran: bagikan
dikonfirmasi: belum
---
## Cerita mentah
(kata asli pengguna)
## Istilah
(2 atau 3 istilah, satu kalimat per istilah)
```

`tugas` hanya satu, dan menentukan `ukuran`:

| tugas | Untuk siapa | ukuran yang cocok |
|---|---|---|
| jangkau | Belum kenal pengguna | bagikan, ikuti |
| percaya | Sudah kenal, belum yakin | simpan, komentar |
| ajak | Sudah percaya | komentar, ikuti |

Pilih `ikuti` hanya kalau kontennya memberi alasan menunggu kelanjutan; selain itu `jangkau` memakai `bagikan`.

Jawaban susulan pengguna ditambahkan ke `## Cerita mentah`. Pemeriksa menolak angka yang tidak ada di cerita mentah. Ia tidak bisa mengetahui kejadian yang dikarang, jadi bandingkan sendiri tiap baris dengan ceritanya.
