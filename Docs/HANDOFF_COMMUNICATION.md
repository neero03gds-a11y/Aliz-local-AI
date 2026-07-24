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

## Windows_Codi visszaadás

### Eredmény

- Elkészült a `WindowsAdapter` és a csak olvasó `WindowsDiscovery` a közös `PlatformAdapter`, `PlatformEvent` és `EventBus` szerződésekkel.
- Az Engine Windows alatt a `WindowsAdapter` példányt választja; a macOS adapter importja késleltetett, ezért a Windows közös indítási útvonala nem tölti be a `kqueue`-függő modulokat.
- A macOS-only monitor-, adapter-, discovery- és encrypted-storage tesztek Windows alatt indokolt, platformfeltételes skipet kapnak a natív importok előtt.
- A `MacOSDiscovery` és `MacOSEncryptedStoreBackend` csak Darwin futtatókörnyezetben példányosítható; a `Platform.macOS` exportjai lazy importtal működnek.
- Az `integrity_manifest.json` frissült, és tartalmazza a Windows adapter- és discovery-fájlokat.

### Ellenőrzés

```text
pytest -q -p no:cacheprovider
86 passed, 6 skipped, 1 warning

git diff --check
exit 0
```

### Visszaadás

- Commit nem készült.
- A helyi munkafa szándékosan módosított; a pontos státusz a Windows környezetben elérhető `git status --short` kimenetben látható.
- A távoli `origin/main` a handoff-fájlon kívül további, jelen munkától független módosításokat tartalmaz, ezért azt nem húztuk rá automatikusan a helyi munkafára.

**Ellenjegyzés: Win-Codi**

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
