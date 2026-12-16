"""3D view: one portal frame on its own: HEA 300 columns on base plates and IPE 400 rafters."""
from cadbuildr.architecture.sheds import place_portal_frame
from cadbuildr.foundation import Assembly, show

from main import shed

frame = Assembly()
frame.name.value = "portal_frame"
place_portal_frame(frame, shed.geometry, 0.0, label=0)
show(frame)
