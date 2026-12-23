#!/usr/bin/env python3
"""Ukur suara dari caption asli, lalu bandingkan naskah.
suara.py contoh.txt            -> ukuran suara (caption dipisah baris '---')
suara.py contoh.txt naskah.md  -> penyimpangan naskah dari suara itu"""
import re, sys
from pathlib import Path
from statistics import median
SAPAAN = ("aku", "saya", "gue", "gua", "kamu", "kalian", "lo", "anda")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
def ukur(teks):
    teks = re.sub(r"[@#]\S+|https?://\S+", "", teks)
    kal = [k for k in re.split(r"[.!?\n|]+", teks) if len(k.split()) > 1]
    kata = re.findall(r"[a-zA-Z]+(?:-[a-zA-Z]+)*", teks.lower()); n = max(len(kata), 1)
    return {"kata": len(kata), "kata_per_kalimat": median([len(k.split()) for k in kal] or [0]),
            "emoji_per_100": round(100 * len(EMOJI.findall(teks)) / n, 1), "sapaan": {s: kata.count(s) for s in SAPAAN if s in kata}}
def contoh(teks): return [c for c in re.split(r"^---$", teks, flags=re.M) if c.strip()]
def ciri(daftar):
    """Kata yang muncul di minimal 2 caption; sekali saja belum jadi pola."""
    umum = set("yang dan di ke dari ini itu untuk dengan juga saya aku kamu ada bisa sudah lagi buat sama the to a of my".split())
    hit = {}
    for c in daftar:
        for k in set(re.findall(r"[a-z]{4,}", re.sub(r"[@#]\S+", "", c.lower()))) - umum: hit[k] = hit.get(k, 0) + 1
    return [k for k, n in sorted(hit.items(), key=lambda x: (-x[1], x[0])) if n >= 2][:12]
def banding(asli, naskah):
    out = []; a, b = asli["kata_per_kalimat"], naskah["kata_per_kalimat"]
    if a and not .5 <= b / a <= 1.5: out.append(f"kalimat naskah {b:.0f} kata, biasanya {a:.0f}")
    asing = [s for s in naskah["sapaan"] if s not in asli["sapaan"]]
    if asing: out.append("sapaan yang tidak pernah dipakai: " + ", ".join(asing))
    if naskah["emoji_per_100"] > asli["emoji_per_100"] + 1: out.append("emoji lebih banyak dari biasanya")
    return out
if __name__ == "__main__":
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    t = Path(sys.argv[1]).read_text(encoding="utf-8"); c = contoh(t); a = ukur(t)
    print(f"{len(c)} caption" + ("" if len(c) >= 5 else " (kurang dari 5: suara masih tebakan)")); print(a); print("muncul di 2+ caption:", ", ".join(ciri(c)))
    if len(sys.argv) == 3:
        n = Path(sys.argv[2]).read_text(encoding="utf-8")
        n = "\n".join(re.findall(r"^## (?:Hook|Isi|Aksi|Caption)\s*\n(.*?)(?=^## |\Z)", n, re.S | re.M)) or n
        print("\n".join("BEDA " + x for x in banding(a, ukur(re.sub(r"^Slide \d+: ", "", n, flags=re.M)))) or "SESUAI")
