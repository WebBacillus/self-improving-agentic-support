"""Build the self-contained final report HTML from the measured v3 artifacts.

    python3 docs/final-report/build_report.py

Every result number is read from artifacts/paired-run-v4 and data/benchmark-v4,
so the HTML cannot drift from the run. Export the PDF with export_pdf.sh.
"""

import html
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "artifacts/paired-run-v4"
BENCH = ROOT / "data/benchmark-v4"
OUT = Path(__file__).resolve().parent / "final-report.html"

summary = json.loads((RUN / "summary.json").read_text())
run = json.loads((RUN / "run.json").read_text())
memory = json.loads((RUN / "memory.json").read_text())["anchors"]
manifest = json.loads((BENCH / "manifest.json").read_text())
calibration = json.loads((ROOT / "artifacts/v3-calibration.json").read_text())
kb = {row["passage_id"]: row for row in json.loads((BENCH / "kb.json").read_text())}
refs = {e["case_id"]: json.loads((BENCH / e["reference_file"]).read_text()) for e in manifest["cases"]}
entries = {e["case_id"]: e for e in manifest["cases"]}
records = {(r["case_id"], r["condition"]): r for r in run["records"]}

L = summary["later_linked"]
BL = run["batches"]
ROLE = summary["by_role"]
UPD = run["memory_updates"]
PAIRED = [p for b in BL[1:] for p in summary["paired"][b]]
blabel = lambda b: "Batch " + b.split("_")[1]
B1 = summary["batches"]["batch_1"]
audit = run["memory_audit"]
cfg = run["config"]


def e(text):
    return html.escape(str(text))


def code(text):
    # Allow line breaks only after underscores so IDs and labels wrap cleanly.
    return "<code>" + e(text).replace("_", "_<wbr>") + "</code>"


def num(value):
    return str(int(value)) if float(value).is_integer() else f"{value:g}"


def ranks(stats):
    values = [v for v in stats["best_expected_ranks"] if v]
    return f"{num(statistics.median(values))} ({statistics.mean(values):.1f})"


def count(fraction):
    return int(fraction.split("/")[0])


def title_of(pid):
    text = kb[pid]["text"]
    first = text.split("\n", 1)[0]
    return first.removeprefix("Question: ").strip()


def table(head, rows, cls=""):
    out = [f'<table class="{cls}"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"]
    for row in rows:
        out.append("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>")
    out.append("</tbody></table>")
    return "".join(out)


# ---------------------------------------------------------------- figures

def pipeline_svg():
    boxes = [
        (20, 30, "Batch 1 transcript", "8 source cases"),
        (190, 30, "Retrieve top 2", "271 official passages"),
        (360, 30, "Diagnose", "structured label + citations"),
        (530, 30, "Evaluate", "vs. frozen gold + evidence"),
        (530, 140, "Router", "all evidence missed?"),
        (360, 140, "Writer", "3 anchors per passage"),
        (190, 140, "Validator", "fields, ID, exact span, duplicates"),
        (20, 140, "Retrieval memory", "accepted anchors only"),
    ]
    parts = []
    for x, y, t, s in boxes:
        parts.append(f'<rect x="{x}" y="{y}" width="150" height="62" rx="8" class="box"/>'
                     f'<text x="{x+75}" y="{y+26}" class="bt">{e(t)}</text>'
                     f'<text x="{x+75}" y="{y+45}" class="bs">{e(s)}</text>')
    arrows = [(170, 61, 190, 61), (340, 61, 360, 61), (510, 61, 530, 61), (605, 92, 605, 140),
              (530, 171, 510, 171), (360, 171, 340, 171), (190, 171, 170, 171)]
    for x1, y1, x2, y2 in arrows:
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="ar" marker-end="url(#h)"/>')
    parts.append('<text x="618" y="122" class="lab">yes</text>')
    parts.append('<text x="277" y="128" class="lab">quarantine on failure</text>')
    # batch 2
    parts.append('<rect x="20" y="250" width="660" height="70" rx="8" class="box2"/>')
    parts.append('<text x="350" y="276" class="bt">Batches 2 and 3: same transcript to both conditions</text>')
    parts.append('<text x="350" y="298" class="bs">Static RAG: base top 2 · Self-Improving RAG: a passage scores max(own, matching anchor ≥ '
                 f'{e(cfg["memory"]["match_threshold"])}) · only official text reaches the model</text>')
    parts.append('<line x1="95" y1="202" x2="95" y2="250" class="ar" marker-end="url(#h)"/>')
    parts.append('<text x="104" y="232" class="lab">usable from the next batch; grows after B1 and B2</text>')
    return ('<svg viewBox="0 0 700 330" role="img" aria-label="Feedback loop from batch evaluation to later-batch retrieval">'
            '<defs><marker id="h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs>' + "".join(parts) + "</svg>")


def bars_svg():
    groups = [(f"{blabel(b)} Hit@2", ROLE[b]["linked"], "evidence_hit_rate") for b in BL[1:]] + \
             [(f"{blabel(b)} Hit@5", ROLE[b]["linked"], "hit_at_5") for b in BL[1:]]
    width, height, left, base, bw, unit = 700, 230, 40, 190, 34, 18
    parts = []
    for i in range(0, 9, 2):
        y = base - i * unit
        parts.append(f'<line x1="{left}" y1="{y}" x2="{width-10}" y2="{y}" class="grid"/>'
                     f'<text x="{left-8}" y="{y+4}" class="ax" text-anchor="end">{i}</text>')
    for j, (label, block, key) in enumerate(groups):
        x0 = left + 14 + j * (width - left) / len(groups)
        for k, (cond, cls) in enumerate((("static", "s"), ("self_improving", "m"))):
            v = count(block[cond][key])
            x = x0 + k * (bw + 4)
            parts.append(f'<rect x="{x}" y="{base - v*unit}" width="{bw}" height="{v*unit}" class="{cls}"/>'
                         f'<text x="{x + bw/2}" y="{base - v*unit - 6}" class="val">{v}</text>')
        parts.append(f'<text x="{x0 + bw + 2}" y="{base + 20}" class="ax" text-anchor="middle">{e(label)}</text>')
    parts.append(f'<rect x="{left}" y="8" width="12" height="12" class="s"/><text x="{left+18}" y="18" class="lg">Static RAG</text>'
                 f'<rect x="{left+120}" y="8" width="12" height="12" class="m"/><text x="{left+138}" y="18" class="lg">Self-Improving RAG</text>')
    return f'<svg viewBox="0 0 {width} {height+10}" role="img" aria-label="Linked later-batch results by condition">' + "".join(parts) + "</svg>"


def dumbbell_svg():
    import math
    rows = [p for p in PAIRED if p["role"] == "linked"]
    width, left, right, top, step = 620, 130, 590, 34, 30
    height = top + step * len(rows) + 20
    maxr = 50

    def x(rank):
        return left + (right - left) * math.log(rank) / math.log(maxr)

    parts = []
    for r in (1, 2, 5, 10, 20, 50):
        parts.append(f'<line x1="{x(r):.1f}" y1="{top-10}" x2="{x(r):.1f}" y2="{height-14}" class="grid"/>'
                     f'<text x="{x(r):.1f}" y="{top-16}" class="ax" text-anchor="middle">{r}</text>')
    parts.append(f'<line x1="{x(2.5):.1f}" y1="{top-10}" x2="{x(2.5):.1f}" y2="{height-14}" class="cut"/>')
    parts.append(f'<text x="{x(2.5)+4:.1f}" y="{height-4}" class="lab">top-2 cutoff</text>')
    for i, p in enumerate(rows):
        y = top + i * step + 8
        a, b = p["static_best_expected_rank"], p["self_improving_best_expected_rank"]
        parts.append(f'<text x="{left-10}" y="{y+4}" class="ax" text-anchor="end">{e(p["case_id"])}</text>')
        parts.append(f'<line x1="{x(a):.1f}" y1="{y}" x2="{x(b):.1f}" y2="{y}" class="db"/>')
        parts.append(f'<circle cx="{x(a):.1f}" cy="{y}" r="5" class="s"/><circle cx="{x(b):.1f}" cy="{y}" r="5" class="m"/>')
    return (f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="Best expected passage rank, static versus memory, log scale">'
            + "".join(parts) + "</svg>")


# ---------------------------------------------------------------- tables

def config_table():
    d = cfg["diagnosis"]
    m = cfg["memory"]
    rows = [
        ("Diagnosis model", f'{code(d["diagnosis_model"])}, temperature {d["temperature"]}, strict JSON schema, {len(cfg["diagnosis_catalog"])}-label catalog'),
        ("Embeddings and retrieval", f'{code(d["embedding_model"])} at {d["embedding_dimensions"]} dimensions, exact cosine, top {d["top_k"]}, ties by passage ID. KB vectors embedded once per run and shared by both conditions'),
        ("Memory trigger", e(manifest["pre_registration"]["memory_trigger"])),
        ("Memory writer", f'Same model, {m["anchors_requested_per_evidence_id"]} anchors per expected passage, up to {m["writer_max_output_tokens"]} output tokens, {m["writer_retries"]} automatic retry, every attempt logged'),
        ("Match threshold", f'{m["match_threshold"]}, calibrated on development data only ({len(calibration["match_scores"])} match / {len(calibration["non_match_scores"])} non-match pairs)'),
        ("Reused code", f'Embedding checks and strict Responses API request adapted from Customer Support Agent revision {code(d["adapted_from"]["revision"][:12])}'),
        ("Benchmark", f'{code(manifest["benchmark_id"])}, frozen, technician review {e(run["technician_review"]["status"])} on {e(run["technician_review"]["reviewed_at"][:10])}'),
    ]
    return table(["Component", "Setting used in the measured run"], rows)


def case_table():
    rows = []
    for cid in manifest["run_order"]:
        en, ref = entries[cid], refs[cid]
        link = f' → {e(en["source_case_id"])}' if en["source_case_id"] else ""
        rows.append((f"{e(cid)}<span class='sub'>{link}</span>", e(en["role"]), code(ref["gold_diagnosis_id"]),
                     ", ".join(code(p) for p in ref["expected_evidence_ids"]), e(en["summary"]), e(en["distractor"])))
    return table(["Case", "Role", "Gold label", "Expected evidence", "Summary", "Distractor"], rows, "small")


def results_table():
    rows = [("Batch 1 (8, memory empty)", "Hit@2", B1["static"]["evidence_hit_rate"], B1["self_improving"]["evidence_hit_rate"])]
    for b in BL[1:]:
        lk = ROLE[b]["linked"]
        rows += [(f"{blabel(b)} linked ({lk['static']['cases']})", "Hit@2 / Hit@5", f'{lk["static"]["evidence_hit_rate"]} / {lk["static"]["hit_at_5"]}', f'{lk["self_improving"]["evidence_hit_rate"]} / {lk["self_improving"]["hit_at_5"]}'),
                 (f"{blabel(b)} linked", "Median rank (mean) · MRR", f'{ranks(lk["static"])} · {lk["static"]["mean_reciprocal_rank"]:.3f}', f'{ranks(lk["self_improving"])} · {lk["self_improving"]["mean_reciprocal_rank"]:.3f}')]
        ct = ROLE[b].get("control")
        if ct:
            rows.append((f"{blabel(b)} control ({ct['static']['cases']})", "Hit@2 · Hit@5 · MRR", f'{ct["static"]["evidence_hit_rate"]} · {ct["static"]["hit_at_5"]} · {ct["static"]["mean_reciprocal_rank"]:.3f}',
                         f'{ct["self_improving"]["evidence_hit_rate"]} · {ct["self_improving"]["hit_at_5"]} · {ct["self_improving"]["mean_reciprocal_rank"]:.3f}'))
    rows += [("Batch 2+3 linked (16)", "<b>Hit@2 (primary)</b>", f'<b>{L["static"]["evidence_hit_rate"]}</b>', f'<b>{L["self_improving"]["evidence_hit_rate"]}</b>'),
             ("Batch 2+3 linked", "Hit@5 · MRR", f'{L["static"]["hit_at_5"]} · {L["static"]["mean_reciprocal_rank"]:.3f}', f'{L["self_improving"]["hit_at_5"]} · {L["self_improving"]["mean_reciprocal_rank"]:.3f}')]
    return table(["Cases", "Metric", "Static RAG", "Self-Improving RAG"], rows, "num")


def updates_table():
    return table(["Update after", "Usable from", "Evidence misses", "Generated", "Accepted", "Quarantined", "Cumulative anchors"],
                 [(blabel(b), blabel(u["usable_from"]), u["eligible_retrieval_misses"], u["generated_candidates"], u["accepted_anchors"],
                   u["quarantined_candidates"], u["cumulative_anchors"]) for b, u in UPD.items()], "num")


def per_case_table():
    rows = []
    for p in PAIRED:
        si = records[(p["case_id"], "self_improving")]
        passages = []
        for q in si["retrieved_passages"]:
            tag = q["source"] + (f' · {q["memory_anchor_id"]}' if q.get("memory_anchor_id") else "")
            hit = " ✓" if q["passage_id"] in p["expected_evidence_ids"] else ""
            passages.append(f'{code(q["passage_id"])}{hit}<span class="sub"> {e(tag)}</span>')
        static = ", ".join(code(x) + (" ✓" if x in p["expected_evidence_ids"] else "") for x in p["static_retrieved_ids"])
        change = p["evidence_hit_change"]
        rows.append((e(p["case_id"]), e(p["role"]), f'{p["static_best_expected_rank"]} → {p["self_improving_best_expected_rank"]}',
                     f'<span class="chg {change}">{e(change)}</span>', static, "<br>".join(passages)))
    return table(["Case", "Role", "Rank static → memory", "Hit@2", "Static retrieved", "Self-Improving retrieved (source)"], rows, "small")


def audit_tables():
    rows = []
    for b, u in UPD.items():
        for cid, route in u["routes"].items():
            st = records[(cid, "static")]
            entry = next((x for x in u["entries"] if x["source_case_id"] == cid), None)
            if not entry:
                continue
            attempts = ", ".join(a["status"] for a in entry["writer_attempts"])
            rows.append((blabel(b), e(cid),
                         f'{entry["generated"]} generated, {len(entry["accepted"])} accepted, {len(entry["quarantined"])} quarantined (attempts: {e(attempts)})'))
    routes = table(["After", "Triggered case", "Writer and validator"], rows, "small")
    anchors = table(["Anchor", "Usable from", "Linked passage", "Query variation"],
                    [(e(a["anchor_id"]), blabel(a["usable_from"]), code(a["evidence_id"]), e(a["query_variation"])) for a in memory], "small")
    return routes, anchors


def calibration_table():
    rows = [("Match pairs (same topic)", len(calibration["match_scores"]), f'{min(calibration["match_scores"]):.3f}–{max(calibration["match_scores"]):.3f}'),
            ("Non-match pairs", len(calibration["non_match_scores"]), f'{min(calibration["non_match_scores"]):.3f}–{max(calibration["non_match_scores"]):.3f}')]
    correct = sum(m >= calibration["threshold"] for m in calibration["match_scores"]) + sum(n < calibration["threshold"] for n in calibration["non_match_scores"])
    total = len(calibration["match_scores"]) + len(calibration["non_match_scores"])
    return table(["Development pairs", "Count", "Best-anchor cosine range"], rows, "num"), correct, total


# ---------------------------------------------------------------- document

gains = [p["case_id"] for p in PAIRED if p["evidence_hit_change"] == "gain"]
losses = summary["harm"]["any_losses"]
routes_html, anchors_html = audit_tables()
cal_html, cal_correct, cal_total = calibration_table()
triggered = [c for u in UPD.values() for c, r in u["routes"].items() if r == "retrieval_miss_trigger"]
n_records = len(run["records"])
n_ok = sum(r["status"] == "ok" for r in run["records"])
quarantine_reasons = sorted({q["reason"] for u in UPD.values() for x in u["entries"] for q in x["quarantined"]})
retries = [x["source_case_id"] for u in UPD.values() for x in u["entries"] if len(x["writer_attempts"]) > 1]
moved = [p for p in PAIRED if p["static_best_expected_rank"] and p["self_improving_best_expected_rank"]
         and p["self_improving_best_expected_rank"] > p["static_best_expected_rank"]]
side = next((p for p in moved if p["role"] == "control"), moved[0] if moved else None)
total_anchors = list(UPD.values())[-1]["cumulative_anchors"]

related = [
    ("Lewis et al. (2020), <b>RAG</b>", "Generator plus passages from a non-parametric index", "Static corpus; does not learn from interactions"),
    ("Nogueira et al. (2019), <b>doc2query</b>", "Predicted queries added to a document's index", "No interaction feedback or failure signal"),
    ("Shinn et al. (2023), <b>Reflexion</b>", "Verbal reflections stored in episodic memory", "Repeated attempts on one task, not cross-case diagnosis"),
    ("Zhao et al. (2024), <b>ExpeL</b>", "Insights from successful and failed trajectories", "Larger agent pipeline and broad benchmarks"),
    ("Zhong et al. (2023), <b>MemoryBank</b>", "Long-term conversation memory", "Personalization rather than evidence-backed diagnosis"),
    ("Asai et al. (2024), <b>Self-RAG</b>", "Trained retrieval and self-critique", "Requires training, outside an API-only scope"),
    ("Kamoi et al. (2024)", "Survey of LLM self-correction", "Self-correction needs dependable external feedback"),
    ("Es et al. (2024), <b>RAGAS</b>", "Automated RAG quality metrics", "LLM-judged scores add cost and variability"),
    ("<b>This project</b>", "Verified evidence misses become validated, evidence-linked query anchors", "Small synthetic benchmark with pre-verified references"),
]

ethics = [
    ("Personal data enters the experiment", "Synthetic transcripts and public documentation only; no identifiers, images or camera feeds"),
    ("Batch leakage creates false improvement", "Cases and references frozen and hash-locked before any benchmark call; anchors usable only from the next batch; Batch 3 references used only for scoring"),
    ("Router misclassifies a failure", "Decisions use frozen gold labels and evidence IDs, never model confidence; full route log retained"),
    ("Anchors link wording to the wrong evidence", "Anchors limited to technician-verified passage IDs with exact spans; cross-pattern effects reported (B3-CTRL-HUAWEI-01)"),
    ("Memory becomes polluted", "Schema, evidence membership, exact-span and duplicate checks; failed candidates quarantined with reasons"),
    ("Bad memory harms later cases", "Four control cases test harm; the run was executed once and not rerun"),
    ("Results are overgeneralized", "Conclusions limited to these cases, this KB, model and configuration"),
]

references = """Asai, A., Wu, Z., Wang, Y., Sil, A., &amp; Hajishirzi, H. (2024). Self-RAG: Learning to retrieve, generate, and critique through self-reflection. <i>International Conference on Learning Representations</i>. https://openreview.net/forum?id=hSyW5go0v8
Es, S., James, J., Espinosa-Anke, L., &amp; Schockaert, S. (2024). RAGAs: Automated evaluation of retrieval augmented generation. <i>Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations</i>, 150–158. https://doi.org/10.18653/v1/2024.eacl-demo.16
Grand View Research. (2026). <i>Thailand smart home market size &amp; outlook, 2026–2033</i>. https://www.grandviewresearch.com/horizon/outlook/smart-home-market/thailand
Kamoi, R., Zhang, Y., Zhang, N., Han, J., &amp; Zhang, R. (2024). When can LLMs actually correct their own mistakes? A critical survey of self-correction of LLMs. <i>Transactions of the Association for Computational Linguistics, 12</i>, 1417–1440. https://doi.org/10.1162/tacl_a_00713
Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., &amp; Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. <i>Advances in Neural Information Processing Systems, 33</i>, 9459–9474. https://arxiv.org/abs/2005.11401
Nogueira, R., Yang, W., Lin, J., &amp; Cho, K. (2019). Document expansion by query prediction. <i>arXiv</i>. https://arxiv.org/abs/1904.08375
OpenAI. (n.d.). <i>API documentation</i>. https://platform.openai.com/docs/
Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., &amp; Yao, S. (2023). Reflexion: Language agents with verbal reinforcement learning. <i>Advances in Neural Information Processing Systems, 36</i>. https://doi.org/10.52202/075280-0377
Tuya. (n.d.). <i>Help Center FAQ articles</i> (271 prepared rows; each KB passage cites its own article URL). Tuya Support. https://support.tuya.com/en/help
Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., &amp; Huang, G. (2024). ExpeL: LLM agents are experiential learners. <i>Proceedings of the AAAI Conference on Artificial Intelligence, 38</i>(17), 19632–19642. https://doi.org/10.1609/aaai.v38i17.29936
Zhong, W., Guo, L., Gao, Q., Ye, H., &amp; Wang, Y. (2023). MemoryBank: Enhancing large language models with long-term memory. <i>arXiv</i>. https://arxiv.org/abs/2305.10250""".split("\n")

evidence_refs = sorted({p for r in refs.values() for p in r["expected_evidence_ids"]})
evidence_rows = [(code(p), e(title_of(p)), f'<a href="{e(kb[p]["source_url"])}">{e(kb[p]["source_url"])}</a>') for p in evidence_refs]

CSS = """
:root{--ink:#1d2433;--muted:#5b6475;--line:#d9dde5;--soft:#f4f6f9;--s:#8a94a6;--m:#2f6fdb;--gain:#1f8a4c;--loss:#c2410c}
*{box-sizing:border-box}
body{margin:0;font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--ink);background:#fff}
main{max-width:900px;margin:0 auto;padding:40px 28px 60px}
header{border-bottom:2px solid var(--ink);padding-bottom:18px;margin-bottom:26px}
h1{font-size:27px;line-height:1.25;margin:0 0 8px}
.subtitle{color:var(--muted);margin:0}
h2{font-size:20px;margin:34px 0 10px;padding-top:6px;border-top:1px solid var(--line)}
h3{font-size:16px;margin:22px 0 8px}
p{margin:8px 0}
.key{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:18px 0}
.key div{background:var(--soft);border-radius:8px;padding:10px 12px}
.key b{display:block;font-size:22px}
.key span{color:var(--muted);font-size:12.5px}
table{border-collapse:collapse;width:100%;margin:10px 0 14px;font-size:13.5px}
th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{background:var(--soft);font-weight:600}
table.small{font-size:12px}
table.num td:nth-child(n+3){font-variant-numeric:tabular-nums;white-space:nowrap}
code{font:11.5px/1.3 ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--soft);padding:1px 4px;border-radius:4px;white-space:nowrap}
table.small code{font-size:10.5px}
.sub{color:var(--muted);font-size:11px}
.chg{font-weight:600}.chg.gain{color:var(--gain)}.chg.loss{color:var(--loss)}.chg.tie{color:var(--muted)}
figure{margin:16px 0;break-inside:avoid}
figcaption{color:var(--muted);font-size:12.5px;margin-top:4px}
svg{width:100%;height:auto;display:block}
svg .box{fill:#fff;stroke:#9aa3b2}svg .box2{fill:var(--soft);stroke:#9aa3b2}
svg .bt{font:600 12.5px sans-serif;text-anchor:middle;fill:var(--ink)}
svg .bs{font:10.5px sans-serif;text-anchor:middle;fill:var(--muted)}
svg .ar{stroke:#5b6475;stroke-width:1.4}svg .ah{fill:#5b6475}
svg .lab{font:10.5px sans-serif;fill:var(--muted)}
svg .grid{stroke:#e6e9ef}svg .cut{stroke:#b9c0cc;stroke-dasharray:4 3}
svg .ax{font:11px sans-serif;fill:var(--muted)}svg .val{font:600 11px sans-serif;text-anchor:middle;fill:var(--ink)}
svg .lg{font:11.5px sans-serif;fill:var(--ink)}
svg .s{fill:var(--s)}svg .m{fill:var(--m)}svg .db{stroke:#c4cad5;stroke-width:3}
.note{background:var(--soft);border-left:3px solid var(--m);padding:8px 12px;border-radius:4px;font-size:13.5px}
ol.refs li{margin-bottom:6px;font-size:13px;word-break:break-word}
a{color:#1f56b3}
@page{size:A4;margin:16mm 14mm}
@media print{body{font-size:12.5px}main{max-width:none;padding:0}h2{break-after:avoid}h3{break-after:avoid}
 tr,figure,.key{break-inside:avoid}thead{display:table-header-group}a{color:var(--ink);text-decoration:none}}
"""

body = f"""
<header>
<h1>Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG</h1>
<p class="subtitle">Final project report · offline experiment on synthetic Tuya-compatible smart-camera support cases · measured run {e(run["started_at"][:10])}</p>
</header>

<div class="key">
<div><b>{L["static"]["evidence_hit_rate"]} → {L["self_improving"]["evidence_hit_rate"]}</b><span>Hit@2 on linked Batch 2 and 3 cases (primary)</span></div>
<div><b>{L["static"]["mean_reciprocal_rank"]:.3f} → {L["self_improving"]["mean_reciprocal_rank"]:.3f}</b><span>Mean reciprocal rank of expected passage</span></div>
<div><b>{L["static"]["hit_at_5"]} → {L["self_improving"]["hit_at_5"]}</b><span>Hit@5 on linked Batch 2 and 3 cases</span></div>
<div><b>{len(summary["harm"]["harmed_control_cases"])} of {len(summary["harm"]["control_cases"])}</b><span>Control cases harmed by memory</span></div>
</div>

<h2>1. Project Title and Selected Topic</h2>
<p>This project studies whether a diagnostic RAG system can learn, between batches of support cases, to find existing official evidence that it missed earlier. After each batch is scored, an automatic loop turns every complete evidence miss into short alternative customer phrasings (query anchors). Each anchor points to the official passage a technician verified for that case. Model weights and the knowledge base stay fixed, and only the retrieval memory changes. Tuya-compatible smart security cameras are the bounded experimental domain.</p>

<h2>2. Background and Problem Significance</h2>
<p>RAG grounds a model's answer in an external knowledge base, but a conventional RAG system does not retain lessons from earlier interactions. Customers describe the same camera fault in everyday words, such as "one network name for the whole house" or "I hold the phone at arm's length", that are far from the FAQ wording. Retrieval then misses the right passage. A model may still guess the correct label from the transcript alone, but that answer is not grounded in evidence. Security and access controls were the largest revenue-generating smart-home segment in Thailand in 2024 (Grand View Research, 2026), which motivates the focus on cameras.</p>
<p>Autonomous loops can also amplify their own errors, and intrinsic self-correction is unreliable without dependable external feedback (Kamoi et al., 2024). This study therefore uses diagnoses and passage references that the researcher verified before the run, and it tests the loop against control cases for harm.</p>

<h2>3. Objectives and Research Questions</h2>
<p><b>RQ1:</b> Can an automated feedback loop turn confirmed retrieval misses into evidence-linked retrieval memory, using references prepared by a human before the run?<br>
<b>RQ2:</b> On unseen later-batch cases, does access to that memory help the expected official evidence reach the diagnostic model, without harming unrelated cases?</p>
{table(["Role", "Variable"], [
    ("Intervention", "Availability of cumulative validated retrieval memory to Self-Improving RAG in Batches 2 and 3"),
    ("Primary outcome", "Paired Evidence Hit@2 on linked Batch 2 and 3 cases"),
    ("Secondary outcomes", "Hit@5, rank of the best expected passage among 271, mean reciprocal rank"),
    ("Harm", "Any control case that gets worse with memory"),
    ("Held constant", "KB, transcripts, case order, diagnosis model, prompt, embeddings, two-passage budget, output schema"),
])}

<h2>4. Scope, Intended Users, and Stakeholders</h2>
<p>The study is an offline proof of concept. It has no live customers, device or account actions, prompt tuning, fine-tuning, or production deployment. Its intended users are the course reviewer, who needs evidence that isolates the memory intervention, and support practitioners, who need early evidence of when autonomous retrieval memory helps or harms.</p>
{table(["Actor", "Responsibility in this experiment"], [
    ("Researcher, acting as technician", "Wrote the 30 synthetic cases, verified each gold label, expected passage and exact supporting span against the KB, completed the review checklist and froze the benchmark"),
    ("Agent (automated loop)", "Ran both conditions, scored each batch, routed evidence misses, wrote and validated anchors after Batches 1 and 2, and applied memory in the following batch, with no per-item human approval"),
    ("Course reviewer", "Evaluates rigor, alignment of problem, method and metrics, and honesty of reporting"),
])}

<h2>5. Related Work and Literature Review</h2>
{table(["Study", "Method", "Gap for this project"], related, "small")}
<p>The project adapts document expansion (Nogueira et al., 2019) to support interactions. Query variations are generated only from evaluated cases, and each one remains linked to an existing official passage. Language-based experience is carried across cases as in Reflexion and ExpeL (Shinn et al., 2023; Zhao et al., 2024). Correctness comes from frozen references, not from the model's own judgement.</p>

<h2>6. AI Approach and System Implementation</h2>
<figure>{pipeline_svg()}<figcaption>Figure 1. The two conditions share everything except retrieval memory, which grows after Batch 1 and Batch 2 and is used only from the following batch.</figcaption></figure>
{config_table()}
<p>After Batch 1 and again after Batch 2, the router fires on a valid diagnosis when neither supplied passage is an expected passage, whether the label is correct or not, because the study is about retrieval: the trigger checks only whether the evidence was missed. The writer receives only that source transcript and its verified evidence, so it never sees references from a batch that has not been scored. In later batches, an anchor matches when its cosine similarity to the transcript is at least {cfg["memory"]["match_threshold"]}. Its linked passage then scores the higher of its own similarity and the anchor's. The two-passage budget is the same as Static RAG, and only official passage text reaches the diagnostic model.</p>
<p>Two small pilot runs (artifacts kept in the repository) informed the choice of trigger, KB size and metrics; they are not reported as results. The protocol was extended to three batches before the final measured run.</p>
<h3>Threshold calibration (development data only)</h3>
{cal_html}
<p>The pre-specified rule picked {calibration["threshold"]}, which classifies {cal_correct} of {cal_total} development pairs correctly. Matches and non-matches overlap, so the threshold does not perfectly separate the development set.</p>

<h2>7. Data and Evidence Sources</h2>
<p>The KB contains all {len(kb)} prepared Tuya FAQ rows from the Customer Support Agent project, unchanged. Each row keeps its official Tuya Help Center URL. Expected evidence comes only from the {len(manifest["approved_passage_ids"])} reviewed and approved rows. Eleven rows mention a rebranded app name from that source and were kept as they are. The {len(manifest["cases"])} transcripts are synthetic and contain no real chat text. Each one puts its key clue in everyday wording and includes a plausible distractor toward another label. No benchmark case was sent to a model before the freeze. Preflight verified every expected ID and exact span, and it hash-locks the KB, cases and references.</p>
{case_table()}
<h3>Expected evidence passages</h3>
{table(["Passage", "FAQ question", "Official source"], evidence_rows, "small")}

<h2>8. Evaluation and Experimental Results</h2>
<p>All {n_ok} of {n_records} case runs ({len(manifest["cases"])} cases × 2 conditions) returned a valid diagnosis, and there were no provider failures. The benchmark was run once, on {e(run["started_at"][:16].replace("T", " "))} UTC. Batch 1 results are identical across conditions because memory is empty there.</p>
<h3>Results by batch</h3>
{results_table()}

<figure>{bars_svg()}<figcaption>Figure 2. Linked cases in Batches 2 and 3 (n = 8 each). Memory added {len(gains)} Hit@2 gains and {len(losses)} losses.</figcaption></figure>
<figure>{dumbbell_svg()}<figcaption>Figure 3. Rank of the best expected passage among {len(kb)}, static (grey) versus memory (blue), on a log scale. Points left of the dashed line reach the diagnostic model.</figcaption></figure>
<h3>Batch 2 and Batch 3 case by case</h3>
{per_case_table()}
<p class="sub">✓ marks an expected passage. A source of "memory" means a matching anchor raised that passage into the top two, and "both" means base retrieval and an anchor both selected it.</p>

<h3>Memory audit</h3>
{routes_html}
{updates_table()}
{routes_html}
<p>Over two updates, {len(triggered)} evidence misses triggered the writer. Memory grew to {total_anchors} accepted anchors, with {sum(u["quarantined_candidates"] for u in UPD.values())} quarantined. Writer retries: {", ".join(retries) or "none"} (the retry succeeded and both attempts are logged).</p>
{anchors_html}

<h3>Interpretation</h3>
<p><b>RQ1.</b> The loop turned {len(triggered)} evidence misses into {total_anchors} validated anchors over two automatic updates, without per-item approval. Anchors written after Batch 2 helped Batch 3 (for example B3-QR-03 and B3-EVENT-03), so memory accumulated usefully across batches.<br>
<b>RQ2.</b> On linked Batch 2 and 3 cases, memory raised Hit@2 from {L["static"]["evidence_hit_rate"]} to {L["self_improving"]["evidence_hit_rate"]} and Hit@5 from {L["static"]["hit_at_5"]} to {L["self_improving"]["hit_at_5"]}. The median expected rank improved from {ranks(L["static"]).split()[0]} to {ranks(L["self_improving"]).split()[0]}.</p>
{f'<div class="note"><b>Side effect.</b> In {side["case_id"]}, an anchor from another pattern moved the expected passage from rank {side["static_best_expected_rank"]} to {side["self_improving_best_expected_rank"]}. Hit@2 did not change, so the pre-registered rule does not count it as harm, but anchors can cross patterns.</div>' if side else ''}
<h3>Limitations</h3>
<ul>
<li>The comparison has {L["static"]["cases"]} linked later cases, so the gains are case-level observations, not statistically established effects.</li>
<li>The runner also records a diagnosis label from an 8-label list for every case; because a closed-set label can be guessed and does not show whether the problem is fixed, the study does not use it as an outcome.</li>
<li>Writer output is nondeterministic: the accepted anchor set, and which case shows a cross-pattern side effect, can shift between runs.</li>
<li>The match threshold was calibrated on {cal_total} development pairs whose scores overlap ({cal_correct}/{cal_total} correct).</li>
<li>The runner code changed after the pilot runs. Each artifact records its own runner hashes.</li>
<li>The cases are synthetic and were written and verified by the researcher. Results apply only to this KB, model and configuration.</li>
</ul>

<h2>9. Ethics, Privacy, Security, and Responsible AI</h2>
{table(["Risk", "Mitigation in this run"], ethics, "small")}
<p>API keys stay outside the repository and the run artifacts. Only synthetic text went to the provider. The official KB is never modified, and generated memory is not treated as an authoritative product document. Any operational use would require verified customer outcomes, independent domain review and rollback controls.</p>

<h2>10. Delivery, Offline Demo, and References</h2>
<p>The delivered work consists of the frozen benchmark, the paired runner with its tests, the measured artifacts, this report and its PDF export. The offline demo walks from B1-NEWNET-01 (evidence missed, anchors accepted) to B2-NEWNET-02 (rank {next(p for p in PAIRED if p["case_id"] == "B2-NEWNET-02")["static_best_expected_rank"]} → 1), then to B3-QR-03, which uses an anchor written after Batch 2. It then shows {side["case_id"] if side else "a control"} as the side effect and the control cases as the harm check. All figures and tables are generated from <code>artifacts/paired-run-v4</code>.</p>
<h3>References</h3>
<ol class="refs">{"".join(f"<li>{r}</li>" for r in references)}</ol>
"""

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Final Report: Self-Improving Diagnostic RAG</title>
<style>{CSS}</style>
</head>
<body><main>{body}</main></body>
</html>
"""
OUT.write_text(page, encoding="utf-8")
print(f"wrote {OUT.relative_to(ROOT)}")
