"""The azeotrope screen (scripts/azeotrope_screen.mjs) on the butyl acetate mixture at 1 atm.

Runs only where Node and the pinned CHEPTA are installed (`npm ci`, or CHEPTA_DIR set); skipped otherwise.
"""
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHEPTA = Path(os.environ.get("CHEPTA_DIR", ROOT / "node_modules" / "chepta"))


@unittest.skipUnless(shutil.which("node") and (CHEPTA / "package.json").exists(), "needs node and the pinned chepta")
class AzeotropeScreenTest(unittest.TestCase):
    def test_butyl_acetate_at_one_atmosphere(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "screen.json"
            subprocess.run(
                ["node", str(ROOT / "scripts" / "azeotrope_screen.mjs"),
                 "--components", "acetic-acid,1-butanol,n-butyl-acetate,water", "--pressures", "101.325",
                 "--models", "NRTL", "--sets", "1-butanol+water=fitted-lladosa2008",
                 "--heavy", "n-butyl-acetate", "--json", str(out)],
                check=True, capture_output=True, text=True, cwd=ROOT, env={**os.environ, "CHEPTA_DIR": str(CHEPTA)})
            row = json.loads(out.read_text())["results"][0]
        binary = {"+".join(b["pair"]): b for b in row["binary"]}
        # acid + butanol: maximum-boiling and flagged. Since chepta 0.7.0 the pair is fitted to Grob 2004 (fitted-grob2004):
        # 122.5 C, below the ester's boiling point, as in results-chepta-939ec66/azeotropes. The estimated pair of 0.6.4 gave 126.0 C.
        self.assertEqual(binary["acetic-acid+1-butanol"]["type"], "maximum-boiling")
        self.assertAlmostEqual(binary["acetic-acid+1-butanol"]["T_C"], 122.5, delta=0.2)
        self.assertLess(binary["acetic-acid+1-butanol"]["T_C"], row["pure_C"]["n-butyl-acetate"])
        self.assertTrue(any("acetic-acid + 1-butanol maximum-boiling" in f for f in row["flags"]))
        # butanol + water: heterogeneous, at CHEPTA's three-phase bubble point (366.42 K = 93.3 C)
        bw = binary["1-butanol+water"]
        self.assertTrue(bw["type"].startswith("minimum-boiling, two liquids"))
        self.assertAlmostEqual(bw["T_C"], 93.3, delta=0.2)
        # no ternary acid + butanol + ester azeotrope with the fitted pair (0.6.4's estimated pair gave two), but a near-pinch
        self.assertEqual([t for t in row["ternary"] if t.get("type") == "ternary"], [])
        self.assertTrue(any("no ternary azeotrope, but the volatilities are within" in f for f in row["flags"]))


if __name__ == "__main__":
    unittest.main()
