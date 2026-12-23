# influencer-mode

Skill Claude untuk membuat konten media sosial berbahasa Indonesia, terutama lari dan wellness. Formatnya tetap, sedangkan warna, tone, dan kepribadiannya mengikuti pemilik akun.

## Yang dilakukan

1. Menanyakan dan memeriksa Instagram-mu sebelum menulis.
2. Menerjemahkan cerita mentah menjadi brief, sambil menjelaskan istilahnya.
3. Mengadu 5 hook, lalu menulis naskah carousel atau video.
4. Memeriksa sumber klaim, janji berlebihan, dan aturan brand.
5. Mengubah naskah carousel menjadi gambar 1080x1350.
6. Belajar dari metrik unggahanmu sendiri.

Skill ini membuat draf. Kamu yang menerbitkan. Hasil viral tidak dijanjikan.

## Pasang

```bash
git clone https://github.com/fazafc/influencer-mode.git ~/.claude/skills/influencer-mode
```

Mulai dengan `/influencer-mode`, lalu ceritakan idemu. `scripts/carousel.py` membutuhkan Pillow.

## Uji

```bash
python3 evals/selftest.py
```

## Catatan

- Simpan `brand.json` dan contoh suara di luar folder skill.
- Akun dan tokoh yang disebut di `references/` dan `data/` hanya diamati dari sumber publik. Mereka tidak terafiliasi dengan atau mendukung skill ini.
- Sebagian metode diadaptasi dari karya Lauren Tan (MIT). Lihat `THIRD_PARTY_NOTICES.md`.
