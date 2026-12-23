#!/usr/bin/env python3
"""Loop belajar konten.
belajar.py referensi  -> pola akun acuan dari data/observasi.csv
belajar.py eksperimen <file.csv> -> hasil unggahan sendiri, simpan di folder brand
Kelompok dengan kurang dari 5 data disebut DUGAAN, bukan pola."""
import csv, sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from statistics import median

DATA = Path(__file__).resolve().parent.parent / "data"
MIN = 5

def baca(nama):
    with open(nama if Path(nama).is_absolute() else DATA / nama, encoding="utf-8", newline="") as f: return list(csv.DictReader(f))
def label(n): return "POLA" if n >= MIN else "DUGAAN"

def referensi(baris):
    out, akun = [], defaultdict(list)
    for b in baris: akun[b["akun"]].append(b)
    for nama, semua in akun.items():
        r = [b for b in semua if b["suka"] and b["komentar"]]
        if not r: continue
        med = median(int(b["suka"]) for b in r)
        out.append(f"\n{nama}: {len(semua)} postingan, {len(r)} punya metrik, median suka {med:.0f}")
        for b in sorted(r, key=lambda b: -int(b["suka"])):
            umur = (date.fromisoformat(b["dicek"]) - date.fromisoformat(b["terbit"])).days
            cat = (" [disematkan]" if b["disematkan"] == "ya" else "") + (" [baru]" if umur < 7 else "")
            out.append(f"  {int(b['suka'])/med:4.1f}x  {b['suka']:>6} suka {b['komentar']:>4} komentar  {b['hook']}{cat}")
        for kolom in ("cta", "mekanisme"):
            grup = defaultdict(list)
            for b in r: grup[b[kolom]].append(b)
            out.append(f"  per {kolom}:")
            for k, g in sorted(grup.items(), key=lambda x: -len(x[1])):
                s = median(int(b["suka"]) for b in g); c = median(100 * int(b["komentar"]) / int(b["suka"]) for b in g)
                out.append(f"    {label(len(g)):6} {k}: n={len(g)}, median suka {s:.0f}, komentar per 100 suka {c:.1f}")
    return out

def eksperimen(baris):
    """Metrik dipilih sebelum tayang. Menang = minimal 5 lawan 5 dan unggul di 80% pasangan."""
    out, uji = [], defaultdict(lambda: defaultdict(list))
    for b in baris:
        if b["jangkauan"] and int(b["jangkauan"]) > 0 and b["metrik"] and b.get(b["metrik"]):
            uji[(b["variabel"], b["metrik"])][b["versi"]].append(1000 * int(b[b["metrik"]]) / int(b["jangkauan"]))
    if not uji: return ["Belum ada hasil. Isi metrik setelah unggahan berumur 7 hari."]
    for (var, met), versi in sorted(uji.items()):
        urut = sorted(versi.items(), key=lambda x: -median(x[1]))
        out.append(f"{var}, {met} per 1.000 jangkauan:")
        for v, x in urut: out.append(f"  {v}: median {median(x):.1f}, rentang {min(x):.1f} sampai {max(x):.1f}, n={len(x)}")
        if len(urut) < 2: out.append("  BELUM ADA PEMBANDING"); continue
        (v1, a), (_, b) = urut[:2]
        menang = sum((x > y) + .5 * (x == y) for x in a for y in b) / (len(a) * len(b))
        if min(len(a), len(b)) < MIN: out.append("  DUGAAN: butuh minimal 5 unggahan per versi")
        elif menang < .8: out.append(f"  TIDAK TERBUKTI: unggul di {menang:.0%} pasangan, masih dalam variasi biasa")
        else: out.append(f"  UNGGUL: {v1}, di {menang:.0%} pasangan. Periksa dulu penjelasan lain sebelum dijadikan pola")
    return out

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) in (2, 3) else ""
    berkas = str(Path(sys.argv[2]).resolve()) if len(sys.argv) == 3 else "eksperimen.csv"
    if mode == "referensi": print("\n".join(referensi(baca("observasi.csv"))))
    elif mode == "eksperimen": print("\n".join(eksperimen(baca(berkas))))
    else: sys.exit(__doc__)
