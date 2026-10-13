# Alíz architektúra- és szelektív képességátvételi terv

> A Mac az irányadó az aktuális forrásegyesítésben. Az új keret, a
> Core-facade szétválasztás és a fennmaradó hiányok:
> [implementáció](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md).
> Célzott offline eredmény: 313 passed / 3 failed; nincs release-elfogadás.

**Állapot:** aktuális irányra frissítve; a meglévő Mac-keret egységesítése, részleges technikai igazolással

**Eredeti dátum:** 2026-08-20 · **Irányfrissítés:** 2026-10-13

**Aktív termékcél:** [új Alíz Developer Alpha](ALIZ_DEVELOPER_ALPHA_BASELINE.md):
determinisztikus szabályokkal és Guard Doggal kontrollált kommunikáció,
majd Hermes/OpenClaw-delegáció. A saját háló későbbi opcionális ág.

**Aktuális munkafa és sorrend:** [Alíz-munkafa](ALIZ_WORK_TREE.md),
[mérföldkőindex](WORKSTREAM_AND_SPRINT_INDEX.md). Az alábbi Alpha-sprintszámok
és átvételi táblázatok történeti előzmények; nem az új kritikus út.

**Kanonikus kognitív Foundation-státusz:**
[`ALIZ_COGNITIVE_FOUNDATION_BASELINE.md`](ALIZ_COGNITIVE_FOUNDATION_BASELINE.md)

**Tanítási és önfejlesztési alkalmazás:**
[`ALIZ_TEACHING_MODE_AND_INTAKE_VAULT_IMPLEMENTATION_PLAN.md`](ALIZ_TEACHING_MODE_AND_INTAKE_VAULT_IMPLEMENTATION_PLAN.md)

## Cél

Az `Alíz` tervezési mappában rögzített Master Architecture, Foundation
Knowledge, kognitív architektúra, Hermes/OpenClaw összevetés és későbbi
publikációs terv összehangolása a kanonikus ALL-is-One rendszerrel.

A célkövetelményeket a kijelölt forráscsomag újabb dokumentumai és a
felhasználó későbbi döntései adják. Ez különbözik a készültség bizonyítékától:
a dokumentum előírása önmagában nem működő implementáció. A megvalósítás és
a bizonyítottság technikai igazságforrásainak sorrendje:

1. kanonikus Git-forrás és tesztek;
2. Capability Maturity Registry és release-integritási bizonyíték;
3. elfogadott architekturális szerződések;
4. Alíz tervezési források;
5. külső projektek dokumentációja és kódja;
6. publikációs és vizuális anyagok.

## Aktuális átvételi szabály — 2026-10-13

A 2026-09-18-i D65 új iránya és a későbbi felhasználói döntések pontosítják
az augusztusi „előbb saját natív megoldás” sorrendet. A saját fejlesztés
Alíz identitására, Language/Cognition rendszerére, Knowledge/Memory/Learning
és Governance rétegeire összpontosít. A meglévő natív képességeket megtartjuk;
általános agent/tool/browser/terminal/MCP infrastruktúrát nem építünk újra
indokolatlanul. Hermes/OpenClaw cserélhető, izolált capability runtime-ként
is csatlakozhat, kizárólag a Core szerződései mögött, authority nélkül.

A kiválasztás sorrendje: meglévő képesség és hiány felmérése → build/adapt/
integrate döntés → licenc és supply-chain áttekintés → elkülönített,
alapértelmezetten letiltott adapter → Core/Policy/Approval/Operation Contract
kapu → eredményellenőrzés és audit. A mostani csomag csak a letiltott
csatlakozási keretet tartalmazza; nincs Hermes/OpenClaw telepítés vagy indítás.

Kompatibilis szabad licenc esetén a kiválasztott komponens szűk adapterrel és
szükséges módosításokkal Alízhoz igazítható. Nem kompatibilis, nem szabad vagy
bizonytalan licencű kódot nem veszünk át és nem alakítunk át; a szükséges
képességet külön specifikáció alapján, saját clean-room ALL-is-One
implementációként készítjük el. A funkcionális ötlet vizsgálata nem ad jogot a
forráskód felhasználására.

Külső komponens nem birtokolhatja és nem írhatja:

- az Alapokmányt vagy az alapidentitást;
- a tulajdonosi authorityt;
- a kanonikus intentet;
- a Policy-, risk- vagy approval-döntést;
- a kanonikus Memory/Knowledge/Self Model állapotot;
- a release-integritási vagy Trust-döntést.

## Az Alíz-anyagok besorolása

| Forrás | Beépítési döntés | Közeli szerep |
| --- | --- | --- |
| Master Architecture & System State | Irányadó architekturális snapshot; a Git állapota felülírhatja | réteghatárok és fejlesztési sorrend |
| Foundation Knowledge alaptudás | Valódi hiány, külön verziózott Knowledge-rétegként megépítendő | Alpha önismeret és biztos alapfogalmak |
| Foundation Knowledge v1 tudástérkép | Tartalmi és validációs specifikáció alapja | 80–150 forrásjelölt alapfogalom terve |
| Kognitív architektúra | A meglévő `COGNITION 20.0–20.30` folytatása, nem új rendszer | Working Memory, integráció, értékjelentőség, outcome és experience |
| Hermes/OpenClaw összevetés | Szelektív mintatár és adapterkutatás | csak hiányzó runtime/transport képességek |

## Már meglevő alapok — nem építjük újra

- Core authority, Constitution, Owner és Policy határ;
- Canonical Intent, Operation Contract, ApprovedAction és audit;
- providerfüggetlen AI-szerződés;
- Skill-, Integration- és Capability Registry;
- Knowledge/Memory rekordok és kontrollált kanonizálás;
- Self Model és fejlesztési önismeret;
- `COGNITION 20.0–20.30` bizonyíték-, válasz-, reflection- és gráfalap;
- Dashboard/Gateway és platformadapterek;
- release-integritás és személyes acceptance külön bizonyítékszintje.

## Natív ALL-is-One fejlesztések — megvalósult Alpha-foundation

### KNOWLEDGE 21.x — Foundation Knowledge

| Sprint | Cél | Állapot |
| --- | --- | --- |
| `21.0` | Foundation Knowledge Boundary — elkülönítés Constitution, Policy, provider-tudás, személyes tudás és Memory között | Implementált Alpha-foundation |
| `21.1` | Verziózott fogalom- és forrásséma, validátor, lokalizációs kulcsok | Implementált Alpha-foundation |
| `21.2` | Nyolcterületes v1 tartalomtérkép és 80 fogalmas review-katalógus | Implementált Alpha-minimum |
| `21.3` | Read-only Birth State loader és Self Model hivatkozás | Implementált Alpha-foundation |
| `21.4` | Negatív tudás, bizonytalanság, ellenpélda és konfliktusteszt-csomag | Implementált Alpha-foundation |
| `21.5` | Release-manifesthez kötött, lokalizált Foundation Knowledge pack | Implementált Alpha-foundation |

A Foundation Knowledge nem személyes memória és nem provider által generált
szöveggyűjtemény. Minden elemhez kötelező az azonosító, definíció, kapcsolatok,
forrás, bizonyosság, státusz, verzió, ellenpélda és a „nem következik belőle”
határ.

### COGNITION 20.31–20.50 — megvalósult funkcionális Alpha-foundation

| Sprint | Cél | Alpha-hatás |
| --- | --- | --- |
| `20.31–20.32` | Working Memory és Perception/Input | implementált, automatizáltan ellenőrzött Alpha-foundation |
| `20.33–20.37` | Attention, csatornák, World/Causal/Prediction modellek | implementált, automatizáltan ellenőrzött Alpha-foundation |
| `20.38–20.42` | Goal, Significance, Value, Integration és Option Generation | implementált, automatizáltan ellenőrzött Alpha-foundation |
| `20.43–20.47` | Decision, Clarification, Metacognition, Outcome és Experience | implementált, automatizáltan ellenőrzött Alpha-foundation |
| `20.48–20.50` | kontrollált Consolidation, Social Cognition és Autobiographical Self | implementált, automatizáltan ellenőrzött Alpha-foundation |

Az „emberi agy rekonstrukciója” elnevezés kutatási metafora. A kódban és a
termékállításokban **funkcionális kognitív architektúra** szerepel; nem
állítunk biológiai vagy emberi tudat-rekonstrukciót.

## Hermesből vizsgálandó, de nem automatikusan átvett elemek

| Elem | Döntés | ALL-is-One határ |
| --- | --- | --- |
| általános agent/tool-call loop | későbbi proof backendként vizsgálható | Core adja a lezárt feladatot; output csak javaslat |
| tool registry és toolset activation | mintaként hasznos | Capability Registry marad kanonikus |
| SKILL.md progressive disclosure | kompatibilitási importként vizsgálható | import karantén, provenance és capability review után |
| SSH/Docker/sandbox backendek | adapterként hasznosak lehetnek | nincs közvetlen owner credential vagy Policy-bypass |
| session search/retrieval | csak ingestion forrásként | nem írhat közvetlenül Memoryt vagy Knowledge-ot |
| scheduler/cron | ne duplikáljuk, csak backend opció | Tasks/Automation és Policy marad ALL-is tulajdon |
| delegation/coding-agent | Developer Assistant proofhoz később | repo-módosítás, commit és push külön kapu |
| voice/TTS/provider katalógus | csak hiányzó adaptereknél referencia | jelenlegi natív hangút elsőbbséget élvez |
| tanítási task bontás és állapotkövetés | közvetlenül hasznos tervezési minta | natív `TeachingSession`/`TeachingTask`, Core-owned státusz |
| képességhiányból fejlesztési jelölt | adaptálandó önfejlesztési minta | csak inaktív Skill/adapter/modell proposal keletkezhet |
| dokumentum- és workspace-műveletek | workflow-minta és szűk backend proof | kizárólag Operation Contract + no-clobber File Integration |
| futási hiba, újrapróba és megszakítás | adaptálandó lifecycle-minta | bounded retry, idempotencia, Core outcome és rollback |

## OpenClaw-ból vizsgálandó, de nem automatikusan átvett elemek

| Elem | Döntés | ALL-is-One határ |
| --- | --- | --- |
| Gateway–Node protokoll és séma | erős referencia vagy szűk transport adapter | az ALL-is példány- és eszközidentitás marad elsődleges |
| egyszer használható pairing és eszközkulcs | mintaként hasznos | Trust/Communication saját szerződésébe fordítandó |
| capability-surface approval | defense-in-depth mintaként hasznos | nem helyettesíti a Core capability/policy döntését |
| node-local exec approval | második védelmi réteg lehet | Core ApprovedAction nélkül nem indulhat |
| mobil/headless node | későbbi Remote Companion proof | nem teljes OpenClaw termék beágyazása |
| sandbox és elevated határ | kutatási referencia | sandbox önmagában nem tökéletes biztonsági határ |
| messaging/cron/session infrastruktúra | csak ha a natív út drágább vagy gyengébb | nincs párhuzamos authority vagy memóriaigazság |

### Első natív mintaátvétel — Developer Alpha lifecycle evidence

Az OpenClaw kanonikus futási tervének és megtisztított task-lifecycle
állapotának mintájából csak az alábbi elvek kerültek át:

- a bizonyíték még felhasználás előtt exact buildhez és source revisionhöz kötött;
- a bizonyíték tartalma később nem cserélhető ki és digesttel ellenőrzött;
- a Core csak payloadmentes, négy exact lifecycle-checket lát;
- hibás, hiányos, más buildhez tartozó vagy módosított artifact fail-closed;
- az artifact sem approvalt, sem lifecycle-műveletet nem indíthat.

A minta natív release-kapuval zárult össze: az artifact nem kézzel kitölthető
állapotlap, hanem négy exact, sikeres JUnit-tesztből generált bizonyíték. A
macOS csomagoló és verifier a build identityt, source revisiont, digestet és a
teljes proof-készletet együtt ellenőrzi. Ez a szűk átvétel gyorsítja az Alphát,
de nem hoz be külső task runtime-ot vagy második hatáskört.

Az implementáció natív ALL-is-One komponens. OpenClaw-kód, runtime, protokoll,
credential vagy authority nem került beépítésre. A SHA-256 önmagában nem
publisher-hitelesítés; a release-integritási és későbbi Trust-kötés továbbra is
kötelező.

## Kötelező külső backend-szerződések

Minden proof ugyanazt az öt, szűk és cserélhető interfészt használja:

- `ExternalAgentBackend`: lezárt Operation Contracthoz kötött feladat,
  állapot, megszakítás, capability és health;
- `ExternalExecutionBackend`: csak ApprovedActionből származó végrehajtás;
- `ExternalNodeTransport`: párosítás, node-leltár, capability és dispatch;
- `ExternalSkillProvider`: listázás, inspect, karantén-import és futtatási
  javaslat;
- `ExternalSessionSource`: keresés és provenance-os ingestion, közvetlen
  kanonikus írás nélkül.

Az első implementáció csak protocol/dataclass és fake backend lehet. Valós
Hermes- vagy OpenClaw-folyamat indítása, telepítése, credentialkezelése vagy
hálózati párosítása külön sprint és külön engedély.

## Tízlépcsős beépítési csomag

### A csomag — Alpha-kompatibilis alap

1. `ALIZ A1` — forrásindex, igazsághierarchia és ellentmondási napló;
2. `KNOWLEDGE 21.0` — Foundation Knowledge felelősségi határ;
3. `KNOWLEDGE 21.1` — séma, validátor és forrásmodell;
4. `KNOWLEDGE 21.2` — teljes v1 tudástérkép review-ra;
5. `KNOWLEDGE 21.3` — read-only Birth State vertikum.

### B csomag — szelektív külső runtime proof

6. `EXTERNAL 22.0` — közös külső backend contract és fake backend;
7. `EXTERNAL 22.1` — Hermes capability discovery, végrehajtás nélkül;
8. `EXTERNAL 22.2` — egy alacsony kockázatú Hermes task proof;
9. `EXTERNAL 22.3` — OpenClaw Gateway/Node discovery és pairing proof;
10. `EXTERNAL 22.4` — egy node-dispatch proof kettős Core + node-local
    engedélykapuval.

Az A csomag közvetlenül támogathatja a Developer Alpha természetesebb
önismeretét és kommunikációját. A B csomag csak az Operational Baseline
kapujának lezárása után válhat végrehajtó integrációvá.

## Elfogadási kapuk

Minden sprinthez kötelező:

- determinisztikus és payloadminimalizált teszt;
- Capability Maturity állapot;
- provenance és verzió;
- tiltott authority-útvonal tesztje;
- licenc- és upstream-verzió nyilvántartás, ha külső kód érintett;
- rollback vagy teljes letilthatóság;
- személyes tesztigény rögzítése a `USER_TESTS.md` fájlban, ha emberi élmény
  vagy natív platformművelet szükséges.

## Most nem része az implementációnak

- Hermes vagy OpenClaw teljes telepítése/beágyazása;
- külső rendszerből származó automatikus Skill-telepítés;
- autonóm kód-, Policy-, identitás- vagy Alapokmány-módosítás;
- kereskedő vagy más high-risk agent;
- teljes emberi agy vagy tudat rekonstrukciójának állítása;
- a Developer Alpha személyes elfogadásának kiváltása automatizált teszttel.
