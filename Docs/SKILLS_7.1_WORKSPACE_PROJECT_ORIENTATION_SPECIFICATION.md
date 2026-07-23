# SKILLS 7.1 — Workspace Project Orientation

**Állapot:** elkészült és ellenőrzött  
**Dátum:** 2026-07-23  
**Előfeltétel:** Core Skill Runtime, `INTERACTION 5.1`

## Cél

Egy explicit módon megadott workspace könyvtárról helyi, ellenőrizhető és
read-only projektképet készít. A Skill a fájlrendszer-metaadatokból és a
Git állapotából dolgozik; AI-provider nem szükséges hozzá.

## Bemenet

`workspace.project_orientation` kizárólag a `workspace` paraméterben
megadott, elérhető könyvtárat vizsgálhatja.

## Kimenet

- feloldott workspace-útvonal;
- Git repository, ág, tisztaság és változások száma;
- bejárt fájlok és könyvtárak száma;
- kiterjesztés-alapú technológiai jelzések;
- dokumentumok és lehetséges belépési pontok;
- figyelmen kívül hagyott technikai területek;
- közérthető, tényszerű magyar összefoglaló.

## Kizárások

- fájltartalom olvasása vagy AI-nak való továbbítása;
- írás, átnevezés, törlés vagy Git-művelet;
- automatikus javítás, diagnózis vagy ajánlás;
- nem explicit workspace feltérképezése;
- `.git`, `.venv`, cache és egyéb technikai mellékterületek bejárása.

## Készrejelentési feltételek

1. A Skill csak explicit workspace-paraméterrel indulhat.
2. A Git állapot lekérdezése read-only.
3. A kimenetből nem rekonstruálható fájltartalom.
4. A CLI-n a `skill workspace.project_orientation --workspace <útvonal>`
   paranccsal elérhető.
5. A tesztek igazolják az ignorálást, a metaadat-alapú jelentést és a
   változtatásmentes működést.

## Ellenőrzés

- Teljes projekt-tesztkör: **94 teszt sikeres**.
- A Skill tesztje igazolja, hogy a technikai mellékkönyvtárak kimaradnak,
  a jelentés nem tartalmaz fájltartalmat, és az orientáció nem módosítja a
  megadott workspace-et.
