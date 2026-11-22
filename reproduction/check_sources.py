"""Check the bytes distributed in this checkout against the Zenodo source index."""
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    with (ROOT / "docs" / "artifact-origins.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    for row in rows:
        path = ROOT / row["repository_path"]
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != row["sha256"]:
            raise SystemExit(f"SHA-256 mismatch: {row['repository_path']}")
    print(f"Verified {len(rows)} published artifacts.")


if __name__ == "__main__":
    main()
