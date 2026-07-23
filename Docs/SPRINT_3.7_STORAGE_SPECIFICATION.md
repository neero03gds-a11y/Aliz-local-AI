# Sprint 3.7 — Encrypted Local Storage and Recovery Foundation

**Állapot:** megvalósított első változat  
**Dátum:** 2026-07-23  
**Előfeltétel:** Core Architecture v0.1, Sprint 3.2–3.6

## Cél

A 3.7 létrehozza az ALL-is-One első tartós Storage Service-ét. A szolgáltatás üzleti rekordokat fogad, titkosított és integritásvédett helyi adattárban őrzi őket, majd ellenőrizhető állapotot szolgáltat a Core-nak. A Core nem fájlt, adatbázist vagy Keychaint kezel.

```text
Core
    ↓
Storage Service API
    ↓
Storage Adapter
    ↓
platformos kulcstár + titkosított helyi adattár
```

## Hatókör

1. Platformfüggetlen Storage Service szerződés: megnyitás, lezárás, rekordok mentése, betöltése, törlése, lekérdezése és állapotjelentés.
2. Az első macOS Storage Adapter: helyi kulcstári adapter és titkosított, önazonosító adattár.
3. A `PERSISTENT` és `UNTIL_DELETED` Memory- és Knowledge-rekordok, valamint kifejezetten tartósnak jelölt State-rekordok menthetők.
4. `SESSION` rekordok nem kerülnek lemezre; `TEMPORARY` rekord csak érvényes lejárattal tárolható.
5. Adattár-verzió, integritásellenőrzés, atomikus írás, ellenőrzött migrációs határ és Protected Mode.
6. Generikus helyreállítási alap: a tároló és a hozzá tartozó kulcshivatkozás új környezetben ellenőrizhetően visszaállítható legyen. Nem valósít meg öröklést, tulajdonosváltást vagy automatikus helyreállítást.
7. Tesztek normál működésre, hibás kulcsra, sérült adattárra, félbeszakított írásra, lejáratra és migrációs rollbackre.

## Architektúrális döntések

### Storage mint szolgáltatás

A Storage Service az adatok technikai életciklusának gondnoka: a titkosítás, integritás, formátumverzió, lejárat érvényesítése, biztonságos írás és későbbi migráció a felelőssége. Nem dönt önállóan arról, hogy milyen személyes adatot kell megtartani, ki férhet hozzá, vagy mely feladat engedélyezett; ezek a Core, az Identity, Security és a későbbi Policy réteg felelősségei.

### Capability-határ

Későbbi Skillek vagy agentek nem nyithatnak közvetlenül adattárat. Csak a Core által engedélyezett, konkrét Storage-műveletet kérhetnek. A 3.7 a Storage Service végrehajtási határát teremti meg; teljes agent capability-kiosztás nem része a sprintnek.

### Adattár állapotai

- `UNINITIALIZED`: még nincs létrehozott helyi adattár vagy kulcshivatkozás; személyes konfiguráció nélküli fejlesztési/első indítási állapot.
- `READY`: az adattár megnyitható, ellenőrzött és írható.
- `PROTECTED`: az adattár vagy kulcs nem ellenőrizhető; a Storage nem ír, nem migrál és nem javít automatikusan.
- `CLOSED`: a szolgáltatás szabályosan lezárult.

Protected Mode-ban csak egy későbbi, kifejezetten engedélyezett és jóváhagyott export vagy helyreállítási folyamat olvashat ellenőrizhető rekordot. A 3.7 nem biztosít automatikus exportot.

### Adatminimalizálás és tartósság

Csak folytonosságot igénylő rekordok kerülhetnek lemezre. Futó Task, cache, AI-kontextus, Session-adat és nyers diagnosztikai adat nem része az első adattárnak.

### Helyreállítás

A helyreállítás célja nem pusztán adatok visszamásolása, hanem a tárolóhoz tartozó digitális identitás folytonosságának ellenőrizhető helyreállítása. Központi szolgáltató nélkül, előzetesen előkészített helyreállítási anyag nélkül a korábbi folytonosság nem állítható vissza.

## Kizárások

Nem része a sprintnek: felhőmentés, távoli Vault, több adattár/Vault, több tulajdonos, öröklés, tulajdonosváltás, biometria, Secure Enclave-kötelezettség, AI-beszélgetésarchívum, teljes audit-rendszer, agent- vagy Skill-végrehajtás, automatikus javítás, blokklánc és hálózati szinkronizáció.

## Készrejelentés

A sprint akkor kész, ha:

1. a Core Storage Service-en keresztül, fájlismeret nélkül kezel tartós rekordokat;
2. a macOS adapter Keychainben tárolt adatkulccsal nyit és zár titkosított helyi adattárat;
3. egy módosított, sérült vagy nem megfelelő kulccsal nyitott adattár `PROTECTED` állapotba kerül és nem írja felül az eredetit;
4. a biztonságos írás nem hagy félkész fő adattárat;
5. a tartóssági szabályok és lejáratok érvényesülnek;
6. az adattár formátuma önazonosítható és verziózott;
7. a migráció előbb ellenőrzött új példányt készít, sikertelenségnél pedig a korábbi példány érintetlen marad;
8. minden fenti viselkedést célzott teszt igazol.

## Kapcsolódó dokumentumok

- [Core Architecture v0.1](CORE_ARCHITECTURE_v0.1.md)
- [Security Foundation fenyegetési modell](SECURITY_FOUNDATION_THREAT_MODEL.md)
- [Adat- és memóriakezelési szabályzat](DATA_AND_MEMORY_POLICY.md)
- [macOS Storage Adapter technikai terv](MACOS_STORAGE_ADAPTER_TECHNICAL_PLAN.md)
