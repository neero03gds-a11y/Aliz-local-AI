# Digital Ocean — L02 réteges rekonstrukció v15 review

## Állapot

- Státusz: `NEW_PENDING_PERSONAL_REVIEW`
- Kapu: `fixed_camera_layered_2_5d_3d_reconstruction`
- Dátum: `2026-08-20`
- Személyes elfogadás: **nincs állítva**; a döntés Gáboré.

## Kiinduló, változatlan alap

- A v12 master szolgáltatta a rögzített kamerát és a kanonikus geometriát.
- A v12 script, master és render SHA-256 értékei változatlanok:
  - script: `02d5117df7f16f601777d779a49ce688db818a19144f68314fc47e83e59e650c`
  - master: `e160e144d07463805fd131de07762b0953536cac19ec0028a383aa5d1445332c`
  - render: `06f85ef7aafb25d3b0166aa14267402e8a467f6abc16378b1e80fc7ca299c512`
- A vizuális forrás a személyesen elfogadott v14 célkép és annak hat, veszteségmentesen szétbontott rétege.

## V15 megvalósítás

A külön v15 master hat, egymástól kapcsolható, kamera-sugár irányú 2,5D rétegmesh-t tartalmaz:

1. tengerfenék és előtéri szakadék;
2. szigetdomborzat;
3. vízfelszín és vízesés;
4. köd és mélységi fátyol;
5. energia- és adatháló;
6. emissziós pontmező és parti átmenetek.

A master szemantikai szerződése:

- felszín: `1 Központi mag + 7 külső sziget`;
- kilencedik menüterület: `Tárhely–Memória–Tudás` a szakadék/vízesés alatti mélyvilágban;
- a 9. menüterület nem külön felszíni sziget.

## Artifactok és integritás

- Master: `Masters/digital-ocean-layered-l02-reconstruction-v15.blend`
  - SHA-256: `f18c737bc94e9ed0ec8d444cc6b0dfd465de24703f51c63a80b792a5abdb74cb`
- Render: `Renders/digital-ocean-layered-l02-reconstruction-v15.png`
  - SHA-256: `1830c7d79718924606b95d3c3ab75ac73301d08b6f3dc19de3294f03881405ab`
- Összehasonlítás: `Renders/digital-ocean-concept-v15-comparison.png`
- Metrika: `Renders/digital-ocean-layered-l02-reconstruction-v15-metrics.json`

## Objektív rögzített kamerás mérés

- Felbontás: `1688 × 932`
- MAE (8 bit): `9.7323`
- RMSE (8 bit): `11.3432`
- PSNR: `27.0361 dB`
- Csatorna MAE RGB: `5.1190 / 9.9120 / 14.1658`

## Vizuális értékelés

### Ami bizonyított

- A kompozíció, a szigetek sziluettje, a szakadék, a víz, a hálózatok és a fényhierarchia ugyanabból az elfogadott koncepciópixel-forrásból épül.
- A rögzített kamerás kép vizuálisan közel követi a célképet.
- A hat réteg külön kapcsolható és vizsgálható a Blender-masterben.
- A v12 és minden korábbi bizonyíték érintetlen maradt.

### Nyitott P0/P1 eltérések

- `P0`: ez csak a rögzített kamera képi hűségét bizonyítja; a hátoldalak és alternatív kameranézetek dokumentált művészeti rekonstrukciók, nem a 2D képből kinyert igazság.
- `P1`: a Blender kimenet enyhén sötétebb és kékesebb a célképnél; a legnagyobb csatornaeltérés a kék csatornán mérhető.
- `P1`: a rétegek 2,5D mélysége még nem igazolja a teljes, szabadon bejárható 3D világot.
- `P1`: animáció, interakció, UI és Core-bekötés ebben a kapuban szándékosan nincs.

## Következő döntési kapu

Gábornak az azonos kamerás összehasonlítást kell megvizsgálnia. Személyes elfogadás nélkül nincs új vizuális iteráció, animáció vagy integráció.
