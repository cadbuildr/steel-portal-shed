"""3D view: side B and its roof slope left open over all four bays, to show the frames, purlins, rails and bracing."""
from cadbuildr.foundation import show

from steel_shed import SteelPortalShed

show(SteelPortalShed(cutaway_bays=4))
