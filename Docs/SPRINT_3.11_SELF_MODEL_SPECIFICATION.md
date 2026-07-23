# Sprint 3.11 — Self Model Foundation

**Állapot:** elkészült
**Dátum:** 2026-07-23
**Előfeltétel:** Core Architecture v0.1, Sprint 3.10 Skill Runtime

## Cél

Az ALL-is-One rendelkezzen egységes, read-only és időbélyegzett technikai
önmodellel. A modell nem filozófiai önleírás és nem új adattár: a már létező,
ellenőrizhető Core- és Runtime-források állapotát mutatja meg a forrás, az
észlelési idő és a bizonyossági állapot megőrzésével.

```text
Identity ────────┐
Configuration ───┤
Capabilities ────┤
Runtime State ───┼──→ Self Model Snapshot ───→ System Orientation Skill
Integrity ───────┘
```

## Hatókör

1. Platformfüggetlen, immutable `SelfModelSnapshot`, `SelfModelEntry` és
   státusz-szerződések.
2. Öt külön nézet: Identity, safe Configuration, Capabilities, Runtime State
   és Integrity.
3. Minden bejegyzéshez tartozik azonosítható forrás és időbélyeg; az állapot
   lehet például `observed`, `declared`, `not_configured`, `unavailable`,
   `unknown` vagy `not_implemented`.
4. Deklarált komponensleltár a jelenlegi ALL-is-One Runtime-rétegekről és
   Skill-ekről. A leltár önmagában nem integritásbizonyíték.
5. Safe Configuration nézet: csak nem titkos, nem személyes működési
   beállítások összefoglalása. Nincs abszolút útvonal, kulcs, token,
   felhasználónév vagy más személyes konfigurációs adat.
6. A Core explicit `inspect_self()` határa, valamint a System Orientation Skill
   átállítása erre az egyetlen forrásra.
7. Célzott tesztek a konfigurált, nem konfigurált, elérhetetlen és még nem
   implementált állapotokra.

## Integrity-határ

A 3.11 az Integrity nézetet és annak őszinte állapotjelzését hozza létre. Nem
ellenőrzi még fájlok hashét, manifestet, digitális aláírást vagy módosítási
eseményt. Ezek a külön következő **System Integrity Foundation** sprint
feladatai. A 3.11 ezért nem mondhatja, hogy a rendszer „hiteles” vagy
„sértetlen”; legfeljebb azt, hogy ez még nem implementált vagy ismeretlen.

## Kizárások

Nincs teljes macOS-szkennelés, vírusirtó, kártevő-minősítés, automatikus
javítás, fájltörlés, manifest/hash/aláírás-ellenőrzés, új hálózati kapcsolat,
tartós Self Model tárolás, személyes konfiguráció, felhasználói UI vagy AI
általi állapotmegállapítás.

## Készrejelentés

1. A Core READY állapotban strukturált Self Model Snapshotot készít.
2. A Snapshot minden állítása forrást és időpontot hordoz.
3. A System Orientation kizárólag a Snapshotból építkezik.
4. Nem konfigurált, ismeretlen és nem implementált állapotok nem jelennek meg
   „rendben” vagy „hiteles” állapotként.
5. A Snapshot és Skill használata nem ír RecordStore-ba, Storage-ba vagy
   döntési naplóba.
6. Célzott és teljes releváns tesztkör sikeres.
