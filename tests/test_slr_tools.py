import tempfile
import unittest
from pathlib import Path

from scripts.process_entries import normalize_arabic_text, process_file
from scripts.stats_entries import compute_stats


class TestSLRTools(unittest.TestCase):
    def test_normalization_and_processing(self):
        lines = [
            '{"id":"t1","module":"lexicon","raw_text":"حَبَّابَك","language_code":"apd","access_tier":"public","source_id":"s1","license":"CC-BY-SA-4.0","verification_status":"unverified"}',
            '{"id":"t2","module":"lexicon","raw_text":"حبابك","language_code":"apd","access_tier":"public","source_id":"s1","license":"CC-BY-SA-4.0","verification_status":"unverified"}',
            '{"id":"t3","module":"bad_module","raw_text":"اختبار","language_code":"apd","access_tier":"public","source_id":"s1","license":"CC-BY-SA-4.0","verification_status":"unverified"}'
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            in_path = Path(tmpdir) / "in.jsonl"
            out_path = Path(tmpdir) / "out.jsonl"
            in_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

            stats = process_file(in_path, out_path)
            self.assertEqual(stats, {"total": 3, "accepted": 1, "invalid": 1, "duplicates": 1})
            self.assertEqual(normalize_arabic_text("الزَّول"), "الزول")

            summary = compute_stats(out_path)
            self.assertEqual(summary["total_records"], 1)
            self.assertEqual(summary["by_module"], {"lexicon": 1})


if __name__ == "__main__":
    unittest.main()
