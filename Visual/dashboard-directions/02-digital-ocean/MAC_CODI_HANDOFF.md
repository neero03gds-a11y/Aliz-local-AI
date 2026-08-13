# Digital Ocean — Mac-Codi átadás

## 2026-08-13 — v12 vízszint a szigetmagasság 2/5-éig emelve

A v11 vízrétegből külön v12 master készült. A vízszint a tengerfenékhez
viszonyított átlagos szigetmagasság 40%-ára került, ezért az alsó teraszok már
részben víz alá kerülnek. Az azonos kamerás hármas összehasonlítás elkészült:
`koncepció | v11 alacsony víz | v12 emelt víz`.

- `Blender/LayeredWorld/Scripts/build_l03_water_lookdev_v12.py`
- `Blender/LayeredWorld/Masters/digital-ocean-layered-l03-water-lookdev-v12.blend`
- `Blender/LayeredWorld/Renders/digital-ocean-layered-l03-water-lookdev-v12.png`
- `Blender/LayeredWorld/Renders/digital-ocean-concept-vs-v11-low-water-vs-v12-raised-water.png`
- `Blender/LayeredWorld/Reviews/L03_RAISED_WATER_V12_REVIEW.md`

Státusz: `raised_water_level_implemented_pending_personal_review`. A sziget–víz
kapcsolat jobb, de a víz még túl sötét, az organikus áramlatok és a további
mélységi rétegek hiányoznak. Ez a mai stabil mentési pont; új iteráció nem
indult.

## 2026-08-13 — külön v11 vízréteg összehasonlítva

A v10 anyagpróbára külön, kapcsolható `LW_WATER_V11` collection épült. A
háromoszlopos `koncepció | száraz v10 | vízréteges v11` kép megmutatja a víz
önálló hozzáadott értékét és korlátait.

- `Blender/LayeredWorld/Scripts/build_l03_water_lookdev_v11.py`
- `Blender/LayeredWorld/Masters/digital-ocean-layered-l03-water-lookdev-v11.blend`
- `Blender/LayeredWorld/Renders/digital-ocean-layered-l03-water-lookdev-v11.png`
- `Blender/LayeredWorld/Renders/digital-ocean-concept-vs-v10-dry-vs-v11-water.png`
- `Blender/LayeredWorld/Reviews/L03_WATER_LOOKDEV_V11_REVIEW.md`

Státusz: `water_layer_technical_proof_visual_gate_not_met`. A víz és a parti
reakció technikailag elkülönül, de a víz túl sötét, a partvonalak túl
koncentrikusak, és a koncepció gazdagságához még külön organikus
energiaáramlat-, Core-belsőfény-, vízesés- és atmoszféraréteg kell.

## 2026-08-13 — v10 anyagirány javítva, személyes review-ra mentve

A v9 összehasonlításából külön v10 változat készült. A teraszvonalak
vékonyabbak és ritmikusak, a mikropontok kisebbek és ritkábbak, a domain/Core
anyagok sötétebbek, az összfény visszafogottabb. A v8 geometria és minden
korábbi bizonyíték változatlan maradt.

- `Blender/LayeredWorld/Scripts/build_l01_material_lookdev_v10.py`
- `Blender/LayeredWorld/Masters/digital-ocean-layered-l01-material-lookdev-v10.blend`
- `Blender/LayeredWorld/Renders/digital-ocean-layered-l01-material-lookdev-v10.png`
- `Blender/LayeredWorld/Renders/digital-ocean-layered-l01-material-lookdev-v10-composition-proof.png`
- `Blender/LayeredWorld/Renders/digital-ocean-dashboard-overview-vs-l01-material-lookdev-v10.png`
- `Blender/LayeredWorld/Reviews/L01_MATERIAL_LOOKDEV_V10_REVIEW.md`

Státusz: `material_direction_improved_pending_personal_review`. Az eredmény
közelebb került a referencia sötét eleganciájához, de a belső fénytérfogat és
a világot összekötő víz–áramlat közeg még hiányzik. Újabb kontúr-polish helyett
a következő javasolt kapu külön, kapcsolható vízréteg.

## 2026-08-12 — v9 anyagpróba mentve, vizuális kapun elutasítva

A v8 nyolcszigetes, valódi teraszgeometriája és kamerája változatlanul
megmaradt. Erre külön v9 look-development script és Blender-master készült:

- `Blender/LayeredWorld/Scripts/build_l01_material_lookdev_v9.py`
- `Blender/LayeredWorld/Masters/digital-ocean-layered-l01-material-lookdev-v9.blend`
- `Blender/LayeredWorld/Renders/digital-ocean-layered-l01-material-lookdev-v9.png`
- `Blender/LayeredWorld/Renders/digital-ocean-layered-l01-material-lookdev-v9-composition-proof.png`
- `Blender/LayeredWorld/Renders/digital-ocean-dashboard-overview-vs-l01-material-lookdev-v9.png`
- `Blender/LayeredWorld/Reviews/L01_MATERIAL_LOOKDEV_V9_REVIEW.md`

A v9 technikailag bizonyítja a geometriához kötött külön Core/domain anyagokat,
teraszvonalakat és felszíni fénycsomópontokat, de a rögzített kamerás
összehasonlítás alapján nem éri el a koncepció vizuális minőségét. A kontúrok
túl fehérek és egyenletesek, a szigettestek túl tömörek, a Core belső fénye nem
elég réteges, és még hiányzik a mély vízközeg, kausztika és organikus
adatáramlás. Státusz: `visual_gate_rejected_self_review`.

Mára új iteráció nem indult. A következő folytatási pontot a v9 review rögzíti.
Git-, Core-, Alpha-, Presentation- vagy más témamódosítás nem történt.

## Állapot

A Digital Ocean design package, önálló PREVIEW-prototípus és Blender-master
elkészült. Kanonikus érettsége `visual_world_prototype`: még nem teljes
vizuális élmény, nem személyesen elfogadott és nem Alpha-integrált. A következő
fázis nem a meglévő Dashboard Shell átszínezése, hanem az önálló világ teljes
implementációja.

## 2026-08-10 — személyesen elutasított helyi Blender-mérföldkő

Elkészült egy új, UI-mentes statikus világdraft. Ez nem jóváhagyott eredmény,
hanem ellenőrizhető vizuális kapu:

- `Blender/Masters/digital-ocean-static-world-v1.blend`
- `Blender/DraftRenders/digital-ocean-static-world-v1.png`
- `Blender/DraftRenders/digital-ocean-static-world-v1-comparison.png`
- `Blender/Scripts/build_static_world_v1.py`
- `Blender/Specifications/STATIC_WORLD_V1_REVIEW.md`

A jelenet már perspektivikus, stabil seedből újraépíthető, egy Core-t és nyolc
domain-szigetet tartalmaz, valamint kapott batimetrikus gyűrűket, háromléptékű
óceánanyagot, mélységi előteret és statikus adatáramlatokat. A referenciától
azonban még jelentősen eltér: a szigetek makettszerűek, a Core sapkája opák, az
áramlatok túl szabályosak, a belső fénytörés és a finom óceáni kausztika nem
elég gazdag. Gábor személyes review-ja alapján a képi minőség elutasítva: a
részletesség és a finom megjelenés még messze van a kívánt Digital Ocean
világtól. A következő lépés ezért nem UI- vagy integrációs munka és nem apró
javítás, hanem az anyag-, fény-, mélység- és áramlatrendszer minőségi
újraépítése.

Mac-Codi review előtt a `STATIC_WORLD_V1_REVIEW.md` eltéréslistája az irányadó.
Sem Git-, sem Presentation-, sem Alpha-szinkron nem történt.

## Forrásigazság

- `DIGITAL_OCEAN_THEME_SPEC.md`
- `digital-ocean.tokens.json`
- `MOTION_AND_AUDIO_SPEC.md`
- `CORE_UI_STATE_CONTRACT.md`
- `../GLOBAL_THEME_SHELL_SPEC.md`

## 2026-08-10 — elfogadott vizuális célirány

Gábor személyesen elfogadta vizuális célreferenciaként a
`Blender/References/digital-ocean-v1-textured-target-v1.png` képet. Ez nem a
Blender-implementáció elfogadása. A pontos státusz és a következő kötelező
Core look-development kapu:

- `Blender/Specifications/V1_TEXTURED_TARGET_REVIEW.md`

A jóváhagyásra előkészített képek listája a témaspecifikáció végén található.
Azonos felületből mindig a legnagyobb verziószámú, ott felsorolt változat az
irányadó.

## Megbonthatatlan témaazonosság

- adat = áramlat;
- rendszerterület = rétegzett batimetrikus sziget;
- memória = mélység;
- esemény = hullám vagy helyi fénytörés;
- Core = központi, nyugodt sziget és elefántcsont magfény.

Nem használható fotórealisztikus tenger, élővilág, hagyományos kártyarács,
állandó oldalsáv vagy általános admin-Dashboard.

## Javasolt komponensszerkezet

```text
DigitalOceanTheme
├── OceanHeader
├── OceanWorld
│   ├── CoreIsland
│   ├── DomainIsland
│   ├── CurrentRoute
│   └── DepthLayer
├── OceanWorkspace
├── EdgeCurrentSignal
├── OceanCommunicationDock
├── DigitalOceanWidget
└── RemoteOceanCompanion
```

A komponensek csak a meglévő Dashboard-adatokat és szándékokat jelenítik meg.
A Core-, Policy- és végrehajtási logika nem kerülhet a témába.

## Megvalósítási sorrend

1. A saját scene/layout megtartása; a Dashboard Shell layoutja nem vehető át.
2. Központi és domain-sziget primitívek véglegesítése.
3. Áramlat-, hullám-, mélység- és fénytörés shader/effektek.
4. Fejléc és kommunikációs sáv.
5. Általános munkafelület és oldalsó áramlatrés.
6. Chat és egy valódi funkciófelület megvalósítása a világ saját nyelvén.
7. Widget és összecsukott állapot.
8. Hangreakció és állapotgép.
9. A külön távoli mobil klienshez szükséges vizuális motívumok átadása; ez nem
   része a Dashboard implementációnak.
10. Akadálymentesség, teljesítmény, vizuális regresszió és személyes elfogadás.

## Elfogadási feltételek

- A jelenlegi működő Dashboard nem írható felül és nem használható az új világ
  kötelező layout-sablonjaként.
- Minden meglévő funkció elérhető marad.
- A vizuális állapot a Core válaszából származik.
- A kompozíció hang hatására nem mozdul el.
- Teljes képernyőn nincs oldal-görgetés; a munkafelület saját tartalma
  görgethető.
- A Widget és a kommunikáció együtt csukódik oldalra.
- A Dashboard kizárólag desktop Visual World. Mobilon és tableten külön távoli
  vezérlő- és kommunikációs kliens készül.
- A jóváhagyott referenciákhoz képi regressziós alap készül.

## Átadási korlát

Az első implementáció különálló Visual Worldként készül. Ha visszatér a közös
paneles Dashboard-sablonhoz, csak `skin` minősítést kaphat. Kizárólag működő
desktop élmény a támogatott asztali ablakméreteken, regressziós bizonyíték és
Gábor személyes elfogadása után kerülhet a `Presentation` példányába.
