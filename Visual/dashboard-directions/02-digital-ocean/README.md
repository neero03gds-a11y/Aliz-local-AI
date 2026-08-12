# 02 — Digital Ocean

Az adatok áramlatokként, a projektek és rendszerterületek stabil, rétegzett
szigetekként, a memória pedig mélyebb víz- és üledékrétegekként jelenik meg.
Az események látható, de visszafogott hullámokat keltenek.

A téma célja a nyugodt környezeti megfigyelés, az organikus rendszeridentitás
és a folyamatok természetes, nem gépies érzékeltetése.

## Vizuális és implementációs csomag

**Kanonikus állapot:** `visual_world_prototype`. Ez még nem kész téma, nem
`visual_world_implemented`, nem személyesen elfogadott és nem Alpha-integrált.
Az önálló prototípus és a Blender-jelenet az első valódi Visual World-jelöltet
építi; a specifikációk és látványképek önmagukban nem bizonyítanak működő
élményt.

- `DIGITAL_OCEAN_THEME_SPEC.md` — teljes vizuális és funkcionális szerződés.
- `digital-ocean.tokens.json` — közös design- és mozgástokenek.
- `MOTION_AND_AUDIO_SPEC.md` — állapot- és hangreakció.
- `CORE_UI_STATE_CONTRACT.md` — Core–Dashboard állapot- és szándékszerződés.
- `MENU_AND_DEPTH_ARCHITECTURE.md` — kanonikus felszíni menü és a
  Tárhely–Memória–Tudás vízesés alatti munkatere.
- `MAC_CODI_HANDOFF.md` — implementációs átadás.
- `ASSET_AND_LICENSE_MANIFEST.md` — fejlesztési asset- és release-korlátok.
- `prototype/` — önálló, PREVIEW-adatú világprototípus, nem Dashboard Shell skin.
- `Blender/` — szerkeszthető 3D forrás, draft render és export.
- `digital-ocean-dashboard-overview-v1.png` — asztali főnézet.
- `concept.png` — eredeti metafora-referencia, nem végleges felület.

## Következő lépések

1. Az önálló prototípus összevetése a jóváhagyott látványreferenciával.
2. Saját navigáció, animációs állapotgép, chat és egy valódi funkciófelület.
3. Desktop kompozíció teljes képernyőre és támogatott asztali ablakméretekre.
4. Állapot- és hangreakció bekötése PREVIEW-forrásból.
5. Vizuális regresszió és személyes elfogadás.
6. Csak ezután Core/Gateway és Alpha Presentation integráció.

A mobil és tablet nem Dashboard-cél. Később külön távoli vezérlő- és
kommunikációs kliens használhat Digital Ocean vizuális motívumokat.
