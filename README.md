# ALL-is-One

**Aktuális munkafa:** [Alíz működési és modultérkép](Docs/ALIZ_WORK_TREE.md).
**Aktuális sprintindex:** [Alíz mérföldkövei](Docs/WORKSTREAM_AND_SPRINT_INDEX.md).
**Új Developer Alpha:** [kontrollált kommunikáció és Hermes/OpenClaw-delegáció](Docs/ALIZ_DEVELOPER_ALPHA_BASELINE.md).
A régi Developer Alpha fái történeti referenciák; a saját háló és a teljes
tananyag feltöltése nem az új Alpha belépési feltétele.


## Aktuális fejlesztési irány — 2026-10-13

A Macen elkészült Alíz-keret a meglévő ALL-is-One rendszer folytatása.
A saját Identity, Language, Cognition, Knowledge, Memory, Learning és
Governance domainek a Core–Policy–Alkotmány döntési határán belül működnek.
A Core közös életciklus- és jogosultsági gyökér marad; domainfeladatai külön
facade-modulokba kerültek. A meglévő natív platformképességeket megtartjuk.

Az új kód része a strukturált értelmezési híd, a közös szöveg/transcript/
párbeszéd/memória út, az explicit konfigurációjú Guard Dog, valamint a
strukturált jelentésösszevetés és helyi fallback. A Dashboard teljes új
bekötése, a természetes nyelv teljes szemantikai ellenőrzése és a személyes
hangpróba még nincs lezárva. Saját neurális háló és Hermes/OpenClaw futtatás
nincs aktiválva; külső tudásanyag nincs importálva.

A sorrend: meglévő váz egységesítése → hibák és látható integrációs próbák →
licencellenőrzött tudásanyag → saját háló később, erőforrás szerint;
a végrehajtási és külső runtime-bővítés csak igazolt kommunikációra épülhet.
Hermes/OpenClaw cserélhető képesség-runtime lehet, döntési hatóság nem.

A 2026-10-13-i célzott, OS-szinten hálózattiltott Mac-teszt: **313 passed,
3 failed**. Ez fejlesztési forrásállapot, nem elfogadott vagy kiadható build.
Részletek: [aktuális implementáció](Docs/ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md),
[hibák és további tesztek](Docs/ALIZ_DEFERRED_TESTS_2026-10-08.md),
[gépi ellenőrzési eredmény](Docs/ALIZ_INTEGRATION_VALIDATION_2026-10-13.json).

Az alábbi korábbi állapotleírások történeti mérföldkövek. A régi „még nincs”
vagy „következő lépés” állítások csak saját dátumukra érvényesek.

Az ALL-is-One egy platformfüggetlen Core-ra épülő helyi rendszer. A Core nem
kommunikál közvetlenül az operációs rendszerrel: minden rendszeradatot és
rendszereseményt egy platformadapter szolgáltat neki.

## Jelenlegi állapot

2026-10-05: az új Alíz-irány első modulváza a meglévő repót egészíti ki.
A Core életciklusához Language, Cognition, Knowledge, Memory és Learning
határok kapcsolódnak; a saját Neural és a külső runtime letiltott.
A bekötések, teszteredmények és még hiányzó képességek az
[Alíz-váz átadási leírásában](Docs/ALIZ_DOMAIN_SCAFFOLD.md) olvashatók.
Ez szerkezeti mérföldkő, nem a teljes nyelvi és hangos működés készültségi állítása.

A macOS Developer Alpha külön, újraépíthető futtatási csomagot kapott. A
kanonikus csomagolási recept a `Distribution/Developer-Alpha/macOS`, a helyi
build pedig a Gitből kizárt `dist/Developer-Alpha/macOS` könyvtárban készül.
Az alkalmazás mellett release-manifest, integrity snapshot, SHA-256
ellenőrzőlista, valamint biztonságos telepítési és eltávolítási folyamat
található. Ez még forráshoz kötött személyes Alpha, nem önálló nyilvános kiadás.

A teljes macOS Platform Adapter elkészült. A `MacOSAdapter` egyesíti a
Discoveryt és a natív, eseményvezérelt Filesystem, Process, Network,
Hardware, Device, Service és AI Monitorokat egy platformfüggetlen EventBuson.
Fájlrendszerfigyelés csak explicit `filesystem_watch_paths` paraméterrel
engedélyezhető; személyes útvonal nincs beégetve.

Az Engine és a Core alap-infrastruktúrája elkészült. A `main.py` belépési pont
betölti a helyi konfigurációt, inicializálja a naplózást, elindítja a
Platformot, majd a Core-t; SIGINT vagy SIGTERM esetén fordított sorrendben,
rendezetten állítja le őket. A Core az `EngineRuntime` Discovery-kimenetéből
változtathatatlan Capability Registryt készít, az Alkotmány v1.0-ra hivatkozik,
és kizárólag fogadja, naplózza az egységes platformeseményeket. Még nem hoz
automatikus döntést és nem hajt végre műveletet.

A Core döntés-előkészítő rétege is működik: egy explicit értékelési kérésből
indokolt, memóriabeli `CoreDecision` és szükség esetén `ActionProposal`
készül. A jelentős hatású javaslatok jóváhagyást igényelnek. A Core még nem
azonosít felhasználót, nem fogad el jóváhagyást és nem küld végrehajtható
parancsot.

Az identitás- és jogosultsági modell is elkészült első, kizárólag memóriabeli
formájában. Megkülönbözteti a tulajdonost, jogosult felnőttet, kiskorút és nem
ellenőrzött felhasználót; a hitelesítés eredményét bizalmi szintként fogadja,
de hitelesítési adatot vagy biometrikus adatot nem tárol. A valódi
kulcskezelés, helyreállítás, Face ID, VPN és távoli hozzáférés nem része ennek
a változatnak.

A Core adatmodellje három külön réteget kezel: a forráshoz és időhöz kötött
`State` megfigyeléseket, a múltbeli `Memory` előzményeket és a forrással,
bizonyíték-erősséggel jelölt `Knowledge` állításokat. A rekordokhoz adatgazda,
érzékenység, megőrzési szabály és egyszerű származás tartozik. A tároló jelenleg
kizárólag memóriabeli; hosszú távú, titkosított személyes memória még nincs.

A Security Foundation is elkészült alapmodellként. Egyetlen aktuális
tulajdonosi identitást, nem titkos kulcs-szerephivatkozásokat, eszközbizalmi
állapotokat és helyreállítási terv-állapotot kezel a memóriában. Jelentős
hatású javaslat csak `TRUSTED` eszközről érhet el a meglévő jóváhagyási
határig. Nincs kulcsgenerálás, titkos kulcs, titkosítás, hálózati eszközkapcsolat
vagy személyes beállítás.

Az első titkosított helyi Storage Service is elkészült. A Core üzleti
rekordokat ad át neki, nem fájlokat: a macOS adapter a kulcsot a Keychainben,
az adatokat pedig AES-GCM integritásvédelemmel egy helyi adattárban kezeli.
Sérült, ismeretlen vagy kulcs nélkül megnyitott adattár `PROTECTED` állapotba
kerül, és nem írja felül önmagát. A helyreállítás és többeszközös költözés
még nem része ennek a változatnak.

Az első AI Provider Layer is elkészült. A platformfüggetlen Core-szerződés
első adaptere kizárólag a helyi, loopbackes Ollama API modellleltárát és
explicit, nem streamelő szövegkérését kezeli. A modellválasz átmeneti adat:
nem kerül automatikusan memóriába vagy Storage-ba, nem válik döntéssé és nem
indít Skillt, eszközt vagy más külső műveletet.

Az AI Interaction Boundary egy explicit, egyfordulós felhasználói kérést tud
helyi AI-válasszá alakítani. A kérés célja (`chat`, `explain`, `translate` és
társai) csak leíró metaadat; a válasz `AI_GENERATED` eredetű, átmeneti tartalom.
Nincs beszélgetési előzmény, rejtett rendszerkontextus, automatikus memóriaírás
vagy műveletindítás.

Az első hivatalos Core-képesség a read-only `System Orientation` Skill. Ez a
Core `Self Model` állapotképéből képes megmutatni a platformot,
képességeket, Storage- és Security-státuszt, valamint a helyi AI és az
elérhető Skillek állapotát. A Self Model minden állításához forrást és
időpontot rendel; a nem konfigurált, nem elérhető és nem implementált
állapotokat nem mutatja „rendben” állapotként. Az Integrity Guard továbbra is
helyi manifesttel és SHA-256 bizonyítékokkal ellenőrzi a saját, kezelt
komponenseket. Az eredmény lehet például `baseline_match`, `modified`,
`missing` vagy `unknown`; a helyi baseline nem jelent kiadói aláírást vagy
általános `trusted` minősítést. A Guard csak jelez, nem javít automatikusan.

Az első helyi, felületfüggetlen kommunikációs alap is elkészült. A Local CLI
Adapter kizárólag a Core `User Interaction Contract` szerződésén keresztül
mutat rendszerállapotot, futtat explicit read-only Skillt, vagy küld explicit,
egyszeri AI-kérést. A CLI nem éri el közvetlenül a Platform, Security, Storage
vagy provider rétegeket; későbbi Web-, asztali- és hangfelületek ugyanezt a
szerződést használhatják.

A részletes, aktuális állapot és a következő munkacél a
[Docs/PROJECT_STATUS.md](Docs/PROJECT_STATUS.md) fájlban van.
Az első használható kiadási cél és a logikai fejlesztési sorrend:
[Docs/ROADMAP_AND_RELEASE_TARGET.md](Docs/ROADMAP_AND_RELEASE_TARGET.md).
Az architekturális munkaterületek és a történeti sprintszámok közös indexe:
[Docs/WORKSTREAM_AND_SPRINT_INDEX.md](Docs/WORKSTREAM_AND_SPRINT_INDEX.md).

Az ALL-is-One legmagasabb szintű működési alapelvei az
[Alapokmányban](Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md) találhatók. Minden
további fejlesztésnek összhangban kell állnia vele.

## Architektúra

```text
main.py
  ↓
Engine
  ├── konfiguráció, naplózás, életciklus
  └── MacOSAdapter
        ├── Discovery      # egyszeri állapotkép
        └── Monitor        # natív OS-események
                ↓
            EventBus
                ↓
             Core
        ├── Capability Registry
        ├── Alkotmány-referencia
        └── eseményfogadás
                ↓
         EvaluationRequest
                ↓
      CoreDecision / ActionProposal
                ↓
    Identity / Authorization boundary
                ↓
      Security Foundation boundary
                ↓
   State / Memory / Knowledge records
                ↓
           Storage Service
                ↓
            Self Model
                ↓
         Integrity Service
                ↓
           Skill Runtime
                ↓
      System Orientation Skill
```

A Platform réteg kizárólag adatot és eseményt szolgáltat. Nem tartalmaz
Core-logikát, döntéshozatalt vagy értelmezést.

## Projektstruktúra

```text
ALL-is-One_Project
├── ALL-is-One
│   ├── Core
│   ├── Engine
│   ├── Platform
│   ├── Skills
│   ├── Interaction
│   ├── Memory
│   ├── Knowledge
│   ├── Workspace
│   ├── Development
│   ├── Archive
│   ├── Installer
│   ├── Logs
│   └── test_*.py
├── Docs
├── requirements.txt
└── README.md
```

| Mappa | Szerepe |
| --- | --- |
| `Core` | Platformfüggetlen intelligencia. |
| `Platform` | Operációs rendszer adapterek. |
| `Engine` | A Core futtatási infrastruktúrája. |
| `Skills` | Funkcionális képességek. |
| `Interaction` | Felhasználói felületadapterek a Core egységes kommunikációs szerződéséhez. |
| `Memory` | Hosszú távú memória. |
| `Knowledge` | Tudásbázis. |
| `Workspace` | Ideiglenes munkaterület. |
| `Development` | Fejlesztői segédeszközök és anyagok. |
| `Archive` | Régi verziók és mentések. |
| `Installer` | Telepítő és bootstrap. |
| `Logs` | Naplófájlok. |

## Fejlesztői környezet

```bash
cd ALL-is-One
./.venv/bin/python -m pip install -r ../requirements.txt
```

## Helyi kommunikációs referenciaadapter

Fejlesztői környezetben a `main.py` Local CLI Adaptere a Core-on keresztül
használható:

```bash
cd ALL-is-One
./.venv/bin/python main.py status
./.venv/bin/python main.py status --diagnostic
./.venv/bin/python main.py skill system.orientation
```

Rövid, csak futásidejű beszélgetési munkamenet explicit helyi modellel:

```bash
./.venv/bin/python main.py session ollama gemma3:4b
```

Az `exit`, `quit`, `/exit` vagy `/quit` lezárja a sessiont és eldobja annak
ideiglenes üzeneteit. Az ALL-is-One saját bemutatkozása után minden
provider-válasz külön `AI-generated via <provider>/<model>` jelölést kap.

Az AI-parancs csak az explicit módon engedélyezett helyi Ollama providerrel és
telepített modellel használható:

```bash
./.venv/bin/python main.py ai ollama <model> "Rövid kérdés" --purpose explain
```

Ez a felület helyi fejlesztői referencia; nem chat-session, nem távoli
vezérlés és nem hajt végre külső műveletet.

### Helyi tulajdonosi alap beállítása

Az első, későbbi jóváhagyott rendszerhasználat előtt a helyi tulajdonosi
azonosítót egyszer, kifejezetten be kell állítani:

```bash
./.venv/bin/python main.py local-owner-status
./.venv/bin/python main.py configure-local-owner
```

A második parancs egy helyi megjelenítési nevet kér. Az ALL-is-One saját,
véletlen tulajdonosazonosítót hoz létre, és a minimális rekordot a macOS
Keychain-kulcsú titkosított adattárba menti. Nem kér és nem tárol külön
ALL-is-One-jelszót, Touch ID- vagy más biometrikus adatot.

## Ellenőrzés

```bash
cd ALL-is-One
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_discovery import test_discovery_returns_complete_snapshot; test_discovery_returns_complete_snapshot()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_monitor import test_event_bus_delivers_normalized_events; test_event_bus_delivers_normalized_events()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_engine import test_engine_builds_runtime_and_forwards_platform_events; test_engine_builds_runtime_and_forwards_platform_events()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_core import test_core_builds_constitution_aligned_runtime_and_capabilities; test_core_builds_constitution_aligned_runtime_and_capabilities()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_core import test_significant_request_requires_approval_and_never_becomes_a_command; test_significant_request_requires_approval_and_never_becomes_a_command()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_core import test_minor_significant_request_requires_an_authorised_adult; test_minor_significant_request_requires_an_authorised_adult()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_records import test_private_shared_and_system_records_have_separate_access_boundaries; test_private_shared_and_system_records_have_separate_access_boundaries()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_security import test_device_trust_transitions_are_explicit_and_revocation_is_final; test_device_trust_transitions_are_explicit_and_revocation_is_final()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_core import test_significant_action_requires_security_setup_and_a_trusted_device; test_significant_action_requires_security_setup_and_a_trusted_device()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_storage import test_encrypted_store_persists_business_records_without_plaintext; test_encrypted_store_persists_business_records_without_plaintext()"
```

További architekturális elvek és későbbre rögzített ötletek:
[Docs/PLATFORM_ARCHITECTURE.md](Docs/PLATFORM_ARCHITECTURE.md).
Az első adat- és memóriakezelési szabályzat:
[Docs/DATA_AND_MEMORY_POLICY.md](Docs/DATA_AND_MEMORY_POLICY.md).
Az első biztonsági fenyegetési modell:
[Docs/SECURITY_FOUNDATION_THREAT_MODEL.md](Docs/SECURITY_FOUNDATION_THREAT_MODEL.md).
A Core lezárt v0.1 architekturális mérföldköve:
[Docs/CORE_ARCHITECTURE_v0.1.md](Docs/CORE_ARCHITECTURE_v0.1.md).
A Storage Sprint specifikációja és a macOS technikai terv:
[Docs/SPRINT_3.7_STORAGE_SPECIFICATION.md](Docs/SPRINT_3.7_STORAGE_SPECIFICATION.md),
[Docs/MACOS_STORAGE_ADAPTER_TECHNICAL_PLAN.md](Docs/MACOS_STORAGE_ADAPTER_TECHNICAL_PLAN.md).
Az AI Provider Sprint specifikációja:
[Docs/SPRINT_3.8_AI_PROVIDER_SPECIFICATION.md](Docs/SPRINT_3.8_AI_PROVIDER_SPECIFICATION.md).
Az AI Interaction Sprint specifikációja:
[Docs/SPRINT_3.9_AI_INTERACTION_SPECIFICATION.md](Docs/SPRINT_3.9_AI_INTERACTION_SPECIFICATION.md).
Az első Skill Runtime Sprint specifikációja:
[Docs/SPRINT_3.10_SKILL_RUNTIME_SPECIFICATION.md](Docs/SPRINT_3.10_SKILL_RUNTIME_SPECIFICATION.md).
Az önmodell Sprint specifikációja:
[Docs/SPRINT_3.11_SELF_MODEL_SPECIFICATION.md](Docs/SPRINT_3.11_SELF_MODEL_SPECIFICATION.md).
Az integritási Sprint specifikációja:
[Docs/SPRINT_3.12_SYSTEM_INTEGRITY_SPECIFICATION.md](Docs/SPRINT_3.12_SYSTEM_INTEGRITY_SPECIFICATION.md).
