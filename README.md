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
shows the model. `shed.report()` adds a ULS / SLS screening of one frame; it
needs `pip install "cadbuildr-analysis[opensees]"` (OpenSeesPy is free for
research, education and internal use; check its licence before shipping it in
a product). Change the span,
bays, eaves height or pitch and the frames resize.

## Built with

[`cadbuildr-architecture`](https://pypi.org/project/cadbuildr-architecture/) (sheds, steel sections),
[`cadbuildr-analysis`](https://pypi.org/project/cadbuildr-analysis/) (frame screening) and
[`cadbuildr-foundation`](https://pypi.org/project/cadbuildr-foundation/).

MIT licensed.
