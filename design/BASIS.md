# Structural Design Basis — 18 m Steel Portal-Frame Shed

## 1. Building Geometry & Grid

Defined in `main.py` and `steel_shed/__init__.py` (`SteelPortalShed`):

- **Clear span:** 18 000 mm (column grid lines A at `x = 0` and B at `x = 18 000 mm`)
- **Length:** 24 000 mm (4 bays × 6 000 mm; 5 portal frames on grid lines 1–5 at `y = 0, 6 000, 12 000, 18 000, 24 000 mm`)
- **Eaves height:** 6 000 mm above `z = 0` (top of base plates)
- **Roof pitch:** 6° symmetric pitched portal roof
- **Cutaway:** Side B wall and roof slope left unclad over bay 1 (`cutaway_bays = 1`) for structural visibility

## 2. Structural System & Materials

Grounded in `steel_shed/structure.py`, `steel_shed/envelope.py`, and `bom/bom.csv`:

- **Primary portal frames (5 frames):**
  - Columns: 10 × `HEA 300`, length 6 200 mm, Grade S355 (EN 10365)
  - Rafters: 10 × `IPE 400`, length 8 903.7 mm, Grade S355 (EN 10365)
  - Eaves haunches: 10% of span length, depth matched to rafter, Grade S355
  - Eaves & apex connections: bolted moment end plates with `M24 Grade 8.8` bolt sets (5 frames)
  - Column bases: 10 × `390 × 390 × 20 mm` S355 base plates (50 mm edge distance) with `M20` holding-down bolt sets
- **Secondary steel & stability:**
  - Roof purlins: 13 × `RHS 150×100×6` S355 (EN 10219), 24 000 mm continuous, spacing ≤ 1 800 mm (`SPS-006`)
  - Side & gable rails: `RHS 120×60×5` S355 (EN 10219)
  - South-gable roller shutter framing: `RHS 200×100×8` S355 (4.0 × 4.5 m opening, `SPS-009`)
  - End-bay longitudinal stability: 24 × `SHS 60×60×4` S355 roof and wall X-bracing in both end bays (bays 1 and 4, `SPS-008`)
  - Lateral restraint: 12 × `L50×50` flybraces on the 3 interior portal frames (grid lines 2, 3, and 4)
- **Foundation:**
  - 200 mm concrete ground slab (600 mm margin beyond wall sheets) and 10 concrete pad footings under the column bases (`SlabAndPads`)
- **Envelope & openings:**
  - Cladding: `Falk 1000/32 TR` trapezoidal steel roof and wall sheets, 7 rooflights, 200 × 200 ridge cap, R150 gutters, Ø100 downpipes
  - Doors: 4.0 × 4.5 m south-gable roller shutter (`SPS-009`) and ≥ 990 × 2 095 mm side-B personnel door (`SPS-010`)

## 3. Screening & Verification Methods

1. **Geometric & proportion screening (`shed.check()`):** Runs `portal_rules_of_thumb` (SteelConstruction.info) verified by `tests/test_requirements.py`:
   - Portal span 18 m within 15–50 m (`SPS-002`)
   - Roof pitch 6° within 5–10° (`SPS-003`)
   - Frame spacing 6 m within 6–8 m (`SPS-004`)
   - Span / eaves height ratio 18 / 6 = 3.0 within 2–5 (`SPS-005`)
   - Purlin spacing ≤ 1 800 mm for Falk 1000/32 TR sheeting (`SPS-006`)
   - Span ≤ 5 × column height for first-order plastic analysis validity (`SPS-007`)
2. **Frame ULS / SLS analysis (`shed.report()`):** Calls `cadbuildr-analysis[opensees]` on one typical interior portal frame. Site-specific snow, wind, and geotechnical bearing parameters are supplied at analysis time rather than hardcoded in the geometry model.
