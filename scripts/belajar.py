#!/usr/bin/env python3
"""Loop belajar konten.
belajar.py referensi [file.csv] -> pemenang, yang gagal, dan pola tiap akun
belajar.py eksperimen <file.csv> -> hasil unggahan sendiri, simpan di folder brand
belajar.py tebakan <file.csv> -> seberapa sering tebakan sebelum tayang benar
POLA hanya bila minimal 5 lawan 5 dan lolos uji acak setelah dikoreksi jumlah perbandingan."""
import csv, random, sys
from collections import defaultdict
from datetime import date
from math import comb
from pathlib import Path
from statistics import median

DATA = Path(__file__).resolve().parent.parent / "data"
MIN = 5

def baca(nama):
    with open(nama if Path(nama).is_absolute() else DATA / nama, encoding="utf-8", newline="") as f: return list(csv.DictReader(f))
def unggul(a, b): return sum((x > y) + .5 * (x == y) for x in a for y in b) / (len(a) * len(b))
def peluang_kebetulan(a, b, ulang=4000):
    """Seberapa sering label acak menghasilkan selisih sebesar ini."""
    asli, semua, r = abs(unggul(a, b) - .5), a + b, random.Random(1)
    kena = 0
    for _ in range(ulang):
        r.shuffle(semua); kena += abs(unggul(semua[:len(a)], semua[len(a):]) - .5) >= asli - 1e-9
    return (kena + 1) / (ulang + 1)
def label(a, b, banyak_uji):
    if min(len(a), len(b)) < MIN: return "DUGAAN"
    return "POLA" if peluang_kebetulan(a, b) * banyak_uji < .05 else "BELUM TERBUKTI"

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
            ratio = f"{int(b['suka'])/med:4.1f}x" if med else "  n/a"
            out.append(f"  {ratio}  {b['suka']:>6} suka {b['komentar']:>4} komentar  {b['hook']}{cat}")
        uji = []
        for kolom in ("cta", "mekanisme", "jenis", "format"):
            for nilai in sorted({b.get(kolom) for b in r} - {None, ""}):
                a = [b for b in r if b.get(kolom) == nilai]; c = [b for b in r if b.get(kolom) != nilai]
                if c and len(a) > 1: uji.append((kolom, nilai, a, c))
        for ukur in ("suka", "komentar"):
            out.append(f"  {ukur}, dengan lawan tanpa:")
            for kolom, nilai, a, c in uji:
                x, y = [int(b[ukur]) for b in a], [int(b[ukur]) for b in c]
                out.append(f"    {label(x, y, 2 * len(uji)):14} {kolom}={nilai}: median {median(x):.0f} (n={len(x)}) lawan {median(y):.0f} (n={len(y)})")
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

def tebakan(baris):
    """Tebak atas/bawah median akun sebelum tayang. Tanpa tebakan yang dikunci, skill tidak boleh mengaku jago."""
    r = [b for b in baris if b["tebakan"] in ("atas", "bawah") and b["hasil"] in ("atas", "bawah")]
    salah = [b["kode"] for b in r if not b["ditebak"] or b["ditebak"] >= b["terbit"]]
    r = [b for b in r if b["kode"] not in salah]
    out = [f"Tidak dihitung, ditebak pada/setelah tanggal tayang: {', '.join(salah)}"] if salah else []
    if not r: return out + ["Belum ada tebakan yang bisa dinilai."]
    n, k = len(r), sum(b["tebakan"] == b["hasil"] for b in r)
    p = sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n
    status = "DUGAAN: butuh minimal 10 tebakan" if n < 10 else "LEBIH BAIK DARI TEBAK KOIN" if p < .05 else "BELUM TERBUKTI"
    return out + [f"{status}: benar {k} dari {n} ({k/n:.0%})"]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) in (2, 3) else ""
    berkas = str(Path(sys.argv[2]).resolve()) if len(sys.argv) == 3 else "eksperimen.csv"
    if mode == "referensi": print("\n".join(referensi(baca(berkas if len(sys.argv) == 3 else "observasi.csv"))))
    elif mode == "eksperimen": print("\n".join(eksperimen(baca(berkas))))
    elif mode == "tebakan": print("\n".join(tebakan(baca(berkas if len(sys.argv) == 3 else "tebakan.csv"))))
    else: sys.exit(__doc__)
