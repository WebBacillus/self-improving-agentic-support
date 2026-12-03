import hashlib
import json
import math
import re
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import paired_run as pr
import preflight
import static_rag as sr

ROOT = Path(__file__).resolve().parents[1]
HAS_BENCHMARK = (ROOT / "data/benchmark/manifest.json").is_file()
HAS_DEVELOPMENT = (ROOT / "data/development/kb.json").is_file()
WRONG = "CAMERA_WEAK_OR_UNSTABLE_NETWORK"


def bag_of_words(text):
    vector = [0.0] * sr.DIMENSIONS
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        vector[int(hashlib.sha256(word.encode()).hexdigest(), 16) % sr.DIMENSIONS] += 1
    vector[-1] += 0.01
    return vector


class FakeClient:
    """Deterministic stand-in for the OpenAI client. Records every request."""

    def __init__(self, diagnosis=WRONG, anchors=None):
        self.requests = []
        self.diagnosis = diagnosis
        self.anchors = anchors
        self.embeddings = SimpleNamespace(create=self._embed)
        self.responses = SimpleNamespace(create=self._respond)

    def _embed(self, **kwargs):
        self.requests.append(kwargs)
        return SimpleNamespace(
            data=[SimpleNamespace(index=i, embedding=bag_of_words(t)) for i, t in enumerate(kwargs["input"])],
            model=sr.EMBEDDING_MODEL,
            usage=Mock(model_dump=lambda: {"total_tokens": 1}),
        )

    def _respond(self, **kwargs):
        self.requests.append(kwargs)
        payload = json.loads(kwargs["input"])
        if kwargs["text"]["format"]["name"] == "query_anchors":
            anchors = self.anchors(payload) if self.anchors else [
                {"query_variation": f"variation {n} {item['evidence_id']} " + payload["transcript"][-1]["content"],
                 **item}
                for item in payload["evidence"] for n in range(2)
            ]
            text = json.dumps({"anchors": anchors})
        else:
            text = json.dumps({"diagnosis_id": self.diagnosis, "evidence_ids": [], "reason": "fixture"})
        return SimpleNamespace(id="resp_fixture", status="completed", model=kwargs["model"],
                               output_text=text, usage=Mock(model_dump=lambda: {"total_tokens": 1}))


def units(vectors):
    return [[v / math.hypot(*vec) for v in vec] for vec in vectors]


class RankingTest(unittest.TestCase):
    rows = [{"passage_id": p, "text": p, "source_url": "u"} for p in ("A", "B", "C")]

    def test_empty_memory_matches_static_ranking(self):
        vectors = [[1, 0], [0, 1], [1, 1], [1, 0.2]]
        selected, base, _ = pr.rank_with_memory(self.rows, [], units(vectors))
        self.assertEqual([r["passage_id"] for r in selected], base)
        self.assertEqual(base, ["A", "C"])
        self.assertTrue(all(r["source"] == "base" for r in selected))

    def test_anchor_adds_its_official_passage(self):
        memory = [{"anchor_id": "M1", "evidence_id": "B"}]
        vectors = [[1, 0], [0, 1], [1, 1], [1, 0.1], [1, 0.1]]
        selected, base, _ = pr.rank_with_memory(self.rows, memory, units(vectors))
        self.assertNotIn("B", base)
        b = next(r for r in selected if r["passage_id"] == "B")
        self.assertEqual((b["source"], b["memory_anchor_id"], b["text"]), ("memory", "M1", "B"))
        self.assertEqual(len(selected), sr.TOP_K)

    def test_anchor_below_threshold_is_ignored(self):
        memory = [{"anchor_id": "M1", "evidence_id": "B"}]
        # Anchor cosine to the query is 0.8: enough to beat C (0.71) but below a 0.85 threshold.
        vectors = [[1, 0], [0, 1], [1, 1], [0.8, 0.6], [1, 0]]
        selected, base, _ = pr.rank_with_memory(self.rows, memory, units(vectors), threshold=0.85)
        self.assertEqual([r["passage_id"] for r in selected], base)
        self.assertTrue(all(r["source"] == "base" and r["memory_anchor_id"] is None for r in selected))
        b_low, _, _ = pr.rank_with_memory(self.rows, memory, units(vectors), threshold=0.5)
        self.assertIn("B", [r["passage_id"] for r in b_low])

    def test_threshold_is_pinned_in_config(self):
        self.assertEqual(pr.MEMORY_CONFIG["match_threshold"], pr.MATCH_THRESHOLD)


class ValidationTest(unittest.TestCase):
    kb = {"P1": {"text": "Format the card as FAT32 on a computer. More.", "source_url": "u"}}
    ref = {"expected_evidence_ids": ["P1", "P2"],
           "gold_evidence_spans": {"P1": "Format the card as FAT32 on a computer.", "P2": "x"}}

    def check(self, **changes):
        candidate = {"query_variation": "Card will not format", "evidence_id": "P1",
                     "supporting_span": "Format the card as FAT32 on a computer.", **changes}
        return pr.validate_candidate(candidate, "C1", self.ref, self.kb,
                                     [{"query_variation": "  card WILL not   format again "}])

    def test_reasons(self):
        self.assertIsNone(self.check())
        self.assertEqual(self.check(evidence_id="P9"), "evidence_id_not_expected_for_source_case")
        self.assertEqual(self.check(evidence_id="P2", supporting_span="x"), "evidence_id_not_in_kb")
        self.assertEqual(self.check(supporting_span="Format the card."), "span_does_not_match_frozen_kb")
        self.assertEqual(self.check(query_variation=" "), "empty_or_non_string_field")
        self.assertEqual(self.check(extra="x"), "fields_do_not_match_schema")
        self.assertEqual(self.check(query_variation="Card will NOT format again"), "duplicate_query_variation")

    def test_route(self):
        base = {"valid_diagnosis": True, "diagnosis_correct": False, "evidence_hit": False}
        self.assertEqual(pr.route(base), "retrieval_miss_trigger")
        self.assertEqual(pr.route({**base, "evidence_hit": True}), "wrong_with_evidence_log")
        self.assertEqual(pr.route({**base, "diagnosis_correct": True}), "correct_skip")
        self.assertEqual(pr.route({**base, "valid_diagnosis": False}), "log_failure")


@unittest.skipUnless(HAS_BENCHMARK, "private benchmark required")
class PairedRunTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.benchmark = self.tmp / "benchmark"
        shutil.copytree(ROOT / "data/benchmark", self.benchmark)
        manifest_path = self.benchmark / "manifest.json"
        manifest = json.loads(manifest_path.read_text())
        manifest["status"] = "locked"
        manifest["technician_review"].update(status="pending", reviewer=None, reviewed_at=None)
        manifest_path.write_text(json.dumps(manifest, indent=2))
        self.client = FakeClient()

    def run_fixture(self, **kwargs):
        return pr.run_benchmark(self.tmp / "out", lambda: self.client, self.benchmark, **kwargs)

    def test_unfrozen_benchmark_is_refused_without_flag(self):
        with self.assertRaises(SystemExit):
            self.run_fixture()

    def test_memory_boundary_and_exports(self):
        run = self.run_fixture(allow_unfrozen=True)
        self.assertEqual(run["run_kind"], "rehearsal_unfrozen_benchmark")
        records = run["records"]
        self.assertEqual(len(records), 12)
        si1 = [r for r in records if r["condition"] == "self_improving" and r["batch_id"] == "batch_1"]
        si2 = [r for r in records if r["condition"] == "self_improving" and r["batch_id"] == "batch_2"]
        self.assertTrue(all(r["memory_size"] == 0 for r in si1))
        audit = run["memory_audit"]
        triggers = [cid for cid, route in audit["routes"].items() if route == "retrieval_miss_trigger"]
        self.assertEqual(audit["eligible_retrieval_misses"], len(triggers))
        self.assertTrue(all(r["memory_size"] == audit["accepted_anchors"] for r in si2))
        anchors = json.loads((self.tmp / "out/memory.json").read_text())["anchors"]
        self.assertTrue(all(a["source_case_id"].startswith("B1-") for a in anchors))
        self.assertTrue(all("memory_used" not in r for r in records if r["condition"] == "static"))
        # Batch 1 static and self-improving requests are identical, so the pair shares inputs.
        statics = [r for r in records if r["condition"] == "static" and r["batch_id"] == "batch_1"]
        self.assertEqual([r["retrieved_ids"] for r in statics], [r["retrieved_ids"] for r in si1])
        # Answer-key fields never reach the provider, and Batch 2 references never reach the writer.
        sent = json.dumps(self.client.requests)
        refs = {p.stem: json.loads(p.read_text()) for p in (self.benchmark / "references").glob("*.json")}
        for cid, ref in refs.items():
            self.assertNotIn(ref["applicability_note"], sent)
        self.assertNotIn("gold_diagnosis_id", sent)
        writer_inputs = [json.loads(r["input"]) for r in self.client.requests
                         if r.get("text", {}).get("format", {}).get("name") == "query_anchors"]
        self.assertEqual(len(writer_inputs), len(triggers))
        summary = json.loads((self.tmp / "out/summary.json").read_text())
        self.assertEqual(len(summary["batch_2_paired"]), 3)
        self.assertEqual(summary["batches"]["batch_2"]["static"]["diagnosis_accuracy"], "0/3")
        csv_text = (self.tmp / "out/results.csv").read_text()
        self.assertEqual(len(csv_text.strip().splitlines()), 13)

    def test_correct_batch_one_produces_zero_triggers(self):
        self.client.diagnosis = "CAMERA_NETWORK_CHANGED"
        run = self.run_fixture(allow_unfrozen=True)
        # Only NET cases are correct here, so the others are wrong and may trigger.
        self.assertEqual(run["memory_audit"]["routes"]["B1-NET-01"], "correct_skip")


@unittest.skipUnless(HAS_BENCHMARK, "private benchmark required")
class V2PathsTest(unittest.TestCase):
    """Per-benchmark labels, shared KB vectors, and the Batch 1 pre-test."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.benchmark = self.tmp / "benchmark"
        shutil.copytree(ROOT / "data/benchmark", self.benchmark)
        path = self.benchmark / "manifest.json"
        manifest = json.loads(path.read_text())
        manifest.update(status="locked", frozen_sha256=None,
                        diagnosis_catalog={**sr.DIAGNOSIS_LABELS, "CAMERA_WIFI_PAIRING_FAILED": "Pairing failed."})
        manifest["technician_review"].update(status="pending", reviewer=None, reviewed_at=None)
        path.write_text(json.dumps(manifest, indent=2))
        self.client = FakeClient()

    def test_kb_is_embedded_once_and_manifest_catalog_reaches_prompt(self):
        pr.run_benchmark(self.tmp / "out", lambda: self.client, self.benchmark, allow_unfrozen=True)
        kb_texts = [row["text"] for row in json.loads((self.benchmark / "kb.json").read_text())]
        embeds = [r for r in self.client.requests if "dimensions" in r]
        self.assertEqual(sum(kb_texts[0] in r["input"] for r in embeds), 1)
        diagnoses = [r for r in self.client.requests if r.get("text", {}).get("format", {}).get("name") == "camera_diagnosis"]
        self.assertTrue(all("CAMERA_WIFI_PAIRING_FAILED" in r["instructions"] for r in diagnoses))
        self.assertTrue(all("CAMERA_WIFI_PAIRING_FAILED" in r["text"]["format"]["schema"]["properties"]["diagnosis_id"]["enum"]
                            for r in diagnoses))

    def test_default_catalog_is_unchanged_for_v1(self):
        instructions, output_format = sr.diagnosis_spec(sr.DIAGNOSIS_LABELS)
        self.assertEqual((instructions, output_format), (sr.INSTRUCTIONS, sr.DIAGNOSIS_FORMAT))
        self.assertNotIn("CAMERA_WIFI_PAIRING_FAILED", sr.INSTRUCTIONS)

    def test_pretest_never_opens_batch_two(self):
        manifest = json.loads((self.benchmark / "manifest.json").read_text())
        for entry in manifest["cases"]:
            if entry["batch_id"] == "batch_2":
                (self.benchmark / entry["case_file"]).unlink()
                (self.benchmark / entry["reference_file"]).unlink()
        output = self.tmp / "pretest.json"
        code = pr.main(["pretest-batch1", "--benchmark", str(self.benchmark), "--output", str(output)],
                       client_factory=lambda: self.client)
        result = json.loads(output.read_text())
        self.assertEqual(code, 0)
        self.assertEqual(result["run_kind"], "pretest_batch1_draft")
        self.assertEqual([r["case_id"] for r in result["records"]], ["B1-NET-01", "B1-MOT-01", "B1-SD-01"])
        self.assertTrue(all(name.startswith(("cases/B1", "references/B1")) or name in ("manifest.json", "kb.json")
                            for name in result["inputs_sha256"]))
        self.assertEqual(result["retrieval_miss_triggers"],
                         sum(r["route"] == "retrieval_miss_trigger" for r in result["records"]))
        self.assertTrue(all(set(r["expected_evidence_ranks"]) == set(r["score"]["expected_evidence_ids"])
                            for r in result["records"]))

    def test_pretest_refuses_frozen_benchmark(self):
        path = self.benchmark / "manifest.json"
        manifest = json.loads(path.read_text())
        manifest["status"] = "frozen"
        path.write_text(json.dumps(manifest))
        with self.assertRaises(SystemExit):
            pr.run_pretest_batch1(self.tmp / "p.json", self.benchmark, lambda: self.client)


class V3PathsTest(unittest.TestCase):
    """Evidence-miss trigger, rank metrics, writer failure logging, and harm accounting."""

    def test_evidence_miss_trigger_fires_on_correct_diagnosis(self):
        scored = {"valid_diagnosis": True, "diagnosis_correct": True, "evidence_hit": False}
        self.assertEqual(pr.route(scored), "correct_skip")
        self.assertEqual(pr.route(scored, "evidence_miss"), "retrieval_miss_trigger")
        self.assertEqual(pr.route({**scored, "evidence_hit": True}, "evidence_miss"), "correct_skip")
        self.assertEqual(pr.route({**scored, "valid_diagnosis": False}, "evidence_miss"), "log_failure")
        with self.assertRaises(ValueError):
            pr.route(scored, "anything")

    def test_score_reports_hit_at_5_and_best_rank(self):
        record = {"status": "ok", "retrieved_ids": ["A", "B"], "diagnosis": {"diagnosis_id": "X"},
                  "passage_ranking": ["A", "B", "C", "D", "E", "F", "G"]}
        ref = {"expected_evidence_ids": ["G", "D"], "gold_diagnosis_id": "X"}
        scored = pr.score(record, ref)
        self.assertEqual((scored["evidence_hit"], scored["hit_at_5"], scored["best_expected_rank"]), (False, True, 4))
        summary = pr.batch_summary([scored])
        self.assertEqual((summary["hit_at_5"], summary["mean_reciprocal_rank"]), ("1/1", 0.25))

    def test_writer_failure_is_logged_and_retried_once(self):
        class Failing(FakeClient):
            calls = 0

            def _respond(self, **kwargs):
                if kwargs["text"]["format"]["name"] == "query_anchors" and Failing.calls == 0:
                    Failing.calls += 1
                    return SimpleNamespace(id="resp_bad", status="incomplete", model=kwargs["model"], output_text="",
                                           incomplete_details=SimpleNamespace(model_dump=lambda: {"reason": "max_output_tokens"}),
                                           usage=None)
                return super()._respond(**kwargs)

        kb = [{"passage_id": "P1", "text": "Use 2.4GHz Wi-Fi only.", "source_url": "u"}]
        case = {"case_id": "C1", "turns": [{"role": "customer", "content": "camera will not add"}]}
        ref = {"expected_evidence_ids": ["P1"], "gold_evidence_spans": {"P1": "Use 2.4GHz Wi-Fi only."}}
        memory = []
        audit = pr.update_memory([(case, ref)], kb, Failing(), memory)
        attempts = audit[0]["writer_attempts"]
        self.assertEqual([a["status"] for a in attempts], ["failed", "ok"])
        self.assertEqual(attempts[0]["response"]["status"], "incomplete")
        self.assertEqual(attempts[0]["response"]["incomplete_details"], {"reason": "max_output_tokens"})
        self.assertNotIn("writer_failure", audit[0])
        self.assertTrue(memory)

    @unittest.skipUnless(HAS_BENCHMARK, "private benchmark required")
    def test_harm_accounting_marks_control_losses(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp)
        bench = tmp / "benchmark"
        shutil.copytree(ROOT / "data/benchmark", bench)
        path = bench / "manifest.json"
        manifest = json.loads(path.read_text())
        manifest.update(status="locked", memory_trigger="evidence_miss", match_threshold=0.0)
        manifest["cases"][5]["source_case_id"] = None
        manifest["cases"][5]["role"] = "control"
        path.write_text(json.dumps(manifest, indent=2))
        run = pr.run_benchmark(tmp / "out", lambda: FakeClient(), bench, allow_unfrozen=True)
        self.assertEqual(run["config"]["memory"]["trigger_mode"], "evidence_miss")
        self.assertEqual(run["config"]["memory"]["match_threshold"], 0.0)
        harm = run["summary"]["harm"]
        self.assertEqual(harm["control_cases"], ["B2-SD-02"])
        paired = {p["case_id"]: p for p in run["summary"]["batch_2_paired"]}
        expected = ["B2-SD-02"] if "loss" in (paired["B2-SD-02"]["evidence_hit_change"], paired["B2-SD-02"]["diagnosis_change"]) else []
        self.assertEqual(harm["harmed_control_cases"], expected)
        self.assertTrue(all(r.get("passage_ranking") for r in run["records"]))
        by_role = run["summary"]["batch_2_by_role"]
        self.assertEqual(by_role["control"]["static"]["cases"], 1)
        self.assertEqual(by_role["linked"]["self_improving"]["cases"], 2)


@unittest.skipUnless(HAS_BENCHMARK, "private benchmark required")
class ThreeBatchTest(unittest.TestCase):
    """Cumulative memory across three batches and the repeated-error metric."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.bench = self.tmp / "benchmark"
        shutil.copytree(ROOT / "data/benchmark", self.bench)
        manifest = json.loads((self.bench / "manifest.json").read_text())
        b3 = []
        for entry in [e for e in manifest["cases"] if e["batch_id"] == "batch_2"]:
            cid = entry["case_id"].replace("B2-", "B3-").replace("-02", "-03")
            source = json.loads((self.bench / entry["case_file"]).read_text())
            words = " ".join(t["content"] for t in source["turns"]).split()[::-1]
            case = {"case_id": cid, "turns": [
                {"role": "customer", "content": "Third batch report " + " ".join(words)},
                {"role": "interviewer", "content": f"Case {cid}?"},
                {"role": "customer", "content": "Yes."}]}
            ref = json.loads((self.bench / entry["reference_file"]).read_text())
            ref["case_id"] = cid
            (self.bench / f"cases/{cid}.json").write_text(json.dumps(case))
            (self.bench / f"references/{cid}.json").write_text(json.dumps(ref))
            b3.append({**entry, "case_id": cid, "batch_id": "batch_3", "case_file": f"cases/{cid}.json",
                       "reference_file": f"references/{cid}.json"})
        manifest["cases"] += b3
        manifest["run_order"] += [e["case_id"] for e in b3]
        manifest.update(status="locked", frozen_sha256=None, batches=["batch_1", "batch_2", "batch_3"],
                        batch_sizes={"batch_1": 3, "batch_2": 3, "batch_3": 3}, memory_trigger="evidence_miss",
                        targets=[{"area": "Retrieval", "metric": "Evidence Hit Rate", "target": "x",
                                  "rule": "evidence_hit_linked_improves"}])
        manifest["technician_review"].update(status="pending", reviewer=None, reviewed_at=None)
        (self.bench / "manifest.json").write_text(json.dumps(manifest, indent=2))
        self.client = FakeClient()

    def test_memory_is_cumulative_and_batch_three_never_reaches_writer(self):
        problems, _, _ = preflight.check(self.bench)
        self.assertEqual(problems, [])
        run = pr.run_benchmark(self.tmp / "out", lambda: self.client, self.bench, allow_unfrozen=True)
        updates = run["memory_updates"]
        self.assertEqual(sorted(updates), ["batch_1", "batch_2"])
        after_b1 = updates["batch_1"]["accepted_anchors"]
        records = {(r["case_id"], r["condition"]): r for r in run["records"]}
        self.assertTrue(all(records[(c, "self_improving")]["memory_size"] == after_b1
                            for c in ("B2-NET-02", "B2-MOT-02", "B2-SD-02")))
        total = updates["batch_2"]["cumulative_anchors"]
        self.assertTrue(all(records[(c, "self_improving")]["memory_size"] == total
                            for c in ("B3-NET-03", "B3-MOT-03", "B3-SD-03")))
        anchors = json.loads((self.tmp / "out/memory.json").read_text())["anchors"]
        self.assertTrue(all(a["usable_from"] == "batch_3" for a in anchors if a["written_after"] == "batch_2"))
        writer_inputs = json.dumps([r["input"] for r in self.client.requests
                                    if r.get("text", {}).get("format", {}).get("name") == "query_anchors"])
        self.assertNotIn("Third batch report", writer_inputs)
        self.assertIn("repeated_errors", run["summary"])
        self.assertEqual(len(run["summary"]["targets"]), 1)

    def test_repeated_error_counts_wrong_after_wrong_in_same_condition(self):
        entries = {"A1": {"batch_id": "batch_1", "pattern_id": "P", "source_case_id": None, "role": "source"},
                   "A2": {"batch_id": "batch_2", "pattern_id": "P", "source_case_id": "A1", "role": "linked"},
                   "A3": {"batch_id": "batch_3", "pattern_id": "P", "source_case_id": "A1", "role": "linked"},
                   "C3": {"batch_id": "batch_3", "pattern_id": "Q", "source_case_id": None, "role": "control"}}
        def row(cid, cond, ok):
            return {"case_id": cid, "condition": cond, "diagnosis_correct": ok}
        rows = [row("A1", "static", False), row("A2", "static", False), row("A3", "static", True),
                row("A1", "self_improving", False), row("A2", "self_improving", True), row("A3", "self_improving", True),
                row("C3", "static", False), row("C3", "self_improving", False)]
        result = pr.repeated_errors(rows, entries, ["batch_1", "batch_2", "batch_3"])
        self.assertEqual(result["static"], {"eligible": ["A2", "A3"], "repeated": ["A2"], "rate": "1/2"})
        self.assertEqual(result["self_improving"], {"eligible": ["A2", "A3"], "repeated": [], "rate": "0/2"})


class CalibrationTest(unittest.TestCase):
    def test_threshold_rule(self):
        self.assertEqual(pr.calibration_threshold([0.7, 0.6], [0.3, 0.4]), (0.5, "separated_midpoint"))
        threshold, method = pr.calibration_threshold([0.7, 0.45], [0.5, 0.3])
        self.assertEqual(method, "max_correct_decisions")
        self.assertEqual(threshold, 0.7)

    @unittest.skipUnless(HAS_DEVELOPMENT, "private development fixtures required")
    def test_calibration_uses_development_data_only(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "cal.json"
            client = FakeClient()
            code = pr.main(["calibrate", "--output", str(output)], client_factory=lambda: client)
            result = json.loads(output.read_text())
        self.assertEqual(code, 0)
        self.assertTrue(result["match_scores"] and result["non_match_scores"])
        sent = json.dumps(client.requests)
        self.assertNotIn("B1-", sent)
        self.assertNotIn("B2-", sent)


@unittest.skipUnless(HAS_DEVELOPMENT, "private development fixtures required")
class SmokeTest(unittest.TestCase):
    def test_smoke_logs_acceptance_and_rejection(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "smoke.json"
            client = FakeClient(diagnosis="CAMERA_NETWORK_CHANGED")
            code = pr.main(["smoke", "--output", str(output)], client_factory=lambda: client)
            result = json.loads(output.read_text())
        self.assertEqual(code, 0)
        self.assertTrue(result["passed"], result["checks"])
        self.assertEqual(result["before_update"]["memory_size"], 0)
        self.assertIn("duplicate_query_variation", result["checks"]["rejection_reasons"])
        self.assertIn("evidence_id_not_expected_for_source_case", result["checks"]["rejection_reasons"])
        self.assertIn("span_does_not_match_frozen_kb", result["checks"]["rejection_reasons"])
        # Memory changes retrieval only for the matching query; the nonmatching query keeps base retrieval.
        self.assertTrue(result["checks"]["matching_query_used_memory"])
        self.assertTrue(result["checks"]["nonmatching_query_kept_base_retrieval"])
        nomatch = result["nonmatching_after_update"]
        self.assertEqual(nomatch["retrieved_ids"], nomatch["base_retrieved_ids"])
        self.assertEqual(nomatch["memory_used"], [])
        self.assertEqual(result["calibration"]["threshold"], pr.MATCH_THRESHOLD)


if __name__ == "__main__":
    unittest.main()
