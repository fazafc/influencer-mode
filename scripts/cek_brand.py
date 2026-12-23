#!/usr/bin/env python3
"""Periksa kesiapan brand.json. Pakai: cek_brand.py brand.json. Exit 1 bila belum siap."""
import json, re, sys
from datetime import date
from pathlib import Path

def luminans(hexa):
    c = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def kontras(a, b):
    x, y = sorted((luminans(a), luminans(b)), reverse=True)
    return (x + .05) / (y + .05)
def isi(v): return bool(v) and "[KONFIRMASI" not in str(v)

def cek(b, hari_ini=None):
    salah = [f"{k} belum diisi" for k in ("instagram", "peran", "penonton") if not isi(b.get(k))]
    if b.get("dikonfirmasi") is not True: salah.append("brand belum dikonfirmasi pengguna")
    try:
        if ((hari_ini or date.today()) - date.fromisoformat(b.get("diperiksa", ""))).days > 90: salah.append("audit lewat 90 hari")
    except (TypeError, ValueError): salah.append("tanggal diperiksa belum valid")
    w = b.get("warna", {})
    buruk = [k for k in ("latar", "teks", "aksen") if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(w.get(k, "")))]
    if buruk: salah.append("warna harus #RRGGBB: " + ", ".join(buruk))
    elif kontras(w["latar"], w["teks"]) < 4.5: salah.append(f"kontras teks {kontras(w['latar'], w['teks']):.1f}:1, minimal 4,5:1")
    t = b.get("tone", {})
    for k in ("sapaan", "bahasa"):
        if not isi(t.get(k)): salah.append(f"tone.{k} belum diisi")
    if t.get("tingkat_gas") not in (1, 2, 3, 4, 5): salah.append("tingkat_gas harus 1 sampai 5")
    p = b.get("kepribadian") or []
    if not p or not all(isi(x.get("sifat")) and isi(x.get("bukti")) for x in p): salah.append("kepribadian perlu sifat dan bukti")
    if not b.get("contoh_suara"): salah.append("contoh_suara masih kosong")
    return salah

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    hasil = cek(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print("\n".join("BELUM " + x for x in hasil) or "SIAP")
    sys.exit(bool(hasil))
