# INTERACTION 5.4 — Natural-language Core Query Routing

**Állapot:** megvalósítva és tesztelve

## Cél

A természetes nyelvű, szűken meghatározott ALL-is-One rendszerkérdések ne egy
AI-providerhez kerüljenek, hanem hiteles, helyi Core-forrásból kapjanak
választ.

## Megvalósított útvonalak

- ALL-is-One/rendszer + képesség vagy „mit tud” → `system.orientation` Skill;
- ALL-is-One/rendszer + állapot/státusz → Self Model / Integrity státusz;
- ALL-is-One/rendszer + provider/modell kérdés → Core által szolgáltatott
  provider- és modellválaszték.

Az útválasztó szándékosan determinisztikus és szűk. Kétértelmű kérdés nem
válik automatikusan rendszerkérdéssé: az explicit AI-kérés marad.

## Biztonsági határ

```text
Felhasználói rendszerkérdés
        ↓
Interaction 5.4 router
        ↓
Core / Self Model / Skill Runtime / Provider boundary
        ↓
Hiteles helyi válasz
```

Ezen az úton nincs AI-hívás, nincs távoli adatküldés és nincs automatikus
végrehajtás. AI később csak a már hitelesen előállított válasz megfogalmazását
kaphatja meg, külön erre épített szerződésen.

## Kizárások

- általános nyelvértés vagy szabad szöveges agent;
- beszélgetési memória;
- fájl-, workspace- vagy műveleti kérés automatikus felismerése;
- AI-alapú, nem ellenőrizhető intentbesorolás.

## Ellenőrzés

A célzott teszt igazolja, hogy „Milyen képességei vannak az ALL-is-One
rendszernek?” kérdésnél a `system.orientation` Skill fut, az AI-provider pedig
nem kap hívást.
