# ALL-is-One Dashboard Shell fejlesztési munkaterület

Ez a könyvtár a Blender-jelenettől független, statikus Dashboard-alkalmazáshéj
fejlesztési forrásterülete.

Ide tartozik:

- fejléc;
- oldalsáv;
- statikus Dashboard-nézet;
- lebegő és dokkolható ablakok;
- Window Manager;
- chat és kommunikációs sáv;
- menük, értesítések és parancspaletta;
- lokalizáció;
- elrendezési profilok;
- Figma-komponensspecifikáció és vizuális tesztreferencia.

Nem tartozik ide:

- Blender-master vagy GLB-fejlesztés;
- Core-, Security-, Policy- vagy Platform-implementáció;
- jóváhagyott futó Presentation-asset kézi felülírása.

## Kötelező első olvasmány

A teljes megvalósítási handoff:

`Docs/HANDOFF/DASHBOARD_SHELL_IMPLEMENTATION_HANDOFF.md`

További források:

- `Visual/DASHBOARD_FUNCTION_STRUCTURE.md`
- `Visual/ORBITAL_DASHBOARD_VIEWS.md`
- `Visual/DASHBOARD_PRODUCTION_PIPELINE.md`
- `Visual/EARTH_THEME_DESIGN_SYSTEM.md`
- `ALL-is-One/Presentation/Dashboard/INTEGRATION.md`

## Mappaszabály

```text
Visual/Dashboard-Shell
├── Design          Figma-exportok, tokenek és UI-referenciák
├── Prototype       a kijelölt kanonikus fejlesztési kód helye
├── References      jóváhagyott képi és elrendezési referenciák
├── Specifications  komponens-, ablak- és layout-szerződések
└── Tests           vizuális baseline-ok és teszttervek
```

A `Prototype` a kijelölt kanonikus Dashboard Shell munkapéldány. Saját build-,
teszt- és lokalizációs alappal, valamint a jelenlegi orbitális előnézet
assetjeivel rendelkezik. A generált `node_modules`, `dist`, cache és lokális
környezeti állapot nem része a Git-forrásnak.

## Átadási irány

```text
Visual/Dashboard-Shell/Prototype
        ↓ emberi ellenőrzés és teszt
ALL-is-One/Presentation/Dashboard
```

Az irány egyirányú. A Presentation-példány nem lehet párhuzamos kézi
fejlesztési forrás.
