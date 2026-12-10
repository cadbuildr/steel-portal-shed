"""Doors and cladding: where they go on this shed.

- Roller shutter centred in the south gable (grid line 1, y = 0).
- Personnel door in side B, in the middle of the last bay.
- Side B wall and roof slope open over the first ``cutaway_bays``.
"""

from cadbuildr.architecture.sheds import (
    GROUT,
    ROLLER_DOOR,
    VERGE_OVERSAIL,
    clad_gable,
    clad_roof_slope,
    clad_wall,
    place_gable_rails,
    place_gutter,
    place_personnel_door,
    place_ridge_cap,
    place_roller_shutter,
    place_rooflight,
    roof_eaves,
)
from cadbuildr.architecture.cladding import sheet_profile


def _wall_offset(shed):
    """Column centre line to the wall-sheet bed (outer rail face)."""
    return shed.geometry.column_section["h"] / 2 + shed.rails.depth


def add_doors(shed):
    g = shed.geometry
    shed.finish["roller_door"] = ROLLER_DOOR
    shed.shutter = place_roller_shutter(shed, g, 0.0, g.span / 2, ROLLER_DOOR)
    shed.door_y = shed.length - shed.bay / 2
    prof = sheet_profile(shed.profile)
    shed.finish["personnel_door"] = place_personnel_door(
        shed, shed.door_y, g.span + _wall_offset(shed), shed.rails.depth, prof.height
    )


def add_cladding(shed):
    g, prof, f = shed.geometry, sheet_profile(shed.profile), shed.finish
    S, L, B, ph = g.span, shed.length, shed.bay, shed.purlins.depth
    off = _wall_offset(shed)
    bc = g.column_section["b"]
    z0 = f.get("slab_top", -shed.base_plate.thickness - GROUT)
    cut = shed.cutaway_bays
    y_lo, y_hi = -bc / 2 - shed.rails.depth, L + bc / 2 + shed.rails.depth
    yb0 = y_lo + cut * B  # side B starts after the cut-away bays
    wall_h = g.sheet_bed(-off, ph) - z0

    # long walls; side B carries the personnel door
    clad_wall(shed, "wall_sheet_a", prof.name, -off, y_lo, y_hi, z0, wall_h, -1.0)
    pw, phd = f["personnel_door"]
    mid = (yb0 + y_hi) / 2
    door = (
        shed.door_y - pw / 2 - mid,
        -1.0,
        shed.door_y + pw / 2 - mid,
        phd - z0 + 30.0,
    )
    clad_wall(
        shed, "wall_sheet_b", prof.name, S + off, yb0, y_hi, z0, wall_h, 1.0, [door]
    )

    # gables: the south one is cut round the shutter, rails stop short of it
    sh = shed.shutter
    gables = ((0, y_lo, -1.0, sh), (1, y_hi, 1.0, None))
    for gi, y_face, out, opening in gables:
        ops = []
        if opening is not None:
            ops = [
                (
                    opening.x0 - S / 2,
                    -1.0,
                    opening.x1 - S / 2,
                    opening.head + 100.0 - z0,
                )
            ]
        clad_gable(
            shed, g, f"gable_sheet_{gi}", prof.name, y_face, out, z0, off, ph, ops
        )
        place_gable_rails(shed, g, shed.rails, y_face, out, label=gi, opening=opening)

    # roof: side B open over the cut-away bays, a rooflight per clad bay
    eaves = roof_eaves(g, off, ph, prof.name)
    yl, yh = y_lo - VERGE_OVERSAIL, y_hi + VERGE_OVERSAIL
    for side in ("a", "b"):
        start = yl if side == "a" or not cut else yb0
        clad_roof_slope(shed, g, eaves, side, start, yh, prof.name)
        for i in range(shed.bays):
            if side == "b" and i < cut:
                continue
            place_rooflight(
                shed, g, eaves, side, (i + 0.5) * B, prof.name, f"rooflight_{side}{i}"
            )
    place_ridge_cap(shed, g, yl, yh, ph, prof.name)
    for side in ("a", "b"):
        place_gutter(shed, g, eaves, side, yl, yh, z0, prof.name)
    f["cladding"] = prof.name
    f["cutaway_bays"] = cut
