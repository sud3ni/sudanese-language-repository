import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

VALID_MODULES = {
    "lexicon",
    "corpus",
    "dialect_atlas",
    "speech",
    "semantics",
    "translation",
    "cultural_knowledge",
    "nlp",
    "ai_datasets",
    "benchmarks",
}

VALID_TIERS = {"public", "restricted", "private"}
VALID_STATUSES = {"unverified", "community_reviewed", "expert_verified"}
REQUIRED_FIELDS = {
    "id",
    "module",
    "raw_text",
    "language_code",
    "access_tier",
    "source_id",
    "license",
    "verification_status",
}

ARABIC_DIACRITICS = re.compile(r"[\u064B-\u065F\u0670]")
WHITESPACE_RE = re.compile(r"\s+")


def normalize_arabic_text(text: str) -> str:
    text = ARABIC_DIACRITICS.sub("", text)
    text = re.sub(r"[إأآا]", "ا", text)
    text = re.sub(r"ى", "ي", text)
    text = re.sub(r"ؤ", "و", text)
    text = re.sub(r"ئ", "ي", text)
    text = re.sub(r"ة", "ه", text)
    text = WHITESPACE_RE.sub(" ", text).strip()
    return text


def validate_entry(entry: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    missing = REQUIRED_FIELDS - set(entry.keys())
    if missing:
        errors.append(f"Missing required fields: {sorted(missing)}")

    if entry.get("module") not in VALID_MODULES:
        errors.append(f"Invalid module: {entry.get('module')}")

    if entry.get("access_tier") not in VALID_TIERS:
        errors.append(f"Invalid access_tier: {entry.get('access_tier')}")

    if entry.get("verification_status") not in VALID_STATUSES:
        errors.append(f"Invalid verification_status: {entry.get('verification_status')}")

    raw_text = entry.get("raw_text")
    if not isinstance(raw_text, str) or not raw_text.strip():
        errors.append("raw_text must be a non-empty string")

    return errors


def entry_fingerprint(entry: dict[str, Any], norm_text: str) -> str:
    payload = f"{entry.get('module', '')}|{entry.get('language_code', '')}|{norm_text}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def process_file(input_path: Path, output_path: Path) -> dict[str, int]:
    seen_hashes: set[str] = set()
    stats = {"total": 0, "accepted": 0, "invalid": 0, "duplicates": 0}

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with input_path.open("r", encoding="utf-8") as infile, output_path.open(
        "w", encoding="utf-8"
    ) as outfile:
        for line_num, line in enumerate(infile, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            stats["total"] += 1

            try:
                record = json.loads(stripped)
            except json.JSONDecodeError:
                stats["invalid"] += 1
                print(f"[WARN] Line {line_num}: invalid JSON")
                continue

            if not isinstance(record, dict):
                stats["invalid"] += 1
                print(f"[WARN] Line {line_num}: record must be a JSON object")
                continue

            errors = validate_entry(record)
            if errors:
                stats["invalid"] += 1
                print(f"[WARN] Line {line_num} ({record.get('id', 'no-id')}): {'; '.join(errors)}")
                continue

            norm_text = normalize_arabic_text(record["raw_text"])
            fp = entry_fingerprint(record, norm_text)
            if fp in seen_hashes:
                stats["duplicates"] += 1
                continue

            seen_hashes.add(fp)
            record["normalized_text"] = norm_text
            outfile.write(json.dumps(record, ensure_ascii=False) + "\n")
            stats["accepted"] += 1

    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description="SLR linguistic entry processor")
    parser.add_argument("--input", required=True, type=Path, help="Input JSONL file")
    parser.add_argument("--output", required=True, type=Path, help="Output JSONL file")
    args = parser.parse_args()

    stats = process_file(args.input, args.output)
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
