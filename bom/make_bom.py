"""Write bom/bom.csv from the model.

Every line comes from the assembly through cadbuildr-bom: quantities are
counted, and descriptions, standards and stock come from the library blocks
that made each part. DESCRIBED names the parts the library does not describe
yet. Run it after changing the design and commit the CSV with the change
(tests/test_bom.py fails while it is stale):

    pip install "cadbuildr-bom @ git+https://github.com/cadbuildr/bom@v0.3.0"
    python bom/make_bom.py
"""
from __future__ import annotations

import csv
import io
import re
import sys
from pathlib import Path

from cadbuildr.bom import build_bom

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import shed  # noqa: E402

BOM_CSV = ROOT / "bom" / "bom.csv"
COLUMNS = ["find_number", "part_number", "description", "quantity", "unit", "make", "standard", "notes"]

# Parts the library does not describe yet, by name (without its frame / line
# suffix) -> (description, make).
DESCRIBED = {
    "bolts": ("Bolt set, eaves and apex end plates, M24 8.8, one frame", "buy"),
    "hd_bolts": ("Holding-down bolt set, M20, one column base", "buy"),
    "flybrace": ("Flybrace, angle L50x50", "make"),
    "haunches_plates": ("Eaves haunches and end plates, one frame", "make"),
    "personnel_door/frame": ("Personnel door frame", "buy"),
    "personnel_door/leaf": ("Personnel door leaf", "buy"),
    "personnel_door/lever": ("Personnel door lever handle", "buy"),
    "personnel_door/vision_panel": ("Personnel door vision panel", "buy"),
    "roller_shutter_curtain": ("Roller shutter curtain, 4 x 4.5 m, 75 mm slats", "buy"),
    "roller_shutter_guides_hood": ("Roller shutter guides and hood", "buy"),
    "slab_and_pads": ("Ground slab 200 mm and pad footings (concrete)", "make"),
}


def _clean(text: str) -> str:
    text = re.sub(r",? ?color=#[0-9a-fA-F]{6}", "", text)
    return re.sub(r"(\d+\.\d)\d+", r"\1", text).replace("()", "").strip()


def _key(row) -> str:
    parts = row.example_path.split("/")
    name = re.sub(r"(_\d+[ab]?-?|_\d+_[ab]-)$", "", row.name)
    return f"{parts[-2]}/{name}" if len(parts) > 2 else name


def rows() -> list[dict]:
    lines: dict[tuple, dict] = {}

    def add(description, quantity, make, standard="", notes=""):
        line = lines.setdefault(
            (description, standard),
            {"description": description, "quantity": 0, "unit": "ea", "make": make, "standard": standard, "notes": notes},
        )
        line["quantity"] += quantity

    for row in build_bom(shed).rows:
        if row.designation:
            add(_clean(row.designation), row.quantity, "buy" if row.standard else "make", row.standard or "")
        elif _key(row) in DESCRIBED:
            description, make = DESCRIBED[_key(row)]
            add(description, row.quantity, make)
        else:
            add(row.name.replace("_", " "), row.quantity, "make", notes="not described yet")
    out = sorted(lines.values(), key=lambda r: (r["make"], r["standard"] == "", r["standard"], r["description"]))
    for i, r in enumerate(out, start=1):
        r["find_number"] = i
        r["part_number"] = f"SPS-{i:03d}"
    return out


def render() -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows())
    return buf.getvalue()


if __name__ == "__main__":
    BOM_CSV.write_text(render())
    print(f"wrote {BOM_CSV.relative_to(ROOT)}")
