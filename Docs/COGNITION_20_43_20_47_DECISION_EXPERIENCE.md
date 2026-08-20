# COGNITION 20.43–20.47 — döntés, önellenőrzés és tapasztalat

**Állapot:** Alpha technikai alap implementálva; személyes elfogadásra vár.

## Elkészült szerződések

- `20.43 Cognitive Decision`: az opciók közül kiválasztott, bizonyíték-, cél-,
  érték- és bizonytalanságjelölt **javaslat**. Nem Policy-döntés és nem
  végrehajtható művelet.
- `20.44 Metacognition Expansion`: hiányzó bizonyíték, magas uncertainty,
  hiányzó cél/érték-vizsgálat, provider-only bizonyíték és authority-határ
  jelzése. Nem írja át a javaslatot.
- `20.45 Clarification Expansion`: célzott HU/EN visszakérdezés érték-, cél-,
  identitás-, társas authority- és bizonyítékhiány esetén.
- `20.46 Outcome Evaluation`: az elvárt és tényleges eredmény elkülönített,
  bizonyítékjelölt értékelése `success`, `partial`, `unexpected`, `failure`,
  `harmful` vagy `unknown` állapottal.
- `20.47 Experience Formation`: az eredményből és a tulajdonosi
  visszajelzésből nem kanonikus tapasztalati jelöltet képez.

## Kötelező határok

```text
Cognitive Decision != Core Decision != Policy != Operation Contract
Outcome Evaluation != automatikus tanulás
Experience Candidate != kanonikus Memory vagy Knowledge
```

Ezek a komponensek nem hagynak jóvá műveletet, nem hajtanak végre parancsot,
nem bővítenek jogosultságot, és nem írják az Alapokmányt, az identitásmagot,
a kanonikus tudást vagy memóriát.

## Következő kapcsolódási pont

A `20.48 Learning & Consolidation` kizárólag külön életciklusban emelhet egy
tapasztalati jelöltet `observed → repeated → hypothesis → supported`
állapotokon át. Kanonikus elfogadás továbbra is külön review és megfelelő
tulajdonosi/rendszerbizonyíték után történhet.
