# Digital Ocean — Mac-Codi átadás

## Állapot

A Digital Ocean design package, önálló PREVIEW-prototípus és Blender-master
elkészült. Kanonikus érettsége `visual_world_prototype`: még nem teljes
vizuális élmény, nem személyesen elfogadott és nem Alpha-integrált. A következő
fázis nem a meglévő Dashboard Shell átszínezése, hanem az önálló világ teljes
implementációja.

## Forrásigazság

- `DIGITAL_OCEAN_THEME_SPEC.md`
- `digital-ocean.tokens.json`
- `MOTION_AND_AUDIO_SPEC.md`
- `CORE_UI_STATE_CONTRACT.md`
- `../GLOBAL_THEME_SHELL_SPEC.md`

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
