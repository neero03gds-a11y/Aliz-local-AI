# TASKS 11.1 — Ephemeral Task Foundation

**Állapot:** helyi ellenőrzésre kész; Git-rögzítés előtt
**Dátum:** 2026-07-26

## Cél

A Core elkülönítve tudjon kezelni egy explicit felhasználói célt mint
feladatot, anélkül hogy a feladat önmagában AI-hívást, időzítést, automatizmust
vagy Integration-végrehajtást jelentene.

## Jelenlegi életciklus

```text
planned
   ↓
active
   ├── completed
   └── cancelled
```

A feladat címet, forrást és legfeljebb tizenkét rövid tervlépést hordozhat. A
Core explicit módon hozza létre és váltja az állapotát; a nyelvi modell nem
írhatja vagy zárhatja le.

## Szigorú korlátok

- A lista csak az aktuális Core-életciklusban él.
- Core leállításakor a feladatok törlődnek.
- Nincs időzítés, háttérfutás, eseményfigyelés vagy automatizált lépés.
- Nincs provider- vagy felhőmemória.
- A feladat nem ApprovedAction és nem jogosultság.

## Réteghatár

```text
Felhasználói cél
  -> későbbi Interaction Task Surface
  -> Core TaskService (helyi állapot)
  -> későbbi, külön Policy + Approval szerinti művelet
```

Egy későbbi Interaction-sprint mutatja majd ezt a Web UI-ban. A későbbi
MEMORY 9.x dönt arról, hogyan lehet feladatot tartósan, felülvizsgálhatóan és
törölhetően megőrizni; ezt a foundation szándékosan nem előlegezi meg.
