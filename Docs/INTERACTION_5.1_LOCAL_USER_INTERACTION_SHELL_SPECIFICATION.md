# INTERACTION 5.1 — Local User Interaction Shell

**Állapot:** elkészült
**Történeti hivatkozás:** Sprint 3.13
**Dátum:** 2026-07-23
**Előfeltétel:** `CORE 3.7`, `SECURITY 4.4`

## Alapelv

> Az Interaction réteg nem dönt, nem értelmez és nem automatizál. Feladata
> kizárólag a felhasználó és a Core közötti biztonságos kommunikáció.

Az első Local CLI Adapter referenciaimplementáció. Nem a terminál a Core
szerződése: egy későbbi Desktop, Web vagy Voice adapter ugyanazt a
felületfüggetlen User Interaction Contractot használhatja.

```text
Local CLI Adapter ─┐
Future Web Adapter ├──→ User Interaction Contract ───→ Core public boundary
Future UI/Voice ───┘
```

## Hatókör

1. Immutable, felületfüggetlen `UserInteractionRequest` és
   `UserInteractionResponse` szerződések.
2. A Core egyetlen explicit belépési pontja a három támogatott kéréshez:
   rendszerállapot, explicit read-only Skill és explicit egyfordulós AI-kérés.
3. Local CLI Adapter az alábbi parancsmodellel:

   ```text
   all-is-one status [--diagnostic]
   all-is-one skill <skill-id> [--diagnostic]
   all-is-one ai <provider-id> <model> <text> [--purpose <purpose>] [--diagnostic]
   ```

4. Human View: rövid, közérthető állapot vagy eredmény.
5. Diagnostic View: strukturált, forrásjelölt Core-válasz részletes adatokkal.

## Biztonsági és adatvédelmi határ

- Az Interaction kizárólag a Core publikus szerződéseit hívhatja.
- Nem hívhat közvetlenül Platform-, Security-, Storage- vagy provider-API-t.
- Skill kizárólag explicit azonosítóval és a meglévő read-only Skill Runtimeon
  keresztül futtatható.
- AI-kérés explicit provider- és modellazonosítót igényel; nincs automatikus
  kiválasztás, rejtett kontextus vagy beszélgetési memória.
- Nem jön létre tartós session, felhasználói profil, kommunikációs előzmény,
  automatikus művelet, fájlírás, rendszerparancs vagy távoli kapcsolat.

## Kizárások

Nincs interaktív chatfolyam, GUI, Web UI, hang, mobilalkalmazás, tool calling,
agent, automatikus Skill-router, jóváhagyás elfogadása vagy végrehajtási
parancs. A CLI nem azonosít felhasználót; kizárólag helyi fejlesztői
referenciaadapter.

## Készrejelentés

1. Ugyanaz a Core-szerződés használható terminálos és későbbi adapterből.
2. A CLI nem tartalmaz üzleti döntést és nem ér el tiltott alsóbb réteget.
3. A három explicit kérés Human és Diagnostic nézetben is tesztelt.
4. Hibás parancs, ismeretlen Skill, nem elérhető provider és hiányzó modell
   egyértelmű, nem végrehajtó választ ad.
5. A teljes releváns tesztkör sikeres.

## Megvalósítási eredmény

- A `Core.user_interaction` felületfüggetlen, immutable request/response
  szerződést és kizárólag a Core publikus határain át működő szolgáltatást ad.
- Az `Interaction.local_cli` referenciaadapter a `status`, `skill` és `ai`
  parancsokat Human vagy Diagnostic nézetben jeleníti meg.
- A Core, Engine, Platform, Security, Storage és provider felelősségi határai
  változatlanok maradtak; a CLI nem ér el alsóbb réteget közvetlenül.
- A releváns automatikus tesztkör 63 teszttel sikeres, és a helyi élő
  `main.py status` útvonal is ellenőrzött.
