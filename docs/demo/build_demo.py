"""Build the offline back-office demo from the measured v4 artifacts.

    python3 docs/demo/build_demo.py

Writes docs/demo/back-office.html: one self-contained file with inline CSS and no
network requests. Every value is read from artifacts/paired-run-v4,
data/benchmark-v4 and artifacts/v3-calibration.json.
"""

import html
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "back-office.html"


def load(root=ROOT):
    run_dir, bench = root / "artifacts/paired-run-v4", root / "data/benchmark-v4"
    manifest = json.loads((bench / "manifest.json").read_text())
    return {
        "summary": json.loads((run_dir / "summary.json").read_text()),
        "run": json.loads((run_dir / "run.json").read_text()),
        "memory": json.loads((run_dir / "memory.json").read_text())["anchors"],
        "manifest": manifest,
        "calibration": json.loads((root / "artifacts/v3-calibration.json").read_text()),
        "kb": {r["passage_id"]: r for r in json.loads((bench / "kb.json").read_text())},
        "cases": {e["case_id"]: json.loads((bench / e["case_file"]).read_text()) for e in manifest["cases"]},
        "refs": {e["case_id"]: json.loads((bench / e["reference_file"]).read_text()) for e in manifest["cases"]},
    }


def e(text):
    return html.escape(str(text))


def code(text):
    return "<code>" + e(text).replace("_", "_<wbr>") + "</code>"


def title_of(row):
    return row["text"].split("\n", 1)[0].removeprefix("Question: ").strip()


def badge(text, kind):
    return f'<span class="badge {kind}">{e(text)}</span>'


def table(head, rows, cls=""):
    out = [f'<table class="{cls}"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"]
    out += ["<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows]
    return "".join(out) + "</tbody></table>"


def render(d):
    S, R, M, KB = d["summary"], d["run"], d["manifest"], d["kb"]
    entries = {x["case_id"]: x for x in M["cases"]}
    recs = {(r["case_id"], r["condition"]): r for r in R["records"]}
    audit = R["memory_audit"]
    updates = R["memory_updates"]
    audit_by = {x["source_case_id"]: x for u in updates.values() for x in u["entries"]}
    routes = {c: r for u in updates.values() for c, r in u["routes"].items()}
    batch_list = R["batches"]
    blabel = lambda b: "Batch " + b.split("_")[1]
    anchors = {a["anchor_id"]: a for a in d["memory"]}
    threshold = R["config"]["memory"]["match_threshold"]
    paired = {p["case_id"]: p for b in S["paired"] for p in S["paired"][b]}
    L, C = S["later_linked"], None

    def passage_card(pid, expected, extra=""):
        row = KB[pid]
        mark = badge("expected", "ok") if pid in expected else ""
        return (f'<details class="psg"><summary>{code(pid)} {mark} {e(title_of(row))}{extra}</summary>'
                f'<pre>{e(row["text"])}</pre><a href="{e(row["source_url"])}">{e(row["source_url"])}</a></details>')

    def transcript(cid):
        return "".join(f'<div class="turn {t["role"]}"><b>{e(t["role"])}</b><p>{e(t["content"])}</p></div>'
                       for t in d["cases"][cid]["turns"])

    def reference(cid):
        ref = d["refs"][cid]
        spans = "".join(f'<li>{code(p)} <q>{e(ref["gold_evidence_spans"][p])}</q></li>' for p in ref["expected_evidence_ids"])
        return (f'<div class="ref"><h4>Technician reference</h4><p>Gold label {code(ref["gold_diagnosis_id"])}</p>'
                f'<ul>{spans}</ul><p class="muted">{e(ref["applicability_note"])}</p></div>')

    def retrieval(rec, expected, with_source):
        rows = []
        for i, q in enumerate(rec["retrieved_passages"], 1):
            src = ""
            if with_source:
                kind = {"base": "muted", "memory": "mem", "both": "mem"}[q["source"]]
                src = badge(q["source"], kind)
                if q.get("memory_anchor_id"):
                    src += f' {code(q["memory_anchor_id"])} <span class="muted">anchor cos {q["memory_score"]:.3f} vs own {q["base_score"]:.3f}</span>'
            rows.append(f'<li><span class="rank">#{i}</span> <span class="muted">cos {q["score"]:.3f}</span> {src}{passage_card(q["passage_id"], expected)}</li>')
        rank = rec["score"]["best_expected_rank"]
        return f'<ol class="ret">{"".join(rows)}</ol><p class="muted">Best expected passage rank among {len(KB)}: <b>{rank}</b></p>'

    def diagnosis(rec, gold):
        dg = rec["diagnosis"]
        cites = ", ".join(code(x) for x in dg["evidence_ids"]) or "none"
        return (f'<div class="dx"><span class="muted">Model output</span> {code(dg["diagnosis_id"])}'
                f'<p class="muted">Cited: {cites}</p><p>{e(dg["reason"])}</p></div>')

    def anchor_rows(cid):
        entry = audit_by.get(cid)
        if not entry:
            return '<p class="muted">The writer did not run because the case retrieved its evidence.</p>'
        attempts = ", ".join(f'attempt {a["attempt"]}: {a["status"]}' for a in entry["writer_attempts"])
        rows = [(code(a), code(anchors[a]["evidence_id"]), e(anchors[a]["query_variation"]), badge("accepted", "ok")) for a in entry["accepted"]]
        for q in entry["quarantined"]:
            cand = q["candidate"]
            gold = d["refs"][cid]["gold_evidence_spans"].get(cand.get("evidence_id"), "")
            span = cand.get("supporting_span", "")
            if gold and span.startswith(gold) and len(span) > len(gold):
                why = (f'The supporting span began with the exact reference text but had {len(span) - len(gold)} characters of '
                       'unrelated generated text appended. That text is not shown.')
            else:
                why = "The supporting span did not equal the verified reference span."
            rows.append(("—", code(cand.get("evidence_id", "")), e(cand.get("query_variation", "")),
                         badge("quarantined", "bad") + f' {code(q["reason"])}<p class="muted">{e(why)}</p>'))
        return (f'<p class="muted">Writer {e(attempts)}. {entry["generated"]} generated, {len(entry["accepted"])} accepted, '
                f'{len(entry["quarantined"])} quarantined.</p>' + table(["Anchor", "Passage", "Query variation", "Validation"], rows))

    def b1_view(cid):
        rec, ref = recs[(cid, "static")], d["refs"][cid]
        route = routes[cid]
        hit = rec["score"]["evidence_hit"]
        why = ("Neither supplied passage was an expected passage, so the evidence-miss trigger fired"
               + "."
               if route == "retrieval_miss_trigger" else "An expected passage was supplied, so no memory was written.")
        return f"""
<section class="view" id="{cid}"><h2>{e(cid)} <span class="muted">Batch 1 source · {e(entries[cid]["pattern_id"])}</span></h2>
<p>{e(entries[cid]["summary"])} <span class="muted">Distractor: {e(entries[cid]["distractor"])}</span></p>
<div class="grid2"><div><h3>Transcript</h3>{transcript(cid)}</div><div>{reference(cid)}</div></div>
<h3>Retrieved passages (both conditions identical; memory empty)</h3>{retrieval(rec, ref["expected_evidence_ids"], False)}
<h3>Model output</h3>{diagnosis(rec, ref["gold_diagnosis_id"])}
<h3>Router decision</h3><p>{badge(route, "mem" if route == "retrieval_miss_trigger" else "muted")} Hit@2 {badge("hit" if hit else "miss", "ok" if hit else "bad")}</p><p>{e(why)}</p>
<h3>Memory written from this case</h3>{anchor_rows(cid)}
</section>"""

    def b2_view(cid):
        p, ref = paired[cid], d["refs"][cid]
        st, si = recs[(cid, "static")], recs[(cid, "self_improving")]
        role = p["role"]
        sims = sorted(si.get("anchor_similarities", {}).items(), key=lambda kv: -kv[1])[:5]
        sim_rows = [(code(a), code(anchors[a]["evidence_id"]), f"{v:.3f}",
                     badge("match", "mem") if v >= threshold else badge("below", "muted")) for a, v in sims]
        flag = ""
        a, b = p["static_best_expected_rank"], p["self_improving_best_expected_rank"]
        if a and b and b > a:
            flag = (f'<div class="warn"><b>Side effect.</b> With memory, the expected passage moved down from rank {a} to {b}. '
                    f'Hit@2 {e(p["evidence_hit_change"])}; the pre-registered harm rule counts only losses on controls.</div>')
        if cid in routes:
            flag += f'<p>Router after this batch: {badge(routes[cid], "mem" if routes[cid] == "retrieval_miss_trigger" else "muted")}</p>' + (anchor_rows(cid) if cid in audit_by else "")
        src = f'linked to {e(p["source_case_id"])}' if p["source_case_id"] else "control: no Batch 1 source"
        changes = " ".join(f'{label} {badge(p[k], {"gain": "ok", "loss": "bad"}.get(p[k], "muted"))}'
                           for label, k in (("Hit@2", "evidence_hit_change"), ("Hit@5", "hit_at_5_change")))
        return f"""
<section class="view" id="{cid}"><h2>{e(cid)} <span class="muted">{blabel(entries[cid]["batch_id"])} {e(role)} · {src}</span></h2>
<p>{e(entries[cid]["summary"])} <span class="muted">Distractor: {e(entries[cid]["distractor"])}</span></p>
<p>Expected rank {p["static_best_expected_rank"]} → {p["self_improving_best_expected_rank"]} · {changes}</p>{flag}
<div class="grid2"><div><h3>Transcript</h3>{transcript(cid)}</div><div>{reference(cid)}</div></div>
<div class="grid2 cmp"><div><h3>Static RAG</h3>{retrieval(st, ref["expected_evidence_ids"], False)}{diagnosis(st, ref["gold_diagnosis_id"])}</div>
<div><h3>Self-Improving RAG</h3>{retrieval(si, ref["expected_evidence_ids"], True)}{diagnosis(si, ref["gold_diagnosis_id"])}</div></div>
<h3>Closest anchors to this transcript (threshold {threshold})</h3>{table(["Anchor", "Linked passage", "Cosine", "Match"], sim_rows, "small")}
</section>"""

    # Overview
    def metric_rows(label, block):
        fmt = lambda v: f"{v:.3f}" if isinstance(v, float) else v
        return [(label + " · " + name, fmt(block["static"][k]), fmt(block["self_improving"][k])) for name, k in
                (("Hit@2", "evidence_hit_rate"), ("Hit@5", "hit_at_5"), ("MRR", "mean_reciprocal_rank"))]

    def med(block):
        values = block["best_expected_ranks"]
        m = statistics.median(values)
        return str(int(m)) if float(m).is_integer() else str(m)

    overview_rows = metric_rows("Batch 1", S["batches"]["batch_1"])
    for b in batch_list[1:]:
        for role in ("linked", "control"):
            if role in S["by_role"][b]:
                overview_rows += metric_rows(f"{blabel(b)} {role}", S["by_role"][b][role])
    overview_rows += [("Batch 2+3 linked · median best rank", med(L["static"]), med(L["self_improving"]))]
    update_rows = [(blabel(b), blabel(u["usable_from"]), u["eligible_retrieval_misses"], u["generated_candidates"], u["accepted_anchors"], u["quarantined_candidates"], u["cumulative_anchors"]) for b, u in updates.items()]
    ok_records = sum(r["status"] == "ok" for r in R["records"])
    cal = d["calibration"]
    overview = f"""
<section class="view" id="overview"><h2>Run overview</h2>
<div class="kpis">
<div><b>{L["static"]["evidence_hit_rate"]} → {L["self_improving"]["evidence_hit_rate"]}</b>Evidence Hit Rate (Hit@2), linked Batch 2+3</div>
<div><b>{L["static"]["mean_reciprocal_rank"]:.3f} → {L["self_improving"]["mean_reciprocal_rank"]:.3f}</b>MRR, linked Batch 2+3</div>
<div><b>{L["static"]["hit_at_5"]} → {L["self_improving"]["hit_at_5"]}</b>Hit@5, linked Batch 2+3</div>
<div><b>{len(S["harm"]["harmed_control_cases"])} / {len(S["harm"]["control_cases"])}</b>controls harmed</div></div>
{table(["Cases · metric", "Static RAG", "Self-Improving RAG"], overview_rows, "num")}
<h3>Cumulative memory updates</h3>{table(["After", "Usable from", "Triggers", "Generated", "Accepted", "Quarantined", "Cumulative anchors"], update_rows, "num")}
<p>Coverage {ok_records}/{len(R["records"])} valid case runs. Match threshold {threshold}, calibrated on development data only
({len(cal["match_scores"])} match and {len(cal["non_match_scores"])} non-match pairs).</p>
<p class="muted">Benchmark {code(M["benchmark_id"])}, frozen with technician review {e(R["technician_review"]["status"])}. The run started {e(R["started_at"])}.
Model {code(R["config"]["diagnosis"]["diagnosis_model"])}, embeddings {code(R["config"]["diagnosis"]["embedding_model"])}, top {R["config"]["diagnosis"]["top_k"]}.</p>
</section>"""

    # Walkthrough
    nn1, nn2 = recs[("B1-NEWNET-01", "static")], paired["B2-NEWNET-02"]
    qr3 = paired["B3-QR-03"]
    worse = [c for c, p in paired.items() if p["role"] == "control" and p["static_best_expected_rank"] and p["self_improving_best_expected_rank"]
             and p["self_improving_best_expected_rank"] > p["static_best_expected_rank"]]
    steps = [
        ("B1-NEWNET-01", "A Batch 1 miss", f'The customer changed the Wi-Fi password. The expected passage {code(d["refs"]["B1-NEWNET-01"]["expected_evidence_ids"][0])} ranked {nn1["score"]["best_expected_rank"]}, so neither supplied passage was evidence.'),
        ("audit", "Router, writer and validator", f'After Batch 1, {updates["batch_1"]["eligible_retrieval_misses"]} misses wrote {updates["batch_1"]["accepted_anchors"]} accepted anchors. After Batch 2, {updates["batch_2"]["eligible_retrieval_misses"]} more misses added {updates["batch_2"]["accepted_anchors"]}.'),
        ("B2-NEWNET-02", "A new customer, different words", f'Static RAG ranks the expected passage {nn2["static_best_expected_rank"]}. With memory it moves to rank {nn2["self_improving_best_expected_rank"]}.'),
        ("B3-QR-03", "Memory keeps accumulating", f'B2-QR-02 missed, so its anchors became usable in Batch 3. B3-QR-03 moves from rank {qr3["static_best_expected_rank"]} to {qr3["self_improving_best_expected_rank"]} via {code(qr3["memory_used"][0])}.'),
        ((worse or ["harm"])[0], "A side effect", "An anchor from another pattern moved a control's expected passage down one rank. Hit@2 is unchanged."),
        ("harm", "Harm check", f'Control cases have no source pattern. Harmed: {len(S["harm"]["harmed_control_cases"])} of {len(S["harm"]["control_cases"])}.'),
    ]
    walk = '<section class="view" id="walkthrough"><h2>Guided walkthrough</h2><ol class="steps">' + "".join(
        f'<li><a href="#{t}"><b>{e(h)}</b></a><p>{b}</p></li>' for t, h, b in steps) + "</ol></section>"

    # Audit
    audit_view = '<section class="view" id="audit"><h2>Memory audit</h2>'
    for b, u in updates.items():
        rows = []
        for cid, route in u["routes"].items():
            x = audit_by.get(cid)
            rows.append((f'<a href="#{cid}">{e(cid)}</a>', badge(route, "mem" if x else "muted"),
                         f'{x["generated"]} / {len(x["accepted"])} / {len(x["quarantined"])}' if x else "—"))
        audit_view += (f'<h3>Update after {blabel(b)} · usable from {blabel(u["usable_from"])}</h3>'
                       + table(["Case", "Route", "Generated / accepted / quarantined"], rows)
                       + "".join(f'<h4>{e(x["source_case_id"])}</h4>{anchor_rows(x["source_case_id"])}' for x in u["entries"]))
    audit_view += "</section>"

    # Controls and harm
    harm_rows = []
    flagged = [c for c, p in paired.items() if p["role"] != "control" and p["static_best_expected_rank"] and p["self_improving_best_expected_rank"]
               and p["self_improving_best_expected_rank"] > p["static_best_expected_rank"]]
    for cid in S["harm"]["control_cases"] + flagged:
        p = paired[cid]
        harm_rows.append((f'<a href="#{cid}">{e(cid)}</a>', e(p["role"]), f'{p["static_best_expected_rank"]} → {p["self_improving_best_expected_rank"]}',
                          e(p["evidence_hit_change"]), ", ".join(code(x) for x in p["memory_used"]) or "none"))
    harm = (f'<section class="view" id="harm"><h2>Controls and harm</h2><p>Harm means {e(S["harm"]["definition"])}. Harmed controls: '
            f'{len(S["harm"]["harmed_control_cases"])} of {len(S["harm"]["control_cases"])}. Batch 2+3 losses: {len(S["harm"]["any_losses"])}.</p>'
            + table(["Case", "Role", "Rank static → memory", "Hit@2", "Anchors used"], harm_rows)
            + '<p class="muted">Linked cases whose expected rank moved down with memory are listed after the controls.</p></section>')

    order = M["run_order"]
    nav_cases = "".join(
        f'<a href="#{cid}">{e(cid)}' + (f' <span class="dot {paired[cid]["evidence_hit_change"]}"></span>' if cid in paired else "") + "</a>"
        for cid in order)
    views = overview + walk + audit_view + harm + "".join(b1_view(c) for c in order if entries[c]["batch_id"] == "batch_1") \
        + "".join(b2_view(c) for c in order if entries[c]["batch_id"] != "batch_1")
    return PAGE.format(css=CSS, nav=nav_cases, views=views, bench=e(M["benchmark_id"]), started=e(R["started_at"]))


CSS = """
:root{--ink:#1d2433;--muted:#5b6475;--line:#d9dde5;--soft:#f4f6f9;--mem:#2f6fdb;--ok:#1f8a4c;--bad:#c2410c}
html{scroll-padding-top:0}*{box-sizing:border-box}body{margin:0;font:14px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink)}
header{background:#fff;border-bottom:1px solid var(--line);padding:10px 18px;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
header h1{font-size:16px;margin:0}.stamp{background:#e8f0fe;color:#1f56b3;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:600}
header nav a{margin-right:12px;color:var(--ink);text-decoration:none;font-weight:600}
.wrap{display:grid;grid-template-columns:190px 1fr;min-height:calc(100vh - 50px)}
aside{border-right:1px solid var(--line);padding:12px;font-size:12.5px;background:var(--soft)}
aside a{display:block;padding:3px 6px;border-radius:4px;color:var(--ink);text-decoration:none}aside a:hover{background:#e6e9ef}
aside h4{margin:10px 0 4px;color:var(--muted);font-size:11px;text-transform:uppercase}
main{padding:18px 26px;max-width:1150px}
.view{display:none}.view:target{display:block}
h2{font-size:19px;margin:0 0 8px}h3{font-size:14.5px;margin:18px 0 6px}h4{margin:0 0 6px}
.muted{color:var(--muted)}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:12px 0}.kpis div{background:var(--soft);border-radius:8px;padding:10px;color:var(--muted);font-size:12.5px}
.kpis b{display:block;font-size:21px;color:var(--ink)}
table{border-collapse:collapse;width:100%;margin:6px 0 12px;font-size:13px}th,td{border-bottom:1px solid var(--line);padding:5px 8px;text-align:left;vertical-align:top}th{background:var(--soft)}
table.small{font-size:12px}
code{font:11.5px ui-monospace,Menlo,monospace;background:var(--soft);padding:1px 4px;border-radius:4px}
.badge{display:inline-block;border-radius:999px;padding:0 8px;font-size:11.5px;font-weight:600;border:1px solid currentColor}
.badge.ok{color:var(--ok)}.badge.bad{color:var(--bad)}.badge.mem{color:var(--mem)}.badge.muted{color:var(--muted)}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}.cmp>div{border:1px solid var(--line);border-radius:8px;padding:0 12px 10px}
.turn{border-left:3px solid var(--line);padding:2px 10px;margin:6px 0}.turn.customer{border-color:var(--mem)}.turn b{font-size:11px;text-transform:uppercase;color:var(--muted)}.turn p{margin:2px 0}
.ref{background:var(--soft);border-radius:8px;padding:10px 12px}.ref ul{padding-left:18px;margin:4px 0}
ol.ret{list-style:none;padding:0;margin:0}ol.ret li{margin:6px 0}.rank{font-weight:700}
details.psg{margin:3px 0 0 0}details.psg summary{cursor:pointer}details.psg pre{white-space:pre-wrap;font:12px/1.45 inherit;background:var(--soft);padding:8px;border-radius:6px;max-height:220px;overflow:auto}
.dx{margin-top:8px}.dx p{margin:3px 0}
.warn{border-left:4px solid var(--bad);background:#fff4ed;padding:8px 12px;border-radius:4px;margin:8px 0}
.steps li{margin-bottom:10px}.steps a{color:var(--mem);text-decoration:none}.steps p{margin:2px 0}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#c4cad5;margin-left:4px}.dot.gain{background:var(--ok)}.dot.loss{background:var(--bad)}
"""

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Back-office demo: Self-Improving Diagnostic RAG</title><style>{css}</style></head>
<body>
<header><h1>Back-office demo · Self-Improving Diagnostic RAG</h1>
<span class="stamp">Measured data · frozen run {bench} · {started}</span>
<nav><a href="#overview">Overview</a><a href="#walkthrough">Walkthrough</a><a href="#audit">Memory audit</a><a href="#harm">Controls &amp; harm</a></nav></header>
<div class="wrap"><aside><h4>Cases in run order</h4>{nav}<p class="muted" style="margin-top:10px">Green dot: Hit@2 gain with memory.</p></aside>
<main>{views}</main></div>
<script>if(!location.hash)location.replace('#overview');for(const ev of ['hashchange','load'])window.addEventListener(ev,()=>setTimeout(()=>scrollTo(0,0),0));</script>
</body></html>
"""


def build(out=OUT, root=ROOT):
    out.write_text(render(load(root)), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(f"wrote {build().relative_to(ROOT)}")
