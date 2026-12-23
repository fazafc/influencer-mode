#!/usr/bin/env python3
"""Periksa naskah konten. Pakai: cek_konten.py naskah.md [brand.json]. Exit 1 bila ada ERROR.
Batas kata dan tempo adalah heuristik, bukan aturan platform."""
import json, re, sys
from pathlib import Path

KATA_PER_DETIK = 2.8
VIDEO = {"reels", "tiktok", "shorts"}
HINAAN = r"\b(goblok|tolol|bego|dungu|idiot|bodoh)\b"
MUTLAK = r"\b(pasti (sembuh|viral|berhasil|untung|kaya)|dijamin|tanpa risiko|100% (aman|berhasil|ampuh))"
KLISE = r"\b(di era digital|tidak dapat dipungkiri|semoga bermanfaat|krusial|holistik|tahukah kamu|perlu diingat bahwa|kuncinya adalah|mari kita bahas|di dunia yang serba)\b"
SALAM = r"^\W*(halo|hai|hi|selamat (pagi|siang|sore|malam)|assalamu)"
TIRU = r"\b(saya|aku|gue|gua) (adalah )?(dr\.?|dokter) tirta\b|\b(direkomendasikan|didukung) (oleh )?(dr\.?|dokter) tirta\b"

def cek(teks, brand=None):
    out = []
    def lapor(level, pesan): out.append((level, pesan))
    m = re.match(r"---\n(.*?)\n---\n", teks, re.S)
    meta = dict(re.findall(r"^(\w+):\s*(.+?)\s*$", m.group(1), re.M)) if m else {}
    potong = re.split(r"^## +(.+?)\s*$", teks[m.end() if m else 0:], flags=re.M)
    bag = {potong[i].lower(): potong[i + 1].strip() for i in range(1, len(potong) - 1, 2)}
    for nama in ("hook", "isi", "aksi", "sumber"):
        if not bag.get(nama): lapor("ERROR", f"bagian '{nama}' kosong atau tidak ada")
    ucapan = "\n".join(bag.get(k, "") for k in ("hook", "isi", "aksi"))
    publik = ucapan + "\n" + bag.get("caption", "")
    hook = bag.get("hook", "")
    if len(hook.split()) > 20: lapor("WARN", f"hook {len(hook.split())} kata, usahakan 20 atau kurang")
    if re.search(SALAM, hook, re.I): lapor("WARN", "hook dibuka dengan salam")
    platform = meta.get("platform", "").lower()
    if not platform: lapor("ERROR", "platform belum diisi")
    if platform in VIDEO:
        try: detik = int(meta["durasi_detik"])
        except (KeyError, ValueError): detik = 0
        if detik <= 0: lapor("ERROR", "durasi_detik wajib berupa angka positif untuk video")
        else:
            bersih = re.sub(r"\[(S\d+|KONFIRMASI[^\]]*)\]", "", ucapan)
            perlu = len(bersih.split()) / KATA_PER_DETIK
            if perlu > detik * 1.1: lapor("ERROR", f"naskah sekitar {perlu:.0f} detik, target {detik} detik")
    for pola, level, pesan in ((HINAAN, "ERROR", "hinaan"), (MUTLAK, "ERROR", "janji mutlak"),
                               (TIRU, "ERROR", "mengaku atau mengklaim dukungan dr. Tirta"), (KLISE, "WARN", "klise")):
        for x in re.finditer(pola, publik, re.I): lapor(level, f"{pesan}: {x.group(0)!r}")
    if "\u2014" in publik: lapor("WARN", "tanda pisah panjang, pakai titik atau koma")
    if re.search(r"\b(bukan|tidak) (hanya|sekadar|cuma)\b.{0,80}\b(tapi|tetapi|melainkan)\b", publik, re.I): lapor("WARN", "pola 'bukan hanya X tapi Y', langsung ke intinya")
    for no, isi in re.findall(r"^Slide (\d+): (.+)$", publik, re.M):
        if len(isi.split()) > 40: lapor("WARN", f"slide {no} berisi {len(isi.split())} kata, usahakan 40 atau kurang")
    for a in (brand or {}).get("aturan", []):
        for x in re.finditer(a["pola"], publik, re.I): lapor("ERROR", f"aturan brand: {x.group(0)!r}. {a['ganti']}")
    ada = set(re.findall(r"\[(S\d+)\][^\n]*(?:https?://|\d{4})", bag.get("sumber", "")))
    for s in sorted(set(re.findall(r"\[(S\d+)\]", publik)) - ada): lapor("ERROR", f"{s} tidak punya rincian sumber")
    for kal in re.split(r"(?<=[.!?])\s+|\n", publik):
        tanpa = re.sub(r"\[S\d+\]", "", kal)
        if re.search(r"\d+(?:[.,]\d+)?\s*(%|persen|kali|ribu|juta|miliar|triliun)|\b(penelitian|riset|studi|survei)\b", tanpa, re.I) \
           and not re.search(r"\[(S\d+|KONFIRMASI)", kal):
            lapor("ERROR", f"klaim tanpa sumber: {kal.strip()[:80]!r}")
    for x in re.findall(r"\[KONFIRMASI[^\]]*\]", teks): lapor("OPEN", x)
    return out

if __name__ == "__main__":
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    b = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")) if len(sys.argv) == 3 else None
    hasil = cek(Path(sys.argv[1]).read_text(encoding="utf-8"), b)
    for level, pesan in hasil: print(f"{level:5} {pesan}")
    n = {k: sum(l == k for l, _ in hasil) for k in ("ERROR", "WARN", "OPEN")}
    print(f"-- {n['ERROR']} ERROR, {n['WARN']} WARN, {n['OPEN']} OPEN. Kebenaran klaim tidak diperiksa.")
    sys.exit(1 if n["ERROR"] else 0)
