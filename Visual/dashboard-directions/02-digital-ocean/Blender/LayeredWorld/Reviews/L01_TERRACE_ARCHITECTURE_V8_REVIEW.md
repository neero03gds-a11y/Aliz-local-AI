# Digital Ocean — L01 valódi teraszarchitektúra v8

Status: `pending_personal_acceptance`

## Kanonikus szerkezet

- 1 Központi mag.
- 7 külső felszíni funkciósziget.
- Összesen 8 felszíni sziget.
- A Tárhely–Memória–Tudás külön mélyvilági terület a későbbi vízesés alatt.
- A Biztonság/Policy rendszerfunkció, de nem kap felszíni szigetet.

## Megvalósított geometriai elv

### Felszíni szigetek

- Minden sziget valódi, egymásra épített palástrétegekből áll.
- Minden réteg teteje vízszintes terasz.
- Minden következő réteg kerülete kisebb az alatta lévőnél.
- A rétegmagasság, középponteltolás és partvonal kis, determinisztikus eltérést kap.
- A szabálytalanság nem írhatja felül a monoton kerületcsökkenést.

### Szakadék

- A szakadék a tengerfenékből negatív irányban épülő, nagyobb léptékű teraszrendszer.
- A perem a bal alsó sor első és második felszíni szigete között nyúlik be.
- A tengerfenék és a negatív teraszok egyetlen folytonos geometriát alkotnak.
- A mélyvilági funkció külön szemantikai horgonypontot kapott; nem új sziget.

## Teljesült

- A v7 fölösleges kilencedik szigete nincs jelen.
- Mind a nyolc felszíni sziget teljesen a concept-kamerán belül marad.
- A szigetformák már nem utólag kvantált dombok, hanem tényleges teraszpalástok.
- A szakadék a kért helyen metszi az előtéri peremet.
- A felülnézeti proofon az 1+7 felszíni kiosztás ellenőrizhető.

## Őszinte eltérések

### P0

- A szakadék függőleges falai jelenleg még túl szabályos, műszaki lamelláknak hatnak; a geometriai elv helyes, de az organikus partvonal és rétegszélesség további finomítást igényel.
- A forráskép szakadéka részben takart, fény- és vízrétegekkel olvad össze. A terrain-only proofban ezek szándékosan hiányoznak, ezért nyersebb.
- A felszíni palástok árnyékhézagai a semleges anyagban erősebbek, mint a végső, fényből kirajzolódó concept-teraszok.

### P1

- Víz, vízesés, mikrostruktúra, energiaháló, köd és UI nincs jelen; ezek L02–L06 feladatai, és csak személyes L01-elfogadás után indulhatnak.

## Bizonyítékok

- `Masters/digital-ocean-layered-l01-terrace-architecture-v8.blend`
- `Scripts/build_l01_terrain_v8.py`
- `Renders/digital-ocean-layered-l01-terrace-architecture-v8.png`
- `Renders/digital-ocean-layered-l01-terrace-architecture-v8-composition-proof.png`
- `Renders/digital-ocean-dashboard-overview-vs-l01-terrace-architecture-v8.png`
- `Manifests/l01-island-composition-v4.json`

## Megállási kapu

Az L01 v8 személyes kompozíciós és geometriai döntésre vár. L02 nem indult el.
