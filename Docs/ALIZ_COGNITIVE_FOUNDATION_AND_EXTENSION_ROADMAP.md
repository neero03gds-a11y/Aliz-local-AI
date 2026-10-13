# Alíz — kognitív alap, tanítás és bővíthető architektúra

> **Aktuális állapotkövetés — 2026-10-13:** [Alíz-munkafa](ALIZ_WORK_TREE.md),
> [mérföldkőindex](WORKSTREAM_AND_SPRINT_INDEX.md) és
> [új Developer Alpha](ALIZ_DEVELOPER_ALPHA_BASELINE.md). A cél a kontrollált
> kommunikáció, majd Guard Doggal felügyelt Hermes/OpenClaw-delegáció.
> A régi Developer Alpha-sorrend történeti; a saját háló későbbi opcionális ág.


## Aktív sorrend és állapot — 2026-10-13

Az újabb, 2026-09-18-i D65 és a felhasználó döntései szerint a saját
Alíz-domainkeret és kommunikáció az első fejlesztési irány. A meglévő
Cognition/Foundation Knowledge alapot újrahasználjuk. Az új fogadókeret
implementált; a célzott offline vizsgálat 313 passed / 3 failed. Ebben a
körben csak forrásegyesítés történik, a hibajavítás külön feladat.

Az új Alpha kritikus útja: az alapkapuk elfogadása → kontrollált
kommunikáció → Hermes/OpenClaw-delegáció → Mac Alpha-elfogadás.
A licencellenőrzött tudásanyag külön ág, az adott termékút szükséglete szerint;
a saját háló később, külön erőforrás-/tanítási döntéssel következhet. A lent megőrzött 2026-08-21-i táblák
tervezési/sprint-előzmények; a jelenlegi kódot és bizonyítékokat az
[implementációs átadás](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md) mutatja.

**Állapot:** jóváhagyott tervezési irány, még nem egyetlen implementációs
sprint.
**Rögzítve:** 2026-08-21
**Kapcsolat:** `Docs/WORKSTREAM_AND_SPRINT_INDEX.md`,
`Docs/DEVELOPER_ALPHA_PERSONAL_USE_BASELINE.md`,
`Docs/USER_TESTS.md`,
`Docs/DASHBOARD_ALIZ_DOMAIN_BINDING_PLAN.md`

## Cél

Az Alíz ne egy provider köré épített chat legyen, hanem a Core által irányított,
forrásjelölt, tanulható és bővíthető digitális rendszer. A nyelvi modellek
értelmező, oktató és nyelvi közreműködő komponensek lehetnek, de nem válnak
kanonikus igazságforrássá, tulajdonosi authorityvá vagy végrehajtási hatósággá.

Ez a terv a Developer Alpha kognitív **szerkezeti alapját** jelöli ki. Nem
jelenti egy teljes, kész enciklopédia vagy autonóm tanuló rendszer kiadását.

A Developer Alpha követelménye ugyanakkor a részleges, működő Foundation
Knowledge és felügyelt tanulási lánc legalább egy végponttól végpontig
személyesen ellenőrzött folyamatával. A Dashboard elfogadása után a további
tanítás és fejlesztés az élő Alízon folytatódik. A részletes felületi és
Core-bekötési térkép:
`Docs/DASHBOARD_ALIZ_DOMAIN_BINDING_PLAN.md`.

## Változatlan authority-határ

```text
Immutable Identity Kernel + canonical Constitution root
        ↓
Core / Policy / Owner Authority
        ↓
Memory, Knowledge, Experience, Self Model, Relationship Model
        ↓
Capability / Skill / Adapter / Agent / Provider
```

- Az Alkotmány gyökere és az Immutable Identity Kernel nem írható át a
  rendszer által.
- Származtatott, felhasználó által hitelesített és verziózott változat később
  külön Trust/ledger folyamatban létezhet; a helyi példány nem alkalmazza azt
  automatikusan.
- A Self Model, Knowledge, Memory, Experience és a képességkatalógus bővülhet,
  de minden rekordnak forrása, eredete, életciklusa és megfelelő írási kapuja
  van.
- Egy új képesség nem Core-átírás: ellenőrzött modul, amely a Core/Policy
  szerződéseihez csatlakozik.

## Beemelt forrásanyagok

| Forrás | Beemelt fejlesztési jelentés |
| --- | --- |
| `Alíz/Aliz_Master_Architecture_System_State_2026-08-19.docx` | központi architektúra- és állapotreferencia |
| `Alíz/Aliz_kognitiv_architektura_emberi_agy_rekonstrukcio.docx` | funkcionális kognitív rétegmodell; nem biológiai agyszimuláció |
| `Alíz/Aliz_Foundation_Knowledge_publikalas_elotti_alaptudas.docx` | személyes memória nélküli, közös induló alaptudás |
| `Alíz/Aliz_Foundation_Knowledge_v1_tudasterkep_terv.docx` | Foundation Knowledge v1 tudástérkép és tartalomtervezés |
| `Alíz/Aliz_Knowledge_Ingestion_Understanding_Pipeline_es_tanitasi_rendszer.docx` | forrásból kanonikus rekordig vezető ingestion-pipeline |
| `Alíz/ALL-is-One_Foundation_Training_System.docx` | ember által felügyelt Teacher/Validator tanítási mód |
| `Alíz/Aliz_bovitheto_architektura_Core_Policy_Identity.docx` | stabil Core/Policy/Identity és külső capability-határ |
| `Alíz/Aliz_hangkommunikacio_Apex_tanulsagok.docx` | bizonytalanságkezelő hangértelmezés és későbbi beszélőazonosítási irány |
| `Alíz/ALL-is-One_Hermes_OpenClaw_architektura_osszevetes_2026-08-15.docx` | szelektív külső runtime/gateway integrációs kutatás |
| `Alíz/ALL-is-One_Jogi_es_Compliance_Alapvazlat.docx` | kiadási megfelelőségi tervezés és kontrollmátrix igénye |

`Alíz/PROGRABOR_ALL-is-One_weboldal_tartalmi_terv.docx` tudatosan nem része
ennek a projekttervnek: a Prograbor weboldal önálló vállalkozási munka.

## Developer Alpha-ba tartozó kognitív alap

| Csomag | Cél | Alpha-szerep | Személyes teszt |
| --- | --- | --- | --- |
| `CORE 3.20` | Immutable Identity Kernel / Self Model / Owner Configuration pontos, géppel olvasható elhatárolása | kötelező architekturális szerződés | nem feltétlenül; review és integritási teszt |
| `COGNITION 20.32` | közös `KnowledgeObject` és episztemikus állapotmodell | kötelező adattípus-alap | nem szükséges az első technikai kapuhoz |
| `MEMORY 9.5` | Foundation Knowledge csomagazonosság, verzió, eredet és telepítési elkülönítés | kötelező; gyári tudás nem keveredhet személyes memóriával | későbbi telepítési/érthetőségi acceptance |
| `COGNITION 20.33` | Knowledge Ingestion: forrás → jelölt → review → kanonikus rekord | kötelező, de kezdetben szűk forrástípusokkal | igen, amikor a Dashboard review-felülete kész |
| `COGNITION 20.34` | Teacher/Validator mód, külön LLM-szerepekkel és emberi felügyelettel | Alpha-képes, de nem automatikus tömegtanítás | igen, első valódi tanítási csomagnál |
| `COGNITION 20.35` | figyelem, salience, kapcsolat, memória, tudás, önmodell és reflexió funkcionális koordinációja | szerkezeti/diagnosztikai alap, nem autonóm döntéshozó | későbbi személyes érthetőségi próba |
| `INTERACTION 5.51` | hangértési bizonytalanság: turn-state, szó-/mondatbizonyosság, célzott visszakérdezés | a hangos Alpha megbízhatóságának része | igen; `Docs/USER_TESTS.md` alatt vezetendő |

## Későbbi, külön kapus bővítések

| Csomag | Határ |
| --- | --- |
| `SECURITY 4.18` — Speaker Identity & Privacy Research | Hangminta/biometria csak külön, opcionális és visszavonható profillal; a Core nem kezel nyers biometrikus titkot. Nem blokkolja az első hangos Alphát. |
| `AI 6.4` — External Runtime Adapter Assessment | Hermes/OpenClaw-ból csak izolált agent-runtime, tool-execution, SSH/sandbox vagy gateway adapter vehető át. A Core tulajdonosi, Policy-, approval- és operation-authorityja nem delegálható. |
| `SECURITY 4.19` — Technical Compliance Control Matrix | adatkezelés, provider-adatút, audit, licencia, release, incidens- és visszavonási kontrollok géppel követhető mátrixa. Jogi értelmezéshez később szakértő kell. |
| teljes Foundation-curriculum | tartalmi kidolgozás, tananyagforrások, példák és ellenpéldák; nem a rendszer automatikus "világnézetének" betöltése. |
| általános Agent Runtime | csak a stabil Developer Alpha kommunikációs, Policy-, jóváhagyási és visszajelzési lánca után. |

## Knowledge Object és állapotfolyam

Az egységes rekord nem közvetlen dokumentumimport. Minden állításnak legalább
forrás-, eredet-, hatókör-, bizonyosság-, idő- és review-adata van.

```text
forrás
  → kivonat / szegmentum
  → állításjelölt
  → Fact | Inference | Hypothesis | Opinion besorolás
  → evidence + provenance + confidence
  → contradiction / tisztázás / review
  → canonical vagy retired rekord
```

Támogatott életciklus-nyelv:
`TRANSIENT`, `OBSERVED`, `REPORTED`, `INFERRED`, `HYPOTHESIS`, `SUPPORTED`,
`CANONICAL`, `CONTRADICTED`, `RETIRED`.

A `CANONICAL` állapot nem ad végrehajtási jogot. A tudás, a Policy és az
ApprovedAction külön marad.

## Tanítási szabály

```text
jóváhagyott forrás
      ↓
Teacher LLM: magyaráz, strukturál, kérdésre válaszol
      ↓
Alíz: jelölteket, kapcsolatokat és bizonytalanságot készít
      ↓
Validator: független ellenőrzés
      ↓
emberi felügyelő: konfliktus- és jelentős értelmezési kapu
      ↓
kanonikus írás külön, egyszer használható kapun
```

Zöld forrásfolyamat csak szűk, előre engedélyezett Foundation-területen lehet
automatikus feldolgozás és validálás. Személyes, kapcsolati, értékalapú,
biztonsági, jogi vagy Alkotmányt érintő tartalom mindig review- és szükség
szerint tulajdonosi elfogadási kapun marad.

## Megvalósítási sorrend

1. `CORE 3.20`: identitás- és konfigurációs határok rögzítése.
2. `COGNITION 20.32`: közös Knowledge Object, eredet és életciklus validátor.
3. `MEMORY 9.5`: Foundation Knowledge csomag- és személyesadat-elválasztás.
4. `COGNITION 20.33`: szűk, olvasható forrásból candidate/review/canonical
   intake.
5. `COGNITION 20.34`: Teacher/Validator koordináció, automatikus authority
   nélkül.
6. `COGNITION 20.35`: az elkészült kognitív részek read-only,
   diagnosztikai összekapcsolása.
7. `INTERACTION 5.51`: a kész Dashboardon látható hangbizonytalanság és
   visszakérdezési élmény személyes tesztje.
8. Ellenőrzött forrásrendezés: Alíz célgyűjtemény-javaslata után a Core által
   vezérelt fájlkezelő Skill/Integration no-clobber művelettel, manifesttel és
   auditbizonyítékkal helyezi el a jóváhagyott dokumentumot vagy lexikont; az
   elhelyezés nem jelent automatikus tudáskanonizálást.

Minden felhasználó által látható vagy hallható eredmény személyes tesztigényét
a `Docs/USER_TESTS.md` tartja nyilván. Technikai zöld teszt nem helyettesíti
a személyes elfogadást.
