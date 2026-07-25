# Windows_Codi aktuális feladata

## Aktív: PLATFORM 1.6-B — Windows Session Safety Signal

**Kiindulópont:** `PLATFORM 1.6-A` átvett. A Windows aktuális tokenjének átlátszatlan SID-je már a közös `LocalPlatformPrincipal` szerződésre fordítható.

## Cél

A Windows natív zárolási és feloldási jelzéseit read-only módon a meglévő, platformsemleges eseményszerződésre fordítani:

```text
Windows session lock     → session.locked
Windows session unlock   → session.unlocked
```

## Kötelező határok

- nincs jelszó, PIN, Windows Hello vagy biometrikus adat;
- nincs képernyőzár-vezérlés;
- nincs Storage-, Core- vagy Policy-módosítás;
- nincs alkalmazásindítás, fájlművelet, shell vagy PowerShell;
- a Platform csak az eseményt fordítja; a Core meglévő Session Safety szerződése értelmezi azt.

## Elvárt eredmény

1. Windows-specifikus, natív eseményforrás vagy adapterrész, amely a két platformsemleges eseményt adja ki.
2. Hordozható unit teszt az eseménytérképre.
3. Windows-specifikus, feltételes élő ellenőrzés vagy egyértelműen dokumentált személyes tesztparancs.
4. Dokumentációfrissítés és kitöltött `REVIEW_REQUEST.md`.
5. Commit és push **csak** a `codex/windows-platform-1.6-b` ágra.

## Várakozási pont Mac_Codi felé

Windows_Codi itt megáll és review-t kér. A `PLATFORM 1.6-C` csak akkor indul, ha Mac_Codi az 1.6-B-t átvette és a friss `main` elérhető.

## Tervezett Windows-létrasor

Ezek irányt adnak, de egyszerre csak a fenti aktív lépés implementálható.

1. **PLATFORM 1.6-B** — Windows Session Safety Signal. *(aktív)*
2. **PLATFORM 1.6-C** — Windows Local Owner Context Wiring: a már átvett SID principal biztonságos bekötése a meglévő Local Platform Authentication szerződéshez; explicit owner-binding, csak `LOW` assurance.
3. **INTERACTION 5.5-W** — a közös Action Review felület Windows-szerződéses validálása; ehhez Mac_Codi előbb általánosítja a jelenlegi macOS-specifikus Action Review beillesztési pontját.
4. **SKILLS 7.4-C** — személyes Windows Explorer / dokumentum / felismert alkalmazás teszt, csak az előző két átvétel után.
5. **PLATFORM paritási review** — macOS és Windows állapot-, principal- és Session Safety bizonyítékainak összevetése; baseline még nem frissül.

## Személyes Windows Web UI teszt helye

A 3–4. lépés után a felhasználó a Windows gépen ugyanazt a local Web UI-t ellenőrzi: állapot, providerlista, sessionállapot, majd explicit Action Review folyamat. Ez összehasonlítási alap a macOS UT-006-tal, nem távoli vezérlés.
