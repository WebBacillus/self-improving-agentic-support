import contextlib
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path

import preflight

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK = ROOT / "data/benchmark"


@unittest.skipUnless((BENCHMARK / "manifest.json").is_file(), "private benchmark required")
class PreflightTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.bench = Path(self.directory.name) / "benchmark"
        shutil.copytree(BENCHMARK, self.bench)
        # The committed benchmark may already be frozen; tests work on an unfrozen copy.
        self.edit("manifest.json", lambda m: (m.update(status="locked"),
                                              m["technician_review"].update(status="pending", reviewer=None, reviewed_at=None)))

    def tearDown(self):
        self.directory.cleanup()

    def edit(self, name, change):
        path = self.bench / name
        data = json.loads(path.read_text())
        change(data)
        path.write_text(json.dumps(data, indent=2))

    def run_preflight(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = preflight.main(list(argv), benchmark=self.bench)
        return code, out.getvalue()

    def test_committed_benchmark_passes(self):
        code, out = self.run_preflight()
        self.assertEqual(code, 0, out)

    def test_span_must_occur_exactly_in_passage(self):
        def change(ref):
            ref["gold_evidence_spans"]["TUYA-OFFLINE-NETWORK-CHANGED"] = "Reset the camera."
        self.edit("references/B1-NET-01.json", change)
        code, out = self.run_preflight()
        self.assertEqual(code, 1)
        self.assertIn("does not occur exactly", out)

    def test_expected_id_must_be_in_kb(self):
        def change(ref):
            ref["expected_evidence_ids"] = ["TUYA-MISSING"]
            ref["gold_evidence_spans"] = {"TUYA-MISSING": "x"}
        self.edit("references/B2-SD-02.json", change)
        code, out = self.run_preflight()
        self.assertEqual(code, 1)
        self.assertIn("not in the KB", out)

    def test_gold_label_must_be_permitted(self):
        self.edit("references/B1-SD-01.json", lambda ref: ref.update(gold_diagnosis_id="CLOUD_STORAGE_ACCOUNT_MISMATCH"))
        code, out = self.run_preflight()
        self.assertEqual(code, 1)
        self.assertIn("not a permitted label", out)

    def test_link_must_point_to_earlier_batch(self):
        def change(manifest):
            manifest["cases"][4]["source_case_id"] = "B2-NET-02"
        self.edit("manifest.json", change)
        code, out = self.run_preflight()
        self.assertEqual(code, 1)
        self.assertIn("not an earlier-batch case", out)

    def test_case_file_cannot_carry_reference_fields(self):
        self.edit("cases/B1-MOT-01.json", lambda case: case.update(gold_diagnosis_id="MOTION_DETECTION_DISABLED"))
        code, out = self.run_preflight()
        self.assertEqual(code, 1)
        self.assertIn("only its case_id and turns", out)

    def test_near_identical_transcripts_fail(self):
        source = json.loads((self.bench / "cases/B1-NET-01.json").read_text())
        self.edit("cases/B2-NET-02.json", lambda case: case.update(turns=source["turns"]))
        code, out = self.run_preflight()
        self.assertEqual(code, 1)
        self.assertIn("near-identical", out)

    def test_benchmark_option_and_manifest_kb_size_and_catalog(self):
        self.edit("manifest.json", lambda m: m.update(kb_size_range=[1, 5]))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = preflight.main(["--benchmark", str(self.bench)])
        self.assertEqual(code, 1)
        self.assertIn("expected 1-5", out.getvalue())
        self.edit("manifest.json", lambda m: m.update(kb_size_range=[10, 300], diagnosis_catalog={"CAMERA_NETWORK_CHANGED": "x"}))
        code, out = self.run_preflight()
        self.assertEqual(code, 1)
        self.assertIn("outside the runner catalog", out)

    def test_expected_passage_must_be_approved_when_listed(self):
        self.edit("manifest.json", lambda m: m.update(approved_passage_ids=["TUYA-OFFLINE-ROUTER-POWER"]))
        code, out = self.run_preflight()
        self.assertEqual(code, 1)
        self.assertIn("not an approved KB row", out)

    def test_freeze_records_hashes_and_detects_later_edits(self):
        code, out = self.run_preflight("--freeze", "--reviewer", "Researcher")
        self.assertEqual(code, 0, out)
        manifest = json.loads((self.bench / "manifest.json").read_text())
        self.assertEqual(manifest["status"], "frozen")
        self.assertEqual(manifest["technician_review"]["status"], "approved")
        self.assertEqual(len(manifest["frozen_sha256"]), 13)
        self.assertEqual(self.run_preflight()[0], 0)
        self.assertEqual(self.run_preflight("--freeze", "--reviewer", "Again")[0], 1)

        self.edit("kb.json", lambda kb: kb[0].update(text=kb[0]["text"] + " Edited."))
        code, out = self.run_preflight()
        self.assertEqual(code, 1)
        self.assertIn("kb.json changed", out)


if __name__ == "__main__":
    unittest.main()
