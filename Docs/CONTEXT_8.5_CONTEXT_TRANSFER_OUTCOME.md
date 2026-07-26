# CONTEXT 8.5 — Context Transfer Outcome Transparency

**Állapot:** helyi ellenőrzésre kész; Git-rögzítés előtt
**Dátum:** 2026-07-26

## Cél

Az egyszer használható Task Context Review életciklusa ne legyen félreérthető.
A felhasználó a Human View-ban is lássa, ha a Core az előkészített Workspace
Context Packet egy AI-kéréshez valóban felhasználta, és a távoli küldés
jóváhagyásának hiánya ne fogyassza el a reviewt.

## Szabály

Távoli provider és Context Review esetén:

```text
nincs explicit remote consent
    -> nincs provider-kérés
    -> a Context Review nem fogy el
    -> egyértelmű, emberi hibaüzenet

explicit remote consent
    -> Context Review provider–modell egyezésének ellenőrzése
    -> egyszeri felhasználás
    -> provider-kérés a meglévő Remote Provider Security határon át
```

Helyi provider esetén a review a megfelelő provider–modell párral közvetlenül
felhasználható; a pack ettől még nem válik tartós memóriává.

## Láthatóság

Sikeres vagy sikertelen, de már elindított Contextes AI-kérés után a Human
View egy rövid előtaggal jelzi:

> Az ellenőrzött Workspace Context Pack erre az egyetlen AI-kérésre
> felhasználásra került.

A diagnosztika `task_context_review_consumed` mezője csak a ténylegesen
elfogyasztott reviewt jelöli. Ez nem bizonyítja egy távoli modell tartós
memóriáját; csak az ALL-is-One saját, egyszeri átadási döntését és annak
életciklusát írja le.

## Korlátok

- Nem naplózunk packértékeket vagy üzenettartalmat tartósan.
- Nem teszünk próbálkozásból implicit remote consentet.
- Providerhiba után a már elküldésre előkészített review egyszeri marad;
  új próbához új Context Review kell.
