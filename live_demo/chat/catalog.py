"""Catalog-backed recognition; recognition-only photos do not admit manuals."""

import json
import re
from pathlib import Path

from csa_root import ROOT


def catalog():
    rows = []
    manuals = json.loads((ROOT / "poc/manual_context/reviews.json").read_text())[
        "manuals"
    ]
    for manual in manuals:
        name = manual["device_model"]
        category = next(
            (
                category
                for needle, category in [
                    ("Camera", "Camera"),
                    ("Plug", "Plug"),
                    ("Cleaner", "Vacuum cleaner"),
                    ("Sensor", "Sensor"),
                    ("Scale", "Scale"),
                    ("Cooker", "Cooker"),
                    ("Purifier", "Air purifier"),
                    ("Remote", "IR remote"),
                ]
                if needle in name
            ),
            "Other",
        )
        features = (
            ["two_lenses"]
            if name == "Smart Camera 5 Pro AI Dual Lens"
            else ["one_lens"]
            if category == "Camera"
            else []
        )
        image = {
            "Smart Camera 4 Pro AI": "camera4.webp",
            "Smart Camera 5 Pro AI Dual Lens": "camera5.webp",
        }.get(name)
        rows.append(
            {
                "id": name,
                "name": name,
                "category": category,
                "features": features,
                "image": image,
                "recognition_only": False,
            }
        )
    for item in json.loads(
        (ROOT / "demo/chat-choice-prototype/expanded-camera-assets.json").read_text()
    ):
        if item["model"] not in {r["id"] for r in rows}:
            rows.append(
                {
                    "id": item["model"],
                    "name": item["model"],
                    "category": "Camera",
                    "features": item["recognition_features"],
                    "image": Path(item["asset"]).name,
                    "recognition_only": True,
                }
            )
    return rows


def exact_model(mention, quote, text, rows):
    if not mention or not quote or quote.casefold() not in text.casefold():
        return None
    normalized = " ".join(quote.casefold().split())
    named = set()
    matches = []
    for row in rows:
        aliases = [row["name"].casefold()]
        if row["category"] == "Camera" and row["name"].startswith("Smart Camera "):
            aliases.append(row["name"][6:].casefold())
        for alias in aliases:
            for occurrence in re.finditer(re.escape(alias), text, re.IGNORECASE):
                before, after = text[: occurrence.start()], text[occurrence.end() :]
                if re.search(r"\w$", before) or re.match(
                    r"\w|\s+(?:compact|gen\b|pro\b|\d)", after, re.IGNORECASE
                ):
                    continue
                named.add(row["id"])
        if (
            not any(
                re.search(r"(?<!\w)" + re.escape(alias) + r"(?!\w)", normalized)
                for alias in aliases
            )
            or row["id"] != mention
        ):
            continue
        for occurrence in re.finditer(
            "|".join(re.escape(alias) for alias in aliases), text, re.IGNORECASE
        ):
            before, after = text[: occurrence.start()], text[occurrence.end() :]
            if re.search(r"\w$", before) or re.match(
                r"\w|\s+(?:compact|gen\b|pro\b|\d)", after, re.IGNORECASE
            ):
                continue
            # Negation belongs to the identity phrase. "Camera ... is not sending"
            # negates the symptom, not the model printed on the device.
            uncertain_prefix = r"(?:\b(?:not|maybe|perhaps|unsure|not sure|isn't|don't have|do not have|might be|could be)\b(?:\s+\w+){0,4}\s*|ไม่ใช่\s*|ไม่แน่ใจ\s*)$"
            if re.search(uncertain_prefix, before, re.IGNORECASE):
                continue
            if re.match(r"\s*(?:\?|(?:or|maybe|perhaps)\b)", after, re.IGNORECASE):
                continue
            matches.append(row)
    unique = {r["id"]: r for r in matches}
    return (
        next(iter(unique.values()))
        if len(unique) == 1 and named == set(unique)
        else None
    )
