# Visual munkatér

Ez a Gitben követett, közös vizuális munkatér. Ide kerülnek a Dashboard,
widgetek és későbbi platformfelületek **tervei, specifikációi, jóváhagyott
referenciaképei és kis méretű prototípusai**.

## Mappák és felelősség

- `dashboard-directions/` — az aktív téma- és vizuálisvilág-kutatás kanonikus
  helye. Az új Dashboard-irányok itt készülnek és innen kerülnek kiválasztásra.
- `dashboard-directions/00-legacy-concepts/` — korábbi, még felhasználható
  koncepcióképek; referencia, nem aktív implementáció.
- `Dashboard-Prototype/` — a korábbi, önálló vizuális prototípus. Nem a futó
  ALL-is-One felület.
- `Moon-Theme/` — a Hold (Memory / Knowledge / Storage) vizuális tervei.
- `LOCAL_3D_ASSET_CATALOG.md` — a tervező Macen helyben maradó nyers 3D
  eszközök közös katalógusa és kiválasztási állapota.
- a gyökérben levő `.md` fájlok — az orbitális, statikus és widgetnézetek
  közös vizuális szerződései.

## Aktív vizuális irány — 2026-08-03

Az orbitális Dashboard fejlesztése egyelőre **jégre került**. A meglévő
Blender-master, specifikációk, exportok és prototípusok változatlanul
megmaradnak visszakereshető referenciának, de nem ezek határozzák meg a
következő felületi iterációt.

Az aktív munka a `dashboard-directions/` témáit bontja ki. Egy téma csak
vizuális jóváhagyás után kerülhet a Dashboard Shellbe, majd külön Core/Alpha
integrációs átvételen megy át.

## Forrás és futó példány

Az aktív, külön fejlesztett Dashboard-forrás a tervező Macen
`Documents/ALL-is-One_Project/Dashboard/`. A stabil, Core-bekötéshez használt
pillanatképe a projektben `ALL-is-One/Presentation/Dashboard/`.
Az utóbbi csak az ellenőrzött
`ALL-is-One/Presentation/SYNC_DASHBOARD_FROM_VISUAL.sh` folyamattal frissül.

## Nagy eszközök

A nyers 3D modellek, importforrások, ZIP-ek és nagy textúrák helyben maradnak;
nem kerülnek GitHubra. A Dashboard csak a kiválasztott, optimalizált és
dokumentált futtatási asseteket kapja meg.
