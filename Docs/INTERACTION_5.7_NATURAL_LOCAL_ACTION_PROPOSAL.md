# INTERACTION 5.7 — Natural Local Action Proposal

## Cél

Az ALL-is-One ne csak helyi erőforrást keressen természetes magyar kérésből,
hanem a szűk „nyisd meg” és „mutasd meg” szándékot is felismerje anélkül,
hogy pontos útvonalat, AI-providert vagy külön Action Review űrlapot kérne a
felhasználótól.

Példa:

> „Nyisd meg az ALL-is-One_Project mappát.”

## Működés

```text
természetes, helyi kérés
        ↓
determinista Core-útvonal
        ↓
PLATFORM 1.7 név szerinti, read-only jelöltkeresés
        ↓
egy vagy több pontos Finder-választógomb
        ↓
felhasználói kattintás
        ↓
Core-javaslat → egyszer használható ApprovedAction → macOS Integration
```

A kattintás csak az adott, a válaszban látható cél Finderben való
megmutatására ad explicit jóváhagyást. A rendszer nem választ helyetted, és a
keresési kérés önmagában nem indít műveletet.

## Támogatott, szűk nyelvi formák

- `nyisd meg …`
- `nyisd ki …`
- `mutasd meg …`
- `… nevű mappát nyisd meg`
- `… nevű mappát mutasd meg`

Az előző, csak kereső formák (`keresd meg`, `keress rá`, `találd meg`, `hol
van`) változatlanul működnek.

## Biztonsági és architekturális határok

- A felismerő determinisztikus és csak név alapján keres; nem értelmez
  útvonalat, fájltartalmat vagy általános utasítást.
- Nincs AI-hívás, modellválasztás vagy távoli adatküldés.
- A rendszer továbbra sem nyit dokumentumot, nem indít alkalmazást, nem ír és
  nem töröl.
- A Platform a jelölteket szolgáltatja; a Core route-ol; az Interaction a
  látható választ adja; a meglévő macOS Use Integration csak Core által
  kiadott, egyszer használható jóváhagyással fut.

## Személyes teszt

2026-07-25-én a Local Web UI-ban sikeres volt:

1. `Nyisd meg az ALL-is-One_Project mappát.` — több jelölt, pontos Finder
   választás, látható végrehajtás.
2. `Mutasd meg az ALL-is-One nevű mappát.` — a tágabb névhez három jelölt
   jelent meg; a rendszer nem választott vagy nyitott meg automatikusan.

## Következő határ

Dokumentum megnyitása és felismert alkalmazás indítása külön, célhoz illő
Core-javaslatot és Integration-műveletet igényel. Nem része ennek a sprintnek.
