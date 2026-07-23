# Sprint 3.12 — System Integrity Foundation

**Állapot:** elkészült
**Dátum:** 2026-07-23
**Előfeltétel:** Sprint 3.11 — Self Model Foundation

## Cél

Az ALL-is-One a saját, explicit módon kezelt futásidejű komponenseiről helyi,
ellenőrizhető integritási bizonyítékot készít és ezt a Self Model Integrity
nézetén keresztül teszi láthatóvá.

```text
Local Integrity Manifest
          ↓
SHA-256 comparison + managed-scope inventory
          ↓
Integrity evidence
          ↓
Self Model → System Orientation
```

## Hatókör

1. Versioned, non-personal local integrity manifest a kezelt ALL-is-One
   forrásokra és a kiemelt konfigurációs/alkotmányos erőforrásokra.
2. SHA-256 alapú tartalom-összehasonlítás és az explicit kezelt gyökerekben
   megjelenő, manifest nélküli fájlok jelzése.
3. Strukturált bizonyíték komponensenként: relatív útvonal, elvárt és aktuális
   digest, megfigyelési idő, technikai állapot és ember által olvasható indok.
4. A technikai állapot és a bizalmi minősítés külön kezelése.
5. A Self Model Integrity nézete és a System Orientation kizárólag az
   Integrity Service eredményét jeleníti meg.

## Kezelt hatókör

Csak az ALL-is-One saját, verziózott összetevői tartoznak ide: `Core`,
`Engine`, `Platform`, `Skills`, `Interaction`, `main.py`, a mintakonfiguráció,
`requirements.txt` és az Alkotmány. A tesztek, `.venv`, naplók, cache-ek,
felhasználói dokumentumok, Desktop, Downloads és a teljes macOS nem részei az
ellenőrzésnek.

## Állapotmodell

### Technikai állapot

- `baseline_match` — az aktuális tartalom egyezik a helyi manifesttel;
- `modified` — az olvasható fájl digestje eltér;
- `missing` — manifestben szereplő fájl hiányzik;
- `unreadable` — a fájl nem olvasható;
- `unknown` — a kezelt gyökérben olyan releváns fájl található, amely nem
  szerepel a manifestben;
- `corrupted` — maga a manifest sérült, érvénytelen vagy nem értelmezhető.

### Bizalmi minősítés

- `local` — érvényes, kizárólag helyi manifestből származó alapvonal;
- `unknown` — nincs értelmezhető helyi alapvonal.

Ez a sprint nem állít `trusted`, `publisher_signed` vagy
`community_verified` minősítést. Ezekhez későbbi kulcs-életciklus, aláírási és
Trust Network bizonyíték szükséges.

## Működési határ

Az Integrity Service felismer, indokol és jelent. Nem javít automatikusan, nem
töröl, nem ír felül, nem tölt le tartalmat és nem minősít fájlt kártevőnek.
Eltérés bizonyíték a vizsgálathoz, nem rosszindulatúsági ítélet. A szigorú
Protected Mode, Policy-döntés, jóváhagyás és végrehajtás külön későbbi réteg.

## Készrejelentés

1. A kezelt komponensekhez manifest és SHA-256 bizonyíték tartozik.
2. A rendszer külön jelzi a technikai állapotot és a bizalmi minősítést.
3. Minden eltéréshez konkrét, strukturált indok tartozik.
4. A Self Model többé nem `not_implemented` integritást jelent, hanem az
   Integrity Service tényleges eredményét mutatja.
5. Nincs automatikus javítás vagy nem kezelt fájlrendszer-szkennelés.
6. Baseline-egyezés, módosítás, hiány, olvashatatlanság, ismeretlen fájl és
   sérült manifest célzott tesztekkel ellenőrzött.
