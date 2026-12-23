#!/usr/bin/env python3
"""Cari skill di GitHub (hanya membaca). Pakai: cari_skill.py instagram carousel
Bintang menunjukkan popularitas, bukan mutu atau keamanan."""
import json, sys, urllib.parse, urllib.request
def cari(kata):
    q = urllib.parse.urlencode({"q": " ".join(kata) + " skill claude", "sort": "stars", "per_page": 8})
    r = urllib.request.Request("https://api.github.com/search/repositories?" + q, headers={"User-Agent": "skill-search"})
    with urllib.request.urlopen(r, timeout=20) as f: return json.load(f)["items"]
if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    for r in cari(sys.argv[1:]):
        print(f"{r['full_name']} | {r['stargazers_count']} bintang | {(r['license'] or {}).get('spdx_id', 'TANPA LISENSI')} | {r['pushed_at'][:10]} | {(r['description'] or '')[:110]}")
