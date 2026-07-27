# TASKS 11.1 — Persistent Task Foundation

## Cél

Az explicit, Core-owned feladatok a Core újraindítása után is megmaradhatnak,
de továbbra sem jelentenek végrehajtási, AI-, időzítési vagy automatizálási
jogot.

## Határ

- A feladat egy cím, megnevezett forrás, legfeljebb tizenkét rövid lépés és
  `planned → active → completed/cancelled` életciklus.
- Tartósítás csak akkor aktív, ha a már megnyitott, Core által kezelt
  titkosított helyi Storage és a konfigurált helyi tulajdonos elérhető.
- A rekord `task.v1` StateRecord, privát, `UNTIL_DELETED` retentionnel;
  nem kerül providerhez, Context Packbe vagy munkaterület-fájlba.
- A Core indításakor a szolgáltatás kizárólag a pontos, verziózott rekordokat
  állítja vissza. Sérült, duplikált vagy a task-id-vel nem egyező rekord
  nem válik csendben használható feladattá.
- Ha nincs elérhető Storage, a feladatlista továbbra is csak az aktuális
  Core-életciklusban él.

## Kifejezetten nincs benne

- háttérmunka, ütemezés vagy automatikus folytatás;
- fájl-, alkalmazás- vagy hálózati művelet;
- provider-memória vagy beszélgetési előzmény;
- feladatok implicit törlése Core-leállításkor.

## Ellenőrzés

`test_task_service.py` lefedi a létrehozás → állapotváltás → tároló
újranyitása → visszaállítás útvonalat. Az ellenőrzés nem igényel hálózatot,
GUI-t vagy loopback Web UI-portot.

## Következő határ

A tartós lista még nem feladatvégrehajtás. A `TASKS 11.2` a Core szintjén
lehetővé teszi a feladat tulajdonos által kezdeményezett végleges eltávolítását
a Core-listából és a titkosított tárolóból. A Local Web UI erre épülő,
külön megerősítéses áttekintése a jelenlegi helyi Interaction-munka része.
Az `AUTOMATION 12.x` csak külön Policy- és Operation Contract-alapon épülhet rá.
