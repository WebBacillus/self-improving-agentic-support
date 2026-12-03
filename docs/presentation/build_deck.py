"""Build the visual-first HTML slide deck from the measured v3 artifacts.

    python3 docs/presentation/build_deck.py

Writes docs/presentation/deck.html: a single self-contained file (inline CSS, SVG
and the demo screenshot as a data URI), 1280x720 slides, keyboard navigation and a
print stylesheet with one slide per page. Every number is read from
artifacts/paired-run-v4, data/benchmark-v4 and artifacts/v3-calibration.json.

Each slide is one function below, marked "SLIDE n". Edit the text there and rebuild.
"""

import base64
import html
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "deck.html"
# Demo screenshot cropped below the page header.
SHOT = ROOT / "docs/presentation/assets/demo-B2-NEWNET-02.png"
DIAGRAM = ROOT / "docs/presentation/assets/high-level-diagram.png"

GREY, BLUE, GREEN, ORANGE, INK, MUTED, SOFT, LINE = "#8a94a6", "#2f6fdb", "#1f8a4c", "#d9480f", "#1d2433", "#5b6475", "#f2f4f8", "#d9dde5"


# The ten required topics, as numbered in docs/proposal/README.md.
TOPICS = {
    1: "Project Title and Selected Topic",
    2: "Background and Problem Significance",
    3: "Project Objectives and Research Questions",
    4: "Scope, Target Users, and Stakeholders",
    5: "Related Work and Literature Review",
    6: "AI Application Approach and System Development Framework",
    7: "Required Data and Data Sources",
    8: "Key Performance Indicators and Success Metrics",
    9: "Ethics, Privacy, Security, and Responsible AI",
    10: "Work Plan, Expected Outcomes, and References",
}


def K(topic, part=""):
    """Kicker naming the guideline topic a slide covers."""
    return f"{topic} · {TOPICS[topic]}" + (f" · {part}" if part else "")


def load(root=ROOT):
    run_dir, bench = root / "artifacts/paired-run-v4", root / "data/benchmark-v4"
    manifest = json.loads((bench / "manifest.json").read_text())
    return {
        "summary": json.loads((run_dir / "summary.json").read_text()),
        "run": json.loads((run_dir / "run.json").read_text()),
        "memory": {a["anchor_id"]: a for a in json.loads((run_dir / "memory.json").read_text())["anchors"]},
        "manifest": manifest,
        "calibration": json.loads((root / "artifacts/v3-calibration.json").read_text()),
        "kb": {r["passage_id"]: r for r in json.loads((bench / "kb.json").read_text())},
        "cases": {e["case_id"]: json.loads((bench / e["case_file"]).read_text()) for e in manifest["cases"]},
        "refs": {e["case_id"]: json.loads((bench / e["reference_file"]).read_text()) for e in manifest["cases"]},
    }


def e(text):
    return html.escape(str(text))


def faq_title(d, pid):
    return d["kb"][pid]["text"].split("\n", 1)[0].removeprefix("Question: ").strip()


def wrap(text, width):
    """Split text into lines of at most `width` characters for SVG <text>."""
    lines, line = [], ""
    for word in str(text).split():
        if line and len(line) + 1 + len(word) > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return lines + ([line] if line else [])


def tspans(x, y, lines, size, lh=1.35, **attrs):
    extra = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in attrs.items())
    body = "".join(f'<tspan x="{x}" dy="{0 if i == 0 else size * lh:.1f}">{e(l)}</tspan>' for i, l in enumerate(lines))
    return f'<text x="{x}" y="{y}" font-size="{size}" {extra}>{body}</text>'


def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%" role="img">{body}</svg>'


ARROW = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5b6475"/></marker></defs>'


def slide(n, title, body, kicker="", notes=""):
    body = body.replace('id="ah"', f'id="ah{n}"').replace("url(#ah)", f"url(#ah{n})")
    return (f"\n<!-- ===================== SLIDE {n}: {e(title)} ===================== -->\n"
            f'<section class="slide" id="s{n}" data-title="{e(title)}">'
            f'{f"<div class=kicker>{e(kicker)}</div>" if kicker else ""}<h2>{title}</h2>{body}'
            f'<footer><span>Self-Improving Diagnostic RAG</span><span>{n}</span></footer></section>')


# ----------------------------------------------------------------- slides

def s_cover(d, n):
    # SLIDE 1: cover
    loop = svg(420, 420, ARROW + f"""
<circle cx="210" cy="210" r="150" fill="none" stroke="{LINE}" stroke-width="18"/>
<path d="M210 60 A150 150 0 1 1 72 270" fill="none" stroke="{BLUE}" stroke-width="18" stroke-linecap="round"/>
<circle cx="210" cy="60" r="34" fill="#fff" stroke="{INK}" stroke-width="3"/><text x="210" y="67" font-size="22" text-anchor="middle">B1</text>
<circle cx="360" cy="210" r="34" fill="#fff" stroke="{INK}" stroke-width="3"/><text x="360" y="217" font-size="18" text-anchor="middle">miss</text>
<circle cx="210" cy="360" r="34" fill="#fff" stroke="{INK}" stroke-width="3"/><text x="210" y="367" font-size="16" text-anchor="middle">anchor</text>
<circle cx="72" cy="270" r="34" fill="{BLUE}"/><text x="72" y="277" font-size="22" text-anchor="middle" fill="#fff">B2</text>""")
    body = f"""<div class="cover"><div><p class="lead">Can a support RAG learn to find the evidence it missed?</p>
<p class="muted">Final project · offline experiment on {len(d["manifest"]["cases"])} synthetic smart-camera support cases</p></div>
<div class="art cover-art">{loop}</div></div>"""
    return slide(n, "Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG", body, K(1)).replace('<h2>', '<h2 class="title">', 1)


def s_problem(d, n):
    # SLIDE 2: the problem
    p = next(x for x in d["summary"]["batch_2_paired"] if x["case_id"] == "B2-NEWNET-02")
    quote = d["cases"]["B2-NEWNET-02"]["turns"][2]["content"].split(". ")[0] + "."
    pid = p["expected_evidence_ids"][0]
    art = svg(1100, 400, ARROW + f"""
<rect x="20" y="60" width="430" height="200" rx="26" fill="{SOFT}"/>
<path d="M70 260 L60 300 L120 260 z" fill="{SOFT}"/>
<text x="50" y="100" font-size="17" fill="{MUTED}" font-weight="600">CUSTOMER</text>
{tspans(50, 140, wrap(quote, 34), 24, fill=INK)}
<rect x="650" y="60" width="430" height="200" rx="14" fill="#fff" stroke="{LINE}" stroke-width="2"/>
<rect x="650" y="60" width="430" height="44" rx="14" fill="{INK}"/><text x="672" y="89" font-size="17" fill="#fff" font-weight="600">OFFICIAL FAQ · {e(pid)}</text>
{tspans(672, 145, wrap(faq_title(d, pid), 32), 24, fill=INK)}
<line x1="460" y1="160" x2="640" y2="160" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="10 10"/>
<circle cx="550" cy="160" r="30" fill="#fff" stroke="{ORANGE}" stroke-width="4"/>
<text x="550" y="171" font-size="30" text-anchor="middle" fill="{ORANGE}" font-weight="700">×</text>
<text x="865" y="320" font-size="54" text-anchor="middle" fill="{ORANGE}" font-weight="800">rank {p["static_best_expected_rank"]}</text>
<text x="865" y="356" font-size="20" text-anchor="middle" fill="{MUTED}">of {len(d["kb"])} passages · only the top 2 reach the model</text>""")
    note = ('<p class="sub">Why cameras: security and access controls were the largest revenue-generating smart-home segment '
            'in Thailand in 2024 (Grand View Research, 2026)</p>')
    return slide(n, "Customers and FAQs use different words", f'<div class="art">{art}</div>{note}', K(2))


def s_idea(d, n):
    # SLIDE 3: query anchors
    a = d["memory"]["MEM-B1-NEWNET-01-03"]
    pid = a["evidence_id"]
    art = svg(1150, 400, ARROW + f"""
<rect x="10" y="80" width="330" height="230" rx="18" fill="{SOFT}"/>
<text x="34" y="118" font-size="17" fill="{MUTED}" font-weight="600">1 · EARLIER CASE MISSED</text>
{tspans(34, 160, wrap("“" + d["cases"]["B1-NEWNET-01"]["turns"][2]["content"].split(". ")[0] + ".”", 26), 21, fill=INK)}
<line x1="350" y1="195" x2="405" y2="195" stroke="#5b6475" stroke-width="3" marker-end="url(#ah)"/>
<rect x="410" y="50" width="340" height="290" rx="18" fill="#fff" stroke="{BLUE}" stroke-width="4"/>
<text x="434" y="90" font-size="17" fill="{BLUE}" font-weight="700">2 · QUERY ANCHOR (validated)</text>
{tspans(434, 132, wrap("“" + a["query_variation"] + "”", 27), 21, fill=INK)}
<text x="434" y="318" font-size="15" fill="{MUTED}">{e(a["anchor_id"])}</text>
<line x1="760" y1="195" x2="815" y2="195" stroke="#5b6475" stroke-width="3" marker-end="url(#ah)"/>
<rect x="820" y="80" width="320" height="230" rx="14" fill="#fff" stroke="{LINE}" stroke-width="2"/>
<rect x="820" y="80" width="320" height="42" rx="14" fill="{INK}"/><text x="840" y="108" font-size="16" fill="#fff" font-weight="600">3 · OFFICIAL FAQ {e(pid)}</text>
{tspans(840, 160, wrap(faq_title(d, pid), 26), 21, fill=INK)}
<text x="575" y="385" font-size="20" text-anchor="middle" fill="{MUTED}">The anchor is only a pointer. The model still reads the official text.</text>""")
    return slide(n, "Idea: turn each miss into a search pointer", f'<div class="art">{art}</div>', K(6, "approach"))


def s_diagram(d, n):
    data = base64.b64encode(DIAGRAM.read_bytes()).decode()
    body = f'<div class="shot diagram"><img alt="High-level architecture diagram" src="data:image/png;base64,{data}"></div>'
    return slide(n, "High-level architecture", body, K(6, "high-level diagram"))


def s_loop(d, n):
    # SLIDE 4: feedback loop
    thr = d["run"]["config"]["memory"]["match_threshold"]
    boxes = [(30, 40, "Batch 1 case", ""), (290, 40, "Retrieve top 2", f'{len(d["kb"])} FAQs'), (550, 40, "Diagnose", "label + citations"),
             (810, 40, "Evaluate", "vs. technician reference"), (810, 230, "Router", "all evidence missed?"),
             (550, 230, "Writer", "3 anchors / passage"), (290, 230, "Validator", "ID · exact span · duplicates"), (30, 230, "Memory", "accepted anchors")]
    parts = [ARROW]
    for x, y, t, s in boxes:
        fill = BLUE if t == "Memory" else "#fff"
        col = "#fff" if t == "Memory" else INK
        parts.append(f'<rect x="{x}" y="{y}" width="230" height="110" rx="16" fill="{fill}" stroke="{INK if fill == "#fff" else BLUE}" stroke-width="2.5"/>'
                     f'<text x="{x+115}" y="{y+52}" font-size="26" font-weight="700" text-anchor="middle" fill="{col}">{e(t)}</text>'
                     f'<text x="{x+115}" y="{y+84}" font-size="18" text-anchor="middle" fill="{"#dbe7ff" if fill != "#fff" else MUTED}">{e(s)}</text>')
    for x1, y1, x2, y2 in [(260, 95, 288, 95), (520, 95, 548, 95), (780, 95, 808, 95), (925, 150, 925, 228), (810, 285, 782, 285), (550, 285, 522, 285), (290, 285, 262, 285)]:
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#5b6475" stroke-width="3" marker-end="url(#ah)"/>')
    parts.append(f'<text x="940" y="198" font-size="18" fill="{MUTED}">yes</text>')
    parts.append(f'<rect x="30" y="400" width="1010" height="70" rx="16" fill="{SOFT}"/>'
                 f'<text x="535" y="444" font-size="22" text-anchor="middle" fill="{INK}">Batches 2–3 · same transcript, both conditions · anchor match ≥ {thr} lifts its official FAQ</text>')
    parts.append('<line x1="145" y1="340" x2="145" y2="398" stroke="#5b6475" stroke-width="3" marker-end="url(#ah)"/>')
    return slide(n, "An automatic update after each batch", f'<div class="art">{svg(1070, 480, "".join(parts))}</div>', K(6, "system"))


def s_design(d, n):
    # SLIDE: experiment design (three batches)
    M = d["manifest"]
    by_batch = {b: [x for x in M["cases"] if x["batch_id"] == b] for b in d["run"]["batches"]}
    w, gap, parts = 112, 10, [ARROW]
    for row, b in enumerate(d["run"]["batches"]):
        y = 40 + row * 150
        parts.append(f'<text x="0" y="{y - 10}" font-size="20" fill="{MUTED}" font-weight="600">BATCH {b.split("_")[1]} · {len(by_batch[b])} cases</text>')
        for i, x in enumerate(by_batch[b]):
            ctrl = x["role"] == "control"
            name = x["case_id"].split("-")[-2] if ctrl else x["case_id"].split("-")[1]
            xx = i * (w + gap) + (30 if ctrl else 0)
            stroke = ORANGE if ctrl else (LINE if row == 0 else BLUE)
            dash = ' stroke-dasharray="7 6"' if ctrl else ""
            parts.append(f'<rect x="{xx}" y="{y}" width="{w}" height="64" rx="12" fill="{SOFT if row == 0 else "#fff"}" stroke="{stroke}" stroke-width="3"{dash}/>'
                         f'<text x="{xx + w/2}" y="{y + 40}" font-size="{16 if ctrl else 19}" text-anchor="middle" font-weight="600">{e(name)}</text>')
            if row and not ctrl:
                parts.append(f'<line x1="{xx + w/2}" y1="{y - 82}" x2="{xx + w/2}" y2="{y - 30}" stroke="{BLUE}" stroke-width="2" marker-end="url(#ah)" opacity="0.5"/>')
    parts.append(f'<text x="0" y="470" font-size="19" fill="{BLUE}" font-weight="600">blue: linked cases, new wording of each pattern</text>'
                 f'<text x="560" y="470" font-size="19" fill="{ORANGE}" font-weight="600">dashed orange: controls, nearby problems with no source</text>')
    art = svg(12 * (w + gap) + 40, 480, "".join(parts))
    chips = "".join(f"<span>{e(t)}</span>" for t in (f'{len(d["kb"])} official FAQs, {len(d["manifest"]["approved_passage_ids"])} approved as evidence',
                                                     f'{len(d["manifest"]["cases"])} synthetic cases, technician-verified', "frozen before any run", "same model · top 2"))
    return slide(n, "Same cases, two systems, three batches", f'<div class="art">{art}</div><div class="chips">{chips}</div>', K(6, "experiment design") + " · 7 · data")


def s_data(d, n):
    # SLIDE 6: data and guardrails
    M = d["manifest"]
    tiles = [(len(d["kb"]), "official Tuya FAQ passages"), (len(M["approved_passage_ids"]), "approved rows used as evidence"),
             (len(M["cases"]), "synthetic cases, technician-verified"), ("0", "cases shown to a model before freeze")]
    body = '<div class="tiles">' + "".join(f"<div><b>{e(v)}</b><span>{e(t)}</span></div>" for v, t in tiles) + "</div>"
    cal = d["calibration"]
    correct = sum(m >= cal["threshold"] for m in cal["match_scores"]) + sum(x < cal["threshold"] for x in cal["non_match_scores"])
    total = len(cal["match_scores"]) + len(cal["non_match_scores"])
    body += f'<p class="sub">Match threshold <b>{cal["threshold"]}</b>, calibrated on separate development pairs ({correct}/{total} correct) · benchmark hash-locked</p>'
    return slide(n, "Fixed knowledge, frozen answer key", body, K(7))


def s_sources(d, n):
    # APPENDIX: where every piece of data comes from
    M = d["manifest"]
    cal = d["calibration"]
    rows = [("Official Tuya FAQ", f'{len(d["kb"])} help-centre articles from support.tuya.com; each row keeps its article ID and URL', "knowledge base", BLUE),
            ("Answer key", f'{len(M["approved_passage_ids"])} technician-approved FAQ rows; gold label + expected FAQ + exact span per case', "evaluation", BLUE),
            ("Synthetic support chats", f'{len(M["cases"])} cases written for this study, modelled on a real retrieval miss; no real chat text', "test cases", ORANGE),
            ("Development pairs", f'{len(cal["match_scores"]) + len(cal["non_match_scores"])} separate synthetic pairs, used only to set the match threshold', "calibration", GREY),
            ("Generated memories", "anchors written by the model from already-scored cases, checked against the exact FAQ span", "system output", GREEN),
            ("Market context", "Grand View Research (2026): smart-home security segment, Thailand", "motivation only", GREY)]
    parts = []
    for i, (t, sub, tag, c) in enumerate(rows):
        y = 4 + i * 76
        parts.append(f'<rect x="0" y="{y}" width="1160" height="66" rx="12" fill="{SOFT}"/><rect x="0" y="{y}" width="8" height="66" rx="4" fill="{c}"/>'
                     f'<text x="28" y="{y+42}" font-size="23" font-weight="700">{e(t)}</text>'
                     + tspans(330, y + (41 if len(wrap(sub, 70)) == 1 else 29), wrap(sub, 70), 17, fill=MUTED) +
                     f'<text x="1140" y="{y+41}" font-size="17" font-weight="600" text-anchor="end" fill="{c}">{e(tag)}</text>')
    body = f'<div class="art">{svg(1160, 462, "".join(parts))}</div><p class="sub">No customer names, images, video feeds or real chat logs are used</p>'
    return slide(n, "Where the data comes from", body, K(7))


def s_metrics(d, n):
    # SLIDE: what we measure
    items = [("Hit@2", "right FAQ reaches the model", "primary", BLUE), ("Hit@5", "right FAQ in top 5", "", GREY),
             ("Rank · MRR", "position of the right FAQ among all", "", GREY),
             ("Harm", "any control case gets worse", "", ORANGE)]
    body = f'<div class="metrics" style="grid-template-columns:repeat({len(items)},1fr)">' + "".join(
        f'<div style="border-color:{c}"><b style="color:{c}">{e(t)}</b><span>{e(s)}</span>{f"<em>{e(tag)}</em>" if tag else ""}</div>'
        for t, s, tag, c in items) + "</div>"
    body += '<p class="sub">Fixed in the benchmark manifest before the run</p>'
    return slide(n, "What counts as success", body, K(8))


def batch_bars(d, width=1000, height=420):
    S = d["summary"]
    groups = [(f"Batch {b.split('_')[1]} Hit@2", S["by_role"][b]["linked"], "evidence_hit_rate") for b in d["run"]["batches"][1:]]
    groups += [(f"Batch {b.split('_')[1]} Hit@5", S["by_role"][b]["linked"], "hit_at_5") for b in d["run"]["batches"][1:]]
    base, unit, bw = 360, 40, 86
    parts = []
    for i in range(0, 9, 2):
        y = base - i * unit
        parts.append(f'<line x1="60" y1="{y}" x2="{width}" y2="{y}" stroke="#e6e9ef"/><text x="48" y="{y+6}" font-size="18" text-anchor="end" fill="{MUTED}">{i}</text>')
    for j, (label, block, key) in enumerate(groups):
        x0 = 100 + j * (width - 100) / len(groups)
        for k, (cond, col) in enumerate((("static", GREY), ("self_improving", BLUE))):
            v = int(block[cond][key].split("/")[0])
            x = x0 + k * (bw + 8)
            parts.append(f'<rect x="{x}" y="{base - v*unit}" width="{bw}" height="{v*unit}" rx="6" fill="{col}"/>'
                         f'<text x="{x+bw/2}" y="{base - v*unit - 10}" font-size="24" font-weight="700" text-anchor="middle">{v}/8</text>')
        parts.append(f'<text x="{x0 + bw + 4}" y="{base + 40}" font-size="21" text-anchor="middle" font-weight="600">{e(label)}</text>')
    return svg(width + 20, height, "".join(parts))


LEGEND = f'<div class="legend"><span><i style="background:{GREY}"></i>Static RAG</span><span><i style="background:{BLUE}"></i>Self-Improving RAG</span></div>'


def s_hits(d, n):
    # SLIDE: evidence hits by batch
    L = d["summary"]["later_linked"]
    gains = [p["case_id"] for b in d["summary"]["paired"] for p in d["summary"]["paired"][b] if p["evidence_hit_change"] == "gain"]
    head = f'Evidence found: {L["static"]["evidence_hit_rate"]} → {L["self_improving"]["evidence_hit_rate"]}'
    body = f'{LEGEND}<div class="art">{batch_bars(d)}</div>' \
           f'<p class="sub">Hit@2 = the right FAQ is among the 2 passages the model reads (primary) · linked Batch 2 and 3 cases · {len(gains)} gains · {len(d["summary"]["harm"]["any_losses"])} losses</p>'
    return slide(n, head, body, K(8, "result 1"))


def s_ranks(d, n):
    # SLIDE: rank shift for all linked later cases
    L = d["summary"]["later_linked"]
    rows = [p for b in d["summary"]["paired"] for p in d["summary"]["paired"][b] if p["role"] == "linked"]
    left, right, top, step, maxr = 200, 1060, 40, 25, 50

    def x(r):
        return left + (right - left) * math.log(min(r, maxr)) / math.log(maxr)

    parts = []
    for r in (1, 2, 5, 10, 20, 50):
        parts.append(f'<line x1="{x(r):.0f}" y1="{top-10}" x2="{x(r):.0f}" y2="{top + step*len(rows)}" stroke="#e6e9ef"/>'
                     f'<text x="{x(r):.0f}" y="{top-16}" font-size="16" text-anchor="middle" fill="{MUTED}">{r}{"+" if r == 50 else ""}</text>')
    parts.append(f'<rect x="{left-6}" y="{top-10}" width="{x(2.5)-left+6:.0f}" height="{step*len(rows)+10}" fill="{BLUE}" opacity="0.07"/>')
    for i, p in enumerate(rows):
        y = top + i * step + 10
        a, b = p["static_best_expected_rank"], p["self_improving_best_expected_rank"]
        col = GREEN if b < a else (ORANGE if b > a else LINE)
        label = p["case_id"].split("-")[0] + " " + p["case_id"].split("-")[1]
        parts.append(f'<text x="{left-16}" y="{y+5}" font-size="15" text-anchor="end">{e(label)}</text>'
                     f'<line x1="{x(a):.0f}" y1="{y}" x2="{x(b):.0f}" y2="{y}" stroke="{col}" stroke-width="4"/>'
                     f'<circle cx="{x(a):.0f}" cy="{y}" r="7" fill="{GREY}"/><circle cx="{x(b):.0f}" cy="{y}" r="7" fill="{BLUE}"/>')
        if a != b:
            parts.append(f'<text x="{max(x(a), x(b)) + 14:.0f}" y="{y+5}" font-size="14" fill="{MUTED}">{a} → {b}</text>')
    art = svg(1160, top + step * len(rows) + 16, "".join(parts))
    body = f'{LEGEND}<div class="art">{art}</div><p class="sub">MRR {L["static"]["mean_reciprocal_rank"]:.3f} → {L["self_improving"]["mean_reciprocal_rank"]:.3f} · shaded = reaches the model · log scale</p>'
    return slide(n, "Memory pulls the right FAQ up", body, K(8, "result 2"))


def s_audit(d, n):
    # SLIDE: cumulative memory audit
    U = d["run"]["memory_updates"]
    recs = {(r["case_id"], r["condition"]): r for r in d["run"]["records"]}
    parts = []
    for i, (b, u) in enumerate(U.items()):
        x0 = 20 + i * 590
        trig = [c for c, r in u["routes"].items() if r == "retrieval_miss_trigger"]
        stages = [(len(u["routes"]), f'Batch {b.split("_")[1]} cases', GREY), (len(trig), "evidence misses", BLUE),
                  (u["generated_candidates"], "candidates", BLUE), (u["accepted_anchors"], "accepted", GREEN)]
        maxv = max(s[0] for s in stages)
        parts.append(f'<text x="{x0 + 260}" y="26" font-size="22" text-anchor="middle" font-weight="700">After Batch {b.split("_")[1]} → usable from Batch {u["usable_from"].split("_")[1]}</text>')
        for j, (v, t, c) in enumerate(stages):
            w = 200 + 320 * v / maxv
            parts.append(f'<rect x="{x0 + (520 - w) / 2:.0f}" y="{50 + j*76}" width="{w:.0f}" height="60" rx="10" fill="{c}" opacity="{0.25 if c == GREY else 0.9}"/>'
                         f'<text x="{x0 + 260}" y="{88 + j*76}" font-size="24" text-anchor="middle" fill="{"#fff" if c != GREY else INK}" font-weight="700">{v} {e(t)}</text>')
        parts.append(f'<text x="{x0 + 260}" y="380" font-size="18" text-anchor="middle" fill="{MUTED}">quarantined: {u["quarantined_candidates"]}</text>')
    total = list(U.values())[-1]["cumulative_anchors"]
    return slide(n, f"The loop ran twice and memory grew to {total} anchors", f'<div class="art">{svg(1200, 410, "".join(parts))}</div>', K(8, "memory audit"))


def s_harm(d, n):
    # SLIDE: harm check across all controls
    S = d["summary"]
    paired = {p["case_id"]: p for b in S["paired"] for p in S["paired"][b]}
    ctrls = S["harm"]["control_cases"]
    parts = []
    for i, c in enumerate(ctrls):
        p = paired[c]
        a, b = p["static_best_expected_rank"], p["self_improving_best_expected_rank"]
        harmed = c in S["harm"]["harmed_control_cases"]
        moved = b > a
        col = ORANGE if (harmed or moved) else GREEN
        x = 10 + i * 192
        parts.append(f'<rect x="{x}" y="30" width="176" height="210" rx="16" fill="{"#fff4ed" if moved else "#fff"}" stroke="{col}" stroke-width="3"/>'
                     f'<text x="{x+88}" y="72" font-size="18" text-anchor="middle" font-weight="700">{e(c.split("-")[2])}</text>'
                     f'<text x="{x+88}" y="96" font-size="14" text-anchor="middle" fill="{MUTED}">Batch {p["batch_id"].split("_")[1]}</text>'
                     f'<text x="{x+88}" y="148" font-size="32" text-anchor="middle" fill="{col}" font-weight="800">{a} → {b}</text>'
                     f'<text x="{x+88}" y="178" font-size="15" text-anchor="middle" fill="{MUTED}">rank</text>'
                     f'<text x="{x+88}" y="218" font-size="16" text-anchor="middle" fill="{col}">{"Hit@2 same" if moved else "✓ unchanged"}</text>')
    head = f'Controls: {len(S["harm"]["harmed_control_cases"])} of {len(ctrls)} harmed'
    return slide(n, head, f'<div class="art">{svg(1170, 260, "".join(parts))}</div><p class="sub">HUAWEI: a Samsung anchor pushed the expected FAQ from rank 4 to 5; Hit@2 unchanged, so not harm by the pre-registered rule</p>', K(9, "harm check"))


def s_demo(d, n):
    # SLIDE 13: offline demo
    data = base64.b64encode(SHOT.read_bytes()).decode()
    body = f'<div class="shot"><img alt="Back-office demo, B2-NEWNET-02" src="data:image/png;base64,{data}"></div>'
    return slide(n, "Offline back-office view", body + '<p class="sub">Every case, anchor, decision and passage source, from the saved run</p>', K(10, "offline demo"))


def s_limits(d, n):
    # SLIDE: limitations
    cal = d["calibration"]
    total = len(cal["match_scores"]) + len(cal["non_match_scores"])
    correct = sum(m >= cal["threshold"] for m in cal["match_scores"]) + sum(x < cal["threshold"] for x in cal["non_match_scores"])
    L = d["summary"]["later_linked"]
    items = [(str(L["static"]["cases"]), f'{L["static"]["cases"]} linked cases: case-level, not statistical'), ("✎", "synthetic cases, verified by the researcher"),
             ("≈", f"threshold overlaps on dev data ({correct}/{total})"), ("⤳", "anchors can cross patterns; writer output varies by run"),
             ("1", "one model, one KB, one configuration")]
    body = '<div class="limits">' + "".join(f"<div><b>{e(i)}</b><span>{e(t)}</span></div>" for i, t in items) + "</div>"
    return slide(n, "What this does not show", body, K(9, "limitations"))


def s_takeaways(d, n):
    # SLIDE: takeaways
    L = d["summary"]["later_linked"]
    U = d["run"]["memory_updates"]
    total = list(U.values())[-1]["cumulative_anchors"]
    misses = sum(u["eligible_retrieval_misses"] for u in U.values())
    items = [("Works", f'{total} validated anchors from {misses} misses over two updates, no human in the loop'),
             ("Helps retrieval", f'Evidence Hit Rate {L["static"]["evidence_hit_rate"]} → {L["self_improving"]["evidence_hit_rate"]}, no harmed controls'),
             ("Next", "more cases · real support data · guard against cross-pattern anchors")]
    body = '<div class="take">' + "".join(f"<div><b>{e(t)}</b><span>{e(s)}</span></div>" for t, s in items) + "</div>"
    body += f'<p class="sub">Limits: {L["static"]["cases"]} linked cases, synthetic data, one model and KB · details in the appendix</p>'
    return slide(n, "Takeaways", body, K(10, "expected outcome"))


def s_agenda(d, n):
    # SLIDE: agenda mapping the ten guideline topics to slides
    where = topic_map()
    cells = []
    for t, name in TOPICS.items():
        main = [k for k, a in where[t] if not a]
        appx = [k for k, a in where[t] if a]
        where_txt = []
        if main:
            where_txt.append(("slide " if len(main) == 1 else "slides ") + ", ".join(str(k) for k in main))
        if appx:
            where_txt.append("appendix " + ", ".join(f"A{APPX[k]}" for k in appx))
        cells.append(f'<div><b>{t}</b><span>{e(name)}</span><em>{e(" · ".join(where_txt))}</em></div>')
    return slide(n, "Agenda: the ten required topics", f'<div class="agenda">{"".join(cells)}</div>', "Agenda")


def s_questions(d, n):
    # SLIDE: research questions and objectives
    L = d["summary"]["batch_2_by_role"]["linked"]
    A = d["run"]["memory_audit"]
    art = svg(1120, 380, ARROW + f"""
<rect x="10" y="20" width="520" height="330" rx="22" fill="{SOFT}"/>
<text x="40" y="80" font-size="30" font-weight="800" fill="{BLUE}">RQ1 · Can it learn?</text>
{tspans(40, 130, wrap("Can an automatic loop turn verified evidence misses into validated retrieval memory?", 34), 24, fill=INK)}
<text x="40" y="320" font-size="22" fill="{MUTED}">measured by the memory audit · slide {SLIDE_NO["s_audit"]}</text>
<rect x="590" y="20" width="520" height="330" rx="22" fill="{SOFT}"/>
<text x="620" y="80" font-size="30" font-weight="800" fill="{BLUE}">RQ2 · Does it help?</text>
{tspans(620, 130, wrap("On unseen later-batch cases, does that memory help the expected official evidence reach the model, without harming unrelated cases?", 34), 24, fill=INK)}
<text x="620" y="320" font-size="22" fill="{MUTED}">measured by Hit@2, rank and harm · slides {SLIDE_NO["s_hits"]}–{SLIDE_NO["s_harm"]}</text>""")
    return slide(n, "Two research questions", f'<div class="art">{art}</div><p class="sub">Objective: build the loop, compare its retrieval with Static RAG on the same frozen cases, and show every decision offline</p>', K(3))


def s_divider(d, n):
    # SLIDE: appendix divider
    rows = "".join(f'<li><b>A{i}</b> {e(title)} <span>· topic {t}</span></li>' for i, (t, title) in enumerate(APPENDIX_TITLES, 1))
    return slide(n, "Appendix", f'<ul class="appx">{rows}</ul>', "Supporting detail for the required topics")


def s_a_scope(d, n):
    # APPENDIX: scope
    inside = ["offline experiment", f'{len(d["manifest"]["cases"])} synthetic cases', f'{len(d["kb"])} fixed official FAQs', "retrieval memory only", "automatic update, no per-item approval", "offline back-office demo"]
    outside = ["live customers or traffic", "fine-tuning or prompt tuning", "production deployment", "new KB documents during the run", "corrective memory, RAGAS", "account or device actions"]
    col = lambda items, c: "".join(f'<span style="border-color:{c}">{e(i)}</span>' for i in items)
    body = (f'<div class="scope"><div><h3 style="color:{GREEN}">In scope</h3><div class="pill">{col(inside, GREEN)}</div></div>'
            f'<div><h3 style="color:{ORANGE}">Out of scope</h3><div class="pill">{col(outside, ORANGE)}</div></div></div>')
    return slide(n, "A1 · Scope", body, K(4, "scope"))


def s_a_users(d, n):
    # APPENDIX: users and stakeholders, seen from the application
    nodes = [(585, 10, "Customers", "faster, right first answer; fewer back-and-forth turns"),
             (185, 190, "Support agents", "close tickets, approve memories; no re-searching solved cases"),
             (985, 190, "Knowledge base owners", "gap detection shows which FAQs are missed or missing"),
             (585, 370, "Support operations", "shorter handling time, fewer escalations, no retraining")]
    parts = [ARROW]
    parts.append(f'<rect x="415" y="190" width="340" height="120" rx="16" fill="{BLUE}"/>'
                 f'<text x="585" y="240" font-size="25" font-weight="700" text-anchor="middle" fill="#fff">Self-improving</text>'
                 f'<text x="585" y="272" font-size="25" font-weight="700" text-anchor="middle" fill="#fff">support agent</text>')
    for x, y, t, sub in nodes:
        parts.append(f'<rect x="{x-170}" y="{y}" width="340" height="120" rx="16" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
                     f'<text x="{x}" y="{y+40}" font-size="25" font-weight="700" text-anchor="middle">{e(t)}</text>'
                     + tspans(x, y + 70, wrap(sub, 32), 17, text_anchor="middle", fill=MUTED))
    for x1, y1, x2, y2 in [(585, 188, 585, 134), (413, 250, 359, 250), (757, 250, 811, 250), (585, 312, 585, 366)]:
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#5b6475" stroke-width="3" marker-end="url(#ah)"/>')
    note = ('<p class="sub">Knowledge source: official Tuya FAQ · benefits are expected; we measured retrieval only</p>')
    return slide(n, "A2 · Target users and stakeholders", f'<div class="art">{svg(1170, 494, "".join(parts))}</div>{note}', K(4, "users and stakeholders"))


def s_a_related(d, n):
    # APPENDIX: related work
    streams = [("Retrieval + query expansion", "RAG (Lewis et al., 2020) · doc2query (Nogueira et al., 2019)", "corpus stays static"),
               ("Experience as language", "Reflexion (Shinn et al., 2023) · ExpeL (Zhao et al., 2024) · MemoryBank (Zhong et al., 2023)", "not cross-case support diagnosis"),
               ("Reliable self-improvement", "Self-correction survey (Kamoi et al., 2024) · Self-RAG (Asai et al., 2024) · RAGAS (Es et al., 2024)", "needs dependable external feedback")]
    parts = [ARROW]
    for i, (t, refs, gap) in enumerate(streams):
        y = 6 + i * 148
        lines = wrap(refs, 72)
        parts.append(f'<rect x="10" y="{y}" width="740" height="136" rx="16" fill="{SOFT}"/>'
                     f'<text x="34" y="{y+38}" font-size="25" font-weight="700">{e(t)}</text>'
                     + tspans(34, y + 66, lines, 16, fill=MUTED)
                     + f'<text x="34" y="{y + 72 + 21 * len(lines)}" font-size="17" fill="{ORANGE}">gap: {e(gap)}</text>'
                     f'<line x1="756" y1="{y+68}" x2="806" y2="215" stroke="#5b6475" stroke-width="2.5" marker-end="url(#ah)"/>')
    parts.append(f'<rect x="812" y="120" width="340" height="190" rx="18" fill="{BLUE}"/>'
                 f'<text x="982" y="170" font-size="26" font-weight="800" text-anchor="middle" fill="#fff">This project</text>'
                 + tspans(982, 210, ["verified misses →", "evidence-linked anchors,", "validated automatically,", "tested on unseen cases"], 20, text_anchor="middle", fill="#dbe7ff"))
    return slide(n, "A3 · Related work and the gap", f'<div class="art">{svg(1160, 430, "".join(parts))}</div>', K(5))


def s_a_ethics(d, n):
    # APPENDIX: ethics, privacy, security
    items = [("🔒", "Privacy", "synthetic text, public docs; no names, images or feeds"), ("🔑", "Security", "API key outside the repo and artifacts"),
             ("🧊", "No leakage", "cases and answer key frozen and hash-locked"), ("🧪", "Validated memory", "exact-span checks; failures quarantined"),
             ("🛡", "Harm check", f'{len(d["summary"]["harm"]["control_cases"])} controls; reported, never rerun'), ("📏", "Honest scope", "results limited to these cases and settings")]
    body = '<div class="ethics">' + "".join(f"<div><i>{i}</i><b>{e(t)}</b><span>{e(s)}</span></div>" for i, t, s in items) + "</div>"
    return slide(n, "A4 · Ethics, privacy, security, responsible AI", body, K(9))


def s_a_timeline(d, n):
    # APPENDIX: work plan (the proposal's six-week plan, adapted to the final scope)
    weeks = [("W1", "Oct 3–10"), ("W2", "Oct 10–17"), ("W3", "Oct 17–24"), ("W4", "Oct 24–31"), ("W5", "Oct 31–Nov 7"), ("W6", "Nov 7–14")]
    rows = [("Protocol + official KB", [0], None), ("Synthetic cases + batch design", [0, 1], (1, "M1 frozen dataset")),
            ("Static RAG + scoring", [2], None), ("Retrieval-memory loop", [3], (3, "M2 working loop")),
            ("Frozen paired experiment", [4], (4, "M3 results + audit")), ("Analysis, report + demo", [4, 5], (5, "M4 report + demo"))]
    left, top, cw, rh = 330, 70, 140, 52
    parts = []
    for j, (w, dates) in enumerate(weeks):
        x = left + j * cw
        parts.append(f'<text x="{x + cw/2}" y="30" font-size="21" font-weight="700" text-anchor="middle">{w}</text>'
                     f'<text x="{x + cw/2}" y="54" font-size="15" text-anchor="middle" fill="{MUTED}">{e(dates)}</text>'
                     f'<line x1="{x}" y1="{top}" x2="{x}" y2="{top + rh * (len(rows) + 1)}" stroke="#eef0f4"/>')
    for i, (label, cols, milestone) in enumerate(rows):
        y = top + i * rh + 10
        parts.append(f'<text x="{left - 16}" y="{y + 24}" font-size="20" text-anchor="end">{e(label)}</text>')
        x0, x1 = left + cols[0] * cw + 8, left + (cols[-1] + 1) * cw - 8
        parts.append(f'<rect x="{x0}" y="{y + 4}" width="{x1 - x0}" height="30" rx="8" fill="{BLUE}"/>')
        if milestone:
            mx = left + (milestone[0] + 1) * cw - 8
            parts.append(f'<path d="M{mx} {y - 2} l12 21 l-12 21 l-12 -21 z" fill="{ORANGE}"/>')
    yr = top + len(rows) * rh + 10
    parts.append(f'<text x="{left - 16}" y="{yr + 24}" font-size="20" text-anchor="end" fill="{MUTED}">Reserve</text>')
    for j in range(len(weeks)):
        parts.append(f'<rect x="{left + j*cw + 8}" y="{yr + 10}" width="{cw - 16}" height="18" rx="6" fill="{LINE}"/>')
    legend = " · ".join(m[1] for _, _, m in rows if m)
    art = svg(1180, yr + 50, "".join(parts))
    return slide(n, "A5 · Planned work plan", f'<div class="art">{art}</div><p class="sub">Planned in the proposal · about 5 h per week · 27 h + 3 h reserve · USD 20 API cap · ◆ {e(legend)}</p>', K(10, "work plan"))


def s_a_outcomes(d, n):
    # APPENDIX: expected outcomes vs delivered
    A = d["run"]["memory_audit"]
    L = d["summary"]["batch_2_by_role"]["linked"]
    rows = [("Attributed KB + frozen cases", f'{len(d["kb"])} FAQs · {len(d["manifest"]["cases"])} cases · hash-locked'),
            ("Two RAG runs + automatic updates", f'{len(d["run"]["records"])} case runs · {list(d["run"]["memory_updates"].values())[-1]["cumulative_anchors"]} anchors accepted'),
            ("Case-level comparison + audit", f'Hit@2 {d["summary"]["later_linked"]["static"]["evidence_hit_rate"]} → {d["summary"]["later_linked"]["self_improving"]["evidence_hit_rate"]} · harm {len(d["summary"]["harm"]["harmed_control_cases"])}'),
            ("Presentation + offline demo", "this deck · back-office view · HTML/PDF report")]
    body = '<div class="outcomes">' + "".join(f'<div><i>✓</i><b>{e(a)}</b><span>Delivered · {e(b)}</span></div>' for a, b in rows) + "</div>"
    return slide(n, "A6 · Expected outcomes, delivered", body, K(10, "expected outcomes"))


def s_a_refs(d, n):
    # APPENDIX: references (APA 7th, from the proposal; URLs shortened to plain text)
    refs = ["Asai et al. (2024). Self-RAG. ICLR. openreview.net/forum?id=hSyW5go0v8",
            "Es et al. (2024). RAGAs: Automated evaluation of RAG. EACL Demos, 150–158. doi.org/10.18653/v1/2024.eacl-demo.16",
            "Grand View Research (2026). Thailand smart home market size & outlook, 2026–2033.",
            "Kamoi et al. (2024). When can LLMs actually correct their own mistakes? TACL 12, 1417–1440. doi.org/10.1162/tacl_a_00713",
            "Lewis et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. NeurIPS 33.",
            "Nogueira et al. (2019). Document expansion by query prediction. arXiv:1904.08375",
            "OpenAI (n.d.). API documentation. platform.openai.com/docs",
            "Shinn et al. (2023). Reflexion: Language agents with verbal reinforcement learning. NeurIPS 36.",
            "Tuya (n.d.). Help Center FAQ articles; each KB passage cites its own article. support.tuya.com/en/help",
            "Zhao et al. (2024). ExpeL: LLM agents are experiential learners. AAAI 38(17), 19632–19642.",
            "Zhong et al. (2023). MemoryBank: Enhancing LLMs with long-term memory. arXiv:2305.10250"]
    body = '<ol class="refs">' + "".join(f"<li>{e(r)}</li>" for r in refs) + "</ol>"
    return slide(n, "A7 · References", body, K(10, "references"))



# (slide function, guideline topics it covers, appendix?)
DECK = [
    (s_cover, [1], False), (s_agenda, [], False), (s_problem, [2], False), (s_questions, [3], False),
    (s_idea, [6], False), (s_loop, [6], False), (s_diagram, [6], False), (s_design, [6, 7], False),
    (s_hits, [8], False), (s_ranks, [8], False), (s_audit, [8], False),
    (s_harm, [8, 9], False), (s_takeaways, [10], False), (s_divider, [], True),
    (s_a_scope, [4], True), (s_a_users, [4], True), (s_a_related, [5], True), (s_a_ethics, [9], True),
    (s_a_timeline, [10], True), (s_a_outcomes, [10], True), (s_a_refs, [10], True),
    (s_data, [7], True), (s_sources, [7], True), (s_metrics, [8], True), (s_demo, [10], True), (s_limits, [9], True),
]
SLIDES = [f for f, _, _ in DECK]
SLIDE_NO = {f.__name__: i + 1 for i, f in enumerate(SLIDES)}
APPENDIX = [f for f, _, a in DECK if a and f is not s_divider]
APPX = {SLIDE_NO[f.__name__]: i + 1 for i, f in enumerate(APPENDIX)}
APPENDIX_TITLES = [(4, "Scope"), (4, "Target users and stakeholders"), (5, "Related work and the gap"),
                   (9, "Ethics, privacy, security, responsible AI"), (10, "Planned work plan"),
                   (10, "Expected outcomes, delivered"), (10, "References"), (7, "Data and guardrails"),
                   (8, "Metric definitions"), (10, "Offline back-office view"), (9, "Limitations")]


def topic_map():
    """topic -> [(slide number, in appendix?)]"""
    out = {t: [] for t in TOPICS}
    for i, (f, topics, appx) in enumerate(DECK, 1):
        for t in topics:
            out[t].append((i, appx))
    return out


CSS = f"""
*{{box-sizing:border-box}}html,body{{margin:0;height:100%;background:#20242c;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;color:{INK}}}
#deck{{position:absolute;left:50%;top:50%;width:1280px;height:720px;transform-origin:0 0}}
.slide{{position:absolute;inset:0;width:1280px;height:720px;background:#fff;padding:56px 72px 70px;display:none;flex-direction:column;overflow:hidden}}
.slide.on{{display:flex}}
.kicker{{color:{BLUE};font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:18px;margin-bottom:6px}}
h2{{font-size:46px;line-height:1.12;margin:0 0 18px;letter-spacing:-.01em}}
h2.title{{font-size:50px;max-width:1080px;margin-top:40px}}
.art{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}}.art svg{{max-height:100%}}
svg text{{font-family:inherit}}
.sub{{color:{MUTED};font-size:22px;margin:10px 0 0;text-align:center}}
.lead{{font-size:34px;line-height:1.3;margin:0 0 18px}}.muted{{color:{MUTED};font-size:20px}}
.cover-art svg{{max-height:430px}}.cover{{display:grid;grid-template-columns:1.25fr 1fr;align-items:center;flex:1}}
.chips{{margin-top:14px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap}}.chips span{{background:{SOFT};border-radius:999px;padding:8px 18px;font-size:20px}}
.tiles{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;flex:1;align-items:center}}
.tiles div{{background:{SOFT};border-radius:20px;padding:34px 22px;text-align:center;height:300px;display:flex;flex-direction:column;justify-content:center}}
.tiles b{{font-size:92px;color:{BLUE};line-height:1}}.tiles span{{font-size:23px;color:{MUTED};margin-top:14px}}
.metrics{{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;flex:1;align-items:center}}
.metrics div{{border:4px solid;border-radius:20px;height:300px;padding:24px 16px;display:flex;flex-direction:column;justify-content:center;text-align:center;position:relative}}
.metrics b{{font-size:44px}}.metrics span{{font-size:19px;color:{MUTED};margin-top:12px}}.metrics small{{font-size:15px;color:{INK};margin-top:12px;font-style:italic}}
.metrics em{{position:absolute;top:-16px;left:50%;transform:translateX(-50%);background:{BLUE};color:#fff;font-style:normal;font-weight:700;font-size:16px;border-radius:999px;padding:3px 14px}}
.legend{{display:flex;gap:28px;justify-content:center;font-size:20px;color:{MUTED}}}.legend i{{display:inline-block;width:18px;height:18px;border-radius:4px;margin-right:8px;vertical-align:-3px}}
.shot{{flex:1;min-height:0;display:flex;justify-content:center}}.shot img{{width:100%;height:100%;object-fit:cover;object-position:left top;border:1px solid {LINE};border-radius:10px;box-shadow:0 10px 30px rgba(0,0,0,.12)}}.shot.diagram img{{object-fit:contain;object-position:center;box-shadow:none;background:#fff}}
.limits{{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;flex:1;align-items:center}}
.limits div{{background:{SOFT};border-radius:20px;height:290px;padding:26px 16px;text-align:center;display:flex;flex-direction:column;justify-content:center}}
.limits b{{font-size:70px;color:{ORANGE};line-height:1}}.limits span{{font-size:22px;color:{INK};margin-top:16px}}
.take{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;flex:1;align-items:center}}
.take div{{border-top:8px solid {BLUE};background:{SOFT};border-radius:16px;height:280px;padding:30px 26px;display:flex;flex-direction:column;justify-content:center}}
.take b{{font-size:40px}}.take span{{font-size:24px;color:{MUTED};margin-top:14px;line-height:1.35}}
.agenda{{display:grid;grid-template-columns:1fr 1fr;gap:10px 28px;flex:1;align-content:center}}
.agenda div{{display:grid;grid-template-columns:52px 1fr auto;align-items:center;gap:12px;background:{SOFT};border-radius:12px;padding:10px 16px}}
.agenda b{{font-size:26px;color:{BLUE}}}.agenda span{{font-size:19px}}.agenda em{{font-style:normal;color:{MUTED};font-size:16px;white-space:nowrap}}
ul.appx{{list-style:none;padding:0;margin:10px 0;display:grid;gap:12px;font-size:26px}}ul.appx b{{color:{BLUE};margin-right:14px}}ul.appx span{{color:{MUTED};font-size:20px}}
.scope{{display:grid;grid-template-columns:1fr 1fr;gap:40px;flex:1;align-content:center}}.scope h3{{font-size:30px;margin:0 0 16px}}
.pill{{display:flex;flex-wrap:wrap;gap:12px}}.pill span{{border:3px solid;border-radius:999px;padding:10px 20px;font-size:22px}}
.ethics{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;flex:1;align-content:center}}
.ethics div{{background:{SOFT};border-radius:18px;padding:20px 22px;display:grid;grid-template-columns:56px 1fr;grid-template-rows:auto auto;column-gap:12px}}
.ethics i{{font-style:normal;font-size:40px;grid-row:span 2}}.ethics b{{font-size:24px}}.ethics span{{font-size:18px;color:{MUTED}}}
.outcomes{{display:grid;grid-template-columns:1fr 1fr;gap:20px;flex:1;align-content:center}}
.outcomes div{{border-left:8px solid {GREEN};background:{SOFT};border-radius:14px;padding:22px 24px;display:grid;grid-template-columns:44px 1fr;column-gap:10px}}
.outcomes i{{font-style:normal;color:{GREEN};font-size:34px;font-weight:800;grid-row:span 2}}.outcomes b{{font-size:24px}}.outcomes span{{font-size:19px;color:{MUTED};margin-top:6px}}
ol.refs{{font-size:21px;line-height:1.35;margin:0;padding-left:26px;columns:1}}ol.refs li{{margin-bottom:6px}}
footer{{position:absolute;left:72px;right:72px;bottom:24px;display:flex;justify-content:space-between;color:#9aa3b2;font-size:16px}}
@media print{{@page{{size:1280px 720px;margin:0}}html,body{{background:#fff;height:auto}}
 #deck{{position:static;transform:none!important;width:auto;height:auto}}
 .slide{{display:flex!important;position:relative;break-after:page;page-break-after:always}}}}
"""

JS = """
const slides=[...document.querySelectorAll('.slide')];let i=0;
function fit(){const s=Math.min(innerWidth/1280,innerHeight/720);const d=document.getElementById('deck');
 d.style.transform=`translate(${-640*s}px,${-360*s}px) scale(${s})`;}
function show(n){i=Math.max(0,Math.min(slides.length-1,n));slides.forEach((s,k)=>s.classList.toggle('on',k===i));
 history.replaceState(null,'','#'+(i+1));}
addEventListener('keydown',ev=>{if(['ArrowRight','PageDown',' ','Enter'].includes(ev.key))show(i+1);
 if(['ArrowLeft','PageUp','Backspace'].includes(ev.key))show(i-1);if(ev.key==='Home')show(0);if(ev.key==='End')show(slides.length-1);});
addEventListener('click',ev=>{if(ev.target.closest('a'))return;show(ev.clientX>innerWidth/2?i+1:i-1);});
addEventListener('resize',fit);fit();show((parseInt(location.hash.slice(1))||1)-1);
"""


def render(d):
    parts = []
    for k, f in enumerate(SLIDES):
        html_ = f(d, k + 1)
        number = APPX.get(k + 1)
        if number and f"<h2>A{number} · " not in html_:
            html_ = html_.replace("<h2>", f"<h2>A{number} · ", 1)
        parts.append(html_)
    slides = "".join(parts)
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Self-Improving Diagnostic RAG: final presentation</title><style>{CSS}</style></head>'
            f'<body><div id="deck">{slides}\n</div><script>{JS}</script></body></html>\n')


def build(out=OUT, root=ROOT):
    out.write_text(render(load(root)), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(f"wrote {build().relative_to(ROOT)} ({len(SLIDES)} slides)")
