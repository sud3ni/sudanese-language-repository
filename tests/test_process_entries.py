import tempfile
import unittest
from pathlib import Path

from scripts.process_entries import normalize_arabic_text, process_file


class TestProcessEntries(unittest.TestCase):
    def test_normalize_arabic_text(self):
        raw = "الزَّول ده مُؤدَّب، وبيقرأ قراءةً جميلة"
        norm = normalize_arabic_text(raw)
        self.assertEqual(norm, "الزول ده مودب، وبيقرا قراءه جميله")

    def test_process_file_filters_duplicates_and_invalid(self):
        sample_lines = [
            '{"id":"s1","module":"lexicon","raw_text":"حَبَّابَك","language_code":"apd","access_tier":"public","source_id":"src-1","license":"CC-BY-SA-4.0","verification_status":"unverified"}',
            '{"id":"s2","module":"lexicon","raw_text":"حبابك","language_code":"apd","access_tier":"public","source_id":"src-1","license":"CC-BY-SA-4.0","verification_status":"unverified"}',
            '{"id":"s3","module":"bad_mod","raw_text":"اختبار","language_code":"apd","access_tier":"public","source_id":"src-1","license":"CC-BY-SA-4.0","verification_status":"unverified"}',
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            in_path = Path(tmpdir) / "in.jsonl"
            out_path = Path(tmpdir) / "out.jsonl"
            in_path.write_text("\n".join(sample_lines) + "\n", encoding="utf-8")

            stats = process_file(in_path, out_path)
            self.assertEqual(stats, {"total": 3, "accepted": 1, "invalid": 1, "duplicates": 1})
            self.assertTrue(out_path.exists())


if __name__ == "__main__":
    unittest.main()
