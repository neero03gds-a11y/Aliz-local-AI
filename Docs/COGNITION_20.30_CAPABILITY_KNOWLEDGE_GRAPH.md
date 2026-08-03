# COGNITION 20.30 — Capability and Knowledge Graph Contract

**Állapot:** `Implemented foundation` — Core snapshot, validátor, read-only összeállító és tokenvédett Gateway elkészült; a Dashboard vizuális bekötése külön átadás

## Cél

Az ALL-is-One vizuálisan is meg tudja mutatni, hogy mit tud, milyen ellenőrzött tudással rendelkezik, miből származik ez a tudás, és milyen függőségek vagy korlátozások kapcsolódnak hozzá. A háló nem dekoratív „AI-agy”, és nem állít automatikus tanulást. Kizárólag a Core által kiadott, eredet- és állapotjelölt pillanatképet jelenítheti meg.

## Három elkülönített háló

1. **Képességháló:** komponensek, Skills, agentek, integrációk, providerek, platformadapterek, Policy-k és jóváhagyási függőségek.
2. **Tudásháló:** ellenőrzött fogalmak és kapcsolatok, forrással, bizonyossággal és érvényességgel.
3. **Memóriaháló:** felhasználó által kontrollált, tartós rekordok és azok életciklusa. Az áttekintő nézet érzékeny tartalmat nem jeleníthet meg.

A három nézet összekapcsolható, de egy csomópont típusa és authority-szintje nem mosható össze. Egy AI-javaslat nem válhat tudássá vagy képességgé attól, hogy megjelent a gráfban.

## Kanonikus pillanatkép

A későbbi olvasási szerződés neve: `capability_knowledge_graph_snapshot.v1`.

Kötelező felső szintű mezők:

- `snapshot_id`, `schema_version`, `generated_at`;
- `owner_scope`, `source_revision`, `integrity_state`;
- `nodes`, `edges`;
- `origin`: `live`, `preview` vagy `planned`.

### Csomópont

Minden csomópont legalább ezt hordozza:

- stabil `node_id` és lokalizációs kulcs;
- `node_type`: system, capability, skill, agent, integration, provider, platform, policy, evidence, knowledge, memory vagy missing;
- `status`: discovered, installed, verified, available, active, degraded, blocked, revoked, missing vagy planned;
- Capability Level és verzió, ha értelmezhető;
- platform és kompatibilitás;
- forrás/provenance és bizonyosság;
- kockázati szint és szükséges jogosultság;
- létrehozási, ellenőrzési és utolsó használati idő;
- visszavonhatóság vagy eltávolíthatóság.

Az áttekintő válaszban titok, credential, hangminta, privát memóriatartalom, felhasználói üzenet vagy providerpayload nem szerepelhet.

### Kapcsolat

Engedélyezett első kapcsolatfajták:

- `provides`, `requires`, `governed_by`, `verified_by`;
- `uses`, `compatible_with`, `related_to`;
- `proposed_from`, `supersedes`, `blocked_by`.

Az irány kötelező. Folytonos vonal jelöli az ellenőrzött aktív, szaggatott a javasolt, pontozott a következtetett, piros tiltásjel a visszavont vagy blokkolt kapcsolatot.

## Állapotszínek

- szürke: felismert, hiányzó vagy még nem telepített;
- kék: telepített vagy rendelkezésre álló;
- zöld: ellenőrzött és használható;
- arany: aktív, fejlődő vagy jóváhagyásra vár;
- vörös: hibás, blokkolt vagy visszavont;
- lila: külső agent vagy provider, jól látható külső eredettel.

A szín önmagában nem hordozhat jelentést; ikon, szöveges címke és akadálymentes leírás is kötelező.

## Példa: kereskedési képesség

```text
capability.trading
  ├─ requires → agent.trader
  ├─ requires → integration.market_data
  ├─ governed_by → policy.financial.high_risk
  ├─ requires → approval.owner
  └─ verified_by → evidence.trading_agent_acceptance
```

Az agent telepítése önmagában nem jelenti, hogy a kereskedési képesség aktív. Hiányzó piaci adatkapcsolat, Policy, tulajdonosi jóváhagyás vagy elfogadási bizonyíték esetén a csomópont `blocked` vagy `planned`. A gráf nem ad pénzügyi autonómiát és nem hajt végre műveletet.

## Dashboard-viselkedés

- keresés, nagyítás, mozgatás és típus/állapot/platform szerinti szűrés;
- csomópontkattintásra részletpanel, nem közvetlen végrehajtás;
- új csomópont csak új Core snapshot után jelenhet meg;
- a növekedési animáció kikapcsolható és reduced-motion módban elmarad;
- stabil snapshot azonos elrendezési bemenetből reprodukálható;
- mobilon lista- és fókuszált részgráf az alap, nem zsúfolt teljes háló;
- a `preview` és `planned` adat mindig jól látható jelölést kap.

## Biztonsági határ

A Dashboard read-only fogyasztó. Nem tanít, nem kanonizál, nem módosít Memoryt, nem telepít agentet, nem aktivál Skillt és nem ad ApprovedActiont. Későbbi művelet csak külön Intent → Core → Policy → Review → ApprovedAction láncon indulhat.

## Elfogadási kapu

Az implementáció csak akkor jelölhető működőnek, ha:

1. létezik verziózott Core snapshot-szerződés és validátor;
2. minden node és edge eredete visszakövethető;
3. a Dashboard nem egészít ki hiányzó kapcsolatot saját logikából;
4. a Memory nézet nem szivárogtat érzékeny tartalmat;
5. a lokalizáció, billentyűzetes kezelés és reduced-motion működik;
6. ugyanaz a snapshot determinisztikusan tesztelhető.

## Megvalósított technikai alap

- `Core/capability_knowledge_graph.py`: zárt node-, edge-, státusz- és eredetmodell;
- determinisztikus snapshot-azonosító a rendezett, payloadmentes gráfból;
- Self Model, Capability Registry, Skill Runtime, Integration Catalog,
  Operation Contract és Policy metaadatok read-only összeállítása;
- `Core.describe_capability_knowledge_graph()`: kizárólag READY állapotban;
- `/api/dashboard/capability-graph`: Dashboard-session tokennel védett GET;
- Presentation worker proxy és típusos, read-only Dashboard Gateway kliens;
- céltesztek a determinisztikára, függőségekre, eredetre, ismeretlen
  végpontokra és tiltott capability-detail payloadokra.

A foundation még nem olvas Memory- vagy Knowledge-rekordokat. Ezek csak
későbbi, külön access-control és redaction szerződéssel kerülhetnek a gráfba.
