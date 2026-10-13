# Alíz — aktuális működési munkafa és modulállapot

**Frissítve:** 2026-10-13. **Vizsgált kódalap:** `75e51be0` (Mac → GitHub main).
**Hatókör:** a meglévő rendszer dokumentációs egységesítése; új fejlesztés nem indult.

Az új [Developer Alpha](ALIZ_DEVELOPER_ALPHA_BASELINE.md) célja a determinisztikus
szabályokkal és Guard Doggal kontrollált kommunikáció, majd Hermes/OpenClaw-delegáció.
A saját háló későbbi, opcionális elem; a teljes tananyag nem Alpha-előfeltétel.

Ez a munkafa váltja fel a Developer Alpha működési és sprintstruktúráját
az aktuális Alíz-irány nyilvántartásában. A meglevő kódot nem költözteti át:
a fizikai fájlhelyet, a felelősséget és az elfogadottságot külön mutatja.
A korábbi Alpha telepítési és kiadási bizonyítékok történeti referenciák;
az új Alíz-keret elfogadását nem helyettesítik.

## Irány és bizonyíték

Követelményütközéskor a kijelölt dokumentumok közül a dátum szerint újabb,
majd a későbbi felhasználói döntés az irányadó. A fő irányforrás
[D65, 2026-09-18](ALIZ_REQUIREMENTS_2026-10-08/source-text/D65.txt).
Az újabb dokumentum a vele ütköző állítást váltja fel; a többi követelmény
megmarad. A forrás dátuma nem az utolsó fájlmásolás dátuma.

- [66 dokumentum forrásjegyzéke](ALIZ_REQUIREMENTS_2026-10-08/source-index.md): a kijelölt csomag.
- [749 követelménycsalád](ALIZ_REQUIREMENT_MODULE_GAP_MAP.md): megőrzött, implementáció előtti audit; teljes újraaudit még nincs.
- [Implementációs napló](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md): a később megírt keret és a négy bekötési lépés.
- [Október 13-i ellenőrzési eredmény](ALIZ_INTEGRATION_VALIDATION_2026-10-13.json): **313 passed / 3 failed**, 19 tesztfájl, OS-hálózattiltás; nincs éles API vagy hang.
- [Nyitott hibák és tesztek](ALIZ_DEFERRED_TESTS_2026-10-08.md): a fennmaradó elfogadási munka.
- [Aktuális munkaszakaszok](WORKSTREAM_AND_SPRINT_INDEX.md): sorrend, kapuk és történeti megfeleltetés.

A 313 sikeres teszt nem 313 teljesített dokumentumkövetelmény. A táblázatban
hivatkozott tesztforrások részei ennek a futásnak, nem új futási eredmények.
Teljes készültségi százalékot a soronkénti újraaudit nélkül nem adunk.

## Állapotjelölések

| Jel | Jelentés |
| --- | --- |
| K | A megnevezett hatókörben implementált keret; nem teljes termékelfogadás. |
| R | Részleges integráció vagy újrahasznosított régi szolgáltatás. |
| H | Hiányzó funkció, bekötés vagy elfogadási bizonyíték. |
| T | Tiltott futtatás; legfeljebb szerződés és előkészítési keret létezik. |
| J | Későbbi feltételes irány; nincs most kijelölt fejlesztés. |

## Működési fa

```text
ALÍZ — saját identitás, értelmezés, kommunikáció és ellenőrzött tudás
├─ A01 Alapidentitás és döntési határ                         K/R
│  ├─ Fundamental / Instance / OwnerRelationship             K
│  ├─ EvolvingSelf / PresentationPersonality                 K/R
│  └─ Core → Policy → Alkotmány → jogosultság                 K
├─ A02 Védelem és erőforrás-governance                        K/H
│  ├─ Constitution binding / restricted / owner recovery     K
│  ├─ Guard Dog worker → Core retesz → titkosított incidens   K/H
│  └─ Resource / dependency / license / revoke               K/H
├─ A03 Saját nyelvi feldolgozás és providerhíd                K/R/H
│  ├─ raw/NFC / szöveghatárok / zajos bemenet                 K/R
│  ├─ morfológia / szintaxis / lexikai és kontextusjelentés   K/H
│  ├─ referencia / szándék / inferencia                      K/H
│  ├─ bizonytalanság / javítás / többnyelvűség                K/R
│  └─ explicit API-kérés előkészítés → válasz feldolgozás     K/H
├─ A04 Egységes kommunikáció                                 K/R/H
│  ├─ írás / ASR partial-final / párbeszéd / memória          K
│  ├─ tartalmi választerv / MeaningDiff / helyi fallback      K/R
│  └─ Dashboard → közös gateway → natív mikrofon/TTS          R/H
├─ A05 Kogníció és memória                                   K/R
│  ├─ WorkingMemory / WorldModel / Reasoning / Goals/Values   R
│  ├─ Reflection / Experience / autobiografikus kapcsolatok R
│  └─ személyes és projektmemória / retrieval / felejtés      K/R
├─ A06 Tudás, tanítás és kompetencia                         K/R/H
│  ├─ 00–18 curriculum / nyelvi és fogalmi tudás helyei       K/H
│  ├─ source → staging → validation → review → Core-kapu     K/R
│  └─ Teacher/Validator / review queue / kompetencia         K/H
├─ A07 Saját neurális réteg                                  K/T
│  └─ dataset / training / evaluation / runtime-terv         K; infer T
├─ A08 Feladatok és képességek                               R/T
│  ├─ meglévő native / registry / tasks / engedélyezett út    R
│  └─ Hermes/OpenClaw szerződés / ellenőrzés / disabled       K/T; Alpha-cél
└─ A09 Megjelenítés, üzemeltetés és későbbi bővítések          R/H/J
   ├─ domain-státusz / felhasználó által követhető tesztelés R/H
   ├─ macOS alap / packaging / restore / kiadási bizonyíték R/H
   └─ platformparitás / trust / distribution / commerce      J
```

A Core–Policy–Alkotmány az összes ágra érvényes döntési határ. Sem a saját
háló, sem az OpenAI, sem egy külső runtime nem kap önálló jóváhagyási,
kanonikus írási vagy végrehajtási jogosultságot.

## Tényleges könyvtár- és bekötési térkép

A hivatkozások a jelenlegi repó fájljaira mutatnak. A `Core/` alatt maradó
szolgáltatás nem költözött át pusztán attól, hogy domain-exportja készült.

| Ág | Meglévő modulok és bekötés | Bizonyíték és fennmaradó hiány |
| --- | --- | --- |
| A01 — összetétel | [Core](../ALL-is-One/Core/core.py), [Aliz/domain_composition.py](../ALL-is-One/Aliz/domain_composition.py), [CoreKernel authority](../ALL-is-One/Core/CoreKernel/aliz_authority.py), [Aliz facade](../ALL-is-One/Aliz/core_facade.py). Core indítja/leállítja a domaineket és ellenőrzi az engedélyeket. | [Domain teszt](../ALL-is-One/test_aliz_domain_scaffold.py), [Core teszt](../ALL-is-One/test_core.py). 67 metódus 7 felelősségi modulba kiemelve; a régi szolgáltatások teljes Thin Core áthelyezése H. |
| A01 — identitás | [Identity/contracts.py](../ALL-is-One/Identity/contracts.py), [Identity/domain.py](../ALL-is-One/Identity/domain.py), [Core identitástár](../ALL-is-One/Core/aliz_identity_storage.py). Öt verziózott réteg, owner/példány folytonosság és explicit titkosított telepítés. | [Identitás/governance teszt](../ALL-is-One/test_aliz_identity_governance.py). A séma nem betöltött teljes önismeret; saját tudásból és tapasztalatból fejlődő önkép teljes elfogadása H. |
| A02 — alkotmány és felügyelet | [Governance/constitution.py](../ALL-is-One/Governance/constitution.py), [ConstitutionGuard](../ALL-is-One/Security/ConstitutionGuard/), [GuardDog](../ALL-is-One/Security/GuardDog/), [Core bridge](../ALL-is-One/Core/guard_dog_bridge.py), [incidenstár](../ALL-is-One/Core/guard_dog_state.py). | [Guard Dog teszt](../ALL-is-One/test_aliz_guard_dog.py), [integrációs teszt](../ALL-is-One/test_aliz_framework_integration.py): két nyitott hiba. Trust binding/pinek explicit; nincs automatikus feloldás. Nem OS-sandbox vagy teljes OS-monitor. |
| A02 — erőforrások | [Governance/resources.py](../ALL-is-One/Governance/resources.py), [resource-policy bridge](../ALL-is-One/Aliz/resource_policy.py). Hash/verzió, függőség, licencmetaadat, review és visszavonás. | [Runtime-előkészítés teszt](../ALL-is-One/test_aliz_runtime_preparation.py). Az active metaadat nem telepítési jog; az eredeti tananyaglicencek tényleges ellenőrzése H. |
| A03 — nyelv | [Language/domain.py](../ALL-is-One/Language/domain.py), [pipeline](../ALL-is-One/Language/Runtime/pipeline.py), [Contracts](../ALL-is-One/Language/Contracts/), [Input](../ALL-is-One/Language/Input/), [Morphology](../ALL-is-One/Language/Morphology/), [Syntax](../ALL-is-One/Language/Syntax/), [Semantics](../ALL-is-One/Language/Semantics/), [UncertaintyRepair](../ALL-is-One/Language/UncertaintyRepair/), [Multilingual](../ALL-is-One/Language/Multilingual/). | [Nyelvi keretteszt](../ALL-is-One/test_aliz_language_framework.py). Hat adapterkapu és típusok K; backend nélkül unavailable/blocked. Teljes saját magyar és többnyelvű megértés H. |
| A03 — API-adapter | [Core/language_interpretation.py](../ALL-is-One/Core/language_interpretation.py), [Language/Runtime/interpretation.py](../ALL-is-One/Language/Runtime/interpretation.py), [Language facade](../ALL-is-One/Language/core_facade.py). `prepare_language_interpretation` → külön engedélyezett Core API-út → `consume_language_interpretation`. | [Hídteszt](../ALL-is-One/test_aliz_interpretation_bridge.py), [provideradat teszt](../ALL-is-One/test_aliz_provider_interpretation.py): egy nyitott túlcsordulási hiba. A híd nem indít API-hívást, nem hitelesíti a provider állításainak igazságát. |
| A04 — közös kommunikáció | [Aliz/communication.py](../ALL-is-One/Aliz/communication.py), [Interaction/aliz_communication.py](../ALL-is-One/Interaction/aliz_communication.py), [Dialogue](../ALL-is-One/Language/Dialogue/), [Speech](../ALL-is-One/Language/Input/Speech/), Core `open_aliz_communication`. Írás/végleges transcript közös fordulóhoz, párbeszédhez és scope-olt memóriához kapcsolódik. | [Kommunikációs teszt](../ALL-is-One/test_aliz_communication.py). Partial nem végleges bemenet; a gateway önmagában nem küld. A Dashboard-vezérlő teljes bekötése, natív mikrofon/TTS és személyes végigpróba H. A régi, tartalmi terv nélküli kompatibilitási válaszút megmaradt; annak kimenete nem szemantikailag ellenőrzött. |
| A04 — válasz | [Planning/meaning.py](../ALL-is-One/Language/Generation/Planning/meaning.py), [MeaningDiff](../ALL-is-One/Language/Generation/MeaningDiff/), [Realization](../ALL-is-One/Language/Generation/Realization/), közös kommunikációs válaszút. | [Jelentésmegőrzési teszt](../ALL-is-One/test_aliz_meaning_preservation.py). Strukturált összevetés és veszteségmentes fallback K; teljes szabad szöveges jelentésellenőrzés és természetes magyar realizáció H. |
| A05 — kogníció | [Cognition/domain.py](../ALL-is-One/Cognition/domain.py), [facade](../ALL-is-One/Cognition/core_facade.py), WorkingMemory/WorldModel/Reasoning/Goals/Values/Reflection/Experience csomagok a [Cognition](../ALL-is-One/Cognition/) alatt. A meglévő Core-szolgáltatások újrahasznosítása. | [Régi Foundation baseline](ALIZ_COGNITIVE_FOUNDATION_BASELINE.md), [keretregressziók](../ALL-is-One/test_aliz_framework_regressions.py). A régi kognitív tesztek nem mind futottak újra; a teljes nyelv–kogníció–memória termékút elfogadása H. |
| A05 — memória | [Memory/framework.py](../ALL-is-One/Memory/framework.py), [domain](../ALL-is-One/Memory/domain.py), Episodic/Semantic/Personal/Project/Relationships/Autobiographical/Consolidation/Retrieval/Forgetting/Provenance a [Memory](../ALL-is-One/Memory/) alatt; [Aliz workspace](../ALL-is-One/Aliz/workspace.py). | [Workspace teszt](../ALL-is-One/test_aliz_workspace.py), [titkosított checkpoint teszt](../ALL-is-One/test_aliz_encrypted_checkpoints.py). Scope/lejárat/korrekció/revoke keret K; a jelölt nem kanonikus rekord. Teljes tartós felhasználói memóriaút H. |
| A06 — tudás | [Knowledge/framework.py](../ALL-is-One/Knowledge/framework.py), [state.py](../ALL-is-One/Knowledge/state.py), [facade](../ALL-is-One/Knowledge/core_facade.py), [Language](../ALL-is-One/Knowledge/Language/), [Concepts](../ALL-is-One/Knowledge/Concepts/), [curriculum](../ALL-is-One/Knowledge/curriculum_structure.json). Source/staging/review és Core-kanonizálási határ. | [Tudás/memória/tanulás teszt](../ALL-is-One/test_aliz_knowledge_memory_learning_framework.py). A korábbi 13 Foundation csomag/80 elem megmaradt; a 00–18 katalógus és 93 alfejezeti hivatkozás nem betöltött tananyag. Teljes tudásimport H. |
| A06 — tanulás | [Learning/framework.py](../ALL-is-One/Learning/framework.py), [domain](../ALL-is-One/Learning/domain.py), Teaching/Validation/Review/Competency/Intake a [Learning](../ALL-is-One/Learning/) alatt; Core-hoz kötött workspace. | Ugyanazon keretteszt és [tanítási terv](ALIZ_TEACHING_MODE_AND_INTAKE_VAULT_IMPLEMENTATION_PLAN.md). Callback/audit/review/vizsga keret K; teljes Befogadó tár, Tanítási mód felület és valós kompetenciabizonyíték H. |
| A07 — saját háló | [Neural/planning.py](../ALL-is-One/Neural/planning.py), [runtime.py](../ALL-is-One/Neural/runtime.py), Data/Training/Evaluation/Runtime és [Language/Neural](../ALL-is-One/Language/Neural/). Dataset/licenc/split/értékelés előkészítés. | [Runtime-előkészítés teszt](../ALL-is-One/test_aliz_runtime_preparation.py). `infer()` T; nincs modell/súly/tanítás vagy mért Mac-erőforrásigazolás. Elsődleges tervezett szerep: magyar, majd többnyelvű értelmezés, authority nélkül. |
| A08 — végrehajtás | [Tasks/Automation](../ALL-is-One/Tasks/Automation/), [Capabilities facade](../ALL-is-One/Capabilities/core_facade.py), [Native](../ALL-is-One/Capabilities/Native/), [Registry](../ALL-is-One/Capabilities/Registry/), meglévő Skills/Integrations/Platform. | [Engedélyezési teszt](../ALL-is-One/test_action_authorization.py). Régi natív alap R; az új Alíz-értelmezéstől a jóváhagyott feladatig teljes termékút H. Előbb kommunikációs elfogadás. |
| A08 — külső runtime | [ExternalRuntime](../ALL-is-One/Capabilities/ExternalRuntime/): Contracts/Verification/Hermes/OpenClaw, planning és disabled. Határolt terv, scope, budget és eredményellenőrzés. | [Runtime-előkészítés teszt](../ALL-is-One/test_aliz_runtime_preparation.py). Backend és végrehajtás T. A receipt állítás, nem független teljesítési bizonyíték. Csak a kommunikáció után külön döntésből. |
| A09 — felület | [Presentation/aliz_status.py](../ALL-is-One/Presentation/aliz_status.py), [Dashboard](../ALL-is-One/Presentation/Dashboard/), [Interaction gateway](../ALL-is-One/Interaction/aliz_communication.py). | [Dashboard-bekötési terv](DASHBOARD_ALIZ_DOMAIN_BINDING_PLAN.md). Tartalommentes státuszmodell K; teljes új felületi út és látható tesztkövetés H. A meglévő vizuális terv nem változik; APEX halasztva. |
| A09 — üzemeltetés | [Engine](../ALL-is-One/Engine/), [Platform](../ALL-is-One/Platform/), [Distribution](../Distribution/), [integrációs bizonyíték](ALIZ_INTEGRATION_VALIDATION_2026-10-13.json). | Meglévő infrastruktúra R; 488 fájlos forrásmanifest nem release-elfogadás. Új csomag/build/restore és Windows/Linux elfogadás H; nem feltétele a mostani Mac-dokumentációegyesítésnek. Trust/distribution/commerce/publikálás J. |

## A kijelölt forráscsomag elhelyezése

Ez forráscsoport–munkafa megfeleltetés, nem a 749 sor újraminősítése.
A részletes követelményazonosítók az eredeti auditban maradnak.

| Források | Aktuális ágak |
| --- | --- |
| D01, D04–D05, D10, D64 | A01–A02 döntési határ, biztonság, licenc és governance; A09 későbbi jogi/kiadási ellenőrzés |
| D02, D06–D08 | A06 Foundation, forrásbefogadás, tanítás, tudás és kompetencia |
| D03, D09, D12 | A05 kognitív alapok, A08 képességadapterek; architektúra egészére vonatkozó részek A01–A09 |
| D11 | A04 hang és beszélgetés, A09 látható kezelőfelület |
| D13–D21 | A01 identitás/önismeret, A02 alapelvek, A06 curriculum és tanulás |
| D22–D49 | A03 nyelvi szakaszok és A04 párbeszéd/hang; a tananyag A06 |
| D50–D58 | A03–A05 értelmezés/kogníció/generálás, A06 kompetenciatesztek, A07 neurális együttműködés |
| D59–D61 | A06 curriculum, A03 nyelvi szerkezet, A07 neurális futtatási terv |
| D62 | A09 későbbi commerce/trust/distribution; A02 bizalmi és licenckapuk |
| D63 | A01–A09 megbízhatósági és elfogadási követelmények |
| D65 | Az egész aktuális fa iránya; saját domainek, Thin Core, Guard Dog és cserélhető külső runtime |
| D66 | A09 későbbi publikus kommunikáció; csak igazolt képességállítások |

## Következő kapuk és frissítési szabály

Most a dokumentáció rendezése történik. Későbbi fejlesztésben előbb a három
ismert hiba és a keret elfogadási hiányai, majd a látható írás/hang/értelmezés
út következnek; tudásanyag csak licenc- és review-kapun át tölthető be.
A saját háló aktiválása erőforrás- és tanítási egyeztetéshez kötött.
Az új Alpha részeként a feladatdelegáció és Hermes/OpenClaw csak igazolt kommunikációra épülhet;
ehhez a saját háló nem kötelező, a meglévő felhős út is lehet alap.

Minden későbbi változtatásnál az érintett A-ág és a sprintindex megfelelő
sora együtt frissüljön: forráscommit, módosult bekötés, tesztfutás dátuma és
határa, nyitott hibák, személyes elfogadás. Könyvtár létezéséből nincs kész
minősítés; tananyag meglétéből nincs automatikus kompetenciaállítás.
A régi Alpha-százalékok és sprintazonosítók nem az új fa státuszai.

Történeti referenciák: [régi munkafa](DEVELOPER_ALPHA_PROGRESS_TREE.md),
[régi teljes térkép](DEVELOPER_ALPHA_FULL_SYSTEM_AND_COGNITION_MAP.md),
[régi sprintindex](WORKSTREAM_AND_SPRINT_INDEX_DEVELOPER_ALPHA_ARCHIVE.md).
