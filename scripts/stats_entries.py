import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


def compute_stats(input_path: Path) -> dict[str, Any]:
    by_module: Counter[str] = Counter()
    by_dialect: Counter[str] = Counter()
    by_tier: Counter[str] = Counter()
    by_status: Counter[str] = Counter()
    total_records = 0
    malformed_lines = 0

    with input_path.open("r", encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if not stripped:
                continue
            try:
                record = json.loads(stripped)
            except json.JSONDecodeError:
                malformed_lines += 1
                continue

            if not isinstance(record, dict):
                malformed_lines += 1
                continue

            total_records += 1
            by_module[str(record.get("module", "unknown"))] += 1
            by_dialect[str(record.get("dialect_label") or "unspecified")] += 1
            by_tier[str(record.get("access_tier", "unknown"))] += 1
            by_status[str(record.get("verification_status", "unknown"))] += 1

    return {
        "file": str(input_path),
        "total_records": total_records,
        "malformed_lines": malformed_lines,
        "by_module": dict(sorted(by_module.items())),
        "by_dialect": dict(sorted(by_dialect.items())),
        "by_access_tier": dict(sorted(by_tier.items())),
        "by_verification_status": dict(sorted(by_status.items())),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute SLR dataset statistics")
    parser.add_argument("--input", required=True, type=Path, help="Path to JSONL dataset")
    args = parser.parse_args()

    summary = compute_stats(args.input)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
