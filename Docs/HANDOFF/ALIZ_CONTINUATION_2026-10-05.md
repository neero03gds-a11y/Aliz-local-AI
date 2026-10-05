# Alíz — helyi mentés és folytatás, 2026-10-05

A felhasználó a keret fogyása miatt itt kérte a munka helyi mentését és
lezárását. Most nem indul további fejlesztés, licencaudit vagy letöltés.

## Munkapéldány

- Valódi kódrepó: `/Users/szabogabor/ALL-is-One_Project`.
- Fejlesztési ág: `codex/aliz-domain-scaffold`; kiindulás: `bcf2a818`.
- A `/Users/szabogabor/Documents/ALL-is-One_Project` külön könyvtár;
  nem az implementáció munkapéldánya.
- Csak helyi Mac-munka. Nincs push, main-egyesítés vagy Windows/Linux-másolás.
- Mac-Codi_2 szál: `01a0253e-7c32-7cb1-8d8c-f490d3d39f7e`.
  A felhasználó leállította; a koordinátor fejezte be a javításokat.
  Ne indítsuk újra automatikusan.

## Elkészült állapot

A meglévő repóhoz Aliz, Language, Cognition, Knowledge/Language,
Knowledge/Concepts, Memory, Learning, Neural és Capabilities/ExternalRuntime
modulváz készült. A Core indítja/leállítja a domaineket. A felületfüggetlen
kommunikáció átmeneti Language burkolót kap, szövegátírás és új authority nélkül.
A régi InteractionSession út változatlan. Az OpenAI-kapcsolat megmaradt.

A Core–Policy–Alkotmány és jóváhagyási lánc nem gyengülhet. Az új domainek
integritásvizsgálat alá kerültek; a valódi integrity manifest nem lett
automatikusan újragenerálva. Saját háló: DISABLED, nincs tanítás/aktiválás.
Hermes/OpenClaw: nincs bekötve. Ez még nem teljes nyelvértés/hangos kommunikáció.

Részletek: [modulváz és tesztek](../ALIZ_DOMAIN_SCAFFOLD.md).
Teljes tesztfutás: 1023 sikeres, 14 hibás, 12 kihagyott. Ugyanaz a 14
Linux/Windows teszt a módosítás előtti kódon is hibázott ezen a Macen.
Az új váz 11 tesztje sikeres. Éles OpenAI-, mikrofon/hangszóró- és
sajátmodell-terhelési próba nem történt. Wheel-build nem készült.

## Következő feladat: tudásanyagok licence és betöltése

A felhasználó innen kívánja folytatni a dokumentumokban szereplő, saját
felhasználásra szánt oktatási/tudásanyagok licencellenőrzésével és betöltésével.

Jelenlegi tények:

- Az `Alíz/` forráscsomag 66 fájl, 65 egyedi tartalom; a források változatlanok.
- A dokumentumok átnézése nem jelent adatimportot vagy modellbetanítást.
- A repó korábbi saját Foundation Knowledge JSON-csomagjai megvannak.
- A mostani körben a hivatkozott külső szótárak, korpuszok és oktatási anyagok
  nem lettek letöltve/importálva; eredeti licenceik friss ellenőrzése sem történt.
- A dokumentumok GREEN/engedélyezett jelölése önmagában nem friss licencbizonyíték.

Folytatási sorrend:

1. A teljes [dokumentumjegyzékből](../ALIZ_DOCUMENT_COVERAGE_2026-10-05.txt)
   összegyűjteni a konkrét anyagokat és verziókat. A mellékelt auditjegyzetek
   segítenek a forráshelyek és korábbi ellentmondások megtalálásában.
2. Elsődleges, eredeti forrásnál ellenőrizni és rögzíteni a licencet,
   forrás-URL-t, verziót, ellenőrzés idejét és bizonyítékát. Külön kezelni
   könyvtárkód, modell, szótár, korpusz, cikk és származtatott adat feltételeit.
3. Anyagonként rögzíteni a tervezett helyi használatot, feldolgozást,
   modelltréninget, felhős adattovábbítást és esetleges későbbi terjesztést.
   A saját felhasználásból ne vezessünk le automatikusan minden felhasználási jogot.
4. Az igazoltan használható anyagokat verziózott, eredetkövetett helyi
   betöltési folyamatba tenni. A bizonytalan/engedélyköteles anyagok állapotát
   külön jelölni; ne kerüljenek automatikusan tréningbe vagy kanonikus tudásba.
5. A betöltést, feldolgozást, tudásjelöltek felülvizsgálatát és a háló
   betanítását külön készültségi állapotként ellenőrizni és jelenteni.

Ellentmondáskor a legutóbbi felhasználói rendelkezés, majd témánként a
legfrissebb tartalmi dokumentumdátum irányadó; mtime és sablonmetaadat nem.
A 2026-09-18-as új irány a fő architekturális forrás.

A hosszabb távú sorrend megmarad: saját alapok és írásos/hangos értelmező
kommunikáció felhős és/vagy saját hálóval → ellenőrzött feladatvégrehajtás →
Hermes/OpenClaw. A saját háló fő szerepe a magyar nyelvi gondolkodás és
értelmezés, később további nyelvek. Aktiválása és tanítási feltételei külön
egyeztetést igényelnek; a puszta tananyagbetöltés nem aktiválja a hálót.
