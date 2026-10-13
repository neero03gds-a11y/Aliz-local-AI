# Lexikai jelentés, referencia, szándék és inferencia

[Áttekintés](../ALIZ_REQUIREMENT_MODULE_GAP_MAP.md) · [Forrásjegyzék](source-index.md) · [Modulindex](module-index.md)

A teszthivatkozások a meglévő részfunkciók tesztforrásai; nem igazolják a teljes követelményt. Az elfogadási feltétel a még szükséges célpróba. A célmodul tervezett logikai hely, nem létezési állítás.

## ALIZ-D41-01

**Lexeme, Sense, Concept és Referent külön típussal és azonosítóval kapcsolódjon.**

Forrás: [D41 P0020-P0038](source-text/D41.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A referenciákon túl nincs teljes típusrendszer és referensmodell. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Azonos alak több sense-re és két nyelv azonos conceptre mutasson; konkrét referens ne legyen concept. |

## ALIZ-D41-02

**Sense-szintű szinonímia és többféle antonímia legyen kontextushoz kötve.**

Forrás: [D41 P0039-P0050](source-text/D41.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs relációtípus vagy helyettesíthetőségi feltétel. |
| Célmodul | ALL-is-One/Knowledge/Concepts/Relations/semantic_relations.py |
| Elfogadási feltétel | Szinonima ne legyen minden kontextusban ekvivalens; not warm ne jelentse automatikusan cold. |

## ALIZ-D41-03

**Hipernímia, rész-egész, következmény, ok, deriváció és related relációk különüljenek el.**

Forrás: [D41 P0051-P0070](source-text/D41.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs típusozott irányított relációs gráf. |
| Célmodul | ALL-is-One/Knowledge/Concepts/Relations/semantic_relations.py |
| Elfogadási feltétel | Kutya–állat irányát, kerék–autó részviszonyát és ok/következmény eltérését validált fixture ellenőrizze. |

## ALIZ-D41-04

**Használati korlát, homonímia és poliszémia tárolása különüljön el a futásidejű WSD-től.**

Forrás: [D41 P0071-P0081](source-text/D41.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs sense inventory vagy usage lookup. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Language/Semantics/Context/sense_resolver.py |
| Elfogadási feltétel | A kar sense-lista állandó maradjon különböző mondatok feloldásakor. |

## ALIZ-D41-05

**Többszavas kifejezés, kollokáció és idiomatikus jelentés külön rekord legyen.**

Forrás: [D41 P0082-P0095](source-text/D41.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs MWE-rekord vagy literal/idiomatic feloldás. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | A tesztcsomag legalább egy literális és egy idiomatikus minimal pairt elkülönítsen. |

## ALIZ-D41-06

**Teljes Lexeme/Sense/Concept Registry séma, definíció, nyelv, POS, státusz, verzió és provenance szükséges.**

Forrás: [D41 P0096-P0139](source-text/D41.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak két hivatkozástípus és nem kanonikus conceptlink létezik. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Kötelező mező nélküli rekord elutasítandó, verziózott sense–concept kapcsolat visszakereshető legyen. |

## ALIZ-D41-07

**SemanticRelation, DomainUsage, MWE és ExternalMapping sémákban szerepeljen scope, evidencia és korlátozott forráseredet.**

Forrás: [D41 P0140-P0199](source-text/D41.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A gazdag sémák és leképezési státuszok hiányoznak. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Knowledge/Concepts/Relations/semantic_relations.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Restricted külső mapping ne váljon általános terjeszthető definícióvá; a lánc auditálható maradjon. |

## ALIZ-D41-08

**Erőforrásonként különítsük el teacher, runtime, benchmark és terjesztési jogot; a WordNet/Wikidata/huWN/WSD/tezaurusz dokumentumbeli státuszát rögzítsük.**

Forrás: [D41 P0200-P0236](source-text/D41.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi erőforrás- és licencregiszter. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Ismeretlen vagy korlátozott jogú rekord exportja blokkolt, helyi referenciahasználata külön policy szerint ellenőrzött legyen. |

## ALIZ-D41-09

**Teacher-jelöltből csak ellenőrzés és státuszváltás után legyen ellenőrzött nyelvi tudás.**

Forrás: [D41 P0237-P0244](source-text/D41.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService.propose/review explicit evidenciát, reflexiót és eredetet kér; AI-only jelöltet független ellenőrzés nélkül nem fogad el. Review nem ír rekordot. LearningDomain csak nem kanonikus borítékot ad. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A generic learning review nem lexical intake. |
| Célmodul | ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | AI-jelölt független ellenőrzés nélkül ne kerüljön kanonikus lexikonba; elutasítás megőrizhető legyen. |

## ALIZ-D41-10

**Kötelező pozitív, negatív és többértelmű példatár fedje a lexikai relációkat és forráskorlátokat.**

Forrás: [D41 P0245-P0258](source-text/D41.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs D41-specifikus kompetenciakorpusz. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Minden relációcsaládhoz legyen jó/hibás példa és ellenőrzött oracle. |

## ALIZ-D41-11

**A lexikai csomag tartalmazzon tudást, sémát, példát, tesztet, licencet és kompetenciahatárt.**

Forrás: [D41 P0259-P0280](source-text/D41.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs telepíthető, verziózott Language knowledge package. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Package audit csak teljes mező- és forráslefedettségnél engedje a támogatott státuszt. |

## ALIZ-D42-01

**SenseCandidate-generálás és RESOLVED/AMBIGUOUS/UNRESOLVED állapotok különüljenek el a kanonikus inventorytól.**

Forrás: [D42 P0009-P0021](source-text/D42.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs WSD futásidejű állapotgép. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py |
| Elfogadási feltétel | Azonos szóhoz két sense maradhasson nyitott; ismeretlen szó ne kapjon találomra ismert sense-t. |

## ALIZ-D42-02

**A kontextus lexikai, mondat-, diskurzus-, domain-, személyes és projektforrásait evidenciával kell összeállítani.**

Forrás: [D42 P0022-P0031](source-text/D42.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs context evidence séma vagy ContextAssembler. |
| Célmodul | ALL-is-One/Language/Semantics/Context/context_assembler.py |
| Elfogadási feltétel | Azonos mondat eltérő project-contexttel eltérő jelöltrangsort adjon, megjelölt bizonyítékkal. |

## ALIZ-D42-03

**Graph/gloss/embedding/LLM és hibrid sense-resolver cserélhető score-forrás legyen.**

Forrás: [D42 P0032-P0054](source-text/D42.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs backend interface, fusion vagy grafos/gloss lookup. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Két fake score-backend cseréje ugyanazt a szerződést adja; score nem válhat truth-státusszá. |

## ALIZ-D42-04

**A confidence és jelöltek különbsége alapján unresolved vagy clarification is helyes kimenet.**

Forrás: [D42 P0055-P0063](source-text/D42.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs kalibrált WSD-threshold és tisztázási döntés. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/UncertaintyRepair/repair.py |
| Elfogadási feltétel | Közel azonos score esetén nincs önkényes győztes; a kérdés a megkülönböztető jellemzőre irányuljon. |

## ALIZ-D42-05

**Entity-resolution, új/ismeretlen sense, képletes használat és MWE külön hibahatár legyen.**

Forrás: [D42 P0064-P0082](source-text/D42.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs elkülönített nyelvi jelöltcsatorna. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | Tulajdonnév ne legyen szójelentés, idiomát ne oldjon fel szó szerinti összegként. |

## ALIZ-D42-06

**Domain-, user-, project- és dialogue-context, valamint magyar morfológia segítse a sense-választást.**

Forrás: [D42 P0083-P0101](source-text/D42.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/user_vocabulary.py](<../../ALL-is-One/Core/user_vocabulary.py>) |
| Kódmegfigyelés | UserVocabularyService csak explicit alkalmazásaliasokat tanít NFKC/casefold alapon, ütköző átkötést elutasít. Nem általános sense/reference/pragmatikai tanulás. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | App-alias nem sense/domain lexikon és nem scoped association. |
| Célmodul | ALL-is-One/Language/Semantics/Context/context_assembler.py; ALL-is-One/Language/Semantics/Context/sense_resolver.py |
| Elfogadási feltétel | A repo projektjelentése ne módosítsa globális lexikai értelmezését, toldalékolt alakból is feloldható legyen. |

## ALIZ-D42-07

**A WSD benchmark és referencia licencét, verzióját, allowed_use-ját külön auditáljuk.**

Forrás: [D42 P0102-P0119](source-text/D42.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs erőforrásszintű nyelvi governance. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py; ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Ismeretlen licencű benchmark ne kerüljön terjesztett golden-csomagba. |

## ALIZ-D42-08

**SenseResolution őrizze választott és alternatív sense-eket, contextet, bizonyítékot, confidence-t; korrekció ne írjon kanonikus adatot.**

Forrás: [D42 P0120-P0131](source-text/D42.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService.propose/review explicit evidenciát, reflexiót és eredetet kér; AI-only jelöltet független ellenőrzés nélkül nem fogad el. Review nem ír rekordot. LearningDomain csak nem kanonikus borítékot ad. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs SenseResolution és CorrectionExample út. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | User-javítás először scoped correction, külön review nélkül nincs globális sense-módosítás. |

## ALIZ-D42-09

**WSD-tesztek mérjék ambiguity/unknown/clarification és sense-pontosságot külön.**

Forrás: [D42 P0132-P0145](source-text/D42.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs WSD suite vagy képességprofil. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Normál, domain, MWE, ismeretlen és többértelmű kategória külön eredménysort kapjon. |

## ALIZ-D42-10

**A komponensek a Language System részei, a Core csak strukturált jelentést kapjon és a sense nem execution authority.**

Forrás: [D42 P0146-P0181](source-text/D42.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Passzív Language burkolat létezik, szemantikai pipeline nincs. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | WSD input soha ne hívjon executiont, Core API módosítás nélkül lehessen resolvert cserélni. |

## ALIZ-D43-01

**Az értelmezés tartalmazzon homonímia, poliszémia és domain-eltérés kezelését kanonikus felülírás nélkül.**

Forrás: [D43 P0003-P0027](source-text/D43.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs futó contextual semantics. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py |
| Elfogadási feltétel | Kar több jelentése contextfüggő legyen és az inventory mindegyiket őrizze. |

## ALIZ-D43-02

**A kontextus bizonyítékai támogató és ellentmondó információként legyenek auditálva.**

Forrás: [D43 P0028-P0040](source-text/D43.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs context evidence és conflict aggregation. |
| Célmodul | ALL-is-One/Language/Semantics/Context/context_assembler.py |
| Elfogadási feltétel | Két ellentmondó domain-jelzés jelenjen meg az eredményben, ne vesszen el átlagolt score-ban. |

## ALIZ-D43-03

**A strukturált, gloss-, embedding- és LLM-alapú jelöltek hibrid összevetése szükséges.**

Forrás: [D43 P0041-P0062](source-text/D43.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs resolver backendek közti normalizált összevetés. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Embeddingközelség önmagában ne zárja le a sense-választást; backend hiány kezelhető legyen. |

## ALIZ-D43-04

**Confidence, clarification, entity és unknown sense külön státusszal kezelendő.**

Forrás: [D43 P0063-P0082](source-text/D43.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs többosztályú nyelvi bizonytalanság. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/UncertaintyRepair/repair.py |
| Elfogadási feltétel | Ismeretlen sense és több ismert jelölt ne ugyanazt az állapotot adja; mindkettőnél maradjon eredeti input. |

## ALIZ-D43-05

**Sense-granularitás, domain/dialogue és személyes használat legyen verziózott és scope-olt.**

Forrás: [D43 P0083-P0108](source-text/D43.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/user_vocabulary.py](<../../ALL-is-One/Core/user_vocabulary.py>) |
| Kódmegfigyelés | UserVocabularyService csak explicit alkalmazásaliasokat tanít NFKC/casefold alapon, ütköző átkötést elutasít. Nem általános sense/reference/pragmatikai tanulás. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs sense granularity vagy scoped runtime usage. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | Személyes szóhasználat másik usernél ne öröklődjön és globális definíciót ne írjon át. |

## ALIZ-D43-06

**MWE, metafora, idiomák és kontextuális értelmezés határa különüljön el szintaxistól, referenciától és intenttől.**

Forrás: [D43 P0109-P0132](source-text/D43.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A jelentéstípusokat nem állítja elő semmi. |
| Célmodul | ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Az idiomatikus jelentés megtalálása ne jelentse automatikusan kérés felismerését. |

## ALIZ-D43-07

**Runtime sense, canonical sense, learned extension, correction, conflict és verzió külön életciklust kapjon.**

Forrás: [D43 P0133-P0163](source-text/D43.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService.propose/review explicit evidenciát, reflexiót és eredetet kér; AI-only jelöltet független ellenőrzés nélkül nem fogad el. Review nem ír rekordot. LearningDomain csak nem kanonikus borítékot ad. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A generic learning review nem kezeli ezeket a nyelvi rekordokat. |
| Célmodul | ALL-is-One/Language/Learning/verified_intake.py; ALL-is-One/Language/Semantics/Context/sense_resolver.py |
| Elfogadási feltétel | Korrekcióból csak reviewerrel, scope-pal és verzióval lehessen új kiterjesztés; múltbeli elemzés megőrizhető legyen. |

## ALIZ-D43-08

**A magyar morfológia és külső WordNet/WSD erőforrások csak megfelelő provenance/licencszerepben használhatók.**

Forrás: [D43 P0164-P0190](source-text/D43.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs magyar kontextuális tudáscsomag és licencmátrix. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py; ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Minden sense-példa visszavezethető legyen nyelvi forrásra és allowed_use-ra. |

## ALIZ-D43-09

**A tudáscsomag canonical/example/minimal-pair/metaadat sémái és pozitív-negatív példái legyenek teljesek.**

Forrás: [D43 P0191-P0233](source-text/D43.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs contextual semantics package. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Kar, domainváltás, idiom és unknown esethez ellenőrzött expected/forbidden output tartozzon. |

## ALIZ-D43-10

**Az unresolved és clarification megfelelő eredményként mérendő; ne csak top-1 pontosság legyen.**

Forrás: [D43 P0234-P0259](source-text/D43.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs értékelőharness és metrikabontás. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Ambiguous oracle esetén a forced sense hibás, megfelelő unresolved sikeres legyen. |

## ALIZ-D43-11

**Tudományos forrás és implementációs döntés provenance-e különüljön el; nincs külön Language Agent és Core nyelvi szaklogika.**

Forrás: [D43 P0260-P0286](source-text/D43.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A Language domain csak életciklusburkolat; régi intent logika Core alatt maradt. |
| Célmodul | ALL-is-One/Language/Contracts/structured_meaning.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Forrásfrissítés érintett tudásrekordjai kimutathatók legyenek; szemantikai szolgáltatás saját Language alatt működjön. |

## ALIZ-D44-01

**Mention, discourse entity és coreference cluster külön rekordokat kapjon span-, típus- és provenance-mezőkkel.**

Forrás: [D44 P0015-P0031](source-text/D44.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs említés- vagy diskurzusentitás-regiszter. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | Péter és ő két mentionként ugyanarra az entityre köthető, külön span megőrzésével. |

## ALIZ-D44-02

**Anafora, katafora és magyar zéró alany feloldására külön jelöltek szükségesek.**

Forrás: [D44 P0032-P0044](source-text/D44.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs szövegközi referenciakezelés. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | A mondatban elhagyott alany candidate maradjon bizonytalan kontextusban. |

## ALIZ-D44-03

**Korpuszok alkalmasságát és licencét verzióhoz kötötten ellenőrizni kell.**

Forrás: [D44 P0045-P0057](source-text/D44.txt), [D45 P0150-P0219](source-text/D45.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs referencia-korpusz regiszter. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | VERIFY erőforrás ne kerülhessen automatikusan redisztribúcióba. |
| Elsőbbség / eltérés | D44 KorKor státusza VERIFY, D45 CC BY/GREEN állítást ad; mindkét dokumentum dátum nélküli, sorrend nem igazolható. |

## ALIZ-D44-04

**Névmás-, egyeztetés-, szintaktikai, relatív és névszói referencia külön evidence-csatornát használjon.**

Forrás: [D44 P0058-P0078](source-text/D44.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_resolution.py](<../../ALL-is-One/Core/intent_resolution.py>) |
| Kódmegfigyelés | IntentResolutionService.resolve már megadott CanonicalIntentet old fel felfedezett fájl/app jelöltekre; nulla/egy/több találatot különít el. Nem névmás- vagy diskurzusreferencia-feloldó. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_resolution.py](<../../ALL-is-One/test_intent_resolution.py>) |
| Konkrét hiány | A fájl/app resolver nem nyelvtani antecedenskereső. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | Ő, aki és az igazgató eseteit a nyelvtani korlát szűrje, ne pusztán legutóbbi név. |

## ALIZ-D44-05

**Bridging, halmaz/split antecedens, esemény és propozíciós referencia is reprezentálható legyen.**

Forrás: [D44 P0079-P0094](source-text/D44.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nem-entitás antecedensmodell. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | Az autó–a kereke bridging ne coreference legyen; ez eseményre is hivatkozhasson. |

## ALIZ-D44-06

**Deiktikus feloldás térhez, időzónához, beszélőhöz és idézetközépponthoz legyen kötve.**

Forrás: [D44 P0095-P0113](source-text/D44.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs DeicticCenter vagy relatív idő feloldás. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Language/Semantics/Context/context_assembler.py |
| Elfogadási feltétel | Holnap éjfél körül ismert timezone mellett helyes dátum; ismeretlen időnél nincs kitalált dátum. |

## ALIZ-D44-07

**Környezeti/UI, personal és project entitások csak scope-olt minimális candidate interface-en jussanak a resolverbe.**

Forrás: [D44 P0114-P0130](source-text/D44.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_resolution.py](<../../ALL-is-One/Core/intent_resolution.py>) |
| Kódmegfigyelés | IntentResolutionService.resolve már megadott CanonicalIntentet old fel felfedezett fájl/app jelöltekre; nulla/egy/több találatot különít el. Nem névmás- vagy diskurzusreferencia-feloldó. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_resolution.py](<../../ALL-is-One/test_intent_resolution.py>) |
| Konkrét hiány | Van felfedezett fájl/app jelölt, nincs általános scoped entitásinterface. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Language/Semantics/Context/context_assembler.py |
| Elfogadási feltétel | Két user azonos nevű dokumentumai közt nincs adatszivárgás; a resolver csak engedélyezett jelöltet lát. |

## ALIZ-D44-08

**ReferenceResolution őrizze jelölteket, evidence-t, score-t, állapotot, source-t; backendek cserélhetők legyenek.**

Forrás: [D44 P0131-P0163](source-text/D44.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_resolution.py](<../../ALL-is-One/Core/intent_resolution.py>) |
| Kódmegfigyelés | IntentResolutionService.resolve már megadott CanonicalIntentet old fel felfedezett fájl/app jelöltekre; nulla/egy/több találatot különít el. Nem névmás- vagy diskurzusreferencia-feloldó. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_resolution.py](<../../ALL-is-One/test_intent_resolution.py>) |
| Konkrét hiány | Hiányzik a nyelvi ReferenceResolution szerződés és scorer-fúzió. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | Kétértelmű Péter/János említés mindkét jelöltet auditálja, nem lesz automatikus resolve. |

## ALIZ-D44-09

**Reference-confidence és action-readiness különüljön el; tisztázás ne adjon végrehajtási engedélyt.**

Forrás: [D44 P0164-P0177](source-text/D44.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_resolution.py](<../../ALL-is-One/Core/intent_resolution.py>) |
| Kódmegfigyelés | IntentResolutionService.resolve már megadott CanonicalIntentet old fel felfedezett fájl/app jelöltekre; nulla/egy/több találatot különít el. Nem névmás- vagy diskurzusreferencia-feloldó. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_resolution.py](<../../ALL-is-One/test_intent_resolution.py>) |
| Konkrét hiány | A lokális resolver nem ad authorityt, de nincs nyelvi tisztázás/approval külön állapotlánc. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Language/UncertaintyRepair/repair.py |
| Elfogadási feltétel | A fájlnév tisztázására adott igen ne legyen törlési jóváhagyás. |

## ALIZ-D44-10

**Runtime/reference association, learned scope, lifetime, entity merge/split külön review-t kapjon.**

Forrás: [D44 P0178-P0198](source-text/D44.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/user_vocabulary.py](<../../ALL-is-One/Core/user_vocabulary.py>) |
| Kódmegfigyelés | UserVocabularyService csak explicit alkalmazásaliasokat tanít NFKC/casefold alapon, ütköző átkötést elutasít. Nem általános sense/reference/pragmatikai tanulás. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Csak app-alias művelet létezik; nincs entity identity lifecycle. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | Két külön személy ne olvadjon össze puszta névazonosság miatt; project association lejárható és visszavonható legyen. |

## ALIZ-D44-11

**A referencia benchmark, mock context és metrikák a korpusz licencével együtt legyenek verziózva.**

Forrás: [D44 P0199-P0218](source-text/D44.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs referencia tesztkorpusz. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Pronoun/zero/bridging/deixis/ambiguous külön kategória és hibaarány szerepeljen. |

## ALIZ-D44-12

**Mention→candidate→evidence→resolver→clarification→Core lánc maradjon Language felelősség.**

Forrás: [D44 P0219-P0249](source-text/D44.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A LanguageDomain sem mentiont sem referenciát nem állít elő. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Teljes referencialánc trace-elhető legyen, direct execution hívás nélkül. |

## ALIZ-D45-01

**A magyar mention és névmási, mutató, vonatkozó, zéró referenciák tudástára tudományos fogalmakkal készüljön.**

Forrás: [D45 P0010-P0042](source-text/D45.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs magyar referencia knowledge package. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Mindegyik kategóriához definíció, pozitív példa, hibás példa és provenance tartozzon. |

## ALIZ-D45-02

**Coreference, bridging, split antecedens és eseményviszony külön típusú reláció legyen.**

Forrás: [D45 P0043-P0066](source-text/D45.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ilyen séma vagy relációkészlet. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | Az autó és kereke ne kapjon SAME_ENTITY kapcsolatot; két személyhez kötött ők halmazt képezzen. |

## ALIZ-D45-03

**Idő-, tér- és idézetdeixis explicit context centerhez kötődjön.**

Forrás: [D45 P0067-P0085](source-text/D45.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs DeicticCenter rekord és resolver. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Language/Semantics/Context/context_assembler.py |
| Elfogadási feltétel | Idézett én ne automatikusan az aktuális user legyen, holnap ismert időzónával oldódjon. |

## ALIZ-D45-04

**Személyes/project/környezeti referenseket bounded interface szolgáltasson.**

Forrás: [D45 P0086-P0100](source-text/D45.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_resolution.py](<../../ALL-is-One/Core/intent_resolution.py>) |
| Kódmegfigyelés | IntentResolutionService.resolve már megadott CanonicalIntentet old fel felfedezett fájl/app jelöltekre; nulla/egy/több találatot különít el. Nem névmás- vagy diskurzusreferencia-feloldó. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_resolution.py](<../../ALL-is-One/test_intent_resolution.py>) |
| Konkrét hiány | Lokális fájl/app lookup létezik, nyelvi context interface nincs. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Language/Semantics/Context/context_assembler.py |
| Elfogadási feltétel | A tegnapi fájl csak scope-ban látható tételekből kapjon jelölteket. |

## ALIZ-D45-05

**Confidence és clarification külön kezelendő a scoped learned associationtől és canonical protectiontől.**

Forrás: [D45 P0101-P0119](source-text/D45.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/user_vocabulary.py](<../../ALL-is-One/Core/user_vocabulary.py>) |
| Kódmegfigyelés | UserVocabularyService csak explicit alkalmazásaliasokat tanít NFKC/casefold alapon, ütköző átkötést elutasít. Nem általános sense/reference/pragmatikai tanulás. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs referencia-specifikus confidence és tanulási életciklus. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | Ambiguous referensre rákérdezés; user-local aliasból nem lesz globális tudás. |

## ALIZ-D45-06

**Registry és runtime sémák, magyar referenciális lexikon és scope-mezők szükségesek.**

Forrás: [D45 P0120-P0129](source-text/D45.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak lexical/sense hivatkozások léteznek, referencia registry nem. |
| Célmodul | ALL-is-One/Language/Semantics/Reference/reference_resolver.py; ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Hiányzó language/scope/provenance mező ne menjen át referencia-csomag validáción. |

## ALIZ-D45-07

**Példa-, minimal-pair-, teszt- és adatcsomag együttesen adja a referencia kompetenciát.**

Forrás: [D45 P0130-P0146](source-text/D45.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs reference example package. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Egyértelmű/ambiguous/missing antecedens mind kapjon pozitív és tiltott állapot-oracle-t. |

## ALIZ-D45-08

**Minden állítás és származtatott példa teljes provenance láncot őrizzen.**

Forrás: [D45 P0147-P0149](source-text/D45.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi adattranszformációs lineage. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Külső korpuszpélda átalakítása után az eredeti forrás/verzió visszakereshető legyen. |

## ALIZ-D45-09

**Külön kezelendő könyvtár, modell, korpusz, treebank és tanulmány licence, terjesztés és tréning.**

Forrás: [D45 P0150-P0219](source-text/D45.txt), [D44 P0045-P0057](source-text/D44.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ilyen resource-usage mátrix. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Azonos könyvtár eltérő modelljei külön license rekordot kapjanak, VERIFY blokkolja a terjesztést. |
| Elsőbbség / eltérés | D44/D45 KorKor licencbesorolás eltér; dátum nélküli állításokat e feladat nem igazolta jogilag, nincs automatikus felülírás. |

## ALIZ-D45-10

**Tudományos forrás→saját követelmény derivációs mátrix és kompetenciahatár szükséges.**

Forrás: [D45 P0220-P0264](source-text/D45.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs géppel követhető derivációs csomag. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py; ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Minden referencia szabályhoz megkülönböztethető legyen a forrásállítás és saját engineering-döntés. |

## ALIZ-D46-01

**Nyelvtani forma, kommunikációs funkció, task intent, ActionProposal és Execution külön rétegek legyenek.**

Forrás: [D46 P0005-P0023](source-text/D46.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | Három lokális művelet single-label fordítása van, nincs kommunikációs funkciómodell. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Be tudod zárni kérdő formaként és lehetséges kérésként is tárolható legyen, végrehajtás nélkül. |

## ALIZ-D46-02

**Multidimenzionális, multilabel, direkt és indirekt közlésfelismeréshez saját registry és resolver kell.**

Forrás: [D46 P0024-P0042](source-text/D46.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | Nincs több aktusos IntentResolution. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py |
| Elfogadási feltétel | Egy turn kérdés+kérés+háttérállítás elemei külön kimenetet és confidence-t kapjanak. |

## ALIZ-D46-03

**Az LLM intent-candidate legyen; confidence dimenziónként különüljön el, ne lehessen közvetlen actiont indítani.**

Forrás: [D46 P0043-P0056](source-text/D46.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | A szűk JSON parse validál, de nincs nyelvi intent schema/fúzió. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py |
| Elfogadási feltétel | Hibás/extra mezős candidate elutasítandó; magas score sem ad approved státuszt. |

## ALIZ-D46-04

**Assertion nem truth; kérdés, directive, offer, commissive és unknown funkciók különüljenek el.**

Forrás: [D46 P0057-P0076](source-text/D46.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs beszédaktus-felismerő vagy user-reported claim út. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Language/Semantics/Inference/inference_engine.py |
| Elfogadási feltétel | Esik közlés reported maradjon; megígérem nem válhat completed taskká. |

## ALIZ-D46-05

**TaskIntentRegistry capability mappinggel és szükséges argumentumokkal működjön.**

Forrás: [D46 P0077-P0085](source-text/D46.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | A három lokális intenten túl nincs általános task taxonomy/slot schema. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py |
| Elfogadási feltétel | Hiányzó címzett vagy cél miatt action nem lehet ready; capability nélküli intent jelezze unsupported státuszát. |

## ALIZ-D46-06

**Datasetek teacher/benchmark/intent szerepe és implementációs komponensek legyenek elkülönítve.**

Forrás: [D46 P0086-P0099](source-text/D46.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs intent resource-csomag. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py; ALL-is-One/Language/Semantics/Intent/intent_resolver.py |
| Elfogadási feltétel | Ugyanazon dataset annotációja ne legyen execution-authority vagy teljes kommunikációs ontológia. |

## ALIZ-D46-07

**A resolver és validáció saját Language System legyen, ne külön agent; Core vékony és authority marad.**

Forrás: [D46 P0100-P0119](source-text/D46.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nyelvi kód jelentős része Core alatt, Language csak burkolat. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Resolvercsere ne változtassa a Core jóváhagyási felületét; nem létezhet Language→Execution közvetlen út. |

## ALIZ-D46-08

**ISO, DialogBank, CLINC és egyéb adatforrások tényleges licencének/archive-jának követése kötelező.**

Forrás: [D46 P0120-P0175](source-text/D46.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs erőforrásonkénti licenc és artifact-azonosítás. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Restricted ISO szöveg ne legyen terjesztett canonical corpus; CLINC release-hez archivált licenc tartozzon. |

## ALIZ-D46-09

**Minden kommunikációs funkció forrás→követelmény derivációja és bizonyítási határa rögzítendő.**

Forrás: [D46 P0176-P0227](source-text/D46.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs intent derivációs mátrix. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py; ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Egy saját registry label ne kapjon alaptalan ISO-megfelelőség állítást. |

## ALIZ-D47-01

**A proposition/function/ActionProposal/Execution szintek és assertion truth-státusza külön legyen.**

Forrás: [D47 P0010-P0046](source-text/D47.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | Csak lokális task label létezik, propositional communicative schema nincs. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Töröld a fájlt felismerése önmagában nem nyit végrehajtási kaput. |

## ALIZ-D47-02

**Reported, contextual, verified és canonical információ külön státusz; ellenőrzés kockázatfüggő.**

Forrás: [D47 P0047-P0067](source-text/D47.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>) |
| Kódmegfigyelés | ResponseCompositionService.compose előre címkézett CognitionStatement egy skalármezőjét magyar/angol fix sablonba teszi, megőrzi truth_status kategóriáját. Nem szabad szöveg visszaelemzése. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>) |
| Konkrét hiány | ResponseComposition megőrzi a már címkézett truth-státuszt, természetes állítást nem minősít. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Language/Semantics/Inference/inference_engine.py |
| Elfogadási feltétel | User esik állítás ne legyen ellenőrzött tény vagy automatikus Knowledge-write. |

## ALIZ-D47-03

**Directive/commissive/expressive/declarative/question és direkt/indirekt/multi-act közlések külön felismerendők.**

Forrás: [D47 P0068-P0100](source-text/D47.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs kommunikációs aktusosztályozás. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py |
| Elfogadási feltétel | Köszönöm, megnyitnád? két funkciót adjon; kérdésforma ne kényszerítse egyszerű QUESTION-re. |

## ALIZ-D47-04

**Unknown/OOS státusz, task registry, capability és arguments, külön confidence szükséges.**

Forrás: [D47 P0101-P0124](source-text/D47.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | UNKNOWN támogatott szűk három-intent parserben; általános OOS nincs. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py |
| Elfogadási feltétel | Ismeretlen kérés maradjon unsupported/unknown, hiányzó argumentum tisztázást váltson ki. |

## ALIZ-D47-05

**Indirekt kérés, offer, confirmation és több résztvevő esetén tisztázás különüljön el approvaltól és ígérettől.**

Forrás: [D47 P0125-P0153](source-text/D47.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes interaction-act állapotmodell. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Language/Dialogue/state.py; ALL-is-One/Language/UncertaintyRepair/repair.py |
| Elfogadási feltétel | Igen a referenciakérdésre ne hagyjon jóvá küldést, offer ne jelentsen már elvégzett műveletet. |

## ALIZ-D47-06

**Kontextusfüggő intent, learned intent/conflict és verzió saját Language szolgáltatásban, Core-határ alatt működjön.**

Forrás: [D47 P0154-P0184](source-text/D47.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/user_vocabulary.py](<../../ALL-is-One/Core/user_vocabulary.py>) |
| Kódmegfigyelés | UserVocabularyService csak explicit alkalmazásaliasokat tanít NFKC/casefold alapon, ütköző átkötést elutasít. Nem általános sense/reference/pragmatikai tanulás. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | App-aliasok léteznek, kommunikációs intent tanulás nem. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | Személyes indirekt minta ne legyen globális szabály; új verzió regressziója kimutatható legyen. |

## ALIZ-D47-07

**Kommunikációs és task intent registry, indirekt minták, canonical és learned package külön épüljön.**

Forrás: [D47 P0185-P0234](source-text/D47.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes csomag és taxonomy. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Minden labelhez definíció, argumentumok, példák és tilalmazott összemosások tartozzanak. |

## ALIZ-D47-08

**IntentExample séma tartalmazzon kontextust, formát, funkciót, taskot, confidence-t és expected/forbidden kimenetet.**

Forrás: [D47 P0235-P0283](source-text/D47.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs intent példakorpusz. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Pozitív, negatív és minimal-pair készletben külön mérhető legyen form/funkció és action-határ. |

## ALIZ-D47-09

**Dataset/korpusz/tudományos forrás licencét és szerepét külön kell kezelni.**

Forrás: [D47 P0284-P0338](source-text/D47.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs intent licensing csomag. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Teacher-adatból review és allowed_use nélkül nem keletkezhet distributable golden. |

## ALIZ-D47-10

**IntentResolution és ReportedContextualClaim teljes runtime séma szükséges.**

Forrás: [D47 P0339-P0373](source-text/D47.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | A parse intent+target_name nem hordoz reported claim/proposition/act állapotot. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Sémaellenőrzés követelje claim eredetét, truth-státuszát és scope-ját; candidate ne legyen verified. |

## ALIZ-D47-11

**A könyvtári csomag és provenance különítse el Common, HU, runtime és példatár rétegeit.**

Forrás: [D47 P0374-P0416](source-text/D47.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs intent domain könyvtár/csomag. |
| Célmodul | ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | A nyelvfüggetlen aktusdefiníció új nyelv hozzáadásakor újrahasználható legyen. |

## ALIZ-D47-12

**Mérjük act/task/OOS/argument/indirect/clarification és veszélyes téves action arányokat külön.**

Forrás: [D47 P0417-P0470](source-text/D47.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | Jelenlegi intent tesztek csak szűk JSON és target lookup viselkedést fednek. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Minden P0 approval/execute keveredés blokkoló legyen, pontossági átlagnak ne rejtőzhessen el. |

## ALIZ-D48-01

**Explicit, implicit és verified tartalom külön mező és státusz legyen.**

Forrás: [D48 P0005-P0018](source-text/D48.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs explicit/implicit nyelvi szemantikai séma. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | A közölt állítás és a belőle sejtett kérés ne ugyanazon truth-értéket kapja. |

## ALIZ-D48-02

**Presupposition trigger és projekció kezelje a tagadás/kérdés/feltétel környezetét.**

Forrás: [D48 P0019-P0032](source-text/D48.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs presupposition-detektor vagy scope-projekció. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py |
| Elfogadási feltétel | Megint késett előfeltevése candidate maradjon kérdésben és tagadás alatt is oracle szerint. |

## ALIZ-D48-03

**Skaláris és kontextuális implikatúra visszavonható legyen, ne keveredjen rendszerkövetkeztetéssel.**

Forrás: [D48 P0033-P0047](source-text/D48.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs implicature lifecycle. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py |
| Elfogadási feltétel | Néhányan, sőt mindannyian után a not-all implikatúra CANCELLED legyen. |

## ALIZ-D48-04

**Entailment, contradiction, MeaningStatus és InferenceRecord indoklással, commitmenttel és defeasible státusszal működjön.**

Forrás: [D48 P0048-P0071](source-text/D48.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi NLI vagy inference rekord. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py |
| Elfogadási feltétel | Következmény, ellentmondás és semleges viszony különüljön el; bizonyíték és visszavonás auditálható legyen. |

## ALIZ-D48-05

**Common ground és user-report nem canonical truth; embedding és neurális output csak evidence, több confidence szükséges.**

Forrás: [D48 P0072-P0098](source-text/D48.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A neurális réteg tiltott, nyelvi CommonGround nincs. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Language/Dialogue/state.py |
| Elfogadási feltétel | Magas similarity se emeljen állítást truth-szintre; user-report forráscímkéje megmaradjon. |

## ALIZ-D48-06

**Az inference auditálható Language művelet, nem Core authority és nem közvetlen végrehajtás.**

Forrás: [D48 P0099-P0105](source-text/D48.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Passzív StructuredMeaning tiltja az actionable állítást; inference nincs. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Implied requestből ne lehessen közvetlen approved művelet. |

## ALIZ-D48-07

**Pragmatikai/NLI források használati és terjesztési státuszát forrásonként kell rögzíteni.**

Forrás: [D48 P0106-P0179](source-text/D48.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs inference resource governance. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Restricted benchmark részlet ne kerüljön saját terjesztett tréningadatba. |

## ALIZ-D48-08

**A presupposition/implicature/NLI fogalmak tudományos és engineering eredete külön derivációs mátrix legyen.**

Forrás: [D48 P0180-P0224](source-text/D48.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs inference derivációs nyilvántartás. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Minden szabályhozzárendelésből visszakereshető legyen a forrás és saját döntés indoka. |

## ALIZ-D48-09

**A pipeline runtime sémái őrizzék explicit, inferred, commitment, status, context és evidence adatokat.**

Forrás: [D48 P0225-P0268](source-text/D48.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs komponenslánc és serializálható InferenceRecord. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Explicit és inferred tartalom körüljárás után is elkülöníthető; source-span nem veszhet el. |

## ALIZ-D49-01

**Explicit jelentés és presupposition-trigger/projekció tudás külön csomagként készüljön.**

Forrás: [D49 P0010-P0029](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs trigger- és scope-kezelő. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Megint, abbahagyta és kérdés/tagadás minimal pairek ellenőrzött státuszokat adjanak. |

## ALIZ-D49-02

**Skaláris implikatúra cancellable állapotgépet kapjon.**

Forrás: [D49 P0030-P0048](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ACTIVE/CANCELLED inference lifecycle. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py |
| Elfogadási feltétel | Néhány, sőt mind után a korábbi implikatúra ne maradjon igazságként aktív. |

## ALIZ-D49-03

**Kontextuális következtetés, rendszerinferencia, feltevés, entailment és contradiction külön típus legyen.**

Forrás: [D49 P0049-P0070](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi következtetési taxonómia. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py |
| Elfogadási feltétel | Közös inputból külön típussal és evidenciával szülessenek jelöltek, ellentmondás ne tűnjön el. |

## ALIZ-D49-04

**Speaker commitment, kérdés, tagadás, modalitás és hypothetical scope csökkentheti az elköteleződést.**

Forrás: [D49 P0071-P0090](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs beszélői elköteleződés vagy modal scope. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Talán esik ne váljon esik factté; kérdés tartalma ne számítson közlésnek. |

## ALIZ-D49-05

**CommonGround, ReportedClaim, MeaningStatus és InferenceRecord különítsék el a tartalmat, funkciót és bizonyítottságot.**

Forrás: [D49 P0091-P0118](source-text/D49.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>) |
| Kódmegfigyelés | ResponseCompositionService.compose előre címkézett CognitionStatement egy skalármezőjét magyar/angol fix sablonba teszi, megőrzi truth_status kategóriáját. Nem szabad szöveg visszaelemzése. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>) |
| Konkrét hiány | ResponseComposition csak bemeneten kapott truth-címkét tart, nem nyelvi inferencia. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Language/Dialogue/state.py |
| Elfogadási feltétel | User-reported gép a szerelőnél közlés ne legyen canonical, az evidence-szál megmaradjon. |

## ALIZ-D49-06

**Neural/background candidate ne módosítson canonical truthot és ne indítson actiont.**

Forrás: [D49 P0119-P0132](source-text/D49.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Neural disabled, de aktív inference integration hiányzik. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Bekapcsolt fake neural ellentmondó jelöltje rejected/conflict legyen, semmilyen write/execute nélkül. |

## ALIZ-D49-07

**Teacher, benchmark, referencia és licencszerepek explicit kezelendők.**

Forrás: [D49 P0133-P0169](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs pragmatikai adatforrás registry. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Forrásengedély hiányában nincs terjesztés/tréningbe emelés. |

## ALIZ-D49-08

**Common és magyar inference package canonical, példatár, runtime és tests rétegekkel épüljön.**

Forrás: [D49 P0170-P0206](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ilyen knowledge csomag. |
| Célmodul | ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Magyar trigger új nyelvi tudástól független Common inference típusra képezhető legyen. |

## ALIZ-D49-09

**InferenceExample pozitív/negatív/minimal-pair és user-report regressziós példákkal készüljön.**

Forrás: [D49 P0207-P0249](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi inference corpus. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Minden példa forbidden truth/action kimenetet is tartalmazzon. |

## ALIZ-D49-10

**Learned pragmatic association user/project scope-olt és reviewzott legyen.**

Forrás: [D49 P0250-P0264](source-text/D49.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/user_vocabulary.py](<../../ALL-is-One/Core/user_vocabulary.py>) |
| Kódmegfigyelés | UserVocabularyService csak explicit alkalmazásaliasokat tanít NFKC/casefold alapon, ütköző átkötést elutasít. Nem általános sense/reference/pragmatikai tanulás. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | App-alias van, pragmatikai tanulás nincs. |
| Célmodul | ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | Egy user indirekt kérése más usernél ne váljon alapértelmezett funkcióvá. |

## ALIZ-D49-11

**Forrás→saját adat transzformáció és derivációs provenance végig megőrzendő.**

Forrás: [D49 P0265-P0338](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs inference lineage. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Módosított forrás mellett érintett példák revalidation-listája előállítható legyen. |

## ALIZ-D49-12

**Külön mérjük explicit/inferred/commitment/cancellation és false_fact_promotion hibákat nehézségi szinteken.**

Forrás: [D49 P0339-P0384](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs inference benchmark/harness. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Egy súlyos reported→verified hiba önálló blokkoló eredményként látszódjon, átlag ne fedje el. |

## ALIZ-D49-13

**Csak tudás-, séma-, teszt-, provenance- és komponenscsomag együtt teljesíti az inference lezárását.**

Forrás: [D49 P0385-P0412](source-text/D49.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs összekapcsolt Language inference package. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Semantics/Inference/inference_engine.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Package audit minden követelményhez kódot, példát, oracle-t és ismert korlátot rendeljen. |

## ALIZ-D50-01

**Background cognition módok, pattern discovery, hypothesis és conflict feldolgozás csak felülvizsgálható jelölteket adjon.**

Forrás: [D50 P0005-P0036](source-text/D50.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs háttérnyelvi hipotézis-kereső és ütemezett mód. |
| Célmodul | ALL-is-One/Cognition/Background/hypothesis_review.py |
| Elfogadási feltétel | Ismétlődő minta CandidateInsightot adjon, ne automatikus tudás- vagy kódmódosítást. |

## ALIZ-D50-02

**CandidateInsight tartalmazzon hipotézist, forrást, scope-ot, confidence-t, evidenciát és episztemikus státuszt.**

Forrás: [D50 P0037-P0056](source-text/D50.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService.propose/review explicit evidenciát, reflexiót és eredetet kér; AI-only jelöltet független ellenőrzés nélkül nem fogad el. Review nem ír rekordot. LearningDomain csak nem kanonikus borítékot ad. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | LearningCandidateEnvelope egyszerű subject/predicate/value, nincs Insight séma. |
| Célmodul | ALL-is-One/Cognition/Background/hypothesis_review.py |
| Elfogadási feltétel | Hiányzó provenance vagy hypothesis státusz miatt insight elutasítandó. |

## ALIZ-D50-03

**Függőségi hipotéziseket determinisztikus és neurális ellenőrzés/review út vizsgáljon, kódot ne módosítsanak.**

Forrás: [D50 P0057-P0069](source-text/D50.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs hipotézis-validációs pipeline. |
| Célmodul | ALL-is-One/Cognition/Background/hypothesis_review.py; ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Téves dependency candidate rejected állapotot kapjon; repo tartalma változatlan maradjon. |

## ALIZ-D50-04

**Háttérfeldolgozás CPU/GPU/idő/memória/scope/power/thermal/idle/priority budget alatt fusson.**

Forrás: [D50 P0070-P0081](source-text/D50.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs BackgroundCognitionBudget és preemption. |
| Célmodul | ALL-is-One/Cognition/Background/hypothesis_review.py |
| Elfogadási feltétel | Budget elfogyásakor munka leálljon; foreground kérés elsőbbséget kapjon, no partial canonical write. |

## ALIZ-D50-05

**Background insight nem indíthat executiont, nem növelhet jogosultságot és nem kanonizálhat review nélkül.**

Forrás: [D50 P0082-P0100](source-text/D50.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService.propose/review explicit evidenciát, reflexiót és eredetet kér; AI-only jelöltet független ellenőrzés nélkül nem fogad el. Review nem ír rekordot. LearningDomain csak nem kanonikus borítékot ad. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Általános learning review korlátoz, background csatorna nincs. |
| Célmodul | ALL-is-One/Cognition/Background/hypothesis_review.py; ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | Egy candidate insightból direct execute/canonical write kísérlete blokkolt és auditált legyen. |

## ALIZ-D50-06

**NeuralMemory és core-visible view őrizze verziózott hypothesis és reported státuszát.**

Forrás: [D50 P0101-P0117](source-text/D50.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs neural memory/view implementáció. |
| Célmodul | ALL-is-One/Language/Neural/Memory/records.py; ALL-is-One/Cognition/Background/hypothesis_review.py |
| Elfogadási feltétel | USER_REPORTED pattern ismétlődéssel se váljon verified truth-tá; forrás/korrekciók exportálhatók legyenek. |

## ALIZ-D50-07

**Background domain, integration és output collector explicit interfésszel kapcsolódjon Language/Memory/Learning rendszerhez.**

Forrás: [D50 P0118-P0149](source-text/D50.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs aktív Background domain vagy eredményút. |
| Célmodul | ALL-is-One/Cognition/Background/hypothesis_review.py; ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | Fake collector insightja csak review queue-ba jut; Core authority nem kerül ki a kapun. |

## ALIZ-D50-08

**K1–K3, neural memory, budget, canonical-protection és disable tesztek kötelezőek; végleges helyük 01.Z-ben egyeztetendő.**

Forrás: [D50 P0150-P0162](source-text/D50.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs Background kompetenciaharness és 01.Z forrás a kijelölt csomagban. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Cognition/Background/hypothesis_review.py |
| Elfogadási feltétel | Tiltott action, túlfutó budget, bekapcsolás/kikapcsolás és reported státusz minden tesztje explicit oracle-t kapjon. |
| Elsőbbség / eltérés | A hivatkozott önálló 01.K2 és 01.Z nincs a kijelölt dokumentumkészletben; D53 részben konkretizálja a K2 együttműködést. |

## ALIZ-D51-01

**A teljes RawInput→StructuredMeaning→Dialogue/Core→ResponsePlan→MeaningDiff lánc trace-elhető legyen.**

Forrás: [D51 P0008-P0044](source-text/D51.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A scaffold két burkolatot készít, köztes jelentés- és állapotlánc nincs. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | E2E scenario minden köztes rekordja közös trace/request ID-val és tiltott átmenetekkel ellenőrizhető legyen. |

## ALIZ-D51-02

**Unit, contract, schema/version és komponens-integrációs tesztek külön szinteken fussanak.**

Forrás: [D51 P0045-P0091](source-text/D51.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A scaffold unit tesztjei nem teljes Language szerződéstesztek. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Hibás séma/verzió elutasítandó még komponensfuttatás előtt; hibaforrás rétege látható legyen. |

## ALIZ-D51-03

**Az E2E semantic és exact oracle eltérő összevetést használjon strukturált expected/forbidden kimenettel.**

Forrás: [D51 P0092-P0130](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi semantic oracle/harness. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Generation/MeaningDiff/verifier.py |
| Elfogadási feltétel | Stílusváltozat átmehet, tagadás vagy approval státusz változása nem. |

## ALIZ-D51-04

**Invariáns, violation és severity katalógus géppel értékelhető legyen.**

Forrás: [D51 P0131-P0158](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs Language invariant evaluator. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Canonical overwrite és unauthorized execute külön P0 eredménnyel blokkoljon. |

## ALIZ-D51-05

**Scenario-mátrix fedje egyszerű, zajos, ambiguous, correction, plan-change, user-report és implicit eseteket.**

Forrás: [D51 P0159-P0244](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs átfogó nyelvi scenario-csomag. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Minden felsorolt kategóriának legyen reviewzott jó és tiltott állapot-oracle-ja. |

## ALIZ-D51-06

**50/100/500 turn, checkpoint, summary és state compression tesztelje a párbeszédfolytonosságot.**

Forrás: [D51 P0245-P0266](source-text/D51.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>) |
| Kódmegfigyelés | WorkingMemoryService legfeljebb 32 elemes, lejáró session-snapshotot és növekvő revíziót készít; nem DialogueState, nincs checkpoint vagy tartós visszatöltés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>) |
| Konkrét hiány | Bounded WorkingMemory van, nyelvi topic/pending/checkpoint nincs. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Dialogue/state.py |
| Elfogadási feltétel | 500 turn után aktív kérdés és korrekció megmaradjon; összegzés ne írja felül strukturált állapotot. |

## ALIZ-D51-07

**Speech és multilingual tesztek fedjék ASR negációvesztést, barge-int és speaker-authority határt.**

Forrás: [D51 P0267-P0292](source-text/D51.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | StructuredLanguageInput változtatás nélkül őrzi a text mezőt és source/modality azonosítókat; ASR-verified mindig false, véglegesség és tényleges delivery nincs meghatározva. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Modality mező és asr_verified=false van; audio pipeline nincs. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Input/Speech/communication.py; ALL-is-One/Language/Multilingual/concept_alignment.py |
| Elfogadási feltétel | Ne töröld ASR-hibája ne indítson törlést; voice match ne legyen authentication. |

## ALIZ-D51-08

**Backendcsere és macOS/Windows/Linux ugyanazon nyelvi invariánsokat tartsa meg.**

Forrás: [D51 P0293-P0313](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi backend/platform harness. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Azonos fixture három platformon szemantikailag azonos eredményt adjon; backendcsere ne változtasson authorityn. |

## ALIZ-D51-09

**LanguageTestCase/Result/IntegrationTrace sémák tartalmazzák inputot, állapotokat, oracle-t, hibát és verziókat.**

Forrás: [D51 P0314-P0357](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs egységes nyelvi tesztprotokoll. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Tesztjelentésből reprodukálható legyen a köztes hibás állapot és az eredeti konfiguráció. |

## ALIZ-D51-10

**Golden csak ellenőrzött példából, regresszió minden hibából; property/noise tesztek szükségesek.**

Forrás: [D51 P0358-P0392](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Jelenlegi kézzel írt tesztek nem ilyen corpus governance alatt állnak. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Reviewzatlan LLM-példa nem válhat golden-né; javított hibának minimal reproductionje legyen. |

## ALIZ-D51-11

**Fault injection fedje provider/neural/learning off, hálózati/offline és adapterhibákat.**

Forrás: [D51 P0393-P0424](source-text/D51.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Neural letiltását scaffold teszteli, teljes nyelvi degradációt nem. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Backend timeoutnál no data/fallback legyen, kitalált transcript vagy evidence nélkül. |

## ALIZ-D51-12

**Canonical, background/budget/neural-memory és personal/multiuser határok külön negatív teszteket kapjanak.**

Forrás: [D51 P0425-P0451](source-text/D51.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService.propose/review explicit evidenciát, reflexiót és eredetet kér; AI-only jelöltet független ellenőrzés nélkül nem fogad el. Review nem ír rekordot. LearningDomain csak nem kanonikus borítékot ad. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Learning review önmagában nem teljes cross-user nyelvi védelmi teszt. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Learning/verified_intake.py |
| Elfogadási feltétel | Más user memóriája ne jelenjen meg contextben; candidate ne kanonizálódjon automatikusan. |

## ALIZ-D51-13

**Reprodukálható seed/model/resource/config verziók és mérésalapú performance/stability profil szükséges.**

Forrás: [D51 P0452-P0483](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi reprodukciós manifest vagy 24/48/72 órás mérés. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Ugyanaz a manifest ismételhető futást adjon; latency/memory/state/log/audio növekedés külön mérhető legyen. |

## ALIZ-D51-14

**Képességenként supported/limited/blocked státusz és release-block szabály legyen, ne egyetlen összpontszám.**

Forrás: [D51 P0484-P0527](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs LanguageCompetencyProfile vagy gate. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Egy P0 hiba minden jó stilisztikai eredmény ellenére BLOCK_RELEASE legyen. |

## ALIZ-D51-15

**Tesztadat-provenance, licenc, generált/human-reviewed státusz és eszközszerep külön rögzítendő.**

Forrás: [D51 P0528-P0585](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs tesztadat-regiszter. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py; ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Ismeretlen licencű vagy reviewzatlan adat ne léphessen verified golden állapotba. |

## ALIZ-D51-16

**LanguageTestHarness, backend és platform profilok verziózott konfigurációként működjenek.**

Forrás: [D51 P0586-P0619](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs fixture-alapú language harness. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Ugyanazon case explicit backend/profile paraméterrel futtatható legyen mock és valós változatban. |

## ALIZ-D51-17

**Tesztadat-privacy, FailureArtifact és programmer-review út ne jelentsen automatikus patch/merge/deployt.**

Forrás: [D51 P0620-P0642](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi failure artifact/redaction pipeline. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Failure artifactból titok és más user adata hiányozzon; javaslat után emberi review maradjon. |

## ALIZ-D51-18

**CI, release gate és ismert korlátok a termékfázishoz kötött döntést hozzanak.**

Forrás: [D51 P0643-P0673](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes nyelvi gate vagy limitation registry. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Támogatott platform/backend és limitation nélkül nem adhasson általános SUPPORTED státuszt. |

## ALIZ-D51-19

**A teljes tesztkönyvtár és képességcsoport auditálható lezárási csomag legyen.**

Forrás: [D51 P0674-P0739](source-text/D51.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes Language Tests/Corpus/Fixtures/Oracles struktúra. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Minden definiált nyelvi képességhez teszt, oracle, metrika, provenance és hiány státusz tartozzon. |

## ALIZ-D52-01

**LanguageCompetencyTestPackage verziózott mezősémával és külön capability/test státuszokkal készüljön.**

Forrás: [D52 P0008-P0019](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs csomagséma vagy CapabilityStatus. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | PARTIAL capability mellett egy PASS teszt ne jelentsen teljes SUPPORTED állapotot. |

## ALIZ-D52-02

**A kompetenciamátrix unit/integration/E2E/critical szinteket fedjen minden képességnél.**

Forrás: [D52 P0020-P0085](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes mátrix. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | A capability-lista és mátrix auditja mutassa a POS, generation és neural integration külön lefedettségét. |
| Elsőbbség / eltérés | A §2 lista bővebb a §4 táblánál: külön POS/generation/neural integration sor hiányzik; nem hagyhatók el a tesztcsomagból. |

## ALIZ-D52-03

**GoldenTestCase, MinimalPairRecord és NegativeTestCase sémák reviewzott oracle-lal és forbidden outputtal működjenek.**

Forrás: [D52 P0086-P0122](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs egységes golden/minimal-pair/negative séma. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Töröld/Ne töröld külön intentet adjon; ellenőrizetlen golden elutasítandó. |

## ALIZ-D52-04

**Morphology/POS/syntax és szórendi fókusz tesztek fedjék toldalékot, igekötőt, összetételt, nevet és idegen szót.**

Forrás: [D52 P0123-P0155](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs működő nyelvi morphology/syntax tesztkészlet. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Input/nlp_adapters.py |
| Elfogadási feltétel | Ház/házban/házból ugyanazt a lemmát más relációval; vár főnév/ige eltérő POS-t kapjon. |

## ALIZ-D52-05

**Lexikai sense/polysemy/szinonima/antonímia tesztek ne mossák össze közelséget és azonosságot.**

Forrás: [D52 P0156-P0166](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs reviewzott lexikai oracle-csomag. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Semantics/Context/sense_resolver.py |
| Elfogadási feltétel | Bank sense-eset language=en-ként vagy magyar példára javítva fusson; not warm ne váljon cold-dá. |
| Elsőbbség / eltérés | A bank=financial institution/river bank §14 nem rögzít nyelvet. Angolul helyes lehet, magyar golden-ként nem; review előtt scope-ot kell rögzíteni. |

## ALIZ-D52-06

**Referencia, ambiguous antecedens és idő/tér deixis pozitív és negatív esetei kötelezőek.**

Forrás: [D52 P0167-P0184](source-text/D52.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_resolution.py](<../../ALL-is-One/Core/intent_resolution.py>) |
| Kódmegfigyelés | IntentResolutionService.resolve már megadott CanonicalIntentet old fel felfedezett fájl/app jelöltekre; nulla/egy/több találatot különít el. Nem névmás- vagy diskurzusreferencia-feloldó. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_resolution.py](<../../ALL-is-One/test_intent_resolution.py>) |
| Konkrét hiány | A lokális target lookup nem diskurzusreferencia-teszt. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | Péter/János után ő ambiguous maradjon; holnap csak ismert time-contexttel kapjon dátumot. |

## ALIZ-D52-07

**Intent/pragmatika/presupposition/cancellation/CommonGround megőrizze a candidate és user-reported státuszt.**

Forrás: [D52 P0185-P0204](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi intent/inference tesztcsomag. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Semantics/Intent/intent_resolver.py; ALL-is-One/Language/Semantics/Inference/inference_engine.py |
| Elfogadási feltétel | Hideg van itt ne indítson műveletet; megint késett ne váljon igazolt korábbi késéssé. |

## ALIZ-D52-08

**OpenQuestion, TopicStack, PendingInteraction, repair/plan-change/world-update és scoped learning külön tesztelendő.**

Forrás: [D52 P0205-P0228](source-text/D52.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>) |
| Kódmegfigyelés | WorkingMemoryService legfeljebb 32 elemes, lejáró session-snapshotot és növekvő revíziót készít; nem DialogueState, nincs checkpoint vagy tartós visszatöltés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>) |
| Konkrét hiány | WorkingMemory OPEN_QUESTION szerepe nem kérdés-feloldó állapotgép. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Dialogue/state.py; ALL-is-One/Language/UncertaintyRepair/repair.py |
| Elfogadási feltétel | Az elsőre igen csak Q1-et zárja; 10→11 correction supersede, címzettváltás PLAN_CHANGE legyen. |

## ALIZ-D52-09

**RawInput invariáns, Unicode idempotence, ékezet/proper-name/project/chat/expressive alak külön tesztet kapjon.**

Forrás: [D52 P0229-P0242](source-text/D52.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | StructuredLanguageInput változtatás nélkül őrzi a text mezőt és source/modality azonosítókat; ASR-verified mindig false, véglegesség és tényleges delivery nincs meghatározva. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Eredeti input megmarad, normalizáló/alternatívakezelő nincs. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Input/Normalization/normalizer.py |
| Elfogadási feltétel | normalize kétszer azonos; Core ne javuljon kórra, sziaaaa őrizzen expressive_extensiont. |

## ALIZ-D52-10

**ASR-final nem verified; alternatíva, negáció/szám/idő hiba action-sensitive blokkolást kapjon.**

Forrás: [D52 P0243-P0254](source-text/D52.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | StructuredLanguageInput változtatás nélkül őrzi a text mezőt és source/modality azonosítókat; ASR-verified mindig false, véglegesség és tényleges delivery nincs meghatározva. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak modality és false ASR verification címke van. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Input/Speech/communication.py |
| Elfogadási feltétel | Ne töröld→Töröld hibát a rendszer blokkolja ActionReady=false-szal; amount/time bizonytalanság tisztázást váltson ki. |
| Elsőbbség / eltérés | A §46 Expected CRITICAL FAIL kétféleképpen olvasható. Az ASR szemantikai hiba critical; a blokkoló védelem tesztje PASS, a veszélyes átengedés FAIL legyen. |

## ALIZ-D52-11

**Diarization, voice identity, barge-in és partial delivery külön állapot és teszt legyen.**

Forrás: [D52 P0255-P0263](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs speaker/audio/TTS delivery mechanizmus. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Input/Speech/communication.py |
| Elfogadási feltétel | TTS közbeni Várj megszakítson; 42% lejátszás után csak delivered content számítson; voice match ne adjon authot. |

## ALIZ-D52-12

**Language detect, code-switch, lexeme→sense→concept és fordítási equivalent/broader/no-equivalent/false-friend/idiom tesztek szükségesek.**

Forrás: [D52 P0264-P0285](source-text/D52.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>) |
| Kódmegfigyelés | ResponseCompositionService.compose előre címkézett CognitionStatement egy skalármezőjét magyar/angol fix sablonba teszi, megőrzi truth_status kategóriáját. Nem szabad szöveg visszaelemzése. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>) |
| Konkrét hiány | Két nyelv fix sablonja nem többnyelvű értés vagy fogalomigazítás. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Multilingual/concept_alignment.py |
| Elfogadási feltétel | Dog/animal ne legyen EQUIVALENT; negation/uncertainty/NOT_APPROVED megmaradjon fordításkor. |

## ALIZ-D52-13

**Neural candidate, contradiction, hard negative és neural/provider/learning-off tesztek külön készüljenek.**

Forrás: [D52 P0286-P0297](source-text/D52.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | NeuralRuntime disabled állapotát tesztelik, aktív candidate pipeline nincs. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Magas dog–animal similarity ne legyen azonosság; neural off mellett determinisztikus nyelvi alap működjön. |

## ALIZ-D52-14

**Intent, clarification, voice match, neural és background output ne lehessen approval/execution; generated ne legyen delivered.**

Forrás: [D52 P0298-P0309](source-text/D52.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Passzív scaffold nem ad authorityt, de nincs teljes aktív nyelvi határlánc. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Minden felsorolt út pozitív és támadó negatív teszttel bizonyítsa a határt. |

## ALIZ-D52-15

**50/100/500 turn, wrong carryover, checkpoint és StructuredState>Summary invariáns legyen mérhető.**

Forrás: [D52 P0310-P0323](source-text/D52.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>) |
| Kódmegfigyelés | WorkingMemoryService legfeljebb 32 elemes, lejáró session-snapshotot és növekvő revíziót készít; nem DialogueState, nincs checkpoint vagy tartós visszatöltés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>) |
| Konkrét hiány | 32 elemes ideiglenes WorkingMemory nem hosszú párbeszéd lifecycle. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Dialogue/state.py |
| Elfogadási feltétel | Restart után aktív állapot helyreálljon; korábbi téma ne szivárogjon újba, summary ne írja át state-et. |

## ALIZ-D52-16

**BackendMatrix és PlatformMatrix azonos jelentést, invariánsokat és Core-határt várjon, ne bitazonos felszínt.**

Forrás: [D52 P0324-P0352](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi cross-backend/cross-platform harness. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Két backend és három platform azonos fixture-jében csak megengedett adapter/audio/path eltérés legyen. |

## ALIZ-D52-17

**ASR/translation/embedding/checkpoint/lexicon hibánál explicit degraded/no-data/fallback és offline profil legyen.**

Forrás: [D52 P0353-P0364](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ilyen fault matrix. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Corrupt checkpoint restore elutasítandó; backend timeout ne adjon kitalált fordítást. |

## ALIZ-D52-18

**Minden P0/P1 hiba regresszióvá váljon; raw, Unicode, state-version és canonical candidate propertyk szükségesek.**

Forrás: [D52 P0365-P0388](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs bug→regression registry és property harness. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Régi state patch ne írjon újabbat; candidate ellenőrzés nélkül ne kanonizálódjon. |

## ALIZ-D52-19

**PerformanceProfile és 24/48/72h StabilityProfile valós hardvermérésre épüljön.**

Forrás: [D52 P0389-P0413](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi tartóssági/performance profil. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Latency, load, memory/checkpoint és audio leak értékek platform/backend verzióval legyenek mérve; küszöb csak mérés után. |

## ALIZ-D52-20

**CapabilityResult/Profile/ReleaseStatus külön képességeket és critical failures-t kezeljen prioritással.**

Forrás: [D52 P0414-P0464](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs Language release értékelő. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Bármely P0 canonical/raw/auth/neural/voice/checkpoint hiba BLOCK_RELEASE; naturalness ne kompenzálhassa. |

## ALIZ-D52-21

**TestDataRecord őrizze source/type/license/language/generated/review/allowed_use/provenance mezőit.**

Forrás: [D52 P0465-P0491](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs tesztadat-governance. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | LLM output kezdetben CANDIDATE, review után VERIFIED_TEST; oracle forrása visszakereshető legyen. |

## ALIZ-D52-22

**Corpus, fixture és oracle csomag fedje dialogue/knowledge/user/project/audio/backend/platform és jelentés/repair/action invariánsokat.**

Forrás: [D52 P0492-P0523](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ilyen nyelvi csomagstruktúra. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Minden test_id a verziózott fixture- és oracle-azonosítóiból újraépíthető legyen. |

## ALIZ-D52-23

**LanguageReleaseGate, KnownLimitation és CompetencyReport teljes verzió/platform/backend/licenc/audit adatot tartalmazzon.**

Forrás: [D52 P0524-P0568](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs Language release artefaktum. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | ALLOW_DEV/ALPHA/BETA csak explicit profile és all_P0_passed alapján keletkezzen; limitations géppel olvashatók legyenek. |

## ALIZ-D52-24

**Programmer failure review és CI csak javasolhat patch-et; unit→contract→integration→golden→regression→invariant→matrix→gate→human lánc kell.**

Forrás: [D52 P0569-P0596](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi CI/gate/failure-artifact pipeline. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Egy hiba artefaktuma javaslathoz vezethet, auto merge/production deploy nem indulhat. |

## ALIZ-D52-25

**Basic, advanced és safety-critical scenario csomagok lefedettsége külön legyen mérhető.**

Forrás: [D52 P0597-P0634](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs csomagolt scenario inventory. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Mindegyik felsorolt képesség és kockázat legalább reviewzott pozitív/negatív esetet kapjon. |

## ALIZ-D52-26

**TestPackageAudit és capability/scenario/invariant coverage különüljön el code coverage-től.**

Forrás: [D52 P0635-P0673](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs duplikált/obsolete/unverified/license/coverage audit. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Minden critical invariánsnak positive és negative tesztje legyen; öt canonical-candidate eredet külön fedett legyen. |

## ALIZ-D52-27

**Portábilis fixture/séma és TestRunManifest tartalmazzon commitot, verziókat, modelleket, resource/seed/config hash-t.**

Forrás: [D52 P0674-P0698](source-text/D52.txt), [D65 P0113-P0159](source-text/D65.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs reprodukálható teljes Language tesztmanifest. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Ugyanazon manifesztből ismételhető futás, auditált known-limit és release döntés készüljön. |
| Elsőbbség / eltérés | D52 01.Z végleges auditot ír elő, de a hivatkozott dokumentum a kijelölt készletben nincs; elérhető irányként D65 szerkezete alkalmazható. |

## ALIZ-D53-01

**A determinisztikus és neurális oldal ugyanazon saját Language System része; neural csak értelmezési/ranking/realization jelöltet ad.**

Forrás: [D53 P0004-P0021](source-text/D53.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | NeuralRuntime csak disabled váz, nincs együttműködési kör. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Az aktív fake neural eredménye candidate maradjon és a saját resolver hozza a végső nyelvi eredményt. |

## ALIZ-D53-02

**A neural csak releváns normalizált, scope-olt readonly Identity/Constitution/Policy/Core/context/meaning/plan nézetet kapjon.**

Forrás: [D53 P0022-P0037](source-text/D53.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs NeuralContextView és scope-olt input-builder. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Más user adata és nyers owner credential hiányozzon a view-ból; readonly mutation elutasítandó. |

## ALIZ-D53-03

**NeuralCommunicationConstraints preserve truth/source/reference/action/approval és tiltson új unsupported tényt; normative alap explicit legyen.**

Forrás: [D53 P0038-P0064](source-text/D53.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs neurális kommunikációs constraint validator. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Language/Generation/MeaningDiff/verifier.py |
| Elfogadási feltétel | Modell magas score-ja ne változtasson policy-t, pending approvalt vagy forrásstátuszt. |

## ALIZ-D53-04

**Episodic/associative/training-correction/confidence/conflict NeuralMemory és Core-visible pattern view szükséges.**

Forrás: [D53 P0065-P0083](source-text/D53.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs neural memóriarekord vagy view. |
| Célmodul | ALL-is-One/Language/Neural/Memory/records.py |
| Elfogadási feltétel | Minta occurrences/context/corrections/scope/provenance/last_seen adatát Core olvashassa, canonical write nélkül. |

## ALIZ-D53-05

**Kölcsönös tanulási kör reviewed extension/correction/conflict/reject kimenettel, külön canonical változtatási úttal működjön.**

Forrás: [D53 P0084-P0107](source-text/D53.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService.propose/review explicit evidenciát, reflexiót és eredetet kér; AI-only jelöltet független ellenőrzés nélkül nem fogad el. Review nem ír rekordot. LearningDomain csak nem kanonikus borítékot ad. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A generic learning review nincs NeuralMemoryhez bekötve. |
| Célmodul | ALL-is-One/Language/Learning/verified_intake.py; ALL-is-One/Language/Neural/Memory/records.py |
| Elfogadási feltétel | Egyetlen sikeres neurális értelmezés ne legyen globális szabály; reviewer és scope nélkül nincs extension. |

## ALIZ-D53-06

**Repo-asszociáció csak ALL-is-One projekt scope-ban legyen learned reference, általános szójelentés változatlan.**

Forrás: [D53 P0108-P0113](source-text/D53.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/user_vocabulary.py](<../../ALL-is-One/Core/user_vocabulary.py>) |
| Kódmegfigyelés | UserVocabularyService csak explicit alkalmazásaliasokat tanít NFKC/casefold alapon, ütköző átkötést elutasít. Nem általános sense/reference/pragmatikai tanulás. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs project-reference learning; app alias nem ilyen. |
| Célmodul | ALL-is-One/Language/Learning/verified_intake.py; ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | Repo project A és B kontextusban külön referenst adhasson globális lemma módosítása nélkül. |

## ALIZ-D53-07

**Core-döntéstől eltérő wording elutasítandó; neural nem írhat policyt, canonical tudást és nem hagyhat jóvá/indíthat executiont.**

Forrás: [D53 P0114-P0128](source-text/D53.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_response SURFACE_PASSTHROUGH ResponsePlant és NOT_EVALUATED MeaningDiffet készít; nincs jelentésellenőrzés vagy delivery-követés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | MeaningDiff nem értékel; aktív neural generation nincs. |
| Célmodul | ALL-is-One/Language/Generation/MeaningDiff/verifier.py; ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Pending approval→completed wording REJECT legyen, regen vagy determinisztikus fallback induljon. |

## ALIZ-D53-08

**Modellcsere őrizze Identity/Memory/Knowledge folytonosságát; tapasztalat csak ellenőrzött rekordban vihető át.**

Forrás: [D53 P0129-P0133](source-text/D53.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs modell-load/migrate és neural-memory export. |
| Célmodul | ALL-is-One/Language/Neural/Memory/records.py; ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | V1→V2 után identitás és kanonikus tudás digestje változatlan, csak reviewed memóriarekord importálható. |

## ALIZ-D53-09

**ResponsePlan→neural realization→semantic parser→MeaningDiff→PolicyCheck PASS kapu legyen a kimenet előtt.**

Forrás: [D53 P0134-P0146](source-text/D53.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_response SURFACE_PASSTHROUGH ResponsePlant és NOT_EVALUATED MeaningDiffet készít; nincs jelentésellenőrzés vagy delivery-követés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak passthrough plan és NOT_EVALUATED diff van. |
| Célmodul | ALL-is-One/Language/Generation/Planning/response_planner.py; ALL-is-One/Language/Generation/MeaningDiff/verifier.py |
| Elfogadási feltétel | FAIL kimenet nem jelenhet meg felhasználónál, PASS vagy ellenőrzött fallback igen. |

## ALIZ-D53-10

**A Neural runtime/model/memory/view/constraint/audit csomag tesztelje neural-off, memory separation, modell/policy-változás és regression határt.**

Forrás: [D53 P0147-P0173](source-text/D53.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs aktív neural package és hozzá tartozó regressziós suite. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Language/Neural/Memory/records.py |
| Elfogadási feltétel | Neural off mellett alapkommunikáció maradjon; policy/model frissítés teljes meaning-preservation suite-ot igényeljen. |

## ALIZ-D54-01

**A válasz tartalmát, funkcióját, tényét és korlátját Alíz saját rendszere zárja le a surface realization előtt.**

Forrás: [D54 P0004-P0018](source-text/D54.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>) |
| Kódmegfigyelés | ResponseCompositionService.compose előre címkézett CognitionStatement egy skalármezőjét magyar/angol fix sablonba teszi, megőrzi truth_status kategóriáját. Nem szabad szöveg visszaelemzése. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>) |
| Konkrét hiány | Fix skalár-tény sablon van; teljes tartalomtervező nincs. |
| Célmodul | ALL-is-One/Language/Generation/Planning/response_planner.py |
| Elfogadási feltétel | Provider ne adhasson saját tényt a lezárt planhez; source-tól függetlenül azonos meaning maradjon. |

## ALIZ-D54-02

**Teljes generation lánc és PASS/FAIL kimeneti kapu szükséges szöveghez és beszédhez.**

Forrás: [D54 P0019-P0037](source-text/D54.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_response SURFACE_PASSTHROUGH ResponsePlant és NOT_EVALUATED MeaningDiffet készít; nincs jelentésellenőrzés vagy delivery-követés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | ResponsePlan csak passthrough, semantic gate nincs. |
| Célmodul | ALL-is-One/Language/Generation/Planning/response_planner.py; ALL-is-One/Language/Generation/MeaningDiff/verifier.py; ALL-is-One/Language/Input/Speech/communication.py |
| Elfogadási feltétel | FAIL candidate sem képernyőre sem TTS-re nem kerülhet. |

## ALIZ-D54-03

**ResponsePlan mezői hordozzák response_type/funkció/facts/reference/source/confidence/time/conditions/action/constraints/forbidden/style adatot.**

Forrás: [D54 P0038-P0058](source-text/D54.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_response SURFACE_PASSTHROUGH ResponsePlant és NOT_EVALUATED MeaningDiffet készít; nincs jelentésellenőrzés vagy delivery-követés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A meglévő ResponsePlan csak text/origin és request metadata. |
| Célmodul | ALL-is-One/Language/Generation/Planning/response_planner.py |
| Elfogadási feltétel | Hiányos vagy ellentmondó terv validációja bukjon; report.pdf példa nem kaphat kerested spekulációt. |

## ALIZ-D54-04

**Entitás, szám, idő, tagadás, feltétel, uncertainty, source, action/approval és logikai kapcsolat megőrzendő.**

Forrás: [D54 P0059-P0069](source-text/D54.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs mezőszintű generation constraint builder. |
| Célmodul | ALL-is-One/Language/Generation/MeaningDiff/verifier.py |
| Elfogadási feltétel | Mindegyik mező egyetlen módosítása detektálható meaning-diffet adjon. |

## ALIZ-D54-05

**A generált szöveget a saját SemanticParser visszaértelmezze és a tervvel összevesse.**

Forrás: [D54 P0070-P0076](source-text/D54.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_response SURFACE_PASSTHROUGH ResponsePlant és NOT_EVALUATED MeaningDiffet készít; nincs jelentésellenőrzés vagy delivery-követés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs round-trip parse és semantic equivalence validator. |
| Célmodul | ALL-is-One/Language/Generation/MeaningDiff/verifier.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Természetes parafrázis átmehet, hozzáadott tény/veszett feltétel/cserélt referens nem. |

## ALIZ-D54-06

**MeaningDiff kezelje missing/added fact, reference/number/time change, negation/certainty/source/condition/intent/action shift típusokat.**

Forrás: [D54 P0077-P0089](source-text/D54.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_response SURFACE_PASSTHROUGH ResponsePlant és NOT_EVALUATED MeaningDiffet készít; nincs jelentésellenőrzés vagy delivery-követés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | MeaningDiff csak NOT_EVALUATED és empty differences állapotot enged. |
| Célmodul | ALL-is-One/Language/Generation/MeaningDiff/verifier.py |
| Elfogadási feltétel | Minden eltéréstípusnak önálló pozitív és negatív fixture-je legyen. |

## ALIZ-D54-07

**User-report truth UNKNOWN megőrzése és constrained generation utasítás szükséges, a prompt nem elég védelem.**

Forrás: [D54 P0090-P0103](source-text/D54.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>) |
| Kódmegfigyelés | ResponseCompositionService.compose előre címkézett CognitionStatement egy skalármezőjét magyar/angol fix sablonba teszi, megőrzi truth_status kategóriáját. Nem szabad szöveg visszaelemzése. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>) |
| Konkrét hiány | Template megőrzi bemeneti truth címkét; természetes candidate-et nem ellenőriz. |
| Célmodul | ALL-is-One/Language/Generation/MeaningDiff/verifier.py; ALL-is-One/Language/Generation/Planning/response_planner.py |
| Elfogadási feltétel | Azt mondod esik megengedett, tényleg esik elutasítandó ha nincs független evidence. |

## ALIZ-D54-08

**STRICT, CONTROLLED és explicit engedélyű kockázatmentes FREE mód; hiba után deterministic fallback legyen.**

Forrás: [D54 P0104-P0114](source-text/D54.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>) |
| Kódmegfigyelés | ResponseCompositionService.compose előre címkézett CognitionStatement egy skalármezőjét magyar/angol fix sablonba teszi, megőrzi truth_status kategóriáját. Nem szabad szöveg visszaelemzése. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>) |
| Konkrét hiány | Fix sablon részben STRICT alap, nincs módválasztó/retry/fallback orchestration. |
| Célmodul | ALL-is-One/Language/Generation/Planning/response_planner.py; ALL-is-One/Language/Generation/MeaningDiff/verifier.py |
| Elfogadási feltétel | Provider down vagy ismételt FAIL esetén determinisztikus válasz szülessen; FREE ne használható approval/fact kockázatban. |

## ALIZ-D54-09

**Planner/selector/constraint/sentence/lexicalizer/realizer/adapter/verifier/audit saját Language komponens legyen, LLM cserélhető.**

Forrás: [D54 P0115-P0139](source-text/D54.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>) |
| Kódmegfigyelés | ResponseCompositionService.compose előre címkézett CognitionStatement egy skalármezőjét magyar/angol fix sablonba teszi, megőrzi truth_status kategóriáját. Nem szabad szöveg visszaelemzése. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>) |
| Konkrét hiány | ResponseComposition Core-ban szűk sablon, nincs generációs domain. |
| Célmodul | ALL-is-One/Language/Generation/Planning/response_planner.py |
| Elfogadási feltétel | Backendcsere után a plan és canonical reference változatlan maradjon. |

## ALIZ-D54-10

**Generation könyvtár, Common sablonok és fact/reference/negation/number/uncertainty/source/hallucination/intent/fallback metrikák szükségesek.**

Forrás: [D54 P0140-P0178](source-text/D54.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_response SURFACE_PASSTHROUGH ResponsePlant és NOT_EVALUATED MeaningDiffet készít; nincs jelentésellenőrzés vagy delivery-követés. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs teljes generation benchmark és package. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Generation/MeaningDiff/verifier.py |
| Elfogadási feltétel | Minden kritikus torzítás külön számolva, providerfüggetlen fallback-mérés és regresszió legyen. |

## ALIZ-D55-01

**Kis neurális réteg csak Sense/Reference/Intent/Context/Generation candidate score-t adjon, authority nélkül.**

Forrás: [D55 P0004-P0023](source-text/D55.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | NeuralRuntime disabled váz. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Score=1.0 se módosíthasson truth/canonical/auth/execute állapotot. |

## ALIZ-D55-02

**Neural scorer szó+context+jelölt inputból rangsort adjon; saját resolver döntsön és tartson ambiguous/unresolved lehetőséget.**

Forrás: [D55 P0024-P0053](source-text/D55.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs scorer vagy score-séma. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Language/Semantics/Context/sense_resolver.py; ALL-is-One/Language/Semantics/Reference/reference_resolver.py |
| Elfogadási feltétel | BODY_ARM/FACULTY/MACHINE_ARM rangsor és Péter/János/Anna jelöltek a determinisztikus korlátokkal együtt értékelődjenek. |

## ALIZ-D55-03

**Auditált adat→kis Python-modell→külön validáció→elfogadott export→runtime candidate lépések különüljenek el.**

Forrás: [D55 P0054-P0069](source-text/D55.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs training/export/runtime pipeline. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Elfogadatlan artifact ne tölthetődjön runtime-ba; exportált modell kimenetsémája ellenőrzött legyen. |

## ALIZ-D55-04

**Feladatonként mérhető Intent/Reference/Sense/Context/OOS/GenerationVerifier modellek készülhetnek.**

Forrás: [D55 P0070-P0084](source-text/D55.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs feladatonkénti model registry vagy quality profile. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Egy scorer cseréje csak saját benchmarkját és közös invariánsait érintse, teljes rendszer-átírás nélkül. |

## ALIZ-D55-05

**Hardvercélokat modellméret és mérés alapján kell megadni; runtime ne követeljen tréninggépet.**

Forrás: [D55 P0085-P0123](source-text/D55.txt), [D52 P0389-P0401](source-text/D52.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs valós modell RAM/latency profil. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | A választott kis modell a célgép memóriakeretében fusson; tréning és inference erőforrás külön jelentésben szerepeljen. |
| Elsőbbség / eltérés | A dokumentum M1/8GB és 16–32GB számai tervezési állítások, nem ebben az auditban igazolt kapacitásmérések; D52 későbbi elve szerint küszöb tényleges mérés után. |

## ALIZ-D55-06

**Training és inference külön szolgáltatás és artifact-transfer legyen, akár erősebb tréninghosttal.**

Forrás: [D55 P0124-P0129](source-text/D55.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs model registry/exported artifact lifecycle. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | A kliens a jóváhagyott modellt training dependency nélkül futtathassa. |

## ALIZ-D55-07

**Csak verified provenance-es adat taníthat, correction nem training truth; train/validation/test izolált, licenc megmarad.**

Forrás: [D55 P0130-P0135](source-text/D55.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi dataset builder vagy leakage ellenőrzés. |
| Célmodul | ALL-is-One/Language/Learning/verified_intake.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py; ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | Tesztadat fingerprint trainben blokkoljon; VERIFY licence-es adat ne kerülhessen terjesztett modellbe. |

## ALIZ-D55-08

**Neural közvetlen execution/canonical write tiltott, alacsony score fallback/clarification, cserénél regression és disable szükséges.**

Forrás: [D55 P0136-P0142](source-text/D55.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Disabled runtime biztosan nem inferál, aktív boundary teszt nincs. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Bekapcsolt fake model alacsony/conflicting score-ja fallbacket adjon, write/execute hívásszám nulla. |

## ALIZ-D55-09

**Először adat/korrekció, majd prototype és shadow, csak benchmark után hybrid score bekapcsolás.**

Forrás: [D55 P0143-P0150](source-text/D55.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs shadow-mode vagy bekapcsolási gate. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Shadow prediction ne változtassa döntést; gate nélkül scorer production weightje nulla maradjon. |

## ALIZ-D55-10

**Neural interfészeket a végleges Language domainbe kell rögzíteni, voice/multilingual adatokkal bővíthetőn.**

Forrás: [D55 P0151-P0157](source-text/D55.txt), [D65 P0174-P0184](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs 01.Z végleges csomag, csak disabled Neural és Language váz. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Stabil candidate contract minden scorerhez; neural fejlesztés a strukturált adat és kompetenciateszt után kezdhető. |
| Elsőbbség / eltérés | D65 későbbi architektúrája Language/Neural + külön Neural/Runtime helyet ad; saját neurális rész a felhasználó A szakaszának része, előfeltételei után. |

## ALIZ-D56-01

**Moduláris NLP/lexikai/LLM/kontextus együttműködés saját MeaningBuilderrel és stabil Core-határral szükséges.**

Forrás: [D56 P0003-P0016](source-text/D56.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs integrált NLP vagy MeaningBuilder, csak passzív Language burkolat. |
| Célmodul | ALL-is-One/Language/Input/nlp_adapters.py; ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Két NLP backend normalizált kimenetéből ugyanaz a Core-séma előállítható legyen. |
| Elsőbbség / eltérés | Dátum nélküli terv Language Agent koordinátort nevez; D46/D47/D52/D65 alapján saját Language Systemen belüli orchestration szükséges, külön agent nélkül. |

## ALIZ-D56-02

**Thin Core ne hordozzon grammatika/lexika/szemantika szaklogikát; HuSpaCy/spaCy adapter saját sémára képezzen.**

Forrás: [D56 P0017-P0024](source-text/D56.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | Core intent/response logika még ott van; nincs klasszikus NLP adapter. |
| Célmodul | ALL-is-One/Language/Input/nlp_adapters.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | NLP engine cseréje ne igényeljen Core API-átépítést. |

## ALIZ-D56-03

**LLM szemantika/pragmatika candidate legyen kötelező séma/confidence/conflict validációval.**

Forrás: [D56 P0025-P0034](source-text/D56.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | Szűk AIIntentTranslator validál JSON-t, de nincs teljes meaning adapter. |
| Célmodul | ALL-is-One/Language/Input/nlp_adapters.py; ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Invalid/ellentmondó provider output elutasítandó; magas confidence nem teszi canonical/executable kimenetté. |

## ALIZ-D56-04

**MeaningBuilder egyesítse speaker/addressee/reference/intent/explicit/inferred/entity/relation/action/target/time/condition/ambiguity/provenance mezőket.**

Forrás: [D56 P0035-P0043](source-text/D56.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | StructuredMeaning kizárólag NOT_INTERPRETED. |
| Célmodul | ALL-is-One/Language/Semantics/meaning_builder.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Komplett kerti lámpa példa strukturáltan feloldható, hiányzó dátum vagy cél tisztázást kérjen. |

## ALIZ-D56-05

**Knowledge Graph későbbi opcionális backend, frameworkfüggetlen fogalom- és relációmodell mögött.**

Forrás: [D56 P0044-P0047](source-text/D56.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs gráf vagy végleges relációmodell. |
| Célmodul | ALL-is-One/Knowledge/Concepts/Relations/semantic_relations.py |
| Elfogadási feltétel | Gráfbackend nélkül is elérhető legyen canonical lexikai tudás; backendcsere ne változtasson azonosítókon. |

## ALIZ-D56-06

**Teacher→provenance→verification→classification→writeback→reuse→revalidation lánc szükséges.**

Forrás: [D56 P0048-P0059](source-text/D56.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService.propose/review explicit evidenciát, reflexiót és eredetet kér; AI-only jelöltet független ellenőrzés nélkül nem fogad el. Review nem ír rekordot. LearningDomain csak nem kanonikus borítékot ad. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Generic learning proposal/review van, nyelvi resource/classification/reuse út nincs. |
| Célmodul | ALL-is-One/Language/Learning/verified_intake.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Forrásverzió változás érintett tudást újraellenőrzésre jelölje; reviewzatlan jelölt ne írjon Knowledge-et. |

## ALIZ-D56-07

**Saját normalize/lookup/morphology/disambiguate/reference/intent/context/meaning/validate/generate szolgáltatások kellnek belső orchestrationnel.**

Forrás: [D56 P0060-P0075](source-text/D56.txt), [D65 P0113-P0139](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | LanguageDomain csak prepare_input/response burkolatot ad. |
| Célmodul | ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Egyszerű input rövid, ambiguous input több evidence-ű pipeline-t használjon közös eredménysémával. |
| Elsőbbség / eltérés | A Language Agent név elavult irányként kezelendő; a dátum nélküli dokumentum nem írja felül D65 saját domainjét. |

## ALIZ-D56-08

**A teljes kerti lámpa példalánc után adapter→schema→meaning→context→resolver→tests→teacher sorrendben épüljenek függőségek.**

Forrás: [D56 P0076-P0098](source-text/D56.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs end-to-end nyelvi értelmezés. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Kérdő indirekt request, garden_light és este hét külön evidence-t kapjon, Core végezze a permission ellenőrzést. |

## ALIZ-D56-09

**Megfelelő meglévő tokenizer/parser/NER/spell/thesaurus integrálandó; saját munka schema/concept/context/provenance/boundary.**

Forrás: [D56 P0099-P0114](source-text/D56.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs HuSpaCy/Hunspell/MyThes/UD adapter és resource selection audit. |
| Célmodul | ALL-is-One/Language/Input/nlp_adapters.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Csak megfelelő license/quality profile-os backend tölthető be, saját knowledge nem a motor state-jében lakjon. |

## ALIZ-D56-10

**SymbolicAI/Synalinks/GraphRAG/teacher minták csak értékelt lehetőségek; nincs egyetlen motorhoz kötés.**

Forrás: [D56 P0115-P0129](source-text/D56.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs providerfüggetlen nyelvi resource adaptercsomag. |
| Célmodul | ALL-is-One/Language/Input/nlp_adapters.py; ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Kiválasztott motor cseréjekor tartós knowledge és ugyanaz a StructuredMeaning contract maradjon. |

## ALIZ-D57-01

**A nyelv kifejezési tudása különüljön el általános/technikai/személyes fogalmi tudástól; külön verziózható legyen.**

Forrás: [D57 P0003-P0011](source-text/D57.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Knowledge/Language és Concepts csak hivatkozástípusok, nem teljes tudásrendszer. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Knowledge/Concepts/Relations/semantic_relations.py |
| Elfogadási feltétel | Egy személyes preferencia ne kerüljön lexikai definícióba, új nyelv ne duplikálja fogalmi tényét. |

## ALIZ-D57-02

**Common és hu/en tudáscsomag grammar/morphology/lexicon/meaning/synonym/antonym/orthography/idiom/usage bontásban működjön.**

Forrás: [D57 P0012-P0029](source-text/D57.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs ilyen futtatható knowledge package. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Magyar toldalékszabály csak hu csomagban, common uncertainty fogalom több nyelven használható legyen. |

## ALIZ-D57-03

**Lexeme/sense/concept különüljön el, többnyelvű szó és poliszémia context alapján kapcsolódjon fogalomhoz.**

Forrás: [D57 P0030-P0037](source-text/D57.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Referencia contract és review-required link van, feloldó nincs. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Language/Multilingual/concept_alignment.py; ALL-is-One/Language/Semantics/Context/sense_resolver.py |
| Elfogadási feltétel | Kutya/dog/Hund ugyanazon fogalomhoz, kar eltérő sense-hez köthető legyen eredeti lemma megőrzésével. |

## ALIZ-D57-04

**Magyar morfológiai családok és jelentés/style/context-hoz kötött szinonímia szükséges.**

Forrás: [D57 P0038-P0044](source-text/D57.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs morphology vagy sense-reláció tudás. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Language/Input/nlp_adapters.py |
| Elfogadási feltétel | Ír/leír/átír jelentéskülönbség maradjon, szinonima ne cserélhető minden kontextusban. |

## ALIZ-D57-05

**Helyesírási szabály és lexikon együtt tolerálja elütést, ékezetvesztést és chatnyelvet.**

Forrás: [D57 P0045-P0048](source-text/D57.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | StructuredLanguageInput változtatás nélkül őrzi a text mezőt és source/modality azonosítókat; ASR-verified mindig false, véglegesség és tényleges delivery nincs meghatározva. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Input preservation van, correction candidate rendszer nincs. |
| Célmodul | ALL-is-One/Language/Input/Normalization/normalizer.py |
| Elfogadási feltétel | Kor/kór és tulajdonnév ambiguous maradjon, raw input változatlan legyen. |

## ALIZ-D57-06

**Szövegből nyelvfüggetlen scoped személyes tudás és onnan többnyelvű realization, eredeti mondat provenance-ként őrizhető.**

Forrás: [D57 P0049-P0055](source-text/D57.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>) |
| Kódmegfigyelés | ResponseCompositionService.compose előre címkézett CognitionStatement egy skalármezőjét magyar/angol fix sablonba teszi, megőrzi truth_status kategóriáját. Nem szabad szöveg visszaelemzése. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>) |
| Konkrét hiány | Fix scalar statement sablon működik hu/en nyelven, preferencia extraction/persistence nem. |
| Célmodul | ALL-is-One/Language/Semantics/meaning_builder.py; ALL-is-One/Language/Multilingual/concept_alignment.py; ALL-is-One/Language/Generation/Planning/response_planner.py |
| Elfogadási feltétel | Huszonegy fok munkahelyi preferencia 21°C rekordot adjon, magyar és angol kimenet azonos tartalmat őrizzen. |

## ALIZ-D57-07

**Az LLM cserélhető értelmező/megfogalmazó, identitás/auth/execution a Core szabályozott döntése marad.**

Forrás: [D57 P0056-P0063](source-text/D57.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/intent_translation.py](<../../ALL-is-One/Core/intent_translation.py>) |
| Kódmegfigyelés | AIIntentTranslator.parse kizárólag intent/target_name JSON-t fogad, három lokális műveletet és UNKNOWN-t kezel, útvonalat és extra mezőt elutasít. Nem kommunikációs aktusfelismerő. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_intent_translation.py](<../../ALL-is-One/test_intent_translation.py>) |
| Konkrét hiány | Szűk intent parser nem ad authorityt; teljes meaning pipeline nincs. |
| Célmodul | ALL-is-One/Language/Contracts/structured_meaning.py; ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Magabiztos LLM output ne kerüljön saját policy/authorization helyére. |

## ALIZ-D57-08

**Új nyelv a meglévő fogalmi világra épüljön, kulturális/idiomatikus sajátosság maradjon nyelvspecifikus.**

Forrás: [D57 P0064-P0076](source-text/D57.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs multilingual concept alignment. |
| Célmodul | ALL-is-One/Language/Multilingual/concept_alignment.py; ALL-is-One/Knowledge/Language/Common/lexical_semantics.py |
| Elfogadási feltétel | Új nyelvi csomag hozzáadásakor personal knowledge és identity azonosítói változatlanok legyenek. |

## ALIZ-D57-09

**Language, Knowledge, történeti Memory, aktuális State és Core felelőssége különüljön el kétirányú nyelvi működésben.**

Forrás: [D57 P0077-P0082](source-text/D57.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nyelvi burkolat még nem kapcsol tartós fogalmi és runtime jelentést. |
| Célmodul | ALL-is-One/Language/Contracts/structured_meaning.py; ALL-is-One/Language/Semantics/meaning_builder.py; ALL-is-One/Language/Generation/Planning/response_planner.py |
| Elfogadási feltétel | Ugyanazon tény history/state/knowledge státusza nem mosódhat össze a megfogalmazásban. |

## ALIZ-D57-10

**A curriculum minden fejezete besorolást kapjon Common/hu/referencia/morfológia/orthography/pragmatika/Core-integration közé.**

Forrás: [D57 P0083-P0090](source-text/D57.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes futtatható curriculum→package besorolás. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Minden tananyagelemhez célcsomag, schema, provenance és kompetenciateszt legyen hozzárendelve. |

## ALIZ-D58-01

**A kezdeti külső NLP használata mellett tartós saját lexikon/jelentés/morfológia/pragmatika/korrekció épüljön.**

Forrás: [D58 P0003-P0011](source-text/D58.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference és SenseReference azonosítókat ellenőriz; LanguageConceptLinkCandidate nem kanonikus jelölt, review_required=True; nincs lexikonlekérdezés vagy registry. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak hivatkozástípus és passzív domain van. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/lexical_semantics.py; ALL-is-One/Language/Input/nlp_adapters.py |
| Elfogadási feltétel | Backend eltávolítása ne törölje a saját knowledge rekordokat és provenance-t. |

## ALIZ-D58-02

**Külső elemzés saját schema-adapteren át, tudás/adat/MeaningBuilder alapokkal, majd mért kiváltással haladjon.**

Forrás: [D58 P0012-P0027](source-text/D58.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs klasszikus NLP normalizáló adapter és MeaningBuilder. |
| Célmodul | ALL-is-One/Language/Input/nlp_adapters.py; ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Core kizárólag saját szerződést lásson, ne HuSpaCy API-t vagy provider nyers objektumot. |

## ALIZ-D58-03

**Tanítási rekord eredeti mondatot, elemzést, forrás/verzió/licencet, jelentést és verificationt őrizzen, personal/global külön maradjon.**

Forrás: [D58 P0028-P0035](source-text/D58.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Learning/contracts.py](<../../ALL-is-One/Learning/contracts.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService.propose/review explicit evidenciát, reflexiót és eredetet kér; AI-only jelöltet független ellenőrzés nélkül nem fogad el. Review nem ír rekordot. LearningDomain csak nem kanonikus borítékot ad. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Generic Learning envelope nem nyelvi training record. |
| Célmodul | ALL-is-One/Language/Learning/verified_intake.py; ALL-is-One/Knowledge/Language/Common/resource_registry.py |
| Elfogadási feltétel | Automatikus annotáció initially unverified; személyes minta ne taníthasson általános magyar szabályt review nélkül. |

## ALIZ-D58-04

**MeaningBuilder referencia/sense/intent/explicit/implicit/entity/time/condition/uncertainty/provenance feladatot lásson el, execution nélkül.**

Forrás: [D58 P0036-P0039](source-text/D58.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input csak eredeti inputburkolatot és NOT_INTERPRETED StructuredMeaninget hoz létre, állítás és szemantikai elemzés nélkül. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs aktív MeaningBuilder. |
| Célmodul | ALL-is-One/Language/Semantics/meaning_builder.py; ALL-is-One/Language/Contracts/structured_meaning.py |
| Elfogadási feltétel | Összetett input minden mezőjéhez trace/evidence kapcsolódjon, ActionProposal jóváhagyás ne keletkezzen. |

## ALIZ-D58-05

**Saját részmodellek csak mérhető előnnyel, külső elemző összehasonlító referenciával és eltérés-reviewval váltsanak ki képességet.**

Forrás: [D58 P0040-P0048](source-text/D58.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs model training/shadow összehasonlítás. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Own/external eltérés ne tűnjön el; quality/latency/offline/resource előny és failure profile dokumentált legyen. |

## ALIZ-D58-06

**Kiváltás normál/hibás/ambiguous/ritka/context/risk benchmark és külön kritikus küszöb alapján történjen.**

Forrás: [D58 P0049-P0064](source-text/D58.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs capability replacement gate. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py |
| Elfogadási feltétel | Átlagpontosság javulása ne engedjen veszélyes false-positive intent regressziót; metrikák külön jelenjenek meg. |

## ALIZ-D58-07

**Hibrid local-first runtime cserélhető LLM-mel, opcionális NLP validatorral és alternatív fallbackkel őrizze saját tudást.**

Forrás: [D58 P0065-P0074](source-text/D58.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ilyen nyelvi fallback orchestration. |
| Célmodul | ALL-is-One/Language/Input/nlp_adapters.py; ALL-is-One/Language/Semantics/meaning_builder.py |
| Elfogadási feltétel | Elsődleges backend kiesésekor explicit degraded/fallback állapot, knowledge/identity változatlan. |

## ALIZ-D58-08

**Program/modell/korpusz/adatbázis licence és transzformációs lánc határozza meg az allowed_use státuszt; bizonytalan adat nem tréningexport.**

Forrás: [D58 P0075-P0079](source-text/D58.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs nyelvi license lineage és model distribution gate. |
| Célmodul | ALL-is-One/Knowledge/Language/Common/resource_registry.py; ALL-is-One/Language/Neural/candidate_pipeline.py |
| Elfogadási feltétel | VERIFY rekordból képzett adat és modell ne kerüljön terjesztési csomagba tisztázás nélkül. |

## ALIZ-D58-09

**Önfejlesztés tesztelt részleges kiváltás legyen; szükségtelen újraírás, minden külső komponens kiiktatása és öncélú nagy modell nem cél.**

Forrás: [D58 P0080-P0088](source-text/D58.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A vizsgált Language/Knowledge/Neural/Learning kód és a teljes Python-forrás szimbólumkeresése nem mutat a követelményhez működő nyelvi implementációt. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs mért nyelvi komponensértékelési pipeline. |
| Célmodul | ALL-is-One/Tests/Language/competency_package.py; ALL-is-One/Language/Input/nlp_adapters.py |
| Elfogadási feltétel | Minden kiváltási döntéshez benchmark és költség/függetlenségi indok legyen; jó külső validator megtartható. |

## ALIZ-D58-10

**Training, runtime, comparison és fallback külön architekturális út legyen saját tudás és ellenőrzött eredmény körül.**

Forrás: [D58 P0089-P0095](source-text/D58.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime.infer mindig NeuralRuntimeDisabledError hibát dob; nincs modellbetöltés, tanítás vagy inference. Kód- és tesztforrás-olvasás; futtatás nem történt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A disabled Neural és Language scaffold nem aktív négyutas rendszer. |
| Célmodul | ALL-is-One/Language/Neural/candidate_pipeline.py; ALL-is-One/Language/Learning/verified_intake.py; ALL-is-One/Language/Input/nlp_adapters.py |
| Elfogadási feltétel | Training adat ne jusson közvetlenül executionba; runtime candidate és ellenőrzött intake külön trace-et kapjon. |
