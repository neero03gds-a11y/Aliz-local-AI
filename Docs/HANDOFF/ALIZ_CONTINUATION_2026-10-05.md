# Alíz — helyi mentés és folytatás, 2026-10-05

> **2026-10-13-i folytatási irány:** [aktuális Alíz-munkafa](../ALIZ_WORK_TREE.md),
> [új mérföldkőindex](../WORKSTREAM_AND_SPRINT_INDEX.md),
> [új Alpha-baseline](../ALIZ_DEVELOPER_ALPHA_BASELINE.md). A régi Alpha-fákat
> történeti referenciaként kell olvasni. Most kizárólag dokumentációegységesítés
> történik; a kontrollált kommunikáció és Hermes/OpenClaw-delegáció célként
> szerepel, még nem elfogadott működés.


> **Legfrissebb átadás — 2026-10-13:** a felhasználó a Mac tartalmát jelölte
> irányadónak a GitHub-egyesítéshez; most nincs további fejlesztés. A célzott
> offline tesztkör engedélyezve és lefuttatva: **313 passed, 3 failed**,
> OS-szintű hálózattiltással. A három hiba javítatlan, külön feljegyezve.
> [Aktuális projektállapot](../PROJECT_STATUS.md),
> [hibajegyzék](../ALIZ_DEFERRED_TESTS_2026-10-08.md),
> [gépi eredmény](../ALIZ_INTEGRATION_VALIDATION_2026-10-13.json).
> A korábbi commit/push/merge tilalmat ez az egységesítési kérés erre az
> átvitelre feloldja. Másik gépen munka és Mac-Codi_2 újraindítása nincs kérve.

> **Legfrissebb állapot — 2026-10-08, a 4. lépés után:** a jelentésadatok
> összevetése és a kontrollált helyi fallback a kommunikációs útra bekötve;
> 67 Core-metódus 7 felelősségi modulba áthelyezve, a Core jogosultsági kapui
> megtartva. Ez kód- és szerkezeti átadás, nem működési elfogadás.
> [Implementáció](../ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md),
> [halasztott tesztek és pontos hiányok](../ALIZ_DEFERRED_TESTS_2026-10-08.md),
> [ellenőrzési napló](../ALIZ_FRAMEWORK_VALIDATION_2026-10-08.json).
> A felhasználó kérésére itt megállunk és helyben mentünk. Az utolsó négy
> lépéshez nem indult működési teszt vagy AI API-hívás. A következő feladat
> a látható, először offline tesztelés egyeztetése, nem automatikus tudásimport.
> Nincs commit/push/main engedély; Mac-Codi_2-t ne indítsuk újra.

> **2026-10-08-i kiegészítés:** elkészült a [teljes követelmény–modul–hiány
> térkép](../ALIZ_REQUIREMENT_MODULE_GAP_MAP.md): 66 forrás, 749
> követelménycsalád. A felhasználó pontosított sorrendje: előbb a dokumentumok
> szerinti teljes, összekötött és tesztelhető váz; utána a licencellenőrzött
> tudásanyag betöltése; a saját háló később, rendelkezésre álló erőforrással.
> A háló csatlakozási pontját most kell előkészíteni, addig az API támogathatja
> az értelmezést. Ez felülírja az alábbi történeti „következő feladat” sorrendjét.
> A térkép dokumentációs audit; nem jelenti a hiányzó modulok elkészültét.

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

## Legfrissebb helyi állapot — 2026-10-08, tesztelés leállítva

A felhasználó keretkímélés miatt kérte, hogy most ne teszteljük végig a működést.
A váz és bekötések módosításai a valódi Mac-repóban maradnak, commit/push nélkül.
Részletes kész/hiányzó állapot: [implementációs jegyzék](../ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md).
A strukturált provideradapter és Guard Dog munkaközi részei még Core-bekötést igényelnek.
Ne állítsuk, hogy már csak tudásbetöltés maradt. A tesztelést később közösen,
lehetőleg dashboardon követve folytatjuk; dashboard most nem készült.

## 2026-10-08 — moduláris folytatás, 1. lépés után megállva

Elkészült a strukturált nyelvi API-válasz helyi hídja és két Core-belépési pontja:
prepare_language_interpretation / consume_language_interpretation.
A prepare és consume nem indít API-hívást; az explicit interact_ai továbbra is
külön, meglévő jóváhagyási út. Az eredmény csak provider-jelölt, nem jogosultság.
Csak AST/szintaxis és diff whitespace ellenőrzés történt, tesztfutás nem.
A tesztfájlok későbbi offline ellenőrzésre várnak. Éles API-próba csak külön
felhasználói engedéllyel, látható kérés-válasz mellett. Nincs globális hálózati
zár bevezetve; a mostani híd nem rendelkezik hálózati hívással.
A felhasználó kérte, hogy minden lépés után álljunk meg: a 2. lépést ne kezdjük el
új folytatási utasítás nélkül. Guard Dog és a további architektúra változatlan.

## 2026-10-08 — 2. kommunikációs lépés után megállva

Kész a közös kommunikációs szolgáltatási váz és Core-bekötés:
Aliz/communication.py, Interaction/aliz_communication.py,
Core.open_aliz_communication és a meglévő handle_user_interaction korrelációja.
Írás/final hangátirat → verziózott párbeszéd és nyelvi feldolgozás → külön
kért értelmezés/választerv → kézbesítési állapot; explicit scoped memória.
A gateway a meglévő natív szegmensszerződést és Core-interakciós útvonalat használja.
A web/dashboard controller automatikus aktiválása még nem történt meg.
6 fájl AST és diff whitespace ellenőrzés kész; tesztfutás és API-hívás nem volt.
8 offline teszteset előkészítve, nem futtatva. Sem mikrofon, sem hangszóró nem indult.
A részletes átadási határok az implementációs jegyzék 2. lépésében vannak.
Itt megállunk: a Guard Dog lépéshez új folytatási utasítás kell.

## 2026-10-08 — Guard Dog lépés után megállva

Kész a Security/GuardDog külön stdlib child és a Core/guard_dog_bridge.py.
Explicit Constitution pin, opcionális jóváhagyott további fájlpin; fail-closed
heartbeat/integritási kapu, Core-restriction, tulajdonosi explicit recovery.
Az incidenszár READY titkosított állapottár esetén új Core-példányon át is mentett;
tár nélkül csak memóriabeli. Független OS-sandbox vagy teljes műveletmegfigyelés nincs.
Core.recover_aliz_guard_dog magas hitelesítési szintű owner/trusted device,
változatlan pin és review-hivatkozás után oldhat fel; session resume külön marad.
Nyolc fájl AST + diff ellenőrzés, nincs teszt, folyamatindítás vagy AI API-hívás.
A részletes határok az implementációs jegyzék 3. lépésében. Itt megálltunk.
