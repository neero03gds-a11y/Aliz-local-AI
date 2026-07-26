# INTERACTION 5.12 — Local Task Surface

## Cél

A `TASKS 11.1 — Ephemeral Task Foundation` feladatai látható, egyszerűen
tesztelhető helyi felületet kapnak a loopbackes Local Web UI-ban.

## Felület és API

- `GET /api/tasks` a Core aktuális életciklusának feladatait listázza.
- `POST /api/tasks` rövid feladatcímmel és opcionális, legfeljebb tizenkét
  szöveges tervlépéssel hoz létre `planned` feladatot, `local_web` forrással.
- `POST /api/tasks/transition` kizárólag explicit felhasználói kattintásból
  állíthat `active`, `completed` vagy `cancelled` állapotot.
- A webes felület tartalmaz feladatcímet, opcionális soronkénti tervlépéseket,
  létrehozás- és frissítésgombot, valamint az adott állapothoz érvényes
  következő jelölőgombokat.

## Határok

- Nincs tartós tárolás; a Core leállításakor a lista törlődik.
- Nincs AI-kérés vagy provider-adatküldés.
- Nincs Integration-, fájl- vagy alkalmazásművelet.
- Nincs időzítő, automatikus átmenet vagy háttérvégrehajtás.
- A feladat nem ApprovedAction és nem ad jogosultságot.

## Ellenőrzés

`test_local_web.py` ellenőrzi a kezdetben üres listát, a létrehozást,
`planned → active → completed` állapotátmenetet, az opcionális tervlépések
visszaadását és az ismeretlen mezők elutasítását. A TaskService saját
életciklustesztje továbbra is külön fut.
