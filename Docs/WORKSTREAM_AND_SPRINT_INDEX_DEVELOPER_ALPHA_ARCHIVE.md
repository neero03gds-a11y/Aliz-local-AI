# Történeti Developer Alpha sprintindex

> **Archivált 2026-10-13-án.** Az alábbi szöveg a korábbi index változatlan
> pillanatképe. Az „aktív”, „kötelező”, „következő” és Implemented jelölések
> saját korábbi kontextusukra vonatkoznak, nem az új Alíz-irányra.
> Aktuális: [Alíz-munkafa](ALIZ_WORK_TREE.md),
> [munkaszakasz- és sprintindex](WORKSTREAM_AND_SPRINT_INDEX.md).
> Az eredeti tartalom a `75e51be0` commitból származik.

---

# ALL-is-One munkaterületi és történeti sprintindex

> **Aktív forrásegyesítés — 2026-10-13:** a meglévő Mac Alíz-csomag kerül
> közös Git-alapra. Nincs új fejlesztés vagy új workstream. A kód megírása,
> Git-rögzítése és technikai/személyes elfogadása külön státusz: az új keret
> 313 sikeres / 3 hibás célzott offline teszttel még nem felel meg az alábbi
> teljes **Implemented** minősítésnek. A release-kapuk változatlanok.
> Aktuális összefoglaló: [PROJECT_STATUS.md](PROJECT_STATUS.md).

> **Aktív, kötelező kiadási kapu:** Operational Baseline Consolidation. Ez
> nem új képességág, hanem az elkészült Platform, Core, Security, Interaction,
> Dashboard, AI és Skill alapok egyetlen telepíthető Developer Alpha
> termékútvonalba zárása. Lásd:
> `Docs/OPERATIONAL_BASELINE_CONSOLIDATION_PLAN.md`.

> **Belső, élő Developer Alpha állapotfa:** az aktuális integrációs,
> platformos, vizuális és személyes elfogadási helyzet egyben a
> `Docs/DEVELOPER_ALPHA_PROGRESS_TREE.md` fájlban követhető. Ez a nézet nem
> helyettesíti a sprintindexet vagy a `Docs/USER_TESTS.md` bizonyítékait.

**Dátum:** 2026-08-01
**Állapot:** aktív projektirányítási szabvány

## Cél

Az ALL-is-One fejlesztése két, egymást kiegészítő azonosítót használ:

1. **funkcionális azonosító** — megmutatja, mely architekturális területért
   felel a munka;
2. **történeti sprintjelölés** — megőrzi a fejlesztés időrendi folytonosságát,
   a korábbi dokumentumokat és a Git-történethez kapcsolódó hivatkozásokat.

Példa:

```text
SECURITY 4.4 — System Integrity Foundation
Történeti hivatkozás: Sprint 3.12
```

A jövőbeli specifikációk elsődleges címe a funkcionális azonosító. Korábbi,
számozott sprintfájlokat nem nevezünk át kizárólag az új rendszer kedvéért.

A teljes, hosszú távú képességtérkép és annak Vision elemei a
`Docs/CAPABILITY_TREE.md` dokumentumban vannak. Ez az index kizárólag a
ténylegesen létező, aktív vagy közelre kijelölt munkákat tartja nyilván.

## Fő munkaterületek

| Azonosító | Terület | Felelősség |
| --- | --- | --- |
| `PLATFORM 1.x` | Platform | Operációs rendszer adapterek, Discovery, Monitorok, platformesemények. |
| `ENGINE 2.x` | Engine | Indítás, konfiguráció, Runtime, életciklus és leállítás. |
| `CORE 3.x` | Core | Platformfüggetlen rendszerlogika, döntés-előkészítés, adatmodell, AI- és Skill-határok, Self Model. |
| `SECURITY 4.x` | Security | Identitás, jogosultság, eszközbizalom, védett tárolás, integritás és későbbi recovery. |
| `INTERACTION 5.x` | Interaction | Felületfüggetlen, biztonságos kommunikáció a felhasználó és a Core között. |
| `AI 6.x` | AI | Cserélhető AI-provider adapterek és a Provider Contract platformos megvalósításai. |
| `SKILLS 7.x` | Skills | Önálló életciklusú, capability-ellenőrzött felhasználói képességek és azok read-only, majd jóváhagyott cselekvési határai. |
| `CONTEXT 8.x` | Context | A Core által hitelesített rendszer-, munkamenet- és feladatkontextus összeállítása, valamint annak minimális, szabályozott átadása a providereknek. |
| `MEMORY 9.x` | Memory | Helyi, tartós, javítható és felhasználó által kontrollált emlékezet; a Vocabulary Foundation mellett az elfogadott Cognition-tanulás külön, tulajdonosi írási kapuja is működik. |
| `POLICY 10.x` | Policy | Core-tulajdonú műveleti, kockázati és jóváhagyási követelmények; nem Integration és nem hitelesítőadat-kezelő. |
| `TASKS 11.x` | Tasks | Feladatmodell, helyi állapot és későbbi, explicit feladat-életciklus; önmagában nem végrehajtási vagy automatizálási réteg. |
| `INTEGRATIONS 13.x` | Integrations | Technikai, platform- vagy alkalmazás-specifikus végrehajtók; kizárólag a Core által kiadott ApprovedAction után cselekedhetnek. |
| `COGNITION 20.x` | Cognition | Bizonyítékalapú helyi értelmezés, válaszképzés, rendszer-önismeret és kontrollált providersegítség; a 20.0–20.30 futtatható alap megvalósított. |
| `KNOWLEDGE 21.x` | Foundation Knowledge | Verziózott, publikálható alaptudás és Birth State; elkülönül a providertől, személyes tudástól, Memorytól, Policy-től és Alapokmánytól. |
| `EXTERNAL 22.x` | External Backends | Opcionális, cserélhető agent-, execution-, node-, skill- és session-backend adapterek; authority nélkül, Core/Policy/Approval mögött. |

Egy terület használhat egy másik terület szolgáltatását, de nem veheti át annak
felelősségét. Például a Core a Security eredményeit felhasználhatja, de nem
állíthatja át vagy kerülheti meg a Security határait.

## Munkastátuszok

| Státusz | Jelentés |
| --- | --- |
| **Implemented** | Tesztelt, dokumentált és Gitben rögzített munka. |
| **In Progress** | Megnyitott, jelenleg egyetlen aktív céllal futó munka. |
| **Planned** | Következőnek kijelölt vagy függőségeivel már indokolt munka, de még nem indult el. |
| **Research** | Valós probléma vagy irány, amelyhez még technikai/architekturális tisztázás kell. |
| **Vision** | Hosszú távú termék- vagy rendszerfilozófiai cél; nem jelent közeli implementációs ígéretet. |

Új **workstreamet** csak akkor nyitunk, amikor egy terület önálló
felelősséggel, saját roadmapmel és saját fejlesztési ciklussal rendelkezik. A
workstream nem könyvtárstruktúrát jelent. Egy külön mappa maradhat a Core
része, és egy Core alatt lévő terület később válhat önálló workstreammé.

Egy meglévő workstream következő, egyértelműen besorolható alverziója már
`Planned` állapotban is megnevezhető. Ez nem foglal le új fő munkaterületet.
`Research` és `Vision` elem csak akkor kap számozást, amikor a felelősségi
határa ténylegesen eldől.

## Implemented

| Funkcionális azonosító | Tartalom | Történeti hivatkozás |
| --- | --- | --- |
| `PLATFORM 1.1` | Discovery, PlatformEvent és EventBus alapok | Platform sprint eleje |
| `PLATFORM 1.2` | Natív macOS Monitorok | Platform sprint középső szakasza |
| `PLATFORM 1.3` | MacOSAdapter-integráció | Platform sprint lezárása |
| `PLATFORM 1.4` | Application & Tool Discovery — read-only alkalmazás- és helyi eszközleltár a Capability Registry és Self Model számára | 2026-07-23 |
| `PLATFORM 1.5` | Windows Adapter Foundation és read-only paritás — Discovery, filesystem, Process, Network, Hardware, Device, Service, local AI monitor, Application Catalog és local AI Discovery | 2026-07-25 |
| `PLATFORM 1.6-A` | Windows Local Principal Adapter — a jelenlegi Windows token átlátszatlan SID-jének read-only fordítása a közös `LocalPlatformPrincipal` szerződésre | átvéve: 2026-07-25 |
| `PLATFORM 1.6-B` | Windows Session Safety Signal — a csak olvasó natív Windows munkamenet-zárolási és -feloldási jelzés fordítása `session.locked` / `session.unlocked` platformeseményre; nincs hitelesítőadat-kezelés vagy képernyőzár-vezérlés | Mac-átvétel: 2026-07-25; forrás: `1b570e3` |
| `PLATFORM 1.6-C` | Windows Principal Adapter Integration — a meglévő, csak olvasó Windows SID-principal a közös `PlatformAdapter.read_local_principal()` szerződésen keresztül érhető el; nincs owner-binding vagy Security-döntés | Mac-átvétel: 2026-07-25; forrás: `6009311` |
| `PLATFORM 1.7` | Local Resource Discovery Foundation — macOS-en a bejelentkezett felhasználó saját könyvtárán belüli, név szerinti, read-only fájl- és mappajelöltek; nincs tartalomolvasás, AI, választás vagy végrehajtás | commit: `08143f4` |
| `PLATFORM 1.8` | macOS Voice Capability Discovery — csak olvasható natív beszédkimenet- és Speech-framework tények; nincs mikrofonindítás, engedélykérés, hangrögzítés, felolvasás vagy háttérhallgatás | commit: `1920ed7` |
| `PLATFORM 1.9` | macOS Speech Input Readiness — Speech Recognition- és mikrofonengedély állapotának, támogatott locale-oknak és a `hu_HU` elérhetőségének csak olvasható platformfordítása; nincs mikrofonindítás vagy engedélykérés | commit: `6f3cc40` |
| `PLATFORM 1.10` | Native Fresh Authentication Discovery — csak olvasható macOS LocalAuthentication framework-elérhetőség a közös PlatformAdapteren és a Core lekérdezésén át; nincs natív hitelesítési UI, biometria, jelszó vagy tokenkezelés | commit: `0b2510c`; bővítés: `b589939` |
| `PLATFORM 1.11` | Native Fresh Authentication Execution — egy exact, élő Core-challenge alapján látható macOS LocalAuthentication rendszerablak; sikerből rövid életű, operation/subject/challenge-kötött átlátszatlan evidence készül, hitelesítő adat nélkül | 2026-08-03; 19 célteszt, Swift typecheck és személyes macOS-rendszerablak validáció sikeres |
| `PLATFORM 1.13` | macOS Foreground Application & Window Discovery — csak olvasható frontmost alkalmazásazonosság és tartalommentes első ablakgeometria NSWorkspace/CoreGraphics forrásból; nincs cím-, dokumentum-, képernyő- vagy inputolvasás | 2026-08-03; Swift typecheck, 11 célteszt és személyes natív macOS-validáció sikeres |
| `PLATFORM 1.14` | macOS Accessibility Readiness Discovery — promptmentes, read-only ellenőrzés arról, hogy a natív UI-vezérlési keretrendszer elérhető-e és a folyamat rendelkezik-e már OS-bizalommal; nem hitelesítés és nem művelet | 2026-08-03; Swift typecheck, 17 együttes célteszt és személyes Mac-validáció sikeres (`trusted`) |
| `PLATFORM 1.15` | Exact macOS Window Minimize & Restore — friss, tartalommentes PID/window/geometria snapshothoz kötött low-risk Core-szerződés, egyszer használható engedély és fail-closed Accessibility végrehajtás | helyi implementáció; Swift typecheck és 35 együttes teszt sikeres; személyes látható próba következik |
| `PLATFORM 1.16` | Exact macOS Window Bounds & Fullscreen — ugyanahhoz a friss snapshothoz kötött mozgatás, méretezés és fullscreen be/ki; pozitív és korlátozott célméret, rögzített natív műveletlista | helyi implementáció; Swift typecheck, 38 együttes teszt és repository-path ellenőrzés sikeres; személyes látható próba következik |
| `PLATFORM 1.17` | Exact macOS Normal Application Quit — felfedezett PID + bundle identifier, medium-risk Core-szerződés és egyszer használható engedély; kizárólag AppKit `terminate()`, force quit nélkül | helyi implementáció; külön Swift typecheck, 41 együttes teszt és repository-path ellenőrzés sikeres; személyes látható próba következik |
| `PLATFORM 1.18` | macOS Clipboard Metadata & Notification Readiness — normalizált vágólap-kategória és change count payload nélkül; promptmentes UserNotifications readiness valódi host-app-bundle kapuval | 2026-08-03; két Swift typecheck, 33 célteszt, repository-path és személyes tartalommentes Mac-validáció sikeres; értesítésküldés az Alpha `.app` bundle-ig blokkolt |
| `PLATFORM 1.19` | Native Productivity Readiness — Calendar, Reminders, Contacts és Mail keretrendszer-/alkalmazás-/jogosultsági tények prompt és személyes tartalom olvasása nélkül | helyi implementáció; natív typecheck, helper-próba és 13 közvetlen célteszt sikeres |
| `INTEGRATIONS 13.17` | Explicit macOS Text Clipboard Read — exact change count, maximum 65 536 bájt, medium-risk egyszeri engedély; a szöveg csak átmeneti visszatérési érték, auditpayload nélkül | helyi implementáció; Swift typecheck és 25 célteszt sikeres; személyes payloadpróba szándékosan nem futott |
| `INTEGRATIONS 13.18` | Explicit macOS Text Clipboard Write — exact change count, maximum 65 536 bájt, ötperces és egyszeri identitáskötött payload; csak id/hash/méret kerül a Core-rekordokba | helyi implementáció; Swift typecheck és 26 együttes célteszt sikeres; személyes vágólapírás szándékosan nem futott |
| `INTEGRATIONS 13.20` | Verified macOS Folder Copy — no-clobber mappamásolás determinisztikus, payloadmentes forrásmanifesttel; symlink/special-file/home-tree/self-copy korlát és eltéréskori rollback | helyi implementáció; fájlkezelési céltesztek sikeresek; személyes fájlművelet nem futott |
| `INTEGRATIONS 13.21` | macOS Document Support Catalog — típuscsaládonként deklarált megnyitási/szűk szövegcsere-képesség; nincs általános szerkesztési, tartalomértési vagy telepített appra vonatkozó hamis állítás | helyi implementáció; determinisztikus Core-lekérdezés és céltesztek sikeresek |
| `INTERACTION 5.45` | No-overwrite File Conflict Review — tulajdonoshoz kötött, lejáró és egyszer feloldható célválasztás; csak cancel vagy Platform-igazolt szabad alternatíva, felülírás és végrehajtási jog nélkül | helyi implementáció; Core- és fájlkezelési regresszió sikeres |
| `INTEGRATIONS 13.22` | Native macOS File/Folder Picker — explicit, egyszer használható natív választó fájlra, mappára vagy mindkettőre; a kiválasztott útvonal csak átmeneti eredmény, auditba nem kerül és nem ad további műveleti jogot | helyi implementáció; Swift typecheck és céltesztek sikeresek; személyes UI-próba nem futott |
| `INTEGRATIONS 13.23` | Bounded macOS Calendar Read — legfeljebb 31 napos és 100 eseményes, már engedélyezett Calendar állapothoz kötött egyszeri olvasás; eseményadat csak átmeneti eredmény, auditpayload nélkül | helyi technikai implementáció; személyes naptárolvasás nem történt |
| `INTEGRATIONS 13.24` | Approved macOS Calendar Event Creation — rövid életű, tulajdonoskötött eseménypayload, medium jóváhagyás és natív jogosultság-újraellenőrzés; nincs résztvevő vagy ismétlődés | helyi technikai implementáció; élő esemény nem jött létre |
| `ENGINE 2.1` | Konfiguráció, indítás/leállítás, rollback és Runtime | Engine sprint |
| `CORE 3.1` | Alkotmányos Core-alap és Core Runtime | Sprint 3.1–3.2 |
| `CORE 3.2` | Döntés-előkészítés és jóváhagyási határ | Sprint 3.3 |
| `CORE 3.3` | State, Memory és Knowledge adatmodell | Sprint 3.5 |
| `CORE 3.4` | Local AI Provider Layer | Sprint 3.8 |
| `CORE 3.5` | AI Interaction Boundary | Sprint 3.9 |
| `CORE 3.6` | Skill Runtime és System Orientation | Sprint 3.10 |
| `CORE 3.7` | Self Model Foundation | Sprint 3.11 |
| `CORE 3.8` | Approved Action Authorization Boundary — explicit jóváhagyásból rövid életű, egyszer használható Core-engedély; még nincs külső végrehajtás | 2026-07-24 |
| `CORE 3.9` | Operation Contract Foundation — Core-tulajdonú, regisztrált műveleti szerződés a jelenlegi macOS/Windows megmutatási és megnyitási utak Capability-, impact- és paraméterhatárához | 2026-07-26 |
| `CORE 3.10` | Canonical Intent Foundation — a determinisztikus Interaction-, hangátirat- vagy provider-szándékjelöltből Core-tulajdonú, platformfüggetlen, nem végrehajtható `CanonicalIntent`; nincs útvonal, Policy-, jóváhagyás- vagy Capability-állítás | commit: `09c7768` |
| `CORE 3.11` | Intent Resolution Foundation — a Canonical Intent csak aktuális, read-only Platform-jelöltekre oldható fel; eredmény: nincs találat, egy ellenőrzött cél vagy többértelmű választás, de nincs automatikus választás vagy művelet | commit: `09c7768` |
| `CORE 3.12` | Intent-to-Operation Contract Bridge — csak `POLICY 10.3` szerint alkalmas, egyértelmű célból készít regisztrált Contract által validált `OperationRequest`-tervezetet; a VS Code-hoz külön, egyértelmű Discovery-igazolt alkalmazásjelölt kell | commit: `09c7768` |
| `CORE 3.13` | Intent Decision Coordinator — a Canonical Intent → Resolution → Policy Gate → Operation Draft → Review elemeket egyetlen Core-oldali, teljesen nem végrehajtó előkészítési eredménybe rendezi | commit: `89d3249` |
| `CORE 3.14` | Prepared Intent Proposal — explicit, Contract-ready Intent-előkészítés a meglévő Core döntés-előkészítési útjára kerülhet; nincs jóváhagyás vagy Integration-hívás | commit: `0b2510c` |
| `CORE 3.15` | Self Model Evidence Bridge — a pillanatnyi Self Model biztonságos skalár tényei `self_model` eredetű, sourced Cognition-állítássá alakíthatók; nincs mentés vagy inference | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `CORE 3.16` | Capability Gap Awareness — az elérhetetlen, nem konfigurált, nem implementált és ismeretlen Capability/komponens hiányok explicit, forrásjelölt modellje | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `CORE 3.17` | Potential Capability Model — current/potential/vision állapot, valamint Component, Capability, Skill, Integration, Operation Contract, Policy, Platform és tesztfeltételek elkülönítése; nem ad végrehajtási jogot | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `CORE 3.18` | Ephemeral File Write Payload Boundary — legfeljebb 1 MiB-os UTF-8 tartalom rövid életű, owner- és célkötött, egyszer használható helyi tárolása; döntésbe és auditba csak ID, SHA-256 és bájtméret kerül | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `CORE 3.19` | Development Self-Knowledge Snapshot — a kanonikus érettségi nyilvántartásból és explicit forrásjegyzékből determinisztikus, payloadmentes, read-only fejlesztési önkép készül a System Orientation számára; tapasztalati reflexió nem módosíthat automatikusan identitást, Policyt, jogosultságot vagy érettségi állapotot | 2026-08-08; teljes Python-regresszió sikeres |
| `CORE 3.20` | Core Identity Layer Contract — a változatlan alapidentitás, a migrálható példányazonosság, a jogosultan módosítható tulajdonosi kapcsolat, a bizonyíték alapján fejlődő önkép és a személyre szabható megjelenés egységes, provenance-kötött szétválasztása | elfogadott architekturális modell; implementáció tervezett; `Docs/CORE_IDENTITY_LAYER_MODEL.md` |
| `CORE 3.21` | Evidence & Experience Precedence Contract — deklarált, öntesztelt, függetlenül ellenőrzött, személyesen és release-szinten elfogadott bizonyítékok külön kezelése; ütközéskor `evidence_conflict`, automatikus önminősítés nélkül | elfogadott architekturális modell; implementáció tervezett; `Docs/EVIDENCE_AND_USER_EXPERIENCE_MODEL.md` |
| `CORE 3.22` | Two-axis Capability Maturity Migration — külön `readiness` és `evidence_status`; az elavult `verified` maturity megszűnt, a személyes és release-elfogadás külön authority | helyi v2 registry- és schema-migráció kész; az önismereti és System Orientation felület külön összesítést ad |
| `CORE 3.23` | Personal Acceptance Registry Foundation — összetett capability/platform/build/revízió/téma/konfiguráció hatókörű, hozzáfűző tulajdonosi döntések; explicit supersession és `retest_required` | helyi implementáció kész; üres, igaz kezdőállapot; az önismereti snapshot csak összesített, payloadmentes státuszt lát |
| `POLICY 10.6` | Recoverable File Removal Foundation — a hétköznapi törlés alapértelmezése Kukába helyezés; a végleges törlés külön, opcionális, figyelmeztetett high-risk mód. Csak Policy-modell, nincs fájlművelet vagy új jogosultság | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `SECURITY 4.1` | Identity & Authorization | Sprint 3.4 |
| `SECURITY 4.2` | Security Foundation | Sprint 3.6 |
| `SECURITY 4.3` | Secure Persistence Foundation | Sprint 3.7 |
| `SECURITY 4.4` | System Integrity Foundation | Sprint 3.12 |
| `SECURITY 4.5` | Remote Provider Security Foundation | 2026-07-23 |
| `SECURITY 4.6` | Platform Session Safety Foundation — platformkövető, nem személyes helyi munkamenet-korlátozás; macOS Session State Signal + Core Security értelmezés | elkészült: 2026-07-25 |
| `SECURITY 4.7` | Local Owner Identity Foundation — explicit, titkosított helyi tulajdonosi bootstrap; nincs saját jelszó vagy biometrikus adattárolás | elkészült: 2026-07-25 |
| `SECURITY 4.8` | Local Platform Authentication Context — explicit, titkosított kapcsolat az ALL-is-One tulajdonos és a macOS aktuális `GeneratedUID` principalja között; csak LOW assurance, nincs jelszó- vagy biometrikusadat-kezelés | helyi implementáció: 2026-07-25 |
| `SECURITY 4.9` | Fresh Authentication Evidence Foundation — rövid életű, átlátszatlan hitelesítési bizonyíték szerződése | commit: `89d3249` |
| `SECURITY 4.10` | Evidence Consumption Rules — platformhoz, alanyhoz, kihíváshoz és egyetlen döntéshez kötött bizonyíték | commit: `0b2510c` |
| `SECURITY 4.11` | Voice Authority Foundation — hangprofil-metaadat és felismerési állapot; nincs hangminta vagy hangfelvétel | commit: `b339666` |
| `SECURITY 4.12` | High-risk Confirmation Window — döntéshez kötött megerősítési és friss-hitelesítési szerződés | commit: `6e5f5ab`; bővítés: `b589939` |
| `SECURITY 4.13` | Optional Verbal High-risk Mode — manuálisan választható, figyelmeztetett hangos megerősítési profil | commit: `6e5f5ab` |
| `SECURITY 4.14` | Adjustable Security Settings Foundation — tulajdonos által állítható és titkosítottan mentett biztonsági profilok | commit: `b589939` |
| `SECURITY 4.15` | Canonical Constitution Root & Derivative Contract — az eredeti Alapokmány v1.0 változatlan kanonikus gyökér; minden hiteles tulajdonosi módosítás külön, megőrzött és előző hashre kapcsolt származtatott példány. Az ALL-is-One önálló átírása és aktiválása tiltott | kötelező, tervezett kiadási kapu; `Docs/CONSTITUTION_DERIVATIVE_TRUST_MODEL.md` |
| `SECURITY 4.16` | Constitution Startup Verification — indulás csak ismert kanonikus gyökérrel és hiteles aktív derivatíva-bizonyítékkal; eltérésnél fail-closed restricted/recovery | tervezett |
| `SECURITY 4.17` | Constitution Runtime Guard — futás közbeni eltérésjelzés, karantén és utolsó hiteles változat felajánlása automatikus törlés nélkül | tervezett |
| `TRUST 15.0` | Permissioned Home Constitution Ledger — a macOS-, Windows- és Linux-példány hash-kapcsolt, aláírt, legalább 2/3 ellenőrzésű Trust-lánca; igazolás nem jelent alkalmazást | tervezett; nem része a Personal Mac Alpha kapujának |
| `TRUST 15.1` | Community Derivative Assessment — alapelvenkénti százalék, bizonytalanság és kifogás; többség sem írhatja át a kanonikus gyökeret vagy kényszeríthet helyi alkalmazást | tervezett; Sybil- és manipulációvédelem szükséges |
| `DISTRIBUTED 16.0` | Three-Machine Network Entry Gate — személyesen elfogadott Mac–Windows–Linux példányazonosság, kölcsönös hitelesítés, titkosított kapcsolat, visszavonás és egy ártalmatlan manifestlekérés | kötelező kapu; a 16.x implementáció előtte nem nyitható meg |
| `DISTRIBUTED 16.1` | Signed Capability Manifest & Content Address — determinisztikus csomag, hash/CID, kiadó, kompatibilitás, jogosultság, provenance, rollback és visszavonás | tervezett; csak `16.0` után |
| `DISTRIBUTED 16.2` | Consent-Gated Peer Retrieval — külön engedély a részletekhez, letöltéshez, telepítéshez és aktiváláshoz; hitelesített P2P átvitel | tervezett; automatikus telepítés nélkül |
| `DISTRIBUTED 16.3` | Quarantine, Verification & Last-Known-Good — elkülönített teszt, többrétegű supply-chain ellenőrzés, staged rollout, visszavonás és rollback | tervezett |
| `DISTRIBUTED 16.4` | Home Trust Ledger — append-only, szinkronizált otthoni registry konfliktus-, kiesés- és újrajátszás-teszttel | tervezett; nem nevezhető még közösségi decentralizációnak |
| `DISTRIBUTED 16.5` | Community Evidence & Publisher Trust — bizonyítéktípusos értékelés, kiadói múlt, több forrás és Sybil-/kollúzióvédelem | Vision; külső tesztpéldányok szükségesek |
| `DISTRIBUTED 16.6` | Public Merkle Anchoring — belső ledger kötegelt gyökér-horgonyzása meglévő publikus láncra | Vision; külön technikai és költségaudit |
| `DISTRIBUTED 16.7` | Updates & Capabilities Surface — frissítések, képességek, telepített csomagok, kiadók és fejlesztői kiadás read-only/approval felülete | Planned a hálózati és Trust-alap után |
| `DISTRIBUTED 16.8` | Licensing & Marketplace — hagyományos vagy opcionális kriptofizetés, Paymaster/relayer, licencbizonyíték, letét, visszatérítés és vita | Vision; pénzügyi/jogi audit kötelező |
| `DISTRIBUTED 16.9` | Specialized ALL-is-One Editions — platform-, hardver- és feladatspecializált profilok közös Core/Alapokmány/szerződés-határral és mérhető benchmarkkal | Vision |
| `DISTRIBUTED 16.10` | Constitutional Derivative Registry — külön lineage-, diff-, elvi/ártási értékelési és helyi aktiválási felület | Vision; nem normál piactéri csomag |
| `DISTRIBUTED 16.11` | Token Decision Audit — saját kereskedhető token technikai, jogi, gazdasági és biztonsági szükségességének vizsgálata | Vision; alapállapotban nincs saját token |
| `INTERACTION 5.1` | Local User Interaction Shell | Sprint 3.13 |
| `INTERACTION 5.2` | Session Foundation és Verified Core Session Context | Sprint 3.14 |
| `INTERACTION 5.3` | Local Web UI Adapter — loopbackes, második Interaction referenciaadapter; magyar Human nézet, elkülönített diagnosztika, Core-ból származó provider/modellválasztó | 2026-07-25 |
| `INTERACTION 5.4` | Natural-language Core Query Routing — szűk, determinisztikus rendszerkérdések hiteles Core-forráshoz irányítása AI-hívás nélkül | 2026-07-25 |
| `INTERACTION 5.5` | Approved Action Review Surface — Local Web UI-ból macOS Use szándék → Core-javaslat → külön, egyszeri jóváhagyás → már elfogyasztott ApprovedAction szerinti, látható végrehajtás; személyes Finder-teszt sikeres | 2026-07-25 |
| `INTERACTION 5.6` | Natural Local Resource Selection — szűk, determinisztikus magyar keresőkérés → Core által lekért PLATFORM 1.7-jelöltek → a válasz alatt megmaradó, kattintható Finder-választás; a kattintás a Core-jóváhagyási láncon halad át | személyes macOS teszt: UT-007, 2026-07-25 |
| `INTERACTION 5.7` | Natural Local Action Proposal — a szűk magyar `nyisd meg` / `mutasd meg` szándék ugyanazon helyi jelöltkeresést használja, majd konkrét Finder-választást és Core-jóváhagyási láncot ad; nincs AI, automatikus végrehajtás vagy új Skill | személyes macOS teszt: UT-008, 2026-07-25 |
| `INTERACTION 5.8` | Developer Workflow 0.1 — természetes, helyi VS Code-os projekt-/mappanyitási kérés → PLATFORM 1.7 projektjelöltek + Discovery-igazolt VS Code → Core-javaslat és ApprovedAction szerinti, látható megnyitás; egyértelmű jelöltnél maga a kérés az egyszeri, alacsony kockázatú engedély, több jelöltnél választást kér | 2026-07-26 |
| `INTERACTION 5.9` | AI-Assisted Intent Translation Foundation — explicit local/remote provider csak szűk, JSON-os `open_in_vscode` vagy `reveal_in_finder` szándékot adhat; a Core helyi tényekkel érvényesít, választást kér vagy a már létező ApprovedAction-láncot használja | élő OpenAI validáció: 2026-07-26 |
| `INTERACTION 5.10` | Temporary Local Reference Context — a Web UI egy munkamenetén belül a Core csak az utoljára felhasználó által megnevezett erőforrás keresőkifejezését tarthatja meg. Az „ezt / azt” és az „inkább a Finderben” folytatás új Platform keresést indít; útvonal, választás és jogosultság nem öröklődik. A provider–modell pár böngészőnkénti UI-alapbeállítás, nem Core- vagy remote-consent állapot. | helyi implementáció + célzott tesztek: 2026-07-26; tudatosan elhalasztva a szélesebb Context/Policy/decision alapig |
| `INTERACTION 5.12` | Local Task Surface — a Core Task állapot látható Local Web UI-felülete; nincs AI-, Integration- vagy háttérvégrehajtás | commit: `4696eb0`; tartósítás: `1acee73` |
| `INTERACTION 5.13` | Natural Application Launch — Platform Discoveryben felismert `.app` megnyitása a Core-javaslat és egyszer használható jóváhagyás útján | commit: `4696eb0` |
| `INTERACTION 5.14` | Openable Application Orientation — AI nélküli alkalmazásnév-orientáció Platform Discoveryből | commit: `234afd4` |
| `INTERACTION 5.15` | Shortcut Action Review Surface — külön high-policy javaslat és jóváhagyás helyi Shortcuthoz | commit: `54e93d4`; személyes Shortcut-teszt még szükséges |
| `INTERACTION 5.16` | macOS Speech Preview Surface — hanglista, alapértelmezett `Tünde (Premium)` és irányított felolvasási review | commit: `1920ed7` |
| `INTERACTION 5.17` | macOS Speech Input Permission Surface — mikrofon- és Speech Recognition-engedély látható előkészítése | commit: `6f3cc40`; személyes engedélyteszt még szükséges |
| `INTERACTION 5.19` | Intent Review Contract — felületfüggetlen, útvonalmentes Intent-review adat | commit: `89d3249` |
| `INTERACTION 5.22` | Intent Decision Outcome Contract — felületfüggetlen döntési eredmény, UI és végrehajtás nélkül | commit: `0b2510c` |
| `INTERACTION 5.23` | Approval Outcome Contract — egységes jóváhagyási eredményállapot | commit: `0b2510c` |
| `INTERACTION 5.24` | Voice Conversation Session Foundation — aktív, szüneteltetett és leállított hangmunkamenet-szerződés | commit: `b339666` |
| `INTERACTION 5.25` | Dictation Draft Foundation — szerkeszthető, küldés előtti diktálási piszkozat | commit: `b339666` |
| `INTERACTION 5.26` | Cognition Response Contract — Presentation-semleges answer/consent/provider-handoff/context/review állapot, szegmenstípusokkal, eredetjelöléssel és szükséges felhasználói lépéssel | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTERACTION 5.27` | Hybrid Cognition Response — az engedélyezett providereredmény AI-origin, untrusted szegmensként ugyanazon Response–Reflection–Interaction szerződésen jelenik meg | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTERACTION 5.28` | Hybrid Provider Failure Contract — providerhiba esetén generált tartalom nélküli, Presentation-semleges `provider_failed` + `retry` állapot | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTERACTION 5.38` | Developer Alpha Dictation Draft Gateway — tokenvédett Dashboard catalog/propose/approve út egyetlen, Core-jóváhagyott macOS átíráshoz; az eredmény szerkeszthető, `sent: false` piszkozat, nem audit-, Memory- vagy automatikus üzenet | Core/Gateway és Dashboard/widget Presentation-bekötés kész; 48 backendteszt, lint, production build és 2/2 renderelési teszt sikeres; személyes próba következik |
| `INTERACTION 5.39` | Developer Alpha Voice Session Gateway — tokenvédett, tulajdonosi, időkorlátos és egyidejűleg egyetlen folyamatos hangmunkamenet életciklusa; a lifecycle önmagában nem rögzít hangot és nem tárol átiratot | Core/Gateway, Dashboard- és widgetvezérlés helyben elkészült; célzott Core- és HTTP-tesztek, lint, production build és 2/2 renderelési teszt sikeres. A natív hangfolyam és beszélőazonosítás későbbi integráció. |
| `INTERACTION 5.40` | Ephemeral Voice Capture Port — platformfüggetlen hangfolyamhatár, amely csak aktív Core-munkamenetben indítható; pause/resume/stop követi az életciklust, az átirati szegmensek egyszer olvashatók és nem kerülnek auditba vagy Memoryba | Gateway-, tokenvédett HTTP- és Dashboard-proxy szerződés helyben elkészült; fake adapterrel igazolt. A natív Swift capture adapter még nincs bekötve. |
| `PLATFORM 1.12 / INTERACTION 5.41` | macOS Continuous Voice Loop — a natív Speech/AVFoundation adapter szegmensenként felismer, a Dashboard vagy widget továbbítja az átmeneti szöveget a Core-nak, majd a macOS kiválasztott hangja felolvassa a választ | Helyi implementáció kész; pause/resume/stop megszakítja a capture-t, a felolvasás alatt a mikrofon szünetel. Swift fordítás, célzott backend/HTTP-, lint/build- és renderelési tesztek sikeresek; személyes Alpha-próba szükséges. |
| `AI 6.1` | OpenAI Provider Adapter — helyi Keychain-beállítás, Security-kapu és Responses API-adapter elkészült; a Sol/Terra/Luna tesztmodellek explicit engedélyezettek, a Luna élő ellenőrzése sikeres | 2026-07-23 |
| `AI 6.2` | Verified Core Context — minimális System Facts és Session Facts a provider szerephatárának tisztázásához; Luna élő ellenőrzése sikeres | 2026-07-23 |
| `CONTEXT 8.1` | Provider Operating Contract Foundation — helyi, verziózott Provider Passport és kérésenkénti Handshake minden normál AI Context Packben; a modell nyelvi szolgáltató marad, a Core a kanonikus authority | 2026-07-26 |
| `CONTEXT 8.2` | Task Context Pack Foundation — korlátos, forrás- és érzékenységjelölt feladattények; érzékeny pack nem renderelhető provider-szöveggé | commit: `709563f` |
| `CONTEXT 8.3` | Explicit Task Context Review — a Core-owned pack egy providerhez és modellhez kötött, lejáró, egyszer használható reviewja | commit: `709563f` |
| `CONTEXT 8.4` | Verified Context Source Selection — explicit Workspace Orientation eredményből allowlist szerint létrehozott, útvonal- és tartalommentes pack; egyszeri review után egy AI-kéréshez csatolható | commit: `bd898ac` |
| `CONTEXT 8.6` | Verified Platform Context for AI Intent Translation — legfeljebb 30 ellenőrzött alkalmazásnév a szűk AI-szándékfordításhoz | commit: `234afd4`; élő OpenAI-validáció sikeres |
| `CONTEXT 8.7 / INTERACTION 5.46` | Unified System Voice — a provider az ALL-is-One felügyelt gondolkodási és nyelvi közreműködőjeként egységes többes számú rendszerhangon válaszol; a Core-authority, tényeredet és rövid providerattribúció változatlanul elkülönül | helyi implementáció és célzott tesztek kész; élő Alpha-validáció következik |
| `MEMORY 9.1` | Local User Vocabulary Foundation — explicit aliasz → Platform által ellenőrzött alkalmazásnév; nincs automatikus tanulás | commit: `234afd4` |
| `MEMORY 9.2` | Approved Learning Canonical Write — kizárólag elfogadott, független ellenőrzést már nem igénylő, tulajdonos vagy jogosult felnőtt által review-zott Cognition-javaslat írható egyszer használható úton helyi Memory vagy Knowledge rekorddá; konfigurált Storage esetén előbb tartós mentés történik | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `MEMORY 9.3` | Canonical Record Lifecycle Review — a rekord tulajdonosa javítási, visszavonási, törlési vagy lejárat-módosítási javaslatot készíthet; a foundation nem hajtja végre a módosítást, a tranzakcióbiztos Storage-végrehajtás későbbi sprint | helyi szerződés és célzott tesztek kész; Git-rögzítés előtt |
| `MEMORY 9.4` | Transactional Lifecycle Execution — tulajdonos által külön jóváhagyott 9.3-javaslat egyszer hajtható végre; javítás és lejáratváltás új rekordverziót, visszavonás inaktív tombstone-t, törlés eltávolítást eredményez, Storage/RecordStore hiba esetén rollbackkel | helyi implementáció és rollback-teszt kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.1` | Integration Catalog Foundation — Core-owned read-only Integration-katalógus | commit: `c5aa91b` |
| `INTEGRATIONS 13.2` | macOS Shortcuts Catalog Foundation — korlátos, csak olvasható Shortcuts-névlista | commit: `234afd4` |
| `INTEGRATIONS 13.3` | Approved Shortcut Execution Foundation — high-policy, egyszer használható ApprovedActionhöz kötött Shortcut-végrehajtás | commit: `54e93d4`; személyes Shortcut-teszt még szükséges |
| `INTEGRATIONS 13.4` | macOS Speech Preview Foundation — telepített hang rendszer-mintamondatának irányított felolvasása | commit: `1920ed7` |
| `INTEGRATIONS 13.5` | macOS Local Text Readback — látható válasz korlátos helyi felolvasása | commit: `1920ed7` |
| `INTEGRATIONS 13.6-A` | macOS Speech Input Permission Gate — külön, medium-policy Core-lánc a mikrofon- és Speech Recognition macOS rendszerengedélyének kéréséhez; nincs hangrögzítés vagy felismerés | commit: `6f3cc40`; személyes engedélyteszt még szükséges |
| `INTERACTION 5.18` | Dashboard Gateway Foundation — a READY Core nyilvános, korlátos, útvonal- és titokmentes `dashboard_snapshot.v1` olvasási modellje; nincs UI vagy műveletindítás | commit: `494bf4a`, kiegészítések: `7ec94c1`, `be2591e` |
| `INTEGRATIONS 13.6-B` | macOS One-Shot Transcription Foundation — egyszeri, korlátos natív átirat; nincs tartós hang vagy auditált átiratszöveg | commit: `da121a1`; személyes Dashboard-teszt még szükséges |
| `INTEGRATIONS 13.7` | Cross-Platform Approved Open/Reveal Parity — macOS és Windows megnyitási szerződések paritása | commit: `89d3249` |
| `INTEGRATIONS 13.8` | macOS Recoverable File Disposition — egyszer használható ApprovedActionből rögzített Finder-művelettel Kukába helyezés vagy korlátozott visszaállítás; nincs végleges törlés, shell vagy átnevezés | helyi implementáció és célzott tesztek kész; személyes elfogadási teszt később |
| `INTEGRATIONS 13.9` | macOS Safe File Creation — atomikus, felülírásmentes üres fájl- és mappalétrehozás kizárólag a felhasználó saját home fáján belül; nincs tartalomírás vagy automatikus szülőlétrehozás | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.10` | macOS Safe File Movement — fájl vagy mappa mozgatása/átnevezése a saját home fán belül, natív no-clobber végrehajtással és utóellenőrzéssel; nincs felülírás vagy home-gyökér mozgatás | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.11` | macOS New Text File Creation — új UTF-8 fájl atomikus, felülírásmentes írása egyszer használható Core-payloadból; tartalom nem kerül döntési vagy execution auditba | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `TASKS 11.1–11.2` | Tartós feladat és explicit lezárás/törlés | commit: `1acee73` |
| `TASKS 11.3–11.4` | Szüneteltetés/folytatás és explicit eredményrögzítés | commit: `3fea465` |
| `COGNITION 20.0` | Cognition Boundary & Evidence Contract — State, Memory, Knowledge és Task Context források egységes, payloadmentes bizonyítékhivatkozása; a következtetés, provider-javaslat és tanulási javaslat kötelezően elkülönül, és egyik sem válhat ezen a rétegen kanonikus ténnyé | implementálva és célzottan tesztelve: 2026-08-01 |
| `COGNITION 20.1` | Perception and Semantic State Model — a címkézett állítások determinisztikus alany–predikátum állapotképe; ellentmondás, lejárat, derived, untrusted és proposed állapot külön jelölve, önkényes értékválasztás nélkül | implementálva és célzottan tesztelve: 2026-08-01 |
| `COGNITION 20.2` | Relationship and Pattern Model — explicit, irányított és bizonyítékhoz kötött kapcsolatok; legalább két külön sourced előfordulásból visszavonható ismétlődési javaslat, automatikus tanulás vagy jóslás nélkül | implementálva és célzottan tesztelve: 2026-08-01 |
| `COGNITION 20.3` | Local Inference Engine — névvel és pontos verzióval regisztrált deklaratív equality-szabályok; kizárólag aktuális, konfliktusmentes sourced szemantikai inputból készít `derived`, nem kanonikus állítást | implementálva és célzottan tesztelve: 2026-08-01 |
| `COGNITION 20.4` | Planning Support — explicit célhoz kötött, nem végrehajtható lépések és szimbolikus Capability-, Policy-, Approval-, Context- vagy User Choice kapuk; nem Task és nem ApprovedAction | implementálva és célzottan tesztelve: 2026-08-01 |
| `COGNITION 20.5–20.11` | Response, Reflection, Learning Gate, Provider Policy, Origin Model, Orchestrator és Escalation Gateway | commit: `f375be8` |
| `COGNITION 20.12–20.18` | Provider-ingestion, hibrid kör, evidence manifest, sufficiency, clarification, provider-összevetés és audit | commit: `713a446` |
| `COGNITION 20.19` | Core Cognition Runtime Boundary — a teljes local-first hibrid lánc Core-tulajdonú, explicit `created/ready/degraded/stopped` életciklust, állapotképet és egyetlen nyilvános kérésbelépési pontot kap; Dashboard-függőség nélkül | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.20` | Verified Canonical Learning Intake — kizárólag explicit rekordazonosítóval kiválasztott, hozzáférhető `approved_learning.v1` Memory/Knowledge rekord alakítható vissza sourced Cognition-állítássá; nincs teljes memóriakeresés, automatikus tanulás vagy providerátadás | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.21` | Canonical Source Selection — explicit requester, rekordazonosítók és opcionális predikátum-allowlist alapján áll össze a helyi Cognition-forráscsomag | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.22` | Local Knowledge Response — az explicit kiválasztott, konfliktusmentes kanonikus forrásokból provider nélkül, Reflection-ellenőrzött helyi válasz készülhet | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.23` | Contradiction Resolution Proposal — ellentmondó szemantikai állapotnál evidence- és statement-hivatkozásos felhasználói választási javaslat készül, automatikus győztes nélkül | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.24` | Local Response Confidence Gate — szükséges predikátumok, konfliktus és állítható bizonyossági küszöb alapján helyi választ, visszakérdezést vagy providersegítségre jogosult állapotot jelez; providert nem hív | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTERACTION 5.30` | Canonical Knowledge Review Contract — Presentation-semleges, tulajdonoshoz kötött `canonical_knowledge_review.v1` nézet a forrás, érték, confidence, lejárat és engedélyezett életciklus-műveletek megjelenítéséhez | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTERACTION 5.31` | Unified Self-Interface Control Foundation — az írás, diktálás, beszélgetés, Widget és Dashboard ugyanazon Core-validált, nem végrehajtható `self_interface_control.v1` utasítást kapja ismert felületekhez és ablakokhoz; nincs geometriavezérlés, platformjog vagy távoli authority | 2026-08-03; 28 célteszt sikeres |
| `INTERACTION 5.32` | Self-Interface Control Outcome Contract — exact instruction/intent/target korrelációjú, payloadmentes `applied/rejected/failed/confirmation_required` Presentation-visszajelzés; megerősítetlen utasítás nem állítható végrehajtottnak | 2026-08-03; az 5.31–5.32 csomag 36 céltesztje sikeres |
| `INTERACTION 5.33` | Dashboard Control Outcome Gateway — tokenvédett, visszajátszás-ellenálló Alpha végpont a Core-validált felületi utasítás és az exact Presentation-outcome között; legfeljebb 256 függő rekord, sikeres elfogyasztás után törlés | 2026-08-03; 30 Core/Interaction célteszt sikeres |
| `INTERACTION 5.34` | Dashboard Control Application — a Presentation a Core-validált allowlistes felületi utasítást alkalmazza, majd `applied`, `failed` vagy `confirmation_required` outcome-ot küld; nincs platformjog vagy automatikus layout reset | 2026-08-03; lint, production build és 2/2 renderelési teszt sikeres |
| `INTERACTION 5.35` | Self-Interface Confirmation Consumption — a megerősítést igénylő felületi utasítás függőben marad, a látható Dashboard-döntés ugyanazt az egyszer használható utasítást teszi végrehajthatóvá, az outcome pedig végleg elfogyasztja | 2026-08-03; célzott Core-, HTTP- és Dashboard-tesztek kész |
| `INTERACTION 5.36` | Self-Interface Rejection Completion — a Dashboard látható „Mégse” döntése indokolt `rejected` outcome-mal lezárja és elfogyasztja a függő utasítást; sikertelen visszajelzésnél a modal nyitva marad | 2026-08-03; célzott Core- és Dashboard-ellenőrzés kész |
| `INTERACTION 5.37` | Self-Interface Confirmation Lifecycle — tokenvédett függőállapot-lekérdezés, munkamenet-szintű modalhelyreállítás, lejárati visszajelzés és feldolgozás alatti kettős kattintásvédelem | 2026-08-03; implementáció és célzott ellenőrzés kész |
| `COGNITION 20.25` | Knowledge Query Contract — requester, alany, predikátumok, forrástípusok és időpont alapján owner-scoped, aktív `approved_learning.v1` rekordokat választ; nem természetesnyelv-feldolgozás | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.26` | Local Answer Decision Pipeline — a queryt, source selectiont, confidence gate-et, conflict clarificationt és helyi választ egy Presentation-semleges láncba rendezi; hiánynál csak providersegítségre jogosult állapotot ad | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.27` | Answer Provenance View — payloadmentes `answer_provenance.v1` nézet a helyi/clarification/provider-eligible útvonalról, Memory/Knowledge forrásszámról, minimum confidence-ről, konfliktusról és forrásazonosítókról | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.28` | Self Query Contract — explicit Identity, Capabilities, Limitations, Components vagy Runtime kérdés csak a Self Model sourced állításait választja ki | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.29` | Capability Development Explanation — provider nélküli magyar/angol összefoglaló a jelenlegi képességek, ismert hiányok, fejlesztéssel elérhető potenciál és Vision darabszámáról | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `COGNITION 20.30` | Capability and Knowledge Graph Contract — Self Model, Capability, Skill, Integration, Operation Contract és Policy metaadatból determinisztikus, payloadmentes read-only snapshot; tokenvédett Dashboard Gateway, vizuális végrehajtás nélkül | Core/Gateway commit: `4e2a121`; Dashboard PREVIEW: `03d9df8`; Alpha LIVE-bekötés: `70b2ac6` |
| `INTERACTION 5.29` | Multilingual Display Localization Foundation — a platformközi, menthető gépi állapotkód változatlan marad, miközben az Interaction-, Task- és Dashboard-szerződés locale-alapú állapot-, teendő- és felületcímkét ad; magyar alapcsomag, angol fallback, nyers `snake_case` megjelenítés nélkül | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTERACTION 5.47` | Continuous Dashboard Conversation Context — közös Dashboard–Widget munkamenetazonosító, teljes visszagörgethető session-előzmény és legfeljebb húsz üzenetes, összméretében is korlátozott, nem tartós Core→provider kontextus; rövid visszautalás csak Core-validált műveleti útba fordulhat | helyi implementáció kész; Core `70 passed`, Dashboard lint/build és `2 passed`; személyes Alpha-próba előtt |
| `INTERACTION 5.48` | Explicit Remote Provider Session Consent — a Dashboard és a Widget az első távoli üzenet vagy a folyamatos Beszélgetés mód indítása előtt egyszer, közérthetően kér munkamenet-engedélyt; elfogadás után ugyanazt a session-jogosultságot használják, elutasításkor az üzenet nem hagyja el a gépet | helyi implementáció kész; 87 kommunikációs/hangteszt, Dashboard lint/build és 2/2 renderelési teszt sikeres; személyes Alpha-próba következik |
| `INTERACTION 5.49` | Live Operational Snapshot — a Platform Adapter friss, tartalommentes CPU-, memória-, tárhely-, hálózat-, akkumulátor-, hőmérséklet- és folyamatszám-pillanatképet ad; a Core payloadmentes allowlisten át jelöli a forrást és időpontot, a Dashboard pedig csak élő vagy őszinte `unknown` értéket mutat | macOS/Windows/Linux technikai bekötés és Dashboard-integráció helyben kész; céltesztek, HTTP-regresszió, lint és production build sikeres; személyes Alpha-monitorpróba `UT-013` néven halasztva a kész Dashboardig |
| `INTERACTION 5.50` | Operational Capability Readiness — a Core külön kezeli a futásidejű elérhetőséget, fejlesztési érettséget, személyes bizonyítékot, platformadaptert, OS-engedélyt és műveleti jóváhagyást; a tokenvédett Dashboard ebből mutatja, mi kérhető most és miért blokkolt | Core-szerződés, Gateway és Dashboard-integráció helyben kész; személyes használhatósági próba `UT-015` néven halasztva a kész Dashboardig |
| `SKILLS 7.1` | Workspace Project Orientation — explicit workspace helyi, read-only szerkezeti és Git-orientációja; nincs fájltartalom-olvasás, AI-hívás vagy módosítás | 2026-07-23 |
| `SKILLS 7.2` | Platform & Development Environment Orientation — platformfüggetlen, read-only alkalmazás- és eszközorientáció a Self Modelből | 2026-07-23 |
| `SKILLS 7.3` | macOS Use Skill Foundation — tesztelt, nem személyes végrehajtási alap: konkrét célparaméterhez kötött `ApprovedAction`, whitelistes macOS Integration és Core-ba visszatérő eredmény. Nincs még élő felhasználói CLI-út, onboarding vagy fájlmódosítás. | 2026-07-25 |
| `SKILLS 7.4-A` | Windows Explorer & Document Use Foundation — explicit, Core által kiadott ApprovedAction után végzett látható Explorer-megmutatás és dokumentumnyitás; nincs shell vagy általános programindítás. | átvéve: 2026-07-25 |
| `SKILLS 7.4-B` | Known Windows Application Opening — Discovery-katalógusban igazolt, argumentummentes `.exe` látható indítása Core-döntés és egyszer használható jóváhagyás után. | átvéve: 2026-07-25 |
| `SKILLS 7.5-W` | Windows File Creation & Copying — home-fára korlátozott üres fájl-, egyszer használatos payloados szövegfájl- és mappalétrehozás; hashhez kötött reguláris fájlmásolás hiányzó célra, felülírás és shell nélkül | Windows: `63 passed`; Mac-átvétel: `58 passed, 4 skipped`; integráció: `cefc24d` |
| `SKILLS 7.5` | macOS Recoverable File Disposition Skill — pontos létező cél vagy Kuka-forrás és külön visszaállítási cél Core-javaslata; csak Contract → Policy → Approval → Integration láncon hajtható végre | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `SKILLS 7.6` | macOS Safe File Creation Skill — pontos, még nem létező abszolút célból külön üresfájl- vagy mappalétrehozási javaslat; medium Policy és egyszer használható végrehajtás | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `SKILLS 7.7` | macOS Safe File Movement Skill — pontos létező forrás és még nem létező cél Core-javaslata mozgatáshoz vagy átnevezéshez; medium Policy és egyszer használható végrehajtás | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `SKILLS 7.8` | macOS New Text File Skill — új célhoz rövid életű helyi payloadot köt, majd csak annak ID/digest/méret bizonyítékát viszi végig a medium Policy és ApprovedAction láncon | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `SKILLS 7.9` | macOS Recoverable Text Editing Skill — meglévő, változatlan szövegfájlt csak verzióbizonyítékkal, rövid életű tartalmi payloaddal és előzetes helyreállítási másolattal cserél le | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.12` | macOS Recoverable Text Editing — home-fára korlátozott, symlinket tiltó, atomi fájlcserét végez; az eredeti példányt elkülönített recovery-területen tartja meg | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `SKILLS 7.10` | macOS Verified File Copying Skill — pontos reguláris forrást és még nem létező célt köt össze hash- és méretbizonyítékkal, medium Policy alatt | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.13` | macOS Verified File Copying — bináris fájlt is másolhat home-fán belül, symlink és felülírás nélkül; a felülvizsgálat óta változott forrást elutasítja | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `DEVELOPER ALPHA A.1` | Runtime Readiness Audit — platform, Python, belépési pont, Constitution, függőség, konfiguráció és install-előfeltételek read-only ellenőrzése | helyi implementáció kész; célzott Alpha csomag: `11 passed` |
| `DEVELOPER ALPHA A.2` | macOS Application Bundle Foundation — forráshoz kötött, saját Macre szánt vékony `.app` builder, explicit felülírási kapuval | helyi foundation kész; telepítési és személyes teszt később |
| `DEVELOPER ALPHA A.3` | Setup & Owner Onboarding Foundation — fix owner-, macOS-binding- és opcionális OpenAI-lépések a meglévő biztonsági parancsokra delegálva | helyi foundation kész; titkot nem olvas és nem tárol |
| `DEVELOPER ALPHA A.4` | Resident Process Supervisor Foundation — egyszerre egy futó példány, privát állapot/napló és szabályos shutdown | helyi foundation kész; crash-retry policy későbbi szűk lépés |
| `DEVELOPER ALPHA A.5` | Approved Dashboard Snapshot — a jóváhagyott Visual prototípus dry-run védett, egyirányú Presentation-szinkronja | helyi snapshot kész; Presentation lint/build és `2 passed` |
| `DEVELOPER ALPHA A.6` | Written Chat Gateway — csak szigorúan validált `LIVE communication.message.submit` léphet same-origin Node proxyn és session-tokennel védett loopback végponton a User Interaction Contractba | transport foundation kész; Dashboard/Core regresszió `21 passed`, közös runtime-indítás és providerbekötés hátravan |
| `DEVELOPER ALPHA PERSONAL USE` | Kötelező, végpontközi Personal Mac Assistant Baseline — napi használati vertikumok, legalább nyolc személyesen elfogadott macOS-művelet, verziózott Alpha-jelölt, konfigurációmegőrzés és rollback | aktív termékcél; `Docs/DEVELOPER_ALPHA_PERSONAL_USE_BASELINE.md` |

## In Progress

Aktív helyi csomag: `DEVELOPER ALPHA A.1–A.4` foundation és a korábbi
`CORE 3.15–3.17`, valamint `COGNITION 20.28–20.29`
rendszer-önismereti alap. A korábbi `COGNITION 20.19–20.27`, `MEMORY
9.2–9.4` és `INTERACTION 5.29–5.30` lánc a Core runtime-tól a kanonikus forráson,
tranzakciós életcikluson és strukturált tudáskérdésen át a helyi
válaszig és payloadmentes provenance-nézetig tart. A kapcsolódó implementáció és célzott
ellenőrzés elkészült; Git-rögzítésre vár. A `Visual/Blender`
orbitális master előkészítése külön vizuális munkafolyamatban aktív; annak
helyi, még épülő fájljai nem részei ennek az egységesítési commitnak. A
`COGNITION 20.9-B` továbbra is Vision, nem aktív implementáció.

A Developer Alpha foundation A.1 auditja elkészült; az A.2 vékony macOS
alkalmazásbuilder, az A.3 owner-onboarding határ és az A.4 single-instance
supervisor helyben implementált. A célzott ellenőrzés `11 passed`. Az A.5 a
jóváhagyott Visual → Presentation átadásra vár; a Visual, Presentation és
Blender területeket ez a csomag nem módosítja.

## Planned

| Munka | Cél | Függőség |
| --- | --- | --- |
| DEVELOPER ALPHA 0.1 | Resident macOS Runtime — telepíthető `.app`, Core/Engine supervisor, közvetlen widgetindítás és személyes stabilitási teszt | Operational Baseline; `Docs/DEVELOPER_ALPHA_BASELINES.md` |
| DEVELOPER ALPHA 0.2 | Personal Interaction — meglévő widget Chat Gateway-, diktálás- és folyamatos hangbekötése | 0.1; jóváhagyott Visual → Presentation snapshot |
| DEVELOPER ALPHA 0.3 | Supervised Developer Integration — repository/diff/test/review/build/rollback, commit és push külön jóváhagyással | 0.2; Developer Context és fájlműveleti alapok |
| INTERACTION 5.5-W | Windows Local Web UI Validation és személyes Use teszt | Mac_Codi INTERACTION 5.5 commitja; a teljes személyes Action Review teszthez PLATFORM 1.6-B átvétele |
| DASHBOARD D.2A | Professzionális Figma–Blender vizuális pipeline és determinisztikus scene master | D.1–D.2; `Visual/DASHBOARD_PRODUCTION_PIPELINE.md` |
| Native Fresh Authentication megszakítási validáció | A PLATFORM 1.11 rendszerablak explicit megszakítási ágának élő Mac-tesztje | sikeres PLATFORM 1.11 hitelesítés; külön személyes teszt |
| Voice personal validation | Speech permission és egyszeri átirat személyes macOS/Dashboard tesztje | INTERACTION 5.17 + INTEGRATIONS 13.6-B |
| MULTIPLATFORM PARITY | Windows és Linux teljes adapter-, telepítési, frissítési és felhasználói capability-paritása | személyesen használható macOS Alpha; párhuzamos platformmunka elkülönített handoffal |
| COMMUNICATION 14.0-A–D | Matrix/Element Remote Companion: Linux homeserveren read-only állapot és üzenet, beszélgetés, párosított low-risk kérés, majd Core-kihíváshoz kötött high-risk jóváhagyás | személyesen elfogadott Linux resident server; eszközazonosság, visszavonás, replay-védelem, célgépi Policy és manuális biztonsági profil; `Docs/REMOTE_COMPANION_MATRIX_ELEMENT_PLAN.md` |
| COMMUNICATION 14.1 | Párosított, kölcsönösen hitelesített és titkosított helyi ALL-is-One példánykapcsolat | platformparitás; Instance Identity; helyi Policy-határ |
| TRUST 15.1 | Publisher-, példány- és csomagazonossági alap, aláírt manifesttel és visszavonással | Constitution Integrity Guard; Recovery/rollback |
| DISTRIBUTED CAPABILITY 16.0–16.4 | A háromgépes kapu után aláírt manifest, engedélyezett P2P lekérés, karantén/rollback és helyi Trust Ledger; automatikus telepítés nélkül | COMMUNICATION 14.1; TRUST 15.1; last-known-good; `Docs/DISTRIBUTED_CAPABILITY_EXCHANGE_PLAN.md` |
| REMOTE/MOBILE FOUNDATION | Későbbi saját Companion kliens, VPN-alapú erős jóváhagyás, távoli mikrofon és hangszóró; nem az első távoli chatfelület | COMMUNICATION 14.0 tapasztalata; mobil visszavonás; célgépi Policy; külön személyes elfogadás |
| LIVING MIND LM.1–LM.4 | A hiteles 20.30 System Graph kiterjesztése és read-only, determinisztikus technikai Living Mind prototípus; teljes 3D látvány és Event Bus nélkül | Planned; a `COGNITION 20.31` az Alpha Working Memory számára fenntartott; `Docs/LIVING_MIND_NEURAL_VIEW_PLAN.md` |
| DASHBOARD D.3 | Layered Reality Dashboard–Alíz domain binding — a nyolc főmenü read modeljei, intentjei, Policy-/approval-kapui és audit-visszacsatolása | Elfogadott vizuális prototípus; valós Core-domain bekötés; `Docs/DASHBOARD_ALIZ_DOMAIN_BINDING_PLAN.md` |
| CORE 3.20 / MEMORY 9.5 / KNOWLEDGE 21.6 / COGNITION 20.51–20.52 | Identity Kernel–Self Model határ, Foundation Knowledge elkülönítés, kontrollált Knowledge Ingestion és Teacher/Validator tanítás | A már lefoglalt `COGNITION 20.31–20.50` után; nem autonóm tanulás; `Docs/ALIZ_COGNITIVE_FOUNDATION_AND_EXTENSION_ROADMAP.md` |
| INTERACTION 5.51 | Voice Comprehension Assurance — turn-state, beszédfelismerési bizonytalanság és célzott visszakérdezés | kész hangos Dashboard és személyes acceptance a `Docs/USER_TESTS.md` szerint |
| PLATFORM 1.20 / INTEGRATIONS 13.26–13.29 / SKILLS 7.11 | Connected Device és Apple Assistant Bridge — közös discovery/capability/policy lánc, Siri/App Intents híd, LG webOS és helyi ONVIF/RTSP kameraadapter | Developer Alpha + háromgépes helyi hálózat; eszközönkénti személyes validáció; `Docs/CONNECTED_DEVICE_AND_APPLE_BRIDGE_PLAN.md` |
| KNOWLEDGE 21.0–21.5 | Foundation Knowledge és read-only Birth State — verziózott fogalmak, források, bizonytalanságok, ellenpéldák és lokalizáció | `COGNITION 20.0–20.30`; nem személyes Memory; `Docs/ALIZ_ARCHITECTURE_ADOPTION_PLAN.md` |
| COGNITION 20.31–20.50 | A teljes funkcionális emberi-agyszerű kognitív szerkezet Alpha-alapja: Working Memory, Perception, Attention, csatornák, világ/okság/előrejelzés/cél/érték, integráció, opció, metakogníció, outcome, experience, autobiographical self és social cognition | Developer Alpha A-STRUCT/A-FULL kapuk; `Docs/DEVELOPER_ALPHA_FULL_SYSTEM_AND_COGNITION_MAP.md` |
| EXTERNAL 22.0–22.4 | Szelektív külső backend contract, majd Hermes és OpenClaw proof adapterek; teljes termékbeágyazás nélkül | Operational Baseline; licenc-, sandbox-, supply-chain- és authority-review; `Docs/ALIZ_ARCHITECTURE_ADOPTION_PLAN.md` |
| SKILLS 7.12–7.16 | Hermesből tanult, de natív ALL-is procedurális tanulás: Learning Candidate → inaktív Skill Proposal → sandbox → owner/Policy activation → revision/rollback | Developer Alpha; nincs automatikus aktív Skill-átírás, törlés vagy jogbővítés |
| ALÍZ EDU-01-GATE | Language System-, saját neurális réteg-, helyi Befogadó tár-, Felhasználó–LLM–Alíz Tanítási mód-, tanítási csomag-, kanonizálási, biztonsági, Dashboard read model- és migrációs fogadókeret. A kivitelezés kötelező R0 újrahasznosítási audittal indul: meglévő ALL-is-One, Hermes, OpenClaw, natív OS és érett komponensek build/adapt/integrate vizsgálata. 2026-10-13: a domain-fogadókeret és a négy Alíz-bekötési lépés kódja elkészült, végleges runtime-workstream kijelölése és teljes elfogadása nélkül. Célzott offline eredmény: 313 passed / 3 failed; részletek az `ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md` és `ALIZ_DEFERRED_TESTS_2026-10-08.md` fájlban. | R0 capability-gap/átvételi audit + teljes 01-es oktatási blokk → 01.X integrációs próba → 01.Z kanonikus szabvány. A végleges funkcionális azonosítók és belső struktúra csak ezután oszthatók ki; részletek: `Docs/ALIZ_ARCHITECTURE_ADOPTION_PLAN.md`, `Docs/DEVELOPER_ALPHA_FULL_SYSTEM_AND_COGNITION_MAP.md` és `Docs/ALIZ_TEACHING_MODE_AND_INTAKE_VAULT_IMPLEMENTATION_PLAN.md`. |

## Research

- kiadói aláírás és erősebb kiadási integritás a helyi baseline után;
- Policy / Protected Mode következményei integritási eltéréskor;
- recovery, tulajdonosi folytonosság és eszközköltözés végrehajtási modellje.

## Vision

- platform-specifikus Use Skill családok és elkülönített Application/Tool
  Integration réteg; a Platform csak a natív környezet tény- és
  képességfordítója marad;
- **Capability Gap Awareness:** a Capability Registry és a Self Model később
  összeveti a felfedezett alkalmazásokat a meglévő Platform-képességekkel,
  Integrationökkel és Skillekkel. A rendszer jelezheti, hogy egy alkalmazás
  felismert, de még nincs hozzá támogatott Integration vagy Skill; ebből csak
  fejlesztési javaslat készülhet. Nincs automatikus önmódosítás: minden
  bővítés tervezésen, jóváhagyáson, implementáción, teszten és integritás-
  ellenőrzésen keresztül történik;
- többplatformos adapterek és a rájuk épülő Skill-családok;
- többeszközös, titkosított távoli kommunikáció és Remote Access;
- decentralizált Trust Network, nyilvános kiadási metaadatok és független
  ellenőrzési bizonyítékok;
- ügynök- és feladat-orchestration a későbbi, biztonságos végrehajtási
  határok mögött.
- iPhone-on, saját VPN-en vagy más hálózaton általánosan használható Web UI:
  ez nem pusztán megjelenítőadapter, hanem Remote Access kérdés. Csak
  hitelesített távoli kapcsolat, session-védelem és megfelelő jogosultsági
  határ után válhat termékfunkcióvá.
- **Persistent Sidebar Interaction:** egy későbbi natív asztali Interaction
  adapterben az ALL-is-One saját, mindig elérhető oldalsávos kommunikációs
  felületet kaphat. A felület a Core tulajdonában lévő session, feladatállapot,
  jóváhagyáskérés és eredmény rövid, látható nézetét adja; nem dönt, nem kerül
  meg Core-határt és nem indít háttérműveletet. Nem része a CLI-nek, a
  loopbackes Web UI tesztnek vagy a jelenlegi macOS Use Skillnek.

## Új munka megnevezése

Mielőtt új funkcionális területet nyitunk, előbb igazoljuk, hogy önálló
felelősséggel, saját roadmapmel és saját fejlesztési ciklussal rendelkezik.
Így egy későbbi felhasználói kommunikációs réteg, egy Skill-család vagy a
kiadási/telepítési terület nem kerül tévesen a Core vagy a Security számozása
alá — ugyanakkor nem is kap mesterségesen korai külön workstreamet.
