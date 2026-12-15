import argparse
import json
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any


def load_public_entries(data_dir: Path) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    if not data_dir.exists():
        return entries

    for path in sorted(data_dir.glob("*.jsonl")):
        with path.open("r", encoding="utf-8") as handle:
            for line in handle:
                stripped = line.strip()
                if not stripped:
                    continue
                record = json.loads(stripped)
                if isinstance(record, dict) and record.get("access_tier") == "public":
                    entry_id = str(record.get("id", ""))
                    if entry_id and entry_id in seen_ids:
                        continue
                    if entry_id:
                        seen_ids.add(entry_id)
                    entries.append(record)
    return entries


def search_entries(
    entries: list[dict[str, Any]],
    q: str | None = None,
    module: str | None = None,
    dialect: str | None = None,
    limit: int = 20,
) -> list[dict[str, Any]]:
    results = entries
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
    return results[:limit]


def run_server(data_dir: Path, host: str, port: int) -> None:
    class SLRHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            parsed = urllib.parse.urlparse(self.path)
            qs = urllib.parse.parse_qs(parsed.query)
            entries = load_public_entries(data_dir)

            if parsed.path == "/health":
                payload = {
                    "status": "ok",
                    "service": "slr-stdlib-api",
                    "public_entries_count": len(entries),
                }
                self._send_json(200, payload)
            elif parsed.path == "/entries":
                q = qs.get("q", [None])[0]
                module = qs.get("module", [None])[0]
                dialect = qs.get("dialect", [None])[0]
                try:
                    limit = int(qs.get("limit", ["20"])[0])
                except ValueError:
                    limit = 20
                items = search_entries(entries, q=q, module=module, dialect=dialect, limit=limit)
                self._send_json(200, {"count": len(items), "total_matched": len(items), "items": items})
            else:
                self._send_json(404, {"detail": "Not found"})

        def _send_json(self, status: int, data: dict[str, Any]) -> None:
            raw = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def log_message(self, format: str, *args: Any) -> None:
            return

    server = HTTPServer((host, port), SLRHandler)
    print(f"Serving SLR public entries on http://{host}:{port}")
    server.serve_forever()


def main() -> None:
    parser = argparse.ArgumentParser(description="Search or serve public SLR JSONL entries")
    parser.add_argument("--data-dir", default=Path("data/public"), type=Path)
    parser.add_argument("--q", default=None, help="Search query")
    parser.add_argument("--module", default=None, help="Filter by module")
    parser.add_argument("--dialect", default=None, help="Filter by dialect_label")
    parser.add_argument("--limit", default=20, type=int)
    parser.add_argument("--serve", action="store_true", help="Start local HTTP server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8000, type=int)
    args = parser.parse_args()

    if args.serve:
        run_server(args.data_dir, args.host, args.port)
        return

    entries = load_public_entries(args.data_dir)
    matches = search_entries(entries, q=args.q, module=args.module, dialect=args.dialect, limit=args.limit)
    print(json.dumps({"count": len(matches), "items": matches}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
