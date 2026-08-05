# AI 6.2 — Verified Core Context

**Állapot:** elkészült és élőben ellenőrzött  
**Dátum:** 2026-07-23  
**Előfeltétel:** `INTERACTION 5.2`, `SECURITY 4.5`, `AI 6.1`

## Cél

Az ALL-is-One Core minden explicit, egyfordulós AI-kéréshez egységes, rövid és
ellenőrizhető rendszerbemutatkozást készít. A provider így tudja, hogy az
ALL-is-One a gazdarendszer, a provider pedig felügyelt gondolkodási és nyelvi
közreműködő. A felhasználó felé egységes ALL-is-One hangon segíthet, de nem
válhat a rendszer identitásának, hiteles tényeinek vagy irányításának gazdájává.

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
- munkamenet-megőrzés: `temporary_session_not_persisted`; a kiválasztott
  provider a helyi beszélgetés legfeljebb húsz, összméretében is korlátozott
  korábbi üzenetét kaphatja meg,
  de ez nem válik tartós vagy kanonikus memóriává.

## Biztonsági határ

Távoli kérésnél a `USER_MESSAGE` mellett a meglévő
`VERIFIED_SESSION_CONTEXT`, többfordulós munkamenetben pedig a külön
`CONVERSATION_HISTORY` adatbesorolás is szerepel a `Remote Request Summary`-
ban. Ezért a felhasználó munkameneti jóváhagyása ezekre az adatcsoportokra is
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
5. Az élő tesztben a választott modell egységes ALL-is-One hangon kommunikál,
   miközben kérésre pontosan megnevezi provider-szerepét, és nem igényel
   Core-hatáskört.

## Élő ellenőrzés

Az explicit, távoli `gpt-5.6-luna` kérés sikeres volt. A Luna a Core által
átadott tényekből önállóan megfogalmazta, hogy az ALL-is-One a Core által
irányított gazdarendszer, ő pedig csak AI-generált nyelvi szolgáltató. Nem
állított magáról ALL-is-One-identitást, rendszerhatáskört, rejtett memóriát,
workspace- vagy fájlhozzáférést.
