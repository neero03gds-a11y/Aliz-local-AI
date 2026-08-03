# INTERACTION 5.37 — Self-Interface Confirmation Lifecycle

**Dátum:** 2026-08-03
**Állapot:** implementáció és célzott ellenőrzés kész

## Cél

A sajátfelület-megerősítés újratöltés, lejárat, hálózati hiba és gyors ismételt
kattintás mellett is egyértelmű, egyszer használható folyamat maradjon.

## Megoldás

- tokenvédett, read-only `control/status` Gateway-végpont;
- csak instruction ID alapján kérdezhető le a már ellenőrzött függő állapot;
- a válasz nem ad rendszerjogot és nem hosszabbítja meg a lejáratot;
- a Dashboard a függő modalt kizárólag `sessionStorage`-ban jegyzi meg;
- újratöltéskor a Core állapota az igazságforrás;
- lejárt vagy már elfogyasztott kérés helyben törlődik és magyar jelzést kap;
- jóváhagyás vagy elutasítás közben a döntési gombok zároltak;
- sikertelen visszajelzés nem mutat hamis lezárást.

## Adatkezelési határ

A munkameneti rekord csak a validált Presentation-utasítást tartalmazza. Nem
tárol felhasználói üzenetet, hangot, providerválaszt, fájltartalmat vagy
rendszerhitelesítési bizonyítékot.

## Ellenőrzés

- függő és elérhetetlen Core-státusz tesztje;
- tokenvédett HTTP státuszút;
- Dashboard helyreállítási és busy-state szerződés;
- célzott lint, production build és renderelési teszt.
