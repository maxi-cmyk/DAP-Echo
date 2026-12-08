#!/usr/bin/env python3
"""Validate Echo's local test-set labels CSV against taxonomy.json and print progress."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

DEFAULT_TAXONOMY = Path(__file__).parent / "taxonomy.json"


def validate_labels(csv_path: Path, taxonomy_path: Path, images_dir: Path | None) -> int:
    taxonomy = json.loads(taxonomy_path.read_text(encoding="utf-8"))
    fields = taxonomy["fields"]
    required_cols = ["filename", *fields.keys()]

    errors: list[str] = []
    seen_files: set[str] = set()
    counters: dict[str, Counter[str]] = {k: Counter() for k in fields}
    row_count = 0

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            print("ERROR: CSV file is empty.")
            return 1

        missing_cols = [c for c in required_cols if c not in reader.fieldnames]
        if missing_cols:
            print(f"ERROR: Missing required columns: {missing_cols}")
            return 1

        for line_no, row in enumerate(reader, start=2):
            row_count += 1
            fname = (row.get("filename") or "").strip()
            if not fname:
                errors.append(f"Line {line_no}: empty filename")
            elif fname in seen_files:
                errors.append(f"Line {line_no}: duplicate filename '{fname}'")
            else:
                seen_files.add(fname)
                if images_dir is not None and not (images_dir / fname).exists():
                    errors.append(f"Line {line_no}: image file not found: {images_dir / fname}")

            for col, spec in fields.items():
                raw = (row.get(col) or "").strip()
                allowed = set(spec["values"])
                if not raw:
                    errors.append(f"Line {line_no}: empty '{col}'")
                    continue
                if spec["multi_label"]:
                    sep = spec.get("separator", "|")
                    vals = [v.strip() for v in raw.split(sep) if v.strip()]
                else:
                    vals = [raw]
                for v in vals:
                    if v not in allowed:
                        errors.append(
                            f"Line {line_no}: invalid value '{v}' for '{col}' "
                            f"(allowed: {sorted(allowed)})"
                        )
                    else:
                        counters[col][v] += 1

    target_min = taxonomy["target_size"]["min_photos"]
    target_max = taxonomy["target_size"]["max_photos"]
    print(f"Validated {row_count} rows in {csv_path.name} (target: {target_min}-{target_max} photos)")
    for col in ("scene", "era", "life_stage", "sensitive_flags"):
        top = ", ".join(f"{k}:{v}" for k, v in counters[col].most_common(6))
        print(f"  {col:16s} -> {top}")

    if errors:
        print(f"\nFound {len(errors)} validation error(s):")
        for err in errors[:25]:
            print(f"  - {err}")
        if len(errors) > 25:
            print(f"  ... and {len(errors) - 25} more.")
        return 1

    print("\nOK: All rows match taxonomy.json.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Echo local test-set labels CSV.")
    parser.add_argument("csv_path", type=Path, help="Path to labels CSV file.")
    parser.add_argument(
        "--taxonomy",
        type=Path,
        default=DEFAULT_TAXONOMY,
        help="Path to taxonomy.json (defaults to ml/cv/labelling/taxonomy.json).",
    )
    parser.add_argument(
        "--images-dir",
        type=Path,
        default=None,
        help="Optional directory of images to verify every filename exists on disk.",
    )
    args = parser.parse_args()
    return validate_labels(args.csv_path, args.taxonomy, args.images_dir)


if __name__ == "__main__":
    raise SystemExit(main())
