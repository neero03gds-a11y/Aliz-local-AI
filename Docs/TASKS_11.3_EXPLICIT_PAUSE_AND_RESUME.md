# TASKS 11.3 — Explicit Task Pause and Resume

**Állapot:** helyi implementáció és célzott teszt kész; Git-rögzítés előtt

## Cél

Az explicit helyi feladat akkor is megőrizhető legyen, ha a felhasználó
átmenetileg nem kíván vele foglalkozni. A szünet nem automatizálás, nem
időzítő és nem rendszerszintű vagy macOS-munkamenet zárolás.

## Életciklus

```text
planned → active → paused → active → completed
                    └──────────────→ cancelled
```

- `paused` állapotból a feladat nem lehet közvetlenül `completed`;
- előbb explicit `active` folytatás szükséges;
- `completed` és `cancelled` továbbra is végállapot;
- minden átmenet a meglévő Core `TaskService` útján, a titkosított kanonikus
  `task.v1` rekord frissítésével történik, ha Storage rendelkezésre áll.

A célzott tárolási teszt ellenőrzi, hogy a `paused` állapot Core-újraindítás
után is változatlanul visszaáll.

## Felületi irány

A Local Web UI fejlesztői referencia marad, nem termékfelület. A szüneteltetés
első valódi kezelője a saját Dashboard lesz. A későbbi mobilalkalmazás csak a
hitelesített Communication és VPN-határon át kérhet ilyen állapotváltást.

## Következő lépés

A későbbi eredményrögzítés, határidő és több lépéses automatizálás önálló
Task/Automation/Policy fejlesztés lesz. A szüneteltetés önmagában nem ad
végrehajtási vagy ütemezési jogosultságot.
