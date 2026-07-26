# CONTEXT 8.3 — Explicit Task Context Review

**Állapot:** helyi Core-alap, felületi bekötésre vár

## Eredmény

A Core a `TaskContextPack` számára rövid életű, egyszer használható
`TaskContextReview` objektumot tud készíteni. A review mindig konkrét
providerhez és modellhez kötődik.

## Követelmények

- a pack csak nem érzékeny tényeket tartalmazhat;
- review csak explicit provider- és modellválasztással jöhet létre;
- a jóváhagyásnak ugyanazt a providert és modellt kell megneveznie;
- a review öt perc után lejár;
- elfogyasztás után nem használható ismét;
- a Core leállításakor minden függő review törlődik.

## Fontos határ

Ez a review **nem adatküldés**. Nem épít átadható Context Packot automatikusan,
nem módosítja az AI-kérést, és nem kerüli meg a Remote Provider Security
egyszeri, adat-osztály szerinti jóváhagyását.

## Miért nincs még Web UI-gomb?

A böngésző nem gyárthat saját maga Core-tényeket. Előbb kijelölt, hiteles
forrás kell — például egy külön, user által indított Workspace Orientation
eredmény — amelyből a Core pontosan meg tudja mondani, milyen tényeket ajánl
fel átadásra. Enélkül egy UI-gomb csak látszólag lenne biztonságos.

## Következő külön feladat

`CONTEXT 8.4 — Verified Context Source Selection`:

1. egy read-only Skill eredményéből a Core kiválaszt egy szűk, nem érzékeny
   ténylistát;
2. a felület ezt tényleges értékekkel, forrással és cél-providerrel mutatja;
3. az explicit review után a megfelelő, helyi vagy távoli adatküldési policy
   ellenőrzi a packot;
4. csak ezután kerülhet a pack az egyetlen AI-kéréshez.
