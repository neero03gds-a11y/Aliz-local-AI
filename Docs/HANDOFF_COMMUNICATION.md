# ALL-is-One — Gép közötti fejlesztői átadás

Ez a dokumentum a macOS és a Windows fejlesztői környezet közös, rövid átadási pontja.

## Szerepek

- **Mac_Codi** — a macOS fejlesztői környezetben dolgozó Codex; az átadásokat előkészíti, ellenőrzi és szükség szerint továbbadja.
- **Windows_Codi** — a Windows fejlesztői környezetben dolgozó Codex; a neki kijelölt feladatot a helyi klónban végzi el, majd az eredményt visszajelenti.
- **Felhasználó** — meghatározza a célt, jóváhagyja az irányt és a jelentős változtatásokat.

## Használat

1. A feladatot előkészítő környezet itt rögzíti a következő konkrét munkát.
2. A másik gépen a fejlesztő a legfrissebb `main` ágat lehúzza (`git pull --ff-only`), majd elolvassa ezt a fájlt.
3. A módosításokat saját helyi klónban végzi, teszteli, commitolja és feltolja GitHubra.
4. A másik környezet `git pull --ff-only` művelettel veszi át a hiteles változatot.

Ez a fájl **nem** helyettesíti a Git történetét, a sprintspecifikációkat vagy az architekturális döntéseket. Csak a két fejlesztői környezet közti aktuális feladatátadást szolgálja.

## Aktuális átadás

**Állapot:** nincs aktív, géphez kötött feladat.

**Következő lépés:** a Windows Platform Adapter fejlesztésének lezárása a Windows környezetben, az ottani ellenőrzések és Git-állapot alapján.

## Átadási sablon

### Cél

Rövid, ellenőrizhető eredmény.

### Hatókör

- Ide kerül, mit szabad módosítani.

### Kizárások

- Ide kerül, mi nem része ennek a feladatnak.

### Ellenőrzés

- Kötelező tesztek és ellenőrzések.

### Visszaadás

- Git állapot, érintett fájlok, teszteredmények, nyitott kérdések.
