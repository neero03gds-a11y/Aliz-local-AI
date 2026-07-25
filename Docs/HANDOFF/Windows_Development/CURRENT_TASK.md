# Windows_Codi aktuális feladata

## Állapot: PLATFORM 1.6-B átvéve

**Kiindulópont:** `PLATFORM 1.6-A` átvett. A Windows aktuális tokenjének átlátszatlan SID-je már a közös `LocalPlatformPrincipal` szerződésre fordítható.

## Eredmény

A Windows natív zárolási és feloldási jelzései read-only módon a meglévő,
platformsemleges eseményszerződésre fordulnak:

```text
Windows session lock     → session.locked
Windows session unlock   → session.unlocked
```

## Megőrzött határok

- nincs jelszó, PIN, Windows Hello vagy biometrikus adat;
- nincs képernyőzár-vezérlés;
- nincs Storage-, Core- vagy Policy-módosítás;
- nincs alkalmazásindítás, fájlművelet, shell vagy PowerShell;
- a Platform csak az eseményt fordítja; a Core meglévő Session Safety szerződése értelmezi azt.

## Következő feladat megnyitásáig

Nincs aktív Windows implementációs feladat. Windows_Codi a friss közös
`main`-ből induljon újra, és csak új, írásban kijelölt feladatot kezdjen el.

## Következő várakozási pont

`PLATFORM 1.6-C` csak a feladat külön kijelölése után indulhat. A baseline
manifest továbbra sem frissül: azt kizárólag a végleges, Macen átvett forrásból
készítjük újra, majd mindkét platformon ellenőrizzük.

## Tervezett Windows-létrasor

Ezek irányt adnak, de egyszerre csak a fenti aktív lépés implementálható.

1. **PLATFORM 1.6-B** — Windows Session Safety Signal. *(átvéve)*
2. **PLATFORM 1.6-C** — Windows Local Owner Context Wiring: a már átvett SID principal biztonságos bekötése a meglévő Local Platform Authentication szerződéshez; explicit owner-binding, csak `LOW` assurance.
3. **INTERACTION 5.5-W** — a közös Action Review felület Windows-szerződéses validálása; ehhez Mac_Codi előbb általánosítja a jelenlegi macOS-specifikus Action Review beillesztési pontját.
4. **SKILLS 7.4-C** — személyes Windows Explorer / dokumentum / felismert alkalmazás teszt, csak az előző két átvétel után.
5. **PLATFORM paritási review** — macOS és Windows állapot-, principal- és Session Safety bizonyítékainak összevetése; baseline még nem frissül.

## Személyes Windows Web UI teszt helye

A 3–4. lépés után a felhasználó a Windows gépen ugyanazt a local Web UI-t ellenőrzi: állapot, providerlista, sessionállapot, majd explicit Action Review folyamat. Ez összehasonlítási alap a macOS UT-006-tal, nem távoli vezérlés.
