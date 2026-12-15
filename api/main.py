import json
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query

BASE_DIR = Path(__file__).resolve().parent.parent
PUBLIC_DATA_DIR = BASE_DIR / "data" / "public"

app = FastAPI(
    title="Sudanese Language Repository (SLR) API",
    description="Open read/search API for public linguistic entries in SLR.",
    version="0.1.0",
)


def load_public_entries() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    if not PUBLIC_DATA_DIR.exists():
        return entries

    for path in sorted(PUBLIC_DATA_DIR.glob("*.jsonl")):
        with path.open("r", encoding="utf-8") as handle:
            for line in handle:
                stripped = line.strip()
                if not stripped:
                    continue
                record = json.loads(stripped)
                if isinstance(record, dict) and record.get("access_tier") == "public":
                    entries.append(record)
    return entries


@app.get("/health")
def health_check() -> dict[str, Any]:
    entries = load_public_entries()
    return {
        "status": "ok",
        "service": "slr-api",
        "public_entries_count": len(entries),
    }


@app.get("/entries")
def list_entries(
    module: str | None = Query(default=None, description="Filter by module name"),
    dialect: str | None = Query(default=None, description="Filter by dialect_label"),
    q: str | None = Query(default=None, description="Search query across text fields"),
    limit: int = Query(default=20, ge=1, le=200, description="Max results to return"),
) -> dict[str, Any]:
    results = load_public_entries()

    if module:
        results = [item for item in results if item.get("module") == module]

    if dialect:
        results = [item for item in results if item.get("dialect_label") == dialect]

    if q:
        needle = q.strip().lower()
        results = [
            item
            for item in results
            if needle in str(item.get("raw_text", "")).lower()
            or needle in str(item.get("normalized_text", "")).lower()
            or needle in str(item.get("translation_text", "")).lower()
            or needle in str(item.get("notes", "")).lower()
        ]

    sliced = results[:limit]
    return {
        "count": len(sliced),
        "total_matched": len(results),
        "items": sliced,
    }


@app.get("/entries/{entry_id}")
def get_entry(entry_id: str) -> dict[str, Any]:
    for item in load_public_entries():
        if item.get("id") == entry_id:
            return item
    raise HTTPException(status_code=404, detail="Entry not found")
