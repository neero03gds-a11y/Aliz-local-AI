# ALL-is-One munkaterületi és történeti sprintindex

**Dátum:** 2026-07-23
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
| `POLICY 10.x` | Policy | Core-tulajdonú műveleti, kockázati és jóváhagyási követelmények; nem Integration és nem hitelesítőadat-kezelő. |
| `TASKS 11.x` | Tasks | Feladatmodell, helyi állapot és későbbi, explicit feladat-életciklus; önmagában nem végrehajtási vagy automatizálási réteg. |
| `INTEGRATIONS 13.x` | Integrations | Technikai, platform- vagy alkalmazás-specifikus végrehajtók; kizárólag a Core által kiadott ApprovedAction után cselekedhetnek. |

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
| `PLATFORM 1.10` | Native Fresh Authentication Discovery — csak olvasható macOS LocalAuthentication framework-elérhetőség a közös PlatformAdapteren és a Core lekérdezésén át; nincs natív hitelesítési UI, biometria, jelszó vagy tokenkezelés | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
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
| `CORE 3.10` | Canonical Intent Foundation — a determinisztikus Interaction-, hangátirat- vagy provider-szándékjelöltből Core-tulajdonú, platformfüggetlen, nem végrehajtható `CanonicalIntent`; nincs útvonal, Policy-, jóváhagyás- vagy Capability-állítás | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `CORE 3.11` | Intent Resolution Foundation — a Canonical Intent csak aktuális, read-only Platform-jelöltekre oldható fel; eredmény: nincs találat, egy ellenőrzött cél vagy többértelmű választás, de nincs automatikus választás vagy művelet | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| `CORE 3.12` | Intent-to-Operation Contract Bridge — csak `POLICY 10.3` szerint alkalmas, egyértelmű célból készít regisztrált Contract által validált `OperationRequest`-tervezetet; a VS Code-hoz külön, egyértelmű Discovery-igazolt alkalmazásjelölt kell | helyi implementáció és célzott tesztek folyamatban |
| `CORE 3.13` | Intent Decision Coordinator — a Canonical Intent → Resolution → Policy Gate → Operation Draft → Review elemeket egyetlen Core-oldali, teljesen nem végrehajtó előkészítési eredménybe rendezi | helyi implementáció és célzott tesztek folyamatban |
| `CORE 3.14` | Prepared Intent Proposal — explicit, Contract-ready Intent-előkészítés a meglévő Core döntés-előkészítési útjára kerülhet; nincs jóváhagyás vagy Integration-hívás | helyi implementáció és célzott tesztek folyamatban |
| `SECURITY 4.1` | Identity & Authorization | Sprint 3.4 |
| `SECURITY 4.2` | Security Foundation | Sprint 3.6 |
| `SECURITY 4.3` | Secure Persistence Foundation | Sprint 3.7 |
| `SECURITY 4.4` | System Integrity Foundation | Sprint 3.12 |
| `SECURITY 4.5` | Remote Provider Security Foundation | 2026-07-23 |
| `SECURITY 4.6` | Platform Session Safety Foundation — platformkövető, nem személyes helyi munkamenet-korlátozás; macOS Session State Signal + Core Security értelmezés | elkészült: 2026-07-25 |
| `SECURITY 4.7` | Local Owner Identity Foundation — explicit, titkosított helyi tulajdonosi bootstrap; nincs saját jelszó vagy biometrikus adattárolás | elkészült: 2026-07-25 |
| `SECURITY 4.8` | Local Platform Authentication Context — explicit, titkosított kapcsolat az ALL-is-One tulajdonos és a macOS aktuális `GeneratedUID` principalja között; csak LOW assurance, nincs jelszó- vagy biometrikusadat-kezelés | helyi implementáció: 2026-07-25 |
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
| `INTERACTION 5.12` | Local Task Surface — a már létező, nem tartós Core Task állapot látható Local Web UI-felülete: cím és opcionális tervlépések létrehozása, lista és explicit állapotjelölés; nincs AI-, Integration- vagy háttérvégrehajtás | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTERACTION 5.13` | Natural Application Launch — szűk magyar alkalmazásindítási kérés → Platform Discoveryben felismert `.app` → Core-javaslat és egyszer használható jóváhagyás → látható macOS Use megnyitás; több találatnál választás | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTERACTION 5.14` | Openable Application Orientation — szűk kérdésre a Core a Platform Discovery felismert alkalmazásneveiből, AI nélkül ad választ; a lista nem indít műveletet és nem jogosultság | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTERACTION 5.19` | Intent Review Contract — felületfüggetlen, útvonalmentes adat a Canonical Intent állapotáról, jelöltválasztásról, policyosztályról és esetleges műveleti tervezetről; Dashboard- vagy Web UI-bekötés nélkül | helyi implementáció és célzott tesztek folyamatban |
| `AI 6.1` | OpenAI Provider Adapter — helyi Keychain-beállítás, Security-kapu és Responses API-adapter elkészült; a Sol/Terra/Luna tesztmodellek explicit engedélyezettek, a Luna élő ellenőrzése sikeres | 2026-07-23 |
| `AI 6.2` | Verified Core Context — minimális System Facts és Session Facts a provider szerephatárának tisztázásához; Luna élő ellenőrzése sikeres | 2026-07-23 |
| `CONTEXT 8.1` | Provider Operating Contract Foundation — helyi, verziózott Provider Passport és kérésenkénti Handshake minden normál AI Context Packben; a modell nyelvi szolgáltató marad, a Core a kanonikus authority | 2026-07-26 |
| `CONTEXT 8.2` | Task Context Pack Foundation — korlátos, forrás- és érzékenységjelölt feladattények; érzékeny pack nem renderelhető provider-szöveggé | commit: `709563f` |
| `CONTEXT 8.3` | Explicit Task Context Review — a Core-owned pack egy providerhez és modellhez kötött, lejáró, egyszer használható reviewja | commit: `709563f` |
| `CONTEXT 8.4` | Verified Context Source Selection — explicit Workspace Orientation eredményből allowlist szerint létrehozott, útvonal- és tartalommentes pack; egyszeri review után egy AI-kéréshez csatolható | commit: `bd898ac` |
| `CONTEXT 8.6` | Verified Platform Context for AI Intent Translation — az AI szűk szándékfordításhoz legfeljebb 30, Platform Discovery által felismert alkalmazásnevet kaphat. A Core utána mindig helyben keres újra, választ és az ApprovedAction-lánc változatlan. | helyi implementáció + élő OpenAI validáció: 2026-07-26; Git-rögzítés előtt |
| `MEMORY 9.1` | Local User Vocabulary Foundation — explicit, nyelvfüggetlen felhasználói aliasz → helyi, Platform által ellenőrzött alkalmazásnév; nincs automatikus tanulás vagy provider-memória | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.2` | macOS Shortcuts Catalog Foundation — csak olvasható, bounded natív Shortcuts-névlista a Platformon és Core-on át; nincs indítás vagy módosítás | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.3` | Approved Shortcut Execution Foundation — pontos, helyben visszaellenőrzött Shortcut-név Core Contracton, high Policy-n és egyszer használható ApprovedActionön át; nincs shell vagy automatikus futtatás | helyi implementáció és célzott ellenőrzés kész; valódi személyes Shortcut-teszt és Git-rögzítés előtt |
| `INTEGRATIONS 13.4` | macOS Speech Preview Foundation — Core Contracton és egyszer használható ApprovedActionön át kizárólag helyben telepített hang macOS által szolgáltatott mintamondatának felolvasása; nincs tetszőleges szöveg, AI-eredetű tartalom vagy mikrofon | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.5` | macOS Local Text Readback — a már helyben látható AI-válasz 1500 karakteres felolvasása kézi jóváhagyással, vagy a felhasználó helyi állandó-felolvasási kapcsolója alapján; minden válasz külön Core Action és audit, fájl-, vágólap- vagy képernyőtartalom nélkül | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.6-A` | macOS Speech Input Permission Gate — külön, medium-policy Core-lánc a mikrofon- és Speech Recognition macOS rendszerengedélyének kéréséhez; nincs hangrögzítés vagy felismerés | commit: `6f3cc40`; személyes engedélyteszt még szükséges |
| `INTERACTION 5.15` | Shortcut Action Review Surface — elkülönített Local Web UI katalógus, javaslat és jóváhagyás a high-policy Shortcut-futtatáshoz; nincs természetes nyelvű automatikus futtatás | helyi implementáció és célzott ellenőrzés kész; valódi személyes Shortcut-teszt és Git-rögzítés előtt |
| `INTERACTION 5.16` | macOS Speech Preview Surface — a Platform által felismert hanglista, `Tünde (Premium)` alapértelmezett választása és külön javaslat/jóváhagyás a macOS saját mintamondatához; az automatikus felolvasás kizárt | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTERACTION 5.17` | macOS Speech Input Permission Surface — a mikrofon- és Speech Recognition-állapot látható Web UI felülete, külön engedélykérési javaslattal és jóváhagyással; nincs felvétel vagy transzkripció | commit: `6f3cc40`; személyes engedélyteszt még szükséges |
| `INTERACTION 5.18` | Dashboard Gateway Foundation — a READY Core nyilvános, korlátos, útvonal- és titokmentes `dashboard_snapshot.v1` olvasási modellje; nincs UI vagy műveletindítás | commit: `494bf4a`, kiegészítések: `7ec94c1`, `be2591e` |
| `INTERACTION 5.22` | Intent Decision Outcome Contract — Reviewból származó, felületfüggetlen és útvonalmentes állapot/indok/műveletazonosító kimenet; nincs UI vagy végrehajtás | helyi implementáció és célzott tesztek folyamatban |
| `INTERACTION 5.23` | Approval Outcome Contract — CoreDecisionből származó, felületfüggetlen javaslat/jóváhagyás szükséges/elutasított/nem végrehajtható állapot | helyi implementáció és célzott tesztek folyamatban |
| `INTEGRATIONS 13.7` | Cross-Platform Approved Open/Reveal Parity — a meglévő macOS és Windows reveal/application/document open Contract-család egységes ellenőrzése | helyi paritásteszt folyamatban |
| `SKILLS 7.1` | Workspace Project Orientation — explicit workspace helyi, read-only szerkezeti és Git-orientációja; nincs fájltartalom-olvasás, AI-hívás vagy módosítás | 2026-07-23 |
| `SKILLS 7.2` | Platform & Development Environment Orientation — platformfüggetlen, read-only alkalmazás- és eszközorientáció a Self Modelből | 2026-07-23 |
| `SKILLS 7.3` | macOS Use Skill Foundation — tesztelt, nem személyes végrehajtási alap: konkrét célparaméterhez kötött `ApprovedAction`, whitelistes macOS Integration és Core-ba visszatérő eredmény. Nincs még élő felhasználói CLI-út, onboarding vagy fájlmódosítás. | 2026-07-25 |
| `SKILLS 7.4-A` | Windows Explorer & Document Use Foundation — explicit, Core által kiadott ApprovedAction után végzett látható Explorer-megmutatás és dokumentumnyitás; nincs shell vagy általános programindítás. | átvéve: 2026-07-25 |
| `SKILLS 7.4-B` | Known Windows Application Opening — Discovery-katalógusban igazolt, argumentummentes `.exe` látható indítása Core-döntés és egyszer használható jóváhagyás után. | átvéve: 2026-07-25 |

## In Progress

| Funkcionális azonosító | Tartalom | Állapot |
| --- | --- | --- |
| `POLICY 10.1` | Approved Action Policy Foundation — Operation Kind szerinti low / medium / high policy-létra; a medium és high szabály még nem jár új végrehajtható művelettel | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt; a törlési/jogosultsági UX későbbi személyes felülvizsgálat tárgya |
| `POLICY 10.3` | Intent-to-Operation Policy Gate — csak egyetlen, aktuális Platform-tényre feloldott `CanonicalIntent` lehet jogosult későbbi Operation Contract-egyeztetésre; a jelenlegi reveal/open utak low besorolásúak, de nincs jóváhagyás vagy végrehajtás | helyi implementáció és célzott tesztek folyamatban |
| `INTERACTION 5.11` | Context Review Surface — a Local Web UI-ban a Core által előkészített Workspace Context Pack tényeinek, cél-providerének, modelljének és lejáratának látható áttekintése; a csomag a következő egyetlen AI-kéréshez csatolható | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `CONTEXT 8.5` | Context Transfer Outcome Transparency — a Context Review csak explicit remote consent után fogyhat el; a Human View és diagnosztika jelzi a tényleges egyszeri felhasználást | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `CONTEXT 8.6` | Verified Platform Context for AI Intent Translation — bounded, név-only platformalkalmazás-katalógus az explicit AI-szándékfordításhoz; nincs útvonal, fájl, választás vagy végrehajtási jog átadása | helyi implementáció, célzott teszt és élő OpenAI validáció kész; Git-rögzítés előtt |
| `MEMORY 9.1` | Local User Vocabulary Foundation — explicit módon tanított, titkosított helyi tárolóban megőrzött alkalmazásaliasz; a cél minden használatkor újra Platform Discoveryből ellenőrzött | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.1` | Integration Catalog Foundation — Core-owned, csak olvasható deklaráció a meglévő macOS- és Windows-Use technikai határokról és a hozzájuk tartozó Operation Contract azonosítókról | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.2` | macOS Shortcuts Catalog Foundation — platform által lekérdezett, legfeljebb 50 nevű, csak olvasható Shortcuts-katalógus; nincs végrehajtható Shortcut-művelet | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTEGRATIONS 13.6-B` | macOS One-Shot Transcription Foundation — explicit, medium-policy Core-javaslat és egyszer használható ApprovedAction után legfeljebb egy rövid natív `hu_HU` beszédfelismerési kísérlet; az átirat csak átmeneti hívóeredmény, nem kerül auditba vagy tartós tárolásba | helyi implementáció és célzott ellenőrzés kész; Dashboard push-to-talk és személyes macOS teszt előtt |
| `TASKS 11.1` | Persistent Task Foundation — explicit cím, forrás, rövid tervlépések és `planned → active → completed/cancelled` Core-owned életciklus; a meglévő titkosított Core Storage elérhetőségekor a `task.v1` rekord újraindítás után visszaállítható. Nincs automatizálás vagy végrehajtási jog. | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `TASKS 11.2` | Explicit Task Review & Closure — a Local Web UI-ban a tartós feladatok áttekinthetők, állapotuk kézzel jelölhető, és a felhasználó külön böngésző- megerősítésével végleg eltávolíthatók a Core-listából és titkosított Storage-ból. | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTERACTION 5.12` | Local Task Surface — a Task Foundation látható, explicit kezelése a Local Web UI-ban opcionális tervlépésekkel; nincs AI-kérés, végrehajtás vagy automatizálás | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTERACTION 5.13` | Natural Application Launch — egyértelmű, Platform Discoveryben felismert macOS alkalmazás látható megnyitása a meglévő Core-javaslat és egyszer használható jóváhagyási láncon; nincs shell vagy argumentum | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTERACTION 5.14` | Openable Application Orientation — AI nélküli, Core-owned eligazítás a jelenleg Platform által felismert alkalmazásokról; nincs indítás vagy jogosultság | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTERACTION 5.19` | Dashboard Interaction Adapter — a Local Web UI loopbackes, kizárólag olvasható `/api/dashboard` szerződésen át adja a Visual felületnek a Core Dashboard Snapshotját; nincs Dashboard-művelet vagy közvetlen Core-hozzáférés | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `INTERACTION 5.20` | Dashboard Scene Model — a hiteles `dashboard_snapshot.v1` adatból Föld–gyűrű–Hold–műhold vizuális elrendezést képez; a hiányzó domain továbbra is őszinte `unknown`, nincs szimulált működés vagy UI-végrehajtási jog | commit: `b6a1b33` |
| `TASKS 11.3` | Explicit Task Pause and Resume — a tartós helyi feladat `active ↔ paused` életciklusa; a szünet csak feladatállapot, nincs háttérvégrehajtás, időzítés vagy macOS-munkamenet-módosítás | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |
| `TASKS 11.4` | Explicit Outcome Capture — aktív helyi feladat rövid, explicit felhasználói eredmény-összefoglalóval történő `completed` lezárása; nincs automatikus értékelés, AI-hívás vagy végrehajtási napló | helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt |

## Planned

| Munka | Cél | Függőség |
| --- | --- | --- |
| INTERACTION 5.5-W | Windows Local Web UI Validation és személyes Use teszt | Mac_Codi INTERACTION 5.5 commitja; a teljes személyes Action Review teszthez PLATFORM 1.6-B átvétele |
| POLICY 10.2 | Platformnatív erős megerősítés és a high-risk policyhez szükséges friss hitelesítési bizonyíték kutatása | POLICY 10.1; nincs jelszó- vagy biometrikusadat-kezelés |
| SECURITY 4.9 | Fresh Authentication Evidence Foundation — rövid életű, átlátszatlan natív rendszerhitelesítési bizonyíték szerződése és lejáratellenőrzése; nincs natív begyűjtés vagy assurance-emelés | megvalósítva, célzott tesztekkel |
| SECURITY 4.10 | Evidence Consumption Rules — a friss bizonyíték azonos platformhoz, alanyhoz, kihíváshoz és egyetlen high-risk döntéshez kötve, Core-életcikluson belül egyszer használható | megvalósítva, célzott tesztekkel |
| SECURITY 4.11 | Voice Authority Foundation — hangprofil-metaadat és felismerési állapot alapján csak beszélgetési vagy policy-review alkalmasság; nincs hangminta vagy hangfelvétel | commit: `b339666` |
| SECURITY 4.12 | High-risk Confirmation Window — döntéshez kötött, rövid megerősítés és friss hitelesítési kihívás szerződése; nincs natív hitelesítési UI | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |
| SECURITY 4.13 | Optional Verbal High-risk Mode — tulajdonos által manuálisan kiválasztható, figyelmeztetett hangos megerősítési lehetőség; alapértelmezésben kikapcsolva | helyi előkészítő szerződés kész; Git-rögzítés előtt |
| SECURITY 4.14 | Adjustable Security Settings Foundation — egyszerű profilok és 30 mp–15 perc közötti manuális időablakok; explicit tulajdonosi megerősítés után titkosított helyi mentés és következő indításkori visszaállítás, Dashboard nélkül | helyi implementáció és célzott tesztek kész; Git-rögzítés előtt |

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
