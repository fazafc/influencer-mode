#!/usr/bin/env python3
"""Naskah carousel + brand.json -> PNG 1080x1350.
Pakai: carousel.py naskah.md brand.json folder_hasil
Baris: 'Slide 2: JUDUL | isi'. Pisahkan baris isi dengan ' / '. 'Label: nilai' menjadi tabel."""
import json, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
W, H, M = 1080, 1350, 90
SF = "/System/Library/Fonts/"
JUDUL = [SF + "Supplemental/DIN Condensed Bold.ttf", SF + "Supplemental/Impact.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
ISI = [SF + "Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
def font(daftar, ukuran):
    for f in daftar:
        if Path(f).exists(): return ImageFont.truetype(f, ukuran)
    sys.exit("Font tidak ditemukan. Ubah daftar JUDUL dan ISI.")
def bungkus(teks, f, lebar):
    baris, kini = [], ""
    for k in teks.split():
        coba = (kini + " " + k).strip()
        if kini and f.getlength(coba) > lebar: baris.append(kini); kini = k
        else: kini = coba
    return baris + [kini]
def baca(teks):
    def ambil(n):
        m = re.search(rf"^## {n}\s*\n(.*?)(?=^## |\Z)", teks, re.S | re.M); return m.group(1).strip() if m else ""
    s = [ambil("Hook").replace("\n", " ")] + re.findall(r"^Slide \d+: (.+)$", ambil("Isi") + "\n" + ambil("Aksi"), re.M)
    return [tuple(x.strip() for x in (b + " | ").split("|")[:2]) for b in s]
def gambar(no, total, judul, isi, b):
    w = b["warna"]; im = Image.new("RGB", (W, H), w["latar"]); d = ImageDraw.Draw(im)
    kecil = font(ISI, 26); d.ellipse((M, 79, M + 16, 95), fill=w["aksen"])
    d.text((M + 30, 72), b.get("seri_tampil", "").upper(), font=kecil, fill=w["teks"])
    d.line((M, 130, W - M, 130), fill=w["teks"], width=2)
    for uk in range(190 if no == 1 else 150, 79, -5):
        f = font(JUDUL, uk); bj = bungkus(judul.upper(), f, W - 2 * M)
        if len(bj) * uk <= (720 if no == 1 else 480) and all(f.getlength(x) <= W - 2 * M for x in bj): break
    else: sys.exit(f"Slide {no}: judul terlalu panjang")
    y = 215
    for x in bj: d.text((M, y), x, font=f, fill=w["teks"]); y += uk
    y += 25; d.rectangle((M, y, M + 140, y + 12), fill=w["aksen"]); y += 65
    f = font(ISI, 56); tebal = font(JUDUL, 92); panah = font(ISI, 64)
    for bagian in filter(None, (x.strip() for x in isi.split(" / "))):
        m = re.fullmatch(r"([^:]{2,24}): (.{1,24})", bagian)
        if m:
            d.text((M, y + 8), m[1], font=f, fill=w["teks"]); 
            potong = [(c, panah if c == "→" else tebal) for c in re.split("(→)", m[2])]
            x = W - M - sum(q.getlength(c) for c, q in potong)
            for c, q in potong: d.text((x, y + (4 if c == "→" else 0)), c, font=q, fill=w["teks"]); x += q.getlength(c)
            y += 108; d.line((M, y, W - M, y), fill=w["aksen"], width=2); y += 26
        else:
            for x in bungkus(bagian, f, W - 2 * M): d.text((M, y), x, font=f, fill=w["teks"]); y += 76
            y += 32
    if y > H - 130: sys.exit(f"Slide {no}: isi terlalu panjang")
    d.text((M, H - 90), b["instagram"], font=kecil, fill=w["teks"])
    t = f"{no}/{total}"; d.text((W - M - kecil.getlength(t), H - 90), t, font=kecil, fill=w["teks"])
    return im
if __name__ == "__main__":
    if len(sys.argv) != 4: sys.exit(__doc__)
    slides = baca(Path(sys.argv[1]).read_text(encoding="utf-8")); b = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    out = Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
    ims = [gambar(i, len(slides), j, s, b) for i, (j, s) in enumerate(slides, 1)]
    for i, im in enumerate(ims, 1): im.save(out / f"slide-{i}.png")
    lembar = Image.new("RGB", (3 * 540 + 80, ((len(ims) + 2) // 3) * 695 + 20), "#777777")
    for i, im in enumerate(ims): lembar.paste(im.resize((540, 675)), (20 + i % 3 * 560, 20 + i // 3 * 695))
    lembar.save(out / "ringkasan.png"); print(len(ims), "slide ->", out)
