#!/usr/bin/env python3
"""Periksa brief sebelum menjadi naskah. Pakai: cek_brief.py brief.md
Mencetak SIAP bila lengkap dan sudah dikonfirmasi; selain itu BELUM dan exit 1."""
import re, sys
from pathlib import Path
UKURAN = {"jangkau": {"bagikan", "ikuti"}, "percaya": {"simpan", "komentar"}, "ajak": {"komentar", "ikuti"}}
WAJIB = ("tugas", "penonton", "sudut", "bukti", "format", "alasan_dibagikan", "ukuran")
UMUM = r"\b(semua orang|siapa (saja|pun)|masyarakat( umum| luas)?|netizen|semua kalangan)\b"
def angka(t): return {x.replace(",", ".") for x in re.findall(r"\d+(?:[.,]\d+)*", t)}
def cek(teks):
    out = []; m = re.match(r"---\n(.*?)\n---\n(.*)", teks, re.S)
    if not m: return ["tidak ada bagian --- di awal"]
    meta = dict(re.findall(r"^(\w+):[ \t]*(.*?)[ \t]*$", m.group(1), re.M))
    bag = dict(re.findall(r"^## (.+?)\s*\n(.*?)(?=^## |\Z)", m.group(2), re.S | re.M))
    cerita, istilah = bag.get("Cerita mentah", "").strip(), bag.get("Istilah", "").strip()
    out += [f"{k} belum diisi" for k in WAJIB if not meta.get(k)]
    tugas = meta.get("tugas", "")
    if tugas and tugas not in UKURAN: out.append("tugas harus satu saja: jangkau, percaya, atau ajak")
    elif tugas and meta.get("ukuran") and meta["ukuran"] not in UKURAN[tugas]: out.append(f"ukuran untuk {tugas}: {' atau '.join(sorted(UKURAN[tugas]))}")
    if re.search(UMUM, meta.get("penonton", ""), re.I): out.append("penonton terlalu umum, sebut satu jenis orang")
    if len(cerita.split()) < 25: out.append("cerita mentah kurang dari 25 kata, minta kejadian nyatanya")
    for k in ("sudut", "bukti", "alasan_dibagikan"):  # umur penonton boleh pilihan strategi
        asing = angka(meta.get(k, "")) - angka(cerita)
        if asing: out.append(f"{k}: angka tidak ada di cerita mentah: {', '.join(sorted(asing))}")
    n = len([b for b in istilah.splitlines() if b.strip()])
    if not 2 <= n <= 3: out.append(f"istilah berjumlah {n}, seharusnya 2 atau 3 baris")
    out += re.findall(r"\[TANYA[^\]]*\]", teks)
    if meta.get("dikonfirmasi", "").lower() != "ya": out.append("belum dikonfirmasi pengguna")
    return out
if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    h = cek(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print("\n".join("BELUM " + x for x in h) or "SIAP"); sys.exit(bool(h))
