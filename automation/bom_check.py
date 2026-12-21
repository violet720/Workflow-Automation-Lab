"""Compare two flat BOM CSV files by part number; never modify inputs."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    records = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not {"part_id", "name", "quantity", "revision"} <= set(reader.fieldnames or []):
            raise ValueError(f"Missing required columns: {path.name}")
        for row in reader:
            key = row["part_id"].strip()
            if not key or key in records:
                raise ValueError(f"Blank or duplicate part_id: {path.name}: {key}")
            quantity = int(row["quantity"])
            revision = row["revision"].strip()
            if quantity < 0 or not revision:
                raise ValueError(f"Invalid quantity or revision: {key}")
            records[key] = (row["name"], quantity, revision)
    return records

def compare(rd, erp):
    results = []
    for key in sorted(rd.keys() | erp.keys()):
        a, b = rd.get(key), erp.get(key)
        if a is None:
            status = "僅 ERP 有料號"
        elif b is None:
            status = "僅 RD 有料號"
        else:
            differences = []
            if a[1] != b[1]:
                differences.append("數量異常")
            if a[2] != b[2]:
                differences.append("版本異常")
            status = "、".join(differences) or "一致"
        results.append([key, (a or b)[0], a[1] if a else "", b[1] if b else "",
                        a[2] if a else "", b[2] if b else "", status])
    return results

def main():
    rows = compare(load(ROOT / "data/RD_BOM.csv"), load(ROOT / "data/ERP_BOM.csv"))
    out = ROOT / "automation/output"
    out.mkdir(parents=True, exist_ok=True)
    with (out / "bom-result.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["料號", "零件", "RD數量", "ERP數量", "RD版本", "ERP版本", "比對結果"])
        writer.writerows(rows)
    matched = sum(row[-1] == "一致" for row in rows)
    rate = f"{matched / len(rows):.1%}" if rows else "N/A"
    summary = f"物料種類：{len(rows)}\n一致：{matched}\n異常：{len(rows)-matched}\n一致率：{rate}\n"
    (out / "summary.txt").write_text(summary, encoding="utf-8")
    print(summary)

if __name__ == "__main__":
    main()
