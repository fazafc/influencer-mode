#!/usr/bin/env python3
"""Cari kalimat berbau laporan atau terjemahan. Pakai: bahasa.py naskah.md
Hanya petunjuk, tidak menilai kebenaran dan tidak menggagalkan naskah. Lihat references/bahasa.md."""
import re, sys
from pathlib import Path

LAPORAN = r"\b(berkaitan|dikaitkan|kelompok|studi|survei|rata-rata|observasional|sebab-akibat|partisipan|responden|signifikan|asosiasi|uji acak)\b"
BENDA = r"\b(pe[mnrl]?\w{3,}an|ke\w{3,}an)\b"
BUKAN_BENDA = {"kemudian", "kelihatan", "ketahuan", "kesempatan", "kebanyakan", "keduluan", "ketinggalan", "kebetulan", "kesehatan", "perusahaan", "pekerjaan", "makanan", "pertanyaan", "pertemanan", "keuangan", "pelan", "pekan", "perempuan", "kenyataan", "kebiasaan", "penelitian", "kecapekan", "kedengaran", "keingetan"}
ORANG = r"\b(aku|saya|gue|kamu|kalian|kita|kami|lo)\b|\b\w{3,}(?:ku|mu)\b"
BUKAN_ORANG = {"buku", "laku", "suku", "paku", "kaku", "siku", "beku", "tamu", "jamu", "ilmu", "temu", "ragu", "semu", "bumbu", "perilaku", "berlaku", "pelaku", "ketemu", "bertemu", "jemu"}
KAKU = {r"\b(melakukan|memberikan|mengalami) \w+(an|si)\b": "pakai kata kerjanya", r"\b(adalah|merupakan)\b": "sering bisa dihapus",
        r"\bmemberi perhatian pada\b": "terjemahan, tulis kegiatannya", r"\bhal tersebut\b": "sebut bendanya",
        r"\b(jika|ketika) anda\b": "sebut kejadiannya", r"\bpada dasarnya\b": "hapus", r"\bdalam rangka\b": "untuk", r"\bsecara (signifikan|konsisten|efektif|optimal)\b": "sebut seberapa atau bagaimana"}
BATAS = r"bukan (bukti|sebab|penyebab|aturan|patokan)|belum tentu|observasional|sebab-akibat|bukan berarti|mungkin (berbeda|bukan)"

def teks(isi):
    """Hanya yang dibaca penonton. Tanpa bagian yang dikenal, seluruh berkas dinilai."""
    b = re.findall(r"^## (?:Hook|Isi|Aksi|Caption|Slides?)(?: *\([^\n]*)? *\n(.*?)(?=^## |\Z)", isi, re.S | re.M | re.I)
    t = "\n".join(b) or isi
    t = re.sub(r"^(Sumber\b.*|#\w.*)$", "", t, flags=re.M | re.I)
    return re.sub(r"\[(?:S\d+|KONFIRMASI[^\]]*)\]|https?://\S+|[@#]\w\S*", "", t)

def periksa(isi):
    t = teks(isi); out = []; n = len(re.findall(r"[^\W\d_]+", t)) or 1
    kal = [k.strip() for k in re.split(r"(?<=[.!?])\s+|\n+", t) if k.strip()]
    lap = re.findall(LAPORAN, t, re.I)
    if len(lap) >= 3 and 1000 * len(lap) / n > 15: out.append("terdengar seperti laporan: " + ", ".join(dict.fromkeys(x.lower() for x in lap)))
    benda = [x for x in re.findall(BENDA, t, re.I) if x.lower() not in BUKAN_BENDA]
    if len(benda) >= 4 and 1000 * len(benda) / n > 25: out.append("banyak kata benda, cari kata kerjanya: " + ", ".join(dict.fromkeys(x.lower() for x in benda)))
    orang = [m.group(0) for m in re.finditer(ORANG, t, re.I) if m.group(0).lower() not in BUKAN_ORANG]
    if n >= 60 and 1000 * len(orang) / n < 20: out.append(f"hampir tidak ada orangnya: {len(orang)} aku/kamu/kita dalam {n} kata")
    batas = [k for k in kal if re.search(BATAS, k, re.I)]
    if len(batas) > 1: out.append(f"batas disebut {len(batas)} kali, gabungkan bila maknanya sama: " + " | ".join(k[:70] for k in batas))
    for pola, saran in KAKU.items():
        for m in re.finditer(pola, t, re.I): out.append(f"{m.group(0)!r}: {saran}")
    out += [f"'yang' tiga kali: {k[:90]!r}" for k in kal if len(re.findall(r"\byang\b", k, re.I)) > 2]
    out += [f"{len(k.split())} kata dalam satu kalimat: {k[:90]!r}" for k in kal if len(k.split()) > 25]
    return out

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    h = periksa(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print("\n".join("PERIKSA " + x for x in h) or "LANCAR menurut skrip. Tetap baca keras-keras.")
