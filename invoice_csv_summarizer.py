"""Summarize an invoice CSV by status and month."""
import argparse, csv, collections, pathlib

def summarize(src: pathlib.Path):
    by_status = collections.Counter()
    totals = collections.defaultdict(float)
    with open(src, "r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            st = (r.get("Status") or r.get("status") or "Unknown").strip()
            amt_raw = (r.get("Amount") or r.get("amount") or "0").replace("$", "").replace(",", "").strip()
            amt = float(amt_raw) if amt_raw else 0.0
            by_status[st] += 1
            totals[st] += amt
    for st, cnt in by_status.items():
        print(f"{st:12s}: {cnt:4d} invoices | ${totals[st]:,.2f}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--in", dest="src", required=True)
    a = p.parse_args()
    summarize(pathlib.Path(a.src))
