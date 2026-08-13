# Digital Ocean — emelt vízszint v12

Status: `raised_water_level_implemented_pending_personal_review`

Date: `2026-08-13`

## Döntés és megvalósítás

A v11 külön vízrétege új, elkülönített v12 változatban a szigetvilág átlagos
magasságának 2/5-éig emelkedett. A számítás:

`water_level = seabed_datum + 0.40 × mean_island_height`

A v10 és v11 artifactok változatlanul megmaradtak. Új iteráció nem indult.

## Azonos kamerás összehasonlítás

Az összehasonlító kép sorrendje:

1. kanonikus koncepció;
2. v11 alacsony vízszint;
3. v12 emelt, 2/5-ös vízszint.

## Eredmény

### Javulás

- A víz már ténylegesen körülveszi és részben elfedi az alsó teraszokat.
- A szigetek kevésbé lebegnek üres fekete térben.
- A part és a vízszint térbeli kapcsolata olvashatóbb.
- A szakadék előtti folytonos vízfelület megmaradt.

### Nyitott P0/P1 eltérések

- A víz anyaga továbbra is túl sötét; a felszíni mikrostruktúra alig látható.
- A parti reakciók még koncentrikus kontúroknak hatnak, nem természetes,
  turbulens áramlatoknak.
- A koncepció finom vízfényei, adatáramlatai, köde, vízesése és mélységi
  atmoszférája még hiányzik.
- Az emelt vízszint önmagában nem teszi a világot vizuálisan kész állapotúvá.

## Artifactok

- `Scripts/build_l03_water_lookdev_v12.py`
- `Masters/digital-ocean-layered-l03-water-lookdev-v12.blend`
- `Renders/digital-ocean-layered-l03-water-lookdev-v12.png`
- `Renders/digital-ocean-concept-vs-v11-low-water-vs-v12-raised-water.png`

Személyes elfogadást nem állít. Git-, Core-, Alpha-, Presentation- vagy más
témamódosítás nem történt.
