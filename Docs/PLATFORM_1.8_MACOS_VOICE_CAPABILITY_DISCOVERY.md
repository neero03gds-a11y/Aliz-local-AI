# PLATFORM 1.8 — macOS Voice Capability Discovery

**Állapot:** helyi implementáció és tesztelés alatt
**Dátum:** 2026-07-26

## Cél

A Platform kizárólag a macOS natív hangképességeit fordítja strukturált,
ellenőrizhető tényekké a Core számára. Nem értelmezi a felhasználói mondatot,
nem dönt és nem indít hangműveletet.

## Jelenlegi tények

- a rendszer ellenőrzi, elérhető-e a macOS beépített `say` beszédkimenete;
- a rendszer csak olvasással lekéri a telepített macOS beszédhangok nevét,
  nyelvét és a rendszer által adott mintamondatát;
- jelzi, hogy a natív Speech keretrendszer a rendszeren elérhető-e;
- külön jelöli, hogy a beszédfelismerés még nincs integrálva;
- a Discovery nem kér mikrofonengedélyt, nem rögzít hangot és nem szólal meg;
- nincs háttérfigyelés vagy folyamatos hallgatás.

## Core-képességek

A Discoveryből két, különálló Capability jelenik meg:

- `speech_output`: csak akkor elérhető, ha a natív `say` parancs tényleg jelen van;
- `speech_input`: a jelenlegi sprintben nem elérhető, mert nincs még beszédfelismerési végrehajtó.

Az ALL-is-One helyi alapértelmezett hangja `Tünde (Premium)`, ha ez a hang a
Machen telepítve van. Ez nem írja át a Mac rendszerhangját. Ha a hang egy másik
Machen hiányzik, a rendszer biztonságosan `system_default` értékre esik vissza.
A későbbi felületből adott felhasználói választás csak az ALL-is-One
felolvasására vonatkozik.

## Szándékosan későbbre hagyva

1. látható mikrofon indítás/leállítás és a macOS engedélykérése;
2. felismert szöveg szerkeszthető mezőbe helyezése;
3. Core által felügyelt, felhasználó által bekapcsolható felolvasás;
4. érzékeny tartalom hangos kimondásának Policy-szabálya;
5. hangparancs → AI-szándékfordítás → Core-javaslat lánc.

Ez a sorrend biztosítja, hogy a hang a meglévő Core- és Security-határokon
belül növekedjen, ne önálló megkerülési út legyen.
