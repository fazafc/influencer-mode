#!/usr/bin/env python3
"""Tanam kesalahan pada naskah contoh dan pastikan pemeriksa menangkapnya."""
import sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "scripts"))
from cek_konten import cek
asli = (R / "contoh/naskah-prompt-panjang.md").read_text(encoding="utf-8")
def tambah(s): return asli.replace("## Aksi", s + "\n\n## Aksi")
kasus = {
    "naskah bersih": (asli, None),
    "klaim tanpa sumber": (tambah("Ada 80% orang salah."), "klaim tanpa sumber"),
    "sumber yatim": (tambah("Ada 80% orang salah [S1]."), "tidak punya rincian"),
    "hinaan": (tambah("Dasar goblok."), "hinaan"),
    "janji mutlak": (tambah("Ini dijamin."), "janji mutlak"),
    "mengaku dr. Tirta": (tambah("Saya dr. Tirta."), "mengaku"),
    "terlalu panjang": (tambah("kata " * 100), "target 45"),
    "tanpa durasi": (asli.replace("durasi_detik: 45\n", ""), "durasi_detik"),
    "tanpa hook": (asli.replace("## Hook", "## Lain"), "'hook'"),
}
gagal = 0
for nama, (teks, harap) in kasus.items():
    err = [p for l, p in cek(teks) if l == "ERROR"]
    ok = not err if harap is None else any(harap in p for p in err)
    gagal += not ok
    print("OK   " if ok else "GAGAL", nama, "" if ok else err)
sumber = tambah("Ada 80% orang salah [S1].") + "\n[S1] Contoh, 2026, https://example.com\n"
ok = not [p for l, p in cek(sumber) if l == "ERROR"]; gagal += not ok
print("OK   " if ok else "GAGAL", "klaim bersumber diterima")
for f in sorted((R / "contoh").glob("*.md")):
    ok = not [p for l, p in cek(f.read_text(encoding="utf-8")) if l == "ERROR"]; gagal += not ok
    print("OK   " if ok else "GAGAL", f.name)
from belajar import eksperimen, referensi, baca, label, tebakan
def b(versi, nilai): return [dict(jangkauan="1000", variabel="hook", versi=versi, metrik="bagikan", bagikan=str(x)) for x in nilai]
def h(a, c): return "\n".join(eksperimen(b("angka", a) + b("istilah", c)))

# Synthetic observations: hidden likes must remain missing, not zero.
syn = [dict(akun="contoh", suka=str(i), komentar="1", dicek="2027-01-09", terbit="2027-01-01", disematkan="tidak", hook="Contoh", cta="tidak", mekanisme="contoh", format="carousel") for i in range(11)] + [dict(akun="contoh", suka="", komentar="1")]
from suara import banding, ukur
aturan = {"aturan": [{"pola": r"\bsaya\b", "ganti": "Pakai aku."}]}
uji = {"unggul jelas diterima": "UNGGUL: angka" in h([20, 21, 22, 23, 24], [10, 11, 12, 13, 14]),
       "beda tipis ditolak": "TIDAK TERBUKTI" in h([10, 20, 11, 19, 15], [9, 21, 12, 18, 14]),
       "4 data tetap DUGAAN": "DUGAAN" in h([20, 21, 22, 23, 24], [10, 11, 12, 13]),
       "satu versi tanpa pemenang": "BELUM ADA PEMBANDING" in "\n".join(eksperimen(b("angka", [1, 2]))),
       "suka tersembunyi tidak dihitung": "12 postingan, 11 punya metrik" in "\n".join(referensi(syn)),
       "aturan brand menolak": any("Pakai aku" in p for l, p in cek(tambah("Menurut saya begitu."), aturan)),
       "aturan brand tidak salah tangkap": not any("aturan brand" in p for l, p in cek(tambah("Menurut aku begitu."), aturan)),
       "suara asing terdeteksi": bool(banding(ukur("Aku lari pagi ini."), ukur("Gue lari pagi ini."))),
       "suara sama diterima": banding(ukur("Aku lari pagi ini."), ukur("Aku jalan sore ini.")) == []}
for nama, ok in uji.items():
    gagal += not ok; print("OK   " if ok else "GAGAL", nama)
import json
from datetime import date
from cek_brand import cek as brand
tpl = json.loads((R / "references/brand.contoh.json").read_text(encoding="utf-8"))
siap = {**tpl, "instagram": "@contoh", "peran": "pemilik", "diperiksa": "2026-12-23", "dikonfirmasi": True, "penonton": "pelari baru",
        "warna": {"latar": "#FFFFFF", "teks": "#123456", "aksen": "#E05A47"},
        "tone": {"sapaan": "kamu", "bahasa": "Indonesia santai", "tingkat_gas": 2},
        "kepribadian": [{"sifat": "tenang", "bukti": "contoh"}], "contoh_suara": ["Pelan juga jalan."]}
H = date(2026, 12, 24)
uji = {"brand lengkap siap": brand(siap, H) == [], "template ditolak": bool(brand(tpl, H)),
       "tanpa Instagram ditolak": "instagram belum diisi" in brand({**siap, "instagram": ""}, H),
       "belum dikonfirmasi ditolak": bool(brand({**siap, "dikonfirmasi": False}, H)),
       "kontras rendah ditolak": any("kontras" in x for x in brand({**siap, "warna": {"latar": "#FFFFFF", "teks": "#EEEEEE", "aksen": "#000000"}}, H)),
       "audit lama ditolak": "audit lewat 90 hari" in brand(siap, date(2027, 4, 1))}
for nama, ok in uji.items():
    gagal += not ok; print("OK   " if ok else "GAGAL", nama)
from cek_brief import cek as brief
BR = """---
tugas: jangkau
penonton: karyawan 30-an yang menunda tes
sudut: berat turun 12 kg karena surat kantor
bukti: hasil tes
format: carousel 6 slide
alasan_dibagikan: untuk teman kantor
ukuran: bagikan
dikonfirmasi: ya
---
## Cerita mentah
Jadi waktu itu aku dapat surat dari kantor, malu banget, terus mulai jalan kaki tiap pagi sama istri, dan setahun kemudian beratku turun 12 kg tanpa diet aneh-aneh.
## Istilah
Angle: sudut yang hanya kamu punya.
Proof: bukti sebelum saran.
"""
def bt(a, c): assert a in BR, a; return brief(BR.replace(a, c))
uji = {"brief lengkap siap": brief(BR) == [],
       "angka karangan ditolak": any("angka tidak ada" in x for x in bt("turun 12 kg karena", "turun 21 kg karena")),
       "dua tugas ditolak": any("satu saja" in x for x in bt("tugas: jangkau", "tugas: jangkau dan ajak")),
       "ukuran tidak cocok ditolak": any("ukuran untuk" in x for x in bt("ukuran: bagikan", "ukuran: simpan")),
       "penonton umum ditolak": any("terlalu umum" in x for x in bt("karyawan 30-an yang menunda tes", "semua orang")),
       "bidang kosong ditolak": "bukti belum diisi" in bt("bukti: hasil tes", "bukti:"),
       "brief belum dikonfirmasi ditolak": bool(bt("dikonfirmasi: ya", "dikonfirmasi: belum"))}
for nama, ok in uji.items():
    gagal += not ok; print("OK   " if ok else "GAGAL", nama)

from bahasa import periksa
kaku = "Dalam studi observasional, kelompok yang mengalami penurunan durasi dikaitkan dengan peningkatan penggunaan layar. Studi ini bukan bukti sebab-akibat. Survei lain menunjukkan peningkatan rata-rata. Ini bukan penyebab."
enak = "Hari ini aku jalan ke taman. Awalnya mau duduk saja, tapi cuaca enak, jadi lanjut satu putaran."
from belajar import label, tebakan
def tb(benar, salah, kapan="2027-01-01"): return [dict(kode=str(i), ditebak=kapan, terbit="2027-01-02", tebakan="atas", hasil="atas" if i < benar else "bawah") for i in range(benar + salah)]
p = "\n".join(periksa(kaku))
uji = {"bahasa laporan tertangkap": "seperti laporan" in p, "batas berulang diperiksa": "gabungkan bila maknanya sama" in p,
       "caption alami lolos": periksa(enak) == [], "sumber tidak dinilai": periksa("## Caption\n" + enak + "\n## Sumber\n" + kaku) == [],
       "terjemahan tertangkap": "kata kerjanya" in "\n".join(periksa("Kamu harus melakukan perubahan.")),
       "selisih acak bukan pola": label([1, 5, 3, 7, 9], [2, 4, 6, 8, 10], 1) == "BELUM TERBUKTI",
       "selisih jelas jadi pola": label([20, 21, 22, 23, 24, 25], [1, 2, 3, 4, 5, 6], 1) == "POLA",
       "koreksi banyak uji": label([20, 21, 22, 23, 24], [1, 2, 3, 4, 5], 40) == "BELUM TERBUKTI",
       "empat data bukan pola": label([20, 21, 22, 23], [1, 2, 3, 4, 5], 1) == "DUGAAN",
       "tebakan jitu diagnostik": "LEBIH BAIK" in tebakan(tb(9, 1))[-1], "tebakan biasa tidak terbukti": "BELUM TERBUKTI" in tebakan(tb(6, 4))[-1],
       "tebakan sesudah tayang ditolak": "Tidak dihitung" in tebakan(tb(1, 0, "2027-01-09"))[0], "tebakan hari yang sama ditolak": "Tidak dihitung" in tebakan(tb(1, 0, "2027-01-02"))[0]}
for nama, ok in uji.items():
    gagal += not ok; print("OK   " if ok else "GAGAL", nama)
sys.exit(bool(gagal))
