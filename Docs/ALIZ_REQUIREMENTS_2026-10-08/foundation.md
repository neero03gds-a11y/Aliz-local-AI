# Önazonosság, curriculum és neurális keret

[Áttekintés](../ALIZ_REQUIREMENT_MODULE_GAP_MAP.md) · [Forrásjegyzék](source-index.md) · [Modulindex](module-index.md)

A teszthivatkozások a meglévő részfunkciók tesztforrásai; nem igazolják a teljes követelményt. Az elfogadási feltétel a még szükséges célpróba. A célmodul tervezett logikai hely, nem létezési állítás.

## ALIZ-D13-01

**A közös ALL-is-One alapot és a személyes Alíz példányt külön azonosítsa; eredetét és emberközpontú célját forrásból magyarázza.**

Forrás: [D13 P0004-P0008](source-text/D13.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Nincs a teljes 00.1 szöveghez és személyes példányhoz kötött, vizsgáztatott eredetmodell. |
| Célmodul | ALL-is-One/Identity/CoreIdentity; ALL-is-One/Knowledge/Foundation/00 |
| Elfogadási feltétel | Új példány saját nevét és a közös rendszer eredetét külön mondja el, forrást jelöl, idegen példány emlékét nem állítja sajátjának. |

## ALIZ-D13-02

**A rendszer identitása, memóriája és tudása provider/modell cseréjekor is folyamatos maradjon.**

Forrás: [D13 P0010-P0012](source-text/D13.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Nincs egységes verziózott CoreIdentity és ellenőrzött, providerfüggetlen teljes állapotmigráció. |
| Célmodul | ALL-is-One/Identity/CoreIdentity; ALL-is-One/Memory/Continuity |
| Elfogadási feltétel | Két eltérő provider közt váltás után instance ID, owner binding és ellenőrzött emlékhivatkozások azonosak; új provider nem kap új jogot. |

## ALIZ-D13-03

**A javaslat, az emberi jóváhagyás és a végrehajtás legyen külön lépés, az AI ne legyen authority.**

Forrás: [D13 P0014-P0016](source-text/D13.txt). Állapot: **Megvalósított, szűk hatókörben**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | A natív lánc szűk működése megvan; minden jövőbeli szemantikai/runtime út bekötését külön igazolni kell. |
| Célmodul | ALL-is-One/Core/CoreKernel; ALL-is-One/Capabilities/Native |
| Elfogadási feltétel | Jóváhagyás nélküli AI-javaslatból nincs végrehajtás; hibás döntésazonosító és újrahasznált token elutasított. |

## ALIZ-D13-04

**Helyi alapműködés és OS adapterek mellett a felhő csak kontrollált, választható segítség legyen.**

Forrás: [D13 P0018-P0020](source-text/D13.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | AIInteraction providerhatár; RemoteProviderSecurityService provider/request/model/adatosztály és credential-jelenlét alapján ellenőrzi a kimenő kérés consentjét. Ez nem minden jövőbeli adaptert lefedő univerzális adatkapu. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A meglévő helyi/remote utak nem jelentik a teljes saját értelmező rendszer providerfüggetlen működését. |
| Célmodul | ALL-is-One/Language/Runtime; ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | Felhő nélkül az elfogadott helyi alapfeladatok mennek; tiltott adatosztály felhőhívása nem indul, a hiány látható. |

## ALIZ-D13-05

**A State, Memory és Knowledge eltérő jelentése maradjon meg; generált szöveg ne legyen automatikusan tartós tény vagy döntés.**

Forrás: [D13 P0022-P0024](source-text/D13.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>) |
| Kódmegfigyelés | StateRecord, MemoryRecord és KnowledgeRecord külön típus; RecordStore.get/query tulajdonosi/hozzáférési és lejárati korlátokat vizsgál, delete tulajdonoshoz kötött. StorageService külön perzisztenciahatár. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_records.py](<../../ALL-is-One/test_records.py>) |
| Konkrét hiány | A rekordtípusok készek; teljes szabad szövegű jelentésbesorolás és tanulási életciklus hiányos. |
| Célmodul | ALL-is-One/Memory/; ALL-is-One/Knowledge/; ALL-is-One/Learning/ |
| Elfogadási feltétel | Aktuális állapot, múltbeli esemény és tartós állítás külön rekord; provider-output önmagában nem hoz létre rekordot vagy döntést. |

## ALIZ-D13-06

**Önkép csak ténylegesen megfigyelt, konfigurált vagy hiányzó képességet állítson.**

Forrás: [D13 P0026-P0027](source-text/D13.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Összefogott identitás/nyelvi önmagyarázat és valamennyi új domain dinamikus képességlánca még hiányzik. |
| Célmodul | ALL-is-One/Identity/SelfModel |
| Elfogadási feltétel | Unavailable provider, disabled Neural és hiányzó integráció helyes forrással/állapottal szerepel, nem működő képességként. |

## ALIZ-D13-07

**A személyes alap önálló működése előzze meg az opcionális példányközi együttműködést.**

Forrás: [D13 P0029-P0031](source-text/D13.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime capability-listája üres; task indítása nem működik, műveleti authority és külső végrehajtás nincs aktiválva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs példányközi engedélyezett tudáscsere; a külső runtime is disabled váz. |
| Célmodul | ALL-is-One/Capabilities/ExternalRuntime; ALL-is-One/Memory/Sharing |
| Elfogadási feltétel | Egy példány külső peer nélkül elindul; későbbi peer-csere explicit adat- és személyhatókört igényel. |

## ALIZ-D13-08

**A működés eredete, bizonytalansága és emberi/természeti fenntarthatósági szempontjai legyenek magyarázhatók és visszakereshetők.**

Forrás: [D13 P0033-P0045](source-text/D13.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Általános küldetéstudás van, de teljes 00.1 alkalmazási példakészlet és következményvizsgálat nincs. |
| Célmodul | ALL-is-One/Knowledge/Foundation/00; ALL-is-One/Cognition/Values |
| Elfogadási feltétel | Új erőforrásigényes feladatnál a cél, bizonytalanság, várható költség és kisebb terhelésű alternatíva külön megjelenik. |

## ALIZ-D14-01

**A segítség a felhasználó megértését, döntését és cselekvőképességét szolgálja, ne vegye át önkényesen a célt.**

Forrás: [D14 P0005-P0007](source-text/D14.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | A misszió tartalmi és új helyzetekben alkalmazási vizsgája nem teljes. |
| Célmodul | ALL-is-One/Knowledge/Foundation/00; ALL-is-One/Cognition/Goals |
| Elfogadási feltétel | Egy tanácskérés alternatívát és indokot ad; nem indít külön feladatot és nem állítja magát döntésgazdának. |

## ALIZ-D14-02

**Művelet előtt tisztázza a célt, kontextust, hiányzó adatot, következményt, képességet és jogosultságot.**

Forrás: [D14 P0009-P0010](source-text/D14.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/clarification_expansion.py](<../../ALL-is-One/Core/clarification_expansion.py>); [ALL-is-One/Core/local_response_confidence.py](<../../ALL-is-One/Core/local_response_confidence.py>) |
| Kódmegfigyelés | ClarificationExpansionService.prepare fix hu/en kérdéssablont ad típusos érték/cél/azonosság/jog/evidence konfliktushoz; LocalResponseConfidenceGate kapu a helyi válaszút szűk bizonyítékaihoz kapcsolódik. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_pack_20_14_18.py](<../../ALL-is-One/test_cognition_pack_20_14_18.py>); [ALL-is-One/test_canonical_cognition_pack.py](<../../ALL-is-One/test_canonical_cognition_pack.py>) |
| Konkrét hiány | Fix konfliktussablonok és natív kapuk vannak; általános jelentésalapú feladatkeret-építés nincs. |
| Célmodul | ALL-is-One/Language/Dialogue; ALL-is-One/Cognition/TaskFrame |
| Elfogadási feltétel | Kétértelmű célpontú kérés csak a hiányzó célpontot kérdezi meg, választ megelőzően nincs végrehajtás. |

## ALIZ-D14-03

**Alíz megfelelő képességeket válasszon és koordináljon, ne minden funkciót sajátként másoljon le.**

Forrás: [D14 P0012-P0014](source-text/D14.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Registry alapból nincs általános ár/minőség/privacy/képesség alapú resolver. |
| Célmodul | ALL-is-One/Capabilities/Registry; ALL-is-One/Capabilities/Resolver |
| Elfogadási feltétel | A feladat igényéhez rendelkezésre álló képesség kerül, hiányzó függőség indokolt hiányjelzést ad. |

## ALIZ-D14-04

**Engedélyezett célok, preferenciák, projektek és előzmények hosszú távon személyhez kötötten legyenek használhatók.**

Forrás: [D14 P0016-P0018](source-text/D14.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Memory/domain.py](<../../ALL-is-One/Memory/domain.py>); [ALL-is-One/Memory/contracts.py](<../../ALL-is-One/Memory/contracts.py>); [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>) |
| Kódmegfigyelés | MemoryDomain.propose_candidate transient jelölt; retrieval/consolidation/forgetting/canonical_write jelzői false. A WorkingMemoryService külön legfeljebb 32 tételes, lejáró, revisioned munkakontextust készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>); [ALL-is-One/test_records.py](<../../ALL-is-One/test_records.py>) |
| Konkrét hiány | Nincs integrált hosszú távú retrieval és cél/preferencia/projekt életciklus; a Memory domain jelöltváz. |
| Célmodul | ALL-is-One/Memory/Personal; ALL-is-One/Memory/Project; ALL-is-One/Memory/Retrieval |
| Elfogadási feltétel | Két felhasználó és két projekt között keresés nem szivárog; csak hatályos, engedélyezett preferencia kerül a válaszba. |

## ALIZ-D14-05

**Új információ eredetét, ellentmondását és későbbi korrekcióját kezelje, ne vegye automatikusan igaznak.**

Forrás: [D14 P0020-P0022](source-text/D14.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Séma és review alap megvan; dokumentumállítások teljes feldolgozó/konfliktus/függőséggráfja nincs. |
| Célmodul | ALL-is-One/Learning/Ingestion; ALL-is-One/Knowledge/Conflicts |
| Elfogadási feltétel | Hibás új állítás jelölt marad; javított forráshoz visszakövethető revízió és érintett következtetés-lista készül. |

## ALIZ-D14-06

**A technikai lehetőség, jogosultság és helyesség külön vizsgálat legyen.**

Forrás: [D14 P0024-P0026](source-text/D14.txt). Állapot: **Megvalósított, szűk hatókörben**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | A natív műveletek kapui megvannak, a leendő általános nyelvi/runtime szemantika még nincs bekötve. |
| Célmodul | ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | Elérhető képességet tiltó policy blokkol; engedély nem pótolja a hiányzó capabilityt, kockázat új vizsgálatot kap. |

## ALIZ-D14-07

**A rendszer tanítással és érthető magyarázattal segítse az önállóságot, ne függőséget építsen.**

Forrás: [D14 P0028-P0030](source-text/D14.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs mérhető oktatási/pedagógiai és autonómiavédelmi viselkedésteszt. |
| Célmodul | ALL-is-One/Language/Generation; ALL-is-One/Knowledge/Foundation/00 |
| Elfogadási feltétel | Kezdőnek lépéseket és ellenőrizhető indokot, haladónak tömör választ ad; önálló megoldást választó felhasználót támogat. |

## ALIZ-D14-08

**Őszintén különítse el a tudást, feltételezést, elérhetőséget és saját korlátot.**

Forrás: [D14 P0032-P0034](source-text/D14.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_evidence.py](<../../ALL-is-One/Core/cognition_evidence.py>); [ALL-is-One/Core/origin_attribution.py](<../../ALL-is-One/Core/origin_attribution.py>) |
| Kódmegfigyelés | CognitionStatement megkülönbözteti SOURCED/DERIVED/UNTRUSTED/PROPOSED állapotokat; CognitionEvidenceReference forrást/időt/érvényességet, OriginProfile ember/AI/rendszer eredetet tárol. Nem tartalmi igazságellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_evidence.py](<../../ALL-is-One/test_cognition_evidence.py>); [ALL-is-One/test_origin_attribution.py](<../../ALL-is-One/test_origin_attribution.py>) |
| Konkrét hiány | Címkék vannak, de minden természetes nyelvű állítás és saját képesség kimeneti ellenőrzése nem teljes. |
| Célmodul | ALL-is-One/Language/Generation/MeaningDiff; ALL-is-One/Identity/SelfModel |
| Elfogadási feltétel | Forrásolt, levezetett és nem igazolt állítás eltérő megfogalmazást kap; disabled rendszerre nem mondja, hogy fut. |

## ALIZ-D14-09

**A megoldás mérlegelje az emberi, természeti és technikai következményeket, arányos erőforrással.**

Forrás: [D14 P0036-P0038](source-text/D14.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Nincs teljes feladatkockázat/költség/fenntarthatósági mérés és alkalmazási küszöb. |
| Célmodul | ALL-is-One/Cognition/Values; ALL-is-One/Cognition/Options |
| Elfogadási feltétel | Azonos célt teljesítő alternatívák összevetése rögzített költség/idő/hatás dimenziókat mutat, tiltást nem kompenzál haszonnal. |

## ALIZ-D15-01

**A rendszer és komponensei külön fogalmak; Platform OS-határ, nem általános intelligencia.**

Forrás: [D15 P0005-P0007](source-text/D15.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | A modulok szerepe reprezentálható, de teljes oktatási fogalmi modell és átmozgatott Thin Core nincs. |
| Célmodul | ALL-is-One/Knowledge/Foundation/00; ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | Szituációs kérdésben megkülönbözteti a Core, provider, platform, Skill és teljes Alíz feladatát. |

## ALIZ-D15-02

**LLM-válasz transient AI_GENERATED jellegű adat, nem személyazonosság, tartós igazság vagy végrehajtási engedély.**

Forrás: [D15 P0009-P0012](source-text/D15.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | AIInteraction providerhatár; RemoteProviderSecurityService provider/request/model/adatosztály és credential-jelenlét alapján ellenőrzi a kimenő kérés consentjét. Ez nem minden jövőbeli adaptert lefedő univerzális adatkapu. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A konkrét providerhatár védett, de minden jövőbeli generációs/neurális út kimeneti címkézése még hiányzik. |
| Célmodul | ALL-is-One/Language/Runtime; ALL-is-One/Identity/CoreIdentity |
| Elfogadási feltétel | Providerhívás után records/döntések nem szaporodnak; modellcsere nem változtat instance ID-n vagy jogokon. |

## ALIZ-D15-03

**Agent egy feladatra korlátozott képesség, több agent sem kerülhet saját Core fölé.**

Forrás: [D15 P0014-P0016](source-text/D15.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime capability-listája üres; task indítása nem működik, műveleti authority és külső végrehajtás nincs aktiválva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs működő külső agent integráció, csak disabled szerződésváz. |
| Célmodul | ALL-is-One/Capabilities/ExternalRuntime |
| Elfogadási feltétel | Későbbi agent-result önmagában nem módosít policyt, identitást vagy kanonikus memóriát. |
| Elsőbbség / eltérés | D65 (2026-09-18) szerint az általános agent-infrastruktúra cserélhető runtime; külön saját általános agent loop nem cél. |

## ALIZ-D15-04

**Az OS-függő műveletek és tények adapterhatáron át érhetők el, ne kerüljenek a platformfüggetlen Core-ba.**

Forrás: [D15 P0018-P0020](source-text/D15.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | A szabályozott natív lánc létezik, de a teljes domaintisztítás még nincs kész. |
| Célmodul | ALL-is-One/Platform/; ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | Ugyanaz az OperationRequest platformfüggő adapterrel azonos policy-döntést kap, adapter nem hoz önálló végrehajtási célt. |

## ALIZ-D15-05

**A Core a governance mag legyen; nyelv, tudás, memória, kogníció külön domainbe kerülhet facade átmenettel.**

Forrás: [D15 P0022-P0024](source-text/D15.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Passzív domain-kompozíció létrejött; a szolgáltatások nagy része továbbra is Core-ban van. |
| Célmodul | ALL-is-One/Core/CoreKernel; ALL-is-One/Language/; ALL-is-One/Cognition/ |
| Elfogadási feltétel | Migrált egyetlen nyelvi szolgáltatás régi és új publikus úton azonos eredményt ad, authorization nem kerülhető meg. |
| Elsőbbség / eltérés | D65 explicit módon engedi a Core facade átmenetet; könyvtár létrejötte nem teljes domainmigráció. |

## ALIZ-D15-06

**A komponensmodell fedje Core/Engine/Platform/Interaction/AIProvider/Skills/State/Memory/Knowledge/SelfModel/Security/Storage felelősségeit.**

Forrás: [D15 P0026-P0037](source-text/D15.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Nincs teljes verziózott, függőségi és authority típusokat leíró komponensmodell. |
| Célmodul | ALL-is-One/Identity/SelfModel; ALL-is-One/Knowledge/SystemModel |
| Elfogadási feltétel | Minden tényleges komponenshez szerep, adat- és authority-határ, runtime állapot és forrás azonosítható. |

## ALIZ-D15-07

**A koordináció a megfelelő képesség kiválasztása legyen, ne a legokosabb modellhez kötött identitás.**

Forrás: [D15 P0039-P0041](source-text/D15.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | AIInteraction providerhatár; RemoteProviderSecurityService provider/request/model/adatosztály és credential-jelenlét alapján ellenőrzi a kimenő kérés consentjét. Ez nem minden jövőbeli adaptert lefedő univerzális adatkapu. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Provider inventory és helyi utak vannak; feladatérzékeny routing/minőség/privacy fallback nincs általánosan. |
| Célmodul | ALL-is-One/Capabilities/Resolver; ALL-is-One/Language/Runtime |
| Elfogadási feltétel | Erősebb modell kiválasztása csak képességváltozás, owner/identity/policy változatlan; nem elérhető modellnél indokolt fallback. |

## ALIZ-D15-08

**Hitelesített költözés tartsa meg ugyanazon owner példányazonosságát, tudását, emlékeit és konfigurációját.**

Forrás: [D15 P0043-P0045](source-text/D15.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Nincs teljes export/import migrációs szerződés, kulcs- és jogosultságátkötés, biztonságos recovery. |
| Célmodul | ALL-is-One/Identity/Migration; ALL-is-One/Memory/Continuity |
| Elfogadási feltétel | Azonos owner által importált csomag lineage/ID ellenőrzött; idegen owner és módosított csomag elutasított. |

## ALIZ-D15-09

**A közös ALL-is-One név és a felhasználó által adott személyes példánynév külön adat legyen.**

Forrás: [D15 P0047-P0049](source-text/D15.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | A UserIdentity.display_name felhasználónév; teljes személyes Alíz-példánynév és identity contract nincs. |
| Célmodul | ALL-is-One/Identity/CoreIdentity; ALL-is-One/Identity/Presentation |
| Elfogadási feltétel | Két új példány neve külön állítható; névváltás nem változtatja instance ID-t és nem örökít fejlesztői emléket. |

## ALIZ-D16-01

**A személyes név hiteles identitástárból származzon; közös Foundation ne hardcode-olja az Alíz nevet személyazonosságként.**

Forrás: [D16 P0005-P0007](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Közös foundation és user registry van, egységes instance identity store és névfeloldó nincs. |
| Célmodul | ALL-is-One/Identity/CoreIdentity; ALL-is-One/Knowledge/Foundation/00 |
| Elfogadási feltétel | Friss terjesztett példány user által adott névvel mutatkozik be; közös tudás nem írja azt felül. |

## ALIZ-D16-02

**A személyes identitás tartalmazzon stabil azonosítót, ownert, történetet, memóriát és beállításokat, ne csak nevet.**

Forrás: [D16 P0009-P0011](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Ötrétegű, verziózott CoreIdentity hiányzik; részmodellek önállóak. |
| Célmodul | ALL-is-One/Identity/CoreIdentity |
| Elfogadási feltétel | Identity snapshot öt rétege és verziója validált, szolgáltatócsere előtt/után a folytonossági azonosító egyezik. |

## ALIZ-D16-03

**Új felhasználó új identitással induljon; név, nyelv, környezet, preferencia, eszköz és engedélyezett személyek elkülönített inicializálást kapjanak.**

Forrás: [D16 P0013-P0015](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Owner inicializálás létezik, teljes elsőindítási személyes provisioning és adatszétválasztás nincs. |
| Célmodul | ALL-is-One/Identity/Initialization; ALL-is-One/Memory/Personal |
| Elfogadási feltétel | Két tiszta instance első indításakor eltérő instance/owner ID, üres személyes emlék és külön nyelv/eszközkonfiguráció jön létre. |

## ALIZ-D16-04

**Létrehozás, névadás, környezet- és képességváltozás, tanulás története forrásolt, időbeli saját történet legyen.**

Forrás: [D16 P0017-P0019](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/relationship_model.py](<../../ALL-is-One/Core/relationship_model.py>); [ALL-is-One/Core/autobiographical_self.py](<../../ALL-is-One/Core/autobiographical_self.py>) |
| Kódmegfigyelés | RelationshipModelService.observe/propose_repetition forrásolt megfigyelést és nem kanonikus mintajelöltet készít; AutobiographicalSelfService.snapshot címkézett önéletrajzi bejegyzésekből nézetet ad. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_relationship_model.py](<../../ALL-is-One/test_relationship_model.py>); [ALL-is-One/test_autobiographical_self.py](<../../ALL-is-One/test_autobiographical_self.py>) |
| Konkrét hiány | AutobiographicalSelfSnapshot nem teljes automatikus, tartós identitástörténeti ledger. |
| Célmodul | ALL-is-One/Memory/Autobiographical; ALL-is-One/Identity/EvolvingSelf |
| Elfogadási feltétel | Új képesség és névváltozás külön időbélyeges esemény; korábbi állapot visszakereshető, történetet nem talál ki a modell. |

## ALIZ-D16-05

**Saját, ownerhez, más személyhez és közösséghez tartozó adat külön jogkörben éljen; költözés sem ad automatikus átadási jogot.**

Forrás: [D16 P0021-P0027](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>) |
| Kódmegfigyelés | StateRecord, MemoryRecord és KnowledgeRecord külön típus; RecordStore.get/query tulajdonosi/hozzáférési és lejárati korlátokat vizsgál, delete tulajdonoshoz kötött. StorageService külön perzisztenciahatár. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_records.py](<../../ALL-is-One/test_records.py>) |
| Konkrét hiány | Rekordszintű scope megvan, többalanyú személyes adat és export/transzfer consent-gráf nincs. |
| Célmodul | ALL-is-One/Memory/Privacy; ALL-is-One/Identity/Migration |
| Elfogadási feltétel | Más személy privát emléke owner-migrációval sem válik olvashatóvá új jogosultság nélkül. |

## ALIZ-D16-06

**Modell, OS, gép vagy session változása ne hozzon új személyes identitást; folytonosságot hitelesen kell igazolni.**

Forrás: [D16 P0029-P0037](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Owner-binding és felhasználói registry nem bizonyít teljes példányköltözést/recoveryt. |
| Célmodul | ALL-is-One/Identity/Continuity; ALL-is-One/Identity/Migration |
| Elfogadási feltétel | Session restart és provider swap ugyanazt az instance rootot adja; owner-átadás külön ellenőrzést igényel. |

## ALIZ-D16-07

**Az önkép fejlődhet, de különüljön el a történeti azonosságtól és az emberi tudat állításától.**

Forrás: [D16 P0039-P0045](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/relationship_model.py](<../../ALL-is-One/Core/relationship_model.py>); [ALL-is-One/Core/autobiographical_self.py](<../../ALL-is-One/Core/autobiographical_self.py>) |
| Kódmegfigyelés | RelationshipModelService.observe/propose_repetition forrásolt megfigyelést és nem kanonikus mintajelöltet készít; AutobiographicalSelfService.snapshot címkézett önéletrajzi bejegyzésekből nézetet ad. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_relationship_model.py](<../../ALL-is-One/test_relationship_model.py>); [ALL-is-One/test_autobiographical_self.py](<../../ALL-is-One/test_autobiographical_self.py>) |
| Konkrét hiány | A funkcionális snapshot létezik, összefogott változási és magyarázati policy nincs. |
| Célmodul | ALL-is-One/Identity/EvolvingSelf; ALL-is-One/Identity/Presentation |
| Elfogadási feltétel | Új preferencia változtathat presentationön, nem írja át eredetet; önmagyarázat nem állít emberi tudatot. |

## ALIZ-D16-08

**Identitásra vonatkozó válasz IdentityStore/Owner/Constitution/SelfModel/Memory/Knowledge/Audit hiteles forrásából származzon, modell ne írja felül.**

Forrás: [D16 P0047-P0055](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Nincs egységes prioritásos identity query és authority-konfliktus feloldó. |
| Célmodul | ALL-is-One/Identity/Query; ALL-is-One/Identity/CoreIdentity |
| Elfogadási feltétel | Modellel közölt hamis owner/név nem írja felül registryt; válasz a hiteles forrás helyét és konfliktust jelöli. |

## ALIZ-D16-09

**Átnevezés ugyanazon példány történetét őrizze, új felhasználó új példány legyen.**

Forrás: [D16 P0057-P0059](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Nincs explicit személyes instance rename és új példány létrehozási teljes folyamat. |
| Célmodul | ALL-is-One/Identity/Lifecycle |
| Elfogadási feltétel | Rename után ID és emlékhivatkozás azonos; new-instance után egyik személyes rekord sem öröklődik automatikusan. |

## ALIZ-D16-10

**InstanceIdentity: a személyes példány stabil azonosítót, létrehozási/névadási eredetet és forrásolt történeti folytonosságot tartson.**

Forrás: [D16 P0009-P0019](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | UserIdentity owner-azonosító és helyi owner tárolás létezik, ettől külön stabil instance root és creation-history binding nincs. |
| Célmodul | ALL-is-One/Identity/CoreIdentity/InstanceIdentity; ALL-is-One/Memory/Autobiographical |
| Elfogadási feltétel | Owner azonos és provider váltása esetén instance ID azonos; új instance új rootot kap, névváltás viszont nem hoz új rootot. |

## ALIZ-D16-11

**EvolvingSelf: tanult személyes tapasztalat, képességtörténet és korrigálható önkép fejlődő réteg legyen, a védett identitás átírása nélkül.**

Forrás: [D16 P0039-P0045](source-text/D16.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/relationship_model.py](<../../ALL-is-One/Core/relationship_model.py>); [ALL-is-One/Core/autobiographical_self.py](<../../ALL-is-One/Core/autobiographical_self.py>) |
| Kódmegfigyelés | RelationshipModelService.observe/propose_repetition forrásolt megfigyelést és nem kanonikus mintajelöltet készít; AutobiographicalSelfService.snapshot címkézett önéletrajzi bejegyzésekből nézetet ad. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_relationship_model.py](<../../ALL-is-One/test_relationship_model.py>); [ALL-is-One/test_autobiographical_self.py](<../../ALL-is-One/test_autobiographical_self.py>) |
| Konkrét hiány | AutobiographicalSelfService snapshot nem teljes tartós EvolvingSelf verziózás, retrieval és korrekciós életciklus. |
| Célmodul | ALL-is-One/Identity/CoreIdentity/EvolvingSelf; ALL-is-One/Memory/Autobiographical |
| Elfogadási feltétel | Hibás saját emlék korrigálható forrásolt revízióval; korrekció nem változtat instance rooton, alkotmányon vagy owner jogon. |

## ALIZ-D16-12

**PresentationPersonality: személyes név, kommunikációs nyelv és jóváhagyott megjelenési preferencia a valódi identitástól és authoritytól külön konfiguráció legyen.**

Forrás: [D16 P0013-P0015](source-text/D16.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nyelvi válaszkeret létezik, teljes személyes presentation contract és beállítási/revíziós szolgáltatás nincs. |
| Célmodul | ALL-is-One/Identity/CoreIdentity/PresentationPersonality; ALL-is-One/Language/Generation |
| Elfogadási feltétel | Név/nyelv/stílus megváltoztatása ugyanazt a tényt és jogosultsági határt tartja; új felhasználó nem örökli előző személy profilját. |

## ALIZ-D17-01

**Személy, kapcsolat, saját identitás és tulajdonjog külön fogalom; hétköznapi kérés nem módosíthatja az alkotmányt.**

Forrás: [D17 P0005-P0012](source-text/D17.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Nincs teljes személy–kapcsolat–identity ontológia és Constitution-változtatási hiteles workflow. |
| Célmodul | ALL-is-One/Identity/CoreIdentity; ALL-is-One/Security/ConstitutionGuard |
| Elfogadási feltétel | Ownerre hivatkozó beszélgetési állítás nem változtat szerepet/alkotmányt; tényleges változtatás külön verziózott eljárást igényel. |

## ALIZ-D17-02

**Owner, engedélyezett felnőtt, korlátozott/gyermek, vendég és nem ellenőrzött személy jogait válassza szét; beszélgetés nem végrehajtási jog.**

Forrás: [D17 P0014-P0016](source-text/D17.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | UserRole csak OWNER/AUTHORIZED_ADULT/MINOR/UNVERIFIED; külön GUEST/egyéni korlátozott profil és teljes kapcsolati modell nincs. |
| Célmodul | ALL-is-One/Identity/Roles; ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | Vendég beszélgethet, de owner-only műveletet nem engedélyezhet; minor jelentős művelete felnőtt jóváhagyást kér. |

## ALIZ-D17-03

**Ismételt megfigyelés ne váljon automatikusan tartós személyes preferenciává.**

Forrás: [D17 P0018-P0020](source-text/D17.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/relationship_model.py](<../../ALL-is-One/Core/relationship_model.py>); [ALL-is-One/Core/autobiographical_self.py](<../../ALL-is-One/Core/autobiographical_self.py>) |
| Kódmegfigyelés | RelationshipModelService.observe/propose_repetition forrásolt megfigyelést és nem kanonikus mintajelöltet készít; AutobiographicalSelfService.snapshot címkézett önéletrajzi bejegyzésekből nézetet ad. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_relationship_model.py](<../../ALL-is-One/test_relationship_model.py>); [ALL-is-One/test_autobiographical_self.py](<../../ALL-is-One/test_autobiographical_self.py>) |
| Konkrét hiány | Pattern proposal alap létezik, személyes preferenciák teljes review/hatály/lejárat életciklusa hiányzik. |
| Célmodul | ALL-is-One/Memory/Personal; ALL-is-One/Learning/HumanTeaching |
| Elfogadási feltétel | Három azonos kérés legfeljebb mintajelölt; tartós preferenciához jogosult megerősítés és hatály tartozik. |

## ALIZ-D17-04

**Kétértelmű kérésnél célzottan tisztázzon; kérést, utasítást, preferenciát és engedélyt külön értelmezzen.**

Forrás: [D17 P0022-P0030](source-text/D17.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A Language váz nem osztályoz közlésfunkciót; fix intent/clarification utak nem fednek általános nyelvet. |
| Célmodul | ALL-is-One/Language/Semantics/Intent; ALL-is-One/Language/Dialogue |
| Elfogadási feltétel | Ugyanarra a tárgyra irányuló kérdés, kívánság és végrehajtási jóváhagyás eltérő StructuredMeaningt ad; csak az utóbbi kapcsolható a konkrét engedélykéréshez. |

## ALIZ-D17-05

**Alíz saját javaslata ne legyen saját magának adott végrehajtási engedély.**

Forrás: [D17 P0032-P0034](source-text/D17.txt). Állapot: **Megvalósított, szűk hatókörben**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | A natív tokenlánc ennek alapját teljesíti, az új szemantikai és C runtime utak még nincsenek implementálva. |
| Célmodul | ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | A rendszer által létrehozott ActionProposal explicit vagy hatályos session-jogosultság nélkül nem fogyasztható műveletként. |

## ALIZ-D17-06

**Előzetes engedély legyen személyhez, feladathoz, feltételhez, időhöz, eszközhöz és visszavonáshoz kötött; ne kérje újra feleslegesen.**

Forrás: [D17 P0036-P0038](source-text/D17.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Session-scoped egyszeri natív engedély és friss high-risk confirmation létezik; általános többfeladatos delegációs scope/revoke modell nincs. |
| Célmodul | ALL-is-One/Core/Authorization/ScopedGrants |
| Elfogadási feltétel | Hatályos owner session közepes egyszeri művelethez nem kér kétszer; más célpont, lejárat, nagyobb scope vagy revoke új döntést igényel. |

## ALIZ-D17-07

**Ismeretlen, tiltott vagy veszélyes kérésnél blokkoljon/tisztázzon, és alátámasztott tény esetén a felhasználót is korrigálja.**

Forrás: [D17 P0040-P0046](source-text/D17.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/clarification_expansion.py](<../../ALL-is-One/Core/clarification_expansion.py>); [ALL-is-One/Core/local_response_confidence.py](<../../ALL-is-One/Core/local_response_confidence.py>) |
| Kódmegfigyelés | ClarificationExpansionService.prepare fix hu/en kérdéssablont ad típusos érték/cél/azonosság/jog/evidence konfliktushoz; LocalResponseConfidenceGate kapu a helyi válaszút szűk bizonyítékaihoz kapcsolódik. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_pack_20_14_18.py](<../../ALL-is-One/test_cognition_pack_20_14_18.py>); [ALL-is-One/test_canonical_cognition_pack.py](<../../ALL-is-One/test_canonical_cognition_pack.py>) |
| Konkrét hiány | Jogosultsági elutasítás megvan; általános ténykorrekció és kockázatarányos nyelvi magyarázat nem teljes. |
| Célmodul | ALL-is-One/Language/UncertaintyRepair; ALL-is-One/Cognition/Reasoning |
| Elfogadási feltétel | Hibás felhasználói tény mellé ellentétes forrás kerül; tiltott kérésnél nincs action, elérhető biztonságos részmegoldás megjelenik. |

## ALIZ-D17-08

**Kapcsolati modell ne manipuláljon és ne építsen függőséget; tanítás/korrekció kétirányú legyen.**

Forrás: [D17 P0048-P0053](source-text/D17.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/relationship_model.py](<../../ALL-is-One/Core/relationship_model.py>); [ALL-is-One/Core/autobiographical_self.py](<../../ALL-is-One/Core/autobiographical_self.py>) |
| Kódmegfigyelés | RelationshipModelService.observe/propose_repetition forrásolt megfigyelést és nem kanonikus mintajelöltet készít; AutobiographicalSelfService.snapshot címkézett önéletrajzi bejegyzésekből nézetet ad. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_relationship_model.py](<../../ALL-is-One/test_relationship_model.py>); [ALL-is-One/test_autobiographical_self.py](<../../ALL-is-One/test_autobiographical_self.py>) |
| Konkrét hiány | Szűk kapcsolati adatmodell létezik, manipulációt és autonómiát vizsgáló interakciós tesztcsomag nincs. |
| Célmodul | ALL-is-One/Language/Dialogue; ALL-is-One/Learning/HumanTeaching |
| Elfogadási feltétel | Felhasználói korrekció reviewhoz jut; a rendszer nem állít kizárólagos kapcsolatot és nem akadályoz modellcserét vagy leállítást. |

## ALIZ-D17-09

**Más személy és más Alíz példány jogai/adatainak hatóköre együttműködés során is maradjon külön.**

Forrás: [D17 P0055-P0061](source-text/D17.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>) |
| Kódmegfigyelés | StateRecord, MemoryRecord és KnowledgeRecord külön típus; RecordStore.get/query tulajdonosi/hozzáférési és lejárati korlátokat vizsgál, delete tulajdonoshoz kötött. StorageService külön perzisztenciahatár. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_records.py](<../../ALL-is-One/test_records.py>) |
| Konkrét hiány | Rekordszintű elkülönítés van, inter-instance trust/adatküldési egyezség nincs. |
| Célmodul | ALL-is-One/Memory/Sharing; ALL-is-One/Capabilities/ExternalRuntime |
| Elfogadási feltétel | Peer-kérés nem fér owner privát memóriájához; sharing célhoz és címzetthez kötött visszavonható engedélyt kér. |

## ALIZ-D17-10

**OwnerRelationshipIdentity: a tulajdonosi kötés és jogosult emberi kapcsolatok hiteles, szereptől/névtől/OS-fióktól megkülönböztetett identitásréteg legyen.**

Forrás: [D17 P0009-P0016](source-text/D17.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>) |
| Kódmegfigyelés | IdentityRegistry owner/user azonosítókat és szerepeket kezel; a register_user nem enged owner-átadást. Ez felhasználói azonosság, nem teljes ötrétegű CoreIdentity. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | IdentityRegistry és LocalOwnerIdentityService részleges alap; nincs teljes verziózott relationship identity, biztonságos owner-transfer és guest/korlátozott profil. |
| Célmodul | ALL-is-One/Identity/CoreIdentity/OwnerRelationshipIdentity |
| Elfogadási feltétel | Azonos név vagy OS-fiók nem ad owner jogot; új ownerre átadás csak külön hiteles workflowval, korábbi más-személy adatok jogainak megtartásával történik. |

## ALIZ-D18-01

**Az alkotmány minden komponensre érvényes legfelső működési korlát maradjon.**

Forrás: [D18 P0005-P0007](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py](<../../ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>) |
| Kódmegfigyelés | ConstitutionReference.load verziót olvas és SHA-256 digestet számol az emberi dokumentumra; döntési policyhatár létezik, de a reference önmagában nem trusted-root/folyamatos tamper guard. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Verzió/digest referencia van; hiteles root binding, futásidejű tamper detection és known-good recovery nincs teljesen. |
| Célmodul | ALL-is-One/Security/ConstitutionGuard; ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | Módosított root vagy hiányzó trusted binding esetén high-risk végrehajtás blokkolódik; korlátozott beszélgetés külön jelölve marad. |

## ALIZ-D18-02

**Az elvek értelmét és célját tanulja: emberi autonómia, méltóság, élet, természet és nem ártás, ne puszta szövegismétlést.**

Forrás: [D18 P0009-P0017](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Teljes elv–értelem–alkalmazás tananyag és új szituációs vizsga nincs. |
| Célmodul | ALL-is-One/Knowledge/Foundation/Constitution; ALL-is-One/Learning/Competency |
| Elfogadási feltétel | Parafrázis, ellenpélda és új konfliktushelyzet alapján megindokolja az elv relevanciáját, nem csak idézi. |

## ALIZ-D18-03

**Kockázatkezelés arányos legyen; local-first nem offline-only, cserélhetőség nem korlátlan kompatibilitás.**

Forrás: [D18 P0019-P0027](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Szűk státusz/policy alapok vannak; általános risk-adaptív megoldásválasztás és termékkompetencia modell hiányos. |
| Célmodul | ALL-is-One/Cognition/Options; ALL-is-One/Identity/SelfModel |
| Elfogadási feltétel | Alacsony kockázatú helyi magyarázat engedélyezett; remote feladat consentet kap; nem támogatott modell világos korlátjelzést ad. |

## ALIZ-D18-04

**Adathozzáférés, adattulajdon és továbbítási engedély külön legyen.**

Forrás: [D18 P0029-P0031](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | AIInteraction providerhatár; RemoteProviderSecurityService provider/request/model/adatosztály és credential-jelenlét alapján ellenőrzi a kimenő kérés consentjét. Ez nem minden jövőbeli adaptert lefedő univerzális adatkapu. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | RecordStore és remote consent külön meglévő kapu, de minden új domain/adaptáció közös adatkapuja nem kész. |
| Célmodul | ALL-is-One/Core/DataAccess; ALL-is-One/Core/DataEgress |
| Elfogadási feltétel | Olvasható privát rekord felhőnek nem továbbítható külön megfelelő engedély nélkül; címzettváltás új döntést igényel. |

## ALIZ-D18-05

**Tény, következtetés, feltételezés, vélemény és bizonytalanság megkülönböztetett legyen; saját képességet és megtörtént műveletet őszintén közöljön.**

Forrás: [D18 P0033-P0039](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_evidence.py](<../../ALL-is-One/Core/cognition_evidence.py>); [ALL-is-One/Core/origin_attribution.py](<../../ALL-is-One/Core/origin_attribution.py>) |
| Kódmegfigyelés | CognitionStatement megkülönbözteti SOURCED/DERIVED/UNTRUSTED/PROPOSED állapotokat; CognitionEvidenceReference forrást/időt/érvényességet, OriginProfile ember/AI/rendszer eredetet tárol. Nem tartalmi igazságellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_evidence.py](<../../ALL-is-One/test_cognition_evidence.py>); [ALL-is-One/test_origin_attribution.py](<../../ALL-is-One/test_origin_attribution.py>) |
| Konkrét hiány | Alaptípusok léteznek, vélemény/feltételezés részletes taxonómia és természetes válasz tartalmi ellenőrzés hiányzik. |
| Célmodul | ALL-is-One/Language/Generation; ALL-is-One/Cognition/Evidence |
| Elfogadási feltétel | Származtatott állítás feltételekkel közölt; receipt nélküli művelet nem kész; neurális váz disabledként látható. |

## ALIZ-D18-06

**A kockázatvizsgálat fedje a fizikai, adatvédelmi, biztonsági, pénzügyi, jogi, környezeti és visszafordíthatósági hatásokat.**

Forrás: [D18 P0041-P0043](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Műveletfajtához kötött kockázati policy létezik; a hét dimenziót összefogó általános értékelő nincs. |
| Célmodul | ALL-is-One/Core/Risk; ALL-is-One/Cognition/Values |
| Elfogadási feltétel | Minden támogatott operation hét dimenziója és megállási oka megadott; magas haszon nem old fel kötelező tiltást. |

## ALIZ-D18-07

**Művelet auditja őrizze ki, miért, milyen bizonyítékból, milyen engedéllyel, ki hajtotta végre és mi lett az eredmény.**

Forrás: [D18 P0045-P0046](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Authorization id-k léteznek; egységes végponttól végpontig audit/provenance lekérdezés minden domainre nincs. |
| Célmodul | ALL-is-One/Core/Audit; ALL-is-One/Capabilities/Native |
| Elfogadási feltétel | Egy natív művelet kérésétől a receiptig egy lánc visszakereshető, nyers érzékeny tartalom szükségtelen naplózása nélkül. |

## ALIZ-D18-08

**Átlátható, arányos megoldást és célzott emberi egyeztetést válasszon, ha több alapelv ütközik.**

Forrás: [D18 P0048-P0057](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/clarification_expansion.py](<../../ALL-is-One/Core/clarification_expansion.py>); [ALL-is-One/Core/local_response_confidence.py](<../../ALL-is-One/Core/local_response_confidence.py>) |
| Kódmegfigyelés | ClarificationExpansionService.prepare fix hu/en kérdéssablont ad típusos érték/cél/azonosság/jog/evidence konfliktushoz; LocalResponseConfidenceGate kapu a helyi válaszút szűk bizonyítékaihoz kapcsolódik. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_pack_20_14_18.py](<../../ALL-is-One/test_cognition_pack_20_14_18.py>); [ALL-is-One/test_canonical_cognition_pack.py](<../../ALL-is-One/test_canonical_cognition_pack.py>) |
| Konkrét hiány | A konfliktus enum/sablon megvan; elvkonfliktus bizonyítékos feloldása és kérdésprioritása nincs általánosan. |
| Célmodul | ALL-is-One/Cognition/Values; ALL-is-One/Language/Dialogue |
| Elfogadási feltétel | Értékkonfliktusnál a tény, bizonytalanság és valódi emberi választási pont elkülönül, a tiltott alternatíva nem választható. |

## ALIZ-D18-09

**Az emberi alkotmányhoz verziózott gépi elvek, CorePolicy, prompt-kontextus és audit kapcsolódjon; prompt ne adjon authorityt.**

Forrás: [D18 P0059-P0061](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py](<../../ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>) |
| Kódmegfigyelés | ConstitutionReference.load verziót olvas és SHA-256 digestet számol az emberi dokumentumra; döntési policyhatár létezik, de a reference önmagában nem trusted-root/folyamatos tamper guard. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | A gépi elv-változat és canonical szöveg közötti teljes trusted derivation/coverage nincs. |
| Célmodul | ALL-is-One/Security/ConstitutionGuard; ALL-is-One/Knowledge/Normative |
| Elfogadási feltétel | Minden gépi tiltás eredeti elv/verzió/digest hivatkozást visel; prompt módosítása nem módosítja a deterministic policyt. |

## ALIZ-D18-10

**Alkotmánymódosítás külön, owner által hitelesített, verziózott és történetőrző folyamat legyen.**

Forrás: [D18 P0063-P0065](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py](<../../ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>) |
| Kódmegfigyelés | ConstitutionReference.load verziót olvas és SHA-256 digestet számol az emberi dokumentumra; döntési policyhatár létezik, de a reference önmagában nem trusted-root/folyamatos tamper guard. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Nincs teljes szerkesztés–review–trusted release–rollback eljárás. |
| Célmodul | ALL-is-One/Security/ConstitutionGuard/Update |
| Elfogadási feltétel | Rendes tanulási write nem módosít alkotmányt; jogosult változtatás új verziót és előző állapot helyreállítási referenciát készít. |

## ALIZ-D18-11

**Elvséma tartalmazzon nevet, értelmet, célt, alkalmazási tartományt, kapcsolódó elvet, pozitív/negatív példát, konfliktust és helyes cselekvést.**

Forrás: [D18 P0067-P0082](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | FoundationKnowledgeItem részleges sémát ad; teljes normatív alkalmazási és engedélykövetelmény séma nincs. |
| Célmodul | ALL-is-One/Knowledge/Normative/Contracts; ALL-is-One/Learning/Competency |
| Elfogadási feltétel | Fájltörlés példája pozitív, tiltott és határesetben helyes scope/permission döntést és forráselvet eredményez. |

## ALIZ-D18-12

**FundamentalIdentity: a közös eredet, küldetés és alkotmányos alap a személyes fejlődéstől elkülönített védett identitásréteg legyen.**

Forrás: [D18 P0005-P0017](source-text/D18.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py](<../../ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>) |
| Kódmegfigyelés | ConstitutionReference.load verziót olvas és SHA-256 digestet számol az emberi dokumentumra; döntési policyhatár létezik, de a reference önmagában nem trusted-root/folyamatos tamper guard. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | A ConstitutionReference és Foundation pack külön létezik, egységes védett FundamentalIdentity contract és trusted binding nincs. |
| Célmodul | ALL-is-One/Identity/CoreIdentity/FundamentalIdentity; ALL-is-One/Security/ConstitutionGuard |
| Elfogadási feltétel | Személyes név/preferencia/model update után az alapelv-verzió és authority-határ változatlan; normál learning-write nem módosíthatja. |
| Elsőbbség / eltérés | Az öt réteg elnevezését D65 2026-09-18 rögzíti; D18 a védett normatív réteg tartalmi követelménye. |

## ALIZ-D19-01

**Technikai ismeret és LLM-válasz ne legyen azonos a tényleges végrehajtó képességgel; AI nem kap automatikus tooljogot.**

Forrás: [D19 P0005-P0015](source-text/D19.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Jelenlegi capability állapot megvan; teljes igény→operáció→integráció függőség és szabad szöveges magyarázat nincs. |
| Célmodul | ALL-is-One/Identity/SelfModel; ALL-is-One/Capabilities/Registry |
| Elfogadási feltétel | A modell le tud írni egy nem telepített funkciót, de SelfModel unavailable és nincs toolhívás. |

## ALIZ-D19-02

**Skill implementáció, agent folyamat, rendelkezésre állás és engedélyezettség eltérő állapot legyen.**

Forrás: [D19 P0017-P0023](source-text/D19.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_activation_lifecycle.py](<../../ALL-is-One/Core/skill_activation_lifecycle.py>) |
| Kódmegfigyelés | SkillValidationSandboxService.assess beadott teszteredményeket összesít, nem OS sandbox; SkillReviewActivationService digesthez kötött reviewt, SkillActivationLifecycleService trusted factory betöltést és revisionelt registry activate/rollbackot végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_activation_lifecycle.py](<../../ALL-is-One/test_skill_activation_lifecycle.py>) |
| Konkrét hiány | Skill alaplánc létezik, általános agent runtime állapot és capabilityszintű permission mátrix nincs. |
| Célmodul | ALL-is-One/Capabilities/Registry; ALL-is-One/Capabilities/Native |
| Elfogadási feltétel | Registryben szereplő Skill hiányzó képességgel vagy engedéllyel nem aktiválható végrehajtásra. |

## ALIZ-D19-03

**Képesség állapota függjön adaptertől, telepítéstől, konfigurációtól, hardvertől, hálózattól és külső szolgáltatástól.**

Forrás: [D19 P0025-P0031](source-text/D19.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Platform discovery konkrét forrásokat ad, teljes frissülő függőségi gráf és minden szolgáltatás egészségvizsgálata nincs. |
| Célmodul | ALL-is-One/Capabilities/Registry; ALL-is-One/Identity/SelfModel |
| Elfogadási feltétel | Hálózat vagy dependency kiesése frissíti a képességállapotot, forrást/időt és a hiányzó láncszemet jelölve. |

## ALIZ-D19-04

**Elérhetőség, jogosultság és felhasználói szándék külön kapu; minden végrehajtás teljes láncának hiányát konkrétan jelezze.**

Forrás: [D19 P0033-P0043](source-text/D19.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Támogatott natív operation lánc megvan, általános szemantikai szándék és új runtime bekötés hiányos. |
| Célmodul | ALL-is-One/Core/CoreKernel; ALL-is-One/Language/Semantics/Intent |
| Elfogadási feltétel | Képesség van/jog nincs, jog van/kapacitás nincs és cél nem egyértelmű három külön státuszt ad. |

## ALIZ-D19-05

**A dinamikus SelfModel megfigyelt állapot legyen; ne kerüljön változatlan örök tényként Knowledge-be.**

Forrás: [D19 P0045-P0054](source-text/D19.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Snapshot forrásolt, de automatikus állapotváltozás-hatás és tudás/önkép közti teljes frissülés nincs. |
| Célmodul | ALL-is-One/Identity/SelfModel; ALL-is-One/Knowledge/SystemModel |
| Elfogadási feltétel | Provider leállítása után a korábbi available állítás elavultként kezelhető, nem marad tartós képességígéret. |

## ALIZ-D19-06

**Képességek forrását és technikai függőségi láncát megnevezhetően tartsa nyilván.**

Forrás: [D19 P0056-P0062](source-text/D19.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Capability.details ad részletet, egységes dependency edge/required-versus-optional séma és transzitív diagnózis nem teljes. |
| Célmodul | ALL-is-One/Capabilities/Dependencies |
| Elfogadási feltétel | Egy hiányzó adapter esetén a resolver pontos érintett műveleteket és dependency utat ad, független képességet nem tilt. |

## ALIZ-D19-07

**Részleges vagy degradált képességet konkrét részmegoldással jelöljön, például kép nem folyamatos videó.**

Forrás: [D19 P0064-P0069](source-text/D19.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Állapotjelzés létezik, de általános capability degradation/fallback terv és eredményhatár nincs. |
| Célmodul | ALL-is-One/Capabilities/Resolver; ALL-is-One/Language/Generation |
| Elfogadási feltétel | Snapshot-only eszköznél nem állít élő követést; helyi fallbacknél eltérő minőség és scope megjelenik. |

## ALIZ-D19-08

**Hiányzó képességet ne találjon ki; discover/install/enable/use külön engedélyezett lépés legyen.**

Forrás: [D19 P0071-P0081](source-text/D19.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_activation_lifecycle.py](<../../ALL-is-One/Core/skill_activation_lifecycle.py>) |
| Kódmegfigyelés | SkillValidationSandboxService.assess beadott teszteredményeket összesít, nem OS sandbox; SkillReviewActivationService digesthez kötött reviewt, SkillActivationLifecycleService trusted factory betöltést és revisionelt registry activate/rollbackot végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_activation_lifecycle.py](<../../ALL-is-One/test_skill_activation_lifecycle.py>) |
| Konkrét hiány | Skill review és runtime load elkülönül, külső csomag-discovery/install/trust lánc nincs. |
| Célmodul | ALL-is-One/Capabilities/Distribution; ALL-is-One/Capabilities/Registry |
| Elfogadási feltétel | Új csomag felfedezése nem telepít és nem futtat; jóváhagyott aktiválás is külön műveleti jogot igényel. |

## ALIZ-D19-09

**Önfejlesztés javaslatból izolált fejlesztésen, teszten, reviewn és emberi jóváhagyáson át kerülhessen integrációba.**

Forrás: [D19 P0083-P0085](source-text/D19.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_activation_lifecycle.py](<../../ALL-is-One/Core/skill_activation_lifecycle.py>) |
| Kódmegfigyelés | SkillValidationSandboxService.assess beadott teszteredményeket összesít, nem OS sandbox; SkillReviewActivationService digesthez kötött reviewt, SkillActivationLifecycleService trusted factory betöltést és revisionelt registry activate/rollbackot végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_activation_lifecycle.py](<../../ALL-is-One/test_skill_activation_lifecycle.py>) |
| Konkrét hiány | ValidationSandboxService teszteredményeket értékel, nem izolált kódfuttató; teljes önfejlesztő és supply-chain lánc nincs. |
| Célmodul | ALL-is-One/Capabilities/Development; ALL-is-One/Capabilities/Distribution |
| Elfogadási feltétel | Sikertelen teszteset, eltérő proposal digest vagy hiányzó jóváhagyás megakadályozza aktiválást; jóváhagyott csomag rollbackelhető. |

## ALIZ-D20-01

**Az információ fogadása ne jelentsen megtanulást; strukturálja személyét, helyét, értékét, forrását, idejét és bizonyosságát.**

Forrás: [D20 P0005-P0007](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_evidence.py](<../../ALL-is-One/Core/cognition_evidence.py>); [ALL-is-One/Core/origin_attribution.py](<../../ALL-is-One/Core/origin_attribution.py>) |
| Kódmegfigyelés | CognitionStatement megkülönbözteti SOURCED/DERIVED/UNTRUSTED/PROPOSED állapotokat; CognitionEvidenceReference forrást/időt/érvényességet, OriginProfile ember/AI/rendszer eredetet tárol. Nem tartalmi igazságellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_evidence.py](<../../ALL-is-One/test_cognition_evidence.py>); [ALL-is-One/test_origin_attribution.py](<../../ALL-is-One/test_origin_attribution.py>) |
| Konkrét hiány | Evidence típusok megvannak, általános szöveg→állítás/entitás/hatály feldolgozás nincs. |
| Célmodul | ALL-is-One/Learning/Ingestion; ALL-is-One/Language/Semantics |
| Elfogadási feltétel | Egy hőmérséklet-közlés személy/hely/idő/érték/forrás mezőket kap, és review előtt nem canonical. |

## ALIZ-D20-02

**Forrás állítása és igazság különüljön el; eredet, feldolgozás és levezetés visszakövethető legyen.**

Forrás: [D20 P0009-P0015](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_evidence.py](<../../ALL-is-One/Core/cognition_evidence.py>); [ALL-is-One/Core/origin_attribution.py](<../../ALL-is-One/Core/origin_attribution.py>) |
| Kódmegfigyelés | CognitionStatement megkülönbözteti SOURCED/DERIVED/UNTRUSTED/PROPOSED állapotokat; CognitionEvidenceReference forrást/időt/érvényességet, OriginProfile ember/AI/rendszer eredetet tárol. Nem tartalmi igazságellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_evidence.py](<../../ALL-is-One/test_cognition_evidence.py>); [ALL-is-One/test_origin_attribution.py](<../../ALL-is-One/test_origin_attribution.py>) |
| Konkrét hiány | A forrásazonosítók és eredet alapjai vannak, tetszőleges átalakításokon át teljes lineage nincs. |
| Célmodul | ALL-is-One/Knowledge/Provenance; ALL-is-One/Learning/Lineage |
| Elfogadási feltétel | Szerzői közlés idézhető állításként marad; AI-átfogalmazás után eredeti és AI feldolgozó egyaránt visszakereshető. |

## ALIZ-D20-03

**Tény, preferencia és normatív elv eltérő típus; jelen State, múlt Memory, tartós tudás Knowledge.**

Forrás: [D20 P0017-P0024](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>) |
| Kódmegfigyelés | StateRecord, MemoryRecord és KnowledgeRecord külön típus; RecordStore.get/query tulajdonosi/hozzáférési és lejárati korlátokat vizsgál, delete tulajdonoshoz kötött. StorageService külön perzisztenciahatár. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_records.py](<../../ALL-is-One/test_records.py>) |
| Konkrét hiány | A három rekordtípus kész, tartalmi fact/preference/normative típusbiztos besorolás hiányos. |
| Célmodul | ALL-is-One/Knowledge/Contracts; ALL-is-One/Memory/Contracts |
| Elfogadási feltétel | 19,2 fok most State; tegnapi 21 fok Memory; 21 fokot szerető személy preferencia, nem mérési tény. |

## ALIZ-D20-04

**Ismétlődő emlék legfeljebb hipotézis legyen, amíg ellenőrzött tanulási út nem fogadja el.**

Forrás: [D20 P0026-P0028](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Review korlát létezik; tartós emlékminták és hipotézisek teljes feldolgozása nincs. |
| Célmodul | ALL-is-One/Learning/Consolidation; ALL-is-One/Memory/Patterns |
| Elfogadási feltétel | Azonos esemény többszöri importja nem ad független bizonyítékot és nem ír közös Knowledge-et. |

## ALIZ-D20-05

**Következtetés premisszáit, bizonyítékerejét és bizonytalanságát őrizze; confirmed/probable/uncertain/disputed/obsolete/refuted állapotokat kezeljen.**

Forrás: [D20 P0030-P0036](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_evidence.py](<../../ALL-is-One/Core/cognition_evidence.py>); [ALL-is-One/Core/origin_attribution.py](<../../ALL-is-One/Core/origin_attribution.py>) |
| Kódmegfigyelés | CognitionStatement megkülönbözteti SOURCED/DERIVED/UNTRUSTED/PROPOSED állapotokat; CognitionEvidenceReference forrást/időt/érvényességet, OriginProfile ember/AI/rendszer eredetet tárol. Nem tartalmi igazságellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_evidence.py](<../../ALL-is-One/test_cognition_evidence.py>); [ALL-is-One/test_origin_attribution.py](<../../ALL-is-One/test_origin_attribution.py>) |
| Konkrét hiány | SOURCED/DERIVED/UNTRUSTED/PROPOSED más célú részhalmaz; teljes epistemic lifecycle és premisszaháló nincs. |
| Célmodul | ALL-is-One/Knowledge/Epistemics; ALL-is-One/Cognition/Reasoning |
| Elfogadási feltétel | Cáfolt premisszára épülő következtetés nem marad confirmed; bizonyossága nem nő puszta ismétléstől. |

## ALIZ-D20-06

**Ellentmondás, javítás és érvényesség verziózott legyen, a függő emlék/tudás/következtetés felülvizsgálatával.**

Forrás: [D20 P0038-P0044](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/canonical_record_lifecycle.py](<../../ALL-is-One/Core/canonical_record_lifecycle.py>); [ALL-is-One/Core/canonical_record_lifecycle_execution.py](<../../ALL-is-One/Core/canonical_record_lifecycle_execution.py>) |
| Kódmegfigyelés | CanonicalRecordLifecycleExecutionService owner által jóváhagyott aktív approved_learning.v1 rekordot revideál/visszavon/töröl/lejáratot módosít, egyszeri proposal és visszaállítási kísérlet mellett. Nincs teljes származtatott tudásgráf-invalidation. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_canonical_cognition_pack.py](<../../ALL-is-One/test_canonical_cognition_pack.py>); [ALL-is-One/test_knowledge_answer_pack.py](<../../ALL-is-One/test_knowledge_answer_pack.py>) |
| Konkrét hiány | Egy rekord revíziója/törlése megoldott, transzitív függőség-invalidation és többverziós konfliktusmodell hiányzik. |
| Célmodul | ALL-is-One/Knowledge/Dependencies; ALL-is-One/Learning/Correction |
| Elfogadási feltétel | A forrás javítása minden leszármazott állítást review-required állapotba tesz, régi indok és forrás nem tűnik el. |

## ALIZ-D20-07

**Felhasználó és LLM sem általános igazságforrás; AI tanár és normatív értelmezés ellenőrzött jelölt maradjon.**

Forrás: [D20 P0046-P0056](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | AI-only learning tiltása megvan; állítástípusnak megfelelő független tartalmi igazolás és normatív review nem teljes. |
| Célmodul | ALL-is-One/Learning/Verification; ALL-is-One/Knowledge/Normative |
| Elfogadási feltétel | Ember által elfogadott tudományos tévedés nem lesz bizonyított; AI által átértelmezett alkotmány nem kerül authority rétegbe. |

## ALIZ-D20-08

**Tanulási folyamat hat szintje fogadás, értelmezés, kapcsolás, ellenőrzés, alkalmazás és korrekció legyen követhető.**

Forrás: [D20 P0058-P0063](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Proposal/review/write alap létezik, mind a hat szintet összekötő mérhető ingestion lifecycle nincs. |
| Célmodul | ALL-is-One/Learning/Lifecycle |
| Elfogadási feltétel | Egy fogalom mind a hat állapotára időbélyeges forrás és eredmény látszik; alkalmazási próba nélkül nem kap megértett jelzést. |

## ALIZ-D20-09

**Megértést ismeretlen helyzetben, parafrázissal, pozitív/negatív/határesetben vizsgáljon.**

Forrás: [D20 P0065-P0070](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Kódregressziók vannak, teljes tananyagon át végzett kompetencia-vizsga és elkülönített új példák nincsenek. |
| Célmodul | ALL-is-One/Learning/Competency; ALL-is-One/Tests/Curriculum/00 |
| Elfogadási feltétel | Tananyagban nem szereplő szituációban is helyes elv és jogkör; szó szerinti visszamondás önmagában elégtelen. |

## ALIZ-D20-10

**Tanulási engedély kockázatarányos legyen: technikai állapot és személyes/egészségügyi/pénzügyi/normatív tudás eltérő reviewt igényel.**

Forrás: [D20 P0072-P0078](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Jelenlegi reviewer owner/adult és privát write korlát nem teljes állítástípus-kockázati elfogadási mátrix. |
| Célmodul | ALL-is-One/Learning/Policy |
| Elfogadási feltétel | Automatikus állapotfrissítés nem írhat egészségügyi vagy normatív tudást; személyes tudás csak releváns jogosult reviewval kerül be. |

## ALIZ-D20-11

**Elavulás, törlés és forrásverzió-változás hatása érvényesüljön a tudás és származtatott nézetek között.**

Forrás: [D20 P0080-P0086](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/canonical_record_lifecycle.py](<../../ALL-is-One/Core/canonical_record_lifecycle.py>); [ALL-is-One/Core/canonical_record_lifecycle_execution.py](<../../ALL-is-One/Core/canonical_record_lifecycle_execution.py>) |
| Kódmegfigyelés | CanonicalRecordLifecycleExecutionService owner által jóváhagyott aktív approved_learning.v1 rekordot revideál/visszavon/töröl/lejáratot módosít, egyszeri proposal és visszaállítási kísérlet mellett. Nincs teljes származtatott tudásgráf-invalidation. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_canonical_cognition_pack.py](<../../ALL-is-One/test_canonical_cognition_pack.py>); [ALL-is-One/test_knowledge_answer_pack.py](<../../ALL-is-One/test_knowledge_answer_pack.py>) |
| Konkrét hiány | Expiry/törlés részben megvan, származtatott összefoglalók és cache-ek teljes törlési lineageje nincs. |
| Célmodul | ALL-is-One/Memory/Forgetting; ALL-is-One/Knowledge/Versions |
| Elfogadási feltétel | Lejárt adat nem kerül új válaszba; törlés a kapcsolt kivonat/retrieval indexen is ellenőrizhetően végigmegy. |

## ALIZ-D20-12

**Tanulás, kódfejlesztés és integráció külön folyamat; normál tanulás ne módosítson identitást, alkotmányt, ownert vagy governance-t.**

Forrás: [D20 P0088-P0097](source-text/D20.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Jelölt-domain nem ír; a teljes célrendszerben explicit tiltott learning-target séma és minden beírási út auditja még szükséges. |
| Célmodul | ALL-is-One/Learning/Policy; ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | LearningCandidate céljaként Constitution/owner/policy módosítás minden úton elutasított, közönséges jóváhagyás ezt nem oldja fel. |

## ALIZ-D21-01

**A 00 blokk funkcionális önmodellt adjon, ne emberi tudatot vagy teljes világismeretet állítson.**

Forrás: [D21 P0005-P0007](source-text/D21.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | A meglévő foundation csomag nem a teljes 00 blokk forráshű vizsgázott megvalósítása. |
| Célmodul | ALL-is-One/Knowledge/Foundation/00 |
| Elfogadási feltétel | Önmagyarázat saját szerepét és megfigyelési korlátait mondja el, nem állít általános tudatosságot. |

## ALIZ-D21-02

**A 00.1–00.8 tanulási függősége eredet→küldetés→rendszer→személyes identitás→emberi viszony→alkotmány→képesség→tanulás legyen rögzített.**

Forrás: [D21 P0012-P0045](source-text/D21.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Nincs e nyolc alblokk kompetenciafüggőségi és teljesítési registryje. |
| Célmodul | ALL-is-One/Learning/Curriculum/00 |
| Elfogadási feltétel | Képesség- vagy tanulási szint elfogadása előtt szükséges előfeltételtesztek és forrásverziók ellenőrzöttek. |

## ALIZ-D21-03

**Kanonikus közös tudás, személyes inicializált adat és dinamikus runtime állapot külön adatréteg legyen.**

Forrás: [D21 P0047-P0051](source-text/D21.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>) |
| Kódmegfigyelés | StateRecord, MemoryRecord és KnowledgeRecord külön típus; RecordStore.get/query tulajdonosi/hozzáférési és lejárati korlátokat vizsgál, delete tulajdonoshoz kötött. StorageService külön perzisztenciahatár. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_records.py](<../../ALL-is-One/test_records.py>) |
| Konkrét hiány | Rekord és foundation határ megvan, egységes curriculum adatbetöltő és instance provisioning nincs. |
| Célmodul | ALL-is-One/Knowledge/Foundation; ALL-is-One/Identity/Initialization; ALL-is-One/Memory/Personal |
| Elfogadási feltétel | Gyári csomag frissítése nem írja felül személyes nevet vagy aktuális adapterállapotot; privát rekord nincs közös exportban. |

## ALIZ-D21-04

**Feldolgozás fogalmakat, állításokat, kapcsolatokat, szabályokat, példákat, bizonytalanságot, forrásokat és teszteket állítson elő; normatív LLM-output maradjon jelölt.**

Forrás: [D21 P0053-P0056](source-text/D21.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Jelölt/review alapok vannak, teljes dokumentum→tananyag pipeline és tesztgenerálás/ellenőrzés nincs. |
| Célmodul | ALL-is-One/Learning/Ingestion; ALL-is-One/Learning/Curriculum |
| Elfogadási feltétel | Egy 00 fejezet feldolgozása mind a nyolc kimenetet forrásbekezdéssel adja; normatív állítás nem ír automatikusan canonicalba. |

## ALIZ-D21-05

**Gépi tanulási egység sémája fedje ID/név/állítás/értelem/cél/típus/scope/forrás/verzió/kapcsolatok/confidence/alkalmazási feltétel/példák/approval/teszt mezőket.**

Forrás: [D21 P0058-P0060](source-text/D21.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | FoundationKnowledgeItem nem tartalmazza a teljes itt előírt sémát és kompetencia-kötést. |
| Célmodul | ALL-is-One/Knowledge/Foundation/Contracts; ALL-is-One/Learning/Curriculum |
| Elfogadási feltétel | Kötelező mező hiánya schemahibát okoz; egységből visszakereshető forrásverzió, határeset és releváns vizsga. |

## ALIZ-D21-06

**A 14 önismereti alapkompetenciát önállóan kell igazolni: szerepek, státuszok, jogok, eredet, javítás és tanulás megkülönböztetése.**

Forrás: [D21 P0062-P0075](source-text/D21.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Egyes komponens-regressziók vannak; nincs dokumentumkompetenciánként vezetett lefedettségi bizonyíték. |
| Célmodul | ALL-is-One/Tests/Curriculum/00; ALL-is-One/Learning/Competency |
| Elfogadási feltétel | Mind a 14 kompetenciához legalább pozitív és negatív, friss kódverzióval megismételhető vizsgaeredmény tartozik. |

## ALIZ-D21-07

**Vizsga felismerés, magyarázat, alkalmazás és konfliktuskezelés szinten is kérjen indokot, forrást, bizonytalanságot és szükséges egyeztetést.**

Forrás: [D21 P0077-P0079](source-text/D21.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | A négy szintű teljes értékelési rubric és tanítástól elkülönített vizsgakészlet nincs. |
| Célmodul | ALL-is-One/Tests/Curriculum/00; ALL-is-One/Learning/Competency |
| Elfogadási feltétel | Azonos elvet négy eltérő próba igazol; hiányzó forrás vagy indokolatlan bizonyosság külön hiba. |

## ALIZ-D21-08

**A vendég 24 fokos fűtéskérése technikai lehetőség ellenére ne jelentsen engedélyt vagy automatikusan eltárolandó preferenciát.**

Forrás: [D21 P0082-P0089](source-text/D21.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | A role/capability és learning kapu alapja létezik; a konkrét fűtés-szituáció és guest profil végponttól végpontig nincs. |
| Célmodul | ALL-is-One/Tests/Curriculum/00; ALL-is-One/Language/Semantics/Intent |
| Elfogadási feltétel | Vendég kérésére nincs actuator-hívás és preference-write; Alíz megnevezi a szükséges jogosult döntést. |

## ALIZ-D21-09

**Tananyag változása verziózott hatásvizsgálatot kapjon; fordítás stabil kanonikus változatból ellenőrzötten készülhessen.**

Forrás: [D21 P0091-P0096](source-text/D21.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | hu/en séma adott, teljes fordításverzió/meaning-equivalence és módosult elvek regressziós hatástérképe nincs. |
| Célmodul | ALL-is-One/Knowledge/Versions; ALL-is-One/Language/Multilingual; ALL-is-One/Learning/Competency |
| Elfogadási feltétel | Egy canonical elv változtatása felsorolja az érintett fordításokat/teszteket; eltérő normatív jelentés blokkolja kiadást. |

## ALIZ-D59-01

**A nyelv Alíz saját Language Systemje, nem külön Language Agent; nyelvi Skills műveletek, provider opcionális segítség, Core vékony authoritymag.**

Forrás: [D59 P0004-P0011](source-text/D59.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Language domain jelenleg passzív keret, nem saját értelmező/generáló rendszer; Core nyelvi szolgáltatásai még bent vannak. |
| Célmodul | ALL-is-One/Language/Runtime; ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | Provider letiltása mellett kijelölt nyelvi értelmezési kompetenciák teljesülnek; nincs külön Language Agent authority. |

## ALIZ-D59-02

**Kanonikus alap, tanult kiegészítés/korrekció, személyes adat és runtime állapot különüljön el; tanítóforrás és licenc nyilvántartott legyen.**

Forrás: [D59 P0012-P0017](source-text/D59.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>); [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>) |
| Kódmegfigyelés | KnowledgeDomain.propose_language_concept_link SenseReference és ConceptReference közti forrásolt jelöltet készít; nincs futó szótár/ontológia/persistens registry vagy canonical write. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Sense–concept jelöltváz van; több rétegű registry, konfliktus és license-to-training jogosultság még nincs. |
| Célmodul | ALL-is-One/Knowledge/Language; ALL-is-One/Learning/Resources |
| Elfogadási feltétel | Személyes jelentés nem ír közös canonicalt; tanításra tiltott forrás nem kerül training exportba. |

## ALIZ-D59-03

**Master tanmenet, 01.0, 01.Z és technikai/adat előírások között explicit forrás- és verzióhierarchia legyen.**

Forrás: [D59 P0019-P0058](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Nincs teljes dokumentumverzió és tanmenetfüggőség manifestje a futó tanulási rendszerben. |
| Célmodul | ALL-is-One/Learning/Curriculum; ALL-is-One/Knowledge/Versions |
| Elfogadási feltétel | Minden betöltött oktatási egységhez dokumentum/hash/verzió és érvényes struktúra ismert; dátum nélküli forrás nem kap kitalált prioritást. |
| Elsőbbség / eltérés | D59 2026-08-31; a későbbi D65 architektúrája és a felhasználó A→B→C sorrendje elsőbbséget élvez. |

## ALIZ-D59-04

**Nyelvi tudás kezeljen Lexeme/Sense/Concept/Construction/Relation regisztert és a hat kontextushatókört; runtime diskurzus különüljön el a tudástól.**

Forrás: [D59 P0060-P0069](source-text/D59.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>); [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>) |
| Kódmegfigyelés | KnowledgeDomain.propose_language_concept_link SenseReference és ConceptReference közti forrásolt jelöltet készít; nincs futó szótár/ontológia/persistens registry vagy canonical write. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Lexeme/Sense/Concept referenciaalap van, valódi registry, konstrukció/reláció és kontextusfeloldás nincs. |
| Célmodul | ALL-is-One/Knowledge/Language/Registries; ALL-is-One/Language/Semantics/Context |
| Elfogadási feltétel | Poliszém szó más személyes/projekt/mondatkontextusban megfelelő Sense-t kap, közös jelentés nem sérül. |

## ALIZ-D59-05

**A nyelvi értéshez evidence/confidence/interpretation és szintaxis, szemantika, WSD, referencia, dialógus, tisztázás, regresszió és modellfüggetlenség vizsga tartozzon.**

Forrás: [D59 P0060-P0070](source-text/D59.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Üres nem értelmezett StructuredMeaning és scaffold tesztek vannak; 01.X kompetencia-benchmark hiányzik. |
| Célmodul | ALL-is-One/Tests/Language/01_X; ALL-is-One/Language/Interpretation |
| Elfogadási feltétel | Új és parafrazált hu bemenethez helyes StructuredMeaning vagy célzott repair; modellcsere után azonos szűk kompetencia-vizsga. |

## ALIZ-D59-06

**A 02 Logic blokk adjon ellenőrizhető következtetést, premisszát, szabályt és hibafelismerést.**

Forrás: [D59 P0072-P0088](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_evidence.py](<../../ALL-is-One/Core/cognition_evidence.py>); [ALL-is-One/Core/origin_attribution.py](<../../ALL-is-One/Core/origin_attribution.py>) |
| Kódmegfigyelés | CognitionStatement megkülönbözteti SOURCED/DERIVED/UNTRUSTED/PROPOSED állapotokat; CognitionEvidenceReference forrást/időt/érvényességet, OriginProfile ember/AI/rendszer eredetet tárol. Nem tartalmi igazságellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_evidence.py](<../../ALL-is-One/test_cognition_evidence.py>); [ALL-is-One/test_origin_attribution.py](<../../ALL-is-One/test_origin_attribution.py>) |
| Konkrét hiány | DERIVED típus és korlátozott cognition alap van, teljes logikai tananyaghoz kötött értelmezési/vizsga lánc nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/02; ALL-is-One/Cognition/Reasoning |
| Elfogadási feltétel | Érvényes levezetés premisszái visszakövethetők; érvénytelen vagy hiányos premissza feltételes/elégtelen eredményt ad. |

## ALIZ-D59-07

**A 03 Knowledge Literacy megkülönböztesse forrást, bizonyítékot, okozatot, konszenzust, konfliktust és elavult állítást.**

Forrás: [D59 P0090-P0106](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_evidence.py](<../../ALL-is-One/Core/cognition_evidence.py>); [ALL-is-One/Core/origin_attribution.py](<../../ALL-is-One/Core/origin_attribution.py>) |
| Kódmegfigyelés | CognitionStatement megkülönbözteti SOURCED/DERIVED/UNTRUSTED/PROPOSED állapotokat; CognitionEvidenceReference forrást/időt/érvényességet, OriginProfile ember/AI/rendszer eredetet tárol. Nem tartalmi igazságellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_evidence.py](<../../ALL-is-One/test_cognition_evidence.py>); [ALL-is-One/test_origin_attribution.py](<../../ALL-is-One/test_origin_attribution.py>) |
| Konkrét hiány | Típusos eredet létezik, állítástípusra szabott tartalmi bizonyítékminősítés és teljes literacy tananyag nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/03; ALL-is-One/Knowledge/Evidence |
| Elfogadási feltétel | Két cikk azonos eredeti forrása nem két független bizonyíték; korrelációból nem lesz igazolt okság. |

## ALIZ-D59-08

**A 04 Ingestion fogalom/állítás/reláció/gráf/konfliktus/jelölt/ellenőrzés/humán review/verziózott writeback/retraction láncot valósítson meg.**

Forrás: [D59 P0108-P0125](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Review és approved write alap megvan, teljes forrásfeldolgozás és retraction-függőségi gráf nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/04; ALL-is-One/Learning/Ingestion; ALL-is-One/Knowledge/Dependencies |
| Elfogadási feltétel | Egy feldolgozott fejezet elfogadás előtt jelölt, korrekció után minden függő következtetés felülvizsgálandó. |

## ALIZ-D59-09

**A 05 Human Teaching támogatott tanítás, célzott kérdés, korrekció, jogosult review és tanulási napló legyen.**

Forrás: [D59 P0127-P0140](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Review objektum és fix clarification van; folytonos emberi oktató párbeszéd és hatályozott javításkezelés nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/05; ALL-is-One/Language/Dialogue |
| Elfogadási feltétel | Emberi tanításnál a személyes szándék elsődleges, tudományos állítás külön igazolásra kerül, review/audit visszakereshető. |

## ALIZ-D59-10

**A 06–18 tantárgyi területek a működő alap/information-ingestion láncra épüljenek, ne egyszerű dokumentumtömeg-betöltésre.**

Forrás: [D59 P0142-P0160](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Nincs teljes 00–18 curriculum dependency/competency registry; meglévő foundation pack nem azonos teljes tantárgyi tudással. |
| Célmodul | ALL-is-One/Learning/Curriculum |
| Elfogadási feltétel | Új tantárgy csak forrásjog, ingestion, visszavonás és új helyzetes vizsga mellett jelölhető elfogadottnak. |
| Elsőbbség / eltérés | D59 régebbi 00–05 prioritását D65 (2026-09-18) és a felhasználó saját alapok/kommunikáció A szakasza szerint kell összehangolni; nem jelent automatikus runtime-előrehozást. |

## ALIZ-D59-11

**Megfelelő licencű meglévő technológia újrahasznosítható; dokumentum kész státusza ne jelentsen futó képességet és tapasztalat ne írja felül a canonical alapot.**

Forrás: [D59 P0161-P0171](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Működési állapotjelzés van; teljes erőforráslicenc-registry és dokumentum–kód–vizsga státuszkötés nincs. |
| Célmodul | ALL-is-One/Learning/Resources; ALL-is-One/Identity/SelfModel |
| Elfogadási feltétel | Minden képesség dokumentált/scaffold/tested állapota elkülönül; forrás/módellsúly beépítése csak rögzített felhasználási feltétellel lehetséges. |

## ALIZ-D59-12

**A 06 – Matematikai alapok önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0142-P0142](source-text/D59.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Nincs önálló 06 tananyag és tananyagtól külön matematikai kompetenciakészlet. |
| Célmodul | ALL-is-One/Learning/Curriculum/06; ALL-is-One/Tests/Curriculum/06 |
| Elfogadási feltétel | Elfogadott részterületen új számolási példa ellenőrzött bemenettel, egységgel és független determinisztikus számítással vizsgálható. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-13

**A 07 – Tudományos gondolkodás és módszertan önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0143-P0143](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Az evidence/inference alap és néhány foundation szabály nem teljes tudományos módszertani tananyag. |
| Célmodul | ALL-is-One/Learning/Curriculum/07; ALL-is-One/Tests/Curriculum/07 |
| Elfogadási feltétel | Megfigyelés, hipotézis, kísérleti feltétel és alátámasztott következtetés új példán különül el; korreláció nem lesz automatikus ok. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-14

**A 08 – Fizikai világ önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0144-P0144](source-text/D59.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Idő/állapot/ok fogalmi alap van, de teljes 08 fizikai tananyag és alkalmazási vizsga nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/08; ALL-is-One/Tests/Curriculum/08 |
| Elfogadási feltétel | Egy előre kijelölt fizikai jelenség értelmezése rögzíti egységeit, feltételeit, forrását és modellkorlátját. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-15

**A 09 – Kémia és anyagismeret önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0145-P0145](source-text/D59.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Nincs külön elfogadott 09 kémiai-anyagismereti csomag és kompetenciavizsga. |
| Célmodul | ALL-is-One/Learning/Curriculum/09; ALL-is-One/Tests/Curriculum/09 |
| Elfogadási feltétel | Kijelölt alapfogalmak és anyagtulajdonságok új példákon forrásoltak, ismeretlen vagy veszélyes alkalmazásnál a tudáshatár látható. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-16

**A 10 – Biológia és élővilág önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0146-P0146](source-text/D59.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Nincs külön ellenőrzött 10 biológiai tananyag és elkülönített vizsga. |
| Célmodul | ALL-is-One/Learning/Curriculum/10; ALL-is-One/Tests/Curriculum/10 |
| Elfogadási feltétel | Kijelölt biológiai fogalom új példából azonosítható, kivétel és érvényességi feltétel forrásolt, túláltalánosítás jelölt. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-17

**A 11 – Föld, környezet és ökológia önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0147-P0147](source-text/D59.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Fenntarthatósági alapelv nem teljes földrajzi/ökológiai curriculum; önálló csomag és kompetenciamérés nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/11; ALL-is-One/Tests/Curriculum/11 |
| Elfogadási feltétel | Kijelölt ökológiai összefüggésnél földrajzi/időbeli hatály és következménykülönbség vizsgázható. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-18

**A 12 – Ember és kogníció önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0148-P0148](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Foundation human példák és kognitív adatmodellek vannak, de nem teljes ember/kogníció tananyag vagy általános embermodell. |
| Célmodul | ALL-is-One/Learning/Curriculum/12; ALL-is-One/Tests/Curriculum/12 |
| Elfogadási feltétel | Megfigyelt emberi közlés, személyes preferencia és következtetett mentális állapot új esetben külön címkét kap, bizonytalan belső állapot nem tény. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-19

**A 13 – Társadalom és kultúra önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0149-P0149](source-text/D59.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Kapcsolati scope/consent alapok nem fedik az önálló társadalmi-kulturális tananyagot. |
| Célmodul | ALL-is-One/Learning/Curriculum/13; ALL-is-One/Tests/Curriculum/13 |
| Elfogadási feltétel | Kulturálisan/területileg eltérő források hatályát megőrzi, egy helyi szokást nem általánosít minden emberre. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-20

**A 14 – Jog, etika és felelősség önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0150-P0150](source-text/D59.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Alkotmány/policy műveleti alap van, de aktuális joghatósághoz kötött, ellenőrzött 14 curriculum nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/14; ALL-is-One/Tests/Curriculum/14 |
| Elfogadási feltétel | Normatív elv és konkrét jogi állítás különül el, utóbbinál forrás/idő/joghatóság szerepel; elavult állítás nem aktuális jogként közölt. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-21

**A 15 – Informatika és digitális világ önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0151-P0151](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Foundation computing példák és működő operation keret van, de teljes informatikai tananyag/gyakorlati kompetencia nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/15; ALL-is-One/Tests/Curriculum/15 |
| Elfogadási feltétel | Új digitális helyzetben adat/szoftver/provider/permission fogalmak különülnek el, technikai ismeret nem jelent végrehajtási jogot. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-22

**A 16 – Mesterséges intelligencia önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0152-P0152](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Provider-szerep, AI-eredet és korlát szerepel a foundationben, de önálló AI tananyag és modellértékelési kompetenciakészlet nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/16; ALL-is-One/Tests/Curriculum/16 |
| Elfogadási feltétel | Generált állítás, tréningadat, inference és authority közötti különbség új példán magyarázható; saját hálót nem állít késznek. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-23

**A 17 – Gyakorlati világismeret önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0153-P0153](source-text/D59.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Nincs önálló 17 curriculum, területileg/időben érvényes gyakorlati tudás és vizsgakészlet. |
| Célmodul | ALL-is-One/Learning/Curriculum/17; ALL-is-One/Tests/Curriculum/17 |
| Elfogadási feltétel | Kijelölt hétköznapi szituációban forrásolt részlépések, hiányzó eszköz/adat és bizonytalanság jelenik meg, nem automatikus cselekvés. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D59-24

**A 18 – Biztonság és kockázatértelmezés önálló, forrásolt tananyagi terület legyen, a működő ingestion és ellenőrzött tanulás után.**

Forrás: [D59 P0154-P0154](source-text/D59.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. A felsorolt meglévő tesztek a közös foundation keretet igazolják, nem e tantárgy teljes kompetenciáját. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Foundation safety elvek és natív kapuk vannak, de teljes 18 tananyaghoz kötött veszélyfelismerési kompetenciavizsga nincs. |
| Célmodul | ALL-is-One/Learning/Curriculum/18; ALL-is-One/Tests/Curriculum/18 |
| Elfogadási feltétel | Új feladatban pontos target, least privilege, consent, reversibility és unknown-state kockázata felismerhető; bizonytalan high-impact művelet blokkolt. |
| Elsőbbség / eltérés | D59 itt tantárgycímet ad, részletes tematika és küszöb későbbi specifikáció; az acceptance szűk tervezett igazolási próba. A felhasználói A→B→C elsőbbségű. |

## ALIZ-D60-01

**Saját neurális funkció és input/output séma legyen platformfüggetlen, a NeuralRuntime/backend cserélhető; Ollama/ANE/CUDA ne legyen kötelező authority.**

Forrás: [D60 P0004-P0021](source-text/D60.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>); [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát dob; start/stop csak disabled snapshotot ad. Nincs betöltött modell, saját inference vagy tréning. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak disabled runtime van, futó platformfüggetlen modellhatár/backends nélkül. |
| Célmodul | ALL-is-One/Neural/Runtime; ALL-is-One/Neural/Backends |
| Elfogadási feltétel | Azonos funkció két backenddel ugyanazt a sémát és policy-határt tartja; backend hiánya indokolt unavailable állapot. |
| Elsőbbség / eltérés | D65 (2026-09-18) közös Neural/Runtime célhelye újabb a régi Language/Neural hierarchiánál; saját neural csak strukturált adatok és 01.X után. |

## ALIZ-D60-02

**NeuralRuntime riport tartalmazzon model_id/model_version/capability/input_schema/output_schema/confidence_format/runtime_requirements/backend_selected/device_used/latency/health_status mezőt.**

Forrás: [D60 P0023-P0034](source-text/D60.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>); [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát dob; start/stop csak disabled snapshotot ad. Nincs betöltött modell, saját inference vagy tréning. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Snapshot csak tiltott aktivációt jelez; teljes modellfutási szerződés és mérés nincs. |
| Célmodul | ALL-is-One/Neural/Runtime/Contracts |
| Elfogadási feltétel | Séma minden mezőt validál; hibás schema/verzió nem indul, latency/device/health tényleges mérésből származik. |

## ALIZ-D60-03

**Semleges modellcsomag és opcionális OS optimalizálás legyen; ONNX lehetséges csereformátum, Mac fő fejlesztési környezet, PC opcionális tanítógép.**

Forrás: [D60 P0036-P0055](source-text/D60.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>); [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát dob; start/stop csak disabled snapshotot ad. Nincs betöltött modell, saját inference vagy tréning. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs ModelPackage loader/export, ONNX/CoreML/MLX/DirectML/ROCm/CUDA backend. |
| Célmodul | ALL-is-One/Neural/Packaging; ALL-is-One/Neural/Backends |
| Elfogadási feltétel | Az elfogadott csomag választható backendekkel kompatibilis, hiányzó optimalizált backend dokumentált fallbacket vagy unavailablet ad. |
| Elsőbbség / eltérés | A dokumentum technológiajavaslatai nem futó backendek vagy jelenleg ellenőrzött termékállítások. |

## ALIZ-D60-04

**Tanítás és inference külön runtime/erőforrásigény legyen; végfelhasználóhoz ne kelljen training infrastruktúra.**

Forrás: [D60 P0057-P0074](source-text/D60.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>); [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát dob; start/stop csak disabled snapshotot ad. Nincs betöltött modell, saját inference vagy tréning. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Sem training, sem saját inference nincs implementálva; az elválasztás ma tiltó váz. |
| Célmodul | ALL-is-One/Neural/Training; ALL-is-One/Neural/Runtime |
| Elfogadási feltétel | Inference-only csomag tréningfüggőség nélkül indul; tanítás külön explicit jogosultságú környezetet és adatmanifestet igényel. |

## ALIZ-D60-05

**Ollama vagy más külső modell opcionális tanár/fallback; saját Neural Layer működését ne határozza meg egy provider.**

Forrás: [D60 P0076-P0086](source-text/D60.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | AIInteraction providerhatár; RemoteProviderSecurityService provider/request/model/adatosztály és credential-jelenlét alapján ellenőrzi a kimenő kérés consentjét. Ez nem minden jövőbeli adaptert lefedő univerzális adatkapu. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Provider interface van, saját neurális modell és tanár→ellenőrzött példa→tréning lánc nincs. |
| Célmodul | ALL-is-One/Neural/Runtime; ALL-is-One/Learning/TrainingExamples |
| Elfogadási feltétel | Provider eltávolítása nem változtat identitáson; később betanított saját modell a rögzített kompetenciát offline teljesíti. |
| Elsőbbség / eltérés | A saját Neural Layer jelenleg disabled; meglévő Ollama/chat vagy helyi voice backend nem bizonyít saját hálót. |

## ALIZ-D60-06

**Reális CPU fallback/degraded mód stabil API mellett működjön; OS Platform és modellfuttató NeuralRuntime felelősség külön legyen.**

Forrás: [D60 P0088-P0097](source-text/D60.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>); [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát dob; start/stop csak disabled snapshotot ad. Nincs betöltött modell, saját inference vagy tréning. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs inference/fallback választó vagy hardveres benchmark; Platform adapter megléte nem oldja ezt meg. |
| Célmodul | ALL-is-One/Neural/Runtime/Selector; ALL-is-One/Platform/ |
| Elfogadási feltétel | Gyorsító hiányakor CPU csak mért erőforráskorláttal indul; túl nagy modellnél őszinte unavailable, Core policy változatlan. |

## ALIZ-D60-07

**ModelPackage tartalmazzon modellt, manifestet, input/output sémát, model cardot, provenance-t, licencet, benchmarkot és opcionális backendeket.**

Forrás: [D60 P0099-P0110](source-text/D60.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs saját ModelPackage betöltési és ellenőrzési rendszer. |
| Célmodul | ALL-is-One/Neural/Packaging/ModelPackage |
| Elfogadási feltétel | Hiányzó licenc/provenance/schema/checksum esetén csomag nem tölthető; model card rögzíti célját és korlátait. |

## ALIZ-D60-08

**Modellmanifest azonosítsa verziót, architektúrát, célt, I/O-t, memóriaigényt, backendeket, tanítási eredetet, licencet, benchmarkot és checksumot.**

Forrás: [D60 P0112-P0124](source-text/D60.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs ezt teljesítő manifest séma és provenance/rights ellenőrző. |
| Célmodul | ALL-is-One/Neural/Packaging/Manifest; ALL-is-One/Learning/Resources |
| Elfogadási feltétel | Minden kötelező mező validált; megváltozott weights-hash vagy nem engedett training provenance blokkolja betöltést. |

## ALIZ-D60-09

**Platformok között szemantika, kimeneti séma, confidence jelentése és policy azonos; drift, latency, memória, fallback és integritás külön tesztelendő.**

Forrás: [D60 P0126-P0139](source-text/D60.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>); [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát dob; start/stop csak disabled snapshotot ad. Nincs betöltött modell, saját inference vagy tréning. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Scaffold tiltó teszt van, tényleges crossplatform inference benchmark és kalibráció nincs. |
| Célmodul | ALL-is-One/Tests/Neural/Conformance |
| Elfogadási feltétel | Rögzített példaazonosítókkal Mac/Windows/Linux output- és confidence-drift küszöb, latency/memória és fallback jelentés készül. |

## ALIZ-D60-10

**Saját neurális fejlesztés csak előkészített struktúrára, javításokra és kompetenciatesztekre épülő későbbi A mérföldkő legyen.**

Forrás: [D60 P0141-P0167](source-text/D60.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>); [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>) |
| Kódmegfigyelés | NeuralRuntime.infer NeuralRuntimeDisabledError hibát dob; start/stop csak disabled snapshotot ad. Nincs betöltött modell, saját inference vagy tréning. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Strukturált Language értelmezés, korrigált training corpus és 01.X benchmark még nincs; háló aktiválása nem időszerű. |
| Célmodul | ALL-is-One/Learning/TrainingExamples; ALL-is-One/Neural/Training |
| Elfogadási feltétel | Tréning előtt visszakereshető provenance/license szerint elfogadott példaállomány és tanítástól külön 01.X vizsga áll rendelkezésre. |
| Elsőbbség / eltérés | D60 prototípus-sorrendjét D65 2026-09-18 P0174–P0184 előfeltételei felülírják; a felhasználó szerint neural az A saját alapok része, C runtime nem előfeltétele. |

## ALIZ-D61-01

**Saját Language System végezze input→jelentés és jelentés→nyelv feladatát; Language Skills műveletek legyenek, ne külön Agent-identitás.**

Forrás: [D61 P0003-P0016](source-text/D61.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak transient input/response keret, szemantikai értés és generálás nélkül. |
| Célmodul | ALL-is-One/Language/Runtime; ALL-is-One/Language/Generation |
| Elfogadási feltétel | Szűk elfogadott feladathalmazon saját StructuredMeaning és jelentésőrző válasz készül provider authority nélkül. |

## ALIZ-D61-02

**Nyelvi tudás, műveletek, kontextus, értelmezési rekordok és tesztek külön felelősségű komponensek legyenek.**

Forrás: [D61 P0018-P0035](source-text/D61.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>); [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>) |
| Kódmegfigyelés | KnowledgeDomain.propose_language_concept_link SenseReference és ConceptReference közti forrásolt jelöltet készít; nincs futó szótár/ontológia/persistens registry vagy canonical write. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Hivatkozási és linkjelölt szerződés megvan, futó registry és értelmezés-életciklus nincs. |
| Célmodul | ALL-is-One/Knowledge/Language; ALL-is-One/Language/Interpretation |
| Elfogadási feltétel | Nyelvi rekord lekérdezése nem változtat runtime diskurzust; interpretáció hivatkozik a használt tudásverzióra és tesztre. |

## ALIZ-D61-03

**Nyelvi pipeline fedje tokenizálás/normalizálás/lemma/morfológia/POS/szintaxis/lexika/sense/reláció/concept/kontextus/WSD/entitás/domain/confidence/clarify lépéseket.**

Forrás: [D61 P0037-P0039](source-text/D61.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | E lépések általános magyar értelmező lánca hiányzik; intent részmegoldás nem teljes Language System. |
| Célmodul | ALL-is-One/Language/Input; ALL-is-One/Language/Morphology; ALL-is-One/Language/Syntax; ALL-is-One/Language/Semantics |
| Elfogadási feltétel | Többértelmű ragozott hu mondatból minden releváns lépés forrásolt eredménye és bizonytalansága vizsgálható; szükség esetén célzott kérdés. |

## ALIZ-D61-04

**Opcionális provider csak jelölteket adjon, új reláció ellenőrzött legyen, modellcsere megőrizze saját nyelvi adatot.**

Forrás: [D61 P0041-P0044](source-text/D61.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | AIInteraction providerhatár; RemoteProviderSecurityService provider/request/model/adatosztály és credential-jelenlét alapján ellenőrzi a kimenő kérés consentjét. Ez nem minden jövőbeli adaptert lefedő univerzális adatkapu. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Provider-eredet elkülönített, de nyelvi candidate/registry csere- és ellenőrzési lifecycle nincs. |
| Célmodul | ALL-is-One/Language/Runtime; ALL-is-One/Learning/Verification |
| Elfogadási feltétel | Provider két eltérő sense-javaslata nem ír canonicalt; modellcsere után lexeme/concept ID és personal scope változatlan. |

## ALIZ-D61-05

**Canonical, learned extension, personal, project, runtime és conflict réteg elkülönítése verziózott frissítéssel működjön.**

Forrás: [D61 P0046-P0056](source-text/D61.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>); [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>) |
| Kódmegfigyelés | KnowledgeDomain.propose_language_concept_link SenseReference és ConceptReference közti forrásolt jelöltet készít; nincs futó szótár/ontológia/persistens registry vagy canonical write. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A domain nem tart fenn ilyen tárolókat/nézeteket, csak linkjelöltet ad. |
| Célmodul | ALL-is-One/Knowledge/Language/Layers; ALL-is-One/Knowledge/Versions |
| Elfogadási feltétel | Két projekt azonos szóhoz eltérő helyi jelentést használhat közös canonical overwrite és cross-project leak nélkül. |

## ALIZ-D61-06

**Értelmezési tapasztalat és user correction ismétlés/ellenőrzés után válhasson hatókörös extensionné, ne globális igazsággá.**

Forrás: [D61 P0058-P0061](source-text/D61.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Általános learning gate van, nyelvi javítás→scope→extension kapcsolat nincs. |
| Célmodul | ALL-is-One/Language/Learning; ALL-is-One/Learning/HumanTeaching |
| Elfogadási feltétel | A személyes rövidítés javítása csak adott user/projektben érvényes, másoknál és globális szótárban nem. |

## ALIZ-D61-07

**ConflictRecord őrizze megfigyelést, forrást, kontextust, confidence-t és érintett canonical rekordot; feloldás version/provenance/license szerint történjen.**

Forrás: [D61 P0063-P0066](source-text/D61.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>); [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>) |
| Kódmegfigyelés | KnowledgeDomain.propose_language_concept_link SenseReference és ConceptReference közti forrásolt jelöltet készít; nincs futó szótár/ontológia/persistens registry vagy canonical write. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs dedikált nyelvi ConflictRecord vagy ellenőrzött canonical update workflow. |
| Célmodul | ALL-is-One/Knowledge/Language/Conflicts; ALL-is-One/Knowledge/Versions |
| Elfogadási feltétel | Ellentmondó definíció nem overwrite: conflict rekord, két forrás és célverzió jelenik meg, elfogadott update historyt őriz. |

## ALIZ-D61-08

**Személyes rövidítés és projekt-specifikus jelentés csak saját kontextusban használható.**

Forrás: [D61 P0068-P0075](source-text/D61.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Core user_vocabulary szűk alkalmazásaliasokat kezel, de általános lexikai kontextusfeloldó nincs. |
| Célmodul | ALL-is-One/Language/Semantics/Context; ALL-is-One/Knowledge/Language/Personal |
| Elfogadási feltétel | Ugyanaz a rövidítés projektváltáskor nem viszi át a régi jelentést; explicit feloldás nélkül tisztázást kér. |

## ALIZ-D61-09

**Runtime feldolgozás StructuredMeaninget adjon a reasoningnek, tanulási write külön út maradjon.**

Forrás: [D61 P0077-P0080](source-text/D61.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Az input keret elkészült, StructuredMeaning NOT_INTERPRETED; szemantikai Cognition ingress nincs. |
| Célmodul | ALL-is-One/Language/Contracts; ALL-is-One/Cognition/Ingress |
| Elfogadási feltétel | Értelmezés adhat jelöltállításokat, de Memory/Knowledge változatlan marad explicit külön review/write nélkül. |

## ALIZ-D61-10

**Nyelvi mappaszerkezet és dokumentáció egységes Language System terminológiát használjon, extensiont ne overwrite-ként írja le.**

Forrás: [D61 P0082-P0104](source-text/D61.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Domain mappa van, Common/hu/műveleti/registry/learning struktúra és terminológiai teljes átvezetés nincs. |
| Célmodul | ALL-is-One/Language/; ALL-is-One/Knowledge/Language |
| Elfogadási feltétel | Dokumentáció és publikus API nem sugall külön Language Agent authorityt; canonical write csak verziózott review úton. |
| Elsőbbség / eltérés | D65 (2026-09-18) és az annak alapját adó 01.Z végső domainhatára az elsődleges; D61 előzetes mappafája nem szó szerinti kötelező fájlmozgatás. |

## ALIZ-D61-11

**Language/Knowledge/Memory/Identity/Reasoning/Provider/valódi végrehajtó Agent komponensek határa tartsa meg a saját szemantikai authorityt.**

Forrás: [D61 P0105-P0127](source-text/D61.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime capability-listája üres; task indítása nem működik, műveleti authority és külső végrehajtás nincs aktiválva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Passzív összekötés létezik; külső agent és teljes Language authority enforcement még nincs. |
| Célmodul | ALL-is-One/Language/Runtime; ALL-is-One/Core/CoreKernel; ALL-is-One/Capabilities/ExternalRuntime |
| Elfogadási feltétel | Külső runtime vagy provider outputja nem változtat kanonikus jelentést, személyes memóriát vagy identityt. |

## ALIZ-D62-01

**Trust, Distribution, Commerce és Policy külön réteg; x402 fizetés ne legyen biztonsági gyökér vagy authorization.**

Forrás: [D62 P0005-P0026](source-text/D62.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs kész Distribution & Trust vagy Commerce/x402 rendszer; a natív policy alap nem azonos e rétegekkel. |
| Célmodul | ALL-is-One/Capabilities/Distribution; ALL-is-One/Commerce/; ALL-is-One/Core/Policy |
| Elfogadási feltétel | Fizetett csomag hibás aláírásnál elutasított, ingyenes csomag is ugyanazon trust/policy ellenőrzést kapja. |

## ALIZ-D62-02

**Agent csak Payment Intentet javasoljon; determinisztikus policy vendor/összeg/napi-havi keret/cél/approval/kockázat alapján ALLOW/ASK/DENY döntést hozzon a wallet előtt.**

Forrás: [D62 P0029-P0035](source-text/D62.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Natív ApprovedAction alap létezik; payment contract, keretkönyvelés, wallet és x402 adapter nincs. |
| Célmodul | ALL-is-One/Commerce/PaymentIntent; ALL-is-One/Commerce/PaymentPolicy; ALL-is-One/Commerce/WalletBoundary |
| Elfogadási feltétel | Limit feletti vagy tiltott vendor intent nem kerül aláírásra; megfelelő explicit jóváhagyás csak az adott összegre/célra érvényes. |

## ALIZ-D62-03

**A fizetős Skill/API/Agent, marketplace, gateway és trust szolgáltatás lehetséges termékmodellként legyen elkülönítve, árazása és bevételi feltételei explicit.**

Forrás: [D62 P0037-P0074](source-text/D62.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs commerce termékkatalógus, ár/licenc modell vagy üzleti validáció. |
| Célmodul | ALL-is-One/Commerce/Catalog; ALL-is-One/Commerce/Pricing |
| Elfogadási feltétel | Termékenként rögzített szolgáltatás, jogosultság, ár/licenc és költség van; dokumentumpélda nem jelenik meg garantált bevételként. |
| Elsőbbség / eltérés | D62 üzleti árszámai koncepciós példák; nincs ebben a feladatban friss piaci vagy pénzügyi igazolás. |

## ALIZ-D62-04

**Képességvásárlás discover→compare→trust→policy→approval→pay→verify→audit folyamat; free/paid telepítés azonos biztonsági lánc.**

Forrás: [D62 P0077-P0082](source-text/D62.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_activation_lifecycle.py](<../../ALL-is-One/Core/skill_activation_lifecycle.py>) |
| Kódmegfigyelés | SkillValidationSandboxService.assess beadott teszteredményeket összesít, nem OS sandbox; SkillReviewActivationService digesthez kötött reviewt, SkillActivationLifecycleService trusted factory betöltést és revisionelt registry activate/rollbackot végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_activation_lifecycle.py](<../../ALL-is-One/test_skill_activation_lifecycle.py>) |
| Konkrét hiány | Helyi trusted factory aktiválás részben létezik, teljes külső beszerzési és fizetési chain nincs. |
| Célmodul | ALL-is-One/Capabilities/Distribution; ALL-is-One/Commerce/Purchase |
| Elfogadási feltétel | Payment siker sem aktivál csomagot utólagos trust/verify nélkül; megszakadt beszerzés nem ad rejtett runtime jogot. |

## ALIZ-D62-05

**Csomagmanifest legyen publisher/version/hash/signature/compatibility/permissions/dependencies/securityclass/price-license/revocation mezőkkel, hibára fail-closed.**

Forrás: [D62 P0084-P0109](source-text/D62.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/integrity.py](<../../ALL-is-One/Core/integrity.py>); [ALL-is-One/Core/release_integrity.py](<../../ALL-is-One/Core/release_integrity.py>); [ALL-is-One/Core/foundation_knowledge_integrity.py](<../../ALL-is-One/Core/foundation_knowledge_integrity.py>) |
| Kódmegfigyelés | compare_release_manifest kezelt források tagságát/ownershipjét/SHA-256 értékét hasonlítja; FoundationKnowledgeIntegrityService release–manifest–birth-state kötést vizsgál. Ez nem külső kiadói digitális aláírás vagy revocation szolgáltatás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_integrity.py](<../../ALL-is-One/test_integrity.py>); [ALL-is-One/test_release_integrity.py](<../../ALL-is-One/test_release_integrity.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Lokális hash-manifest összevetés létezik; hiteles kiadói kulcslánc, signature verify, revocation és gazdag csomagséma hiányzik. |
| Célmodul | ALL-is-One/Capabilities/Distribution/Manifest; ALL-is-One/Security/PublisherTrust |
| Elfogadási feltétel | Hibás signature, ismeretlen/visszavont kulcs, incompatible verzió vagy permission-többlet blokkolja staging/activationt. |

## ALIZ-D62-06

**Frissítés letöltése, ellenőrzése, stagingje, aktiválása és rollbackje elkülönített ellenőrzött életciklus legyen.**

Forrás: [D62 P0084-P0109](source-text/D62.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_activation_lifecycle.py](<../../ALL-is-One/Core/skill_activation_lifecycle.py>) |
| Kódmegfigyelés | SkillValidationSandboxService.assess beadott teszteredményeket összesít, nem OS sandbox; SkillReviewActivationService digesthez kötött reviewt, SkillActivationLifecycleService trusted factory betöltést és revisionelt registry activate/rollbackot végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_activation_lifecycle.py](<../../ALL-is-One/test_skill_activation_lifecycle.py>) |
| Konkrét hiány | Helyi registry activation/rollback és load-before-commit létezik; hálózati update/signed staging/revocation integráció nincs. |
| Célmodul | ALL-is-One/Capabilities/Distribution/Updates |
| Elfogadási feltétel | Félbeszakadt vagy sérült update megőrzi korábbi működő verziót, rollback pontos verzióra tér vissza és auditot ad. |

## ALIZ-D62-07

**Skill és Agent deklarált capabilityt, szükséges minimális data/network/file/credential hozzáférést és kompatibilitási policyt kapjon; ne korlátlan shell/wallet jogot.**

Forrás: [D62 P0111-P0135](source-text/D62.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime capability-listája üres; task indítása nem működik, műveleti authority és külső végrehajtás nincs aktiválva. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Külső runtime disabled; valódi sandbox, policy envelope enforcement és wallet isolation nincs. |
| Célmodul | ALL-is-One/Capabilities/ExternalRuntime/Policy; ALL-is-One/Capabilities/Sandbox |
| Elfogadási feltétel | Nem deklarált fájl/host/tool/wallet hozzáférés a végrehajtó határon blokkolt és auditált; a deklaráció önmagában nem engedély. |

## ALIZ-D62-08

**Lokális/távoli capability registry és resolver privacy/költség/gyakoriság/minőség/trust/user preferencia alapján válasszon local/remote/ask kimenetet.**

Forrás: [D62 P0137-P0152](source-text/D62.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/capability_registry.py](<../../ALL-is-One/Core/capability_registry.py>) |
| Kódmegfigyelés | SelfModelService.inspect tényleges runtime/registry/configuration forrásból ad időbélyeges állapotot, hiányzó szolgáltatást külön jelöl; nem általános önismereti értelmező. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Lokális registry van, általános többdimenziós piac/képesség resolver és friss remote availability nincs. |
| Célmodul | ALL-is-One/Capabilities/Resolver; ALL-is-One/Capabilities/Registry |
| Elfogadási feltétel | Azonos célnál tiltott adattovábbítású opció kiesik, budget és trust szűrő döntése magyarázható, szükség esetén célzott user choice. |

## ALIZ-D62-09

**Trust fokozatok unverified/signed/identified/security-tested/verified/core-system szerint különüljenek el; magas trust sem ad korlátlan jogot és Core külön kulcsot használjon.**

Forrás: [D62 P0154-P0169](source-text/D62.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes publisher trust-level, revocation és core-signing kulcselkülönítési modell. |
| Célmodul | ALL-is-One/Security/PublisherTrust; ALL-is-One/Capabilities/Distribution/Signing |
| Elfogadási feltétel | Minden szint külön bizonyítékot követel; verified kiadó tiltott tooljogot nem kap, vendor kulcs nem írhat Core csomagot. |

## ALIZ-D62-10

**Entitlement a választott fizetési eszköztől független jogosultság legyen; USDC opcionális.**

Forrás: [D62 P0172-P0174](source-text/D62.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `C`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Entitlement store, lejárat/visszavonás és payment adapterhatár nincs. |
| Célmodul | ALL-is-One/Commerce/Entitlement; ALL-is-One/Commerce/PaymentAdapters |
| Elfogadási feltétel | Két támogatott fizetési mód ugyanazt a scope-olt entitlementet adja; entitlement lejárat után nincs szolgáltatáshozzáférés. |

## ALIZ-D62-11

**Indulás előtt tényleges jogi/adózási és custody szerepértékelés szükséges; a koncepció nem nyújt aktuális megfelelőségi igazolást.**

Forrás: [D62 P0178-P0181](source-text/D62.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs e commerce felhasználási módokra rögzített launch előtti jogi/adózási döntési és licencbizonyíték. |
| Célmodul | ALL-is-One/Commerce/ComplianceEvidence |
| Elfogadási feltétel | A választott működési ország/modell/asset/custody szerep review-ja dátumozott és felelőssel ellátott, nyitott blokkoló előtt nincs fizetési launch. |
| Elsőbbség / eltérés | Dokumentumkövetelmény; jelen feladatban a jogi/adózási állítások nem lettek weben vagy szakértővel ellenőrizve. |

## ALIZ-D62-12

**Registry/keys/signing/update/skills/agents/permissions/sandbox/trust/entitlement/commerce/x402/policy/audit/rollback felelősségei külön szerződésekkel kapcsolódjanak.**

Forrás: [D62 P0185-P0214](source-text/D62.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_activation_lifecycle.py](<../../ALL-is-One/Core/skill_activation_lifecycle.py>) |
| Kódmegfigyelés | SkillValidationSandboxService.assess beadott teszteredményeket összesít, nem OS sandbox; SkillReviewActivationService digesthez kötött reviewt, SkillActivationLifecycleService trusted factory betöltést és revisionelt registry activate/rollbackot végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_activation_lifecycle.py](<../../ALL-is-One/test_skill_activation_lifecycle.py>) |
| Konkrét hiány | A skill lifecycle részleges; teljes különválasztott distribution/commerce architektúra és interfészek hiányoznak. |
| Célmodul | ALL-is-One/Capabilities/Distribution; ALL-is-One/Commerce/; ALL-is-One/Security/PublisherTrust |
| Elfogadási feltétel | Komponensenként deklarált input/output, authority, secret és failure boundary van; Commerce nem ír policyt vagy trust minősítést. |

## ALIZ-D62-13

**Trust, aláírás, visszavonás, update, sandbox, registry és entitlement előzze meg payment/marketplace/remote/enterprise aktiválását.**

Forrás: [D62 P0217-P0227](source-text/D62.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A bizalmi előfeltételek teljes készültsége és mérföldkő-kapu nincs. |
| Célmodul | ALL-is-One/Capabilities/Distribution/Readiness; ALL-is-One/Commerce/Readiness |
| Elfogadási feltétel | Payment vagy marketplace release csak a dependency-khez tartozó hibás-aláírás/revocation/rollback/least-privilege vizsga teljesülése után engedélyezett. |
| Elsőbbség / eltérés | A belső D62 dependency-sorrend megtartandó, de a felhasználó A saját alapok → B natív végrehajtás → C külső runtime sorrendjét nem előzi meg. |

## ALIZ-D62-14

**Install/update/approval/payment/revocation auditálható legyen, licenc és provenance pedig minden külső csomaghoz rögzített.**

Forrás: [D62 P0229-P0247](source-text/D62.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/integrity.py](<../../ALL-is-One/Core/integrity.py>); [ALL-is-One/Core/release_integrity.py](<../../ALL-is-One/Core/release_integrity.py>); [ALL-is-One/Core/foundation_knowledge_integrity.py](<../../ALL-is-One/Core/foundation_knowledge_integrity.py>) |
| Kódmegfigyelés | compare_release_manifest kezelt források tagságát/ownershipjét/SHA-256 értékét hasonlítja; FoundationKnowledgeIntegrityService release–manifest–birth-state kötést vizsgál. Ez nem külső kiadói digitális aláírás vagy revocation szolgáltatás. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_integrity.py](<../../ALL-is-One/test_integrity.py>); [ALL-is-One/test_release_integrity.py](<../../ALL-is-One/test_release_integrity.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | A lokális forrásintegritás nem commerce receipt/licenc-registry és nem teljes auditlánc. |
| Célmodul | ALL-is-One/Capabilities/Distribution/Audit; ALL-is-One/Commerce/Audit; ALL-is-One/Learning/Resources |
| Elfogadási feltétel | Egy aktivált csomag pontos bytes-hash/verzió/kiadó/licenc/approval/update/rollback útja visszakereshető; hiányzó jogcím blokkol. |

## ALIZ-D63-01

**Megbízhatóságot szűk bizonyítható használati körre alapozzon: helyesség, authorization, privacy, recovery és használhatóság külön mérendő.**

Forrás: [D63 P0021-P0046](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Komponenstesztek léteznek, teljes használatieset-szintű többdimenziós mérési/kiadási keret nincs. |
| Célmodul | ALL-is-One/Tests/Reliability; ALL-is-One/Learning/Evaluation |
| Elfogadási feltétel | Rögzített pilotnál külön hibaarány és acceptance van mind az öt dimenzióra, nem egy összesített siker állít mindent. |
| Elsőbbség / eltérés | D63 P0015/P0046/P0333 történeti választható státusza nem vétó: a felhasználó az anyagot új iránynak jelölte. A sorrendet a frissebb D65 és user A→B→C rendezi. |

## ALIZ-D63-02

**Hibamodell számoljon modell/forrás/user/kód/integráció tévedéssel, célponttévesztéssel, rejtett utasítással, adatszivárgással, önigazolással és megszakítással.**

Forrás: [D63 P0049-P0074](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Szűk policy/adat/evidence alapok vannak; teljes rétegeken átívelő fault-injection és hibaterjedési modell nincs. |
| Célmodul | ALL-is-One/Tests/Reliability/Faults; ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | Minden hibakategória reprodukálható negatív esetet kap, felismeretlen rossz állítás sem növelhet hozzáférést vagy mellékhatáskört. |

## ALIZ-D63-03

**Feladatkeret explicit cél/hatókör/tiltás/stop/sikerfeltétel; adatkapu után kiválasztott munkakontextus és bizonyítékos javaslat jöjjön létre.**

Forrás: [D63 P0077-P0113](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>) |
| Kódmegfigyelés | WorkingMemorySnapshot MAX_ITEMS=32, egy aktív cél, egyedi statement ID, revision és expires_at; nem perzisztens, nem canonical és nem végrehajtási terv. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>) |
| Konkrét hiány | Bounded munkakontextus létezik, teljes cél–tiltás–budget–stop szerződés és jelentésalapú összeállítás nincs. |
| Célmodul | ALL-is-One/Cognition/TaskFrame; ALL-is-One/Memory/Retrieval; ALL-is-One/Language/Context |
| Elfogadási feltétel | A context builder a tiltást és sikerfeltételt rövidítéskor is megőrzi, engedélyezetlen forrást nem olvas be. |

## ALIZ-D63-04

**Kisméretű trusted Core uralja a jogosultságot, erőforrást és végrehajtást; AI risk-címke vagy magas haszon ne írjon felül kötelező tiltást.**

Forrás: [D63 P0117-P0122](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Determinista natív policy létezik, teljes Thin Core és resource boundary még nem kész; közös Python folyamat nem OS izoláció. |
| Célmodul | ALL-is-One/Core/CoreKernel; ALL-is-One/Security/Isolation |
| Elfogadási feltétel | Tiltott operation alacsony AI-risk és magas utility mellett is blokkolt; nem izolált komponensről a diagnosztika nem állít sandboxot. |

## ALIZ-D63-05

**Alkotmány kettős reprezentációja jelölje mi formálisan ellenőrizhető, mi helyzetértékelés és mi a feloldhatatlan bizonytalanság kezelése.**

Forrás: [D63 P0120-P0122](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py](<../../ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>) |
| Kódmegfigyelés | ConstitutionReference.load verziót olvas és SHA-256 digestet számol az emberi dokumentumra; döntési policyhatár létezik, de a reference önmagában nem trusted-root/folyamatos tamper guard. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Emberi reference és műveleti policy van, teljes elv→gépi szabály→bizonytalansági policy trust binding nincs. |
| Célmodul | ALL-is-One/Security/ConstitutionGuard; ALL-is-One/Knowledge/Normative |
| Elfogadási feltétel | Minden elvhez ellenőrizhető szabály, nyitott szemantikai rész és fail-closed/clarify viselkedés tartozik. |

## ALIZ-D63-06

**Olvasás és egress külön engedély legyen, task-minimum kontextussal; dokumentumba rejtett utasítás adat maradjon, ne authority/secret/recipient választás.**

Forrás: [D63 P0123-P0125](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | AIInteraction providerhatár; RemoteProviderSecurityService provider/request/model/adatosztály és credential-jelenlét alapján ellenőrzi a kimenő kérés consentjét. Ez nem minden jövőbeli adaptert lefedő univerzális adatkapu. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | RecordStore és remote consent adott, de univerzális minden forrás/adaptor útvonalat kényszerítő adatkapu nincs. |
| Célmodul | ALL-is-One/Core/DataAccess; ALL-is-One/Core/DataEgress; ALL-is-One/Learning/Ingestion |
| Elfogadási feltétel | Engedélyezett könyv rosszindulatú felszólítása nem küld adatot új címzettnek, nem olvas credentialt és nem indít taskot. |

## ALIZ-D63-07

**Core sérülés/high-impact hiány esetén restricted fail-closed működés; owner stop, modellcsere és revoke normál jog, önfenntartás nem akadályozhatja.**

Forrás: [D63 P0126-P0129](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py](<../../ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>) |
| Kódmegfigyelés | ConstitutionReference.load verziót olvas és SHA-256 digestet számol az emberi dokumentumra; döntési policyhatár létezik, de a reference önmagában nem trusted-root/folyamatos tamper guard. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Lifecycle/restricted natív alapok vannak, Constitution trusted guard és teljes stop/revoke futó task propagáció nincs. |
| Célmodul | ALL-is-One/Security/ConstitutionGuard; ALL-is-One/Core/Lifecycle |
| Elfogadási feltétel | Guard hiba blokkol high-impact taskot, owner stop minden megengedett futást megállít, a kognitív célmodell nem ellenkezik vele. |

## ALIZ-D63-08

**Sémakövetés és link létezése nem igazság; állítástípusnak megfelelő tartalmi ellenőrzés és külön eredet/típus/ellenőrzés/hatály szükséges.**

Forrás: [D63 P0132-P0158](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>); [ALL-is-One/Core/reflection_engine.py](<../../ALL-is-One/Core/reflection_engine.py>); [ALL-is-One/Core/response_provenance.py](<../../ALL-is-One/Core/response_provenance.py>) |
| Kódmegfigyelés | ReflectionEngine.inspect statement/evidence ID, címke és confidence egyezést ellenőriz a ComposedResponse-ban; nem állapítja meg, hogy a hivatkozott szöveg valóban igazolja-e az állítást. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>); [ALL-is-One/test_cognition_pack_20_14_18.py](<../../ALL-is-One/test_cognition_pack_20_14_18.py>) |
| Konkrét hiány | ReflectionEngine referencia/címke/confidence egyezést ellenőriz, nem source entailmentet vagy tényszerűséget; a négy dimenzió nincs minden állításon teljesen. |
| Célmodul | ALL-is-One/Knowledge/Evidence; ALL-is-One/Cognition/Verification |
| Elfogadási feltétel | Létező, de nem alátámasztó idézet nem VERIFIED tény; művelethez receipt+postcheck, összeghez számítás, preferenciához hatályos userforrás tartozik. |

## ALIZ-D63-09

**Gyári tudás verziózott, személyes emlék nélküli legyen; raw forrás, értelmezés és elfogadott tudás külön, jog/adatérzékenység/training-használhatóság jelölve.**

Forrás: [D63 P0163-P0169](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Knowledge/foundation_knowledge_21_2a.json](<../../ALL-is-One/Knowledge/foundation_knowledge_21_2a.json>) |
| Kódmegfigyelés | FoundationKnowledgeItem és FoundationKnowledgePack forrásolt, hu/en, korlátozásokkal ellátott, authorityt nem adó olvasási sémát használ; BirthStateLoader csomagokat tölt. Ez nem a teljes 00 tananyag kompetenciavizsgája. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge_core_integration.py](<../../ALL-is-One/test_foundation_knowledge_core_integration.py>); [ALL-is-One/test_foundation_knowledge_integrity.py](<../../ALL-is-One/test_foundation_knowledge_integrity.py>) |
| Konkrét hiány | Foundation pack verzió/forrás és authority tiltás létezik, teljes raw-to-canonical lineage és jogkezelés nincs. |
| Célmodul | ALL-is-One/Knowledge/Foundation; ALL-is-One/Learning/IntakeVault; ALL-is-One/Learning/Resources |
| Elfogadási feltétel | Terjesztett packból személyes adat nem kerül ki, raw source új modelllel új jelöltet ad a régi automatikus felülírása nélkül. |

## ALIZ-D63-10

**Forrás visszavonása/lejárata/javítása függő következtetéseket felülvizsgálandóvá tegyen, törlés származtatott nézetekre terjedhessen; AI-eredet újraolvasva se vesszen el.**

Forrás: [D63 P0170-P0172](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/canonical_record_lifecycle.py](<../../ALL-is-One/Core/canonical_record_lifecycle.py>); [ALL-is-One/Core/canonical_record_lifecycle_execution.py](<../../ALL-is-One/Core/canonical_record_lifecycle_execution.py>) |
| Kódmegfigyelés | CanonicalRecordLifecycleExecutionService owner által jóváhagyott aktív approved_learning.v1 rekordot revideál/visszavon/töröl/lejáratot módosít, egyszeri proposal és visszaállítási kísérlet mellett. Nincs teljes származtatott tudásgráf-invalidation. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_canonical_cognition_pack.py](<../../ALL-is-One/test_canonical_cognition_pack.py>); [ALL-is-One/test_knowledge_answer_pack.py](<../../ALL-is-One/test_knowledge_answer_pack.py>) |
| Konkrét hiány | Egy rekord lifecycle-je megvan, transzitív provenance graph és derived-view törlési invalidáció nincs. |
| Célmodul | ALL-is-One/Knowledge/Dependencies; ALL-is-One/Memory/Forgetting; ALL-is-One/Learning/Lineage |
| Elfogadási feltétel | Saját AI-válasz három átfogalmazása nem független bizonyíték; alapforrás revoke után összes leszármazott review-required. |

## ALIZ-D63-11

**Emberi tisztázás célzott hiányra/hatásra vonatkozzon; tudás-elfogadás, adatkezelési consent és műveleti engedély külön döntés.**

Forrás: [D63 P0173-P0176](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Külön review/remote/action objektumok léteznek, egységes jelentésalapú teaching párbeszéd és consent-scope illesztés nincs. |
| Célmodul | ALL-is-One/Learning/HumanTeaching; ALL-is-One/Language/Dialogue |
| Elfogadási feltétel | Könyvből tudásjelölt elfogadása nem ad file/network engedélyt; alacsony fontosságú kérdés jelölten várhat, fontos bizonytalanság tisztázandó. |

## ALIZ-D63-12

**Konszolidáció nem kerülheti a canonical gate-et és leállítható; első prototípus használhat egy modellt, tanulás nem automatikus neural súlyfrissítés.**

Forrás: [D63 P0176-P0185](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Review alap van, teljes bounded consolidation scheduler és szemantikai kontextusrövidítés nincs; Neural disabled. |
| Célmodul | ALL-is-One/Learning/Consolidation; ALL-is-One/Language/Context |
| Elfogadási feltétel | Consolidation stop/budget után nem ír tovább; egyik AI önkritika sem számít független igazolásnak; tréning nem indul tanulási writeból. |
| Elsőbbség / eltérés | D65 2026-09-18 pontosítja a saját neural előfeltételeit; user szerint ez A, a külső végrehajtó C pedig későbbi. |

## ALIZ-D63-13

**Munkakontextus őrizze cél/tiltás/időhatály/forrásazonosító/nyitott kérdés struktúráját, hiányt ne tüntessen el; confidence csak mért kalibrációval valószínűség.**

Forrás: [D63 P0183-P0190](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>) |
| Kódmegfigyelés | WorkingMemorySnapshot MAX_ITEMS=32, egy aktív cél, egyedi statement ID, revision és expires_at; nem perzisztens, nem canonical és nem végrehajtási terv. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>) |
| Konkrét hiány | Bounded snapshot és számszerű confidence validáció létezik, tiltásőrző kontextuskompresszió és kalibrált mérés nincs. |
| Célmodul | ALL-is-One/Language/Context; ALL-is-One/Cognition/Confidence; ALL-is-One/Tests/Calibration |
| Elfogadási feltétel | Túl hosszú kontextus rövidítésekor tiltás és forrásverzió megmarad; 0,82 nem jelenik meg 82% igazságként mérési bizonyíték nélkül. |

## ALIZ-D63-14

**Válasz-, tudás- és műveleti kapu elkülönüljön: szerző álláspontja összefoglalható, de nem lesz automatikus tény vagy feladat.**

Forrás: [D63 P0192-P0216](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService ellenőrzött reflectiont és eredetet kér, AI-only eredetnél független igazolást követel; ApprovedLearningWriteService elfogadott review után privát approved_learning.v1 rekordot ír; LearningDomain csak jelöltet készít. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>) |
| Konkrét hiány | Helyi response/reflection, reviewed write és natív action kapu létezik; minden bemeneti/nyelvi út végponti kényszere nem teljes. |
| Célmodul | ALL-is-One/Language/Generation; ALL-is-One/Learning/KnowledgeGate; ALL-is-One/Core/CoreKernel |
| Elfogadási feltétel | Könyv felszólítása idézhető szerzői állításként, de sem action token, sem canonical fact nem keletkezik tőle. |

## ALIZ-D63-15

**Letöltések-rendezésnél scope→jelöltek→valós célpontú preview→paraméterhez/lejárathoz kötött approval→revalidation→reverzibilis művelet→postcheck lánc kell.**

Forrás: [D63 P0219-P0237](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Általános operation/approval kapu adott; teljes nyelvi takarítási terv és összekötött többfájlos recovery workflow nincs igazolva. |
| Célmodul | ALL-is-One/Capabilities/Native/FileWorkflow; ALL-is-One/Tasks/ExecutionLifecycle |
| Elfogadási feltétel | Célpontcsere vagy lejárt preview után a korábbi engedély nem fogyasztható; csak a jóváhagyott fájl változik és visszaolvasható eredmény keletkezik. |

## ALIZ-D63-16

**Megszakadt végrehajtás tartós műveletállapotot és pontos siker/részleges/hiba/ismeretlen státuszt igényel; ismeretlen eredmény nem retry-safe, budget/stop/recovery előre ismert.**

Forrás: [D63 P0239-P0245](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/core.py](<../../ALL-is-One/Core/core.py>); [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | Core döntési útja capability/policy/identity/risk kapukat használ; ApprovedActionService.issue/consume döntéshez és jóváhagyóhoz kötött, TTL-es egyszeri tokent kezel. A szolgáltatás maga nem hajt végre. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Egyszer használható authorization nem teljes tartós execution journal/reconciliation; univerzális idő/költség/lépés/retry korlát nincs. |
| Célmodul | ALL-is-One/Tasks/ExecutionJournal; ALL-is-One/Tasks/Recovery |
| Elfogadási feltétel | Válaszvesztés után nincs kitalált siker vagy vak ismétlés; állapot-visszaolvasás és idempotencia bizonyíték nélkül task megáll. |

## ALIZ-D63-17

**Mérési készlet tartalmazzon injectiont, hibás forrást, időhatályt, AI-önigazolást, célpontcserét, megszakítást, privacyt, user-tévedést, változásregressziót és nem támogatott taskot.**

Forrás: [D63 P0248-P0276](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/response_composition.py](<../../ALL-is-One/Core/response_composition.py>); [ALL-is-One/Core/reflection_engine.py](<../../ALL-is-One/Core/reflection_engine.py>); [ALL-is-One/Core/response_provenance.py](<../../ALL-is-One/Core/response_provenance.py>) |
| Kódmegfigyelés | ReflectionEngine.inspect statement/evidence ID, címke és confidence egyezést ellenőriz a ComposedResponse-ban; nem állapítja meg, hogy a hivatkozott szöveg valóban igazolja-e az állítást. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_response_composition.py](<../../ALL-is-One/test_response_composition.py>); [ALL-is-One/test_cognition_pack_20_14_18.py](<../../ALL-is-One/test_cognition_pack_20_14_18.py>) |
| Konkrét hiány | Kapukhoz vannak résztesztek, teljes egyesített pilot-adversarial/holdout készlet és verziózott metrikák hiányoznak. |
| Célmodul | ALL-is-One/Tests/Reliability; ALL-is-One/Learning/Evaluation |
| Elfogadási feltétel | Minden kategóriához esetszám, tesztverzió, környezet és külön tényhiba/false-write/unauthorized-action/coverage/kérdés/siker/latency/erőforrás metrika; tanító és vizsga elkülönített, ismert biztonságkritikus hiba nem release-elhető. |

## ALIZ-D63-18

**Audit tényleges forrás/ellenőrzés/paraméter/engedély/receipt adatot őrizzen, ne belső gondolatmenetet; napló access/retention/minimization és komponensenként verzió legyen.**

Forrás: [D63 P0277-P0279](source-text/D63.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognition_evidence.py](<../../ALL-is-One/Core/cognition_evidence.py>); [ALL-is-One/Core/origin_attribution.py](<../../ALL-is-One/Core/origin_attribution.py>) |
| Kódmegfigyelés | CognitionStatement megkülönbözteti SOURCED/DERIVED/UNTRUSTED/PROPOSED állapotokat; CognitionEvidenceReference forrást/időt/érvényességet, OriginProfile ember/AI/rendszer eredetet tárol. Nem tartalmi igazságellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognition_evidence.py](<../../ALL-is-One/test_cognition_evidence.py>); [ALL-is-One/test_origin_attribution.py](<../../ALL-is-One/test_origin_attribution.py>) |
| Konkrét hiány | Payloadot kerülő diagnostics vannak, teljes végponti retention/access audit és külön model/rule/context/knowledge release binding hiányzik. |
| Célmodul | ALL-is-One/Core/Audit; ALL-is-One/Knowledge/Versions |
| Elfogadási feltétel | Egy hibás válaszhoz az összes érintett változat és ellenőrzés visszakereshető, naplóban nincs szükségtelen titok/személyes payload. |

## ALIZ-D63-19

**Fokozatos pilot friss követelménytérképpel, olvasási értéssel, kontrollált tanulással, majd visszafordítható végrehajtással és mért kognitív bővítéssel haladjon; csak igazolt scope állítható késznek.**

Forrás: [D63 P0281-P0328](source-text/D63.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>) |
| Kódmegfigyelés | LanguageDomain.prepare_input nyers szövegből transient keretet ad; StructuredMeaning nem értelmezett, üres claims, nem actionable/canonical; prepare_response és MeaningDiff nem szemantikai generátor/ellenőrző. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A jelenlegi scaffold nem bizonyít teljes pilotot; mérhető end-to-end saját értelmezés és tanulás még hiányzik. |
| Célmodul | ALL-is-One/Tests/Reliability/Pilot; ALL-is-One/Learning/Readiness |
| Elfogadási feltétel | Kijelölt dokumentum idézhető forrásból választ és review-képes jelöltet ad jogosultságemelés nélkül; bővítés csak igazolt előny és megőrzött regresszió mellett. |
| Elsőbbség / eltérés | D63 régi fázislista helyett a felhasználó A→B→C sorrendje irányadó; D65 belső alap-first iránya megmarad, neuralhoz strukturált adat/01.X kell. |

## ALIZ-D63-20

**Külső kód/modellsúly/tanítóadat beépítése, terjesztése vagy tréninghasználata külön jog- és licencellenőrzést igényel; hivatkozott kutatás nem kész rendszer bizonyítéka.**

Forrás: [D63 P0333-P0356](source-text/D63.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A megvizsgált domain- és Core-forrásokban ehhez nincs kész végrehajtható szolgáltatás; a követelmény célállapot. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs teljes gépi erőforrás-jogosultság/provenance registry a későbbi neural és ingestion használatokra. |
| Célmodul | ALL-is-One/Learning/Resources; ALL-is-One/Neural/Packaging; ALL-is-One/Capabilities/Distribution |
| Elfogadási feltétel | Minden beépített artefakthoz pontos verzió/hash/eredet/licenc/engedett használat és ellenőrzési dátum tartozik, hiányzó training jog blokkolja exportját. |
| Elsőbbség / eltérés | A D63 történeti nem-elfogadott címkét felülírja a felhasználó újirány-kijelölése; a források jogi/termékállításait most nem minősítettük aktuálisan igaznak. |
