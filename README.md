# 18 m steel portal-frame shed

A finished steel portal-frame shed, 18 m span, four 6 m bays, 6 m to the
eaves, with a 6° roof, built as parametric CADbuildr code. The cladding is left
off one bay so the frame shows.

![The finished shed](images/iso.png)

[Open in CADbuildr](https://hub.cadbuildr.com/prototype?repo=cadbuildr/steel-portal-shed@main) ·
[Project on the Hub](https://hub.cadbuildr.com/projects/cadbuildr/steel-portal-shed)

## What's in it

- **Frames:** five pitched portal frames, HEA 300 columns and IPE 400 rafters,
  with eaves haunches and bolted end plates (M24 8.8) at the eaves and apex.
- **Foundation:** a 200 mm slab, pad footings, base plates with M20
  holding-down bolts.
- **Secondary steel:** purlins and side rails, flybraces on the interior
  frames, roof and wall cross-bracing in both end bays.
- **Envelope:** trapezoidal cladding, rooflights, a ridge cap, gutters and
  Ø100 downpipes.
- **Doors:** a 4 x 4.5 m roller shutter in the south gable and a personnel
  door in the side wall.

One end bay is left open so you can see the purlins, girts and cross-bracing.

## Run it

Open the project in CADbuildr Prototype and press Play, or locally:

```bash
pip install -e .
python main.py
```

`main.py` prints the rule-of-thumb checks, writes the grid plan as SVG, then
shows the model. `shed.report()` (`SteelPortalShed.report` in
`steel_shed/__init__.py`) adds a ULS / SLS screening of one typical frame; it
needs `pip install "cadbuildr-analysis[opensees] @ git+https://github.com/cadbuildr/cadbuildr-analysis@v0.1.0"` (OpenSeesPy is free for
research, education and internal use; check its licence before shipping it in
a product). Change the span, bays, eaves height or pitch in `main.py` and the
frames resize.

## How it's built

The shed lives in this repo; the library only supplies parts that any steel
building could reuse.

- `main.py` sets the size (span, bays, bay, eaves, pitch, cut-away bays) and
  runs the checks and the plan.
- `steel_shed/__init__.py`: `SteelPortalShed` places a portal frame on every
  grid line, then the purlins and side rails, and holds `check()`,
  `report()` and `plan_svg()`.
- `steel_shed/structure.py`: slab and pads with holding-down bolts, haunches
  and end plates on every frame, flybraces on the interior frames, and
  cross-bracing in the two end bays.
- `steel_shed/envelope.py`: where the roller shutter and personnel door go,
  the wall, gable and roof sheets with side B open over the first bay,
  rooflights, ridge cap, gutters and downpipes.

The blocks come from `cadbuildr.architecture.sheds`: `PortalGeometry`,
`place_portal_frame`, `place_purlins`, `place_side_rails`,
`place_frame_connections`, `place_flybraces`, `place_roof_bracing`,
`place_wall_bracing`, `SlabAndPads`, `AnchorBolts`, `clad_wall`, `clad_gable`,
`clad_roof_slope`, `place_rooflight`, `place_ridge_cap`, `place_gutter`,
`place_roller_shutter`, `place_personnel_door`, `portal_rules_of_thumb` and
`grid_plan_svg`.

## Built with

[`cadbuildr-architecture`](https://github.com/cadbuildr/cadbuildr-architecture) (portal-frame blocks, steel sections),
[`cadbuildr-analysis`](https://github.com/cadbuildr/cadbuildr-analysis) (frame screening) and
[`cadbuildr-foundation`](https://github.com/cadbuildr/foundation).

MIT licensed.
