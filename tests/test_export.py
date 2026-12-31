import io
import json
import tempfile
import unittest
from contextlib import closing, redirect_stderr, redirect_stdout
from pathlib import Path

from prompt_vault.__main__ import connect, main, save


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "drafts #1.db"

    def seed(self):
        with closing(connect(self.path)) as db:
            save(db, "summary", '第一行\nSay "hello".', "writing,中文")
            save(db, "summary-extra", "Another prompt", "notes")
            save(db, "summary", "Second version\nwith details", "revision")
            return [dict(row) for row in db.execute("SELECT * FROM prompts ORDER BY id")]

    def export(self, *names):
        output = io.StringIO()
        with redirect_stdout(output):
            main(["--db", str(self.path), "export", *names])
        return json.loads(output.getvalue())

    def test_export_all_versions_matches_database_rows(self):
        expected = self.seed()
        rows = self.export()
        self.assertEqual(rows, expected)
        self.assertEqual([row["id"] for row in rows], sorted(row["id"] for row in rows))
        self.assertEqual(rows[0]["body"], '第一行\nSay "hello".')
        self.assertEqual(rows[0]["tags"], "writing,中文")

    def test_export_filters_by_exact_name(self):
        expected = self.seed()
        self.assertEqual(self.export("summary"), [expected[0], expected[2]])
        self.assertEqual(self.export("Summary"), [])
        self.assertEqual(self.export("unknown"), [])

    def test_export_empty_database(self):
        with closing(connect(self.path)):
            pass
        self.assertEqual(self.export(), [])

    def test_export_missing_database_does_not_create_it(self):
        errors = io.StringIO()
        with redirect_stderr(errors), self.assertRaises(SystemExit) as exit_info:
            main(["--db", str(self.path), "export"])
        self.assertEqual(exit_info.exception.code, 2)
        self.assertIn(str(self.path), errors.getvalue())
        self.assertFalse(self.path.exists())

    def test_export_leaves_database_bytes_unchanged(self):
        self.seed()
        original = self.path.read_bytes()
        self.export()
        self.export("summary")
        self.assertEqual(self.path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
