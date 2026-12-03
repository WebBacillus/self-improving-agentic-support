import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_demo", ROOT / "docs/demo/build_demo.py")
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


@unittest.skipUnless(
    (ROOT / "artifacts/paired-run-v4/summary.json").is_file(), "private run artifacts required"
)
class DemoBuildTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as directory:
            cls.html = demo.build(Path(directory) / "demo.html").read_text()
        cls.data = demo.load()

    def test_every_case_and_core_view_has_a_section(self):
        for view in ["overview", "walkthrough", "audit", "harm"] + self.data["manifest"]["run_order"]:
            self.assertIn(f'<section class="view" id="{view}">', self.html)

    def test_offline_and_labelled_as_measured(self):
        self.assertIsNone(re.search(r'<(script|link|img|iframe)[^>]+(src|href)=', self.html))
        self.assertIn("Measured data · frozen run tuya-camera-thirty-case-v4", self.html)
        self.assertNotIn("pilot", self.html.lower())

    def test_headline_numbers_come_from_summary(self):
        linked = self.data["summary"]["later_linked"]
        self.assertIn(f'{linked["static"]["evidence_hit_rate"]} → {linked["self_improving"]["evidence_hit_rate"]}', self.html)
        self.assertIn(f'{linked["static"]["mean_reciprocal_rank"]:.3f} → {linked["self_improving"]["mean_reciprocal_rank"]:.3f}', self.html)
        self.assertIn(f'Coverage {len(self.data["run"]["records"])}/{len(self.data["run"]["records"])}', self.html)

    def test_quarantined_junk_text_is_described_not_reproduced(self):
        entries = [x for u in self.data["run"]["memory_updates"].values() for x in u["entries"]]
        quarantined = [q for e in entries for q in e["quarantined"]]
        if not quarantined:
            self.skipTest("no quarantined candidates in this run")
        for q in quarantined:
            span = q["candidate"]["supporting_span"]
            gold = next(self.data["refs"][e["source_case_id"]]["gold_evidence_spans"][q["candidate"]["evidence_id"]]
                        for e in entries if q in e["quarantined"])
            self.assertNotIn(span[len(gold):len(gold) + 60].strip()[:40], self.html)

    def test_side_effect_flag_and_memory_sources(self):
        self.assertIn("Side effect.", self.html)
        for removed in ("Repeated", "repeated-error", "not met", "Pre-registered targets", "Diagnosis", "correct</span>", "badge ok\">correct"):
            self.assertNotIn(removed, self.html)
        self.assertIn('<span class="badge mem">memory</span>', self.html)


if __name__ == "__main__":
    unittest.main()
