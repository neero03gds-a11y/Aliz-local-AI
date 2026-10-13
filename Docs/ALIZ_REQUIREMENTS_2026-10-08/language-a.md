# Nyelvi architektúra, input, párbeszéd és kimenet

[Áttekintés](../ALIZ_REQUIREMENT_MODULE_GAP_MAP.md) · [Forrásjegyzék](source-index.md) · [Modulindex](module-index.md)

A teszthivatkozások a meglévő részfunkciók tesztforrásai; nem igazolják a teljes követelményt. Az elfogadási feltétel a még szükséges célpróba. A célmodul tervezett logikai hely, nem létezési állítás.

## ALIZ-D22-01

**A Language System belső Knowledge–Skill–Runtime rétegekből álljon, saját agent-identitás vagy célrendszer nélkül.**

Forrás: [D22 P0004-P0012](source-text/D22.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A domain jelenleg életciklus és envelope, nem nyelvi runtime. |
| Célmodul | ALL-is-One/Language/Runtime/pipeline.py; ALL-is-One/Language/Contracts/skill_contract.py |
| Elfogadási feltétel | Két teszt-Skill cseréje ne változtassa a Core authorityt vagy identitást; a runtime ne tároljon saját célrendszert. |
| Elsőbbség / eltérés | A P0012/P0078 agent-maradványait a P0011 explicit nem-Agent szabály és D65 szerint kell olvasni. |

## ALIZ-D22-02

**Common és nyelvspecifikus Language Knowledge különüljön el a fogalmi tudástól; egy lexéma több sense-t, egy concept több nyelvet fogadhasson.**

Forrás: [D22 P0013-P0056](source-text/D22.txt), [D65 P0140-P0159](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak hivatkozási típusok vannak; registry, Common/hu tananyag nincs. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/; ALL-is-One/Knowledge/Language/hu/; ALL-is-One/Knowledge/Concepts/Concepts/ |
| Elfogadási feltétel | A kar két sense-e külön conceptre; kutya/dog ugyanarra a conceptre mutasson, nyelvi adatok nélkül a Core-ban. |
| Elsőbbség / eltérés | D22 concept_registry útvonala helyett a 2026-09-18-i D65 P0140-P0159 Knowledge/Concepts az irányadó. |

## ALIZ-D22-03

**Magyar morfológiai szerkezetet és jelentésmódosítást kezeljen; a szabályos kimenet mellett tolerálja a zajos bemenetet.**

Forrás: [D22 P0057-P0063](source-text/D22.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Morfológiai és helyesírási nyelvi feldolgozás hiányzik. |
| Célmodul | ALL-is-One/Language/Morphology/; ALL-is-One/Language/Input/Normalization/ |
| Elfogadási feltétel | Ismeretlen ragozott alakra jelölt elemzés; ékezetelhagyásra nem romboló javaslat; eredeti szöveg megőrzése. |

## ALIZ-D22-04

**Erőforrás- és licencmanifest őrizze verziót, forrást, capabilityt, kategóriát, telepítési/ellenőrzési státuszt és terjesztési feltételeket.**

Forrás: [D22 P0064-P0075](source-text/D22.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs Language resource/license registry vagy importált rekordhoz licenclánc. |
| Célmodul | ALL-is-One/Knowledge/Language/resource_registry.json; ALL-is-One/Knowledge/Language/license_registry.json |
| Elfogadási feltétel | CORE/OPTIONAL/EXTERNAL három próbaerőforrása közül tiltott bundlingú ne kerüljön kiadásba; rekordból pontos forrásverzió visszakereshető. |

## ALIZ-D22-05

**Külső formátumokat adapter normalizáljon; a kis nyelvi Skills bemenete, kimenete, függősége és hibamódja deklarált legyen.**

Forrás: [D22 P0076-P0087](source-text/D22.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs lexikai adapter vagy nyelvi Skill-pipeline. |
| Célmodul | ALL-is-One/Language/Runtime/resource_adapters/; ALL-is-One/Language/Contracts/skill_contract.py |
| Elfogadási feltétel | Két külön forrásformátum azonos belső lookup-sémát adjon; hiányzó erőforrás deklarált hibává váljon. |

## ALIZ-D22-06

**Cserélhető LLM csak jelölt értelmezést adjon; Structured Meaning külön rögzítse a beszélőt, nyelvet, intentet, célt, időt, feltételt, bizonytalanságot és eredetet.**

Forrás: [D22 P0088-P0106](source-text/D22.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | StructuredMeaning üres NOT_INTERPRETED keret; nincs szemantikai mezőfeldolgozás. |
| Célmodul | ALL-is-One/Language/Contracts/structured_meaning.py; ALL-is-One/Language/Semantics/ |
| Elfogadási feltétel | A holnap este hétkor kerti világítás példáján explicit idő/cél/intentséma; authorization továbbra to_be_checked, nulla végrehajtás. |

## ALIZ-D22-07

**Core-eredményből szöveg/TTS készülhessen változatlan döntéssel; ASR-bizonytalanság és felhasználói bizonytalanság külön maradjon.**

Forrás: [D22 P0107-P0117](source-text/D22.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | ResponseCompositionService azonos bizonyítékos szegmenseket fix hu/en sablonokkal ad; új ResponsePlan passthrough, MeaningDiff NOT_EVALUATED. Nem általános megfogalmazó/verifier. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Fix sablon/passthrough van; nincs MeaningDiff vagy ASR–user uncertainty modell. |
| Célmodul | ALL-is-One/Language/Generation/MeaningDiff/; ALL-is-One/Language/Input/Speech/ |
| Elfogadási feltétel | A nem engedélyezett művelet válasza egyetlen realizációban se váljon elvégzetté; rosszul hallott név ne legyen felhasználói habozás. |

## ALIZ-D22-08

**Új nyelv ne igényelje a személyes/fogalmi tudás újratanítását; kétirányú integrációs és hibás/ambivalens nyelvi tesztkészlet kell.**

Forrás: [D22 P0118-P0125](source-text/D22.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | ResponseCompositionService azonos bizonyítékos szegmenseket fix hu/en sablonokkal ad; új ResponsePlan passthrough, MeaningDiff NOT_EVALUATED. Nem általános megfogalmazó/verifier. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A hu/en sablon nem többnyelvű értési tesztcsomag. |
| Célmodul | ALL-is-One/Language/Multilingual/; ALL-is-One/Language/tests/integration/ |
| Elfogadási feltétel | Ugyanaz a személyes tény magyar és angol kérdésre azonos conceptből jöjjön; morfológia/intent/referencia/generation ellenpéldák is legyenek. |

## ALIZ-D22-09

**A nyelvi interpretáció ne hozzon létre jogosultságot; személyes szóhasználat scope-ja és tanulása különüljön el az importtól és kódfejlesztéstől.**

Forrás: [D22 P0126-P0140](source-text/D22.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | Core-authority és a meglévő provider-út megmaradt; nyelvi envelope nem actionable/canonical; denied remote nulla, engedett út egy providerhívását leíró tesztek. Átfogó nyelvi/approval regresszió nincs itt igazolva; tesztek nem futottak. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Authority scaffold fennáll; személyes lexikai scope és nyelvi tanulási út hiányzik. |
| Célmodul | ALL-is-One/Language/Learning/; ALL-is-One/Knowledge/Language/Personal/; ALL-is-One/Language/UncertaintyRepair/ |
| Elfogadási feltétel | Családi becenév csak a kijelölt személy/projekt scope-ban oldódjon fel; ambiguous action kérdezzen és ne hajtson végre. |

## ALIZ-D22-10

**Sémák, forrásolt magyar adat, registryk, adapterek, kis Skills és tesztek előzzék a teljes runtime-ot; saját neurális modellek jelöltként kapcsolódjanak.**

Forrás: [D22 P0141-P0159](source-text/D22.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát ad; nincs modell, tanítás, inferencia vagy kalibráció. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Neural disabled; nincs felügyelt adat vagy competency suite a későbbi modellekhez. |
| Célmodul | ALL-is-One/Language/Neural/; ALL-is-One/Language/Learning/training_examples/; ALL-is-One/Language/tests/competency/ |
| Elfogadási feltétel | Runtime-kapu csak sémák/adatlicenc/tesztfeltételek teljesülésekor nyíljon; modellcsere és OFF mellett authority változatlan. |
| Elsőbbség / eltérés | D22 végleges könyvtárlezárást 01.Z-hez köti; az inventoryban önálló 01.Z nincs. D65 ad irányt, nem a hiányzó lezárás bizonyítéka. |

## ALIZ-D22-11

**Az eredeti bejövő szöveg és kérés provenance-e maradjon meg a Language belépési keretben.**

Forrás: [D22 P0096-P0096](source-text/D22.txt). Állapot: **Megvalósított, szűk hatókörben**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/Core.handle_user_interaction megőrzi a raw text, input_id, request_id, source, conversation_id és requested_at adatot. test_language_preserves_turn_provenance_without_claiming_understanding_or_delivery olvasva; tesztfutás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A szűk raw/provenance határ megvan; ez nem normalizálás vagy jelentésértés. |
| Célmodul | ALL-is-One/Language/contracts.py; ALL-is-One/Core/core.py |
| Elfogadási feltétel | Üresen kívüli Unicode/whitespace/tagadó szöveg input_id/request_id/source/session/requested_at adatai változatlanul kerüljenek a keretbe. |

## ALIZ-D22-12

**A jelenlegi Language szerződés önmagában ne állíthasson ki végrehajtási jogosultságot vagy kanonikus jelentést.**

Forrás: [D22 P0105-P0106](source-text/D22.txt), [D22 P0127-P0130](source-text/D22.txt). Állapot: **Megvalósított, szűk hatókörben**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | StructuredMeaning kizárólag actionable=False/canonical=False, MeaningDiff verified=False állapotot enged; LanguageDomain nem hív providert és nem hajt végre. test_contracts_cannot_promote_candidates_or_mutate_empty_semantics és provider-once tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A passzív szerződés határa megvan; későbbi értelmező/runtime esetén új authority-regresszió szükséges. |
| Célmodul | ALL-is-One/Language/contracts.py; ALL-is-One/Language/domain.py; ALL-is-One/Core/core.py |
| Elfogadási feltétel | StructuredMeaning actionable=True vagy canonical=True és hamis verified MeaningDiff konstrukciója elutasított, provider-hívás csak a régi Core úton. |

## ALIZ-D23-01

**DialogueTurn és DialogueState különüljön el a transcripttől és tartós Memorytól, azonosítható résztvevőkkel és környezettel.**

Forrás: [D23 P0012-P0025](source-text/D23.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>); [ALL-is-One/Core/interaction_session.py](<../../ALL-is-One/Core/interaction_session.py>) |
| Kódmegfigyelés | WorkingMemorySnapshot session/revision/expiry, legfeljebb32 címkézett elem; UserInteractionService átmeneti előzmény/referenciák. Nincs forrás szerinti DialogueState/OpenQuestionStack/grounding. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Csak átmeneti provider history és WorkingMemory van. |
| Célmodul | ALL-is-One/Language/Dialogue/contracts.py; ALL-is-One/Language/Dialogue/state.py |
| Elfogadási feltétel | Turn felvétele frissítse a strukturált állapotot, de ne hozzon létre tartós emléket; sessionhatár ne keveredjen. |

## ALIZ-D23-02

**Adjacency pair, függő válasz, OpenQuestionStack és TopicStack explicit követhető legyen.**

Forrás: [D23 P0026-P0042](source-text/D23.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs kérdés/pár/téma állapotgép. |
| Célmodul | ALL-is-One/Language/Dialogue/question_stack.py; ALL-is-One/Language/Dialogue/topic_stack.py |
| Elfogadási feltétel | Beágyazott pontosító kérdés után a válasz a belső kérdést oldja, majd az eredeti feladat folytatható marad. |

## ALIZ-D23-03

**Common ground, grounding és backchannel külön státusz; repair megőrizze a javított közlés kapcsolatát.**

Forrás: [D23 P0043-P0060](source-text/D23.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs közös alap vagy grounding modell. |
| Célmodul | ALL-is-One/Language/Dialogue/grounding.py; ALL-is-One/Language/Dialogue/repair.py |
| Elfogadási feltétel | Az értem visszajelzés ne jelentsen tényigazolást/engedélyt; javítás visszahivatkozzon az eredeti turnre. |

## ALIZ-D23-04

**Turn-taking, interruption, többfordulós feladat, initiative és goal-shift saját állapotkezelést kapjon.**

Forrás: [D23 P0061-P0089](source-text/D23.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A korlátos voice lifecycle nem társalgási állapot. |
| Célmodul | ALL-is-One/Language/Dialogue/turn_manager.py; ALL-is-One/Language/Dialogue/task_tracker.py |
| Elfogadási feltétel | Félbeszakításkor a függő kérdés maradjon meg; témaváltás ne törölje automatikusan a nyitott feladatot. |

## ALIZ-D23-05

**Több résztvevő elkülönítése, veszteségjelölt kontextustömörítés és DialogueCheckpoint szükséges.**

Forrás: [D23 P0090-P0102](source-text/D23.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>); [ALL-is-One/Core/interaction_session.py](<../../ALL-is-One/Core/interaction_session.py>) |
| Kódmegfigyelés | WorkingMemorySnapshot session/revision/expiry, legfeljebb32 címkézett elem; UserInteractionService átmeneti előzmény/referenciák. Nincs forrás szerinti DialogueState/OpenQuestionStack/grounding. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs participantszintű állapot/checkpoint; egyszerű előzménykorlát működik. |
| Célmodul | ALL-is-One/Language/Dialogue/participants.py; ALL-is-One/Language/Dialogue/checkpoint.py |
| Elfogadási feltétel | Két beszélő azonos igen válasza csak saját címzetti kontextusához kapcsolódjon; tömörítés után nyitott kérdés visszaállítható. |

## ALIZ-D23-06

**Neurális javaslat ne legyen kanonikus DialogueState; Core döntsön engedélyről és tartós write-backről.**

Forrás: [D23 P0103-P0115](source-text/D23.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát ad; nincs modell, tanítás, inferencia vagy kalibráció. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Neural disabled, nincs dialogue-jelöltvalidátor. |
| Célmodul | ALL-is-One/Language/Dialogue/validator.py; ALL-is-One/Language/Neural/dialogue_candidates.py |
| Elfogadási feltétel | Hamis modelljavaslat ne emeljen megerősített állapotba, és ne hozzon létre approvalt. |

## ALIZ-D23-07

**Párbeszéd-korpuszok kód/adat/annotáció licence és konkrét verziója külön nyilvántartást, felhasználási döntést igényel.**

Forrás: [D23 P0116-P0179](source-text/D23.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs dialogue resource manifest vagy kiadási szűrő. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/manifests/dialogue_resources.json; ALL-is-One/Knowledge/Language/licenses/ |
| Elfogadási feltétel | Minden kiválasztott datasethez konkrét hash/licenc/felhasználás; korlátozott adat ne kerüljön terjesztett fixture-be. |
| Elsőbbség / eltérés | A dokumentum erőforrás-állításai nem jelenlegi licencigazolások; e feladatban nincs webes frissítés. |

## ALIZ-D23-08

**Külső párbeszédforrásokból saját sémák és tesztek származzanak, ne egy kész framework legyen a Dialogue authority.**

Forrás: [D23 P0180-P0246](source-text/D23.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A forrás→belső rekord→teszt származtatási lánc hiányzik. |
| Célmodul | ALL-is-One/Language/Dialogue/resource_adapters/; ALL-is-One/Knowledge/Language/Common/dialogue/ |
| Elfogadási feltétel | Két forrás eltérő turn/pair jelölése ugyanarra a belső sémára normalizálódjon, eredet megőrzésével. |

## ALIZ-D23-09

**A dokumentált turn/state/question/pair/topic/grounding/checkpoint sémák és bejövő–állapotfrissítő–kimenő adatfolyam implementálandó.**

Forrás: [D23 P0247-P0279](source-text/D23.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs a felsorolt szerződésekből futó pipeline. |
| Célmodul | ALL-is-One/Language/Dialogue/contracts.py; ALL-is-One/Language/Dialogue/pipeline.py |
| Elfogadási feltétel | Sémahibás frissítést utasítson el; sikeres frissítés előző/új verzióval és turnazonosítóval auditálható. |
| Elsőbbség / eltérés | D23 és D24 azonos 2026-09-09-i dátummal eltérő mezőneveket ad; kompatibilitási döntés kell, nem dátum alapján önkényes kiválasztás. |

## ALIZ-D23-10

**Párbeszédfenntartás teljes kompetenciatesztje vizsgálja rövid válasz, megszakítás, témaváltás, résztvevő és téves grounding eseteit.**

Forrás: [D23 P0280-P0304](source-text/D23.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs fejezet szerinti dialogue competency tesztcsomag. |
| Célmodul | ALL-is-One/Language/tests/dialogue/ |
| Elfogadási feltétel | Pozitív/negatív többfordulós tesztekben nincs elveszett nyitott kérdés, rossz referens vagy backchannelből approval. |

## ALIZ-D24-01

**Turn, turn-taking, adjacency pair és insertion sequence külön, explicit DialogueState-be kapcsolódó objektum legyen.**

Forrás: [D24 P0004-P0038](source-text/D24.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>); [ALL-is-One/Core/interaction_session.py](<../../ALL-is-One/Core/interaction_session.py>) |
| Kódmegfigyelés | WorkingMemorySnapshot session/revision/expiry, legfeljebb32 címkézett elem; UserInteractionService átmeneti előzmény/referenciák. Nincs forrás szerinti DialogueState/OpenQuestionStack/grounding. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs strukturált pár/turn gráf; transcript önmagában nem elég. |
| Célmodul | ALL-is-One/Language/Dialogue/contracts.py |
| Elfogadási feltétel | Kérdés–pontosítás–válasz szekvenciában mindkét pár és résztvevő rekonstruálható, a transcript törlésétől független strukturális tesztben. |

## ALIZ-D24-02

**PendingInteraction, OpenQuestionStack és TopicStack tartsa a nyitott ügyeket és válaszcélokat.**

Forrás: [D24 P0039-P0056](source-text/D24.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyitott kérdés életciklus és témavisszatérés. |
| Célmodul | ALL-is-One/Language/Dialogue/question_stack.py; ALL-is-One/Language/Dialogue/topic_stack.py |
| Elfogadási feltétel | Két nyitott kérdésre érkező igen ne zárjon automatikusan mindkettőt; pontosítás után csak a kijelölt záruljon. |

## ALIZ-D24-03

**Grounding/backchannel, task argument, initiative, több résztvevő, repair és overlap eltérő párbeszédjelenségként tárolandó.**

Forrás: [D24 P0057-P0091](source-text/D24.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Hiányoznak a megkülönböztetett állapotesemények. |
| Célmodul | ALL-is-One/Language/Dialogue/events.py; ALL-is-One/Language/Dialogue/grounding.py |
| Elfogadási feltétel | Ühüm ne töltse engedélyezettként a task slotot; átfedő beszéd és félbehagyott javítás jelölt maradjon. |

## ALIZ-D24-04

**Goal-shift, tömörítés és checkpoint ne veszítse a függő kérdést/bizonytalanságot; neural input/output strukturált jelölt legyen.**

Forrás: [D24 P0092-P0116](source-text/D24.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát ad; nincs modell, tanítás, inferencia vagy kalibráció. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs szemantikus tömörítés/checkpoint validálás. |
| Célmodul | ALL-is-One/Language/Dialogue/checkpoint.py; ALL-is-One/Language/Neural/dialogue_candidates.py |
| Elfogadási feltétel | Tömörítés előtti és utáni nyitott kérdés-, cél- és bizonytalansághalmaz egyezzen; modell ne dönthessen authorityról. |

## ALIZ-D24-05

**A kanonikus dialogue-fogalmak, relációk és runtime sémák külön rétegbe kerüljenek.**

Forrás: [D24 P0117-P0167](source-text/D24.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincsen Common dialogue registry vagy runtime eseményséma. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/dialogue/; ALL-is-One/Language/Dialogue/contracts.py |
| Elfogadási feltétel | Kanoni fogalom változtatása verziózott legyen; session turn ne kerülhessen Common fogalmi táblába. |

## ALIZ-D24-06

**Magyar diskurzusjelölők és rövid válaszok csak aktív kérdés, téma és kontextus alapján értelmezhetők.**

Forrás: [D24 P0168-P0176](source-text/D24.txt), [D24 P0232-P0248](source-text/D24.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs magyar marker lexikon vagy short-answer resolver. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/dialogue/; ALL-is-One/Language/Dialogue/short_answer_resolver.py |
| Elfogadási feltétel | Igen/nem/az előző/mégsem több aktív referens mellett kérdezzen; megfelelő egyetlen kérdésnél célzottan frissítsen. |

## ALIZ-D24-07

**Datasetek és saját rekordok forrás/licenc/verzió/transzformáció/ellenőrzési provenance-t kapjanak.**

Forrás: [D24 P0177-P0205](source-text/D24.txt), [D24 P0417-P0427](source-text/D24.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs dialogue adatcsomag vagy mezőszintű provenance. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/manifests/dialogue_resources.json; ALL-is-One/Language/Dialogue/provenance.py |
| Elfogadási feltétel | Egy tanítópéldából az eredeti forrás és transzformáció visszakereshető; restricted példa kiadáskor kiszűrhető. |

## ALIZ-D24-08

**A megadott pozitív/negatív példák és tanult/személyes minták sémái ellenőrizhető fixture-ökké váljanak, személyes scope-pal.**

Forrás: [D24 P0206-P0231](source-text/D24.txt), [D24 P0249-P0283](source-text/D24.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Nincs dialogue fixture vagy scoped minta-store. |
| Célmodul | ALL-is-One/Language/tests/dialogue/fixtures/; ALL-is-One/Knowledge/Language/Personal/dialogue_patterns/ |
| Elfogadási feltétel | A hibás példa nem válhat engedéllyé; személyes válaszminta más felhasználónál nem érvényesül. |
| Elsőbbség / eltérés | D24 OpenQuestion állapotlistája ANSWERED, pozitív példája RESOLVED; azonos dokumentumon belüli névütközés rögzítendő. |

## ALIZ-D24-09

**Forrás→own canonical knowledge→runtime→learned pattern származtatás és könyvtárelkülönítés megvalósítandó.**

Forrás: [D24 P0284-P0366](source-text/D24.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak domain keret van; fejezet szerinti pipeline és adattár nincs. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/dialogue/; ALL-is-One/Language/Dialogue/; ALL-is-One/Language/Learning/dialogue/ |
| Elfogadási feltétel | Runtime-állapot, kanonikus definíció és tanult jelölt külön validátorral; függőségirány Core felé csak szerződés. |
| Elsőbbség / eltérés | Útvonalak a frissebb D65 Language/Dialogue és Knowledge/Language felosztásához igazítandók. |

## ALIZ-D24-10

**Nehézségi szintekkel, mérőszámokkal és kritikus hibákkal zárható le a dialogue kompetencia.**

Forrás: [D24 P0367-P0416](source-text/D24.txt), [D24 P0428-P0443](source-text/D24.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs mérhető dialogue regressziós suite/report. |
| Célmodul | ALL-is-One/Language/tests/dialogue/; ALL-is-One/Language/tests/metrics/dialogue.py |
| Elfogadási feltétel | A fejezet eseteihez elvárt state-diff, pair/answer pontosság és rossz grounding/approval kritikus hibaszám szerepeljen; kritikus hiba kizárja lezárást. |

## ALIZ-D25-01

**Epistemikus állapot, bizonytalanság oka és hatóköre különüljön el; missing/ambiguous/conflicting/unverified/out-of-scope ne mosódjon össze.**

Forrás: [D25 P0019-P0066](source-text/D25.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_clarification.py](<../../ALL-is-One/Core/cognition_clarification.py>) |
| Kódmegfigyelés | CognitionClarificationService.prepare három reasonre szimbolikus required_field/options és fix hu/en promptot készít. Nincs nyelvi bizonytalanság-detektor, megoldási állapotgép vagy repair. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A három CognitionClarification reason nem teljes nyelvi taxonómia. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/contracts.py; ALL-is-One/Knowledge/Language/Common/uncertainty/ |
| Elfogadási feltétel | Az öt állapot eltérő rekordot és stratégiát adjon; nem ismert adat ne legyen hamis vagy nulla bizonyosságú tény. |

## ALIZ-D25-02

**UncertaintyRecord forrással/alternatívákkal és detektorokkal készüljön; confidence legyen mért, ne nyelvi magabiztosság.**

Forrás: [D25 P0067-P0087](source-text/D25.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát ad; nincs modell, tanítás, inferencia vagy kalibráció. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs bizonytalanságrekord/detektor/kalibráció. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/detection.py; ALL-is-One/Language/UncertaintyRepair/calibration.py |
| Elfogadási feltétel | Azonos score külön kalibrációs háttérrel külön metadata; ismeretlen score ne kapjon kitalált számot. |

## ALIZ-D25-03

**Kalibrációs eszköz és kockázatos továbbhaladási stratégia cserélhető legyen; magas kockázatú bizonytalanság blokkoljon.**

Forrás: [D25 P0088-P0111](source-text/D25.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_clarification.py](<../../ALL-is-One/Core/cognition_clarification.py>) |
| Kódmegfigyelés | CognitionClarificationService.prepare három reasonre szimbolikus required_field/options és fix hu/en promptot készít. Nincs nyelvi bizonytalanság-detektor, megoldási állapotgép vagy repair. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | MAPIE-jellegű értékelő és risk-aware language gate nincs. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/strategy.py; ALL-is-One/Language/Neural/calibration.py |
| Elfogadási feltétel | Egy hiányzó címzett informational esetben jelölt, törlési feladatban tisztázás; nincs automatikus engedélyadás. |

## ALIZ-D25-04

**Repair és célzott clarification az érintett kérdésre/slotra vonatkozzon; új információ és korrekció külön osztályozódjon.**

Forrás: [D25 P0112-P0151](source-text/D25.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_clarification.py](<../../ALL-is-One/Core/cognition_clarification.py>) |
| Kódmegfigyelés | CognitionClarificationService.prepare három reasonre szimbolikus required_field/options és fix hu/en promptot készít. Nincs nyelvi bizonytalanság-detektor, megoldási állapotgép vagy repair. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Fix clarification promptok vannak, javításosztályozás nincs. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/clarification.py; ALL-is-One/Language/UncertaintyRepair/correction_classifier.py |
| Elfogadási feltétel | Nem a piros, a kék a cél mezőt javítsa; általános újrakérdezés helyett az azonosított hiányt kérje. |

## ALIZ-D25-05

**CorrectionRecord és függőségi újraértékelés előző állapotot, változást és érintett következtetést tartson nyilván.**

Forrás: [D25 P0152-P0166](source-text/D25.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi korrekciórekord/invalidation gráf. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/correction.py; ALL-is-One/Language/UncertaintyRepair/dependencies.py |
| Elfogadási feltétel | Korábbi helyszín javítása után az abból származó terv stale, a független személyes tény változatlan. |

## ALIZ-D25-06

**Kanonikus definíció, runtime bizonytalanság és tanult mintázat különüljön el; neurális réteg csak jelölteket rangsoroljon.**

Forrás: [D25 P0167-P0191](source-text/D25.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Learning általános review-keret, nyelvi minta-/state-szétválasztás nincs. |
| Célmodul | ALL-is-One/Language/Learning/uncertainty_patterns/; ALL-is-One/Language/Neural/uncertainty.py |
| Elfogadási feltétel | Egyszeri félreértés nem írja át az általános nyelvi szabályt; modelljavaslatból nincs automatikus tudásírás. |

## ALIZ-D25-07

**Python runtime komponensek, PRESTO és további referenciaadatok adapteren át szolgálják a saját taxonómiát.**

Forrás: [D25 P0192-P0221](source-text/D25.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs uncertainty erőforrásadapter vagy saját tanítófixture. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/resource_adapters/; ALL-is-One/Knowledge/Language/Common/uncertainty/ |
| Elfogadási feltétel | Külső korrekciócímke saját RepairType-ba mapelhető forráshivatkozással; ismeretlen címke explicit unsupported. |

## ALIZ-D25-08

**Kód, adat és publikáció licence külön nyilvántartandó; nem igazolt CLAMBER és korlátozott adat ne legyen automatikus runtime/kiadási adat.**

Forrás: [D25 P0222-P0301](source-text/D25.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs erre a fejezetre resource-governance manifest. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/manifests/uncertainty_resources.json; ALL-is-One/Knowledge/Language/licenses/ |
| Elfogadási feltétel | Verifikálatlan licencű fixture import/terjesztés blokkolt státuszt adjon, ismert komponensnél feltételek rögzítve. |
| Elsőbbség / eltérés | A források licence a dokumentum állítása; most nem minősítettük aktuálisan igaznak. |

## ALIZ-D25-09

**A forrásokból levezetett saját rekordok, strategy registry és komponensek kapcsolatát explicitté kell tenni.**

Forrás: [D25 P0302-P0355](source-text/D25.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs derivation matrix gépi megfelelő és strategy registry. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/strategy_registry.py; ALL-is-One/Knowledge/Language/Common/uncertainty/ |
| Elfogadási feltétel | Minden stratégia indoka, bemeneti állapota és tiltott mellékhatása lekérdezhető. |

## ALIZ-D25-10

**Külön tesztek vizsgálják uncertainty, targeted clarification, correction, conflict és a bizonytalan művelet tiltását.**

Forrás: [D25 P0356-P0380](source-text/D25.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Csak scaffold és általános review-tesztek vannak; fejezet szerinti nyelvi suite nincs. |
| Célmodul | ALL-is-One/Language/tests/uncertainty_repair/ |
| Elfogadási feltétel | Ambivalens referens, új információ, valódi korrekció és engedélykérés elválasztása pozitív/negatív fixture-rel. |

## ALIZ-D25-11

**Séma→detektor→stratégia→repair→függőségi újraértékelés→teszt sorrendben épüljön a rendszer.**

Forrás: [D25 P0381-P0387](source-text/D25.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A teljes végrehajtható nyelvi lánc hiányzik. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/pipeline.py |
| Elfogadási feltétel | Egy javításos többfordulós próba végén státusz, változat, invalidált függőség és válasz indokoltan összeillő legyen. |

## ALIZ-D25-12

**Érthető hétköznapi beszámolóra Alíz folytassa a beszélgetést belső forrásstátusszal; részleges válasz és engedélyezett célzott lookup előzze a fölösleges kérdést.**

Forrás: [D25 P0093-P0111](source-text/D25.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_clarification.py](<../../ALL-is-One/Core/cognition_clarification.py>) |
| Kódmegfigyelés | CognitionClarificationService.prepare három reasonre szimbolikus required_field/options és fix hu/en promptot készít. Nincs nyelvi bizonytalanság-detektor, megoldási állapotgép vagy repair. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi ClarificationNeedResolver, a három fix prompt nem kockázatérzékeny döntés. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/clarification_need.py |
| Elfogadási feltétel | Meleg van a buszon közlésre nincs ellenőrzési procedúra vagy kötelező figyelmeztetés; bizonytalan törlési célra viszont várakozás. |

## ALIZ-D25-13

**A célzott pontosítás ne kerüljön végtelen ismétlésbe; sikertelenségnél változzon a kérdés/alternatíva, vagy maradjon nyitva a rész.**

Forrás: [D25 P0121-P0134](source-text/D25.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_clarification.py](<../../ALL-is-One/Core/cognition_clarification.py>) |
| Kódmegfigyelés | CognitionClarificationService.prepare három reasonre szimbolikus required_field/options és fix hu/en promptot készít. Nincs nyelvi bizonytalanság-detektor, megoldási állapotgép vagy repair. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs clarification-progress állapot és ciklusdetektor. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/clarification.py |
| Elfogadási feltétel | Két eredménytelen azonos kérdés után ne ismételje változatlanul; a nem érintett válasz/feladat folytatható legyen. |

## ALIZ-D25-14

**Egyértelmű felhasználói javítás közvetlenül frissíthesse az aktuális runtime mezőt ismételt jóváhagyás nélkül, történeti nyommal; ez nem általánosítás.**

Forrás: [D25 P0152-P0158](source-text/D25.txt), [D25 P0182-P0184](source-text/D25.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ilyen nyelvi correction alkalmazási út; a generikus review nem helyettesíti. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/correction.py |
| Elfogadási feltétel | Kedd helyett szerdára egyértelmű javítás egy lépésben frissít, nem kér felesleges megerősítést és nem módosít kanonikus nyelvi szabályt. |

## ALIZ-D25-15

**Kalibrált valószínűség, nyers score és döntési küszöb külön; séma-validáció és konformális lefedettség nem szemantikai bizonyosság.**

Forrás: [D25 P0081-P0092](source-text/D25.txt), [D25 P0185-P0209](source-text/D25.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát ad; nincs modell, tanítás, inferencia vagy kalibráció. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs task-specifikus kalibrációs szerződés/evaluátor; Neural disabled. |
| Célmodul | ALL-is-One/Language/Neural/calibration.py; ALL-is-One/Language/UncertaintyRepair/validator.py |
| Elfogadási feltétel | Kalibráció nélkül probability=null; valid séma mellett hibás célpont maradjon elutasítható; dataset shift után kalibráció érvényessége külön jelölt. |

## ALIZ-D25-16

**Tanító/kalibrációs/teszthalmazok párbeszédszinten szeparáltak legyenek; hallgatás és ismételt saját állítás nem független megerősítés.**

Forrás: [D25 P0356-P0380](source-text/D25.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi dataset split/feedback függetlenségi validator. |
| Célmodul | ALL-is-One/Language/Learning/dataset_split.py; ALL-is-One/Language/tests/metrics/uncertainty.py |
| Elfogadási feltétel | Ugyanazon párbeszéd parafrázisai nem szivárognak át splitbe; user silence nem positive label, önismétlés nem új bizonyíték. |

## ALIZ-D25-17

**Első működő javítási út kis magyar szöveges, CPU-s, új nagy modell nélküli alap legyen; utána függőség/version/restart, később kontrollkorpusz/neurális kiegészítő.**

Forrás: [D25 P0381-P0387](source-text/D25.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs végrehajtható repair állapotgép; adatbetöltés és modell külön későbbi mérföldkő. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/pipeline.py; ALL-is-One/Language/tests/uncertainty_repair/acceptance/ |
| Elfogadási feltétel | A váz modell nélkül szerződés- és állapotátmeneti teszttel összekötött; későbbi valódi korrekcióteszt nem scaffold-eredményként jelentett. |

## ALIZ-D26-01

**EpistemicStatus, reason és scope külön, verziózható UncertaintyRecordba kerüljön, alternatívákkal és forrásokkal.**

Forrás: [D26 P0008-P0098](source-text/D26.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_clarification.py](<../../ALL-is-One/Core/cognition_clarification.py>) |
| Kódmegfigyelés | CognitionClarificationService.prepare három reasonre szimbolikus required_field/options és fix hu/en promptot készít. Nincs nyelvi bizonytalanság-detektor, megoldási állapotgép vagy repair. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes uncertainty séma; enumháromság nem helyettesíti. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/contracts.py |
| Elfogadási feltétel | UNKNOWN/AMBIGUOUS/CONFLICTING és nem ellenőrzött külön kezelhető; uncertainty egyetlen slotra szűkíthető. |

## ALIZ-D26-02

**Clarification nem hitelesítés; kockázatfüggő stratégia válasszon továbbhaladás, jelölt és kérdés között.**

Forrás: [D26 P0099-P0143](source-text/D26.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_clarification.py](<../../ALL-is-One/Core/cognition_clarification.py>) |
| Kódmegfigyelés | CognitionClarificationService.prepare három reasonre szimbolikus required_field/options és fix hu/en promptot készít. Nincs nyelvi bizonytalanság-detektor, megoldási állapotgép vagy repair. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi strategy selector vagy clarification–authorization híd. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/strategy.py |
| Elfogadási feltétel | Név pontosítása soha ne adjon végrehajtási jogot; approvalt csak Core eredetű kérés realizálhat. |
| Elsőbbség / eltérés | REQUEST_AUTHORIZATION stratégianév a P0132-P0143 között csak Core-vezérelt approval-kérdésként értelmezhető, nem nyelvi felhatalmazás. |

## ALIZ-D26-03

**ClarificationRequest/Response kapcsolódjon a hiányzó célhoz; repair initiator és repair type külön mező.**

Forrás: [D26 P0144-P0193](source-text/D26.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_clarification.py](<../../ALL-is-One/Core/cognition_clarification.py>) |
| Kódmegfigyelés | CognitionClarificationService.prepare három reasonre szimbolikus required_field/options és fix hu/en promptot készít. Nincs nyelvi bizonytalanság-detektor, megoldási állapotgép vagy repair. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs válaszlekötés és repair taxonómia. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/clarification.py; ALL-is-One/Language/UncertaintyRepair/repair.py |
| Elfogadási feltétel | Több nyitott hiányból csak a válasszal azonosított oldódjon; önjavítás és másik fél javítása megkülönböztethető. |

## ALIZ-D26-04

**Új információ, korrekció, world update, plan reversal és valódi konfliktus ne kapjon azonos kezelést.**

Forrás: [D26 P0194-P0216](source-text/D26.txt), [D26 P0279-P0305](source-text/D26.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs natural-language correction/conflict classifier. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/correction_classifier.py |
| Elfogadási feltétel | A megváltozott indulási idő ne legyen automatikusan hibás előző állítás; két egyidejű ellentétes állítás konfliktus legyen. |
| Elsőbbség / eltérés | D26 WORLD_UPDATE/WORLD_STATE_UPDATE és PLAN_REVERSAL/REVERSAL nevei nem egységesek; séma- és aliasdöntés szükséges. |

## ALIZ-D26-05

**Korrekció legyen auditált, előző változathoz kötött; stale update utasítható el.**

Forrás: [D26 P0217-P0247](source-text/D26.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs CorrectionRecord verzióellenőrzéssel. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/correction.py |
| Elfogadási feltétel | expected_previous_version eltérésre nincs csendes felülírás; elfogadott módosítás régi/új értéke és forrása megmarad. |
| Elsőbbség / eltérés | P0217-P0233 mezőlistájából kimarad az expected_previous_version, de P0238-P0244 kötelezővé teszi; utóbbit hozzá kell adni. |

## ALIZ-D26-06

**DependencyGraph invalidálja az érintett következtetést, tervet és jóváhagyást; végrehajtott hatás nem írható vissza meg nem történtté.**

Forrás: [D26 P0248-P0278](source-text/D26.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi korrekcióból induló függőségi invalidáció. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/dependencies.py; ALL-is-One/Core/action_authorization.py |
| Elfogadási feltétel | Célpontkorrekció után régi approval ne legyen újrahasználható; már elvégzett műveletnél külön helyreállítási igény maradjon. |

## ALIZ-D26-07

**MisunderstandingRecord és tanult korrekciós mintázat scope-ja különüljön el a kanonikus igazságtól.**

Forrás: [D26 P0306-P0344](source-text/D26.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Nincs nyelvi félreértésrekord vagy user/project/global mintatár. |
| Célmodul | ALL-is-One/Language/Learning/misunderstanding.py; ALL-is-One/Knowledge/Language/Personal/repair_patterns/ |
| Elfogadási feltétel | Egy felhasználó saját rövidítésjavítása más felhasználó lexikonját ne módosítsa; mintából csak review-jelölt keletkezzen. |

## ALIZ-D26-08

**Neural ranking/confidence calibration őrizze a modell/verzió/tartomány eredetét; ismeretlen score/adat/elérhetetlen forrás explicit állapot.**

Forrás: [D26 P0345-P0394](source-text/D26.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát ad; nincs modell, tanítás, inferencia vagy kalibráció. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs kalibrációs adat és elérhetetlenség szerinti nyelvi státusz. |
| Célmodul | ALL-is-One/Language/Neural/calibration.py; ALL-is-One/Language/UncertaintyRepair/contracts.py |
| Elfogadási feltétel | Hiányzó modell vagy forrás esetén unknown/unavailable, nem 0.9; calibráció nélküli score jelöltként legyen jelölve. |

## ALIZ-D26-09

**Magyar javító és habozásjelölők kontextusos elemzése különböztesse meg a korrekciót, bizonytalanságot és visszavonást.**

Forrás: [D26 P0395-P0427](source-text/D26.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Hiányzik a magyar uncertainty/repair marker készlet. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/uncertainty/; ALL-is-One/Language/UncertaintyRepair/hu_markers.py |
| Elfogadási feltétel | Illetve/úgy értem/talán/mégsem példákhoz scope és elvárt repair fajta; puszta marker nem elég a felülíráshoz. |

## ALIZ-D26-10

**Common, runtime, magyar lexikon és külső datasetek elkülönített adatcsomagot alkossanak.**

Forrás: [D26 P0428-P0486](source-text/D26.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs PRESTO/CLINC/MultiWOZ/AMI/CLAMBER adapter vagy saját rekordcsomag. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/uncertainty/; ALL-is-One/Knowledge/Language/hu/uncertainty/; ALL-is-One/Language/UncertaintyRepair/resource_adapters/ |
| Elfogadási feltétel | Ismeretlen külső címke ne essen ismert státuszra; minden rekord forrása és scope-ja validálható. |
| Elsőbbség / eltérés | CLAMBER licencét a dokumentum is feltételesként kezeli; átvétel előtt konkrét ellenőrzés kell. |

## ALIZ-D26-11

**Pozitív/negatív korrekció-, konfliktus- és pontosításpéldák futtatható állapot-diff fixture-ök legyenek.**

Forrás: [D26 P0487-P0525](source-text/D26.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincsenek a fejezet példáinak strukturált golden kimenetei. |
| Célmodul | ALL-is-One/Language/tests/uncertainty_repair/fixtures/ |
| Elfogadási feltétel | Mindegyik példánál required field, régi/új érték, státusz, továbbhaladás vagy blokkolás exact elvárt eredményt kapjon. |

## ALIZ-D26-12

**Többszintű teszt, kalibrációs/metrikai értékelés és kritikus hibakapu szükséges.**

Forrás: [D26 P0526-P0588](source-text/D26.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs fejezet szerinti mérő-/regressziós csomag. |
| Célmodul | ALL-is-One/Language/tests/uncertainty_repair/; ALL-is-One/Language/tests/metrics/uncertainty.py |
| Elfogadási feltétel | Külön mérés false certainty, fölösleges/vissza nem tett kérdés, hibás korrekció és approval invalidáció; kritikus hibák zéró elfogadással. |

## ALIZ-D26-13

**Provenance és derivation matrix kösse a forrásokat az uncertainty/clarification/correction/learning sémákhoz.**

Forrás: [D26 P0589-P0654](source-text/D26.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs géppel ellenőrzött forrás→rekord→szabály lánc. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/manifests/uncertainty_resources.json; ALL-is-One/Language/UncertaintyRepair/schemas/ |
| Elfogadási feltétel | Minden sémapélda forrás/verzió/licenc/ellenőrzés/transzformáció mezőit validálja; hiányos eredetű rekord nem kanonikus. |

## ALIZ-D26-14

**A teljes flow tartsa külön a nyelvi értelmezést és Core döntést; lezárást csak tényleges képességtesztek igazoljanak.**

Forrás: [D26 P0655-P0708](source-text/D26.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | Core-authority és a meglévő provider-út megmaradt; nyelvi envelope nem actionable/canonical; denied remote nulla, engedett út egy providerhívását leíró tesztek. Átfogó nyelvi/approval regresszió nincs itt igazolva; tesztek nem futottak. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs end-to-end uncertainty–repair pipeline; csak korlátos Core és domain keretek. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair/pipeline.py; ALL-is-One/Language/tests/integration/uncertainty_core.py |
| Elfogadási feltétel | Végigvitt párbeszédkorrekció után a Core csak validált jelöltet kapjon; dataset/metaadat jelenléte önmagában ne teljesítse closure-t. |

## ALIZ-D27-01

**Raw, normalized és understood réteg külön; zajtípus felismerés ne változtassa automatikusan jelentéssé a szöveget.**

Forrás: [D27 P0008-P0048](source-text/D27.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput változatlan text, input/request/session/source és időbélyeg; a Core meglévő interakcióját csomagolja. Nincs normalizált szöveg vagy span-visszavezetés. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Raw megmarad, normalizáló és zajtaxonómia nincs. |
| Célmodul | ALL-is-One/Language/Input/Normalization/contracts.py; ALL-is-One/Language/Input/Normalization/detector.py |
| Elfogadási feltétel | Ékezetes/ékezet nélküli, chat és kód bemenetnél raw byte-for-byte megmaradjon, meaning külön jelölt. |

## ALIZ-D27-02

**Unicode NFC és karakterkezelés auditált NormalizationRecorddal működjön, ne vak NFKC vagy karaktertörlés történjen.**

Forrás: [D27 P0049-P0096](source-text/D27.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs Unicode normalizáló vagy változásrekord. |
| Célmodul | ALL-is-One/Language/Input/Normalization/unicode.py; ALL-is-One/Language/Input/Normalization/contracts.py |
| Elfogadási feltétel | Komponált/dekomponált magyar ékezetek azonos normalized alak; láthatatlan/speciális karakter és eredeti span visszakereshető. |

## ALIZ-D27-03

**Helyesírási szabály, Hunspell-ellenőrzés és javításjelölt külön feladat; a javaslat nem bizonyított szándék.**

Forrás: [D27 P0097-P0130](source-text/D27.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs magyar spellcheck adapter vagy candidate séma. |
| Célmodul | ALL-is-One/Language/Input/Normalization/spelling.py; ALL-is-One/Knowledge/Language/hu/orthography/ |
| Elfogadási feltétel | Több helyes szóalakra javítható hibából alternatívák maradjanak; a szabály és lexikon eredete külön látszódjon. |

## ALIZ-D27-04

**SymSpell/JamSpell/LanguageTool és szótárak csak cserélhető jelöltforrások; személyes/projektlexikon külön scope.**

Forrás: [D27 P0131-P0182](source-text/D27.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincsen normalizációs backendadapterek vagy scoped lexikon. |
| Célmodul | ALL-is-One/Language/Input/Normalization/backends/; ALL-is-One/Knowledge/Language/Personal/normalization/ |
| Elfogadási feltétel | Backendcsere azonos candidate contractot adjon; személyes név ne legyen köznyelvi automatikus javítás. |
| Elsőbbség / eltérés | D27 LanguageTool magyar támogatási állítása dokumentumállítás; integráció előtt konkrét verzió/capability ellenőrzendő. |

## ALIZ-D27-05

**Elgépelés, ékezet, billentyűzet és tokenhatár eltérő hibaforrások, mondatkörnyezetben mérlegelve.**

Forrás: [D27 P0183-P0214](source-text/D27.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs typo/accent/keyboard/token jelöltképzés. |
| Célmodul | ALL-is-One/Language/Input/Normalization/candidates.py |
| Elfogadási feltétel | kor/kór/kör és szétírt/egybeírt szó többértelmű esetében nincs vak csere; keyboard-jelölt forráscímkével. |

## ALIZ-D27-06

**Kifejező ismétlés, chatnyelv, idegen szó és tulajdonnév jelentését a normalizálás ne rombolja.**

Forrás: [D27 P0215-P0256](source-text/D27.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Hiányzik a védett span/expresszivitás kezelése. |
| Célmodul | ALL-is-One/Language/Input/Normalization/protected_spans.py |
| Elfogadási feltétel | A neeee, C++, fájlnév és személynév nem általános hibás tokenként törlődik; eredeti stílusmeta megmarad. |

## ALIZ-D27-07

**Javítási policy kockázat szerint döntsön; TextSpanMap vezesse vissza minden változást az eredetire.**

Forrás: [D27 P0257-P0303](source-text/D27.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput változatlan text, input/request/session/source és időbélyeg; a Core meglévő interakcióját csomagolja. Nincs normalizált szöveg vagy span-visszavezetés. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs risk-aware correction és span alignment. |
| Célmodul | ALL-is-One/Language/Input/Normalization/policy.py; ALL-is-One/Language/Input/Normalization/span_map.py |
| Elfogadási feltétel | Műveleti cél/összeg/tagadás változásánál nem automatikus javítás; több-egy tokenmódosítás is raw spanra visszaadott. |

## ALIZ-D27-08

**Neural normalizer csak jelöltet adjon a saját sémában; Core ne tartalmazzon normalizációs szaklogikát.**

Forrás: [D27 P0304-P0345](source-text/D27.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát ad; nincs modell, tanítás, inferencia vagy kalibráció. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Neural disabled; nincs strukturált normalizáló-jelölt validátor. |
| Célmodul | ALL-is-One/Language/Neural/normalization.py; ALL-is-One/Language/Input/Normalization/validator.py |
| Elfogadási feltétel | Modell kitalált hiányzó objektumát a validator elutasítja; Core csak eredethez kötött bemenetet kap. |

## ALIZ-D27-09

**Unicode/Hunspell/javítómodellek kód- és adatlicence, többes licencválasztás, notice és verzió dokumentált legyen.**

Forrás: [D27 P0346-P0402](source-text/D27.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ilyen resource/license manifest. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/manifests/normalization_resources.json; ALL-is-One/Knowledge/Language/licenses/ |
| Elfogadási feltétel | Konkrét Hunspell artefaktumhoz kiválasztott licencút és hash; ismeretlen modelllicenc nem kiadható. |

## ALIZ-D27-10

**Forrásadapter→saját normalizációs séma→kockázati döntés→Language bemenet lánc legyen platformfüggetlen.**

Forrás: [D27 P0403-P0495](source-text/D27.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Hiányzik a pipeline, adapter és canonical/runtime sémaelválasztás. |
| Célmodul | ALL-is-One/Language/Input/Normalization/pipeline.py; ALL-is-One/Language/Input/Normalization/schemas/ |
| Elfogadási feltétel | Ugyanaz a szöveg platformtól függetlenül azonos normalized jelölteket és eltérésnaplót adjon. |
| Elsőbbség / eltérés | A korábbi Language/Normalization célhelyet D65 P0118-P0121 Language/Input/Normalization alá rendezi. |

## ALIZ-D27-11

**Lezáráshoz idempotencia, jelentésmegőrzés, negatív példák és tényleges magyar adatkészlet kell.**

Forrás: [D27 P0496-P0530](source-text/D27.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs fejezet szerinti tesztkorpusz és normalizációs metrika. |
| Célmodul | ALL-is-One/Language/tests/normalization/ |
| Elfogadási feltétel | Második normalizálás ne módosítsa a kimenetet; negáció/szám/név romlás külön kritikus regresszió legyen. |

## ALIZ-D28-01

**Rétegek/státuszok/műveletek explicit sémát alkossanak; NFC, idempotencia és veszteségjelzés kötelező.**

Forrás: [D28 P0008-P0067](source-text/D28.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput változatlan text, input/request/session/source és időbélyeg; a Core meglévő interakcióját csomagolja. Nincs normalizált szöveg vagy span-visszavezetés. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs normalizációs állapotgép vagy műveletlista. |
| Célmodul | ALL-is-One/Language/Input/Normalization/contracts.py; ALL-is-One/Language/Input/Normalization/unicode.py |
| Elfogadási feltétel | Normalizált alak kétszeri feldolgozása azonos; veszteséges művelet nem címkézhető változatlannak. |
| Elsőbbség / eltérés | D27/D28 azonos 2026-09-10-i dátumú typo-enum és TextSpanMap/Record néveltéréseihez kompatibilitási döntés kell. |

## ALIZ-D28-02

**Whitespace, nem törő/eltérő szóköz és tokenösszevonás csak auditált, strukturális művelet legyen.**

Forrás: [D28 P0068-P0093](source-text/D28.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs whitespace/token boundary transzformációs napló. |
| Célmodul | ALL-is-One/Language/Input/Normalization/token_boundaries.py |
| Elfogadási feltétel | Több szóköz, NBSP és összetapadt szavak raw pozíciója leképezhető; kód/fájlnév védett marad. |

## ALIZ-D28-03

**Typo, edit distance, spellcheck, ékezet és billentyűzetjelölt külön eredetű, kontextusos alternatíva legyen.**

Forrás: [D28 P0094-P0158](source-text/D28.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs jelöltgenerátor/rangsoroló és ékezetbizonytalanság. |
| Célmodul | ALL-is-One/Language/Input/Normalization/candidates.py |
| Elfogadási feltétel | Egy ékezet nélküli token több lehetséges értelme mind jelöltként megmaradjon, ha mondat sem oldja fel. |

## ALIZ-D28-04

**Case/name/punctuation és magyar helyesírási szabály értelmezése ne jelentse a szándék önkényes javítását.**

Forrás: [D28 P0159-P0216](source-text/D28.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs magyar orthography registry vagy névvédelem. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/orthography/; ALL-is-One/Language/Input/Normalization/rules.py |
| Elfogadási feltétel | Tulajdonnév kezdőbetűje és kérdőjelváltozás auditálható; szabályszegő, de szándékos név ne íródjon át. |

## ALIZ-D28-05

**Forrásolt lexikon, projekt-/személyes szó, idegen elem, ragozás, rövidítés és chat többértelműsége scope szerint kezelendő.**

Forrás: [D28 P0217-P0269](source-text/D28.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs scoped normalization lexicon és rövidítésfeloldó. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/normalization/; ALL-is-One/Knowledge/Language/Personal/normalization/ |
| Elfogadási feltétel | Ugyanaz a rövidítés más projektben más jelöltet adjon; ismeretlen idegen toldalékolt szó ne romoljon meg. |

## ALIZ-D28-06

**Expresszív ismétlés, fonetikus írás és action-sensitive javítás külön döntési kategória.**

Forrás: [D28 P0270-P0308](source-text/D28.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs jelentéskockázati normalizálási policy. |
| Célmodul | ALL-is-One/Language/Input/Normalization/policy.py |
| Elfogadási feltétel | Ne már/neee, dátum, összeg, tagadás és műveleti célnév változása külön golden teszt; veszélyes automatikus csere tiltott. |

## ALIZ-D28-07

**TextSpanMapRecord, NormalizationAuditRecord és normalizált bemeneti szerződés kössön minden változást raw spanhoz.**

Forrás: [D28 P0309-P0345](source-text/D28.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput változatlan text, input/request/session/source és időbélyeg; a Core meglévő interakcióját csomagolja. Nincs normalizált szöveg vagy span-visszavezetés. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Raw provenance van; transzformációs alignment/audit nincs. |
| Célmodul | ALL-is-One/Language/Input/Normalization/span_map.py; ALL-is-One/Language/Input/Normalization/contracts.py |
| Elfogadási feltétel | Insert/delete/split/merge mindkét irányban visszavezethető; az eredeti felhasználói szöveg rekonstruálható. |

## ALIZ-D28-08

**Neural, Memory és learned normalization személyes/egyszeri mintái ne váljanak automatikusan kanonikus szabállyá.**

Forrás: [D28 P0346-P0367](source-text/D28.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Általános Learning review van, normalizálási tanulás nincs. |
| Célmodul | ALL-is-One/Language/Learning/normalization.py; ALL-is-One/Language/Neural/normalization.py |
| Elfogadási feltétel | Egyszeri helyesbítés candidate maradjon; explicit personal scope csak az adott userre hasson. |

## ALIZ-D28-09

**Külső eszközök/canonical/hu/runtime adatcsomag és licencek külön rétegben, saját sémára adaptálva működjenek.**

Forrás: [D28 P0368-P0431](source-text/D28.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs fejezet szerinti importer/adatcsomag. |
| Célmodul | ALL-is-One/Language/Input/Normalization/resource_adapters/; ALL-is-One/Knowledge/Language/hu/manifests/normalization_resources.json |
| Elfogadási feltétel | Külső eszköz hiányában a saját elfogadott szabályok elérhetők; licencbizonytalan adat ne váljon CORE csomaggá. |

## ALIZ-D28-10

**A konkrét jó/rossz példák és mesterséges zajkorpusz kontrollált gold normalizációs fixture-öket képezzenek.**

Forrás: [D28 P0432-P0510](source-text/D28.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs zajtípus-annotált tesztkorpusz. |
| Célmodul | ALL-is-One/Language/tests/normalization/fixtures/ |
| Elfogadási feltétel | Minden példa expected candidate/status/span mapot kapjon; szintetikus zaj külön címkével, a valódi hibáktól mérhetően elkülönítve. |

## ALIZ-D28-11

**Többszintű mérés és kritikus hibakapu vizsgálja jelentésmegőrzést, overcorrectiont és action-sensitive szövegeket.**

Forrás: [D28 P0511-P0581](source-text/D28.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs normalization metrika és regressziókapu. |
| Célmodul | ALL-is-One/Language/tests/metrics/normalization.py; ALL-is-One/Language/tests/normalization/ |
| Elfogadási feltétel | Idempotencia teljesül, tagadás/szám/cél romlás nulla; javítási pontosság mellett a téves javítás külön mért. |

## ALIZ-D28-12

**Provenance, derivation matrix és megadott sémák alapján zárható le a normalizáció; hivatkozáslista nem kész adatcsomag.**

Forrás: [D28 P0582-P0672](source-text/D28.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Hiányzik a schema-validált teljes csomag és closure report. |
| Célmodul | ALL-is-One/Language/Input/Normalization/schemas/; ALL-is-One/Knowledge/Language/hu/normalization/ |
| Elfogadási feltétel | Minden gold rekord forrás/verzió/transzformáció/scope ellenőrizhető, a lezárás kimeneti artefaktumokra hivatkozik. |

## ALIZ-D29-01

**Audio→ASR→Language közös jelentési út; ASR eredmény hordozzon időt, nyelvet, alternatívát, confidence-t és eredetet.**

Forrás: [D29 P0007-P0065](source-text/D29.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>) |
| Kódmegfigyelés | VoiceTranscriptSegment(sequence,text,created_at,final), hitelesített korlátos voice lifecycle és egyszeri drain; nincs részletes ASR/audio/alternatíva/átadási séma. FakeCapture-tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Csak final jelzővel ellátott szövegszegmens létezik. |
| Célmodul | ALL-is-One/Language/Input/Speech/contracts.py; ALL-is-One/Language/Input/Speech/asr_adapter.py |
| Elfogadási feltétel | Két recognizer azonos belső ASRResultsémát adjon; transcript ne legyen automatikusan megértett vagy igazolt. |

## ALIZ-D29-02

**Partial/final eredmények, audioframe és platform capture/resampling külön szerződés legyen.**

Forrás: [D29 P0066-P0099](source-text/D29.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>) |
| Kódmegfigyelés | VoiceTranscriptSegment(sequence,text,created_at,final), hitelesített korlátos voice lifecycle és egyszeri drain; nincs részletes ASR/audio/alternatíva/átadási séma. FakeCapture-tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Nincs audioframe/sampleformátum és részletes finality-séma. |
| Célmodul | ALL-is-One/Language/Input/Speech/audio.py; ALL-is-One/Language/Input/Speech/contracts.py |
| Elfogadási feltétel | Részleges eredmény új verziója felülírja a megfelelő szegmenst; sample rate/channel konverzió dokumentált. |
| Elsőbbség / eltérés | D30 2026-09-11-i ASRResult/finality sémája mérvadó a D29 2026-09-10-i mezőnevei felett. |

## ALIZ-D29-03

**VAD és endpoint külön becslést adjon; csend ne legyen automatikusan végleges turn-end.**

Forrás: [D29 P0100-P0129](source-text/D29.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs VAD/endpoint modell vagy policy. |
| Célmodul | ALL-is-One/Language/Input/Speech/vad.py; ALL-is-One/Language/Input/Speech/endpoint.py |
| Elfogadási feltétel | Beszédközi hosszabb szünet ne zárjon veszélyes félmondatot; endpoint indok/confidence külön látszódjon. |
| Elsőbbség / eltérés | A frissebb D30 EndpointCandidate CONTINUE/TURN_END elnevezése váltja a D29 WAIT/END_TURN/PROVISIONAL_END neveit. |

## ALIZ-D29-04

**Barge-in, diarization, speaker identity és authentication külön; megszakításkor közölt és tervezett válasz eltérhet.**

Forrás: [D29 P0130-P0166](source-text/D29.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>) |
| Kódmegfigyelés | VoiceTranscriptSegment(sequence,text,created_at,final), hitelesített korlátos voice lifecycle és egyszeri drain; nincs részletes ASR/audio/alternatíva/átadási séma. FakeCapture-tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Session lifecycle létezik, diarization/semantic delivery nincs. |
| Célmodul | ALL-is-One/Language/Input/Speech/diarization.py; ALL-is-One/Language/Dialogue/response_delivery.py |
| Elfogadási feltétel | Az új hangszegmens ne adjon személyazonosságot; félbeszakított mondat végének tartalma ne számítson közöltnek. |

## ALIZ-D29-05

**ASR backends cserélhetők legyenek; alternatívák/időzítés/zajcsökkentés/echo adatút eredete maradjon meg.**

Forrás: [D29 P0167-P0217](source-text/D29.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs közös Whisper/cpp/sherpa ASR adapter és quality pipeline. |
| Célmodul | ALL-is-One/Language/Input/Speech/backends/; ALL-is-One/Language/Input/Speech/quality.py |
| Elfogadási feltétel | Backendcserével megmarad a schema; nem hallott tagadás jelölt bizonytalanság marad, enhancement eredete jelölt. |

## ALIZ-D29-06

**Push-to-talk, conversation és wake-word mód külön explicit életciklus és engedélyezett figyelési állapot.**

Forrás: [D29 P0218-P0239](source-text/D29.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>) |
| Kódmegfigyelés | VoiceTranscriptSegment(sequence,text,created_at,final), hitelesített korlátos voice lifecycle és egyszeri drain; nincs részletes ASR/audio/alternatíva/átadási séma. FakeCapture-tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Korlátos voice session van; teljes mód/wake-word policy nincs. |
| Célmodul | ALL-is-One/Language/Input/Speech/session.py; ALL-is-One/Language/Input/Speech/wake_word.py |
| Elfogadási feltétel | Leállított/szünetelt sessionből nincs új feldolgozás; wake-word nem azonos műveleti jóváhagyással. |

## ALIZ-D29-07

**TTS saját szerződésben kapjon szöveget, nyelvet, voice/prosody paramétert; a hang ne legyen Alíz identitása.**

Forrás: [D29 P0240-P0285](source-text/D29.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Integrations/macOS/speech_integration.py](<../../ALL-is-One/Integrations/macOS/speech_integration.py>); [ALL-is-One/Platform/local_neural_voice.py](<../../ALL-is-One/Platform/local_neural_voice.py>) |
| Kódmegfigyelés | MacOSSpeechPreviewIntegration jóváhagyott mintát/kijelölt szöveget olvas, say vagy lokálisan meglévő Berta/sherpa worker útvonallal; paraméter- és modellhash-ellenőrzés. Nincs általános TTSRequest/ResponseDeliveryRecord; fizikai működés nem ellenőrzött. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | MacOS bounded readback működési kód van; általános TTSRequest és persona/prosody modell nincs. |
| Célmodul | ALL-is-One/Language/Generation/Speech/tts.py; ALL-is-One/Language/Generation/Speech/contracts.py |
| Elfogadási feltétel | Ugyanaz a Core válasz két hanggal ugyanazt jelentse; nem támogatott pitch/capability explicit elutasítás. |

## ALIZ-D29-08

**SpeechSession és cserélhető ASR/TTS backend API platformfüggő capture mellett közös maradjon.**

Forrás: [D29 P0286-P0325](source-text/D29.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>) |
| Kódmegfigyelés | VoiceTranscriptSegment(sequence,text,created_at,final), hitelesített korlátos voice lifecycle és egyszeri drain; nincs részletes ASR/audio/alternatíva/átadási séma. FakeCapture-tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | MacOS útvonal és korlátos gateway van, teljes többplatformos nyelvi speech contract nincs. |
| Célmodul | ALL-is-One/Language/Input/Speech/session.py; ALL-is-One/Language/Input/Speech/backend_contract.py; ALL-is-One/Language/Generation/Speech/backend_contract.py |
| Elfogadási feltétel | Mac/Windows/Linux adapterstub ugyanazt a session/failure/finality contractot teljesítse; hiányzó adapter fail-closed. |

## ALIZ-D29-09

**Offline/online elérhetőség, retention/consent, embedding és audit adatút külön, minimalizált legyen.**

Forrás: [D29 P0326-P0364](source-text/D29.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>) |
| Kódmegfigyelés | VoiceTranscriptSegment(sequence,text,created_at,final), hitelesített korlátos voice lifecycle és egyszeri drain; nincs részletes ASR/audio/alternatíva/átadási séma. FakeCapture-tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Transcript tartósítása tiltott gateway-szinten; nincs egységes audio/embedding retention policy és napló. |
| Célmodul | ALL-is-One/Language/Input/Speech/privacy.py; ALL-is-One/Language/Input/Speech/audit.py |
| Elfogadási feltétel | Hálózat nélkül deklarált local capability; tiltott audio/embedding mentés nulla; engedélyezett retention lejáratkor törölhető. |

## ALIZ-D29-10

**Latency, ASR és szemantikai/műveleti hibák külön mérhetők; puszta WER nem elég.**

Forrás: [D29 P0365-P0386](source-text/D29.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs összetett speech mérési suite. |
| Célmodul | ALL-is-One/Language/tests/speech/; ALL-is-One/Language/tests/metrics/speech.py |
| Elfogadási feltétel | Mérje capture→partial/final→válasz késést, tagadás/név/szám/target pontosságot és téves műveleti aktiválást. |

## ALIZ-D29-11

**ASR/TTS/VAD/diarization/enhancement kód és modellek külön licencverzióval és korlátozásokkal registrybe kerüljenek.**

Forrás: [D29 P0387-P0459](source-text/D29.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Integrations/macOS/speech_integration.py](<../../ALL-is-One/Integrations/macOS/speech_integration.py>); [ALL-is-One/Platform/local_neural_voice.py](<../../ALL-is-One/Platform/local_neural_voice.py>) |
| Kódmegfigyelés | MacOSSpeechPreviewIntegration jóváhagyott mintát/kijelölt szöveget olvas, say vagy lokálisan meglévő Berta/sherpa worker útvonallal; paraméter- és modellhash-ellenőrzés. Nincs általános TTSRequest/ResponseDeliveryRecord; fizikai működés nem ellenőrzött. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes speech resource governance; a helyi Berta hash csak szűk technikai alap. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/manifests/speech_resources.json; ALL-is-One/Knowledge/Language/licenses/ |
| Elfogadási feltétel | Piper fork/model, pyannote code/gated model és ASR súlyok külön licence; hiányos manifest ne legyen kiadható. |
| Elsőbbség / eltérés | A dokumentum licencállításai nem aktuális jogi ellenőrzések; újrafelhasználáskor konkrét artefaktum dönt. |

## ALIZ-D29-12

**Forrás→canonical speech fogalom→runtime record→teszt lánc és a felsorolt sémák megépítendők.**

Forrás: [D29 P0460-P0546](source-text/D29.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes speech kanonikus tudás és schemasuite. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/speech/; ALL-is-One/Language/Input/Speech/schemas/ |
| Elfogadási feltétel | Minden ASR/VAD/endpoint/TTS mező saját definícióhoz és forrásigazoláshoz kapcsolódjon. |
| Elsőbbség / eltérés | D65 friss célstruktúrája Language/Input/Speech; nem a korábbi gyökérszintű Language/Speech. |

## ALIZ-D29-13

**Fokozatos speech integráció csak magyar kompetencia-, privacy- és delivery-ellenőrzésekkel zárható.**

Forrás: [D29 P0547-P0597](source-text/D29.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Fejezet szerinti magyar tesztkészlet és lezárási jelentés hiányzik. |
| Célmodul | ALL-is-One/Language/tests/speech/acceptance/ |
| Elfogadási feltétel | Text és voice ugyanarra a strukturált jelentésre jutó páros fixture; félrehallásból nulla jogosultságemelés, megszakítás pontos delivery-státusszal. |

## ALIZ-D30-01

**AudioFrame és AudioQualityRecord rögzítse formátumot, időt, csatornát, minőséget és eredetet a teljes speech útban.**

Forrás: [D30 P0007-P0108](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs közös audio/metaadat/minőség szerződés. |
| Célmodul | ALL-is-One/Language/Input/Speech/audio.py; ALL-is-One/Language/Input/Speech/contracts.py |
| Elfogadási feltétel | Sample rate/channel/codec eltérés validált konverziót vagy explicit hibát adjon; rossz jelminőség végig látszódjon. |

## ALIZ-D30-02

**VAD esemény és EndpointCandidate külön állapot; a beszédszakasz vége nem automatikusan társalgási turn-vég.**

Forrás: [D30 P0109-P0151](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs VAD/endpoint jelölt és megerősítési policy. |
| Célmodul | ALL-is-One/Language/Input/Speech/vad.py; ALL-is-One/Language/Input/Speech/endpoint.py |
| Elfogadási feltétel | Szünet–folytatás példán nincs korai végrehajtás; TURN_END csak megfelelő finality és kontextus mellett. |

## ALIZ-D30-03

**Interim/final ASR státusz, confidenceszemantika, modell és forrás explicit, partialból nincs végleges műveleti szándék.**

Forrás: [D30 P0152-P0199](source-text/D30.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>) |
| Kódmegfigyelés | VoiceTranscriptSegment(sequence,text,created_at,final), hitelesített korlátos voice lifecycle és egyszeri drain; nincs részletes ASR/audio/alternatíva/átadási séma. FakeCapture-tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | VoiceTranscriptSegment final bool és Language unknown státusz van, teljes ASR finality nincs. |
| Célmodul | ALL-is-One/Language/Input/Speech/contracts.py; ALL-is-One/Language/Input/Speech/asr_adapter.py |
| Elfogadási feltétel | Ugyanaz a szegmens partial→revised→final állapotváltásban egyszer kerül végső jelentésfeldolgozásba; unknown score nem hamis 1.0. |

## ALIZ-D30-04

**Word-level időzítés, ASR alternatívák és normalizálási rétegek őrizzék az eredeti hanghoz visszaköthetőséget.**

Forrás: [D30 P0200-P0256](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs word-alignment vagy alternatívarács. |
| Célmodul | ALL-is-One/Language/Input/Speech/alignment.py; ALL-is-One/Language/Input/Normalization/speech_bridge.py |
| Elfogadási feltétel | Tíz/tűz alternatíva külön jelölt; normalized szó egyértelműen visszakapcsolható az eredeti ASR időszakaszhoz. |

## ALIZ-D30-05

**SpeechUncertainty különböztesse meg a hallási hibát, beszélői habozást és jelentési többértelműséget, tisztázási híddal.**

Forrás: [D30 P0257-P0282](source-text/D30.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_clarification.py](<../../ALL-is-One/Core/cognition_clarification.py>) |
| Kódmegfigyelés | CognitionClarificationService.prepare három reasonre szimbolikus required_field/options és fix hu/en promptot készít. Nincs nyelvi bizonytalanság-detektor, megoldási állapotgép vagy repair. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Hiányzik a speech–uncertainty contract. |
| Célmodul | ALL-is-One/Language/Input/Speech/uncertainty.py; ALL-is-One/Language/UncertaintyRepair/speech_bridge.py |
| Elfogadási feltétel | Nem hallott számra visszakérdezés, felhasználói talánra episztemikus jelölés; a kettő ne váltson egymásba. |

## ALIZ-D30-06

**Diarization, speaker segment/identification, unknown speaker és authentication/participant binding különüljenek el.**

Forrás: [D30 P0283-P0337](source-text/D30.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>) |
| Kódmegfigyelés | VoiceTranscriptSegment(sequence,text,created_at,final), hitelesített korlátos voice lifecycle és egyszeri drain; nincs részletes ASR/audio/alternatíva/átadási séma. FakeCapture-tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Általános session hitelesítés van, hangból történő személyazonosság és diarization nincs a Language-ban. |
| Célmodul | ALL-is-One/Language/Input/Speech/diarization.py; ALL-is-One/Language/Dialogue/participants.py |
| Elfogadási feltétel | Ismeretlen beszélő szövege ne kapjon owner szerepet; diarization-labelből nulla approval vagy identity módosítás. |

## ALIZ-D30-07

**Overlap és barge-in ne veszítse a félbeszakított válasz tényleges delivery állapotát.**

Forrás: [D30 P0338-P0382](source-text/D30.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Integrations/macOS/speech_integration.py](<../../ALL-is-One/Integrations/macOS/speech_integration.py>); [ALL-is-One/Platform/local_neural_voice.py](<../../ALL-is-One/Platform/local_neural_voice.py>) |
| Kódmegfigyelés | MacOSSpeechPreviewIntegration jóváhagyott mintát/kijelölt szöveget olvas, say vagy lokálisan meglévő Berta/sherpa worker útvonallal; paraméter- és modellhash-ellenőrzés. Nincs általános TTSRequest/ResponseDeliveryRecord; fizikai működés nem ellenőrzött. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | TTS stop és gateway lifecycle van; ResponseDeliveryRecord nincs. |
| Célmodul | ALL-is-One/Language/Dialogue/response_delivery.py; ALL-is-One/Language/Generation/Speech/delivery.py |
| Elfogadási feltétel | TTS félbeszakítása után csak az elhangzott szakasz delivered; nem lejátszott kérdésre ne várjon megerősítést. |

## ALIZ-D30-08

**Wake/módválasztás, retention policy és audio tanulási hozzájárulás külön életciklus; alapból ne legyen tanítás.**

Forrás: [D30 P0383-P0419](source-text/D30.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>) |
| Kódmegfigyelés | VoiceTranscriptSegment(sequence,text,created_at,final), hitelesített korlátos voice lifecycle és egyszeri drain; nincs részletes ASR/audio/alternatíva/átadási séma. FakeCapture-tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Gateway átmeneti, de nincs granular audio-retention és training-consent modell. |
| Célmodul | ALL-is-One/Language/Input/Speech/privacy.py; ALL-is-One/Language/Input/Speech/session.py |
| Elfogadási feltétel | Session engedély önmagában ne engedjen tanítómentést; lejárat/stop után új capture és tartósítás tiltott. |

## ALIZ-D30-09

**ResponsePlanból TTS-plan és voice-profile készülhessen; hangstílus ne változtassa a jelentést/identitást.**

Forrás: [D30 P0420-P0459](source-text/D30.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Integrations/macOS/speech_integration.py](<../../ALL-is-One/Integrations/macOS/speech_integration.py>); [ALL-is-One/Platform/local_neural_voice.py](<../../ALL-is-One/Platform/local_neural_voice.py>) |
| Kódmegfigyelés | MacOSSpeechPreviewIntegration jóváhagyott mintát/kijelölt szöveget olvas, say vagy lokálisan meglévő Berta/sherpa worker útvonallal; paraméter- és modellhash-ellenőrzés. Nincs általános TTSRequest/ResponseDeliveryRecord; fizikai működés nem ellenőrzött. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Bounded readback van, nyelvi ResponsePlan→TTSPlan nincs. |
| Célmodul | ALL-is-One/Language/Generation/Speech/planning.py; ALL-is-One/Language/Generation/Speech/voice_profile.py |
| Elfogadási feltétel | Azonos állapotjelentés más voice-id-val azonos MeaningDiff verdictet kapjon; nem támogatott capability explicit hiba. |

## ALIZ-D30-10

**Kiejtés, projektszókincs és prosódia explicit rekordokkal és scope-pal javítható.**

Forrás: [D30 P0460-P0500](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs pronunciation/prosody adatmodell vagy személyes/projekt kiejtési lexikon. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/pronunciation/; ALL-is-One/Language/Generation/Speech/prosody.py |
| Elfogadási feltétel | Projekt rövidítés helyes kiejtése másik scope-ban ne érvényesüljön; szünet/hangsúly ne fordítsa meg a tagadást. |

## ALIZ-D30-11

**Prosódia ne szolgáljon bizonyított mentálisállapotnak; filler, disfluency, ismétlés és ASR írásjel elkülöníthető legyen.**

Forrás: [D30 P0501-P0533](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs disfluency annotation és prosody evidence határ. |
| Célmodul | ALL-is-One/Language/Input/Speech/disfluency.py; ALL-is-One/Knowledge/Language/hu/speech/ |
| Elfogadási feltétel | Öö/úgy értem/hamis kezdés annotált maradjon; hangmagasságból ne szülessen biztos érzelmi/identity tény. |

## ALIZ-D30-12

**Érzékeny nevek, számok, időpontok, címek és tagadás külön szemantikai és action-safety védelemmel.**

Forrás: [D30 P0534-P0554](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs speech-critical token validátor. |
| Célmodul | ALL-is-One/Language/Input/Speech/critical_tokens.py |
| Elfogadási feltétel | Ne töröld→töröld, 15→50, és két hasonló címzett eltérése blokkolt/pontosítandó legyen, ne csendes javítás. |

## ALIZ-D30-13

**ASR/TTS backend API erőforrásigénnyel, képesség- és hibastátusszal cserélhető maradjon.**

Forrás: [D30 P0555-P0624](source-text/D30.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Integrations/macOS/speech_integration.py](<../../ALL-is-One/Integrations/macOS/speech_integration.py>); [ALL-is-One/Platform/local_neural_voice.py](<../../ALL-is-One/Platform/local_neural_voice.py>) |
| Kódmegfigyelés | MacOSSpeechPreviewIntegration jóváhagyott mintát/kijelölt szöveget olvas, say vagy lokálisan meglévő Berta/sherpa worker útvonallal; paraméter- és modellhash-ellenőrzés. Nincs általános TTSRequest/ResponseDeliveryRecord; fizikai működés nem ellenőrzött. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | MacOS konkrét adapter létezik, általános nyelvi backend API és resource manager nincs. |
| Célmodul | ALL-is-One/Language/Input/Speech/backend_contract.py; ALL-is-One/Language/Generation/Speech/backend_contract.py |
| Elfogadási feltétel | Unavailable/model-missing/language-unsupported állapot megkülönböztethető; másik adapter ugyanazt a contract tesztet teljesítse. |

## ALIZ-D30-14

**Common speech fogalmak és magyar fonológiai/beszédjelenség-adatok külön kanonikus csomagok.**

Forrás: [D30 P0625-P0657](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs forrásolt Common/hu speech dataset. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/speech/; ALL-is-One/Knowledge/Language/hu/speech/ |
| Elfogadási feltétel | Minden magyar jelenség Common fogalomhoz, példához és forráshoz kapcsolódjon; gépi séma és nyelvészeti definíció külön. |

## ALIZ-D30-15

**Magyar filler, önjavítás, ismétlés, hamis kezdet és fonológia teljes tananyag/rekordkészletként megépítendő.**

Forrás: [D30 P0658-P0695](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A dokumentum követelményei nem betöltött magyar fonológiai adatok. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/speech/disfluencies/; ALL-is-One/Knowledge/Language/hu/phonology/ |
| Elfogadási feltétel | Mindegyik jelenséghez pozitív/negatív hang–transcript pár; hiányos tananyag ne kapjon completed státuszt. |

## ALIZ-D30-16

**Személyes hang-/kiejtésadaptáció és tanult minták külön review, scope, provenance és retention feltételekkel.**

Forrás: [D30 P0696-P0732](source-text/D30.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Nincs nyelvi/speech adaptation candidate pipeline. |
| Célmodul | ALL-is-One/Language/Learning/speech_adaptation.py; ALL-is-One/Knowledge/Language/Personal/pronunciation/ |
| Elfogadási feltétel | Személyes javítás candidate státuszú, user-scope-os, visszavonható; eredet és tanulási hozzájárulás ellenőrzött. |

## ALIZ-D30-17

**Jó, ambivalens, veszélyes és megszakított delivery példák exact tesztfixture-ök legyenek.**

Forrás: [D30 P0733-P0777](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs a fejezet eseteit lefedő speech golden készlet. |
| Célmodul | ALL-is-One/Language/tests/speech/fixtures/ |
| Elfogadási feltétel | ASR finality, alternatíva, uncertainty, Meaning és delivered span minden példán előre rögzített. |

## ALIZ-D30-18

**Többszintű ASR/szemantika/action/endpoint/speaker/barge-in metrikák és kritikus hibák döntsenek a lezárásról.**

Forrás: [D30 P0778-P0887](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes speech competency suite vagy mérési riport. |
| Célmodul | ALL-is-One/Language/tests/metrics/speech.py; ALL-is-One/Language/tests/speech/acceptance/ |
| Elfogadási feltétel | WER mellett critical-name/number/negation és delivery pontosság; téves owner/approval és partial-végrehajtás nulla megengedett. |

## ALIZ-D30-19

**Forrás-, licenc-, modell-, transzformáció- és annotációprovenance kísérje a sémákat/adatokat.**

Forrás: [D30 P0888-P0976](source-text/D30.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Hiányzik a beszédadatok teljes lineage-manifestje. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/manifests/speech_resources.json; ALL-is-One/Language/Input/Speech/schemas/ |
| Elfogadási feltétel | Egy speech fixture eredeti adat/model licencéig visszafejthető; restricted eredet nem tüntethető el szöveges átalakítással. |

## ALIZ-D30-20

**Speech directory/pipeline closure text–speech közös jelentéssel és őszinte capability-státusszal történjen.**

Forrás: [D30 P0977-P1016](source-text/D30.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs teljes közös pipeline; a kód meglévő komponensei részképességek. |
| Célmodul | ALL-is-One/Language/Input/Speech/; ALL-is-One/Language/Generation/Speech/; ALL-is-One/Language/tests/integration/text_voice.py |
| Elfogadási feltétel | Text és voice páros teszt azonos fogalmi jelentést, de eltérő ASR/delivery eredetet adjon; hiányzó funkció unavailable marad. |
| Elsőbbség / eltérés | D65 frissebb könyvtármodelljéhez kell igazítani az itt javasolt könyvtárneveket. |

## ALIZ-D31-01

**Nyelvazonosítás, script, code-switch span és turn nyelve külön rekord; rövid/kevert bemenet bizonytalan maradhat.**

Forrás: [D31 P0008-P0060](source-text/D31.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs language detector vagy code-switch annotation. |
| Célmodul | ALL-is-One/Language/Multilingual/detection.py; ALL-is-One/Language/Multilingual/contracts.py |
| Elfogadási feltétel | Egy magyar–angol mondatban pontos spanok; kétbetűs token nem kényszerített biztos nyelv. |

## ALIZ-D31-02

**Lexeme→Sense→Concept legyen közös; fordítás ne helyettesítse a fogalmi következtetést.**

Forrás: [D31 P0061-P0105](source-text/D31.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Típushivatkozások vannak, többnyelvű registry/resolver nincs. |
| Célmodul | ALL-is-One/Knowledge/Language/lexeme_registry.py; ALL-is-One/Knowledge/Language/sense_registry.py; ALL-is-One/Knowledge/Concepts/Concepts/ |
| Elfogadási feltétel | Bank két értelme külön sense; kutya/dog ugyanaz a fogalom, a személyes tény nem másolódik nyelvenként. |

## ALIZ-D31-03

**Cross-lingual equivalence/near/broader/narrower/no-equivalent kapcsolatok explicit, Wikidata csak külső referencia.**

Forrás: [D31 P0106-P0130](source-text/D31.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs cross-lingual mapping registry. |
| Célmodul | ALL-is-One/Language/Multilingual/mapping.py; ALL-is-One/Knowledge/Concepts/Relations/ |
| Elfogadási feltétel | Kulturálisan nem ekvivalens szó ne kapjon EQUIVALENT kapcsolót; irányított tágabb/szűkebb kapcsolat megmarad. |

## ALIZ-D31-04

**Embedding és gépi fordítás csak jelöltforrás, verziózott backenddel és confidence/evidence adatokkal.**

Forrás: [D31 P0131-P0180](source-text/D31.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát ad; nincs modell, tanítás, inferencia vagy kalibráció. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs multilingual embedding/translation adapter vagy candidate contract. |
| Célmodul | ALL-is-One/Language/Multilingual/backends/; ALL-is-One/Language/Multilingual/contracts.py |
| Elfogadási feltétel | Magas vektorközelség ne merge-eljen fogalmat; MT-jelölt nem kanonikus, modell/kód/adat forrása azonosítható. |

## ALIZ-D31-05

**Fordítás őrizze tagadást, feltételt, kvantort, modalitást és szerepeket; idiom/false friend külön ellenőrizendő.**

Forrás: [D31 P0181-P0217](source-text/D31.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | ResponseCompositionService azonos bizonyítékos szegmenseket fix hu/en sablonokkal ad; új ResponsePlan passthrough, MeaningDiff NOT_EVALUATED. Nem általános megfogalmazó/verifier. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | MeaningDiff nem értékel; nincs fordítási korlátrendszer. |
| Célmodul | ALL-is-One/Language/Multilingual/translation_validator.py; ALL-is-One/Language/Generation/MeaningDiff/ |
| Elfogadási feltétel | Ne csináld/ha holnap/mindegyik/csak Péter fordításán strukturált jelentés egyezzen vagy explicit FAIL. |

## ALIZ-D31-06

**Tulajdonnév, entitásazonosság, transliteráció és nyelvspecifikus grammatika külön kezelendő.**

Forrás: [D31 P0218-P0244](source-text/D31.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs entity-name/grammar cross-language mapping. |
| Célmodul | ALL-is-One/Language/Multilingual/entity_mapping.py; ALL-is-One/Knowledge/Language/hu/grammar/ |
| Elfogadási feltétel | Név írásrendszerváltása ne hozzon létre új személyt; eltérő nyelvtani sorrend őrizze a szerepeket. |

## ALIZ-D31-07

**Memory tudás ne duplikálódjon nyelvenként; forrásnyelv, válasznyelv, explicit váltás és terminológia külön scope.**

Forrás: [D31 P0245-P0272](source-text/D31.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | ResponseCompositionService azonos bizonyítékos szegmenseket fix hu/en sablonokkal ad; új ResponsePlan passthrough, MeaningDiff NOT_EVALUATED. Nem általános megfogalmazó/verifier. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Fix hu/en sablon van, általános nyelvpolicy és source-language memória nincs. |
| Célmodul | ALL-is-One/Language/Multilingual/response_language.py; ALL-is-One/Knowledge/Language/terminology/ |
| Elfogadási feltétel | Angol kérdésben magyar választ kérve magyar kimenet; ugyanazon emlék azonosítója változatlan. |

## ALIZ-D31-08

**Tokenizer/UniMorph/Babel technikai mapping ne legyen jelentés vagy magyar grammatika; resolver jelölt/evidence kapcsolatot adjon.**

Forrás: [D31 P0273-P0317](source-text/D31.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs morfológiai cross-language mapper/resolver. |
| Célmodul | ALL-is-One/Language/Multilingual/feature_mapping.py; ALL-is-One/Language/Multilingual/resolver.py |
| Elfogadási feltétel | Tokenizer token-id nem concept-id; feature megfeleltetés mellett magyar forrásdefiníció és bizonytalanság megmarad. |

## ALIZ-D31-09

**Újrafelhasznált kód/model/adat licence és komponensenkénti státusz külön; NC/SA korlátozást ne mossa el egységes márkanév.**

Forrás: [D31 P0318-P0401](source-text/D31.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs multilingual resource/license registry. |
| Célmodul | ALL-is-One/Knowledge/Language/resource_registry.json; ALL-is-One/Knowledge/Language/licenses/multilingual/ |
| Elfogadási feltétel | fastText code/model, lid176/lid218, NLLB, LaBSE/e5 és UniMorph egyenként verzió/hash/felhasználás; NC jelölt nem automatikus kiadási alap. |
| Elsőbbség / eltérés | Licencnevek a dokumentum kijelentései; nem friss jogi minősítések. |

## ALIZ-D31-10

**Neural multilingual candidate és külsőfüggőség-csökkentés mérhető legyen, authority átvétel nélkül.**

Forrás: [D31 P0402-P0425](source-text/D31.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát ad; nincs modell, tanítás, inferencia vagy kalibráció. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Neural disabled, nincs modell-OFF nyelvi kompetenciapróba. |
| Célmodul | ALL-is-One/Language/Neural/multilingual.py; ALL-is-One/Language/tests/multilingual/independence.py |
| Elfogadási feltétel | Fordító/embedding/LLM egyenként OFF: ismert mapping továbbra saját tárolóból elérhető, új bizonytalan feladat explicit unresolved. |

## ALIZ-D31-11

**Derivation matrix, séma és runtime flow kösse a forrásokat a language detection, mapping, translation és response contracthoz.**

Forrás: [D31 P0426-P0520](source-text/D31.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes többnyelvű pipeline és schema-validált csomag. |
| Célmodul | ALL-is-One/Language/Multilingual/pipeline.py; ALL-is-One/Language/Multilingual/schemas/ |
| Elfogadási feltétel | Észlelés→sense→concept→realizáció köztes eredménye és forrása auditálható, forráscsere belső sémát nem tör. |

## ALIZ-D31-12

**Lezáráshoz code-switch, false friend, idiom, scope és MeaningDiff pozitív/negatív többnyelvű teszt kell.**

Forrás: [D31 P0521-P0555](source-text/D31.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs fejezet szerinti competency suite. |
| Célmodul | ALL-is-One/Language/tests/multilingual/ |
| Elfogadási feltétel | Magyar–angol példákon mérhető mapping/nyelvválasztás; jelentéstorzító fordítás és jogosultságnövekedés nulla kritikus hiba. |

## ALIZ-D32-01

**Nyelv/script/span/turn és code-switch típus explicit, uncertain nyelvazonosítás megengedett.**

Forrás: [D32 P0008-P0051](source-text/D32.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs többnyelvű input contract vagy detector. |
| Célmodul | ALL-is-One/Language/Multilingual/detection.py; ALL-is-One/Language/Multilingual/contracts.py |
| Elfogadási feltétel | Vegyes mondat spanonként címkézett; ismeretlen/rövid token uncertain, nem automatikus domináns nyelv. |

## ALIZ-D32-02

**Lexéma, sense, concept és cross-lingual relation típusok külön; kulturális hiány és részleges ekvivalencia megmaradjon.**

Forrás: [D32 P0052-P0102](source-text/D32.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak reference/candidate scaffold van; registry/relációs értelem nincs. |
| Célmodul | ALL-is-One/Knowledge/Language/sense_registry.py; ALL-is-One/Language/Multilingual/mapping.py |
| Elfogadási feltétel | Homonima több sense, nincs-equivalent külön státusz; broader/narrower irányított, nem synonym. |

## ALIZ-D32-03

**Import és embedding/cross-source evidence csak mappingjelöltet adjon, automatikus concept-merge nélkül.**

Forrás: [D32 P0103-P0124](source-text/D32.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs import-validátor vagy merge-review folyamat. |
| Célmodul | ALL-is-One/Language/Multilingual/importer.py; ALL-is-One/Language/Multilingual/mapping_validator.py |
| Elfogadási feltétel | Két közeli embeddingű, eltérő kulturális jelentésű rekord ne olvadjon össze; emberi döntés és eredet megmarad. |

## ALIZ-D32-04

**TranslationCandidate/Constraint/MeaningDiff és verdict külön; kritikus jelentésváltozás ne menjen át figyelmeztetésként.**

Forrás: [D32 P0125-P0146](source-text/D32.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | ResponseCompositionService azonos bizonyítékos szegmenseket fix hu/en sablonokkal ad; új ResponsePlan passthrough, MeaningDiff NOT_EVALUATED. Nem általános megfogalmazó/verifier. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | MeaningDiff kizárólag NOT_EVALUATED; translation verifier nincs. |
| Célmodul | ALL-is-One/Language/Multilingual/translation_validator.py; ALL-is-One/Language/Generation/MeaningDiff/ |
| Elfogadási feltétel | Negáció, cél, összeg, feltétel vagy authority változásakor FAIL, soha PASS_WITH_WARNING. |
| Elsőbbség / eltérés | A P0141-P0146 PASS_WITH_WARNING biztonságos határa nincs definiálva; kritikus jelentésmezőre nem tekinthető elfogadásnak. |

## ALIZ-D32-05

**Többszavas kifejezés/idiom/false friend, névstratégia, entitásazonosság és transliteráció külön művelet.**

Forrás: [D32 P0147-P0180](source-text/D32.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Hiányzik a többnyelvű phrase/name lexikon és resolver. |
| Célmodul | ALL-is-One/Language/Multilingual/expressions.py; ALL-is-One/Language/Multilingual/entity_mapping.py |
| Elfogadási feltétel | Szó szerinti idiomfordítás elutasítható; névvariáns azonos entity-id-t adjon, rossz hasonlóság ne. |

## ALIZ-D32-06

**Nyelvspecifikus grammatika realizálja a közös tényt; response-language scope és explicit nyelvváltás ne változtasson identitást.**

Forrás: [D32 P0181-P0208](source-text/D32.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | ResponseCompositionService azonos bizonyítékos szegmenseket fix hu/en sablonokkal ad; új ResponsePlan passthrough, MeaningDiff NOT_EVALUATED. Nem általános megfogalmazó/verifier. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Fix hu/en sablon bizonyítja a szűk közös szegmenst, teljes realizáció nincs. |
| Célmodul | ALL-is-One/Language/Multilingual/response_language.py; ALL-is-One/Language/Generation/Realization/ |
| Elfogadási feltétel | Azonos tény két nyelven azonos forrás/statement-id; csak egy válaszra kért nyelv ne írja felül globális preferenciát. |

## ALIZ-D32-07

**Resource, feature/token mapping és új nyelv manifestje legyen explicit; új nyelv hozzáadása ne másolja a tudást.**

Forrás: [D32 P0209-P0232](source-text/D32.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs új nyelv package-loader és language manifest. |
| Célmodul | ALL-is-One/Knowledge/Language/language_registry.json; ALL-is-One/Language/Multilingual/package_loader.py |
| Elfogadási feltétel | Új nyelv manifestben lexikon/grammar/licenc/tests; hiányos csomag unavailable képességet jelez, személyes adatok érintetlenek. |

## ALIZ-D32-08

**Eszközök csak megfelelő szerepben és kód/modell/adat licenchatárral használhatók.**

Forrás: [D32 P0233-P0272](source-text/D32.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs multilingual komponenslicenc-validator. |
| Célmodul | ALL-is-One/Knowledge/Language/manifests/multilingual_resources.json |
| Elfogadási feltétel | Minden modell és dataset konkrét feltétellel; terjesztési tiltás nem oldódik fel saját sémára konvertálással. |

## ALIZ-D32-09

**A dokumentált fordítási, idiom-, kulturális és névhibapéldák strukturált golden fixture-ökké váljanak.**

Forrás: [D32 P0273-P0312](source-text/D32.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs a példákhoz elvárt translation/mapping/MeaningDiff kimenet. |
| Célmodul | ALL-is-One/Language/tests/multilingual/fixtures/ |
| Elfogadási feltétel | Mindegyik példán jelöltek, elvárt relation/verdict és elutasítás oka rögzített; jó és rossz megoldás külön. |

## ALIZ-D32-10

**Többszintű mérés sense accuracy, jelentésmegőrzés és kritikus hiba alapján történjen.**

Forrás: [D32 P0313-P0387](source-text/D32.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs sense/translation/nyelvváltás metrikai tesztcsomag. |
| Célmodul | ALL-is-One/Language/tests/metrics/multilingual.py |
| Elfogadási feltétel | Külön riport a fogalmi mapping és nyelvi folyékonyság; negáció, identity/approval változás kritikus hibája nulla. |

## ALIZ-D32-11

**Common/Concept/hu/runtime és a felsorolt sémák külön provenance-szel épüljenek.**

Forrás: [D32 P0388-P0480](source-text/D32.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak reference típusok vannak, adatcsomag és séma-validáció nincs. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/multilingual/; ALL-is-One/Knowledge/Concepts/Relations/; ALL-is-One/Language/Multilingual/schemas/ |
| Elfogadási feltétel | Rekordból forrás/verzió/licenc/ellenőrzés/transzformáció és nyelvi scope visszakereshető. |

## ALIZ-D32-12

**Derivation, tanult/personal minták és neural jelöltek elkülönítése biztosítsa saját tudás és ideiglenes javaslat határát.**

Forrás: [D32 P0481-P0558](source-text/D32.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Nincs multilingual learned-pattern pipeline; általános review csak alap. |
| Célmodul | ALL-is-One/Language/Learning/multilingual.py; ALL-is-One/Language/Neural/multilingual.py |
| Elfogadási feltétel | Egy kétnyelvű user kifejezése csak user scope; modelljavaslat nem kanonikus, review nélkül nem write-back. |

## ALIZ-D32-13

**A többnyelvű lezárás tényleges runtime/mapping/fordításfüggetlenség és authority-határ tesztjeire támaszkodjon.**

Forrás: [D32 P0559-P0582](source-text/D32.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Hiányzik a teljes csomag és fejezetzáró bizonyítás. |
| Célmodul | ALL-is-One/Language/tests/multilingual/acceptance/ |
| Elfogadási feltétel | Fordító OFF mellett ismert concept és nyelvi mapping használható; ismeretlen eset honest unresolved, nem kitalált fordítás. |

## ALIZ-D33-01

**Források szerepe és licence elkülönítve támogassa a saját nyelvi tudást; LLM nem kanonikus forrás.**

Forrás: [D33 P0004-P0040](source-text/D33.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs forrásolt 01.1 alapfogalmi csomag vagy licencmanifest. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/linguistic_concepts/; ALL-is-One/Knowledge/Language/hu/manifests/foundations.json |
| Elfogadási feltétel | Minden fogalomnak forrás és ellenőrzési státusz; restricted referencia ne kerüljön automatikusan kiadásba. |
| Elsőbbség / eltérés | D33 MyThes/hu thesaurus CORE jelölt állítása ütközik a dátum nélküli D40 VERIFY előírással; dátum alapján nem oldható fel, konkrét fájllicenc-vizsgálat szükséges. |

## ALIZ-D33-02

**Jelentés, nyelvi forma, morfológia, szófaj és sense saját definíció/példa/technikai reprezentáció kapcsolatot kapjon.**

Forrás: [D33 P0041-P0065](source-text/D33.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs fogalmi tananyag; hivatkozástípus nem fogalomértés. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/linguistic_concepts/; ALL-is-One/Knowledge/Language/hu/curriculum/ |
| Elfogadási feltétel | Alíz definíció mellett új példa/ellenpélda besorolását forrásolt indoklással és bizonytalansággal adja. |

## ALIZ-D33-03

**Szinonímia, antonímia és referencia külön kapcsolat/feloldási probléma legyen.**

Forrás: [D33 P0066-P0080](source-text/D33.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs lexikai relációs registry/reference resolver. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/semantics/; ALL-is-One/Language/Semantics/Reference/ |
| Elfogadási feltétel | Rokon jelentés ne legyen teljes ekvivalencia; névmás feloldása kontextushoz és résztvevőhöz kötött. |

## ALIZ-D33-04

**Utterance, beszélő, állítás és beszédaktus külön; nyelvtani forma nem automatikus műveleti intent.**

Forrás: [D33 P0081-P0100](source-text/D33.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs pragmatikai/beszédaktus tananyag és annotátor. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/pragmatics/; ALL-is-One/Language/Semantics/Intent/ |
| Elfogadási feltétel | A meg tudnád nyitni kérdésalakú kérés és idézett felszólítás eltérő jelölt, egyik sem approval. |

## ALIZ-D33-05

**Implicit jelentés, kontextus, bizonytalanság és structured meaning explicit fogalmi modellel.**

Forrás: [D33 P0101-P0120](source-text/D33.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | NOT_INTERPRETED keret van; tényleges implicit/context értés hiányzik. |
| Célmodul | ALL-is-One/Language/Semantics/Context/; ALL-is-One/Language/Semantics/Inference/; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Kontextus nélküli kétértelmű kifejezés unresolved; elegendő kontextussal forráshoz kötött sense/intent jelölt. |

## ALIZ-D33-06

**A fogalmi kompetencia többet követel címkefelismerésnél: saját példa/ellenpélda, különbségtétel és bizonytalan eset.**

Forrás: [D33 P0121-P0132](source-text/D33.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs 01.1 kompetenciateszt. |
| Célmodul | ALL-is-One/Language/tests/foundations/ |
| Elfogadási feltétel | Minden alapkategóriához unseen példa/ellenpélda és boundary eset; hibás magabiztos osztályozás külön mérve. |

## ALIZ-D33-07

**Registry, adapter, lexikai/morfológiai/intent/reference/generation komponensek saját Language pipeline-ban működjenek.**

Forrás: [D33 P0133-P0146](source-text/D33.txt), [D65 P0140-P0159](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A LanguageDomain nem ezeket végzi, csak envelope-ot. |
| Célmodul | ALL-is-One/Language/Runtime/pipeline.py; ALL-is-One/Knowledge/Language/resource_registry.json |
| Elfogadási feltétel | Külső szolgáltató kikapcsolásakor saját definíció és ellenőrzött lookup elérhető, unsupported lépés explicit. |
| Elsőbbség / eltérés | A lemma→concept rövidítés nem kerülheti meg a sense réteget; D65 P0154-P0159 egyértelmű lánca irányadó. |

## ALIZ-D33-08

**Common/hu adat és runtime szaklogika Core-on kívül, fejezetzárás forrásolt tananyaggal és mért kompetenciával.**

Forrás: [D33 P0147-P0160](source-text/D33.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes 01.1 csomag és closure proof. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/curriculum/01_1/; ALL-is-One/Language/tests/foundations/acceptance/ |
| Elfogadási feltétel | Core import/dependency ellenőrzés mellett forrásolt adat és tényleges tesztkimenet szükséges; puszta dokumentum ne kapjon kész státuszt. |

## ALIZ-D34-01

**Morfológia, morféma, szótő, toldalék és képzés külön tudományos fogalom, példákkal és határokkal.**

Forrás: [D34 P0005-P0023](source-text/D34.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs 01.2 morfológiai fogalomtár. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/morphology/concepts/ |
| Elfogadási feltétel | Ház/házak/házban/új képzett alak példa: lemma, stem, morféma és funkció eltérése indokoltan megjelenik. |

## ALIZ-D34-02

**Eset, paradigma, allomorf és zéró morféma forrásolt modellje külön legyen a felületi karakterdarabolástól.**

Forrás: [D34 P0024-P0038](source-text/D34.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs magyar esetalak/paradigma/allomorf csomag. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/morphology/cases/; ALL-is-One/Knowledge/Language/hu/grammar/paradigms/ |
| Elfogadási feltétel | -ban/-ben ugyanazon funkció allomorfként, zéró jel nem kitalált felszíni karakterként szerepeljen. |

## ALIZ-D34-03

**Szóalkotás, összetétel, összetett szófaj, igekötő és szócsalád saját viszonyokként reprezentálandó.**

Forrás: [D34 P0039-P0059](source-text/D34.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs derivációs/összetétel/particle/family registry. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/morphology/derivational/; ALL-is-One/Language/Morphology/compounds.py |
| Elfogadási feltétel | Elváló igekötőt ne prefixként vágjon; szócsalád tagság ne jelentsen automatikus szinonímiát. |

## ALIZ-D34-04

**Ismeretlen alakból több jelölt elemzés adható; nyelvtani információ ne váljon intentté vagy világismereti ténnyé.**

Forrás: [D34 P0060-P0070](source-text/D34.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs unknown-word analyzer és értelmezési határ. |
| Célmodul | ALL-is-One/Language/Morphology/unknown_words.py; ALL-is-One/Language/Morphology/contracts.py |
| Elfogadási feltétel | Új ragozott szó candidate + confidence + provenance; felszólító forma nem műveleti engedély. |

## ALIZ-D34-05

**Kompetenciatesztek definíciót, példát, műveletet, többértelmű és hibás elemzést vizsgáljanak.**

Forrás: [D34 P0071-P0086](source-text/D34.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs 01.2 kompetenciakészlet. |
| Célmodul | ALL-is-One/Language/tests/morphology/ |
| Elfogadási feltétel | Lemmatizálás és morfémafunkció külön pontszám; érvénytelen elemzést bizonytalanként/elutasítva kezelje. |

## ALIZ-D34-06

**A morfológiai flow külső elemzőből saját tudáshoz és validált jelölthöz vezessen; források/closure dokumentáltak.**

Forrás: [D34 P0087-P0099](source-text/D34.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs adapter→saját tudás→elemzés lánc. |
| Célmodul | ALL-is-One/Language/Morphology/pipeline.py; ALL-is-One/Knowledge/Language/hu/manifests/morphology_resources.json |
| Elfogadási feltétel | Két elemző eltérő eredménye saját sémában összevethető; kanonizálás csak forrásolt ellenőrzéssel. |

## ALIZ-D35-01

**Morfológiai technológia és saját tananyag külön; meglévő NLP/Hunspell komponens adapteren át támogassa a rendszert.**

Forrás: [D35 P0005-P0013](source-text/D35.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs morfológiai adapterréteg vagy saját tananyagcsomag. |
| Célmodul | ALL-is-One/Language/Morphology/resource_adapters/; ALL-is-One/Knowledge/Language/hu/morphology/ |
| Elfogadási feltétel | Az elemző lecserélése ne változtassa a saját fogalmi séma és Core kapcsolatát. |

## ALIZ-D35-02

**Lemma és szótő eltérő fogalom; UD POS/feature normalizált technikai séma, nem teljes magyar grammatika.**

Forrás: [D35 P0014-P0026](source-text/D35.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | LexemeReference lemma mezője nem elemző; nincs stem/feature mapping. |
| Célmodul | ALL-is-One/Language/Morphology/contracts.py; ALL-is-One/Language/Morphology/ud_mapping.py |
| Elfogadási feltétel | Ragozott/képzett alak példán a lemma és stem külön helyes érték; UD mapping forrásolt magyar definícióra mutat. |

## ALIZ-D35-03

**Képzés, ragozás és elváló igekötő külön elemzési mechanizmus legyen.**

Forrás: [D35 P0027-P0040](source-text/D35.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs derivational/inflectional/particle analyzer. |
| Célmodul | ALL-is-One/Language/Morphology/derivation.py; ALL-is-One/Language/Morphology/inflection.py; ALL-is-One/Language/Morphology/particles.py |
| Elfogadási feltétel | Megír/írta meg elemzésben az igekötő kapcsolata azonos, képző nem keveredik esetjellel. |

## ALIZ-D35-04

**Összetételek, szócsaládok és ismeretlen szavak jelöltekből elemezhetők, bizonytalanságot megőrizve.**

Forrás: [D35 P0041-P0055](source-text/D35.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs compound/family/unknown resolver. |
| Célmodul | ALL-is-One/Language/Morphology/compounds.py; ALL-is-One/Language/Morphology/word_family.py |
| Elfogadási feltétel | Új összetételnél több szegmentálás maradhat; rokonság nem garantál jelentésazonosságot. |

## ALIZ-D35-05

**Letölthető és restricted tanító/referenciaadat külön csomagolási/felhasználási döntést kapjon.**

Forrás: [D35 P0056-P0064](source-text/D35.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs magyar morfológiai resource manifest. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/manifests/morphology_resources.json |
| Elfogadási feltétel | Minden kiválasztott csomag pontos verzió/hash/licenc; korlátozott korpusz nincs automatikusan build/fixture csomagban. |

## ALIZ-D35-06

**Saját komponensek forrásolt elemző-jelölteket ellenőrizzenek; teacher→verification→write-back kontrollált.**

Forrás: [D35 P0065-P0081](source-text/D35.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Általános review van, morfológiai elemzés/adatimport write-back nincs. |
| Célmodul | ALL-is-One/Language/Morphology/validator.py; ALL-is-One/Language/Learning/morphology.py |
| Elfogadási feltétel | LLM téves képzőelemzése lexikai/szabályforrás ellenében elutasított; csak ellenőrzött rekord juthat kanonikus adatba. |

## ALIZ-D35-07

**Morfológiai tesztkészlet külön mérje lemmát, feature-t, igekötőt, összetételt, ismeretlen és többértelmű alakot.**

Forrás: [D35 P0082-P0094](source-text/D35.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs fejezet szerinti golden suite. |
| Célmodul | ALL-is-One/Language/tests/morphology/ |
| Elfogadási feltétel | Minden családhoz jó/rossz/határeset; unseen lemmákon paradigma működése külön mérhető. |

## ALIZ-D35-08

**Fokozatos integráció stabil saját sémát és saját tudáshoz kapcsolható elemzést eredményezzen Core szaklogika nélkül.**

Forrás: [D35 P0095-P0117](source-text/D35.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs futó morfológiai csomag vagy függetlenségi bizonyítás. |
| Célmodul | ALL-is-One/Language/Morphology/pipeline.py; ALL-is-One/Language/tests/morphology/independence.py |
| Elfogadási feltétel | Külső teacher OFF mellett elfogadott definíció/kapcsolat visszakereshető; ismeretlen runtime elemzés honest unavailable. |

## ALIZ-D36-01

**HuSpaCy, UD és Hunspell eltérő szerepű adapter legyen, kód/modell/adat verzióval és licencekkel.**

Forrás: [D36 P0005-P0016](source-text/D36.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Egyik adapter sem található a Language domainben. |
| Célmodul | ALL-is-One/Language/Morphology/resource_adapters/huspacy.py; ALL-is-One/Language/Morphology/resource_adapters/hunspell.py; ALL-is-One/Knowledge/Language/hu/manifests/pos_resources.json |
| Elfogadási feltétel | NLP POS, UD schema és lexikai ellenőrzés eredete elkülönül; hiányzó modell explicit unavailable. |

## ALIZ-D36-02

**Magyar szófaji/grammatikai fogalom saját Knowledge; kontextus módosíthatja a gépi elemzést.**

Forrás: [D36 P0017-P0024](source-text/D36.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs magyar POS fogalomtár és kontextusos disambiguation. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/grammar/parts_of_speech/; ALL-is-One/Language/Morphology/pos.py |
| Elfogadási feltétel | Ugyanaz a felszíni alak két mondatban eltérő POS-jelöltet kaphat, forrásolt indokkal. |

## ALIZ-D36-03

**Feature registry, paradigma és zárt szóosztály teljes explicit adatcsomag szükséges.**

Forrás: [D36 P0025-P0035](source-text/D36.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs feature/paradigm/closed-class adatkészlet. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/grammar/features/; ALL-is-One/Knowledge/Language/hu/grammar/paradigms/; ALL-is-One/Knowledge/Language/hu/closed_class/ |
| Elfogadási feltétel | Minden támogatott kategóriához forrás/mapping; zárt készlet teljessége kijelölt forrásleltárhoz ellenőrizhető. |

## ALIZ-D36-04

**POS/morph elemzés függjön lexikontól és mondatkörnyezettől, saját sémába kapcsolva, ne Core-ba kerüljön.**

Forrás: [D36 P0036-P0048](source-text/D36.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Hiányzik a dependency-aware nyelvi analyzer pipeline. |
| Célmodul | ALL-is-One/Language/Morphology/pipeline.py; ALL-is-One/Language/Morphology/contracts.py |
| Elfogadási feltétel | Parser/lexikon ellentmondása candidate státuszt adjon; Core-nak csak validált strukturált eredmény. |

## ALIZ-D36-05

**A flow és tesztek különítsék el grammatikai címke felismerését a fogalmi tudástól és kommunikációs intenttől.**

Forrás: [D36 P0049-P0060](source-text/D36.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs POS/feature competency suite. |
| Célmodul | ALL-is-One/Language/tests/pos_and_features/ |
| Elfogadási feltétel | Mood=Imp példán nincs automatikus command/approval; címke, magyar fogalom és kontextus egyaránt tesztelve. |

## ALIZ-D36-06

**A magyar nyelvészeti és technikai források konkrét provenance-kapcsolattal támaszszák alá az adatokat.**

Forrás: [D36 P0061-P0066](source-text/D36.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs rekordhoz kötött 01.3 forrásjegyzék. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/manifests/pos_sources.json |
| Elfogadási feltétel | UD leírás és magyar grammatikai forrás külön resource-id; minden definíció a megfelelőhöz kapcsolódjon. |

## ALIZ-D37-01

**Tudományos magyar POS-fogalmak saját definícióval/kritériumokkal, forrással; nyílt osztály nem teljes kézi szólista.**

Forrás: [D37 P0004-P0009](source-text/D37.txt), [D37 P0097-P0113](source-text/D37.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs forrásolt POS fogalomtár vagy adatcsomag. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/grammar/parts_of_speech/ |
| Elfogadási feltétel | Minden fő POS-hoz magyar definíció, ismérvek, példák, UD mapping és forrás; a kategória fogalma unseen példán ellenőrizhető. |

## ALIZ-D37-02

**NOUN/PROPN/VERB/ADJ/ADV/NUM/PRON/DET/ADP/CCONJ/SCONJ/AUX/PART/INTJ és technikai kategóriák magyar határa dokumentált.**

Forrás: [D37 P0010-P0037](source-text/D37.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs kategóriánkénti rekord és határpélda. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/grammar/parts_of_speech/ |
| Elfogadási feltétel | NUM/névmás/determináns és igekötő/partikula eltérő fogalom megfeleltetése ne legyen kényszerített 1:1 UD mapping. |

## ALIZ-D37-03

**Number/Person/Case/Tense/Mood/Definite/Poss/Degree/Polarity/VerbForm magyar jelentése külön a technikai feature-től.**

Forrás: [D37 P0038-P0057](source-text/D37.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs magyar feature registry. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/grammar/features/ |
| Elfogadási feltétel | Tense ne legyen lexikai időhatározó, Number ne mennyiségfogalom; Mood=Imp ne adjon műveleti intentet. |

## ALIZ-D37-04

**Többjelöltű kontextusos elemzés, produktív paradigma és rendhagyó alak külön csomagban, ellenpéldákkal.**

Forrás: [D37 P0058-P0065](source-text/D37.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ambiguity/paradigm/irregular registry. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/grammar/paradigms/; ALL-is-One/Knowledge/Language/hu/morphology/irregular_forms/; ALL-is-One/Language/Morphology/ambiguity.py |
| Elfogadási feltétel | Ismeretlen lemmán szabályos paradigma alkalmazása, rendhagyón külön kivétel; két elemzésnél bizonytalanság. |

## ALIZ-D37-05

**Teljes forrásolt zárt szóosztály-készletek kellenek: névmások, névelők, kötőszók, névutók, segédigék, partikulák, igekötők.**

Forrás: [D37 P0066-P0081](source-text/D37.txt), [D37 P0125-P0134](source-text/D37.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A dokumentum listát követel, de a repóban teljes gépi lexikon nincs. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/closed_class/; ALL-is-One/Knowledge/Language/hu/morphology/verbal_particles/ |
| Elfogadási feltétel | Kijelölt nyelvészeti forrás teljes leltárával egyező gépi készlet; csoport/funkció/forrás és eltérésjegyzék minden rekordnál. |

## ALIZ-D37-06

**Esetmorféma/allomorf, inflectional és derivational referencia gépi adatcsomagja szükséges.**

Forrás: [D37 P0075-P0080](source-text/D37.txt), [D37 P0135-P0142](source-text/D37.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs morfémalexikon. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/morphology/case_suffixes/; ALL-is-One/Knowledge/Language/hu/morphology/inflectional/; ALL-is-One/Knowledge/Language/hu/morphology/derivational/ |
| Elfogadási feltétel | Morféma funkcióhoz, allomorfhoz, feltételhez és forráshoz kapcsolódik; egy alak több funkciója elkülönített. |

## ALIZ-D37-07

**Download/use, reference/schema, scientific-source derivation és saját schema külön; teacher után cross-check/review/write-back.**

Forrás: [D37 P0082-P0096](source-text/D37.txt), [D37 P0118-P0124](source-text/D37.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Általános learning review létezik, konkrét POS csomag-ingestion nincs. |
| Célmodul | ALL-is-One/Language/Learning/pos_ingestion.py; ALL-is-One/Knowledge/Language/hu/manifests/pos_resources.json |
| Elfogadási feltétel | LLM rekord és NLP eltérés emberi review-ra kerül; restricted adat nem kanonizálható kiadhatóként. |

## ALIZ-D37-08

**MorphemeRecord tartalmazzon morpheme_id, language, forms/allomorphs, type, function, UD mapping, constraints, példák/határesetek és source/version/provenance mezőket.**

Forrás: [D37 P0143-P0152](source-text/D37.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs morfémarekordséma, allomorf-azonosság vagy betöltött morfémalexikon. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/morphology/schemas/morpheme.schema.json |
| Elfogadási feltétel | -ban/-ben alakok azonos morpheme_id-hoz, típushoz és feltételhez kötődjenek; hiányos forrás vagy érvénytelen típus schemahibát adjon. |

## ALIZ-D37-09

**Feature-mapping, paradigma, rendhagyó alak és POS ambiguity saját strukturált rekord legyen.**

Forrás: [D37 P0153-P0173](source-text/D37.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs a melléklet sémáit megvalósító csomag. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/grammar/features/; ALL-is-One/Knowledge/Language/hu/grammar/paradigms/; ALL-is-One/Language/Morphology/contracts.py |
| Elfogadási feltétel | Rendhagyó alak referál normál paradigmára, eltéréssel; ambiguous elemzés mindkét jelöltet confidence-szel őrzi. |

## ALIZ-D37-10

**Common fogalmak, magyar adatok, runtime és forráslicencek külön könyvtár/séma felelősség.**

Forrás: [D37 P0174-P0198](source-text/D37.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs a melléklet szerinti adatkönyvtár vagy loader. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/grammar/; ALL-is-One/Knowledge/Language/hu/grammar/; ALL-is-One/Language/Morphology/ |
| Elfogadási feltétel | Common definíció nem tárol magyar szólistát, runtime nem írja felül forrásadatot; loader scope-t ellenőriz. |
| Elsőbbség / eltérés | D37 dátum nélküli és 01.Z-ig ideiglenes struktúrát ad; D65 frissebb Language/Knowledge felosztását kell követni. |

## ALIZ-D37-11

**Tanítás→ellenőrzés→write-back után forrásfrissítés újraellenőrzést indítson; nyelvtani kategória továbbra ne legyen intent.**

Forrás: [D37 P0199-P0211](source-text/D37.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Nincs POS-specifikus revalidation vagy teacher curriculum. |
| Célmodul | ALL-is-One/Language/Learning/pos_ingestion.py; ALL-is-One/Language/Learning/revalidation.py |
| Elfogadási feltétel | Forrásverzió csere az érintett rekordot stale/review státuszba teszi; változatlan független rekord nem sérül. |

## ALIZ-D37-12

**A closure definíciót, closed-class lookupot, morfémafunkciót, új lemmán paradigmát, kivételt, context POS-t és hibás LLM elutasítását tesztelje.**

Forrás: [D37 P0212-P0227](source-text/D37.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs 01.3B kompetenciateszt és teljes adatcsomag. |
| Célmodul | ALL-is-One/Language/tests/pos_and_features/ |
| Elfogadási feltétel | A felsorolt hét próbafajta gold eredménnyel; kész státuszhoz valódi gépi zárt lexikon és tesztkimenet szükséges. |

## ALIZ-D38-01

**UD/parser eredmény saját mondattani registrybe kerüljön; a gépi dependency tree nem önmagában nyelvi megértés.**

Forrás: [D38 P0004-P0020](source-text/D38.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs parser adapter vagy syntax registry. |
| Célmodul | ALL-is-One/Language/Syntax/resource_adapters/; ALL-is-One/Knowledge/Language/hu/grammar/syntax/ |
| Elfogadási feltétel | Két parser eltérő címkéit saját relációkra mappingelje, forrás/confidence megőrzésével. |

## ALIZ-D38-02

**Clause, topic, focus és mondatséma külön réteg legyen; magyar szórend pragmatikai hatását is reprezentálja.**

Forrás: [D38 P0021-P0037](source-text/D38.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs clause/topic/focus analyzer. |
| Célmodul | ALL-is-One/Language/Syntax/clause.py; ALL-is-One/Language/Syntax/information_structure.py |
| Elfogadási feltétel | Péter hívta Annát/Annát Péter hívta/Péter hívta csak Annát eltérő fókuszát ne azonosítsa mechanikus szórenddel. |

## ALIZ-D38-03

**Igekötő, összetétel, mellérendelés, alárendelés és igenévi szerkezet külön struktúrában.**

Forrás: [D38 P0038-P0056](source-text/D38.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ezekre saját syntax matcher és kapcsolati séma. |
| Célmodul | ALL-is-One/Language/Syntax/constructions.py; ALL-is-One/Language/Syntax/clause.py |
| Elfogadási feltétel | Elváló igekötő és beágyazott mellékmondat kapcsolata nem veszhet el; koordináció két külön eseményt adhat. |

## ALIZ-D38-04

**Tagadás hatóköre, mondattípus és ellipszis forrásolt jelöltként kezelendő.**

Forrás: [D38 P0057-P0069](source-text/D38.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs negation scope vagy ellipsis resolver. |
| Célmodul | ALL-is-One/Language/Syntax/negation.py; ALL-is-One/Language/Syntax/ellipsis.py |
| Elfogadási feltétel | Nem Péter hívta/ Péter nem hívta külön scope; kihagyott szereplő kontextus nélkül unresolved. |

## ALIZ-D38-05

**Többértelmű szintaxis jelöltlistát és confidence/provenance-t adjon a szemantikának.**

Forrás: [D38 P0070-P0089](source-text/D38.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs SyntaxAnalysisCandidate vagy syntax→meaning adapter. |
| Célmodul | ALL-is-One/Language/Syntax/contracts.py; ALL-is-One/Language/Syntax/pipeline.py |
| Elfogadási feltétel | Két lehetséges csatolást őrizzen meg; LLM választása ne törölje ellenőrizetlenül az alternatívát. |

## ALIZ-D38-06

**Mondatértés nem intent/engedély; Core-on kívüli, forrásolt komponensek és kompetenciatesztek zárják a fejezetet.**

Forrás: [D38 P0090-P0111](source-text/D38.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs syntax competency suite és tényleges parser integráció. |
| Célmodul | ALL-is-One/Language/tests/syntax/; ALL-is-One/Knowledge/Language/hu/manifests/syntax_resources.json |
| Elfogadási feltétel | Felszólító idézet és kérdésalakú kérés helyes különbsége; jó/rossz/ambiguous függőségi fa tesztelt, authority változatlan. |

## ALIZ-D39-01

**Predikátum, szemantikai szerep és módosító fogalma különítsen el grammatikai címkét és jelentésbeli funkciót.**

Forrás: [D39 P0004-P0019](source-text/D39.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs szerep/predikátum tananyag vagy mapper. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/syntax_semantics/; ALL-is-One/Language/Syntax/role_mapping.py |
| Elfogadási feltétel | Alany nem minden esetben cselekvő; birtokos/cél/eszköz szerep explicit bizonyítékkal. |

## ALIZ-D39-02

**Phrase/clause, koordináció, alárendelés, beágyazás és nem véges szerkezet forrásolt modell és kapcsolati séma.**

Forrás: [D39 P0020-P0040](source-text/D39.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs construction/clause registry. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/grammar/constructions/; ALL-is-One/Language/Syntax/clause.py |
| Elfogadási feltétel | Két beágyazási szint és koordinált elemek helyes gráfban, forráspéldákkal és ellenpéldákkal. |

## ALIZ-D39-03

**Magyar szórend, topic/focus, igekötő és tagadás hatóköre kontextusos jelentést hordozzon.**

Forrás: [D39 P0041-P0053](source-text/D39.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs information-structure/negation analyzer. |
| Célmodul | ALL-is-One/Language/Syntax/information_structure.py; ALL-is-One/Language/Syntax/negation.py |
| Elfogadási feltétel | Csak Péter nem írta át/a fájlt nem írta át elkülönített fókusz/tagadás; nincs csendes polarity flip. |

## ALIZ-D39-04

**Mondattípus, ellipszis, egyeztetés, kvantor és ambiguity a strukturált meaninghez kapcsolódjon, automatikus intent nélkül.**

Forrás: [D39 P0054-P0071](source-text/D39.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | StructuredMeaning üres, syntax-semantic bridge nincs. |
| Célmodul | ALL-is-One/Language/Syntax/meaning_bridge.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Mindegyik/nem mindegyik és hiányos válasz eltérő jelentés; felszólító nyelvtan önmagában nem action request. |

## ALIZ-D39-05

**Construction registry és teljes Knowledge/Data Package szabályokat, definíciót, magyar példát, ellenpéldát és provenance-t tartalmazzon.**

Forrás: [D39 P0072-P0094](source-text/D39.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs mondatszerkezeti adatcsomag. |
| Célmodul | ALL-is-One/Knowledge/Language/hu/grammar/constructions/; ALL-is-One/Knowledge/Language/schemas/construction.schema.json |
| Elfogadási feltétel | Minden konstrukció rekordja validálható, slot/constraint/példa/forrás mezőkkel; hibás példa elutasítási okkal. |

## ALIZ-D39-06

**Gépi UD/syntax reprezentációt saját fogalmi szerepre mapelje; technikai címke nem kanonikus szemantika.**

Forrás: [D39 P0095-P0104](source-text/D39.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs UD→saját szerep mapping. |
| Célmodul | ALL-is-One/Language/Syntax/ud_mapping.py; ALL-is-One/Knowledge/Language/hu/grammar/syntax_mappings/ |
| Elfogadási feltétel | Ugyanazon dependency reláció kontextustól függően eltérő szerepre mapelhető; mapping döntés provenance-szel. |

## ALIZ-D39-07

**Mondattani tesztcsomag egyszerű/összetett, fókusz/tagadás, ellipszis és többértelmű esetekkel.**

Forrás: [D39 P0105-P0116](source-text/D39.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs 01.4B golden suite. |
| Célmodul | ALL-is-One/Language/tests/syntax/ |
| Elfogadási feltétel | Minden felsorolt jelenséghez elvárt gráf/role/scope és hibás alternatíva, unseen szerkezeteken külön mérés. |

## ALIZ-D39-08

**Forrásolt teacher→verification→write-back és frissítés utáni revalidation kell; LLM nem végső szaktekintély.**

Forrás: [D39 P0117-P0131](source-text/D39.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Általános review van, syntax-specific curriculum/validator nincs. |
| Célmodul | ALL-is-One/Language/Learning/syntax_ingestion.py; ALL-is-One/Language/Syntax/validator.py |
| Elfogadási feltétel | LLM elemzés tudományos/annotált példával ütközve review/rejected; elfogadott rekord verziózott és forrásolt. |

## ALIZ-D39-09

**Common fogalmak, magyar tananyag és runtime könyvtárak külön; closure működő képességekre támaszkodjon.**

Forrás: [D39 P0132-P0173](source-text/D39.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes syntax domain/adatcsomag/closure report. |
| Célmodul | ALL-is-One/Language/Syntax/; ALL-is-One/Knowledge/Language/hu/grammar/syntax/; ALL-is-One/Language/tests/syntax/acceptance/ |
| Elfogadási feltétel | Core-ba nem kerül mondattani szabály; tananyag+adat+elemző+kompetenciakimenet együtt szükséges a lezáráshoz. |
| Elsőbbség / eltérés | A dátum nélküli útvonaljavaslatot D65 Language/Syntax iránya rendezi. |

## ALIZ-D40-01

**Tartós Lexeme→Sense→Concept/Synset modellel külön lexikai és fogalmi registry épüljön.**

Forrás: [D40 P0004-P0012](source-text/D40.txt), [D40 P0055-P0065](source-text/D40.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak immutable referencia és nem kanonikus linkjelölt van, tároló/lookup nincs. |
| Célmodul | ALL-is-One/Knowledge/Language/lexeme_registry.py; ALL-is-One/Knowledge/Language/sense_registry.py; ALL-is-One/Knowledge/Concepts/Concepts/registry.py |
| Elfogadási feltétel | Egy lexémához két definíciós sense, több nyelvhez közös concept, külső id-k és verzió/provenance megtartva. |

## ALIZ-D40-02

**Princeton és Open English WordNet külön örökölt/új tartalomlicenccel fogalmi gerincjelölt, nem saját igazságforrás-helyettesítő.**

Forrás: [D40 P0013-P0021](source-text/D40.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs WordNet importer/adapter és komponenslicenc-manifest. |
| Célmodul | ALL-is-One/Language/Semantics/Lexical/resource_adapters/wordnet.py; ALL-is-One/Knowledge/Language/manifests/wordnet_resources.json |
| Elfogadási feltétel | Importált synset külső id/verzió és komponenslicenc szerint visszakereshető; saját concept-id nem egyszerű külső id másolat. |
| Elsőbbség / eltérés | GREEN a dokumentum állítása; konkrét artefaktum jogszerűségét e feladat nem ellenőrizte. |

## ALIZ-D40-03

**Hungarian WordNet restricted provenance megmaradjon; OMW-tagság ne tegye nyílttá.**

Forrás: [D40 P0022-P0031](source-text/D40.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs restricted teacher adapter és distribution gate. |
| Célmodul | ALL-is-One/Language/Learning/resource_adapters/huwn_teacher.py; ALL-is-One/Knowledge/Language/license_registry.json |
| Elfogadási feltétel | derived_from=Hungarian WordNet és restricted_review_required minden származtatott rekordnál; kiadási export blokkolja. |
| Elsőbbség / eltérés | A saját tanítás is a konkrét feltételekhez kötött, a dokumentum nem általános felhasználási engedély. |

## ALIZ-D40-04

**Wikidata Lexemes és world-concept graph eltérő adapteren át, magyar lefedettség mérésével kapcsolódjon.**

Forrás: [D40 P0032-P0040](source-text/D40.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs Wikidata lexeme/concept adapter vagy coverage report. |
| Célmodul | ALL-is-One/Language/Semantics/Lexical/resource_adapters/wikidata_lexeme.py; ALL-is-One/Knowledge/Concepts/Adapters/wikidata.py |
| Elfogadási feltétel | Lexeme/sense/form mezők és entity/osztály kapcsolatok külön; magyar gold halmazon coverage/quality mérve. |

## ALIZ-D40-05

**Magyar thesaurus konkrét fájllicence integráció előtt ellenőrzendő; WSD korpusz korlátozott training-reference.**

Forrás: [D40 P0041-P0049](source-text/D40.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs thesaurus/WSD resource manifest vagy licenckapu. |
| Célmodul | ALL-is-One/Language/Semantics/Lexical/resource_adapters/thesaurus.py; ALL-is-One/Knowledge/Language/hu/manifests/lexical_resources.json |
| Elfogadási feltétel | VERIFY adat nincs automatikusan import/kiadás; WSD eredetű fixture distribution statusát megőrzi. |
| Elsőbbség / eltérés | D33 CORE-jelölt/GPL állítása és D40 VERIFY dátum nélkül ütközik; licence audit szükséges, nem dokumentumsorrendből döntés. |

## ALIZ-D40-06

**LLM lexéma+context+sense-candidates bemenetből confidence/provenance jelöltet adjon; lexikai validator döntsön, WSD részlete külön fejezet.**

Forrás: [D40 P0050-P0054](source-text/D40.txt), [D40 P0076-P0080](source-text/D40.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs sense inventory/WordSenseInterface vagy semantic validator. |
| Célmodul | ALL-is-One/Language/Semantics/Lexical/sense_lookup.py; ALL-is-One/Language/Semantics/Lexical/validator.py |
| Elfogadási feltétel | A kar több sense-t adjon; kontextus nélkül nincs kényszerített nyertes, modell által kitalált sense elutasítható. |

## ALIZ-D40-07

**Semantic Relation Registry explicit típust, irányt, forrást, confidence-t és terjesztési státuszt tároljon.**

Forrás: [D40 P0066-P0069](source-text/D40.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs szemantikai relációtár. |
| Célmodul | ALL-is-One/Knowledge/Concepts/Relations/registry.py; ALL-is-One/Knowledge/Language/schemas/semantic_relation.schema.json |
| Elfogadási feltétel | Hypernym/hyponym és meronym/holonym fordított iránya konzisztensen lekérdezhető; related nem synonym. |

## ALIZ-D40-08

**External Mapping Registry őrizze WordNet/Wikidata/HuWN azonosítókat és korlátozásokat.**

Forrás: [D40 P0070-P0075](source-text/D40.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference→SenseReference→ConceptReference és LanguageConceptLinkCandidate típusok; canonical=False, review_required=True, confidence_calibrated=False. Nincs tartós registry/lookup/ontológia. Tesztolvasás, nem futás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs külső mapping registry vagy licence-lineage. |
| Célmodul | ALL-is-One/Knowledge/Concepts/ExternalMappings/registry.py |
| Elfogadási feltétel | Külső mapping hozzáadása ne emelje szabadon terjeszthetővé az eredeti restricted rekordot. |

## ALIZ-D40-09

**Tanítási prioritás után független cross-check, candidate/corroborated/human_verified/rejected státusz és ellenőrzött write-back.**

Forrás: [D40 P0081-P0094](source-text/D40.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>); [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>) |
| Kódmegfigyelés | LearningCanonicalizationService bizonyíték/reflection/origin mellett javasol és review-z; AI eredet külön ellenőrzést igényel. Az új LearningDomain candidate-only. Nincs nyelvi dataset/import/korrekció pipeline. Tesztek olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>) |
| Konkrét hiány | Általános review megvan, lexikai validáció/saját registry write-back nincs. |
| Célmodul | ALL-is-One/Language/Learning/lexical_ingestion.py; ALL-is-One/Knowledge/Language/verification.py |
| Elfogadási feltétel | Két független forrás és/vagy emberi review indoka tárolt; candidate nem kerül kanonikus lookup eredménybe. |

## ALIZ-D40-10

**Lexikai önállósodást HuWN/WordNet/LLM egyenkénti kikapcsolásával kell mérni.**

Forrás: [D40 P0095-P0100](source-text/D40.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs saját lexikai lookup vagy independence suite. |
| Célmodul | ALL-is-One/Language/tests/lexical/independence.py |
| Elfogadási feltétel | Már ellenőrzött kapcsolat mindhárom teacher OFF esetén saját Knowledge-ből előhívható, licenc/származás változatlan. |

## ALIZ-D40-11

**GREEN/YELLOW/VERIFY/RED státusz artefaktum- és verzióspecifikus; nem márkanév és nem korlátlan jogszerűségi ígéret.**

Forrás: [D40 P0101-P0115](source-text/D40.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A HEAD 862f5cdf fájl- és szimbólumleltárában a megnevezett nyelvi komponens/adatcsomag nem található; ez kódolvasási megállapítás, nem tesztfutás. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs gépi erőforrás-státusz és release szűrő. |
| Célmodul | ALL-is-One/Knowledge/Language/resource_registry.json; ALL-is-One/Knowledge/Language/license_registry.json |
| Elfogadási feltétel | Azonos projekt két verziója eltérő státuszt hordozhasson; VERIFY/RED és restricted export külön elutasítási ok. |

## ALIZ-D40-12

**Registryk, adapterek, semantic validator és provenance-write-back Core-on kívüli teljes láncot alkossanak; lexikai relációtan/WSD más fejezet határa.**

Forrás: [D40 P0116-P0156](source-text/D40.txt), [D65 P0140-P0159](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>) |
| Kódmegfigyelés | StructuredLanguageInput/LanguageDomain: nyers szöveg és eredet továbbítása; StructuredMeaning kizárólag NOT_INTERPRETED, üres claims, unresolved=True; nincs NLP. A tesztfájl olvasva, nem futtatva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs a felsorolt komponensekből futó lexikai-szemantikai pipeline. |
| Célmodul | ALL-is-One/Language/Semantics/Lexical/pipeline.py; ALL-is-One/Language/tests/lexical/acceptance/ |
| Elfogadási feltétel | Lexéma→sense candidate→forrásellenőrzés→verified relation→saját lookup végigkövethető; licencszaklogika nem a Core-ban. |
| Elsőbbség / eltérés | D65 új Knowledge/Concepts elkülönítése irányadó; D40 dátum nélkül nem írhatja ezt felül. |
