# COGNITION 20.x — Local Cognitive System Vision

**Állapot:** `20.0–20.4` Implemented alap; `20.5–20.9` Vision
**Hatókör:** saját helyi értelmezés, következtetés, válaszképzés és ellenőrzött tanulás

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

## Tervezett felosztás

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
| `20.9` | Local Model Adaptation | későbbi helyi modell vagy finomhangolt provider biztonságos illesztése |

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

## Következő kutatási kapu

A `20.5 — Response Composition Engine` előtt el kell dönteni a helyi
válaszképzés első nyelvi szerződését. Minden válasznak:

1. kizárólag címkézett állításból kell épülnie;
2. nyelv- és stílusprofilt kell használnia;
3. jeleznie kell a bizonytalanságot és a konfliktust;
4. el kell különítenie a tényt, következtetést és javaslatot;
5. nem állíthat hozzáférést, képességet vagy végrehajtást bizonyíték nélkül.
