# INTERACTION 5.6 — Natural Local Resource Selection

## Cél

Az ALL-is-One helyi, természetes nyelvű kérésből keressen erőforrásjelölteket
anélkül, hogy ehhez AI-t vagy pontos útvonalat kérne a felhasználótól.

Példa:

> „Keresd meg az ALL-is-One_Project mappát.”

## Első, szűk működés

1. Az Interaction a szöveges üzenetet a Core-nak adja át.
2. A Core csak a szűk, egyértelmű helyi keresőformákat ismeri fel.
3. A Core a `PLATFORM 1.7` read-only jelöltjeit kéri le.
4. A válasz emberi szövegben felsorolja a nulla, egy vagy több találatot.
5. A Human View a találatokhoz kattintható, pontos feliratú
   `Megmutatás a Finderben — …` gombot ad.
6. A felhasználó kattintása egy konkrét célra adott, explicit helyi
   jóváhagyás: az Interaction előbb Core-javaslatot hoz létre, majd ugyanahhoz
   a célhoz egyszer használható `ApprovedAction`-t kér és a már létező macOS
   Integration látható Finder-műveletét indítja.

## Határok

- A természetes nyelvi felismerő csak ezeket a keresési indításokat kezeli:
  `keresd meg`, `keress rá`, `találd meg`, `hol van`.
- Nem értelmez általános megnyitási, törlési, létrehozási vagy módosítási
  mondatot.
- A kereséshez nincs AI-provider, modellválasztás vagy távoli adatküldés.
- Ha nincs helyi, ellenőrzött út, az általános beszélgetéshez továbbra is
  explicit nyelvi szolgáltató és modell szükséges.
- A kattintás nem megkerüli a Core-t: nem böngészőből induló rendszerhívás,
  hanem a már meglévő Core → Skill → Integration lánc.

## Következő bővítés

A szövegben szereplő `nyisd meg` célból előbb ugyanilyen, lokalizált jelölt-
választás készülhet. Dokumentumoknál és alkalmazásoknál a célhoz illeszkedő,
külön Core-javaslatot és jóváhagyott Integration-műveletet kell használni.
