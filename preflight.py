"""Check the six-case benchmark before any measured run, and freeze it once reviewed.

    python preflight.py                      # check only; exit 1 on any problem
    python preflight.py --lock               # check, then record file hashes
    python preflight.py --freeze --reviewer NAME
                                             # check, record hashes, mark frozen
    python preflight.py --benchmark data/benchmark-v2
                                             # check another benchmark folder

A frozen benchmark fails preflight if any hashed file changes afterwards.
"""

import argparse
import difflib
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from static_rag import DIAGNOSIS_LABELS

ROOT = Path(__file__).resolve().parent
BENCHMARK = ROOT / "data/benchmark"
BATCHES = ("batch_1", "batch_2")
CASES_PER_BATCH = 3
KB_SIZE = (10, 20)
TURNS = (2, 4)
SOURCE_PREFIX = "https://support.tuya.com/en/"
MAX_LINKED_SIMILARITY = 0.6


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def transcript_text(case):
    return " ".join(turn["content"] for turn in case["turns"]).lower()


def batch_ids(manifest):
    """Batch IDs in run order: the manifest's own list, or the original two batches."""
    return list(manifest.get("batches") or BATCHES)


def diagnosis_catalog(manifest):
    """The manifest's own label catalog, or the original six-label catalog."""
    catalog = manifest.get("diagnosis_catalog") or DIAGNOSIS_LABELS
    if not isinstance(catalog, dict) or not all(
        isinstance(k, str) and isinstance(v, str) and v.strip() for k, v in catalog.items()
    ):
        raise ValueError("diagnosis_catalog must map label IDs to one-line meanings")
    return dict(catalog)


def check(benchmark):
    """Return (problems, manifest, hashed_files)."""
    problems = []
    manifest = json.loads((benchmark / "manifest.json").read_text())
    kb_path = benchmark / manifest["kb_file"]
    kb = json.loads(kb_path.read_text())
    hashed = {manifest["kb_file"]: kb_path}

    # KB
    passages = {}
    low, high = manifest.get("kb_size_range", KB_SIZE)
    if not low <= len(kb) <= high:
        problems.append(f"KB has {len(kb)} passages; expected {low}-{high}")
    for row in kb:
        pid = row.get("passage_id")
        if set(row) != {"passage_id", "source_url", "text"}:
            problems.append(f"KB {pid}: fields must be passage_id, source_url, text")
        if pid in passages:
            problems.append(f"KB {pid}: duplicate passage ID")
        if not str(row.get("source_url", "")).startswith(SOURCE_PREFIX):
            problems.append(f"KB {pid}: source URL is not an official Tuya page")
        if row.get("source_url") not in manifest["kb_sources"]:
            problems.append(f"KB {pid}: source URL missing from manifest kb_sources")
        if not str(row.get("text", "")).strip():
            problems.append(f"KB {pid}: empty text")
        passages[pid] = row.get("text", "")

    # Labels
    permitted = manifest["permitted_diagnosis_ids"]
    catalog = diagnosis_catalog(manifest)
    for label in permitted:
        if label not in catalog:
            problems.append(f"Permitted label {label} is outside the runner catalog")

    # Cases and references
    entries = {entry["case_id"]: entry for entry in manifest["cases"]}
    if list(entries) != manifest["run_order"] or len(entries) != len(manifest["cases"]):
        problems.append("run_order must list each manifest case once, in manifest order")
    batch_of = {}
    batches = batch_ids(manifest)
    sizes = manifest.get("batch_sizes", {batch: CASES_PER_BATCH for batch in batches})
    for batch in batches:
        ids = [cid for cid, e in entries.items() if e["batch_id"] == batch]
        if len(ids) != sizes.get(batch):
            problems.append(f"{batch} has {len(ids)} cases; expected {sizes.get(batch)}")
        batch_of.update({cid: batch for cid in ids})
    if any(entry["batch_id"] not in batches for entry in entries.values()):
        problems.append("Every case must be in one of " + ", ".join(batches))
    order = manifest["run_order"]
    positions = [batches.index(batch_of[cid]) for cid in order if cid in batch_of]
    if positions != sorted(positions):
        problems.append("run_order must place every batch before the next one")

    cases, refs = {}, {}
    for cid, entry in entries.items():
        case_path = benchmark / entry["case_file"]
        ref_path = benchmark / entry["reference_file"]
        hashed[entry["case_file"]] = case_path
        hashed[entry["reference_file"]] = ref_path
        if case_path.parent == ref_path.parent:
            problems.append(f"{cid}: reference must be stored apart from diagnostic input")
        case = json.loads(case_path.read_text())
        ref = json.loads(ref_path.read_text())
        cases[cid], refs[cid] = case, ref

        if set(case) != {"case_id", "turns"} or case["case_id"] != cid:
            problems.append(f"{cid}: case file must hold only its case_id and turns")
        turns = case.get("turns", [])
        if not TURNS[0] <= len(turns) <= TURNS[1]:
            problems.append(f"{cid}: {len(turns)} turns; expected {TURNS[0]}-{TURNS[1]}")
        for i, turn in enumerate(turns):
            want = "customer" if i % 2 == 0 else "interviewer"
            if set(turn) != {"role", "content"} or turn["role"] != want or not turn["content"].strip():
                problems.append(f"{cid} turn {i}: expected a nonempty {want} turn")
        if turns and turns[-1].get("role") != "customer":
            problems.append(f"{cid}: transcript must end with a customer reply")

        if ref.get("case_id") != cid:
            problems.append(f"{cid}: reference case_id does not match")
        gold = ref.get("gold_diagnosis_id")
        if gold not in permitted:
            problems.append(f"{cid}: gold label {gold} is not a permitted label")
        expected = ref.get("expected_evidence_ids", [])
        spans = ref.get("gold_evidence_spans", {})
        if not expected or len(set(expected)) != len(expected):
            problems.append(f"{cid}: needs at least one unique expected evidence ID")
        if set(spans) != set(expected):
            problems.append(f"{cid}: spans must be keyed by exactly the expected IDs")
        approved = manifest.get("approved_passage_ids")
        for pid in expected:
            if approved is not None and pid not in approved:
                problems.append(f"{cid}: expected passage {pid} is not an approved KB row")
            if pid not in passages:
                problems.append(f"{cid}: expected passage {pid} is not in the KB")
            elif not spans.get(pid) or spans[pid] not in passages[pid]:
                problems.append(f"{cid}: span for {pid} does not occur exactly in the passage")
        text = transcript_text(case)
        for leak in [gold or ""] + expected:
            if leak and leak.lower() in text:
                problems.append(f"{cid}: transcript contains reference identifier {leak}")

    # Links between batches
    for cid, entry in entries.items():
        source = entry.get("source_case_id")
        if entry["batch_id"] == batches[0]:
            if source is not None:
                problems.append(f"{cid}: {batches[0]} cases cannot link to a source case")
            continue
        if entry.get("role") == "control" and source is not None:
            problems.append(f"{cid}: control cases cannot link to a source case")
        if entry.get("role") == "linked" and source is None:
            problems.append(f"{cid}: linked cases need a source_case_id")
        if source is None:
            continue
        if source not in batch_of or batches.index(batch_of[source]) >= batches.index(entry["batch_id"]):
            problems.append(f"{cid}: source_case_id {source} is not an earlier-batch case")
            continue
        if entries[source]["pattern_id"] != entry["pattern_id"]:
            problems.append(f"{cid}: linked case {source} has a different pattern_id")
        if refs[source]["gold_diagnosis_id"] != refs[cid]["gold_diagnosis_id"]:
            problems.append(f"{cid}: linked case {source} has a different gold label")
        if not set(refs[source]["expected_evidence_ids"]) & set(refs[cid]["expected_evidence_ids"]):
            problems.append(f"{cid}: linked case {source} shares no expected evidence")

    # Duplicate or near-identical transcripts
    ids = list(cases)
    for i, a in enumerate(ids):
        for b in ids[i + 1 :]:
            ratio = difflib.SequenceMatcher(None, transcript_text(cases[a]), transcript_text(cases[b]), autojunk=False).ratio()
            if ratio > MAX_LINKED_SIMILARITY:
                problems.append(f"{a} and {b} are near-identical (similarity {ratio:.2f})")

    # Frozen hashes
    recorded = manifest.get("frozen_sha256") or {}
    if manifest.get("status") == "frozen" and set(recorded) != set(hashed):
        problems.append("Frozen manifest must hash exactly the KB, case, and reference files")
    for name, path in hashed.items():
        if name in recorded and recorded[name] != sha256(path):
            problems.append(f"{name} changed after its hash was recorded")
    trigger = manifest.get("memory_trigger", "wrong_and_miss")
    if trigger not in ("wrong_and_miss", "evidence_miss"):
        problems.append(f"Unknown memory_trigger {trigger}")
    threshold = manifest.get("match_threshold")
    if threshold is not None and not (isinstance(threshold, (int, float)) and -1 <= threshold <= 1):
        problems.append("match_threshold must be a cosine value between -1 and 1")
    if manifest.get("status") == "frozen" and manifest["technician_review"].get("status") != "approved":
        problems.append("A frozen benchmark needs an approved technician review")
    return problems, manifest, hashed


def main(argv=None, benchmark=BENCHMARK):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--lock", action="store_true", help="record file hashes after a clean check")
    action.add_argument("--freeze", action="store_true", help="record hashes and mark the benchmark frozen")
    parser.add_argument("--reviewer", help="technician who verified the cases (required with --freeze)")
    parser.add_argument("--benchmark", type=Path, default=benchmark, help="benchmark folder (default: data/benchmark)")
    args = parser.parse_args(argv)
    benchmark = args.benchmark
    if args.freeze and not args.reviewer:
        parser.error("--freeze requires --reviewer")

    problems, manifest, hashed = check(benchmark)
    if args.lock or args.freeze:
        recorded = manifest.get("frozen_sha256") or {}
        if manifest.get("status") == "frozen" and recorded:
            problems.append("Benchmark is already frozen; its hashes cannot be rewritten")
    if problems:
        print("PREFLIGHT FAILED")
        for problem in problems:
            print(f"- {problem}")
        return 1

    if args.lock or args.freeze:
        manifest["frozen_sha256"] = {name: sha256(path) for name, path in sorted(hashed.items())}
        manifest["status"] = "locked"
        if args.freeze:
            manifest["status"] = "frozen"
            manifest["technician_review"].update(
                status="approved",
                reviewer=args.reviewer,
                reviewed_at=datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
            )
        (benchmark / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

    print(f"PREFLIGHT PASSED: {len(manifest['cases'])} cases, status {manifest['status']}, "
          f"technician review {manifest['technician_review']['status']}")
    print(f"manifest sha256 {sha256(benchmark / 'manifest.json')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
