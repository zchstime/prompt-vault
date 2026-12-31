import tempfile, unittest
from contextlib import closing
from pathlib import Path
from prompt_vault.__main__ import connect, diff, save, search

class Tests(unittest.TestCase):
    def test_version_diff_and_search(self):
        with tempfile.TemporaryDirectory() as d:
            with closing(connect(Path(d) / "v.db")) as db:
                a = save(db, "summary", "Be brief", "writing")
                b = save(db, "summary", "Be concise", "writing")
                self.assertIn("+Be concise", diff(db, "summary", a, b))
                self.assertEqual(len(search(db, "concise")), 1)

if __name__ == "__main__": unittest.main()
