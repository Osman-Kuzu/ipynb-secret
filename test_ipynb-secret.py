import json, subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_output_cell(self):
        nb = {"cells": [{"cell_type": "code", "source": ["print(1)\n"], "outputs": [{"text": ["token=abc\n"]}]}]}
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "n.ipynb"
            p.write_text(json.dumps(nb), encoding="utf-8")
            r = subprocess.run([sys.executable, "ipynb-secret.py", str(p)], capture_output=True, text=True, cwd=Path(__file__).parent)
        self.assertEqual(r.returncode, 1)
        self.assertIn("assignment", r.stdout)

if __name__ == "__main__":
    unittest.main()
