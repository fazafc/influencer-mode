#!/usr/bin/env python3
"""Ringkas snapshot Insights CSV privat; hanya baca, tanpa jaringan.

Satu post per jendela observasi, per akun/format/distribusi/cohort.
Data kosong tidak dianggap 0. Output deskriptif, bukan uji kausal.
Skema: playbooks/evaluasi.md.
"""
import argparse
import csv
import json
import math
from collections import defaultdict
from datetime import datetime
from statistics import median

REQUIRED = ("account", "post_id", "format", "distribution", "cohort",
            "published_at", "observed_at")
FORMATS = {"story", "reel", "carousel", "photo"}
DISTRIBUTIONS = {"organic", "collab", "paid", "pinned", "mixed", "unknown"}
COUNTS = ("reach", "non_follower_reach", "likes", "comments", "shares",
          "saves", "follows", "views")
FLOATS = ("avg_watch_seconds", "duration_seconds")
MISSING = {"", "na", "n/a", "null", "unknown"}

def number(raw, integer=True):
    if raw is None or str(raw).strip().lower() in MISSING:
        return None
    try:
        v = float(raw)
    except (TypeError, ValueError):
        raise ValueError("metrik bukan angka")
    if not math.isfinite(v) or v < 0 or (integer and not v.is_integer()):
        raise ValueError("metrik harus nonnegatif dan finite; count berupa bilangan bulat")
    return int(v) if integer else v

def instant(raw):
    t = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    if t.utcoffset() is None:
        raise ValueError("timestamp harus punya zona waktu")
    return t

def window(published, observed):
    age = (observed - published).total_seconds() / 3600
    if age < 0:
        raise ValueError("observasi mendahului publikasi")
    return "48h" if 36 <= age <= 60 else "7d" if 144 <= age <= 192 else "other"

def summary(values):
    values = [x for x in values if x is not None]
    return {"n": len(values), "median": round(median(values), 3) if values else None}

def analyze(rows):
    groups = defaultdict(list)
    seen = set()
    warnings = []
    for line, row in enumerate(rows, 2):
        try:
            fields = [str(row.get(k) or "").strip() for k in REQUIRED]
            if not all(fields):
                raise ValueError("field wajib kosong")
            account, post, fmt, dist, cohort, p, o = fields
            if fmt not in FORMATS or dist not in DISTRIBUTIONS:
                raise ValueError("format/distribution tidak dikenal")
            age_window = window(instant(p), instant(o))
            key = (account, post, age_window)
            if key in seen:
                raise ValueError("snapshot post/jendela duplikat; pilih satu sebelum analisis")
            seen.add(key)
            vals = {k: number(row.get(k)) for k in COUNTS}
            vals.update({k: number(row.get(k), integer=False) for k in FLOATS})
            reach = vals["reach"]
            if reach == 0 and any((vals[k] or 0) > 0 for k in
                                  ("likes", "comments", "shares", "saves", "follows",
                                   "non_follower_reach", "views")):
                warnings.append({"line": line, "issue": "reach 0 tidak konsisten; diperlakukan tidak diketahui"})
                vals["reach"] = reach = None
            nf = vals["non_follower_reach"]
            if reach is not None and nf is not None and nf > reach:
                warnings.append({"line": line, "issue": "non-follower reach melebihi reach; dikeluarkan"})
                vals["non_follower_reach"] = nf = None
            for metric in ("shares", "saves", "follows"):
                count = vals[metric]
                vals[metric + "_per_1000_reach"] = (
                    1000 * count / reach if reach and count is not None else None)
            vals["non_follower_reach_pct"] = 100 * nf / reach if reach and nf is not None else None
            groups[(account, fmt, dist, age_window, cohort)].append(vals)
        except (ValueError, TypeError) as exc:
            raise ValueError(f"baris {line}: {exc}") from None
    report = []
    for (account, fmt, dist, age_window, cohort), records in sorted(groups.items()):
        metrics = {k: summary([r[k] for r in records]) for k in records[0]}
        # Gate berlaku per metrik, bukan sekadar jumlah unggahan.
        age_dist_ok = age_window != "other" and dist not in {"mixed", "unknown"}
        comparable_metrics = [k for k, v in metrics.items() if age_dist_ok and v["n"] >= 5]
        report.append({"account": account, "format": fmt, "distribution": dist,
                       "window": age_window, "cohort": cohort, "posts": len(records),
                       "comparable_metrics": comparable_metrics,
                       "metrics": metrics})
    return {"cohorts": report, "warnings": warnings,
            "note": "Bandingkan hanya akun/format/distribution/window yang sama dan n>=5 per metrik per varian; bukan bukti kausal."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    args = parser.parse_args()
    with open(args.csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not set(REQUIRED).issubset(reader.fieldnames):
            parser.error("header CSV kurang: " + ", ".join(REQUIRED))
        try:
            result = analyze(reader)
        except ValueError as exc:
            parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
