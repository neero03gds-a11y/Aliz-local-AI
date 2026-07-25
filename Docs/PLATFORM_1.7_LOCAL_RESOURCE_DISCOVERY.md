# PLATFORM 1.7 — Local Resource Discovery Foundation

## Cél

Biztonságos, csak olvasó macOS-alapot adni a hétköznapi, útvonal nélküli
felhasználói célokhoz, például:

> „Nyisd meg az ALL-is-One_Project mappát.”

Ez a sprint még **nem** nyit meg, nem mutat meg és nem választ ki erőforrást.
Csak a Platform által megállapítható helyi fájlrendszer-tényeket adja vissza.

## Felelősségi határ

```text
macOS Local Resource Discovery
        ↓ read-only találatjelöltek
Core / Skill (később)
        ↓ szándék, egyértelműség és jóváhagyás
Integration (később)
        ↓ látható Finder-megmutatás vagy megnyitás
```

A Platform nem értelmezi a felhasználói mondatot, nem választ több találat
közül, nem hív AI-t, és nem indít alkalmazást.

## Kezdő hatókör

- csak a bejelentkezett felhasználó saját könyvtárán belül keres;
- a hívó ezt tovább szűkítheti, de nem bővítheti a teljes gépre;
- csak név, abszolút/relatív útvonal és fájl/mappa típus kerül a találatba;
- a keresés kis- és nagybetűtől, illetve Unicode-normalizációtól független;
- rejtett, cache- és nagy zajú mappák (`.…`, `.Trash`, `Library`,
  `node_modules`, `__pycache__`) kimaradnak;
- a saját könyvtáron belüli, de onnan kifelé mutató szimbolikus link nem
  kerül találatként vissza;
- jogosultság miatt olvashatatlan alkönyvtár nem teszi hibássá az egész
  keresést;
- eredménykorlát van.

## Kizárások

- nincs tartalomolvasás vagy indexelés;
- nincs teljes gépes, hálózati vagy külső meghajtós keresés;
- nincs Finder-, `open`-, shell- vagy AI-hívás;
- nincs automatikus többtalálatos választás;
- nincs Core-, Skill- vagy Web UI-kapcsolás ebben a sprintben.

## Következő, külön feladat

A későbbi `SKILLS` / `INTERACTION` munka a természetes nyelvű célt a helyi
névkereséshez fordítja. Több találatnál a rendszer felsorolja a jelölteket és
visszakérdez. Egyértelmű cél esetén is a már létező
Core-javaslat → külön jóváhagyás → egyszer használható ApprovedAction →
macOS Integration lánc marad érvényben.
