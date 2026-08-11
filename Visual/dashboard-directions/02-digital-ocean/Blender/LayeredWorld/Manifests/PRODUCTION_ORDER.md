# Layered World production order

1. **Camera calibration** — lock aspect, projection, horizon and Core position.
2. **L01 terrain architecture** — seabed, nine islands, shelves, foreground cliff.
3. **L01 visual gate** — terrain-only render and direct target comparison.
4. **L02 microstructure** — independent masks, points, contour accents and peaks.
5. **L02 visual gate** — microstructure-only and terrain+microstructure proof.
6. **L03 water** — surface, depth color, refraction, waterfall, mist and spray.
7. **L03 visual gate** — terrain+water comparison.
8. **L04 energy network** — submerged curves, branches, occlusion and one pulse.
9. **L04 visual gate** — network-only and integrated proof.
10. **L05 atmosphere** — distance fog, underwater haze, particles, depth hierarchy.
11. **Static composite gate** — all layers, locked camera, concept comparison.
12. **Animation gate** — only after Gábor personally accepts the static composite.

At every gate the previous accepted layer artifact remains unchanged. A rejected
gate receives a new version number rather than overwriting its evidence.
