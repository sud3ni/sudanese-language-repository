import argparse
import json
from collections import Counter
from pathlib import Path

from scripts.process_entries import process_file


def split_by_module(cleaned_jsonl: Path, output_dir: Path) -> dict[str, int]:
    output_dir.mkdir(parents=True, exist_ok=True)
    writers: dict[str, object] = {}
    counts: Counter[str] = Counter()

    try:
        with cleaned_jsonl.open("r", encoding="utf-8") as handle:
            for line in handle:
                stripped = line.strip()
                if not stripped:
                    continue
                record = json.loads(stripped)
                if not isinstance(record, dict):
                    continue
                if record.get("access_tier") != "public":
                    continue

                module = str(record.get("module", "uncategorized"))
                if module not in writers:
                    target_path = output_dir / f"{module}.jsonl"
                    writers[module] = target_path.open("w", encoding="utf-8")

                writers[module].write(json.dumps(record, ensure_ascii=False) + "\n")
                counts[module] += 1
    finally:
        for stream in writers.values():
            stream.close()

    return dict(sorted(counts.items()))


def main() -> None:
    parser = argparse.ArgumentParser(description="Process and split public SLR entries by module")
    parser.add_argument("--input", required=True, type=Path, help="Raw input JSONL path")
    parser.add_argument(
        "--output-dir",
        default=Path("data/public"),
        type=Path,
        help="Destination directory for public module JSONL files",
    )
    args = parser.parse_args()

    temp_cleaned = args.output_dir / ".cleaned_stage.jsonl"
    proc_stats = process_file(args.input, temp_cleaned)
    split_counts = split_by_module(temp_cleaned, args.output_dir)
    temp_cleaned.unlink(missing_ok=True)

    print(
        json.dumps(
            {
                "processing": proc_stats,
                "exported_by_module": split_counts,
                "output_dir": str(args.output_dir),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
