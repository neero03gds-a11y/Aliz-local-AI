# INTERACTION 5.2 — Session Foundation

**Állapot:** újranyitva élő tesztmegállapítás miatt
**Történeti hivatkozás:** Sprint 3.14
**Dátum:** 2026-07-23
**Előfeltétel:** `INTERACTION 5.1`, `CORE 3.7`, `SECURITY 4.4`

## Cél

Az ALL-is-One első saját, ellenőrizhető hangú, rövid életű helyi
beszélgetési munkamenete. A Core a munkamenet gazdája: bemutatkozik, jelzi a
saját állapotát, nyilvántartja az átmeneti párbeszédet és egyértelműen jelöli,
ha egy helyi AI-provider fogalmazta meg a választ.

```text
Local CLI Session
        ↓
Core Session Boundary
        ├── Core-authored introduction
        ├── temporary context
        └── explicit provider attribution
                ↓
        Local AI Provider
```

## Alapelv

> Az ALL-is-One nem az AI-modellnek adja ki magát. Saját identitását és
> aktuális állapotát a Core és a Self Model szolgáltatja; a provider csak
> megjelölt, átmeneti szövegalkotó közreműködő.

## Hatókör

1. Core által birtokolt, kizárólag memóriabeli munkamenet megnyitása,
   folytatása és lezárása.
2. Core-authored bemutatkozás az aktuális Core- és Integrity-állapot rövid,
   bizonyítható jelölésével.
3. Explicit provider- és modellválasztás minden munkamenet nyitásakor.
4. Korlátozott méretű, csak az aktív sessionben élő beszélgetési kontextus.
5. Provider-válasz egyértelmű `AI-generated via <provider>/<model>` jelölése.
6. Local CLI REPL: `session <provider-id> <model> [--diagnostic]`; kilépés:
   `/exit`, `/quit`, `exit` vagy `quit`.
7. A Core leállításakor az aktív sessionök és üzeneteik eldobása.

## Biztonsági és adatvédelmi határ

- A session nem hoz létre Memory-, Knowledge-, State- vagy Storage-rekordot.
- Nincs felhasználói profil, hitelesítés, biometria, távoli kapcsolat vagy
  automatikus megosztás.
- A CLI kizárólag Core publikus session-szerződést hív; nem éri el közvetlenül
  a providert, Platformot, Securityt vagy Storage-t.
- A provider rövid, szerep- és eredetjelölő kontextust kap, de ez nem az
  ALL-is-One identitásának helyettesítője, és nem ad a modellnek Core- vagy
  rendszerjogosultságot.
- Nincs Skill indítás, tool calling, fájlművelet, döntés vagy végrehajtás.

## Kizárások

Nincs tartós beszélgetési előzmény, memóriajóváhagyási folyamat, több
felhasználó, session-visszaállítás, Web UI, mobilkliens, streaming, automatikus
provider-választás vagy az AI válaszának igazságként kezelése.

## Készrejelentés

1. A munkamenet indításakor az ALL-is-One saját, Core-eredetű bemutatkozása
   jelenik meg.
2. Minden modellválasz jelzi a providert, modellt és `AI_GENERATED` eredetét.
3. Session-zárás vagy Core-leállítás után az ideiglenes üzenetek nem érhetők
   el.
4. A CLI végponttól végpontig csak a Core session-határán keresztül működik.
5. Célzott, teljes releváns és élő helyi teszt igazolja a működést.

## Megvalósítási eredmény

- A `Core.interaction_session` tartja az aktív sessiont és legfeljebb hat
  ideiglenes üzenetnyi kontextust; ez Core-leállításkor vagy session-záráskor
  eldobódik.
- A Core által írt bevezető a saját Runtime- és Integrity-állapotára hivatkozik
  és nem tulajdonítja magának az AI által generált tartalmat.
- A Local CLI `session` REPL-je kizárólag Core publikus session-műveleteket
  használ; a providerhez nem kapcsolódik közvetlenül.
- A célzott tesztek, a 66 tesztes releváns teljes kör és egy helyi
  `ollama/gemma3:4b` élő session-próba sikeres volt.

## Élő tesztmegállapítás — javítás szükséges

Az interaktív helyi teszt igazolta a session-életciklust és az AI-válaszok
eredetjelölését, de feltárt egy hiányzó határt: a provider csak a szerep- és
eredetjelölő instrukciót, valamint az átmeneti párbeszédet kapta meg. Nem kapta
meg a Core által hitelesen ismert, minimális ALL-is-One önleírást.

Következmény: amikor a felhasználó az ALL-is-One-ról kérdezett, a Gemma nem
tudott hitelesen válaszolni, és helyesen jelezte, hogy ezt az entitást nem
ismeri. A rendszer nem pótolhatja ezt modell által kitalált identitással.

### Rögzített javítási irány

1. A Core állítson elő rövid, forrásjelölt `Session Context` objektumot a
   Self Modelből és az aktív Alkotmány-referenciából.
2. Csak az ellenőrizhető, a beszélgetéshez szükséges tények kerülhetnek bele:
   például rendszerazonosító, alkotmányos verzió, aktuális Core- és
   Integrity-állapot, elérhető képességek és a provider saját szerepe.
3. Nem kerülhet bele teljes Alkotmány-szöveg, személyes konfiguráció,
   titok, napló, tartós memória vagy nem ellenőrzött állítás.
4. A provider továbbra sem ALL-is-One; a válasz `AI_GENERATED` eredete mindig
   látható marad.
5. A javítás után új élő teszt ellenőrzi, hogy az ALL-is-One-ról feltett
   kérdésre a provider a Core által adott tényekből, nem saját találgatásból
   válaszol.
