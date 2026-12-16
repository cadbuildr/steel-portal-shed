"""Checks for requirements/requirements.csv: the rules of thumb shed.check() screens."""
import csv
from pathlib import Path

import pytest

from main import shed

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def checks():
    return shed.check()


@pytest.mark.parametrize(
    "rid,item",
    [
        ("SPS-002", "portal span"),
        ("SPS-003", "roof pitch"),
        ("SPS-004", "frame spacing"),
        ("SPS-005", "span / eaves height"),
        ("SPS-006", "purlin spacing"),
        ("SPS-007", "column height"),
    ],
)
def test_rule_of_thumb(checks, rid, item):
    hits = [c for c in checks if item in c.item]
    assert hits, f"{rid}: no check on {item!r}"
    assert all(c.ok is not False for c in hits), [str(c) for c in hits]


def test_sps_001_size():
    g = shed.geometry
    assert (g.span, shed.length, g.eaves) == (18000.0, 24000.0, 6000.0)


def test_sps_009_010_doors():
    assert shed.finish["roller_door"] >= (4000.0, 4500.0)
    width, height = shed.finish["personnel_door"]
    assert width >= 990 and height >= 2095


def test_requirements_file_is_well_formed():
    with open(ROOT / "requirements" / "requirements.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids))
    for r in rows:
        assert "shall" in r["statement"]
        assert r["method"] in {"test", "analysis", "inspection", "demonstration"}
        assert not r["parent"] or r["parent"] in ids
