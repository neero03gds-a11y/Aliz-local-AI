# COGNITION 20.x — Local Cognitive System Vision

**Állapot:** Vision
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

## Első kutatási kapu

A `20.0` csak akkor válhat Planned állapotúvá, ha a Memory, Knowledge,
Context és Core közötti bizonyíték- és eredetszerződés elkülöníti:

1. a hiteles tényt;
2. a következtetést;
3. a bizonytalanságot;
4. a provider által generált javaslatot;
5. a felhasználó által jóváhagyott kanonikus emléket.
