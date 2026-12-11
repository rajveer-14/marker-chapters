import unittest

from marker_chapters import parse_markers, to_chapters, tc_to_seconds, format_ts
from marker_chapters.cli import main

TSV = "Marker Name\tDescription\tIn\tOut\tDuration\tMarker Type\nHook\t\t00:00:00:00\t00:00:00:00\t00:00:00:00\tComment\nMain idea\t\t00:01:05:12\t00:01:05:12\t00:00:00:00\tComment\n"
CSV = "Marker Name,Description,In\nB,,00:02:00:00\nA,,00:00:30:00\n"


class T(unittest.TestCase):
    def test_tc(self):
        self.assertAlmostEqual(tc_to_seconds("00:01:05:12", 24), 65.5)
        self.assertEqual(tc_to_seconds("01:00:00;00"), 3600)
        with self.assertRaises(ValueError):
            tc_to_seconds("abc")
        with self.assertRaises(ValueError):
            tc_to_seconds("00:61:00:00")

    def test_format(self):
        self.assertEqual(format_ts(65.9), "1:05")
        self.assertEqual(format_ts(3725), "1:02:05")
        self.assertEqual(format_ts(5, True), "0:00:05")

    def test_tsv(self):
        self.assertEqual(to_chapters(parse_markers(TSV, 24)), "0:00 Hook\n1:05 Main idea\n")

    def test_csv_sorted_and_intro(self):
        self.assertEqual(to_chapters(parse_markers(CSV)), "0:00 Intro\n0:30 A\n2:00 B\n")
        self.assertEqual(to_chapters(parse_markers(CSV), False), "0:30 A\n2:00 B\n")

    def test_hours_consistent(self):
        t = "Name,In\nA,00:00:00:00\nB,01:00:00:00\n"
        self.assertEqual(to_chapters(parse_markers(t)), "0:00:00 A\n1:00:00 B\n")

    def test_empty_and_bad(self):
        self.assertEqual(parse_markers(""), [])
        self.assertEqual(to_chapters([]), "")
        with self.assertRaises(ValueError):
            parse_markers("Foo,Bar\n1,2\n")

    def test_cli_missing_file(self):
        self.assertEqual(main(["/nonexistent.csv"]), 1)


if __name__ == "__main__":
    unittest.main()
