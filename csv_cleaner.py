"""Zero-dependency CSV cleaner: trims whitespace, drops empty rows, deduplicates by key column."""
import argparse, csv, pathlib

def clean_csv(src: pathlib.Path, dst: pathlib.Path, dedup_col: str | None):
    with open(src, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = [c.strip() for c in (reader.fieldnames or [])]
        seen, cleaned = set(), []
        for row in reader:
            item = {k.strip(): (v or "").strip() for k, v in row.items() if k}
            if not any(item.values()):
                continue
            if dedup_col and dedup_col in item:
                key = item[dedup_col].lower()
                if key in seen:
                    continue
                seen.add(key)
            cleaned.append(item)
    with open(dst, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(cleaned)
    print(f"Cleaned {len(cleaned)} rows -> {dst}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--in", dest="src", required=True)
    p.add_argument("--out", dest="dst", required=True)
    p.add_argument("--dedup", default=None)
    a = p.parse_args()
    clean_csv(pathlib.Path(a.src), pathlib.Path(a.dst), a.dedup)
