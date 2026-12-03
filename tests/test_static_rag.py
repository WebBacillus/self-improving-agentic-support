import json
import math
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import static_rag

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / "data/development"


@unittest.skipUnless((DEV / "kb.json").is_file(), "private development fixtures required")
class StaticRagTest(unittest.TestCase):
    def setUp(self):
        self.case = json.loads((DEV / "case.json").read_text())
        self.kb = json.loads((DEV / "kb.json").read_text())
        self.case["gold_diagnosis_id"] = "answer-key-marker"
        self.case["turns"][0]["gold_note"] = "turn-metadata-marker"
        self.client = Mock()
        vectors = [(0, 1), (1, 0), (1, 1), (-1, 0), (1, 0)]
        self.client.embeddings.create.return_value = SimpleNamespace(
            data=[
                SimpleNamespace(index=i, embedding=[x, y] + [0] * 1534)
                for i, (x, y) in reversed(list(enumerate(vectors)))
            ],
            model=static_rag.EMBEDDING_MODEL,
            usage=Mock(model_dump=lambda: {"total_tokens": 60}),
        )
        self.diagnosis = {
            "diagnosis_id": "CAMERA_NETWORK_CHANGED",
            "evidence_ids": [self.kb[1]["passage_id"]],
            "reason": "The Wi-Fi details changed before the camera went offline.",
        }
        self.response = SimpleNamespace(
            id="resp_fixture",
            status="completed",
            model=static_rag.DIAGNOSIS_MODEL,
            output_text=json.dumps(self.diagnosis),
            usage=Mock(model_dump=lambda: {"total_tokens": 120}),
        )
        self.client.responses.create.return_value = self.response

    def run_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            case_path = Path(directory) / "case.json"
            case_path.write_text(json.dumps(self.case))
            output = Path(directory) / "result.json"
            exit_code = static_rag.main(
                [
                    "--case",
                    str(case_path),
                    "--kb",
                    str(DEV / "kb.json"),
                    "--output",
                    str(output),
                ],
                client_factory=lambda: self.client,
            )
            return exit_code, json.loads(output.read_text())

    def test_cli_records_ranked_passages_and_isolates_references(self):
        exit_code, record = self.run_cli()
        self.assertEqual(exit_code, 0)
        self.assertEqual(record["status"], "ok")
        self.assertEqual(record["diagnosis"], self.diagnosis)
        self.assertEqual(
            record["retrieved_ids"],
            [
                self.kb[1]["passage_id"],
                self.kb[2]["passage_id"],
            ],
        )
        self.assertAlmostEqual(
            record["retrieved_passages"][1]["score"], 1 / math.sqrt(2)
        )
        request = self.client.responses.create.call_args.kwargs
        payload = json.loads(request["input"])
        self.assertEqual(set(payload), {"turns", "passages"})
        self.assertEqual(
            payload["passages"],
            [
                {"passage_id": row["passage_id"], "text": row["text"]}
                for row in record["retrieved_passages"]
            ],
        )
        self.assertNotIn("marker", request["input"])
        self.assertNotIn("marker", str(self.client.embeddings.create.call_args))
        self.assertEqual(record["config"]["diagnosis_model"], request["model"])
        self.assertEqual(record["config"]["top_k"], 2)
        self.assertEqual(record["provider"]["diagnosis"]["model"], request["model"])

    def test_failed_provider_call_retains_retrieval_and_no_diagnosis(self):
        class ProviderError(Exception):
            status_code = 401

        self.client.responses.create.side_effect = ProviderError(
            "private provider detail"
        )
        exit_code, record = self.run_cli()
        self.assertEqual(exit_code, 1)
        self.assertEqual(record["status"], "failed")
        self.assertEqual(record["failure"]["stage"], "diagnosis")
        self.assertEqual(record["failure"]["status_code"], 401)
        self.assertEqual(len(record["retrieved_ids"]), 2)
        self.assertNotIn("private provider detail", json.dumps(record))
        self.assertNotIn("diagnosis", record)

    def test_uncited_passage_is_an_invalid_diagnosis(self):
        self.diagnosis["evidence_ids"] = [self.kb[0]["passage_id"]]
        self.response.output_text = json.dumps(self.diagnosis)
        exit_code, record = self.run_cli()
        self.assertEqual(exit_code, 1)
        self.assertEqual(record["failure"]["stage"], "diagnosis")
        self.assertNotIn("diagnosis", record)

    def test_bad_embedding_fails_before_diagnosis(self):
        self.client.embeddings.create.return_value.data[0].embedding = [0]
        exit_code, record = self.run_cli()
        self.assertEqual(exit_code, 1)
        self.assertEqual(record["failure"]["stage"], "retrieval")
        self.assertNotIn("diagnosis", record)
        self.client.responses.create.assert_not_called()
