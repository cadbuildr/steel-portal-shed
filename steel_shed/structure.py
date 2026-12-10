"""Slab and pads, frame connections and flybraces, end-bay bracing."""

from cadbuildr.architecture.sheds import (
    AnchorBolts,
    SlabAndPads,
    place_flybraces,
    place_frame_connections,
    place_roof_bracing,
    place_wall_bracing,
)

SLAB_MARGIN = 600.0  # slab edge past the wall sheets


def add_foundation(shed):
    """A slab under the whole shed, a pad under every column, holding-down
    bolts on every base plate."""
    g, plate = shed.geometry, shed.base_plate
    hc, bc = g.column_section["h"], g.column_section["b"]
    edge = shed.rails.depth + SLAB_MARGIN
    slab = SlabAndPads(
        [0.0, g.span],
        shed.frames_y,
        -hc / 2 - edge,
        g.span + hc / 2 + edge,
        -bc / 2 - edge,
        shed.length + bc / 2 + edge,
        plate.thickness,
    )
    slab.name.value = "slab_and_pads"
    shed.ground(slab)
    for i, y in enumerate(shed.frames_y):
        for side, x in (("a", 0.0), ("b", g.span)):
            bolts = AnchorBolts(x, y, plate.hole_positions, plate.bolt)
            bolts.name.value = f"hd_bolts_{i}{side}"
            shed.ground(bolts)
    shed.finish["slab_top"] = slab.top
    shed.finish["pads"] = 2 * len(shed.frames_y)


def add_connections(shed):
    """Haunches and bolted end plates on every frame, flybraces on the
    interior frames."""
    g, f = shed.geometry, shed.finish
    f["bolts"] = 0
    for i, y in enumerate(shed.frames_y):
        fc = place_frame_connections(shed, g, y, label=i)
        f["bolts"] += len(fc.bolts)
    f["haunch"] = (fc.haunch_length, fc.haunch_depth)
    f["flybraces"] = sum(
        place_flybraces(shed, g, y, shed.purlins, fc.haunch_length, label=i)
        for i, y in enumerate(shed.frames_y[1:-1], start=1)
    )


def add_bracing(shed, braced_bays):
    """Roof and wall X-bracing in ``braced_bays`` (0 = the first bay)."""
    n = 0
    for b in braced_bays:
        y0, y1 = b * shed.bay, (b + 1) * shed.bay
        n += place_roof_bracing(shed, shed.geometry, y0, y1, start=n)
        n += place_wall_bracing(shed, shed.geometry, y0, y1, start=n)
    shed.finish["braces"] = n
