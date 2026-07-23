# AI 6.2 — Verified Core Context

**Állapot:** elkészült és élőben ellenőrzött  
**Dátum:** 2026-07-23  
**Előfeltétel:** `INTERACTION 5.2`, `SECURITY 4.5`, `AI 6.1`

## Cél

Az ALL-is-One Core minden explicit, egyfordulós AI-kéréshez egységes, rövid és
ellenőrizhető rendszerbemutatkozást készít. A provider így tudja, hogy az
ALL-is-One a gazdarendszer, ő pedig csak nyelvi szolgáltató; nem válhat a
rendszer identitásává vagy irányítójává.

## Átadható kontextus

### Verified System Facts

- `host_system: ALL-is-One`;
- `system_role: Core-governed digital assistant system`;
- az aktív Alkotmány verziója;
- a Core irányítási határa: identitás, szabályok, jóváhagyások és a kanonikus
  helyi állapot a Core felelőssége.

### Verified Session Facts

- explicit provider és modell;
- adatút: `local` vagy `remote`;
- memória-megosztás: `not_shared`;
- workspace-megosztás: `not_shared`;
- munkamenet-megőrzés: `one_turn_not_persisted`.

## Biztonsági határ

Távoli kérésnél a `USER_MESSAGE` mellett a meglévő
`VERIFIED_SESSION_CONTEXT` adatbesorolás is szerepel a `Remote Request
Summary`-ban. Ezért a felhasználó explicit jóváhagyása mindkét adatcsoportra
kiterjed. A diagnosztika tartalommentesen megmutatja a System Facts és Session
Facts értékeit.

## Kizárások

- teljes Alkotmány-szöveg automatikus átadása;
- személyes adat, felhasználói identitás vagy helyadat;
- Memory, Knowledge, State, fájl, workspace, projekt vagy kulcs átadása;
- felhős beszélgetési állapot, `previous_response_id` vagy tartós Session;
- automatikus provider-, modell- vagy kontextusválasztás;
- a providernek adott rendszerjogosultság vagy döntési hatáskör.

## Teljes Alkotmány

Az Alkotmány az ALL-is-One nyilvános identitás- és értékdokumentuma. A teljes
szöveg csak explicit felhasználói kérésre vagy külön jóváhagyott alkotmányos
elemzéshez adható át providernek. Nem titok, de nem is része minden kérés
szükséges minimális kontextusának.

## Készrejelentési feltételek

1. A Core állítja elő a kontextust; az Interaction és a provider nem talál ki
   rendszerállításokat.
2. A System Facts és Session Facts külön ellenőrizhetők.
3. Távoli kérés jóváhagyás nélkül nem indul el; jóváhagyáskor a diagnosztika
   jelzi a context-adatosztályt.
4. A helyi tesztek igazolják a kontextus tartalmát és a távoli jóváhagyási
   adatútvonalat.
5. Az élő tesztben a választott modell egyértelműen meg tudja különböztetni
   magát az ALL-is-One-tól, miközben a rendszert helyesen azonosítja.

## Élő ellenőrzés

Az explicit, távoli `gpt-5.6-luna` kérés sikeres volt. A Luna a Core által
átadott tényekből önállóan megfogalmazta, hogy az ALL-is-One a Core által
irányított gazdarendszer, ő pedig csak AI-generált nyelvi szolgáltató. Nem
állított magáról ALL-is-One-identitást, rendszerhatáskört, rejtett memóriát,
workspace- vagy fájlhozzáférést.
