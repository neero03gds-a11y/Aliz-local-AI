# ALL-is-One Developer Alpha — teljes rendszer- és kognitív fejlesztési térkép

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
