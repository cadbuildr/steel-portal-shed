"""Steel shed: 18 m span, 4 bays of 6 m, 6 m to the eaves, 6 deg roof,
finished.

- Five ``cadbuildr.architecture.steel`` pitched portal frames (HEA 300
  columns, IPE 400 rafters) on base plates with M20 holding-down bolts, a 200 slab and pad
  footings.
- Eaves haunches 10 % of the span deep as the rafter, bolted end plates at
  the eaves and apex (M24 8.8); flybraces (L50x50) on the interior
  frames; roof and wall cross-bracing in both end bays.
- Falk 1000/32 trapezoidal cladding on purlins and rails, side B
  and its roof slope left open over the first bay so the frame shows;
  rooflights, ridge cap, R150 gutters and Ø100 downpipes.
- A 4 x 4.5 m roller shutter (75 mm slats, guides, hood) in the south
  gable and a personnel door set in side B.

``check()`` screens the SteelConstruction.info rules of thumb;
``report()`` is the metal ULS / SLS screening of one frame (needs
``cadbuildr-analysis[opensees]``). Writes the grid plan as SVG.

Run it with Play in CADbuildr Prototype, or ``python main.py``.
"""

import tempfile
from pathlib import Path

from cadbuildr.foundation import show
from cadbuildr.architecture.sheds import SteelShed

shed = SteelShed(
    span=18000,
    bays=4,
    bay=6000,
    eaves=6000,
    pitch=6,
    foundation=True,
    connections=True,
    bracing=True,
    cladding=True,
    doors=True,
    skylights=True,
    cutaway_bays=1,
)

if __name__ == "__main__":
    print(*shed.check(), sep="\n")
    print(shed.finish)
    out = Path(tempfile.gettempdir()) / "steel_shed_plan.svg"
    out.write_text(shed.plan_svg())
    print("plan:", out)
    show(shed)
