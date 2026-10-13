# Történeti referencia — Developer Alpha

> **Archivált szerep, 2026-10-13.** Ez a régi működési szerkezethez tartozó
> állapotfelvétel, nem Alíz aktuális munkafája vagy függőségi sorrendje.
> A lent megőrzött dátumok, százalékok és „kötelező/élő/aktuális” állítások
> történetiek. Az új kódhoz nem jelentenek elfogadási bizonyítékot.
> Aktuális: [Alíz-munkafa és modulállapot](ALIZ_WORK_TREE.md),
> [Alíz munkaszakasz- és sprintindex](WORKSTREAM_AND_SPRINT_INDEX.md).
> Ezt a történeti törzset új fejlesztésnél nem kell továbbvezetni.

---

# ALL-is-One Developer Alpha — teljes rendszer- és kognitív fejlesztési térkép

## Aktuális Alíz-integrációs réteg — 2026-10-13

A Mac tartalma az új Alíz-irány forrásegyesítésének alapja. Az Identity,
Governance, Language, Memory, Learning, strukturált értelmezés, közös
kommunikáció, Guard Dog és MeaningDiff keret, valamint a Core-facade
szétválasztás kódja megvan. Célzott offline eredmény: **313 passed, 3 failed**;
az ismert hibák ebben az egységesítési körben javítatlanok maradnak.
Ez nem személyesen elfogadott vagy kiadható Alpha.

A korábbi platform- és kognitív mérföldkövek megmaradnak történeti alapnak.
A saját háló és külső runtime letiltott; nincs külső tananyagimport vagy teljes
Dashboard/új kommunikációs út elfogadás. A részletes aktuális kódtérkép:
[implementáció](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md),
[nyitott hibák](ALIZ_DEFERRED_TESTS_2026-10-08.md).
Az alábbi alapcommitok, számsorok és jelölések korábbi pillanatképek; nem
minősítik késznek vagy teszteltnek az új kódot.

**Dátum:** 2026-08-20

**Technikai alap:** `origin/main` / `f4083da`

**Cél:** a teljes jelenlegi munkafa, az Alíz-tervek, a Foundation Knowledge,
a funkcionális emberi-agyszerű kognitív szerkezet és a szelektív
Hermes/OpenClaw-tanulságok egyetlen végrehajtható fejlesztési térképe.

## Kötelező értelmezés

Az Alpha tartalmazza a teljes kognitív **struktúrát**, de ez nem jelent:

- emberi agy, tudat vagy érzelmek biológiai rekonstrukcióját;
- emberi szintű általános intelligenciát;
- szabad önmódosítást vagy autonóm jogosultságbővítést;
- kiforrott előrejelző, társas vagy motivációs modellt;
- automatikus kanonikus tanulást.

Minden kognitív alrendszernek legalább az alábbi Alpha-szinten kell léteznie:

1. verziózott, platformfüggetlen szerződés;
2. determinisztikus vagy bizonyítékjelölt minimális implementáció;
3. explicit `unknown`, `insufficient_evidence` és `not_available` állapot;
4. provenance, confidence és truth-status;
5. payloadminimalizált diagnosztika;
6. tiltott authority-, Policy-, canonical-write- és execution-útvonal tesztje;
7. Core-integráció és Capability Maturity bejegyzés;
8. Dashboardon közérthető, valós állapot;
9. ahol emberi élmény szükséges, külön `USER_TESTS.md` tétel.

## Jelölések

| Jel | Jelentés |
| --- | --- |
| `✅` | kanonikus, tesztelt alap létezik |
| `🟡` | részben létezik, Alpha-lezárás szükséges |
| `🔴` | Alpha-követelmény, még hiányzik |
| `🔵` | Alpha után mélyítendő, de az Alpha-szerződés már kötelező |
| `V` | távlati vízió, nem Alpha-ígéret |
| `A-FULL` | teljes működő vertikum nélkül nincs Developer Alpha |
| `A-STRUCT` | az Alphában szerződés + minimális biztonságos működés kötelező |
| `POST` | az Alpha után nyíló végrehajtó vagy érettségi szint |

## Teljes rendszerfa

```text
ALL-is-One / Alíz Developer Alpha
│
├── 0. Authority és igazság
│   ├── Alapokmány és kanonikus gyökér                 ✅ A-FULL
│   ├── Core Identity és Owner authority              🟡 A-FULL
│   ├── Policy, risk, approval és Operation Contract  ✅ A-FULL
│   ├── release-integritás és capability maturity     🟡 A-FULL
│   └── személyes acceptance külön bizonyítéka        🟡 A-FULL
│
├── 1. Platform és futás
│   ├── macOS referenciaadapter és hétköznapi művelet 🟡 A-FULL
│   ├── Windows adapter és Alpha-paritás               🟡 A-FULL
│   ├── Linux adapter és runtime-ready csomag          🟡 A-FULL
│   ├── telepítés, frissítés, rollback, uninstall      🟡 A-FULL
│   └── háromgépes hitelesített hálózat                🔵 POST
│
├── 2. Interaction és felület
│   ├── írott folyamatos beszélgetés                   🟡 A-FULL
│   ├── diktálás és folyamatos hang                    🟡 A-FULL
│   ├── természetes hangválasz                         🟡 A-FULL
│   ├── Dashboard/Widget/Core valódi állapot           🟡 A-FULL
│   ├── teljes téma- és funkcióparitás                 🟡 A-FULL
│   └── javaslat → jóváhagyás → eredmény               🟡 A-FULL
│
├── 3. Tudás, memória és kontextus
│   ├── Context és kanonikus Knowledge alap            ✅ A-FULL
│   ├── Foundation Knowledge 21.x                      🔴 A-FULL
│   ├── Birth State                                   🔴 A-FULL
│   ├── személyes Memory és kontrollált tanulás        🟡 A-FULL
│   └── Development Self Knowledge                    ✅ A-FULL
│
├── 4. Teljes kognitív szövet
│   ├── Perception / Input Interpretation              🔴 A-STRUCT
│   ├── Attention / Salience                           🔴 A-STRUCT
│   ├── Working Memory                                 🔴 A-FULL
│   ├── párhuzamos memória- és tudáscsatornák          🔴 A-STRUCT
│   ├── World Model                                    🔴 A-STRUCT
│   ├── Causal Reasoning                               🔴 A-STRUCT
│   ├── Prediction / Simulation                        🔴 A-STRUCT
│   ├── Motivation / Goal System                       🔴 A-STRUCT
│   ├── Significance / Affective Weighting             🔴 A-STRUCT
│   ├── Value / Ethical Evaluation                     🔴 A-STRUCT
│   ├── Cognitive Integration                          🔴 A-FULL
│   ├── Option Generation / Cognitive Decision        🔴 A-FULL
│   ├── Metacognition / Clarification                  🟡 A-FULL
│   ├── Outcome Evaluation                             🔴 A-FULL
│   ├── Experience Formation                           🔴 A-STRUCT
│   ├── Learning / Consolidation                       🟡 A-STRUCT
│   ├── Autobiographical Self                          🔴 A-STRUCT
│   ├── Social Cognition                               🔴 A-STRUCT
│   └── Provider Escalation                            ✅ A-FULL
│
├── 5. Képességek és procedurális tanulás
│   ├── Skill/Integration/Capability Registry          ✅ A-FULL
│   ├── outcome-ból Learning Candidate                 🟡 A-FULL
│   ├── Skill Proposal és inaktív verzió               🔴 A-FULL
│   ├── teszt, review, jóváhagyás és rollback          🔴 A-FULL
│   ├── Hermes-kompatibilis importkutatás              🔵 POST
│   └── alacsony kockázatú System Assistant agent      🔵 POST
│
├── 6. Külső backendek
│   ├── External Backend Contract 22.0                 🔴 A-STRUCT
│   ├── fake backend és authority-negatív tesztek      🔴 A-STRUCT
│   ├── Hermes agent/task proof                        🔵 POST
│   ├── OpenClaw Gateway/Node proof                    🔵 POST
│   └── külső skill/session ingestion                  🔵 POST
│
├── 7. Távoli és elosztott rendszer
│   ├── Matrix/Element Remote Companion                🔵 POST
│   ├── párosított mobil hang- és szövegvégpont        🔵 POST
│   ├── Trust és példányazonosság                      🔵 POST
│   ├── decentralizált capability/frissítés            🔵 POST
│   └── hitelesített képességpiac                      V
│
└── 8. Megjelenés és önkép
    ├── Self Model és capability graph                 ✅ A-FULL
    ├── teljes kognitív állapot közérthető nézete      🔴 A-FULL
    ├── Living Mind read-only vizualizáció             🔵 POST
    └── Digital Ocean / Quiet Intelligence témák       🟡 A-FULL
```

## COGNITION 20.31–20.50 — Alpha kognitív szerkezet

| Sprint | Komponens | Minimális Alpha-eredmény | Kapu |
| --- | --- | --- | --- |
| `20.31` | Bounded Working Memory | egy aktív cél, kiválasztott tények, opciók, konfliktusok és lejárat; session/replay védelem | A-FULL |
| `20.32` | Perception / Input Interpretation | írás, átirat, PlatformEvent és dokumentált Core-input egységes, eredetjelölt perceptje | A-STRUCT |
| `20.33` | Attention / Salience | relevancia, sürgősség, újdonság, célkapcsolat és kockázat determinisztikus prioritása | A-STRUCT |
| `20.34` | Cognitive Channel Snapshot | Working, episodic, semantic, relationship, self, procedural, social és system state csatorna | A-STRUCT |
| `20.35` | World Model | entitás, kapcsolat, idő, állapot, bizonytalanság; ismeretlen állapot elsőrendű | A-STRUCT |
| `20.36` | Causal Reasoning | observed/correlated/hypothesis/supported/confirmed/contradicted státuszok; okság nem található ki | A-STRUCT |
| `20.37` | Prediction / Simulation | bounded scenario, consequence és uncertainty; nem automatikus döntés | A-STRUCT |
| `20.38` | Motivation / Goal System | owner-cél, system-integrity cél, prioritás és konfliktus; nincs saját, rejtett cél | A-STRUCT |
| `20.39` | Significance Weighting | urgency, threat, opportunity, novelty és history mint funkcionális súly, nem érzelemállítás | A-STRUCT |
| `20.40` | Value / Ethical Evaluation | Constitution-hivatkozás, alapérték, célilleszkedés és reversibility; nem Policy | A-STRUCT |
| `20.41` | Cognitive Integration | minden csatorna evidence/confidence/relevance/goal/risk/contradiction összesítése | A-FULL |
| `20.42` | Option Generation | több alternatíva és explicit `NO_ACTION`; végrehajtható parancs nélkül | A-FULL |
| `20.43` | Cognitive Decision | bizonyíték-, érték-, cél-, várható haszon-, kockázat- és bizonytalanságjelölt javaslat | A-FULL |
| `20.44` | Metacognition Expansion | hiány, bizonytalanság, provider-bias, alternatíva és tiltott authority ellenőrzése | A-FULL |
| `20.45` | Clarification Expansion | value/goal/identity/social/insufficient-evidence konfliktusok célzott visszakérdezése | A-FULL |
| `20.46` | Outcome Evaluation | expected vs actual; success, partial, unexpected, failure, harmful, unknown | A-FULL |
| `20.47` | Experience Formation | esemény, eredmény, következmény, bizonyosság és owner-visszajelzés tanulási jelöltté alakítása | A-STRUCT |
| `20.48` | Learning & Consolidation | transient → observed → repeated → hypothesis → supported → canonical életciklus, automatikus kanonizálás nélkül | A-STRUCT |
| `20.49` | Autobiographical Self | technical, historical, relational, value és competence self külön provenance-szal | A-STRUCT |
| `20.50` | Social Cognition | person/role/relationship/preference/uncertainty; observed/reported/inferred/unknown kötelező | A-STRUCT |

### Implementációs checkpoint — 2026-08-20

- `20.31–20.42`: helyi, tesztelt és külön commitokban rögzített technikai alap.
- `20.43–20.47`: helyi implementáció és automatizált kapu elkészült; személyes
  érthetőségi próba `UT-025` alatt halasztva.
- `20.48–20.50`: a teljes funkcionális kognitív szerkezet minimális Alpha-alapja elkészült.
- `KNOWLEDGE 21.2-B–21.3`: további hat domain első fogalmai és read-only Birth State loader elkészült.
- A `21.2-C/D`, `21.4`, `21.5` és `SKILLS 7.12` technikai alap elkészült.
- A `21.2-E/F` és `SKILLS 7.13–7.15` technikai alap elkészült.
- A `21.2-G/H`, `SKILLS 7.16`, Registry-tranzakció és rollback proof technikai alap elkészült.
- A `21.2-I/J`, tartós Registry storage, exact-digest runtime loader és activation/rollback lifecycle technikai alap elkészült.
- A `21.2-K/L/M` csomaggal a teljes Alpha-minimum elkészült: 80/80–150 fogalom.
- A katalógus nyolc domaint ellenőriz, az exact release-manifest és Birth State-kötés elkészült.
- A Core-query, lokalizáció, sourced Cognition bridge, helyi válasz és payloadmentes Dashboard-snapshot elkészült.
- A valódi Core lifecycle-injektálás, READY-kapuk, local response és Dashboard Gateway-domain integrálva.
- A local-first Cognition router, negatív tudás, sufficiency, consent-kötött provider-handoff, provenance és audit integrálva.
- A kibővített Cognitive Alpha öt kapus readiness report elkészült; a technikai és személyes release-készültség külön állapot.
- Következő fő irány: teljes felhasználói Developer Alpha termékútvonal és halasztott személyes acceptance.

## KNOWLEDGE 21.0–21.5 — Alpha Foundation Knowledge

| Sprint | Eredmény | Alpha-kapu |
| --- | --- | --- |
| `21.0` | Constitution/Policy/Self/Provider/Personal/Memory réteghatár | A-FULL |
| `21.1` | verziózott tudáselem- és forrásséma | A-FULL |
| `21.2` | 8 terület, 80–150 fogalom teljes review-katalógusa | A-FULL |
| `21.3` | read-only Birth State loader | A-FULL |
| `21.4` | negatív tudás és episztemikus tesztmátrix | A-FULL |
| `21.5` | release-manifesthez kötött HU/EN pack | A-FULL |

## SKILLS 7.12–7.16 — Hermesből tanult, natív procedurális tanulás

| Sprint | Eredmény | Megkötés |
| --- | --- | --- |
| `7.12` | Procedural Learning Candidate | csak siker/hiba/korrekció bizonyítékából; nem aktív Skill |
| `7.13` | Skill Proposal Package | új, inaktív verzió; forrás, dependency, platform, permission és kockázat |
| `7.14` | Skill Validation Sandbox | determinisztikus teszt, tiltott hozzáférés, output és rollback |
| `7.15` | Skill Review & Activation | owner/Policy döntés, aláírt verzió és Capability Registry frissítés |
| `7.16` | Skill Outcome & Revision | patch-javaslat vagy rollback; automatikus delete/overwrite nélkül |

Ezek az Alpha részei, mert a teljes kognitív tanulási láncnak a procedurális
„hogyan” réteget is biztonságosan le kell zárnia. Az Alpha még nem köteles
önállóan új Skillt aktiválni; köteles helyesen előállítani, tesztelni,
megjeleníteni és jóváhagyásra vinni a javaslatot.

## EXTERNAL 22.x — csak szelektív külső képesség

| Sprint | Eredmény | Alpha-kapu |
| --- | --- | --- |
| `22.0` | öt külső backend-protokoll és fake backend | A-STRUCT |
| `22.1` | Hermes read-only capability/skill discovery | POST |
| `22.2` | egy low-risk Hermes task proof | POST |
| `22.3` | OpenClaw Gateway/Node discovery és pairing proof | POST |
| `22.4` | kettős Core + node-local approval dispatch proof | POST |

Az Alpha ismeri és teszteli a külső backend határát, de nem függ Hermestől
vagy OpenClaw-tól. Mindkettő hiányában teljesen el kell indulnia és működnie.

## Nyolc Alpha-állomás

### A0 — Igazság és konszolidáció

- integritási manifest és teljes CI;
- Capability Maturity Registry;
- dokumentáció, kód, telepített csomag és Dashboard azonos állapota;
- túlterhelt koordinátorok fokozatos szétválasztása regressziós kapu mögött.

### A1 — Telepíthető háromplatformos alap

- macOS, Windows és Linux natív adapter;
- install/start/status/stop/update/rollback/uninstall;
- nincs platformos Core- vagy Policy-fork;
- macOS referenciaút és Windows/Linux paritás.

### A2 — Teljes kommunikációs vertikum

- közös írás–diktálás–beszélgetés kontextus;
- hallgat/dolgozik/beszél/szünetel állapot;
- visszagörgethető beszélgetés;
- automatikus hangválasz beszélgetés módban;
- provider nem beszél különálló rendszerként.

### A3 — Foundation Knowledge és Birth State

- `KNOWLEDGE 21.0–21.5`;
- helyes önismeret és képességkorlát;
- tény, állítás, következtetés, hipotézis és javaslat elkülönítése;
- negatív tudás és bizonytalanság.

### A4 — Teljes kognitív szerkezet

- `COGNITION 20.31–20.50` minden komponense;
- teljes input → integráció → döntési javaslat → Policy → outcome → learning
  kör;
- minden authority-kerülő út fail-closed;
- nincs hamis emberi érzelem-, tudat- vagy intelligenciaállítás.

### A5 — Procedurális tanulás

- `SKILLS 7.12–7.16`;
- tapasztalatból Skill-javaslat;
- sandbox, review, aktiválás és rollback;
- automatikus átírás, törlés és jogosultságnövelés nélkül.

### A6 — Felület és személyes használat

- valódi Core-adatot mutató Dashboard és Widget;
- legalább egy teljes, személyesen elfogadott téma;
- kognitív állapot közérthető, nem túlterhelt megjelenítése;
- kötelező Mac-, Windows- és Linux-műveleti user tesztek.

### A7 — Release Candidate

- verziózott, determinisztikus, titok- és useradat-mentes artifact;
- minden automatizált kapu zöld;
- kötelező `USER_TESTS` eredmények;
- telepítés, napi használat, helyreállás és leállítás;
- külön technikai, személyes és release acceptance.

## Függőségi sorrend

```text
A0 igazság és konszolidáció
        ↓
A1 telepíthető platformalap ─────────────┐
        ↓                                │
A2 kommunikáció                         │
        ↓                                │
A3 Foundation Knowledge                 │
        ↓                                │
A4 teljes kognitív szerkezet             │
        ↓                                │
A5 procedurális tanulás                  │
        ↓                                │
A6 felület + személyes tesztek ←─────────┘
        ↓
A7 Developer Alpha Release Candidate
```

## Első ötös csomag — helyben implementálva, technikai review alatt

1. `KNOWLEDGE 21.0` — formális réteghatár és invariánsok;
2. `KNOWLEDGE 21.1` — tudáselem-séma és validátor;
3. `KNOWLEDGE 21.2-A` — Self & System + Epistemics fogalomtér;
4. `COGNITION 20.31` — bounded Working Memory contract;
5. `COGNITION 20.32` — Perception/Input contract.

Helyi eredmény: mind az öt lépés szerződése, minimális implementációja,
dokumentációja és célzott regressziója elkészült. A személyes felületi
ellenőrzési igény `UT-022`; acceptance még nem történt. Kanonikus készültség
csak commit, teljes review, integritási frissítés és sikeres minőségi kapuk
után állítható.

## Második ötös csomag — helyben implementálva, technikai review alatt

1. `COGNITION 20.33` — determinisztikus Attention/Salience;
2. `COGNITION 20.34` — bounded Cognitive Channel Snapshot;
3. `COGNITION 20.35` — bizonyítékjelölt World Model;
4. `COGNITION 20.36` — explicit Causal Claim lifecycle;
5. `COGNITION 20.37` — bounded Prediction/Simulation.

A személyes magyarázhatósági teszt `UT-023` alatt halasztott. A komponensek
nem kapnak kanonikus írási, jóváhagyási vagy végrehajtási hatáskört.

## Harmadik ötös csomag — helyben implementálva, technikai review alatt

1. `COGNITION 20.38` — owner/integrity Goal System;
2. `COGNITION 20.39` — funkcionális Significance Weighting;
3. `COGNITION 20.40` — Constitution-referenced Value Evaluation;
4. `COGNITION 20.41` — evidence-preserving Cognitive Integration;
5. `COGNITION 20.42` — bounded Option Generation kötelező `NO_ACTION` ággal.

A személyes megjelenítési és érthetőségi teszt `UT-024` alatt halasztott.

Az ötödik lépés után kötelező technikai review, sprintfa-frissítés,
Capability Maturity bejegyzés és Git-egységesítés. Személyes teszt csak akkor
kerül sorra, amikor a megfelelő Dashboard-felület elkészült; addig az igény a
`USER_TESTS.md` fájlba kerül.

## Felhasználói Developer Alpha termékút — readiness alap

Az Alpha nem egyetlen összesített `kész/nem kész` jelzőt használ. A közös Core
öt rendezett szakasz exact technikai bizonyítékát értékeli:

1. `startup` — supervisor, Core és Dashboard indulási szerződés;
2. `communication` — írás, diktálás és beszélgetés közös munkameneti útja;
3. `approved_operation` — szándék, javaslat, jóváhagyás, végrehajtás és outcome;
4. `shutdown_recovery` — szabályos leállítás, újraindítás és hibaállapot;
5. `package_update` — hiteles csomag-, frissítés- és rollback-állapot.

A riport read-only és nem indít el egyik szakaszban sem műveletet. Technikai
készültség csak minden check teljesülésekor állhat fenn; release-készültséghez
ezen felül a `USER_TESTS.md` személyes elfogadása is szükséges.

## Kiegészítő checkpoint — 2026-08-24

Az eredeti 2026-08-20-i térképhez azóta az alábbi, korábban külön vezetett
munka került hozzá:

- a `COGNITION 20.31–20.50` teljes minimális Alpha-struktúrája;
- a `KNOWLEDGE 21.0–21.5` Foundation Knowledge és Birth State lánca;
- a `SKILLS 7.12–7.16` felügyelt procedurális tanulási lánca;
- a Foundation Training és Knowledge Ingestion oktatási rendszer;
- az elfogadott Layered Reality Dashboard vizuális és interakciós alapja;
- a nyolc főmenü teljes almenü- és Core-domain térképe;
- a munkatér-, kazetta-, chat- és energiahalmaz-koncepció;
- az ellenőrzött dokumentum- és lexikonrendezési terv;
- a Dashboard és Alíz read model/intent/Policy/audit bekötési sorrendje;
- a CI-integritási baseline javítása és a tiszta Mac–Git szinkron.

## Layered Reality Dashboard — teljes Alpha felületi ág

### Elfogadott vizuális és interakciós alap

- nem perspektivikus X–Z négyzetháló és elfogadott ködös referencia-háttér;
- kompakt, végtelenül körbegörgethető bal főmenü, középen arany állapottal;
- teljes ikon- és feliratterület görgetése, értesítési jelölések;
- összecsukott főmenüben csak az arany pont, hoverre címke és nyitónyíl;
- jobb oldali állapotkazetta nyitott és rácshoz igazított csukott állapotban;
- a jobb kazetta mögött főmenünként rendezett almenü-kazetták;
- egyszerre öt látható, fejlécen görgethető központi ablak;
- kompakt és teljes képernyős chat kölcsönösen kizáró állapotban;
- írás, diktálás és beszélgetés ikonmód; Enter küldés;
- arany aktív bevitel, cián felhasználói üzenet, digitális zöld Alíz-válasz;
- három rácscella-állapot az energiahalmaz adaptív helyéhez;
- négyélű, felfelé halványodó cián fénykürtő mindhárom állapotban;
- magyar feliratok és egységes kazettatipográfia.

### Nyolc főmenü és almenük

| Főmenü | Kötelező almenük |
| --- | --- |
| Felület | Áttekintés; Beszélgetés; Munkafelületek; Projektek és feladatok; Jóváhagyások és értesítések |
| Rendszerek | Platformok és eszközök; Monitorok és rendszerállapot; Integrált programok; Automatizálások; Aktivitás és naplók |
| Tudás | Kontextus és tárhely; Memória; Tudástár és alaptudás; Tudásgráf; Források és bizonyítékok; Tudásbevitel és tanítási napló |
| Kogníció | Értelmezett válaszok; Eredet, bizonyosság és konfliktusok; Nyelv és kommunikáció; Tanulás és képzés; Emberi felülvizsgálatok; Távoli AI-átadás |
| Skillek | Telepített skillek és képességek; Készenléti állapot; Jogosultságok; Erőforrások és függőségek; Licencek és kompatibilitás; Új képességek és frissítések |
| Ügynökök | Ügynökkatalógus; Aktív ügynökök és munkamenetek; Feladatok és hozzárendelések; Futási környezetek; Jogosultságok, naplók és bizonyítékok |
| AI-szolgáltatók | Szolgáltatók; Modellek és helyi modellek; Adatút és adatvédelem; Elérhetőség és rendszerállapot; Használati engedélyek és előzmények |
| Központi mag | Core és futtatókörnyezet; Alkotmány és Policy; Identitás, tulajdonos és munkamenet; Biztonság és integritás; Döntések, műveletek és audit; Jogi és megfelelőségi állapot; Rendszerverzió és kiadási készenlét |

### Dashboard-bekötési lánc

```text
Dashboard-ablak
  → verziózott read model vagy intent
  → Core-domain és kanonikus szerződés
  → Policy + owner/session + approval
  → Skill / Agent / Provider / Integration / Platform
  → Core outcome + audit/evidence
  → friss Dashboard snapshot
```

A Dashboard nem hív közvetlenül providert, agentet vagy platformadaptert, és
nem válhat önálló döntési vagy igazságforrássá.

### Munkaterek és ablakrendszer

- külön `Munkafelületek` főmenüpont mutatja az aktív munkatereket és ablakaikat;
- jobb oldali kazettaként látszik a Főoldal, Munkatér 1, Munkatér 2 stb.;
- minden munkatér jelzi, hogy más munkatér is nyitva van;
- egy ablak a kiválasztott munkatérhez adható;
- integrált program, agent, fájlkezelő, social felület, napló, tudástár vagy
  memória ugyanazon engedélyezett ablakmodellben helyezhető el;
- a középre nyitott lapok síkban fedik egymást, az alattuk lévő lap 45 fokos
  felső eltolással látszik és kattintással vagy görgetéssel előrehozható;
- a jobb állapotkazetta nyitásakor és csukásakor a mögöttes kazetták vele
  együtt mozognak.

### Élő energiahalmaz

Az energiahalmaz a chat és az ALL-is-One aktuális állapotának közös,
holografikus megjelenítése. Helyét három elfogadott rácscella határozza meg:

1. csukott jobb oldali állapotkazetta;
2. nyitott jobb oldali állapotkazetta;
3. teljes méretű chat, egy cellával lejjebb és kisebb fénykürtővel.

A későbbi renderer a hallgatásra, értelmezésre, válaszra, bizonytalanságra,
jóváhagyásra, végrehajtásra és hibára reagálhat, de a renderelő hibája nem
befolyásolhatja a Core működését.

## Oktatás, tanulás és ellenőrzött forrásrendezés

```text
jóváhagyott forrás
  → típus/hash/méret/licenc/eredet manifest
  → Teacher értelmezés és strukturálás
  → Alíz KnowledgeObject-jelöltje
  → független Validator
  → konfliktus- és bizonyossági review
  → emberi jóváhagyás, ahol kötelező
  → egyszer használható kanonikus írási kapu
  → verzió, audit és visszavonhatóság
```

Az Alpha legalább egy valódi, személyesen ellenőrzött tanítási vertikumot
követel. A teljes tananyag és az autonóm tömegtanítás nem Alpha-kapu.

Dokumentum vagy lexikon elhelyezése külön életciklus a tartalom
kanonizálásától. Alíz csak célgyűjteményt és besorolást javasolhat; a Core
Policy- és approval-kapu után no-clobber fájlkezelő Skill/Integration hajtja
végre a másolást vagy áthelyezést, majd manifesttel ellenőrzi az eredményt.

## ALÍZ EDU-01 — a végleges nyelvi és neurális struktúra fogadókerete

### Lezárási szabály

A `01 – Nyelv és kommunikáció` oktatási blokk jelenleg a későbbi rendszer
szemantikai és tanítási alapját formálja. A végleges programstruktúra csak az
alábbi három kapu után vezethető le:

```text
teljes 01-es oktatási blokk
  → 01.X integrációs próba
  → 01.Z kanonikus szabvány
  → végleges felelősség-, szerződés- és adattérkép
```

Ennek hiányában a programban szándékosan nem történt konkrét nyelvi vagy
neurális struktúraváltás. A most kijelölt munka a későbbi állapot biztonságos
fogadását készíti elő úgy, hogy közben nem égeti kódba a még változó tananyagot.

### Előkészíthető, de még nem implementált fogadófelületek

1. **Language System rendszerhatár** — Alíz belső rendszere; nincs külön
   Language Agent. Az LLM csak cserélhető tanári, validátori, fallback- vagy
   megfogalmazási segéd lehet.
2. **Verziózott Core-szerződésváz** — semleges bemenetek, kimenetek,
   bizonytalanság, provenance és hibák; a végleges mezők 01.Z után kerülnek
   rögzítésre.
3. **Bővíthető modul- és adapterportok** — Language System, Knowledge,
   Memory, Context, Cognition, neurális modellek és Dashboard között, új
   authority vagy közvetlen platform/provider út nélkül.
4. **Neurális modellregiszter és életciklus** — modellazonosság, verzió,
   célterület, tanítási eredet, kompatibilitás, aktiválás, visszavonás és
   rollback. Nem rögzíti előre a háló konkrét architektúráját.
5. **Tanítási csomagkapu** — verzió, típus, hash, forrás, licenc,
   érzékenység, séma és validáció; érvénytelen vagy ismeretlen csomag
   fail-closed elutasítást kap.
6. **Kanonizálási állapotgép** — `candidate → validated → reviewed → approved
   → canonical`, külön konfliktus-, elutasítás-, visszavonás- és
   supersession-ággal.
7. **Biztonsági és tulajdonosi kapuk** — a tanulási vagy neurális eredmény
   önmagában nem írhat Knowledge/Memory rekordot, nem módosíthat Policy-t és
   nem aktiválhat képességet.
8. **Dashboard read model váz** — később megjeleníti a csomag, modell,
   tanítás, bizonyosság, konfliktus és review állapotát; a hiányzó funkciót
   `planned`, `unavailable` vagy `restricted` értékkel, nem kitalált adattal
   jelzi.
9. **Migrációs és teszthatár** — szerződésverzió-, fixture-, round-trip-,
   inkompatibilitás-, rollback- és authority-negatív tesztek a végleges 01-es
   csomag befogadása előtt.

### A saját neurális réteg kanonikus szerepe

A tervezett neurális réteg nem egyetlen „nyelvi háló”, hanem idővel több
szakterületi modell és egy közös reprezentációs réteg együttese lehet. A
Language, Mathematics, Physics, Programming, General, Personal/Project és
Reasoning/Decision strukturált tartományokból tanulhat mintázatot. Kimenete
korlátozott: hasonlóság, rangsor, összefüggésjelölt és előrejelzés.

```text
strukturált, forrásolt tudás + ellenőrzött kontextus
  → neurális felismerés és javaslat
  → Validator + konfliktus- és bizonyossági review
  → szükség szerinti emberi jóváhagyás
  → Core által engedélyezett kanonikus eredmény
```

A neurális réteg nem igazságforrás, nem jogosultsági szereplő, nem írhatja át
önállóan saját modelljét vagy a kanonikus tudást, és nem hozhat végső
Core-döntést. A konkrét hálóarchitektúra, tanítási algoritmus, tudásontológia,
LLM–saját modell munkamegosztás és Dashboard-domainmezők csak a 01.Z utáni
külön architekturális döntéssel válhatnak implementációs feladattá.

## Aktuális következő kritikus út az Alpháig

1. a Layered Reality Presentation ellenőrzött szinkronja és regressziója;
2. a nyolc menü elsődleges read modeljeinek valós Core-bekötése;
3. közös írás–diktálás–beszéd session és személyes kommunikációs teszt;
4. legalább nyolc Mac-művelet egységes személyes elfogadása;
5. egy végpontközi Foundation Knowledge tanítási és review-folyamat;
6. procedurális Skill-javaslat → sandbox → review → aktiválás/rollback proof;
7. 20 indítás/leállítás és 24 órás resident stabilitási próba;
8. konfigurációmigráció, hibás jelölt és `last-known-good` rollback;
9. teljes Alpha smoke, személyes tesztnapló és release-baseline döntés.
