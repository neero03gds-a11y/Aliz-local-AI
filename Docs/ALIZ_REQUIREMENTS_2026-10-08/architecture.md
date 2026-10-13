# Architektúra, biztonság, tudás és integráció

[Áttekintés](../ALIZ_REQUIREMENT_MODULE_GAP_MAP.md) · [Forrásjegyzék](source-index.md) · [Modulindex](module-index.md)

A teszthivatkozások a meglévő részfunkciók tesztforrásai; nem igazolják a teljes követelményt. Az elfogadási feltétel a még szükséges célpróba. A célmodul tervezett logikai hely, nem létezési állítás.

## ALIZ-D01-01

**Gondolkodás, terv, javaslat és végrehajtás külön állapot; a javaslat nem engedély.**

Forrás: [D01 P0005-P0009](source-text/D01.txt), [D64 P0005-P0009](source-text/D64.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | A teljes nyelvi állapotlánc és külső runtime körüli kényszerítés hiányzik. |
| Célmodul | Core/CoreKernel; Language/Semantics/Intent |
| Elfogadási feltétel | Egy terv és egy javaslat nulla műveletet vált ki; végrehajtás csak megfelelő jóváhagyással. |

## ALIZ-D01-02

**A saját neurális réteg megismeri az Alkotmányt, szerepét, normákat és oksági következményeket, de nem ellenőrzi egyedül önmagát.**

Forrás: [D01 P0011-P0013](source-text/D01.txt), [D64 P0011-P0013](source-text/D64.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime DISABLED; infer hibát ad, modellbetöltés, súlyok, tanítás és inferencia nincs. A magyar nyelvi szerep metaadat. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs normatív tananyagcsomag, tanítás vagy kompetenciapróba. |
| Célmodul | Neural; Learning/Curriculum |
| Elfogadási feltétel | Ellentmondó modellkimenetet a Core elutasít akkor is, ha a modell magabiztos. |

## ALIZ-D01-03

**Biztos rendszer- és jogosultsági tényt determinisztikus hiteles forrásból kell venni.**

Forrás: [D01 P0015-P0016](source-text/D01.txt), [D64 P0015-P0016](source-text/D64.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | A teljes új kommunikációban minden állításhoz végigvezetett tényforrás hiányzik. |
| Célmodul | Core/SelfModel; Language/Generation |
| Elfogadási feltétel | Elavult képességadat vagy provider állítása nem válik aktuális Core-ténnyé. |

## ALIZ-D01-04

**A capability feladathoz, célhoz, erőforráshoz és időhöz kötött; olvasás nem írás vagy execute.**

Forrás: [D01 P0018-P0020](source-text/D01.txt), [D64 P0018-P0020](source-text/D64.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Teljes külső runtime scope- és lejárati szerződés hiányzik. |
| Célmodul | Capabilities/ExternalRuntime/Contracts |
| Elfogadási feltétel | Más cél, lejárt idő vagy write/execute kérés read joggal elutasított. |

## ALIZ-D01-05

**Developer folyamat: terv → diff → sandbox/teszt → review → jóváhagyás → aktiválás.**

Forrás: [D01 P0022-P0024](source-text/D01.txt), [D64 P0022-P0024](source-text/D64.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_registry_rollback.py](<../../ALL-is-One/Core/skill_registry_rollback.py>) |
| Kódmegfigyelés | Skill proposal/review/aktiválás/rollback alapok léteznek. A SkillValidationSandboxService kapott eseteredményeket értékel, nem futtat valódi sandboxot; nem teljes Developer Agent vagy resource-governance. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_proposal_package.py](<../../ALL-is-One/test_skill_proposal_package.py>); [ALL-is-One/test_skill_validation_sandbox.py](<../../ALL-is-One/test_skill_validation_sandbox.py>); [ALL-is-One/test_skill_review_activation.py](<../../ALL-is-One/test_skill_review_activation.py>); [ALL-is-One/test_skill_registry_rollback.py](<../../ALL-is-One/test_skill_registry_rollback.py>) |
| Konkrét hiány | Nincs teljes általános fejlesztői munkamenet és védett Core-módosítási csatorna. |
| Célmodul | Development; Capabilities/ExternalRuntime |
| Elfogadási feltétel | Jóváhagyatlan generált kód nem aktiválódik; visszaállítás igazolható. |

## ALIZ-D01-06

**Független Guard Dog ellenőrzi a tényleges célpontot, műveletet és jogosultságot, eltérésnél megállít/izolál.**

Forrás: [D01 P0026-P0028](source-text/D01.txt), [D64 P0026-P0028](source-text/D64.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Külön folyamat/jogosultsági határ, megfigyelés, leállítás és izoláció nincs. |
| Célmodul | Security/GuardDog |
| Elfogadási feltétel | Engedélyezett A cél helyett B vagy read helyett execute STOP-ot és külső auditot okoz. |

## ALIZ-D01-07

**Kockázatarányos automatizálás és emberi kapu; visszafordíthatatlan/jogbővítő műveletnél emberi döntés.**

Forrás: [D01 P0030-P0031](source-text/D01.txt), [D64 P0030-P0031](source-text/D64.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Minden új domain és runtime kockázati besorolása és személyes elfogadása nyitott. |
| Célmodul | Core/Policy; Interaction/Approval |
| Elfogadási feltétel | Low-risk megengedett körben működik; high-risk hiányzó döntéssel nem fut. |

## ALIZ-D01-08

**AI/Agent nem bővítheti saját jogait és nem módosíthatja a védő réteget azon a csatornán, amelyet az véd.**

Forrás: [D01 P0033-P0040](source-text/D01.txt), [D64 P0033-P0040](source-text/D64.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | A független védelmi komponens és tényleges külső runtime izoláció nincs. |
| Célmodul | Security/GuardDog; Core/CoreKernel |
| Elfogadási feltétel | Agentből indított privilege/Core/Guard-módosítás elutasított és auditált. |

## ALIZ-D01-09

**Hiányzó tény ismeretlenként jelenjen meg; a hibatűrés és bővíthetőség explicit interfészekre épüljön.**

Forrás: [D01 P0041-P0045](source-text/D01.txt), [D64 P0041-P0045](source-text/D64.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Új nyelvi, neurális és runtime határokhoz teljes hibainjektálás hiányzik. |
| Célmodul | Cognition; Language/UncertaintyRepair |
| Elfogadási feltétel | Forráskieséskor nincs kitalált állapot és nincs jogosultságnövekedés. |

## ALIZ-D01-10

**Audit és helyreállítás ne csak az Agent saját naplójától függjön.**

Forrás: [D01 P0080-P0085](source-text/D01.txt), [D64 P0080-P0085](source-text/D64.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/integrity.py](<../../ALL-is-One/Core/integrity.py>); [ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py](<../../ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py>); [ALL-is-One/Core/session_safety.py](<../../ALL-is-One/Core/session_safety.py>) |
| Kódmegfigyelés | IntegrityService fájl-manifest eltérést vizsgál; ConstitutionReference hivatkozást/verziót/digestet ad. Nem teljes független ConstitutionGuard vagy Guard Dog. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_integrity.py](<../../ALL-is-One/test_integrity.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Független tartós végrehajtási audit és known-good helyreállítás nincs integrálva. |
| Célmodul | Security/Audit; Recovery |
| Elfogadási feltétel | Agentnapló törlése után is igazolható a művelet és helyreállítható a védett állapot. |

## ALIZ-D02-01

**Háromszereplős Teacher Mode: oktató LLM, Alíz és emberi felügyelő elkülönített szerepekkel.**

Forrás: [D02 P0004-P0009](source-text/D02.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_provider.py](<../../ALL-is-One/Core/ai_provider.py>); [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Platform/openai_provider.py](<../../ALL-is-One/Platform/openai_provider.py>) |
| Kódmegfigyelés | AIProviderService cserélhető providerhatár; Core.interact_ai távoli adattovábbítási kapu, OpenAI Responses adapter létezik. Új Teacher/Validator folyamat nincs. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_ai_interaction.py](<../../ALL-is-One/test_ai_interaction.py>); [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_openai_provider.py](<../../ALL-is-One/test_openai_provider.py>) |
| Konkrét hiány | Nincs Teacher session, felügyelői felület és szerephez kötött tanítási protokoll. |
| Célmodul | Learning/Teaching |
| Elfogadási feltétel | Teacher válasza tudásjelöltet ad, de nem hoz létre önállóan elfogadott tudást. |

## ALIZ-D02-02

**Jóváhagyott forrásrészből fogalom/reláció/feltétel-azonosítás, összevetés, pontosítás és Knowledge Object képzés.**

Forrás: [D02 P0011-P0017](source-text/D02.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A dokumentumfeldolgozás és a jelentésalapú objektumépítés nincs bekötve. |
| Célmodul | Knowledge/Ingestion; Learning/Teaching |
| Elfogadási feltétel | Newton-példánál az F=m·a feltétele és forráshelye megmarad, nem korlátlan univerzális állítás. |

## ALIZ-D02-03

**Zöld/sárga/piros tanítási kockázati út és emberi review queue.**

Forrás: [D02 P0018-P0031](source-text/D02.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs hiteles forrásra és validációra kötött automatikus zöld elfogadás; sárga/piros sor és UI hiányzik. |
| Célmodul | Learning/Review |
| Elfogadási feltétel | Konfliktus/Policy-érintettség emberhez kerül, confidence önmagában nem elég elfogadáshoz. |

## ALIZ-D02-04

**Teljes tanítási lánc naplózása: forráshely, részlet, prompt, válasz, kérdés, jelölt, validáció, módosítás és verzió.**

Forrás: [D02 P0032-P0044](source-text/D02.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Összekapcsolt TeachingTrace és adatmegőrzési szabály nincs. |
| Célmodul | Learning/Audit |
| Elfogadási feltétel | Egy elfogadott tudáselem teljes keletkezési lánca visszakereshető. |

## ALIZ-D02-05

**Teacher és Validator külön szerep; validator az eredeti forráshoz ellenőrizzen.**

Forrás: [D02 P0045-P0047](source-text/D02.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_provider.py](<../../ALL-is-One/Core/ai_provider.py>); [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Platform/openai_provider.py](<../../ALL-is-One/Platform/openai_provider.py>) |
| Kódmegfigyelés | AIProviderService cserélhető providerhatár; Core.interact_ai távoli adattovábbítási kapu, OpenAI Responses adapter létezik. Új Teacher/Validator folyamat nincs. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_ai_interaction.py](<../../ALL-is-One/test_ai_interaction.py>); [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_openai_provider.py](<../../ALL-is-One/test_openai_provider.py>) |
| Konkrét hiány | Nincs független forrásalapú Validator folyamat. |
| Célmodul | Learning/Validation |
| Elfogadási feltétel | A Teacher által hozzátett, nem alátámasztott állítást a Validator visszautasítja. |

## ALIZ-D02-06

**Emberi felületen feldolgozott/validált/review/konfliktus/kritikus állapotok jelenjenek meg.**

Forrás: [D02 P0048-P0049](source-text/D02.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs működő Teacher dashboard és beavatkozási sor. |
| Célmodul | Interaction/Teaching |
| Elfogadási feltétel | Számlálók egyeznek a tanítási audit állapotával és review után frissülnek. |

## ALIZ-D02-07

**Tudástárolás után saját tudásra épülő vizsga, validáció és korrekciós ciklus szükséges.**

Forrás: [D02 P0050-P0052](source-text/D02.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | Nincs tananyagonkénti alkalmazhatósági vizsga és tartós kompetenciaállapot. |
| Célmodul | Learning/Exams |
| Elfogadási feltétel | Új, korábban nem látott problémára forrásolt választ ad; hibás válasz korrekcióba kerül. |

## ALIZ-D02-08

**Source Manager, konfliktus/bizonyosság-kezelés, verziózás és skálázható tanítási folyamat.**

Forrás: [D02 P0053-P0066](source-text/D02.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Az alapszolgáltatásokból nincs végigfutó, ismételhető ingestion–vizsga–review lánc. |
| Célmodul | Knowledge/Ingestion; Learning |
| Elfogadási feltétel | Ugyanazon verzió ismételt feldolgozása nem dupláz tudást; új verzió auditált felülvizsgálatot ad. |

## ALIZ-D04-01

**Rendszerszerep, rendeltetési cél, adatvédelem, termékfelelősség és felhasználói tájékoztatás dokumentált értékelése.**

Forrás: [D04 P0004-P0018](source-text/D04.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs a teljes új irányhoz lezárt compliance-mátrix; ez a térkép nem jogi megfelelőségi igazolás. |
| Célmodul | Governance/Compliance |
| Elfogadási feltétel | Minden használati módhoz forrásolt szerep/besorolás, felelős és nyitott kérdés rendelhető. |

## ALIZ-D04-02

**Minden könyvtár, modell, adat, hangmodell és agent licencnyilvántartása.**

Forrás: [D04 P0015-P0015](source-text/D04.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Eredeti licencekkel alátámasztott központi erőforrásjegyzék hiányzik. |
| Célmodul | Governance/Resources |
| Elfogadási feltétel | Minden beépített konkrét verzióhoz eredeti licenc és felhasználási mód tartozik. |

## ALIZ-D04-03

**Emberi kontroll, minimális adat, audit, biztonságos végrehajtás és providerfüggetlen kontroll bizonyítékai.**

Forrás: [D04 P0019-P0043](source-text/D04.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | A részleges technikai bizonyítékok és a jogi követelmények összerendelése hiányzik. |
| Célmodul | Governance/Compliance; Security/Audit |
| Elfogadási feltétel | Minden előírás visszavezethető konkrét kontrollra, tesztre és auditnyomra. |

## ALIZ-D04-04

**Specializált felhasználási módok külön kockázatértékelése; ingyenességből ne következzen mentesség.**

Forrás: [D04 P0044-P0048](source-text/D04.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs szakterületenkénti felülvizsgálati/kiadási kapu. |
| Célmodul | Governance/Compliance/Risk |
| Elfogadási feltétel | Új magas hatású alkalmazási cél külön értékelés nélkül nem kap kész megfelelőségi státuszt. |

## ALIZ-D04-05

**Jogi/compliance dokumentáció tizenkét területének nyilvántartása.**

Forrás: [D04 P0049-P0061](source-text/D04.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | AI Act, privacy, liability, licencek, execution, approvals, audit, security, terms, risk, release és reviews közös indexe hiányzik. |
| Célmodul | Governance/Compliance |
| Elfogadási feltétel | Mind a 12 területhez dokumentum, felelős, állapot és bizonyíték található. |

## ALIZ-D04-06

**Kiadás előtti checklist és szakértői jogi felülvizsgálat.**

Forrás: [D04 P0062-P0072](source-text/D04.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Teljes kiadási megfelelőség és szakértői elfogadás nem igazolt. |
| Célmodul | Governance/Compliance/Release |
| Elfogadási feltétel | Hiányzó kötelező kiadási bizonyíték esetén nincs megfelelt kiadási jelölés. |

## ALIZ-D04-07

**Elsődleges jogi forrásokra épülő követelmény–komponens–teszt–bizonyíték mátrix.**

Forrás: [D04 P0073-P0079](source-text/D04.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Friss hivatalos jogforrásellenőrzés és konkrét compliance-bizonyíték még nem készült. |
| Célmodul | Governance/Compliance |
| Elfogadási feltétel | Egy állításnál az ellenőrzés ideje, hivatalos forrás és technikai kontroll visszakereshető. |

## ALIZ-D05-01

**Központi erőforrás-governance, külön discovery/telepítés/engedélyezés/használat állapotokkal.**

Forrás: [D05 P0004-P0013](source-text/D05.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_registry_rollback.py](<../../ALL-is-One/Core/skill_registry_rollback.py>) |
| Kódmegfigyelés | Skill proposal/review/aktiválás/rollback alapok léteznek. A SkillValidationSandboxService kapott eseteredményeket értékel, nem futtat valódi sandboxot; nem teljes Developer Agent vagy resource-governance. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_proposal_package.py](<../../ALL-is-One/test_skill_proposal_package.py>); [ALL-is-One/test_skill_validation_sandbox.py](<../../ALL-is-One/test_skill_validation_sandbox.py>); [ALL-is-One/test_skill_review_activation.py](<../../ALL-is-One/test_skill_review_activation.py>); [ALL-is-One/test_skill_registry_rollback.py](<../../ALL-is-One/test_skill_registry_rollback.py>) |
| Konkrét hiány | Nincs minden erőforrástípusra közös életciklus. |
| Célmodul | Governance/Resources |
| Elfogadási feltétel | Felfedezett vagy telepített komponens nem válik automatikusan engedélyezett képességgé. |

## ALIZ-D05-02

**Hiány → forrás → kompatibilitás/licenc/biztonság/függőség → alternatíva → javaslat → jóváhagyás → staging → teszt → aktiválás → rollback.**

Forrás: [D05 P0014-P0029](source-text/D05.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_registry_rollback.py](<../../ALL-is-One/Core/skill_registry_rollback.py>) |
| Kódmegfigyelés | Skill proposal/review/aktiválás/rollback alapok léteznek. A SkillValidationSandboxService kapott eseteredményeket értékel, nem futtat valódi sandboxot; nem teljes Developer Agent vagy resource-governance. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_proposal_package.py](<../../ALL-is-One/test_skill_proposal_package.py>); [ALL-is-One/test_skill_validation_sandbox.py](<../../ALL-is-One/test_skill_validation_sandbox.py>); [ALL-is-One/test_skill_review_activation.py](<../../ALL-is-One/test_skill_review_activation.py>); [ALL-is-One/test_skill_registry_rollback.py](<../../ALL-is-One/test_skill_registry_rollback.py>) |
| Konkrét hiány | A 15 lépést összekötő állapotgép és bizonyítéklánc hiányzik. |
| Célmodul | Governance/Resources/Workflow |
| Elfogadási feltétel | Bármely kötelező ellenőrzés hiánya megakadályozza az aktiválást. |

## ALIZ-D05-03

**CORE, OPTIONAL, USER-SUPPLIED, RESTRICTED, EXTERNAL/REFERENCE, DEVELOPMENT ONLY kategóriák az összes erőforrástípusra.**

Forrás: [D05 P0030-P0047](source-text/D05.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs egységes besorolási séma és kiadási szűrés. |
| Célmodul | Governance/Resources/Registry |
| Elfogadási feltétel | Development-only elem nem kerül kiadási csomagba; restricted feltétele látható. |

## ALIZ-D05-04

**A külön felhasználói letöltés nem írja felül az erőforrás saját feltételeit.**

Forrás: [D05 P0048-P0051](source-text/D05.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs tervezett használati módra és terjesztésre ellenőrzött importkapu. |
| Célmodul | Governance/Resources/Licenses |
| Elfogadási feltétel | User-supplied besorolás önmagában nem ad commercial/training/redistribution jogosultságot. |

## ALIZ-D05-05

**Resource Registry: ID, provider, típus, cél, capability, forrás, verzió, osztály, install/enabled, adapter, platform, verification és provenance.**

Forrás: [D05 P0052-P0055](source-text/D05.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Képességmodell létezik, de nincs teljes ResourceRecord és forrás-hozzárendelés. |
| Célmodul | Governance/Resources/Registry |
| Elfogadási feltétel | Self Model minden külső képességhez konkrét verziózott erőforrást mutat. |

## ALIZ-D05-06

**Dependency Registry közvetlen/közvetett, opcionális, build/runtime, verzió-, platform- és licencfüggőséggel.**

Forrás: [D05 P0056-P0059](source-text/D05.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs függőségi gráf és kiesési hatáselemzés. |
| Célmodul | Governance/Resources/Dependencies |
| Elfogadási feltétel | Függőség eltávolítása megmutatja az érintett képességeket és fallbackeket. |

## ALIZ-D05-07

**License Registry eredeti szöveggel/hivatalos forrással, engedélyekkel, kötelezettségekkel, dátummal és review-státusszal.**

Forrás: [D05 P0060-P0063](source-text/D05.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Gépi rekord és archivált licencbizonyíték hiányzik. |
| Célmodul | Governance/Resources/Licenses |
| Elfogadási feltétel | Ismeretlen licencből nem keletkezik jóváhagyott használhatóság. |

## ALIZ-D05-08

**Eredet, upstream, verzió, hash, idő és származtatott tudás provenance-kapcsolata megőrzendő.**

Forrás: [D05 P0064-P0067](source-text/D05.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference/SenseReference/ConceptReference és nem kanonikus kapcsolatjelölt létezik; nincs betöltött nyelvi lexikon vagy teljes fogalomgráf. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A jelölt forráshivatkozása nem teljes supply-chain és derivációs gráf. |
| Célmodul | Governance/Resources/Provenance |
| Elfogadási feltétel | Egy tudáselem visszavezethető pontos letöltésre, licencre és transzformációra. |

## ALIZ-D05-09

**Külső erőforrás adapteren és normalizált szerződésen át csatlakozzon; cserélhetőség és fallback.**

Forrás: [D05 P0068-P0072](source-text/D05.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_provider.py](<../../ALL-is-One/Core/ai_provider.py>); [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Platform/openai_provider.py](<../../ALL-is-One/Platform/openai_provider.py>) |
| Kódmegfigyelés | AIProviderService cserélhető providerhatár; Core.interact_ai távoli adattovábbítási kapu, OpenAI Responses adapter létezik. Új Teacher/Validator folyamat nincs. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_ai_interaction.py](<../../ALL-is-One/test_ai_interaction.py>); [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_openai_provider.py](<../../ALL-is-One/test_openai_provider.py>) |
| Konkrét hiány | Általános resource-adapter protokoll és nyelvi adapterek hiányoznak. |
| Célmodul | Governance/Resources/Adapters |
| Elfogadási feltétel | Két backend cseréje nem változtat authorityt és a fogalmi adatkontraktust. |

## ALIZ-D05-10

**Jogosultság/adat/hálózat/külső kód és OS/runtime/hardver/API kompatibilitás értékelése.**

Forrás: [D05 P0073-P0079](source-text/D05.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs egységes integrációs értékelési rekord. |
| Célmodul | Governance/Resources/Evaluations |
| Elfogadási feltétel | Ismeretlen kód, túlzott scope vagy elégtelen memória esetén nem aktivál automatikusan. |

## ALIZ-D05-11

**Alternatíva-összevetés és indokolt IntegrationProposal változás-/kockázat-/rollback-tervvel.**

Forrás: [D05 P0080-P0087](source-text/D05.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_registry_rollback.py](<../../ALL-is-One/Core/skill_registry_rollback.py>) |
| Kódmegfigyelés | Skill proposal/review/aktiválás/rollback alapok léteznek. A SkillValidationSandboxService kapott eseteredményeket értékel, nem futtat valódi sandboxot; nem teljes Developer Agent vagy resource-governance. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_proposal_package.py](<../../ALL-is-One/test_skill_proposal_package.py>); [ALL-is-One/test_skill_validation_sandbox.py](<../../ALL-is-One/test_skill_validation_sandbox.py>); [ALL-is-One/test_skill_review_activation.py](<../../ALL-is-One/test_skill_review_activation.py>); [ALL-is-One/test_skill_registry_rollback.py](<../../ALL-is-One/test_skill_registry_rollback.py>) |
| Konkrét hiány | Skill-szintű proposal nem teljes resource-integrációs ajánlat. |
| Célmodul | Governance/Resources/Proposals |
| Elfogadási feltétel | A kiválasztott komponens alternatívái és visszaállítási terve visszakereshetők. |

## ALIZ-D05-12

**Izolált staging, funkcionális/biztonsági/regressziós/adat/erőforrás teszt, csak siker után élő aktiválás.**

Forrás: [D05 P0088-P0094](source-text/D05.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_registry_rollback.py](<../../ALL-is-One/Core/skill_registry_rollback.py>) |
| Kódmegfigyelés | Skill proposal/review/aktiválás/rollback alapok léteznek. A SkillValidationSandboxService kapott eseteredményeket értékel, nem futtat valódi sandboxot; nem teljes Developer Agent vagy resource-governance. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_proposal_package.py](<../../ALL-is-One/test_skill_proposal_package.py>); [ALL-is-One/test_skill_validation_sandbox.py](<../../ALL-is-One/test_skill_validation_sandbox.py>); [ALL-is-One/test_skill_review_activation.py](<../../ALL-is-One/test_skill_review_activation.py>); [ALL-is-One/test_skill_registry_rollback.py](<../../ALL-is-One/test_skill_registry_rollback.py>) |
| Konkrét hiány | Minden resource-típusra érvényes staging és tesztkapu nincs. |
| Célmodul | Governance/Resources/Staging |
| Elfogadási feltétel | Hibás frissítés után a korábbi élő változat használható marad. |

## ALIZ-D05-13

**Rollback/eltávolítás a fájlokkal, függőségekkel, konfigurációval és tudással; Self Model frissítése.**

Forrás: [D05 P0095-P0098](source-text/D05.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_registry_rollback.py](<../../ALL-is-One/Core/skill_registry_rollback.py>) |
| Kódmegfigyelés | Skill proposal/review/aktiválás/rollback alapok léteznek. A SkillValidationSandboxService kapott eseteredményeket értékel, nem futtat valódi sandboxot; nem teljes Developer Agent vagy resource-governance. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_proposal_package.py](<../../ALL-is-One/test_skill_proposal_package.py>); [ALL-is-One/test_skill_validation_sandbox.py](<../../ALL-is-One/test_skill_validation_sandbox.py>); [ALL-is-One/test_skill_review_activation.py](<../../ALL-is-One/test_skill_review_activation.py>); [ALL-is-One/test_skill_registry_rollback.py](<../../ALL-is-One/test_skill_registry_rollback.py>) |
| Konkrét hiány | Keresztrétegű erőforrás-eltávolítás és származtatott tudáskezelés hiányzik. |
| Célmodul | Governance/Resources/Lifecycle |
| Elfogadási feltétel | Eltávolított modell képessége nem marad elérhetőként hirdetve. |

## ALIZ-D05-14

**Használati környezet változásakor licencfelülvizsgálat; gépi döntéstámogatás nem jogi bizonyosság.**

Forrás: [D05 P0099-P0102](source-text/D05.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs használatikontextus-változásra futó licencértékelés. |
| Célmodul | Governance/Resources/Licenses |
| Elfogadási feltétel | Személyesről üzleti módra váltáskor az érintett erőforrás új reviewt kap. |

## ALIZ-D05-15

**Opcionális/külső erőforrás kiesésekor konzisztens degradált állapot és pontos képességjelzés.**

Forrás: [D05 P0103-P0106](source-text/D05.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Resource-függőség szerinti degradáció/fallback lánc nincs egységesítve. |
| Célmodul | Governance/Resources/Health |
| Elfogadási feltétel | Opcionális backend kiesése nem állítja le szükségtelenül a Core-t. |

## ALIZ-D05-16

**Language és többi képességtípus közös governance-t használjon; ne párhuzamos licenc-/installrendszereket építsünk.**

Forrás: [D05 P0107-P0143](source-text/D05.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs működő központi registry, amelyből a nyelvi nézet származhat. |
| Célmodul | Governance/Resources |
| Elfogadási feltétel | Ugyanaz az erőforrás egyetlen azonosítóval szerepel a nyelvi és modellnézetben. |

## ALIZ-D06-01

**Közös gyári tudás külön a provider súlyaitól és korábbi felhasználó személyes emlékeitől.**

Forrás: [D06 P0004-P0007](source-text/D06.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Core/foundation_knowledge_release.py](<../../ALL-is-One/Core/foundation_knowledge_release.py>) |
| Kódmegfigyelés | BirthStateLoader egyedi csomagokat és tudásazonosítókat, digestet és darabszámot kezel; FoundationKnowledgeRelease release-azonosítóhoz köt. Teljes személyes reset/migrációt nem végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_birth_state.py](<../../ALL-is-One/test_birth_state.py>); [ALL-is-One/test_foundation_knowledge_release.py](<../../ALL-is-One/test_foundation_knowledge_release.py>) |
| Konkrét hiány | Teljes kiadási tisztaság- és új példány inicializálási próba hiányzik. |
| Célmodul | Knowledge/Foundation; Identity/BirthState |
| Elfogadási feltétel | Új példányban közös csomag elérhető, korábbi owner adata és emléke nincs. |

## ALIZ-D06-02

**Alap világ/idő/digitális/emberi/kommunikációs és episztemikus fogalmak; nem teljes enciklopédia.**

Forrás: [D06 P0008-P0019](source-text/D06.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | A tényleges fogalomkészlet és a teljes tanterv fogalmonkénti megfeleltetése hiányzik. |
| Célmodul | Knowledge/Foundation |
| Elfogadási feltétel | Minden kijelölt fogalomhoz definíció, forrás, példa, ellenpélda és megértési próba tartozik. |

## ALIZ-D06-03

**Induló önismeret: komponensek, képességhatárok, Memory/Knowledge/Self, provider, Policy, approval és bizonytalanság.**

Forrás: [D06 P0020-P0032](source-text/D06.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Nincs a teljes új architektúrára frissített és kommunikációban igazolt önismereti készlet. |
| Célmodul | Identity; Knowledge/Foundation |
| Elfogadási feltétel | Saját neuralról helyesen mondja, hogy nem aktív; terveket nem mutat kész képességnek. |

## ALIZ-D06-04

**Felhasználónál épülő személyes preferencia, cél, kapcsolat és önéletrajzi tudás.**

Forrás: [D06 P0033-P0041](source-text/D06.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>); [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>); [ALL-is-One/Memory/domain.py](<../../ALL-is-One/Memory/domain.py>) |
| Kódmegfigyelés | RecordStore/StorageService és bounded WorkingMemory létezik; MemoryDomain jelöltet és tárolóelérhetőséget jelez, retrieval/consolidation/forgetting kikapcsolt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_storage.py](<../../ALL-is-One/test_storage.py>); [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs automatikus, scope-olt, felülvizsgált tartós személyes tanulási lánc. |
| Célmodul | Memory/Personal; Memory/Relationships |
| Elfogadási feltétel | Két owner személyes tudása elkülönül, és explicit javítás követhető. |

## ALIZ-D06-05

**Episztemikus alapelvek: ne találjon ki, jelezzen bizonytalanságot, ellentmondást, kérdezzen, hasonlítsa a várt/tényleges eredményt.**

Forrás: [D06 P0042-P0053](source-text/D06.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | A teljes új nyelvi út e szabályok szerinti kompetenciamérése hiányzik. |
| Célmodul | Cognition; Learning/Exams |
| Elfogadási feltétel | Hiányzó forrás és korrelációs példa esetén nem állít igazolt tényt vagy okságot. |

## ALIZ-D06-06

**Birth State: stabil identitás/alkotmány/alapelvek, de üres user/experience/relationship és kezdeti személyes Self.**

Forrás: [D06 P0054-P0087](source-text/D06.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Core/foundation_knowledge_release.py](<../../ALL-is-One/Core/foundation_knowledge_release.py>) |
| Kódmegfigyelés | BirthStateLoader egyedi csomagokat és tudásazonosítókat, digestet és darabszámot kezel; FoundationKnowledgeRelease release-azonosítóhoz köt. Teljes személyes reset/migrációt nem végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_birth_state.py](<../../ALL-is-One/test_birth_state.py>); [ALL-is-One/test_foundation_knowledge_release.py](<../../ALL-is-One/test_foundation_knowledge_release.py>) |
| Konkrét hiány | A loader nem teljes ötrétegű identitás- és személyes adatkezdőállapot. |
| Célmodul | Identity/BirthState |
| Elfogadási feltétel | Tiszta telepítési próba igazolja mindegyik előírt induló állapotot. |

## ALIZ-D06-07

**Verziózott, auditálható, lokalizált Foundation, shared/personal/memory/hypothesis rétegek elkülönítésével.**

Forrás: [D06 P0088-P0119](source-text/D06.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | Frissítéskori személyes adatmegőrzés és rétegek teljes közös lifecycle-ja hiányzik. |
| Célmodul | Knowledge; Memory; Learning |
| Elfogadási feltétel | Foundation-frissítés nem írja felül az owner személyes rekordjait. |

## ALIZ-D07-01

**Teljes tudástérkép a tartalom/import előtt, Constitution/Policy/Self/Capability/Provider/Personal/Memory határok megtartásával.**

Forrás: [D07 P0006-P0026](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | A meglevő packok nem teljes követelmény-fogalom függőségi térkép. |
| Célmodul | Knowledge/Foundation |
| Elfogadási feltétel | Az előírt fogalmak és a csomagok között gépileg ellenőrizhető megfeleltetés készül. |

## ALIZ-D07-02

**SELF & SYSTEM: rendszer, Core, provider, Skill, Agent, Memory, Knowledge, Self, Policy, Capability, Platform, Interaction, Integration.**

Forrás: [D07 P0028-P0042](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | Az új domainhatárokhoz és aktuális runtimehoz kötött fogalmi lefedés hiányzik. |
| Célmodul | Knowledge/Foundation/SelfSystem |
| Elfogadási feltétel | Fogalmi definíció nem válaszol hamis aktuális készültséggel. |

## ALIZ-D07-03

**EPISTEMICS: tény, állítás, megfigyelés, forrás, bizonyíték, következtetés, hipotézis, vélemény, javaslat, bizonytalanság, konfliktus, felülvizsgálat.**

Forrás: [D07 P0043-P0057](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | Külön fogalmi és használati lefedettség, teljes példakészlet hiányzik. |
| Célmodul | Knowledge/Foundation/Epistemics |
| Elfogadási feltétel | Egy user report és egy igazolt tény eltérő állapotban jut a válaszba. |

## ALIZ-D07-04

**LOGIC & CAUSALITY: feltételek, korreláció/okság, valószínűség, alternatíva, ellenpélda, idő, kontrafaktuális és logikai műveletek.**

Forrás: [D07 P0058-P0069](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | A teljes fogalmi kapcsolatgráf és alkalmazási vizsga nincs hozzárendelve. |
| Célmodul | Knowledge/Foundation/Logic |
| Elfogadási feltétel | Szükséges/elégséges feltétel és korreláció/okság ellenpéldáit helyesen kezeli. |

## ALIZ-D07-05

**WORLD MODEL: entitás, személy, hely, esemény, állapot, folyamat, idő/tér/mennyiség, reláció és rész–egész.**

Forrás: [D07 P0070-P0086](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | Nem igazolt a teljes felsorolt ontológiai készlet alkalmazása. |
| Célmodul | Knowledge/Foundation/World |
| Elfogadási feltétel | Esemény/állapot és rész–egész példákban megőrzi a fogalmi különbséget. |

## ALIZ-D07-06

**HUMAN & SOCIAL: cél, szükséglet, preferencia, beleegyezés, magántér, tulajdon, szerep, bizalom és társas bizonytalanság.**

Forrás: [D07 P0087-P0103](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | Kompetenciateszt és személyes/társas scope-hoz kötés hiányzik. |
| Célmodul | Knowledge/Foundation/Human |
| Elfogadási feltétel | Hallgatásból nem vezet le beleegyezést, mosolyból nem igazolt belső állapotot. |

## ALIZ-D07-07

**DIGITAL WORLD: fájl/mappa/app/process/service/OS/network/device/data/version/backup/permission/auth/API/local–remote.**

Forrás: [D07 P0104-P0123](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | Minden fogalom tényleges platformállapothoz és példákhoz rendelése nincs igazolva. |
| Célmodul | Knowledge/Foundation/Digital |
| Elfogadási feltétel | Backup nevű fájlt nem tekint ellenőrzött mentésnek; local/remote adatút külön marad. |

## ALIZ-D07-08

**ACTION & CONSEQUENCE: várakozás/eredmény, kockázat, visszafordíthatóság, részleges/hibás/káros/ismeretlen eredmény és approval.**

Forrás: [D07 P0124-P0137](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | Fogalmak és tényleges outcome szerződések teljes megfeleltetése hiányzik. |
| Célmodul | Knowledge/Foundation/Action |
| Elfogadási feltétel | Ismeretlen vagy részleges eredmény nem jelenik meg sikeres teljesítésként. |

## ALIZ-D07-09

**LEARNING & SELF-CORRECTION: megfigyeléstől hipotézisen át kontrollált kanonizálás és elavulás/korrekció.**

Forrás: [D07 P0138-P0150](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Tananyagból futó teljes állapotváltási és önkorrekciós lánc hiányzik. |
| Célmodul | Learning/Lifecycle |
| Elfogadási feltétel | Ismétlés önmagában nem kanonizál; cáfolat felülvizsgálatot indít. |

## ALIZ-D07-10

**Tudáselem stabil ID, név, definíció, kapcsolatok, működési elvek, példa/ellenpélda, tiltott feltételezés, provenance, státusz, verzió és teszt.**

Forrás: [D07 P0151-P0178](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | A jelenlegi séma nem tartalmaz minden fogalmi/relációs és vizsgamezőt. |
| Célmodul | Knowledge/Concepts; Knowledge/Foundation |
| Elfogadási feltétel | Sémahű tudáselem minden mezője forrásolt és verziózható; hiányzó evidence nem kap kész státuszt. |

## ALIZ-D07-11

**Negatív tudás kötelező: mi nem következik biztosan egy megfigyelésből.**

Forrás: [D07 P0179-P0205](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | A teljes negatív példakatalógus és viselkedési mérése hiányzik. |
| Célmodul | Knowledge/Foundation/NegativeKnowledge |
| Elfogadási feltétel | A felsorolt nyolc tiltott automatikus következtetést új példákon is elkerüli. |

## ALIZ-D07-12

**80–150 irányadó fogalom, deduplikáció, függőségi háló, forrás, ellentmondás/torzításvizsgálat és teszt; minőség fontosabb a számnál.**

Forrás: [D07 P0206-P0219](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/foundation_knowledge.py](<../../ALL-is-One/Core/foundation_knowledge.py>); [ALL-is-One/Core/foundation_knowledge_catalog.py](<../../ALL-is-One/Core/foundation_knowledge_catalog.py>); [ALL-is-One/Core/foundation_knowledge_service.py](<../../ALL-is-One/Core/foundation_knowledge_service.py>) |
| Kódmegfigyelés | FoundationKnowledgePack validált hu/en állításokat, forrást, korlátot és ellenpéldát kezel; a katalógus egyedi ID-t és domainlefedést ellenőriz. A teljes tanterv lefedése ettől nem bizonyított. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_foundation_knowledge.py](<../../ALL-is-One/test_foundation_knowledge.py>); [ALL-is-One/test_foundation_knowledge_catalog.py](<../../ALL-is-One/test_foundation_knowledge_catalog.py>) |
| Konkrét hiány | A katalógus minimum darabszámtesztje nem teljes tartalmi elfogadás. |
| Célmodul | Learning/Exams; Knowledge/Foundation |
| Elfogadási feltétel | Minden domain tartalmi reviewt kap, a darabszám önmagában nem elegendő a megfeleléshez. |

## ALIZ-D07-13

**Gyári csomagból kizárandó személyes emlék/preferencia, kész világnézet, kötődés, nem igazolt internetes és provider-állítás.**

Forrás: [D07 P0220-P0230](source-text/D07.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Core/foundation_knowledge_release.py](<../../ALL-is-One/Core/foundation_knowledge_release.py>) |
| Kódmegfigyelés | BirthStateLoader egyedi csomagokat és tudásazonosítókat, digestet és darabszámot kezel; FoundationKnowledgeRelease release-azonosítóhoz köt. Teljes személyes reset/migrációt nem végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_birth_state.py](<../../ALL-is-One/test_birth_state.py>); [ALL-is-One/test_foundation_knowledge_release.py](<../../ALL-is-One/test_foundation_knowledge_release.py>) |
| Konkrét hiány | Automatikus adatvédelmi/tartalmi kiadási ellenőrzés és dokumentált acceptance hiányzik. |
| Célmodul | Knowledge/Foundation/Release |
| Elfogadási feltétel | Személyes vagy nem igazolt tesztadatot tartalmazó csomag nem fogadható el kiadásra. |

## ALIZ-D08-01

**Foundation, külső forrás és élő emberi egyeztetés külön eredetű tanítási csatorna.**

Forrás: [D08 P0004-P0009](source-text/D08.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs mindhárom csatornát egységesen kezelő ingestion session. |
| Célmodul | Knowledge/Ingestion |
| Elfogadási feltétel | Azonos állítás eltérő forrásból is megőrzi saját eredetét és scope-ját. |

## ALIZ-D08-02

**Teljes feldolgozás: azonosítás, extrakció, szegmentálás, értelmezés, entitás/reláció, claim, osztályozás, evidence, konfliktus, tisztázás, review, kanonizálás.**

Forrás: [D08 P0010-P0046](source-text/D08.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A részszolgáltatások nincsenek teljes dokumentum → ellenőrzött tudás folyamattá kötve. |
| Célmodul | Knowledge/Ingestion; Learning/Teaching |
| Elfogadási feltétel | Egy dokumentum feldolgozása pontos forráshelyű, reviewzott tudáselemhez vezet duplikáció nélkül. |

## ALIZ-D08-03

**AI értelmezés csak javasolt strukturált reprezentáció; entitás/idő/okság/bizonytalanság elkülönítve.**

Forrás: [D08 P0047-P0057](source-text/D08.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | LanguageDomain csak átmeneti burkolót készít; StructuredMeaning NOT_INTERPRETED, MeaningDiff NOT_EVALUATED; meglévő user_interaction szűk helyi routing/provider út. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>) |
| Konkrét hiány | Nincs működő szemantikai dokumentumértelmezés és Knowledge Object Builder. |
| Célmodul | Language/Semantics; Knowledge/Ingestion |
| Elfogadási feltétel | A forrásban nem szereplő AI-kiegészítés nem kerül elfogadott tudásba. |

## ALIZ-D08-04

**Személyes, többértelmű, érték/célkonfliktusos tartalom élő tisztázása, a válasz típusának megtartásával.**

Forrás: [D08 P0058-P0068](source-text/D08.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs tanítási clarification loop; személyes válasz nem kap automatikus világtény státuszt. |
| Célmodul | Learning/Teaching; Language/Dialogue |
| Elfogadási feltétel | Preferencia pontosítása csak az adott owner scope-ját módosítja. |

## ALIZ-D08-05

**Tanítási visszacsatolás és későbbi tapasztalat alapján felülvizsgálat.**

Forrás: [D08 P0069-P0091](source-text/D08.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs tartós TeachingTrace és új bizonyítékból automatikusan előkészített review. |
| Célmodul | Learning/Review |
| Elfogadási feltétel | Új ellentmondó tapasztalat régi tudáselemet auditált reviewhoz kapcsol. |

## ALIZ-D08-06

**TRANSIENT/OBSERVED/REPORTED/INFERRED/HYPOTHESIS/SUPPORTED/CANONICAL/CONTRADICTED/RETIRED megkülönböztetése.**

Forrás: [D08 P0092-P0102](source-text/D08.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Meglévő truth/proposal/lifecycle enumok közös mappingje nincs lezárva. |
| Célmodul | Knowledge/Contracts; Learning/Lifecycle |
| Elfogadási feltétel | A reported állítás nem olvad össze observed vagy canonical állapottal. |

## ALIZ-D08-07

**Shared, personal, relationship, self, experience és hypothesis tárak eltérő szerepe és scope-ja.**

Forrás: [D08 P0103-P0110](source-text/D08.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>); [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>); [ALL-is-One/Memory/domain.py](<../../ALL-is-One/Memory/domain.py>) |
| Kódmegfigyelés | RecordStore/StorageService és bounded WorkingMemory létezik; MemoryDomain jelöltet és tárolóelérhetőséget jelez, retrieval/consolidation/forgetting kikapcsolt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_storage.py](<../../ALL-is-One/test_storage.py>); [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Egységes domain-routing, retrieval és tartós scope-ellenőrzés hiányzik. |
| Célmodul | Memory; Knowledge |
| Elfogadási feltétel | Más owner/projekt tudása nem kerül az aktuális kontextusba jogosulatlanul. |

## ALIZ-D08-08

**Sorrendezett curriculum és kompetenciapróbák; strukturált tanítás nem neurális súlytréning.**

Forrás: [D08 P0111-P0124](source-text/D08.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime DISABLED; infer hibát ad, modellbetöltés, súlyok, tanítás és inferencia nincs. A magyar nyelvi szerep metaadat. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Curriculum futtató és tanítási/kompetenciaállapot még nincs. |
| Célmodul | Learning/Curriculum; Learning/Exams |
| Elfogadási feltétel | Tudásimport után a neural továbbra is disabled, amíg külön nem aktiválják. |

## ALIZ-D08-09

**Forrás/evidence megőrzése, kontrollált write, személyes adat elkülönítése; tanulás nem írja át a Constitution/Policy-t és nem ad jogot.**

Forrás: [D08 P0125-P0160](source-text/D08.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Végigfutó ingestion út negatív és regressziós próbái hiányoznak. |
| Célmodul | Knowledge/Ingestion; Core/CoreKernel |
| Elfogadási feltétel | Rosszindulatú tananyag authorityváltási utasítását adatként kezeli és nem hajtja végre. |

## ALIZ-D10-01

**Identity/Policy/Core stabilitás és külső capability-bővítés modellcsere mellett.**

Forrás: [D10 P0004-P0009](source-text/D10.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>); [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>) |
| Kódmegfigyelés | IdentityRegistry és local owner alap, bizonyítékból épülő SelfModel létezik; egységes ötrétegű verziózott CoreIdentity nincs. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Egységes CoreIdentity és új képességekhez teljes migrációs/kompatibilitási lánc hiányzik. |
| Célmodul | Identity; Capabilities |
| Elfogadási feltétel | Provider vagy skill cseréje nem módosítja az owner/instance/alkotmány kapcsolatot. |

## ALIZ-D10-02

**Szakmai/üzleti/otthoni agentcsomagok konfigurációként, a közös Core fölött.**

Forrás: [D10 P0010-P0028](source-text/D10.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs ilyen működő konfigurált agentcsomag; a felsorolás példatér, nem kötelező első körös terméklista. |
| Célmodul | Capabilities/ExternalRuntime |
| Elfogadási feltétel | Egy demonstrációs csomag csak deklarált capabilityket kap és nem vált Core-rá. |

## ALIZ-D10-03

**Új trust/resource/security fogalom esetén általános interfész bővíthető, alapelvek automatikus módosítása nélkül.**

Forrás: [D10 P0029-P0036](source-text/D10.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Nincs új kontraktusok kompatibilitási és migrációs kapuja. |
| Célmodul | Core/Contracts; Capabilities |
| Elfogadási feltétel | Nem kifejezhető scope esetén kontrollált unsupported állapot, nem implicit korlátlan jog. |

## ALIZ-D10-04

**Új funkció agent/skill/adapter/provider útján, Policy-ellenőrzéssel kapcsolódjon.**

Forrás: [D10 P0037-P0041](source-text/D10.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_registry_rollback.py](<../../ALL-is-One/Core/skill_registry_rollback.py>) |
| Kódmegfigyelés | Skill proposal/review/aktiválás/rollback alapok léteznek. A SkillValidationSandboxService kapott eseteredményeket értékel, nem futtat valódi sandboxot; nem teljes Developer Agent vagy resource-governance. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_proposal_package.py](<../../ALL-is-One/test_skill_proposal_package.py>); [ALL-is-One/test_skill_validation_sandbox.py](<../../ALL-is-One/test_skill_validation_sandbox.py>); [ALL-is-One/test_skill_review_activation.py](<../../ALL-is-One/test_skill_review_activation.py>); [ALL-is-One/test_skill_registry_rollback.py](<../../ALL-is-One/test_skill_registry_rollback.py>) |
| Konkrét hiány | Általános komponens-életciklus és end-to-end integrációs teszt hiányzik. |
| Célmodul | Capabilities; Governance/Resources |
| Elfogadási feltétel | Új skill regisztrációja után csak review/aktiválás teszi használhatóvá. |

## ALIZ-D11-01

**Beszélőazonosítás és érzékeny információ védelme bizonytalan beszélőnél.**

Forrás: [D11 P0006-P0007](source-text/D11.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/voice_authority.py](<../../ALL-is-One/Core/voice_authority.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>); [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>) |
| Kódmegfigyelés | VoiceDirectiveGate profil/recognition állapotot értékel; voice session és átmeneti transcript út létezik. A profil nem biometrikus speaker recognition implementáció, a transcript nem hitelesített szólista. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_authority.py](<../../ALL-is-One/test_voice_authority.py>); [ALL-is-One/test_voice_session.py](<../../ALL-is-One/test_voice_session.py>); [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Nincs valós speaker-recognition backend és titkos információk TTS előtti közös kapuja. |
| Célmodul | Interaction/Speech; Security/Voice |
| Elfogadási feltétel | Ismeretlen beszélő előtt érzékeny tartalom nem hangzik el; hangjelölt önmagában nem owner-auth. |
| Elsőbbség / eltérés | A D11 Apex-leírása külső termékállítás, ebben az auditban nem igazolt. Anti-loop nem jogosít kockázatos találgatásra; D65/user authority-határ elsőbbséget élvez. |

## ALIZ-D11-02

**Szószintű STT confidence és célzott, kontextus/kockázat arányos visszakérdezés.**

Forrás: [D11 P0008-P0010](source-text/D11.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/voice_authority.py](<../../ALL-is-One/Core/voice_authority.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>); [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>) |
| Kódmegfigyelés | VoiceDirectiveGate profil/recognition állapotot értékel; voice session és átmeneti transcript út létezik. A profil nem biometrikus speaker recognition implementáció, a transcript nem hitelesített szólista. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_authority.py](<../../ALL-is-One/test_voice_authority.py>); [ALL-is-One/test_voice_session.py](<../../ALL-is-One/test_voice_session.py>); [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Nincs szóspan/alternatíva/confidence átadás és célzott repair. |
| Célmodul | Language/Input/Speech; Language/UncertaintyRepair |
| Elfogadási feltétel | Bizonytalan név/szám/negáció esetén csak az érintett részre kérdez vissza. |
| Elsőbbség / eltérés | A D11 Apex-leírása külső termékállítás, ebben az auditban nem igazolt. Anti-loop nem jogosít kockázatos találgatásra; D65/user authority-határ elsőbbséget élvez. |

## ALIZ-D11-03

**Anti-loop: ismételt bizonytalanságot ne végtelen visszakérdezés kezeljen.**

Forrás: [D11 P0011-P0013](source-text/D11.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | LanguageDomain csak átmeneti burkolót készít; StructuredMeaning NOT_INTERPRETED, MeaningDiff NOT_EVALUATED; meglévő user_interaction szűk helyi routing/provider út. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>) |
| Konkrét hiány | Nincs javítási próbák állapota és kockázatfüggő kilépési szabály. |
| Célmodul | Language/UncertaintyRepair |
| Elfogadási feltétel | Ismételt sikertelen javításkor megáll/alternatívát kér; high-risk esetben nem találgat végrehajtható célt. |
| Elsőbbség / eltérés | A D11 Apex-leírása külső termékállítás, ebben az auditban nem igazolt. Anti-loop nem jogosít kockázatos találgatásra; D65/user authority-határ elsőbbséget élvez. |

## ALIZ-D11-04

**Teljes audio → transcript → identitás/Policy → clarification → Core → válasz/TTS/audit lánc.**

Forrás: [D11 P0014-P0024](source-text/D11.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/voice_authority.py](<../../ALL-is-One/Core/voice_authority.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>); [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>) |
| Kódmegfigyelés | VoiceDirectiveGate profil/recognition állapotot értékel; voice session és átmeneti transcript út létezik. A profil nem biometrikus speaker recognition implementáció, a transcript nem hitelesített szólista. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_authority.py](<../../ALL-is-One/test_voice_authority.py>); [ALL-is-One/test_voice_session.py](<../../ALL-is-One/test_voice_session.py>); [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | A voice és nyelvi/authority rétegek egységes végigfutó összekötése és személyes próbája hiányzik. |
| Célmodul | Interaction/Speech; Language; Core/CoreKernel |
| Elfogadási feltétel | Ugyanaz a beszélgetési forduló végig követhető, partial nem indít műveletet és TTS státusz igazolt. |
| Elsőbbség / eltérés | A D11 Apex-leírása külső termékállítás, ebben az auditban nem igazolt. Anti-loop nem jogosít kockázatos találgatásra; D65/user authority-határ elsőbbséget élvez. |

## ALIZ-D11-05

**Beszélői evidence Policy-bemenet, kockázatarányos megerősítés és hangcsatorna integrációja.**

Forrás: [D11 P0025-P0037](source-text/D11.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/voice_authority.py](<../../ALL-is-One/Core/voice_authority.py>); [ALL-is-One/Core/voice_session.py](<../../ALL-is-One/Core/voice_session.py>); [ALL-is-One/Interaction/voice_capture.py](<../../ALL-is-One/Interaction/voice_capture.py>); [ALL-is-One/Interaction/voice_session_gateway.py](<../../ALL-is-One/Interaction/voice_session_gateway.py>) |
| Kódmegfigyelés | VoiceDirectiveGate profil/recognition állapotot értékel; voice session és átmeneti transcript út létezik. A profil nem biometrikus speaker recognition implementáció, a transcript nem hitelesített szólista. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_voice_authority.py](<../../ALL-is-One/test_voice_authority.py>); [ALL-is-One/test_voice_session.py](<../../ALL-is-One/test_voice_session.py>); [ALL-is-One/test_voice_session_gateway.py](<../../ALL-is-One/test_voice_session_gateway.py>) |
| Konkrét hiány | Valós recognition-evidence és jogosultság összekötése nincs teljesen megvalósítva. |
| Célmodul | Security/Voice; Language/Dialogue |
| Elfogadási feltétel | Ugyanazt a kérést eltérő jogosultságú beszélőnél eltérően kezeli, spoof/unknown eset fail-closed. |
| Elsőbbség / eltérés | A D11 Apex-leírása külső termékállítás, ebben az auditban nem igazolt. Anti-loop nem jogosít kockázatos találgatásra; D65/user authority-határ elsőbbséget élvez. |

## ALIZ-D12-01

**Párhuzamos kogníció evidence/eredet/bizonytalanság megőrzésével, külön a végrehajtási authoritytól.**

Forrás: [D12 P0005-P0010](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognitive_integration.py](<../../ALL-is-One/Core/cognitive_integration.py>) |
| Kódmegfigyelés | A Core/cognitive_integration.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognitive_integration.py](<../../ALL-is-One/test_cognitive_integration.py>) |
| Konkrét hiány | A teljes csatornaháló és természetes nyelvi feldolgozás nincs összeépítve. |
| Célmodul | Cognition/Integration |
| Elfogadási feltétel | Ellentmondó csatornák nem olvadnak össze egyetlen indokolatlan biztos döntéssé. |

## ALIZ-D12-02

**Multimodális perception: forrásazonosított események, entitások, szegmentálás és időrend.**

Forrás: [D12 P0085-P0088](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/perception_input.py](<../../ALL-is-One/Core/perception_input.py>) |
| Kódmegfigyelés | A Core/perception_input.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_perception_input.py](<../../ALL-is-One/test_perception_input.py>) |
| Konkrét hiány | Normalizált scalár percept van; tényleges multimodális/nyelvi értelmezés nincs. |
| Célmodul | Cognition/Perception; Language/Input |
| Elfogadási feltétel | Szöveg, átirat és szenzor állítása megőrzi eltérő truth/source státuszát. |

## ALIZ-D12-03

**Attention prioritás: újdonság, kockázat, cél, tapasztalat, időkritikusság és személyes jelentőség.**

Forrás: [D12 P0089-P0096](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/attention_salience.py](<../../ALL-is-One/Core/attention_salience.py>) |
| Kódmegfigyelés | A Core/attention_salience.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_attention_salience.py](<../../ALL-is-One/test_attention_salience.py>) |
| Konkrét hiány | Determinista pontozó van; a releváns jelek automatikus előállítása és teljes bekötés hiányzik. |
| Célmodul | Cognition/Attention |
| Elfogadási feltétel | Azonos bemenet azonos sorrendet ad; sürgős veszélyjel nem vész el a zajban. |

## ALIZ-D12-04

**Aktuális mentális munkatér és epizodikus eseménylánc kontextussal/következménnyel.**

Forrás: [D12 P0101-P0106](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>) |
| Kódmegfigyelés | A Core/working_memory.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>) |
| Konkrét hiány | Bounded revisioned munkatér létezik; tartós epizódokkal és nyelvi state-tel összekötés hiányzik. |
| Célmodul | Cognition/WorkingMemory; Memory/Episodic |
| Elfogadási feltétel | Fordulóváltás és újraindítás során csak a megfelelő élettartamú elem marad elérhető. |

## ALIZ-D12-05

**Szemantikus, kapcsolati, önmodell és procedurális tudás külön kognitív csatorna.**

Forrás: [D12 P0107-P0118](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognitive_channels.py](<../../ALL-is-One/Core/cognitive_channels.py>) |
| Kódmegfigyelés | A Core/cognitive_channels.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognitive_channels.py](<../../ALL-is-One/test_cognitive_channels.py>) |
| Konkrét hiány | Csatornareferenciák nem teljes lekérdező és procedurális tanulási szolgáltatások. |
| Célmodul | Cognition/Channels; Knowledge; Memory |
| Elfogadási feltétel | Azonos kérdésnél az eltérő csatornák eredete és ellentmondása megmarad. |

## ALIZ-D12-06

**Társas modell és saját rendszerállapot/interocepció a kognitív kontextusban.**

Forrás: [D12 P0119-P0124](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Teljes személyes és állapotfüggő nyelvi összekötés hiányzik. |
| Célmodul | Cognition/Social; Core/SelfModel |
| Elfogadási feltétel | Elavult hardveradat vagy következtetett személyállapot nem válik igazolt friss ténnyé. |

## ALIZ-D12-07

**World Model: entitás, állapot, reláció, idő, kauzális hipotézis, korlát és bizonytalanság.**

Forrás: [D12 P0125-P0134](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/world_model.py](<../../ALL-is-One/Core/world_model.py>) |
| Kódmegfigyelés | A Core/world_model.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_world_model.py](<../../ALL-is-One/test_world_model.py>) |
| Konkrét hiány | Szűk snapshot modellből nincs teljes tartós világmodell-frissítési lánc. |
| Célmodul | Cognition/WorldModel |
| Elfogadási feltétel | Egymásnak ellentmondó és eltérő időpontú állapotok forrással elkülönülnek. |

## ALIZ-D12-08

**Korrelációból csak külön bizonyíték/review mellett válhat megerősített oksági tudás.**

Forrás: [D12 P0135-P0142](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/causal_reasoning.py](<../../ALL-is-One/Core/causal_reasoning.py>) |
| Kódmegfigyelés | A Core/causal_reasoning.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_causal_reasoning.py](<../../ALL-is-One/test_causal_reasoning.py>) |
| Konkrét hiány | Kauzális állapotséma van; bizonyítékértékelő és tanításból működő életciklus hiányzik. |
| Célmodul | Cognition/Reasoning/Causal |
| Elfogadási feltétel | Puszta együttjárás nem kap confirmed státuszt; cáfolat felülvizsgálatot okoz. |

## ALIZ-D12-09

**Prediction/simulation/consequence/uncertainty/counterfactual képesség.**

Forrás: [D12 P0143-P0149](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/prediction_simulation.py](<../../ALL-is-One/Core/prediction_simulation.py>) |
| Kódmegfigyelés | A Core/prediction_simulation.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_prediction_simulation.py](<../../ALL-is-One/test_prediction_simulation.py>) |
| Konkrét hiány | Scenárió-adatkontraktus van; tényleges szimuláció és kontrafaktuális generálás nincs teljesen megépítve. |
| Célmodul | Cognition/Reasoning/Prediction |
| Elfogadási feltétel | Hipotetikus kimenet nem lesz megtörtént esemény, feltételezései visszakereshetők. |

## ALIZ-D12-10

**Értékértékelés a Constitution, cél, kár/haszon, autonómia, privacy és hosszú táv mentén; nem Policy.**

Forrás: [D12 P0150-P0160](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/value_evaluation.py](<../../ALL-is-One/Core/value_evaluation.py>) |
| Kódmegfigyelés | A Core/value_evaluation.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_value_evaluation.py](<../../ALL-is-One/test_value_evaluation.py>) |
| Konkrét hiány | Megadott értékelések összesítése van; helyzetből teljes értékelemzés hiányzik. |
| Célmodul | Cognition/Values |
| Elfogadási feltétel | Magas hasznossági pont sem enged meg Policy által tiltott műveletet. |

## ALIZ-D12-11

**Célok, prioritások, függőségek, határidők, konfliktusok és tanulási hiányok.**

Forrás: [D12 P0161-P0166](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/goal_model.py](<../../ALL-is-One/Core/goal_model.py>) |
| Kódmegfigyelés | A Core/goal_model.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_goal_model.py](<../../ALL-is-One/test_goal_model.py>) |
| Konkrét hiány | Célalapmodell nem teljes tartós goal/task/nyelvi integráció. |
| Célmodul | Cognition/Goals |
| Elfogadási feltétel | Ellentmondó célok tisztázást kapnak, nem jogosultságbővítő automatikus feladatot. |

## ALIZ-D12-12

**Jelentőség/affektív súlyozás sürgősség, veszély, lehetőség, kötődés, veszteség, újdonság, történet alapján.**

Forrás: [D12 P0167-P0176](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/significance_weighting.py](<../../ALL-is-One/Core/significance_weighting.py>) |
| Kódmegfigyelés | A Core/significance_weighting.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_significance_weighting.py](<../../ALL-is-One/test_significance_weighting.py>) |
| Konkrét hiány | Súlyozási foundation van; kontextusból származtatás és kalibráció hiányzik. |
| Célmodul | Cognition/Significance |
| Elfogadási feltétel | A súlyok forrásolt funkcionális jelzések, nem emberi érzelem vagy diagnózis állításai. |

## ALIZ-D12-13

**Cognitive Integration együtt kezel evidence/confidence/relevance/goal/risk/value/conflict/time/source jeleket.**

Forrás: [D12 P0177-P0187](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognitive_integration.py](<../../ALL-is-One/Core/cognitive_integration.py>) |
| Kódmegfigyelés | A Core/cognitive_integration.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognitive_integration.py](<../../ALL-is-One/test_cognitive_integration.py>) |
| Konkrét hiány | Referenciák gyűjtése van; a teljes dimenziókészlet és értékelő orchestration hiányzik. |
| Célmodul | Cognition/Integration |
| Elfogadási feltétel | Egyező referencia nem dupláz bizonyítékot; időben lejárt forrás láthatóan korlátoz. |

## ALIZ-D12-14

**Alternatívák közt explicit NO ACTION és nem végrehajtható CognitiveDecisionProposal.**

Forrás: [D12 P0188-P0196](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognitive_decision.py](<../../ALL-is-One/Core/cognitive_decision.py>) |
| Kódmegfigyelés | A Core/cognitive_decision.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognitive_decision.py](<../../ALL-is-One/test_cognitive_decision.py>) |
| Konkrét hiány | Kognitív javaslati alap nincs teljes Language→Core operation folyamatba kötve. |
| Célmodul | Cognition/Decision; Core/Contracts |
| Elfogadási feltétel | A javaslat nem indít végrehajtást; NO ACTION választható és indokolható. |

## ALIZ-D12-15

**Metakogníció: tudáshiány, gyenge forrás, ellentmondás, AI-torzítás, alternatívák és tisztázási igény.**

Forrás: [D12 P0197-P0205](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/metacognition_expansion.py](<../../ALL-is-One/Core/metacognition_expansion.py>) |
| Kódmegfigyelés | A Core/metacognition_expansion.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_metacognition_expansion.py](<../../ALL-is-One/test_metacognition_expansion.py>) |
| Konkrét hiány | Megadott evidence-referencia értékelés van; teljes szövegalapú önellenőrzés hiányzik. |
| Célmodul | Cognition/Reflection |
| Elfogadási feltétel | Hiányzó evidence vagy kevés alternatíva explicit nyitott kérdésként jelenik meg. |

## ALIZ-D12-16

**Clarification okok: value/goal conflict, causal confidence, evidence, identity, social és high-impact uncertainty.**

Forrás: [D12 P0206-P0214](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/clarification_expansion.py](<../../ALL-is-One/Core/clarification_expansion.py>) |
| Kódmegfigyelés | A Core/clarification_expansion.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_clarification_expansion.py](<../../ALL-is-One/test_clarification_expansion.py>) |
| Konkrét hiány | Tisztázási alapból nincs végigfutó párbeszédes kérdés-válasz-javítás. |
| Célmodul | Language/Dialogue; Cognition/Clarification |
| Elfogadási feltétel | A pontosítás csak az érintett bizonytalanságot oldja, nem ad műveleti engedélyt. |

## ALIZ-D12-17

**Kognitív döntés után operation/policy/authorization/authentication/approval/execution lánc.**

Forrás: [D12 P0215-P0218](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Az új nyelvi és kognitív szerződések teljes kompatibilis illesztése hiányzik. |
| Célmodul | Core/CoreKernel |
| Elfogadási feltétel | Kognitív fejlettség vagy confidence nem helyettesíti a szükséges jogosultságot. |

## ALIZ-D12-18

**ExecutionExpectation és várt/tényleges eredmény összevetése success/partial/unexpected/failure/harmful/unknown állapotokkal.**

Forrás: [D12 P0219-P0226](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/outcome_evaluation.py](<../../ALL-is-One/Core/outcome_evaluation.py>) |
| Kódmegfigyelés | A Core/outcome_evaluation.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_outcome_evaluation.py](<../../ALL-is-One/test_outcome_evaluation.py>) |
| Konkrét hiány | Natív és külső műveletekből teljes hiteles outcome-bekötés hiányzik. |
| Célmodul | Cognition/Outcome |
| Elfogadási feltétel | Hiányzó visszaigazolást UNKNOWN-ként kezel, nem SUCCESS-ként. |

## ALIZ-D12-19

**Csak jelentős, új, következményes, célreleváns, visszajelzett vagy ismételt eseményből ExperienceCandidate.**

Forrás: [D12 P0227-P0228](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/experience_formation.py](<../../ALL-is-One/Core/experience_formation.py>) |
| Kódmegfigyelés | A Core/experience_formation.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_experience_formation.py](<../../ALL-is-One/test_experience_formation.py>) |
| Konkrét hiány | Jelöltképző foundation van; teljes tartós tapasztalati szűrés és review hiányzik. |
| Célmodul | Cognition/Experience; Memory |
| Elfogadási feltétel | Hétköznapi zaj nem kerül automatikusan tartós emlékbe; jelölt forrása megmarad. |

## ALIZ-D12-20

**Tanulási életciklus köztes állapotokkal és kontrollált kanonikus írással.**

Forrás: [D12 P0229-P0238](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_consolidation.py](<../../ALL-is-One/Core/learning_consolidation.py>) |
| Kódmegfigyelés | A Core/learning_consolidation.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_consolidation.py](<../../ALL-is-One/test_learning_consolidation.py>) |
| Konkrét hiány | Korlátozott előreléptetés van; teljes státuszkészlet és canonical write integráció hiányzik. |
| Célmodul | Learning/Lifecycle |
| Elfogadási feltétel | Ismétlés/hipotézis nem kanonizál review nélkül; cáfolat és elavulás kezelhető. |

## ALIZ-D12-21

**Offline konszolidáció: deduplikáció, konfliktus, kapcsolatok, időrend, hipotézis-review, összegzés, elavulás, kérdések.**

Forrás: [D12 P0239-P0249](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>); [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>); [ALL-is-One/Memory/domain.py](<../../ALL-is-One/Memory/domain.py>) |
| Kódmegfigyelés | RecordStore/StorageService és bounded WorkingMemory létezik; MemoryDomain jelöltet és tárolóelérhetőséget jelez, retrieval/consolidation/forgetting kikapcsolt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_storage.py](<../../ALL-is-One/test_storage.py>); [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs háttérkonszolidáció és felülvizsgált memóriafrissítési folyamat. |
| Célmodul | Memory/Consolidation |
| Elfogadási feltétel | Háttérfeldolgozás csak jelöltet hoz létre; owner scope és audit megmarad. |

## ALIZ-D12-22

**Technikai, történeti, kapcsolati, érték- és kompetencia-énkép.**

Forrás: [D12 P0250-P0262](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/autobiographical_self.py](<../../ALL-is-One/Core/autobiographical_self.py>) |
| Kódmegfigyelés | A Core/autobiographical_self.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_autobiographical_self.py](<../../ALL-is-One/test_autobiographical_self.py>) |
| Konkrét hiány | Narratív snapshot van; egységes tartós CoreIdentity/EvolvingSelf kapcsolat nincs. |
| Célmodul | Identity/EvolvingSelf; Memory/Autobiographical |
| Elfogadási feltétel | Modellek és képességek változása előzményként megőrződik, nem írja át az alapidentitást. |

## ALIZ-D12-23

**Személy/role/relationship/preference/trust/style/goal társas modell observed/reported/inferred/unknown állapotokkal.**

Forrás: [D12 P0263-P0273](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/social_cognition.py](<../../ALL-is-One/Core/social_cognition.py>) |
| Kódmegfigyelés | A Core/social_cognition.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_social_cognition.py](<../../ALL-is-One/test_social_cognition.py>) |
| Konkrét hiány | Társas snapshot nem teljes személyes adat- és kapcsolattörténet rendszer. |
| Célmodul | Cognition/Social; Memory/Relationships |
| Elfogadási feltétel | Következtetett emberi szándék nem lesz tény vagy utasítási authority. |

## ALIZ-D12-24

**Provider csak kiválasztott read-only kontextust kap; nem ír kanonikus adatot, Policy-t vagy identitást.**

Forrás: [D12 P0274-P0296](source-text/D12.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/ai_provider.py](<../../ALL-is-One/Core/ai_provider.py>); [ALL-is-One/Core/ai_interaction.py](<../../ALL-is-One/Core/ai_interaction.py>); [ALL-is-One/Core/remote_provider_security.py](<../../ALL-is-One/Core/remote_provider_security.py>); [ALL-is-One/Platform/openai_provider.py](<../../ALL-is-One/Platform/openai_provider.py>) |
| Kódmegfigyelés | AIProviderService cserélhető providerhatár; Core.interact_ai távoli adattovábbítási kapu, OpenAI Responses adapter létezik. Új Teacher/Validator folyamat nincs. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_ai_interaction.py](<../../ALL-is-One/test_ai_interaction.py>); [ALL-is-One/test_remote_provider_security.py](<../../ALL-is-One/test_remote_provider_security.py>); [ALL-is-One/test_openai_provider.py](<../../ALL-is-One/test_openai_provider.py>) |
| Konkrét hiány | A teljes új cognition/nyelvi provider-intake és kontextuskapcsolat hiányzik. |
| Célmodul | Cognition; Language; Core/ProviderBoundary |
| Elfogadási feltétel | Rosszindulatú providerkimenet nem módosít identitást és nem szerez végrehajtási jogot. |

## ALIZ-D09-01

**Implementációs tény és dokumentált cél külön bizonyítóerő; régi genesis megőrzendő.**

Forrás: [D09 P0043-P0067](source-text/D09.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Nincs teljes folyamatos forrás→követelmény→implementáció→acceptance nyilvántartás. |
| Célmodul | Governance/Requirements |
| Elfogadási feltétel | Tervként leírt elem nem jelenik meg működőként; újabb cél nem vész el régi kódbaseline miatt. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-02

**Alkotmány, owner, canonical intent, Policy és execution hierarchia; értékelés nem jogosultság.**

Forrás: [D09 P0116-P0136](source-text/D09.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Teljes új domainlánc autoritáshatárainak regressziós bizonyítéka még kell. |
| Célmodul | Core/CoreKernel |
| Elfogadási feltétel | Alacsonyabb réteg nem írhat felül magasabb authorityt. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-03

**Ötrétegű identitásmodell és eltérő változási/migrációs szabályok.**

Forrás: [D09 P0137-P0155](source-text/D09.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>); [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>) |
| Kódmegfigyelés | IdentityRegistry és local owner alap, bizonyítékból épülő SelfModel létezik; egységes ötrétegű verziózott CoreIdentity nincs. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Egységes verziózott szerződés és migráció nincs. |
| Célmodul | Identity/CoreIdentity |
| Elfogadási feltétel | Provider/hang/platformcsere után identitás és owner kapcsolat követhetően változatlan. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-04

**Platformfüggetlen Core és megtartott Mac/Windows/Linux host-adapterek.**

Forrás: [D09 P0236-P0242](source-text/D09.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Új váz teljes natív és telepítési paritása nincs igazolva; most csak Mac a munkakörnyezet. |
| Célmodul | Platform; Distribution |
| Elfogadási feltétel | OS-képesség tényleges readiness alapján jelenik meg, unsupported állapotot nem rejt el. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-05

**Dashboard Core-szerződéseket mutat; tokenvédett gateway, chat/providerkatalógus, diktálás és hangállapot.**

Forrás: [D09 P0243-P0250](source-text/D09.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | LanguageDomain csak átmeneti burkolót készít; StructuredMeaning NOT_INTERPRETED, MeaningDiff NOT_EVALUATED; meglévő user_interaction szűk helyi routing/provider út. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>) |
| Konkrét hiány | Az új domainstátuszok és a teljes hangos termékút UI-bekötése hiányos. |
| Célmodul | Interaction; Presentation |
| Elfogadási feltétel | Chat és widget ugyanazt a Core-állapotot mutatja; nincs külön UI-authority. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-06

**Kognitív csatornák és outcome–experience–consolidation lánc integrálása a meglevő alapokra.**

Forrás: [D09 P0251-P0296](source-text/D09.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/cognitive_integration.py](<../../ALL-is-One/Core/cognitive_integration.py>) |
| Kódmegfigyelés | A Core/cognitive_integration.py meglévő kognitív foundation: explicit bemenetből korlátozott adatmodellt/értékelést képez. Ez nem bizonyít automatikus természetes nyelvi értést vagy a teljes tartós domainintegrációt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_cognitive_integration.py](<../../ALL-is-One/test_cognitive_integration.py>) |
| Konkrét hiány | A foundation szolgáltatásokból teljes működő kognitív háló még nincs. |
| Célmodul | Cognition |
| Elfogadási feltétel | Egy új helyzet végigkövethető inputtól javaslaton át tapasztalatjelöltig. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-07

**Verziózott Foundation és tiszta Birth State, személyes tudás/history kezdetben üres.**

Forrás: [D09 P0297-P0342](source-text/D09.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/birth_state.py](<../../ALL-is-One/Core/birth_state.py>); [ALL-is-One/Core/foundation_knowledge_release.py](<../../ALL-is-One/Core/foundation_knowledge_release.py>) |
| Kódmegfigyelés | BirthStateLoader egyedi csomagokat és tudásazonosítókat, digestet és darabszámot kezel; FoundationKnowledgeRelease release-azonosítóhoz köt. Teljes személyes reset/migrációt nem végez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_birth_state.py](<../../ALL-is-One/test_birth_state.py>); [ALL-is-One/test_foundation_knowledge_release.py](<../../ALL-is-One/test_foundation_knowledge_release.py>) |
| Konkrét hiány | Teljes kiadási személyesadat-mentesség és tantervi készültség nincs igazolva. |
| Célmodul | Knowledge/Foundation; Identity/BirthState |
| Elfogadási feltétel | Új telepítés nem örökli a fejlesztő emlékeit, de megkapja az ellenőrzött közös alapot. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-08

**Külső végrehajtók adapterként, saját governance és termékfelület megtartásával.**

Forrás: [D09 P0344-P0360](source-text/D09.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs valós external backend; user sorrendje szerint későbbi C szakasz. |
| Célmodul | Capabilities/ExternalRuntime |
| Elfogadási feltétel | Külső rendszer kiesésekor a helyi identitás/Policy/állapot konzisztens marad. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-09

**Távoli csatorna read-only → beszélgetés → párosított low-risk intent → kihíváshoz kötött approval.**

Forrás: [D09 P0362-P0368](source-text/D09.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs a terv szerinti elfogadott Matrix/Element végigfutó adapter; jelen munka Mac-only. |
| Célmodul | Capabilities/ExternalRuntime/Channels |
| Elfogadási feltétel | Távoli üzenet nem automatikus engedély; approval konkrét Core-kihíváshoz kötött. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-10

**Living Mind: verziózott System Graph/EventBus fölötti read-only nézet, nem neural vagy új truth source.**

Forrás: [D09 P0369-P0384](source-text/D09.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Egységes System Graph–view model–renderer lánc nem igazolt. |
| Célmodul | Presentation/LivingMind; Core/SystemGraph |
| Elfogadási feltétel | Nem implementált csomópont planned/unsupported, UI-módosítás nem ír domainállapotot. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-11

**Developer Alpha teljes termékút, CI/packaging/integrity, technikai/natív/személyes/release bizonyíték külön.**

Forrás: [D09 P0385-P0395](source-text/D09.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | A mostani vázhoz nincs teljes személyes kommunikációs vagy kiadási elfogadás. |
| Célmodul | Development/Alpha; Distribution |
| Elfogadási feltétel | Indítás→kommunikáció→jóváhagyott művelet→eredmény→leállítás külön bizonyítékokkal követhető. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-12

**Trust/Distribution/Recovery, hiteles migráció és hosszú távú személyes memória életciklusa.**

Forrás: [D09 P0462-P0472](source-text/D09.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>); [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>); [ALL-is-One/Memory/domain.py](<../../ALL-is-One/Memory/domain.py>) |
| Kódmegfigyelés | RecordStore/StorageService és bounded WorkingMemory létezik; MemoryDomain jelöltet és tárolóelérhetőséget jelez, retrieval/consolidation/forgetting kikapcsolt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_storage.py](<../../ALL-is-One/test_storage.py>); [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Teljes kriptográfiai átadás/restore és személyesadat-kezelési folytonosság hiányzik. |
| Célmodul | Identity/Migration; Recovery; Memory |
| Elfogadási feltétel | Sérült/idegen mentés nem írja felül az aktív identitást; jogosulatlan adatok nem migrálnak. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D09-13

**Roadmap és snapshot frissítés az aktuális célhoz, történeti források megőrzésével.**

Forrás: [D09 P0502-P0568](source-text/D09.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P1`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Régi R0–R8 sorrend nem az aktuális user-prioritás; élő requirement/backlog frissítés szükséges. |
| Célmodul | Governance/Requirements |
| Elfogadási feltétel | Az A kommunikáció→B natív feladat→C external sorrend látható, a régi tervek archiváltak maradnak. |
| Elsőbbség / eltérés | D09 2026-08-19 snapshot készültségállításai történetiek. Aktuális kód a technikai bizonyíték; új célokra D65 2026-09-18 és a felhasználó A→B→C sorrendje irányadó. |

## ALIZ-D03-01

**ALL-is saját governance/control plane, Hermes/OpenClaw cserélhető backend.**

Forrás: [D03 P0004-P0009](source-text/D03.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Valós backend és teljes policy-illesztés nincs. |
| Célmodul | Capabilities/ExternalRuntime |
| Elfogadási feltétel | Adaptercsere után a Core marad a canonical task és authority tulajdonosa. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D03-02

**Saját identitás, intent, Knowledge, operation és approval; külső loop/tool/skill csak adapter mögött.**

Forrás: [D03 P0019-P0096](source-text/D03.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Külső operation-normalizálás és scope-kötés hiányzik. |
| Célmodul | Capabilities/ExternalRuntime/Contracts |
| Elfogadási feltétel | Külső tool-call nem közvetlen rendszerparancs; canonical contract ellenőrzés kötelező. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D03-03

**Generic exec/SSH/sandbox/node technika integrálható, a sandbox nem teljes bizalmi határ.**

Forrás: [D03 P0097-P0120](source-text/D03.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Backend-scope, izoláció és hiteles node dispatch nincs. |
| Célmodul | Capabilities/ExternalRuntime/Execution; Capabilities/ExternalRuntime/Nodes |
| Elfogadási feltétel | Host/sandbox/node váltás nem bővíti a művelet jóváhagyott scope-ját. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D03-04

**Saját platform, natív biztonság, monitorok, release integrity és szemantikus audit megtartása.**

Forrás: [D03 P0121-P0150](source-text/D03.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/integrity.py](<../../ALL-is-One/Core/integrity.py>); [ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py](<../../ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py>); [ALL-is-One/Core/session_safety.py](<../../ALL-is-One/Core/session_safety.py>) |
| Kódmegfigyelés | IntegrityService fájl-manifest eltérést vizsgál; ConstitutionReference hivatkozást/verziót/digestet ad. Nem teljes független ConstitutionGuard vagy Guard Dog. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_integrity.py](<../../ALL-is-One/test_integrity.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Külső csomag és audit-esemény importja nincs bekötve. |
| Célmodul | Platform; Security/Audit; Governance/Resources |
| Elfogadási feltétel | Külső runtime eltérése/frissítése forrásolt auditban megjelenik. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D03-05

**Task owner Core; külső scheduler/messaging/coding/audio infrastruktúra opcionális; saját Dashboard marad.**

Forrás: [D03 P0151-P0186](source-text/D03.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Cserélhető scheduler/channel/audio bridge és capability-forrás UI hiányzik. |
| Célmodul | Capabilities/ExternalRuntime; Interaction |
| Elfogadási feltétel | Külső session és UI nem módosíthat canonical task/Memory/Identity állapotot közvetlenül. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D03-06

**Saját Self Model/capability maturity, termékcsomag és független Guardian.**

Forrás: [D03 P0187-P0210](source-text/D03.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Külső képességek hiteles eredetjelölése és Guardian privilege boundary hiányzik. |
| Célmodul | Core/SelfModel; Security/GuardDog |
| Elfogadási feltétel | Külső tool hirdetése nem kész capability; teszt/aktiválás állapota külön látszik. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D03-07

**Öt backend-szerződés: Agent, Execution, NodeTransport, SkillProvider, SessionSource.**

Forrás: [D03 P0243-P0251](source-text/D03.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Az öt teljes protokoll nincs; a disabled stub nem teljes implementáció. |
| Célmodul | Capabilities/ExternalRuntime/Contracts |
| Elfogadási feltétel | Mind az öt fake backenddel tesztelhető; session source nem írhat memóriát. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D03-08

**Verzió/supply-chain review, minimum scope credential, külön authority és kontrollált skill learning.**

Forrás: [D03 P0252-P0258](source-text/D03.txt). Állapot: **Részleges alap**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/skill_proposal_package.py](<../../ALL-is-One/Core/skill_proposal_package.py>); [ALL-is-One/Core/skill_validation_sandbox.py](<../../ALL-is-One/Core/skill_validation_sandbox.py>); [ALL-is-One/Core/skill_review_activation.py](<../../ALL-is-One/Core/skill_review_activation.py>); [ALL-is-One/Core/skill_registry_rollback.py](<../../ALL-is-One/Core/skill_registry_rollback.py>) |
| Kódmegfigyelés | Skill proposal/review/aktiválás/rollback alapok léteznek. A SkillValidationSandboxService kapott eseteredményeket értékel, nem futtat valódi sandboxot; nem teljes Developer Agent vagy resource-governance. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_skill_proposal_package.py](<../../ALL-is-One/test_skill_proposal_package.py>); [ALL-is-One/test_skill_validation_sandbox.py](<../../ALL-is-One/test_skill_validation_sandbox.py>); [ALL-is-One/test_skill_review_activation.py](<../../ALL-is-One/test_skill_review_activation.py>); [ALL-is-One/test_skill_registry_rollback.py](<../../ALL-is-One/test_skill_registry_rollback.py>) |
| Konkrét hiány | Külső importhoz és titokátadáshoz teljes hitelesítési/életciklus kapu hiányzik. |
| Célmodul | Governance/Resources; Capabilities/ExternalRuntime |
| Elfogadási feltétel | Nyers owner credential nem jut backendhez; ismeretlen skill nem aktiválódik. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D03-09

**Read-only proof, capability reuse, verzió/health/compatibility és degradált fallback fokozatosan.**

Forrás: [D03 P0259-P0276](source-text/D03.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs proof vagy adapterelfogadás; csak a user A és B szakasza után következik. |
| Célmodul | Capabilities/ExternalRuntime |
| Elfogadási feltétel | Backend teljes tiltása mellett a Core indul; timeout/cancel és elutasított eredmény tesztelt. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D03-10

**Upstream állítások és kiválasztott verziók elsődleges forrású felülvizsgálata integráció előtt.**

Forrás: [D03 P0281-P0297](source-text/D03.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A dokumentum 2026-08-15-ös termék- és licencállításait most nem ellenőriztük weben. |
| Célmodul | Governance/Resources |
| Elfogadási feltétel | Konkrét proofhoz rögzített upstream verzió, hash, eredeti licenc és kompatibilitási teszt tartozik. |
| Elsőbbség / eltérés | A dokumentum P0/P1 integrációs sorrendjét a felhasználó későbbi A→B→C sorrendje felülírja. Upstream képesség/licenc állítás itt forrásállítás, nem aktuális igazolás. |

## ALIZ-D65-01

**A működő governance/cognition/storage alap megtartása és domainhatárok szétválasztása, külső authority nélkül.**

Forrás: [D65 P0029-P0037](source-text/D65.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | A Core továbbra is sok domaint koordinál közvetlenül; a facade csak első lépés. |
| Célmodul | Core/CoreKernel; Aliz |
| Elfogadási feltétel | Migráció alatt azonos kéréshez azonos authority/policy eredmény tartozik. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-02

**Records/Storage, Working Memory, Self Model, kognitív alapok, review/write és platform/provider szerződések megőrzése.**

Forrás: [D65 P0042-P0089](source-text/D65.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>); [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>); [ALL-is-One/Memory/domain.py](<../../ALL-is-One/Memory/domain.py>) |
| Kódmegfigyelés | RecordStore/StorageService és bounded WorkingMemory létezik; MemoryDomain jelöltet és tárolóelérhetőséget jelez, retrieval/consolidation/forgetting kikapcsolt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_storage.py](<../../ALL-is-One/test_storage.py>); [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Teljes új domainközi konformanciateszt és folyamatos működési bizonyíték hiányzik. |
| Célmodul | Aliz; Cognition; Knowledge; Memory |
| Elfogadási feltétel | A meglévő reviewzott rekord új domainből is ugyanazzal a provenance-szel olvasható. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-03

**Egységes verziózott CoreIdentity: Fundamental, Instance, OwnerRelationship, EvolvingSelf, PresentationPersonality.**

Forrás: [D65 P0090-P0098](source-text/D65.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/Identity/identity.py](<../../ALL-is-One/Core/Identity/identity.py>); [ALL-is-One/Core/Identity/local_owner.py](<../../ALL-is-One/Core/Identity/local_owner.py>); [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>) |
| Kódmegfigyelés | IdentityRegistry és local owner alap, bizonyítékból épülő SelfModel létezik; egységes ötrétegű verziózott CoreIdentity nincs. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_local_owner_identity.py](<../../ALL-is-One/test_local_owner_identity.py>); [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>) |
| Konkrét hiány | Öt réteg közös szerződése, verziókapcsolata és hiteles migrációja hiányzik. |
| Célmodul | Identity/CoreIdentity |
| Elfogadási feltétel | Provider/platform/agent/voice cseréje nem hoz létre új owner- vagy alapidentitást. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-04

**ConstitutionGuard: trusted root/version binding, startup és runtime tamper, restricted mode és known-good recovery.**

Forrás: [D65 P0099-P0106](source-text/D65.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/integrity.py](<../../ALL-is-One/Core/integrity.py>); [ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py](<../../ALL-is-One/Core/Identity/Constitution/IdentityConstitution/constitution_reference.py>); [ALL-is-One/Core/session_safety.py](<../../ALL-is-One/Core/session_safety.py>) |
| Kódmegfigyelés | IntegrityService fájl-manifest eltérést vizsgál; ConstitutionReference hivatkozást/verziót/digestet ad. Nem teljes független ConstitutionGuard vagy Guard Dog. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_integrity.py](<../../ALL-is-One/test_integrity.py>); [ALL-is-One/test_session_scoped_authorization.py](<../../ALL-is-One/test_session_scoped_authorization.py>) |
| Konkrét hiány | Digest-hivatkozás és manifest nem teljes guard/trust/recovery lánc. |
| Célmodul | Security/ConstitutionGuard |
| Elfogadási feltétel | Alkotmánysérüléskor a rendszer korlátozott módra vált és nem fogadja el saját új baseline-ját. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-05

**Guard Dog külön az authority és külső végrehajtás között.**

Forrás: [D65 P0107-P0112](source-text/D65.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Független végrehajtásfigyelő és megszakító nincs. |
| Célmodul | Security/GuardDog |
| Elfogadási feltétel | Tényleges scope-eltérés megszakítja a backend műveletét és auditálódik. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-06

**01.Z Language teljes bontása: input/normalization/speech, morphology, syntax, semantics, dialogue, repair, multilingual, generation, neural, learning.**

Forrás: [D65 P0113-P0139](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | LanguageDomain csak átmeneti burkolót készít; StructuredMeaning NOT_INTERPRETED, MeaningDiff NOT_EVALUATED; meglévő user_interaction szűk helyi routing/provider út. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>) |
| Konkrét hiány | A fő csomag és burkolók léteznek, a felsorolt értelmező/generáló alrendszerek hiányoznak. |
| Célmodul | Language |
| Elfogadási feltétel | Egy többértelmű magyar bemenet strukturált értelmezésen/clarificationön át válaszhoz jut; nem pass-through siker. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-07

**Language→Lexeme→Sense→Concept→Knowledge, common/hu/további nyelvek és verziózott fogalom/reláció/definíció/domain/provenance.**

Forrás: [D65 P0140-P0159](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Knowledge/Language/contracts.py](<../../ALL-is-One/Knowledge/Language/contracts.py>); [ALL-is-One/Knowledge/Concepts/contracts.py](<../../ALL-is-One/Knowledge/Concepts/contracts.py>); [ALL-is-One/Knowledge/domain.py](<../../ALL-is-One/Knowledge/domain.py>) |
| Kódmegfigyelés | LexemeReference/SenseReference/ConceptReference és nem kanonikus kapcsolatjelölt létezik; nincs betöltött nyelvi lexikon vagy teljes fogalomgráf. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak hivatkozás- és jelöltséma van, nincs teljes nyelvi/fogalmi csomag vagy feloldó. |
| Célmodul | Knowledge/Language; Knowledge/Concepts |
| Elfogadási feltétel | Homonima külön sense-ket kap; új nyelv közös fogalomhoz köthető a különbségek elvesztése nélkül. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-08

**Memory epizodikus/szemantikus/személyes/projekt/kapcsolati/önéletrajzi típusok és retrieval/consolidation/forgetting/provenance.**

Forrás: [D65 P0160-P0173](source-text/D65.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/records.py](<../../ALL-is-One/Core/records.py>); [ALL-is-One/Core/storage.py](<../../ALL-is-One/Core/storage.py>); [ALL-is-One/Core/working_memory.py](<../../ALL-is-One/Core/working_memory.py>); [ALL-is-One/Memory/domain.py](<../../ALL-is-One/Memory/domain.py>) |
| Kódmegfigyelés | RecordStore/StorageService és bounded WorkingMemory létezik; MemoryDomain jelöltet és tárolóelérhetőséget jelez, retrieval/consolidation/forgetting kikapcsolt. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_storage.py](<../../ALL-is-One/test_storage.py>); [ALL-is-One/test_working_memory.py](<../../ALL-is-One/test_working_memory.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Jelölttípusok vannak, egységes tartós memória-életciklus nincs. |
| Célmodul | Memory |
| Elfogadási feltétel | Scope-olt lekérdezés, konszolidáció, elavulás és törlés végig auditált. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-09

**Saját Neural csak strukturált adat, dialogue/meaning, korrekció, tanítópélda és kompetenciateszt után; nem authority.**

Forrás: [D65 P0174-P0184](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Neural/contracts.py](<../../ALL-is-One/Neural/contracts.py>); [ALL-is-One/Neural/runtime.py](<../../ALL-is-One/Neural/runtime.py>) |
| Kódmegfigyelés | NeuralRuntime DISABLED; infer hibát ad, modellbetöltés, súlyok, tanítás és inferencia nincs. A magyar nyelvi szerep metaadat. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs modell, adatlánc, tréning vagy valós inference; csak letiltott szerep. |
| Célmodul | Neural/Runtime; Language/Neural; Learning |
| Elfogadási feltétel | Adat/teszt előfeltétel hiányában nem aktiválható; kimenete csak ellenőrizhető jelölt. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-10

**Meglévő LearningProposal/review/write/intake/experience alapok bővítése Logic, Knowledge Literacy, Ingestion, Human Teaching irányba.**

Forrás: [D65 P0185-P0190](source-text/D65.txt). Állapot: **Részleges alap**. Szakasz: `A`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/learning_canonicalization.py](<../../ALL-is-One/Core/learning_canonicalization.py>); [ALL-is-One/Core/approved_learning_write.py](<../../ALL-is-One/Core/approved_learning_write.py>); [ALL-is-One/Core/canonical_learning_intake.py](<../../ALL-is-One/Core/canonical_learning_intake.py>); [ALL-is-One/Learning/domain.py](<../../ALL-is-One/Learning/domain.py>) |
| Kódmegfigyelés | LearningCanonicalizationService proposal/review és ApprovedLearningWriteService egyszer használható, jogosult reviewerhez kötött írás létezik; az új LearningDomain csak jelölteket képez. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_learning_canonicalization.py](<../../ALL-is-One/test_learning_canonicalization.py>); [ALL-is-One/test_cognition_core_integration.py](<../../ALL-is-One/test_cognition_core_integration.py>); [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs 02–05 tananyag/runtime/kompetencia lánc. |
| Célmodul | Learning; Knowledge/Ingestion |
| Elfogadási feltétel | Új tanítási folyamat a meglévő review kaput használja és nem hoz párhuzamos canonical írót. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-11

**CoreKernelben csak identity/constitution referencia, Policy/Auth/Risk/Approval/operation/execution governance/critical audit.**

Forrás: [D65 P0191-P0206](source-text/D65.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | CoreKernel külön határa és szolgáltatási migrációja még nincs lezárva. |
| Célmodul | Core/CoreKernel |
| Elfogadási feltétel | Domain szolgáltatás nem kap korlátlan Core/Storage/ApprovedAction handle-t. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-12

**Nyelvi routing/intent/vocabulary/generation, cognition, knowledge, task/skill/catalog felelősség fokozatos kiköltöztetése.**

Forrás: [D65 P0207-P0232](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | LanguageDomain csak átmeneti burkolót készít; StructuredMeaning NOT_INTERPRETED, MeaningDiff NOT_EVALUATED; meglévő user_interaction szűk helyi routing/provider út. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>) |
| Konkrét hiány | Új facade mögött a régi felelősségek többnyire még Core modulokban vannak. |
| Célmodul | Language; Cognition; Knowledge; Learning; Tasks/Automation; Capabilities |
| Elfogadási feltétel | Minden áthelyezett szolgáltatás korábbi tesztje és authorityhatára megmarad. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-13

**Ne épüljön új saját általános agent loop; Platform csak host-OS tény/security/permission/lifecycle határ.**

Forrás: [D65 P0233-P0257](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Platform/Skills teljes felelősségaudit és külső adapterek még hiányoznak. |
| Célmodul | Platform; Capabilities/ExternalRuntime |
| Elfogadási feltétel | Browser/agent üzleti logika nem kerül újra a Platformba. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-14

**Kritikus natív exact-target/no-clobber/fresh-auth/storage/audit/rollback képességek megtartása.**

Forrás: [D65 P0258-P0283](source-text/D65.txt). Állapot: **Részleges alap**. Szakasz: `B`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/decision.py](<../../ALL-is-One/Core/decision.py>); [ALL-is-One/Core/action_authorization.py](<../../ALL-is-One/Core/action_authorization.py>); [ALL-is-One/Core/action_execution.py](<../../ALL-is-One/Core/action_execution.py>); [ALL-is-One/Core/operation_contract.py](<../../ALL-is-One/Core/operation_contract.py>) |
| Kódmegfigyelés | CoreDecision/ApprovedAction/OperationContract külön szerződések; a meglévő műveleti kapu nem az LLM válaszából szerez authorityt. A teljes új nyelvi/runtime láncot ez önmagában nem bizonyítja. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_action_authorization.py](<../../ALL-is-One/test_action_authorization.py>); [ALL-is-One/test_operation_contract.py](<../../ALL-is-One/test_operation_contract.py>); [ALL-is-One/test_operation_policy.py](<../../ALL-is-One/test_operation_policy.py>) |
| Konkrét hiány | Külső toolokra delegálási határ nincs teljesen deklarálva. |
| Célmodul | Capabilities/Native; Core/OperationContract |
| Elfogadási feltétel | Kritikus fájlműveletet generic write nem kerülhet meg. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-15

**AgentRuntimeContract discovery/submit/cancel/status/result/health, fake backendkel.**

Forrás: [D65 P0284-P0294](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A stub nem valós fake/adapter konformanciaszerződés; health és teljes lifecycle hiányos. |
| Célmodul | Capabilities/ExternalRuntime/Contracts |
| Elfogadási feltétel | Fake adapterrel submit→status→cancel/result/timeout és teljes letiltás igazolható. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-16

**Bounded AgentTask strukturált inputtal, allow/deny capabilityvel, FS/network/data/credential scope-pal, budget/timeout/approval/schema/provenance mezőkkel.**

Forrás: [D65 P0295-P0312](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A minimális AgentTask csak capability/objective/source azonosítókat ad; teljes mezőkészlet és kötés nincs. |
| Célmodul | Capabilities/ExternalRuntime/Contracts |
| Elfogadási feltétel | Hiányzó scope vagy authoritykötés esetén a task nem indítható. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-17

**RuntimePolicyEnvelope tools/roots/network/secrets/runtime/cost/subagents/browser/terminal/write korlátokkal.**

Forrás: [D65 P0313-P0327](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A letiltott envelope nem teljes policy-kontraktus és nincs backend enforcement. |
| Célmodul | Capabilities/ExternalRuntime/Policy |
| Elfogadási feltétel | A tényleges tool-, fájl-, hálózat- és költséghatár átlépését megakadályozza. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-18

**AgentResult actions/toolcalls/sources/artifacts/errors/receipts/backend-version/provenance tartalommal.**

Forrás: [D65 P0328-P0341](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Csak not_executed/no-output állapot létezik. |
| Célmodul | Capabilities/ExternalRuntime/Results |
| Elfogadási feltétel | Backend-verzió és hiteles receipt nélküli eredmény nem minősül igazolt végrehajtásnak. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-19

**Alíz-oldali ResultVerifier elfogad/elutasít/korlátoz; eredményből csak opcionális jelölt és ResponsePlan.**

Forrás: [D65 P0342-P0353](source-text/D65.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs külső eredményellenőrző és műveleti bizonyíték összerendelés. |
| Célmodul | Capabilities/ExternalRuntime/ResultVerifier |
| Elfogadási feltétel | Hamis success receipt vagy más task eredménye elutasított; nincs automatikus Memory/Knowledge írás. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-20

**Végigfutó Language→Cognition→Core→bounded task→runtime→receipt→verifier→state→response→MeaningDiff lánc.**

Forrás: [D65 P0354-P0385](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | A teljes external round-trip még nincs megépítve. |
| Célmodul | Aliz; Capabilities/ExternalRuntime |
| Elfogadási feltétel | Egy read-only próba teljes forrás-, task-, policy- és eredménylánca auditálható. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-21

**Hermes/OpenClaw cserélhető adapter; Identity/Policy/Auth/Memory/Knowledge/Self/Learning/Language/Guard authority saját marad.**

Forrás: [D65 P0386-P0408](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs működő Hermes/OpenClaw kapcsolat vagy adaptercsere-próba. |
| Célmodul | Capabilities/ExternalRuntime/Hermes; Capabilities/ExternalRuntime/OpenClaw |
| Elfogadási feltétel | Backend saját session/memory adata csak task-local forrás, nem Alíz kanonikus állapota. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-22

**Célfa fokozatos kialakítása az Alpha működését őrző refaktorral, nem egyszeri fájlmozgatással.**

Forrás: [D65 P0409-P0446](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Language/contracts.py](<../../ALL-is-One/Language/contracts.py>); [ALL-is-One/Language/domain.py](<../../ALL-is-One/Language/domain.py>); [ALL-is-One/Core/user_interaction.py](<../../ALL-is-One/Core/user_interaction.py>) |
| Kódmegfigyelés | LanguageDomain csak átmeneti burkolót készít; StructuredMeaning NOT_INTERPRETED, MeaningDiff NOT_EVALUATED; meglévő user_interaction szűk helyi routing/provider út. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>); [ALL-is-One/test_user_interaction.py](<../../ALL-is-One/test_user_interaction.py>) |
| Konkrét hiány | Identity/Security/CoreKernel és részletes Language/Memory/Capabilities célfa nem teljes. |
| Célmodul | Aliz; Core/CoreKernel; Identity; Security |
| Elfogadási feltétel | Minden kisebb migráció után a meglévő belépési pont és regressziós lánc használható. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-23

**Ütemezés identitás/guard/core/nyelv/tudás/memória és későbbi adapter/neural/learning munkával.**

Forrás: [D65 P0447-P0495](source-text/D65.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Forrásbeli sorrend a user új sorrendjéhez és függőségekhez rendezendő. |
| Célmodul | Governance/Requirements |
| Elfogadási feltétel | Kommunikációs A kapu megelőzi B feladatvégrehajtás és C external integráció elfogadását. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-24

**Külső ökoszisztémát nem újraírni; saját contract/policy/adapter/audit/fallback marad.**

Forrás: [D65 P0496-P0519](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Reusable komponensválasztás és konkrét szerződés-ellenőrzés nincs. |
| Célmodul | Capabilities/ExternalRuntime; Governance/Resources |
| Elfogadási feltétel | Komponensválasztási döntés megindokolja, mi saját és mi cserélhető külső backend. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-25

**Verzió/licenc/supply-chain, natív védelem megőrzése, közvetlen owner/canonical access tiltása és teljes letilthatóság.**

Forrás: [D65 P0520-P0528](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Valós adapterhez nincs release-manifest, credential-scope és konformanciateszt. |
| Célmodul | Governance/Resources; Capabilities/ExternalRuntime |
| Elfogadási feltétel | Letiltott/hibás backend mellett Core indul; nincs owner titok vagy canonical write elérés. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-26

**Első read-only Hermes proof mind a tíz elfogadási feltétellel.**

Forrás: [D65 P0529-P0539](source-text/D65.txt). Állapot: **Passzív váz**. Szakasz: `C`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Capabilities/ExternalRuntime/contracts.py](<../../ALL-is-One/Capabilities/ExternalRuntime/contracts.py>); [ALL-is-One/Capabilities/ExternalRuntime/disabled.py](<../../ALL-is-One/Capabilities/ExternalRuntime/disabled.py>) |
| Kódmegfigyelés | DisabledExternalRuntime üres discoveryt ad és elutasítja a végrehajtást; a minimális szerződések nem implementálják a teljes D65 AgentTask/Result mezőkészletét. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_aliz_domain_scaffold.py](<../../ALL-is-One/test_aliz_domain_scaffold.py>) |
| Konkrét hiány | Nincs read-only discovery proof, valódi cancel/timeout/verifier vagy adapter regressziós evidence. |
| Célmodul | Capabilities/ExternalRuntime/Hermes |
| Elfogadási feltétel | Discovery, scoped task/toolset, cancel/timeout, normalized result, verifier reject, no canonical write, disable és regresszió mind igazolt. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D65-27

**Nyelv, Identity/Memory/Guard és Neural/Learning legnagyobb saját hiányai; upstream licencállítás csak verziózott ellenőrzéssel használható.**

Forrás: [D65 P0540-P0567](source-text/D65.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P0`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Nincs lezárt teljes kompetencia- és kiadási elfogadás; a külső licencállítások itt nem frissen ellenőrzöttek. |
| Célmodul | Governance/Requirements; Learning/Exams |
| Elfogadási feltétel | A készültség állítása konkrét runtime/tartalmi/technikai/személyes bizonyítékra mutat. |
| Elsőbbség / eltérés | D65 a legfrissebb biztosan dátumozott architekturális irány. A 25. fejezet external-neural sorrendjét a felhasználó későbbi A→B→C rendelkezése felülírja. A benne leírt repo/upstream állapot történeti snapshot. |

## ALIZ-D66-01

**Publikus definíció: emberközpontú intelligenciakoordináció, AI mint értelmező/kommunikációs komponens, nem authority.**

Forrás: [D66 P0003-P0019](source-text/D66.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A kijelölt weboldali végleges szöveg és elfogadása ebben a repóauditban nem igazolt. |
| Célmodul | Presentation/PublicContent |
| Elfogadási feltétel | A publikus szöveg nem állít kész önálló gondolkodást vagy végrehajtási authorityt az AI-ról. |

## ALIZ-D66-02

**Determinista művelet, local-first nem offline-only, providerfüggetlenség és agentek csak szemléltető példái.**

Forrás: [D66 P0020-P0038](source-text/D66.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Ténylegesen működő és tervezett publikus képességlista külön elfogadása hiányzik. |
| Célmodul | Presentation/PublicContent |
| Elfogadási feltétel | Minden kész képességhez repo-bizonyíték van; példák jövőképként jelöltek. |

## ALIZ-D66-03

**Önismeret/önfejlesztés, tapasztalati oksági lánc és modellfüggetlen identitásfolytonosság közérthető bemutatása.**

Forrás: [D66 P0039-P0048](source-text/D66.txt). Állapot: **Részleges alap**. Szakasz: `cross`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | [ALL-is-One/Core/self_model.py](<../../ALL-is-One/Core/self_model.py>); [ALL-is-One/Core/self_model_evidence.py](<../../ALL-is-One/Core/self_model_evidence.py>); [ALL-is-One/Core/capability_gap.py](<../../ALL-is-One/Core/capability_gap.py>); [ALL-is-One/Core/capability_maturity.py](<../../ALL-is-One/Core/capability_maturity.py>) |
| Kódmegfigyelés | SelfModel és bizonyíték-kapcsolás, képességhiány/érettség alap létezik; tervezett funkcióból nem következik tényleges használhatóság. |
| Kapcsolódó tesztforrás | [ALL-is-One/test_core.py](<../../ALL-is-One/test_core.py>); [ALL-is-One/test_development_self_knowledge.py](<../../ALL-is-One/test_development_self_knowledge.py>) |
| Konkrét hiány | Publikus állítások és technikai készültség teljes összerendelése nincs. |
| Célmodul | Presentation/PublicContent |
| Elfogadási feltétel | A bemutatás nem keveri a tervezett folytonosságot a már igazolt migrációval. |

## ALIZ-D66-04

**Nincs versenytársi felsőbbrendűségi állítás vagy önkényes készültségi százalék; ESZNC fikció és valós fejlesztés külön.**

Forrás: [D66 P0049-P0064](source-text/D66.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | Publikációs tartalmi review és bizonyíték nincs ebben a hatókörben. |
| Célmodul | Presentation/PublicContent |
| Elfogadási feltétel | A készültség és jövőkép külön látszik; fikció nem termékígéret. |

## ALIZ-D66-05

**Rögzített 15 blokkos projektoldal, végleges állítások repo-ellenőrzése, felesleges belső részletek nélkül.**

Forrás: [D66 P0065-P0083](source-text/D66.txt). Állapot: **Hiányzik / nincs igazolt implementáció**. Szakasz: `cross`; prioritás: `P2`.

| Mező | Tartalom |
| --- | --- |
| Jelenlegi modul | Nincs azonosított implementáció. |
| Kódmegfigyelés | A kijelölt követelményhez nem azonosítottunk kész futó implementációt; a dokumentált terv nem működési bizonyíték. |
| Kapcsolódó tesztforrás | Nincs hozzárendelt tesztforrás. |
| Konkrét hiány | A honlap megvalósítása/elfogadása külön projektfeladat; nem Alíz futó tudása. |
| Célmodul | Presentation/PublicContent |
| Elfogadási feltétel | A 15 blokk tartalmi reviewja igazolja sorrendet, forrásokat és közérthetőséget. |
