# COGNITION 20.x — Local Cognitive System Vision

**Állapot:** `20.0–20.50` implementált Alpha-foundation; `20.9-B` Vision
**Hatókör:** saját helyi értelmezés, következtetés, válaszképzés és ellenőrzött tanulás

**Egységes állapot- és határértelmezés:**
[`ALIZ_COGNITIVE_FOUNDATION_BASELINE.md`](ALIZ_COGNITIVE_FOUNDATION_BASELINE.md)

## Alapelv

Az ALL-is-One nem egy AI-modell köré épített rendszer. Saját identitása,
alkotmánya, hiteles állapota és működési szabályai akkor is megmaradnak, ha az
aktuális nyelvi providert lecseréljük vagy kikapcsoljuk.

```text
Verified Facts + Context + Memory + Knowledge
        + Relationships + Patterns + Policy + Experience
                              ↓
                       Local Cognition
                              ↓
                    elég a bizonyosság?
                       /             \
                     igen            nem
                      ↓               ↓
               helyi válasz      AI Provider
                       \             /
                        Response Composition
```

## Felelősségi határ

- A **Core** birtokolja a hiteles rendszerállapotot és a hatáskört.
- A **Memory** tartós, javítható és törölhető emléket kezel.
- A **Context** célhoz kötött, minimális ténycsomagot állít össze.
- A **Knowledge** ellenőrzött fogalmakat és kapcsolatokat ad.
- A **Cognition** következtetést és válaszjavaslatot készít.
- A **Policy** eldönti, mi használható, tanulható vagy továbbítható.
- Az **AI Provider** opcionális elemző, nyelvi vagy kreatív közreműködő.

A Cognition nem írhat közvetlenül kanonikus memóriát, nem adhat
ApprovedActiont és nem hajthat végre Integrationt.

## Funkcionális felosztás

| Azonosító | Terület | Cél |
| --- | --- | --- |
| `20.0` | Cognition Boundary & Evidence Contract | forrás, bizonyosság, következtetés és tény szétválasztása |
| `20.1` | Perception and Semantic State Model | szöveg, hangátirat és rendszerállapot közös jelentésmodellje |
| `20.2` | Relationship and Pattern Model | személyek, objektumok, események és visszatérő minták kapcsolatai |
| `20.3` | Local Inference Engine | determinisztikus, magyarázható helyi következtetés |
| `20.4` | Planning Support | célokhoz lehetséges, még nem végrehajtható lépések |
| `20.5` | Response Composition Engine | hiteles állítások természetes, Language Profile szerinti megfogalmazása |
| `20.6` | Reflection Engine | eredmény és korábbi feltételezés összevetése |
| `20.7` | Learning Proposal & Canonicalization | visszavonható tanulási javaslat és jóváhagyott kanonizálás |
| `20.8` | Provider Escalation Policy | mikor, milyen minimális kontextussal kérhető AI-segítség |
| `20.9-A` | Human / AI / System Origin Model | minden minta és tanulási javaslat eredetének elkülönítése |
| `20.9-B` | Local Model Adaptation | későbbi helyi modell vagy finomhangolt provider biztonságos illesztése |
| `20.10` | Cognition Orchestrator | a címkézett helyi állítások válasz- és Reflection-láncának koordinációja |
| `20.11` | Escalation Gateway | elégtelen helyi eredmény policy-alapú átadása az AI Interaction felé |
| `20.12` | Provider Result Ingestion | engedélyezett AI-válasz untrusted, AI-attributed visszavétele |
| `20.13` | Controlled Hybrid Round Trip | local-first válasz, consent-gated providerhívás és ellenőrzött visszavétel |
| `20.14` | Response Evidence Manifest | válasz–állítás–evidence–eredet kapcsolat payloadmentes manifestje |
| `20.15` | Local Answer Sufficiency Policy | explicit confidence- és truth-status küszöb a helyi végső válaszhoz |
| `20.16` | Clarification Request Contract | hiányzó, konfliktusos vagy többértelmű adat korlátos visszakérdezése |
| `20.17` | Provider Suggestion Comparison | több AI-javaslat eredetmegőrző összevetése automatikus győztes nélkül |
| `20.18` | Cognition Audit Event Contract | döntési és átadási események payloadmentes audit-szerződése |
| `20.19` | Core Cognition Runtime Boundary | Core-tulajdonú szolgáltatás-életciklus és nyilvános belépési pont |
| `20.20` | Verified Canonical Learning Intake | explicit, hozzáférés-ellenőrzött Memory/Knowledge visszaolvasás Cognition-forrássá |
| `20.21` | Canonical Source Selection | explicit rekord- és predikátumkiválasztás |
| `20.22` | Local Knowledge Response | konfliktusmentes kanonikus forrásból helyi válasz |
| `20.23` | Contradiction Resolution Proposal | felhasználói döntést kérő konfliktusjavaslat |
| `20.24` | Local Response Confidence Gate | küszöb-, hiány- és konfliktusalapú útvonalválasztás |
| `20.25` | Knowledge Query Contract | alany-, predikátum-, forrástípus- és időpont-alapú helyi query |
| `20.26` | Local Answer Decision Pipeline | querytől a helyi válasz/clarification/provider-eligible döntésig |
| `20.27` | Answer Provenance View | közérthető, payloadmentes válaszeredet |
| `20.28` | Self Query Contract | explicit rendszer-önkérdések a sourced Self Model felett |
| `20.29` | Capability Development Explanation | current/potential/vision állapot helyi magyarázata |
| `20.30` | Capability and Knowledge Graph Contract | a képesség-, tudás- és memóriaháló eredetjelölt, read-only pillanatképe |

## Tanulási életciklus

```text
Megfigyelés
    ↓
forrás- és bizonyosságjelölt tanulási javaslat
    ↓
Policy és felhasználói kontroll
    ↓
kanonikus memória vagy elutasítás
    ↓
felülvizsgálható és visszavonható előzmény
```

Alacsony kockázatú automatikus tanulás csak későbbi, külön Policy alapján
nyílhat meg. Ez sem módosíthat programkódot vagy alkotmányos szabályt.

## COGNITION 20.0 — megvalósított bizonyítékhatár

A `Core/cognition_evidence.py` az első technikai alap. A meglévő Core-
forrásokat nem másolja új adattárba, hanem egységes, payloadmentes
bizonyítékhivatkozást és kötelezően címkézett állítást készít belőlük.

```text
State / Memory / Knowledge / Verified Task Context
                         ↓
            CognitionEvidenceReference
                         ↓
                CognitionStatement
                         ↓
 sourced / derived / untrusted / proposed
```

Kötelező invariánsok:

1. minden állításhoz legalább egy forráshivatkozás tartozik;
2. az állítás bizonyossága nem haladhatja meg a leggyengébb bizonyítékét;
3. inference csak `derived`, providereredmény csak `untrusted`, tanulási
   javaslat csak `proposed` lehet;
4. a réteg semmit nem jelölhet kanonikusnak;
5. a diagnosztika nem adja vissza a payload értékeit vagy a privát
   source-reference tartalmát;
6. nincs providerhívás, memóriaírás, Policy-döntés, ApprovedAction vagy
   Integration-végrehajtás.

## COGNITION 20.1 — megvalósított szemantikai állapotalap

A `Core/semantic_state.py` a 20.0 állításaiból egy explicit alanyhoz tartozó,
predikátumonként rendezett pillanatképet készít. Nem értelmez természetes
nyelvet és nem következtet hiányzó értéket.

- eltérő aktuális forrásérték: `conflicted`;
- csak lejárt bizonyíték: `expired_only`;
- csak múltbeli memóriaesemény: `historical_only`;
- csak következtetés: `derived_only`;
- csak providereredmény: `untrusted_only`;
- csak tanulási javaslat: `proposed_only`;
- egyértelmű aktuális forrásérték: `resolved`.

Csak a `sourced + resolved` érték kérhető le hiteles szemantikai értékként.
A többi állapot látható marad, de nem léphet elő ténnyé.

## COGNITION 20.2 — megvalósított kapcsolat- és mintajavaslati alap

A `Core/relationship_model.py` explicit, irányított kapcsolatokat kezel. A
kapcsolatot nem természetes nyelvből találja ki: a hívónak alanyt, relációt,
célt és a 20.0 szerinti címkézett forrásállítást kell adnia.

Ismétlődési javaslat csak akkor készülhet, ha:

1. ugyanaz az alany–reláció–cél él ismétlődik;
2. legalább két külön bizonyíték tartozik hozzá;
3. a bizonyíték aktuális és sourced;
4. az előfordulások időben elkülönülnek.

A javaslat `proposed`, nem kanonikus, nem jóslat, és nem eredményez automatikus
memória- vagy Knowledge-bejegyzést.

## COGNITION 20.3 — megvalósított determinisztikus inference-alap

A `Core/local_inference.py` explicit katalógusba regisztrált, névvel és pontos
verzióval ellátott szabályokat értékel. Az első szerződés szándékosan csak
típusszigorú equality-feltételt támogat.

- csak aktuális, `resolved + sourced` szemantikai érték használható;
- hiány, konfliktus vagy nem sourced input megállítja a szabályt;
- a kimenet minden esetben `derived` CognitionStatement;
- a kimeneti bizonyosság a szabály capje és a leggyengébb input alatt marad;
- a szabályazonosító, verzió és következtetési alany derivációs metaadat;
- nincs providerhívás, szabálygenerálás, memóriaírás, jóváhagyás vagy művelet.

## COGNITION 20.4 — megvalósított nem végrehajtható tervezési alap

A `Core/planning_support.py` explicit célból és CognitionStatement-
bizonyítékból sorrendezett tervjavaslatot készít. Minden lépés kötelezően
megnevezi a szükséges szimbolikus kapukat:

- Capability;
- Policy;
- Approval;
- Context;
- User Choice.

A lépések csak inert megjelenítési összefoglalót tartalmaznak; nincs
strukturált parancs-, útvonal- vagy credentialmező és nincs végrehajtható
callback. A javaslat nem Task, nem jóváhagyott és nem végrehajtható. Külön
Core-folyamat nélkül egyik lépése sem válhat OperationRequestté vagy
ActionProposallá.

## COGNITION 20.5 — megvalósított helyi válasz-összeállítási alap

A `Core/response_composition.py` nyelvfüggetlen válaszszegmenseket készít
kizárólag címkézett `CognitionStatement` objektumokból. Az első nyelvi
szerződés:

1. kizárólag címkézett állításból kell épülnie;
2. explicit nyelv- és stílusprofilt használ;
3. jeleznie kell a bizonytalanságot és a konfliktust;
4. el kell különítenie a tényt, következtetést és javaslatot;
5. nem állíthat hozzáférést, képességet vagy végrehajtást bizonyíték nélkül.

Az alapértelmezett nyelv `hu-HU`, az első fallback `en-US`. A fact,
inference, uncertainty és suggestion külön szegmenstípus és külön látható
nyelvi címke. Az első szerződés állításonként egy skalár mezőt fogad, és
explicit subject-azonosítót követel. Nem hív AI-providert, nem ír memóriát,
nem kanonizál, nem ad jóváhagyást és nem hajt végre műveletet. A diagnosztika
nem tartalmazza a megfogalmazott szöveget vagy az állítás értékét.

## COGNITION 20.6 — megvalósított Reflection alap

A `Core/reflection_engine.py` a helyileg összeállított válasz után ellenőrzi,
hogy minden szegmenshez megvan-e az eredeti állítás, az evidence-azonosítók,
a truth-statusnak megfelelő címke és a változatlan confidence. Az eredmény
`verified` vagy `review_required`.

A Reflection nem írja át a választ, nem módosít bizonyítékot, nem hoz létre
tanulást, nem ír memóriát és nem ad műveleti jogot. A diagnosztika csak az
eltérések típusát mutatja; a válasz és az állítás payloadja nem jelenik meg.

## COGNITION 20.7 — megvalósított Learning Proposal és kanonizálási kapu

A `Core/learning_canonicalization.py` ellenőrzött Reflection és sourced vagy
derived állítások alapján visszavonható tanulási javaslatot készít. Untrusted
vagy proposed állítás nem támogathat kanonikus tanulást. Az explicit review
elfogadhatja vagy elutasíthatja a javaslatot.

Az elfogadás csak `accepted_for_canonicalization` jogosultsági állapotot ad egy
későbbi, külön Memory/Knowledge írási folyamathoz. A modul maga soha nem ír
rekordot, és a javaslat `is_canonical` értéke mindig hamis.

## COGNITION 20.8 — megvalósított Provider Escalation Policy alap

A `Core/provider_escalation.py` eldönti, hogy helyi vagy távoli provider
segítsége policy szerint engedett, tiltott vagy külön hozzájárulást igényel.
A döntés figyelembe veszi az adatbesorolást, az útvonalat és az explicit távoli
hozzájárulást. A confidential adat alapértelmezésben nem mehet távoli útra.

A policy nem hív providert, nem épít payloadot, nem kezel credentialt és nem
küld adatot. Az `allowed` csak azt jelenti, hogy egy külön AI Interaction
folyamat továbbléphet a meglévő adatminimalizálási és jóváhagyási kapukhoz.

## COGNITION 20.9-A — megvalósított Human / AI / System Origin Model

A `Core/origin_attribution.py` minden felhasznált állításhoz explicit human,
AI vagy system eredetet rendel. Embernél identity-hivatkozás, AI-nál provider,
modell és modellverzió, rendszernél komponens és komponensverzió kötelező.
Hangminta, credential, prompt vagy providerpayload nem része a szerződésnek.

Az AI-eredetű, untrusted minta bekerülhet tanulási javaslatként, de kötelezően
`requires_independent_verification` állapotot kap. Emberi vagy hiteles
rendszerbizonyíték nélkül nem fogadható el kanonizálásra. Így a rendszer
tanulhat AI-mintákból, miközben azok nem mosódnak össze emberi szándékkal,
élménnyel vagy az ALL-is-One saját megfigyelésével.

## Következő kutatási kapu

A `20.9-B — Local Model Adaptation` csak verziózott dataset-, értékelési,
rollback-, provenance- és modellkiadási szerződéssel nyílhat meg. A helyi
modell provider marad; nem válhat Core-authorityvá vagy automatikus
önmódosítási úttá.

## COGNITION 20.10 — megvalósított helyi Cognition Orchestrator

A `Core/cognition_orchestrator.py` a már címkézett és upstream ellenőrzött
állításokból meghívja a Response Composition és Reflection réteget. Eredménye
`local_response`, `review_required` vagy `insufficient_input`. Nem talál ki
inputot, nem végez rejtett szemantikai átalakítást és nem hív providert.

## COGNITION 20.11 — megvalósított Escalation Gateway

A `Core/cognition_escalation_gateway.py` a teljes, Reflection-verified helyi
választ megtartja helyben. Csak elégtelen vagy review-t igénylő eredménynél
értékeli a Provider Escalation Policy döntését. A Gateway provider handoffot
engedélyezhet, consentet kérhet vagy megtagadhatja az eszkalációt, de maga
soha nem hív modellt és nem küld adatot.

Az `INTERACTION 5.26` egységes, Presentation-semleges nézetet készít ezekből
az eredményekből a későbbi Dashboard számára.

## COGNITION 20.12 — megvalósított Provider Result Ingestion

A `Core/provider_result_ingestion.py` csak korábban engedélyezett handoffhoz
tartozó, sikeres és pontos provider/modell-egyezést mutató AI Interaction
eredményt fogad. A modellverzió explicit kötelező, a tartalom korlátos.

A visszaérkező tartalom `provider_suggestion`, `untrusted` truth-status és
`AIOrigin(provider, model, version)` jelölést kap. Ugyanazon Response
Composition–Reflection–Interaction láncon jelenik meg, ezért a felületen
bizonytalanságként látható. Nem válik ténnyé, emberi eredetté, memóriává,
jóváhagyássá vagy műveletté.

## COGNITION 20.13 — megvalósított Controlled Hybrid Round Trip

A `Core/hybrid_cognition.py` egy szolgáltatásban vezeti végig a local-first
folyamatot. Reflection-verified helyi válasznál a providert akkor sem hívja,
ha providerparamétert kapott. Elégtelen inputnál betartja a denied, consent és
handoff állapotot; csak allowed handoff, pontos provider/modell-egyezés és
explicit modellverzió után hívja az AI Interaction Service-t.

A sikeres eredmény a `20.12` ingestion útján AI-origin uncertaintyként tér
vissza. Providerhibánál nem készül generált tartalom; az Interaction szerződés
`provider_failed` és `retry` állapotot ad. A szolgáltatás továbbra sem ír
memóriát és nem indít műveletet.

## COGNITION 20.14–20.18 — bizonyíthatósági és felhasználói kontrollcsomag

- `20.14 Response Evidence Manifest`: Reflection-verified válaszhoz
  statement-, evidence-, origin- és confidence-hivatkozást ad payload nélkül.
- `20.15 Local Answer Sufficiency Policy`: külön küszöböt ad sourced tényhez
  és inference-hez; untrusted vagy proposed tartalom alapból nem lehet végső
  helyi válasz.
- `20.16 Clarification Request Contract`: hiányzó, konfliktusos vagy több
  lehetséges cél esetén szimbolikus mezőhöz kötött, lokalizált visszakérdezést
  készít, rejtett végrehajtás nélkül.
- `20.17 Provider Suggestion Comparison`: legalább két AI-javaslat provider-,
  modell- és verzióeredetét megtartva jelzi az eltérést, de nem választ
  automatikus győztest és nem szavaz meg igazságot.
- `20.18 Cognition Audit Event Contract`: a helyi válasz, clarification,
  handoff, ingestion és learning review eseményeit kizárólag hivatkozásokkal
  írja le; felhasználói vagy providerpayloadot nem tartalmaz.

## COGNITION 20.19 — Core Cognition Runtime Boundary

A teljes local-first hibrid lánc Core-tulajdonú szolgáltatáshatárt kap. A
határ explicit `created`, `ready`, `degraded` és `stopped` életciklust,
payloadmentes állapotképet és kérés-számlálót tart fenn. A Core csak READY
állapotban adhat át Cognition-kérést; hiányzó hibrid implementációnál a Core
elindulhat degradált állapotban, de Cognition-választ nem állíthat elő.

Ez nem Dashboard-integráció. A nyilvános Core-belépési pont később CLI,
natív Dashboard, mobil vagy más Interaction-felület közös szerződése lehet.

## MEMORY 9.2 — jóváhagyott tanulás kanonikus írási kapuja

A `20.7` tanulási proposal és explicit review önmagában továbbra sem ír
memóriát. A külön írási szolgáltatás csak az elfogadott, megfelelő proposalhoz
tartozó, független ellenőrzést már nem igénylő review-t fogadja. A reviewernek
helyi tulajdonosnak vagy jogosult felnőttnek kell lennie; ugyanaz a review csak
egyszer használható. Az eredmény privát, személyes, törlésig megőrzött Memory
vagy Knowledge rekord, teljes Cognition-provenance-szal. Konfigurált Storage
esetén a tartós mentés az in-memory RecordStore-ba vétel előtt történik.

## COGNITION 20.20 — Verified Canonical Learning Intake

A jóváhagyott tanulás csak explicit rekordkiválasztás után térhet vissza a
Cognition bemenetére. A `RecordStore` ellenőrzi a hozzáférést és lejáratot; a
kapu ezen felül kizárólag az `approved_learning.v1` sémát és Memory/Knowledge
típust fogadja. A kimenet `sourced`, megtartja a rekord- és provenance-
hivatkozást, de nem keres a teljes memóriában, nem módosít rekordot, nem tanul
automatikusan és nem ad át tartalmat providernek.

## COGNITION 20.21–20.24 — explicit helyi tudásválasz

A `20.21` nem keres szabadon a memóriában: requesterhez, konkrét rekordokhoz
és opcionális predikátum-allowlisthez köti a forráscsomagot. A `20.22` ebből
csak konfliktusmentes állapot esetén készít provider nélküli, Reflection-
ellenőrzött választ. A `20.23` konfliktusnál megőrzi az összes statement- és
evidence-hivatkozást, de nem választ igazságot. A `20.24` a szükséges
predikátumok és konfigurált confidence-küszöb alapján helyi választ,
clarificationt vagy providersegítségre jogosult állapotot ad; providerhívás
továbbra is a korábbi policy- és consent-kapuk feladata.

## COGNITION 20.25–20.27 — strukturált tudáskérdés és eredet

A query requesterhez, alanyhoz, predikátumokhoz, engedélyezett Memory/
Knowledge forrástípusokhoz és opcionális időponthoz kötött. A pipeline
ugyanazokat a `20.21–20.24` kapukat használja, ezért nem hoz létre második
döntési logikát. A kimenet helyi válasz, lokalizált clarification vagy
providersegítségre jogosult állapot lehet. A provenance-nézet megmutatja az
útvonalat, forrástípusokat, minimum confidence-t és konfliktust, de nem
tartalmaz rekord- vagy válaszpayloadot.

## COGNITION 20.28–20.29 — ellenőrizhető rendszer-önismeret

A Self Model biztonságos skalár megfigyelései `self_model` source-kinddal,
egységes `system.all-is-one` alannyal kerülhetnek a Cognition határára. Az
explicit Self Query csak Identity, Capability, Limitation, Component vagy
Runtime domaint választ; nem kér providertől önleírást. A Capability
Development Explanation a jelenlegi képességeket, megfigyelt hiányokat,
ismert fejlesztési úttal rendelkező potenciált és ellenőrizetlen Visiont
külön számolja és magyarázza.

## COGNITION 20.30 — megvalósított képesség- és tudásháló-alap

A rendszer-önismeret későbbi vizuális olvasási modellje külön kezeli a
képességeket, az ellenőrzött tudást és a felhasználó által kontrollált
memóriát. A Dashboard csak Core által kiadott, eredet- és állapotjelölt
snapshotot jeleníthet meg; nem találhat ki kapcsolatot, nem tanulhat és nem
aktiválhat képességet. A Core snapshot, validátor, katalógus-összeállító és
tokenvédett read-only Gateway elkészült. A részletes szerződés:
`Docs/COGNITION_20.30_CAPABILITY_KNOWLEDGE_GRAPH.md`.
