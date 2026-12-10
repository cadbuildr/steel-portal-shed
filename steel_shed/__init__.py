"""The steel portal shed, composed from ``cadbuildr.architecture.sheds``
blocks: frames on an equal bay grid, purlins and side rails, then the
structure (``structure.py``) and the envelope (``envelope.py``).

Grid line 1 is y = 0, frames every ``bay`` along +Y, columns at x = 0
(line A) and x = ``span`` (line B), z = 0 the top of the base plates.
"""

from cadbuildr.foundation import Assembly
from cadbuildr.architecture.sheds import (
    PortalGeometry,
    grid_plan_svg,
    place_portal_frame,
    place_purlins,
    place_side_rails,
    portal_rules_of_thumb,
)

from . import envelope, structure


class SteelPortalShed(Assembly):
    """``bays + 1`` pitched portal frames, purlins and side rails, finished
    with a slab, connections, end-bay bracing, cladding, a roller shutter
    in the south gable and a personnel door in side B. Side B and its
    roof slope stay unclad over the first ``cutaway_bays`` so the frame
    shows. ``finish`` collects what was placed."""

    def __init__(
        self,
        span=18000,
        bays=4,
        bay=6000,
        eaves=6000,
        pitch=6,
        column="HEA 300",
        rafter="IPE 400",
        profile="Falk 1000/32 TR",
        cutaway_bays=1,
    ):
        super().__init__()
        self.name.value = "steel_shed"
        self.geometry = g = PortalGeometry(
            float(span), float(eaves), float(pitch), column, rafter
        )
        self.bays, self.bay = int(bays), float(bay)
        self.length = self.bays * self.bay
        self.frames_y = [i * self.bay for i in range(self.bays + 1)]
        self.profile, self.cutaway_bays = profile, int(cutaway_bays)
        self.finish: dict = {}

        for i, y in enumerate(self.frames_y):
            self.base_plate = place_portal_frame(self, g, y, label=i)
        self.purlins = place_purlins(self, g, 0.0, self.length)
        self.rails = place_side_rails(self, g, 0.0, self.length)

        structure.add_foundation(self)
        structure.add_connections(self)
        structure.add_bracing(self, braced_bays=sorted({0, self.bays - 1}))
        envelope.add_doors(self)
        envelope.add_cladding(self)

    def check(self):
        """SteelConstruction.info rules of thumb (screening only)."""
        g = self.geometry
        return portal_rules_of_thumb(
            g.span, g.eaves, g.pitch, self.bay, self.purlins.spacing
        )

    def report(self):
        """Metal ULS / SLS screening of one typical frame (needs
        ``cadbuildr-analysis[opensees]``)."""
        return self.geometry.frame().report()

    def plan_svg(self, title=None):
        """Grid plan at 1:100."""
        g = self.geometry
        return grid_plan_svg(
            g.span,
            self.bays,
            self.bay,
            g.pitch,
            self.purlins.spacing,
            column=g.column,
            title=title,
        )
