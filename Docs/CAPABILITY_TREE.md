# ALL-is-One képességfa és hosszú távú terv

**Állapot:** hosszú távú képességkatalógus, történeti érettségi jelölésekkel.
Az alábbi számozás és készültségi jelek nem az új Alíz-keret elfogadásai.

Ez a dokumentum az ALL-is-One teljes, hosszú távú képességterületeit mutatja.
Nem sprintterv és nem ad automatikus implementációs felhatalmazást. Az aktív
és történeti sprintazonosítók forrása továbbra is a
`Docs/WORKSTREAM_AND_SPRINT_INDEX.md`.

Az aktuális működési és mappatérkép az [Alíz-munkafa](ALIZ_WORK_TREE.md),
a függőségi sorrend az [új sprintindex](WORKSTREAM_AND_SPRINT_INDEX.md).
Az [új Developer Alpha](ALIZ_DEVELOPER_ALPHA_BASELINE.md) kontrollált kommunikációra
és Hermes/OpenClaw-delegációra épül. A régi Developer Alpha fái történetiek.

## Állapotjelölések

| Jel | Állapot | Jelentés |
| --- | --- | --- |
| ✅ | Implemented | Megvalósított, tesztelt és Gitben rögzített alap vagy képesség. |
| 🔄 | Active | Egyetlen, ténylegesen futó munka. |
| ⏳ | Planned | Indokolt, de még nem megnyitott munka. |
| ◇ | Vision | Hosszú távú irány; nincs közeli implementációs ígéret. |
| ✖ | Discarded | Tudatosan elvetett elem; indokkal megmarad a tervtörténetben. |

Egy Vision elem csak akkor válik Planned elemmé, ha felelősségi határa,
függősége és biztonsági következménye elég tiszta. Egy új munkaterület nem
könyvtárnév, hanem önálló felelősség, roadmap és fejlesztési ciklus.

## Képességfa

```text
ALL-is-One
|
|-- PLATFORM 1.x                 ✅ operációs rendszerek és natív tények fordítása
|-- ENGINE 2.x                   ✅ életciklus, konfiguráció, futtatási környezet
|-- CORE 3.x                     ✅ irányítás, döntési határok, rendszerállapot
|-- SECURITY 4.x                 ✅ identitás, tárolás, integritás, munkamenetvédelem
|-- INTERACTION 5.x              ✅ CLI és helyi Web UI kommunikációs alap
|-- AI 6.x                       ✅ helyi és távoli provider-szerződések
|-- SKILLS 7.x                   ✅ első read-only és jóváhagyott Use Skill alapok
|
|-- CONTEXT 8.x                  ✅ hiteles System, Session és Workspace Context alap
|-- MEMORY 9.x                   ✅ első helyi Vocabulary-alap; teljes életciklus későbbi
|-- POLICY 10.x                  ✅ kockázati és jóváhagyási szabályalap
|-- TASKS 11.x                   ✅ helyi feladat-életciklus alap
|-- AUTOMATION 12.x              ◇ jóváhagyott és eseményvezérelt munkafolyamatok
|-- INTEGRATIONS 13.x            ✅ első szabályozott alkalmazásintegrációs alapok
|-- COMMUNICATION 14.x           ⏳ Remote Companion és háromgépes hitelesített kommunikáció
|-- TRUST 15.x                   ⏳ példány-, kiadó-, csomag- és ledger-bizalom
|-- DISTRIBUTED CAPABILITY 16.x  ⏳ kapuzott képességcsere és későbbi piactér
|-- RECOVERY 17.x                ◇ backup, helyreállítás és eszközköltözés
|-- ORCHESTRATION 18.x           ◇ több Skill, feladat és példány koordinációja
|-- EXTENSION 19.x               ◇ hiányfelismerés és ellenőrzött bővítési javaslat
`-- COGNITION 20.x               ✅ bizonyíték, szemantika, kapcsolat, inference és terv
```

A `Living Mind / Neural View` nem új igazságforrás vagy külön döntési
munkaterület. A `COGNITION 20.30` hiteles System Graphját megjelenítő,
újraépíthető Dashboard-nézetként tervezett. Adat- és prototípusiránya
`⏳ Planned`, teljes organikus 3D megjelenése későbbi vizuális fejlesztés.
Kanonikus terv: `Docs/LIVING_MIND_NEURAL_VIEW_PLAN.md`.

## Területi tartalom és érettség

### PLATFORM 1.x — ✅ Implemented alap

Operációs rendszer specifikus API-k, Discovery, monitorok és események
platformfüggetlen szerződésre fordítása. A Platform nem értelmez felhasználói
célokat, nem dönt és nem használ alkalmazásokat. A macOS és Windows read-only
adapteralap elkészült.

### ENGINE 2.x — ✅ Implemented alap

Indítás, konfiguráció, Runtime, rollback és tiszta leállítás. A későbbi
telepítő- és kiadási feladatok nem automatikusan az Engine felelősségei.

### CORE 3.x — ✅ Implemented alap

Alkotmányos rendszerirányítás, döntés-előkészítés, Self Model, AI- és
Skill-határok, valamint egyszer használható ApprovedAction kiadása. A Core
nem lesz közvetlen platformvezérlő vagy AI-modell.

`CORE 3.9 — Operation Contract Foundation` a már meglévő macOS és Windows
megmutatási/megnyitási műveletek közös szemantikai határát adja. A Skill csak
ellenőrzött célt adhat; a Capability-t, helyi impactet és megengedett
paraméteralakot a Core Catalogja rögzíti. Így később létrehozás, írás vagy
törlés csak új, külön kockázat- és policyvizsgált Contracttal kerülhet be.

`CORE 3.10 — Canonical Intent Foundation` a felhasználói szöveg, hangátirat
vagy nyelvi provider által adott szűk szándékjelöltet Core-tulajdonú,
platformfüggetlen `CanonicalIntent` alakra fordítja. Ez még nem célfeloldás,
műveleti szerződés, Policy-döntés, jóváhagyás vagy végrehajtás: a címke csak
később, Platform-tények alapján válhat ellenőrzött céllá.

`PLATFORM 1.11 — Native Fresh Authentication Execution` a macOS
`LocalAuthentication` rendszerablakát kizárólag egy még élő, Core által
kiadott, művelethez és tulajdonosi alanyhoz kötött challenge alapján indíthatja.
A Platform csak siker/nem siker eredményt kap; jelszó, Touch ID-minta,
biometrikus részlet vagy rendszer-token nem jut az ALL-is-One-hoz. A sikerből
rövid életű, átlátszatlan evidence készül, amelyet a meglévő SECURITY
4.9–4.14 lánc ellenőriz és egyszer használ fel.

### SECURITY 4.x — ✅ Implemented alap

Identity, Authorization, Security Foundation, Secure Storage, Integrity,
remote provider adatküldési védelem, Session Safety és Local Owner Identity
alap elkészült. A `SECURITY 4.8 — Local Platform Authentication Context`
helyben elkészült és a macOS személyes bindingtesztje sikeres: az explicit
ALL-is-One tulajdonos a jelenlegi macOS-fiók átlátszatlan, titkosított
Directory Services azonosítójához kötődik. Ez csak `LOW` assurance, nem
második ALL-is-One-jelszó és nem biometrikus adattárolás.

### INTERACTION 5.x — ✅ Implemented

CLI, ideiglenes helyi session, Verified Core Context, loopbackes Web UI és
determinista rendszerkérdés-útválasztás elkészült.

`INTERACTION 5.5 — Action Review Surface` elkészült és a személyes
Finder-tesztje sikeres. A
felület láthatóan bemutatja a felhasználói célt, a Core javaslatát, a szükséges
külön jóváhagyást és az eredményt; csak aktív, `LOW` assurance helyi
tulajdonosi kontextusban nyithatja meg a már meglévő macOS Use utat. Nem dönt
és nem gyárt engedélyt.

`INTERACTION 5.10 — Temporary Local Reference Context` a természetes
folytatásokat készíti elő, például „és ezt nyisd meg VS Code-ban”. Ez nem
beszélgetési memória és nem felhőbe továbbított előzmény: kizárólag egy
helyi, rövid életű, felhasználó által megnevezett keresőkifejezés. A Core
minden folytatásnál friss Platform Discoveryt végez, ezért az előző válaszban
szereplő útvonal vagy gomb soha nem válik végrehajtható jogosultsággá.

`INTERACTION 5.11 — Context Review Surface` a már létező Context review
életciklust teszi helyben, ember számára láthatóvá. A felület csak a Core
allowlistelt, összesített Workspace Context Packját mutatja: a tényeket,
eredetüket, a cél providert és modellt, valamint a lejáratot. A felhasználó
elvetheti vagy a következő egyetlen, megfelelő AI-kéréshez kapcsolhatja. Ez
nem munkaterület-megosztás, nem memória és nem végrehajtási engedély.

`INTERACTION 5.12 — Local Task Surface` a `TASKS 11.1` szándékosan nem
tartós, Core-owned feladatait jeleníti meg: a felhasználó rövid feladatcímet
és opcionális tervlépéseket adhat, látja az aktuális listát, és külön
kattintással jelöli azt aktívnak, késznek vagy töröltnek. Ez állapotkövetés,
nem feladatvégrehajtás: nem indít AI-kérést, Integrationt, fájlműveletet vagy
háttérfolyamatot.

`INTERACTION 5.13 — Natural Application Launch` a már meglévő macOS Use
alkalmazásmegnyitási út természetes, de szűk helyi felületét adja. A kérésből
csak alkalmazásnév-keresőkifejezés lesz; a Core kizárólag Platform Discovery
által felismert `.app` jelöltet fogad el. Egyértelmű találat a meglévő
Core-javaslat, owner-context, egyszer használható jóváhagyás és látható
Integration láncán nyílik meg. Több találatnál a felhasználó választ.

`INTERACTION 5.14 — Openable Application Orientation` ezt a képességet
átláthatóvá teszi: a felhasználó természetes kérdésére a Core csak olvasható,
Platform Discoveryből származó alkalmazásneveket sorol. A válasz nem tartalmaz
útvonalat, nem indít el alkalmazást és nem helyettesíti a külön explicit
nyitási kérést.

### AI 6.x — ✅ Implemented alap

Provider Contract, helyi Ollama és OpenAI adapter, explicit remote consent,
valamint Verified Core Context. A modell szolgáltató; nem a rendszer
identitása vagy igazságforrása.

### SKILLS 7.x — ✅ Implemented alap

System Orientation, Workspace Project Orientation, Platform Environment
Orientation, macOS Use Foundation és Windows Explorer/Document Use Foundation.
A Skill felhasználói célt képez le; a Platform adapter vagy az Integration
technikai végrehajtását nem veheti át.

### CONTEXT 8.x — ✅ Implemented alap

- Verified System, Session és Workspace Context;
- releváns kontextus kiválasztása és méretkorlátja;
- forrás-, érzékenység- és eredetjelölés;
- helyi vagy explicit jóváhagyott távoli context-csomag összeállítása.

Az AI 6.2 már a minimális Verified Core Context alapját megvalósította. A
`CONTEXT 8.2 — Task Context Pack Foundation` helyi alapja most korlátos,
forrás- és érzékenységjelölt feladattényeket ad. Érzékeny tény nem renderelhető
providernek, a pack pedig még nem kerül automatikusan AI-kérésbe. A CONTEXT
workstream ennek általános, több felhasználási esetre alkalmas fejlődése lesz.

`CONTEXT 8.3 — Explicit Task Context Review` a nem érzékeny packot egyetlen,
lejáró, provider- és modellkötött jóváhagyási reviewhoz köti. Ez még nem
adatküldés: a hiteles forrásválasztás, a felületi review és a Remote Provider
Securityvel való tényleges összekötés külön következő feladat.

`CONTEXT 8.4 — Verified Context Source Selection` az első hiteles forrást is
megvalósítja: a Core által futtatott Workspace Orientation eredményből csak
allowlistelt, összesített tények juthatnak a packba. A pack egy elfogyasztott
review után az egyetlen AI-kéréshez csatolható; távoli úton a meglévő explicit
Remote Provider Security consent továbbra is kötelező.

`CONTEXT 8.5 — Context Transfer Outcome Transparency` kimondja és technikailag
védi a review életciklusát: ha a távoli küldéshez nincs explicit consent, a
pack nem fogy el. Tényleges felhasználáskor a Human View és a diagnosztika is
elkülönítve jelzi az egyszeri átadást. Ez nem szolgáltatói memóriaállítás és
nem tartós adatnapló.

`CONTEXT 8.6 — Verified Platform Context for AI Intent Translation` a szűk
AI-szándékfordításhoz legfeljebb 30, Platform Discovery által felismert
alkalmazásnevet enged át. Nincs útvonal, fájltartalom, választás vagy
ApprovedAction az AI-nál. A modell csak strukturált névjavaslatot adhat; a
Core a jelöltet újra a helyi Platform-katalógusban ellenőrzi, majd a meglévő
Core-javaslat és jóváhagyási láncot használja.

### MEMORY 9.x — ✅ Implemented első alap; további életciklus Planned/Vision

- rövid és hosszú távú memória;
- helyi, kanonikus igazságforrás;
- visszakeresés, felülvizsgálat és elfelejtés;
- felhasználói kontroll, megőrzés és adat-életciklus.

A Core 3.3 és Security 4.3 már az adatmodell, illetve a védett tárolás alapját
adja. Ez a terület a tényleges memória-viselkedést kezeli majd.

`MEMORY 9.1 — Local User Vocabulary Foundation` ennek szűk, helyi első lépése:
explicit tanításból nyelvfüggetlen aliasz kapcsolódhat egy Platform Discovery
által ellenőrzött alkalmazásnévhez. A bejegyzés titkosított, tulajdonoshoz
kötött helyi tárolóban marad meg, amíg a felhasználó kifejezetten el nem
felejti; nem automatikus tanulás és nem provider-memória.

### POLICY 10.x — ✅ Implemented alap

- `POLICY 10.1 — Approved Action Policy Foundation` helyi ellenőrzésre kész:
  a Core az Operation Contract fajta alapján low (`reveal`, `open`), medium
  (`create`, `modify`) vagy high (`delete`) követelményt rendel a művelethez.
  Ez nem jelent új író vagy törlő végrehajtást.
- `POLICY 10.6 — Recoverable File Removal Foundation` szerint a hétköznapi
  törlés alapértelmezésben visszaállítható Kukába helyezés. A végleges törlés
  külön, manuálisan választható, nem javasolt high-risk mód; a Policy-modell
  önmagában nem regisztrál vagy hajt végre fájlműveletet.

`SKILLS 7.5` és `INTEGRATIONS 13.8` a macOS első visszaállítható
fájeleltávolítási útja. A Core a `macos.files.trash` és
`macos.files.restore_from_trash` műveleteket medium Policy alá rendezi; az
Integration csak egyszer használható ApprovedAction után, rögzített Finder-
szkripttel dolgozhat. Végleges törlés továbbra sincs regisztrálva.

`SKILLS 7.6` és `INTEGRATIONS 13.9` a macOS első író alapja: üres fájl és
mappa atomikus, felülírásmentes létrehozása a felhasználó saját home fáján
belül. A két külön Contract medium Policyt és egyszer használható
ApprovedActiont követel; tartalomírást, szülőmappa-lánc létrehozását vagy
symlinkes határátlépést nem enged.

`SKILLS 7.7` és `INTEGRATIONS 13.10` felülírásmentes macOS mozgatást és
átnevezést ad a saját home fáján belül. A forrás és cél pontosan kötött, a
home gyökere és az önmagába mozgatott mappa tiltott, a natív no-clobber
végrehajtást pedig eredmény-ellenőrzés követi.

`CORE 3.18`, `SKILLS 7.8` és `INTEGRATIONS 13.11` új szövegfájlt tud
létrehozni úgy, hogy a szöveg nem kerül döntési vagy execution auditba. A
Core rövid életű, egyszer használható, owner- és célkötött helyi payloadot
tart; az ApprovedAction csak ID-, SHA-256- és méretbizonyítékot hordoz. Az
Integration atomikusan, felülírás nélkül ír, majd a payload nem használható
újra.

`SKILLS 7.9` és `INTEGRATIONS 13.12` a meglévő UTF-8 szövegfájl első
helyreállítható módosítási útja. A Core az eredeti verzió hash- és
méretbizonyítékát, valamint az új tartalom rövid életű, egyszer használható
payload-hivatkozását engedélyezi. A natív Integration csak változatlan,
home-fán belüli reguláris fájlt cserél, előtte elkülönített recovery-másolatot
készít; symlinket, tartalmi naplózást és ellenőrizetlen felülírást nem enged.

`SKILLS 7.10` és `INTEGRATIONS 13.13` ellenőrzött, felülírásmentes
fájlmásolást ad. A forrás reguláris fájl aktuális hash- és méretbizonyítéka a
Core-javaslat része, ezért a később megváltozott forrás nem másolható a régi
engedéllyel. A cél kizárólag a home-fán belüli, még nem létező útvonal lehet;
symlink, mappamásolás és célfelülírás nincs.
- Protected Mode következményei;
- adatküldési és érzékenységi policy;
- helyzetfüggő, platformnatív erős hitelesítési követelmények.

A Core jelenlegi PolicyEvaluatora alap, nem teljes önálló Policy rendszer.

### TASKS 11.x — ✅ Implemented alap

Feladatmodell, tervezés, állapotkövetés, időzítés, megszakítás, folytatás és
eredménykezelés. Nem azonos a jelenlegi rövid AI-interakcióval.

`TASKS 11.1 — Persistent Task Foundation` explicit célokat kezel rövid
tervlépésekkel `planned → active → completed/cancelled` állapotban. Ha a
Core titkosított helyi Storage-a és a konfigurált tulajdonos elérhető, a
feladat `task.v1` privát StateRecordként Core-újraindítás után visszaáll.
Ez továbbra sem indít AI-t, Integrationt, időzítést vagy háttérfolyamatot;
a feladatok explicit törlése és minden automatizálás későbbi, külön Policy-
és Operation Contract-alapú munka.

`TASKS 11.2 — Explicit Task Closure Foundation` a Core szintjén külön választja
az állapotjelölést a végleges törléstől. A Core explicit hívásra eltávolítja a
feladat rekordját a titkosított Storage-ból is. A Local Web UI külön
megerősítéses felülete külön Interaction-változatban kapcsolódik rá. Ez nem
külső fájltörlés, nem Integration és nem automatizálás.

`TASKS 11.3 — Explicit Task Pause and Resume` a helyi, explicit feladatot
átmenetileg `paused` állapotba teheti, majd csak külön felhasználói folytatással
állíthatja újra aktívra. A szüneteltetés nem azonos a rendszer vagy az
operációs rendszer zárolásával, és nem indít háttérműveletet.

`TASKS 11.4 — Explicit Outcome Capture` aktív feladatnál rövid, felhasználó
által írt helyi eredményt rögzít, majd `completed` állapotba zárja. Nem
automatikusan állapít meg sikert, nem olvas külső adatot és nem kér AI-t.

A Local Web UI a továbbiakban fejlesztői referenciaadapter: nem erre épül a
termékfelület. A saját Dashboard lesz az elsődleges helyi kezelő, a távoli
mobilos használat pedig csak a későbbi hitelesített Communication + VPN
rétegen keresztül nyílhat meg.

### AUTOMATION 12.x — ◇ Vision

Jóváhagyott, ismétlődő és eseményvezérelt munkafolyamatok. Minden művelet a
Policy, Core és megfelelő végrehajtási határok mögött marad.

### INTEGRATIONS 13.x — ✅ Implemented első alapok

VS Code, Git, Finder/Explorer, dokumentumkezelők, naptár, levelezés, HomeKit
és alkalmazás-specifikus technikai kapcsolatok. Az Integration nem Policy és
nem Skill: a Core által kiadott, szűk engedélyből végzi a technikai műveletet.

`INTEGRATIONS 13.1 — Integration Catalog Foundation` a meglévő macOS- és
Windows-Use Integrationöket először egy Core-owned, csak olvasható katalógusba
rendezi. A katalógus a platformot és a hozzá tartozó, már regisztrált
Operation Contract azonosítókat mutatja; nem tölt be plug-int, nem indít
alkalmazást és nem helyettesíti a Policy + Approval + Integration láncot.

`INTEGRATIONS 13.3 — Approved Shortcut Execution Foundation` egyetlen,
pontosan helyben listázott macOS Shortcut futtatását készíti elő. Mivel egy
Shortcut tetszőleges külső vagy helyi következményt hordozhat, az `automate`
művelet high Policy: aktív helyi session, owner/HIGH assurance, megbízható
eszköz és egyszer használható explicit Core-jóváhagyás nélkül nem indul el.

`INTERACTION 5.15 — Shortcut Action Review Surface` ezt a high-policy utat
külön Local Web UI-felületen teszi láthatóvá. A kezelőfelület nem kerülheti meg
a Core döntését: az első gomb csak javaslatot, a második csak egyszeri
jóváhagyás utáni futtatást kérhet.

`INTEGRATIONS 13.6-B — macOS One-Shot Transcription Foundation` egy rövid,
explicit hangüzenet natív átiratát készíti elő. A művelet medium Policy és
egyszer használható Core-jóváhagyás mögött marad; hangfájlt nem készít, az
átirat nem része az execution auditnak és nem válik tartós memóriává. A
Dashboard majd csak a látható push-to-talk és a szerkeszthető üzenetmező
kapcsolatát adja hozzá.

`INTEGRATIONS 13.23–13.25 — macOS Calendar Lifecycle` a naptárhasználatot
három szűk műveletre bontja: korlátozott időablakos olvasás, külön jóváhagyott
létrehozás, valamint olvasott azonosítóhoz és verzióhoz kötött módosítás vagy
törlés. A személyes eseménytartalom átmeneti payload marad. A törlés high-risk,
friss platformhitelesítés nélkül nem végrehajtható. A technikai szerződés és
adapter elkészült; a felhasználói érettség csak a `UT-017` Dashboard-próba
személyes elfogadása után emelhető.

`PLATFORM 1.21 — macOS Screen Observation Readiness` kizárólag azt jelenti,
hogy a CoreGraphics képernyő-megfigyelési keretrendszer elérhető-e és a folyamat
kapott-e már Screen Recording jogosultságot. A lekérdezés nem indít consent
promptot és nem olvas képernyőtartalmat. A korábbi Accessibility readiness
mellett ez az M5 második, önálló platform-előfeltétele; egyik tény sem jelent
végrehajtási vagy megfigyelési jogosultságot.

`PLATFORM 1.20`, `INTEGRATIONS 13.26–13.29` és `SKILLS 7.11` tervezett
Connected Device csomagja ugyanarra a közös láncra rendezi az Apple
rendszerkapcsolatot, az LG webOS TV-t és a helyi IP kamerákat. Siri itt nem
belső agent vagy authority, hanem `Apple Assistant Bridge`: App Intents és
Shortcuts segítségével belépési pont lehet az ALL-is-One Core felé. Az első
valódi belső agent továbbra is a későbbi, alacsony kockázatú `System
Assistant`. A TV- és kamerafunkciók eszközpéldányonként felfedezett
capabilityk; gyártónév alapján nem feltételezhetők. Kanonikus terv:
`Docs/CONNECTED_DEVICE_AND_APPLE_BRIDGE_PLAN.md`.

### COMMUNICATION 14.x — ⏳ Planned

Hitelesített gépek közötti kommunikáció, Remote Access, üzenet- és
eseménycsatornák, valamint kérés-válasz-eredmény szerződések. A loopbackes
Web UI nem Remote Access implementáció.

`COMMUNICATION 14.0` az első kapuzott Remote Companion pálya. A kész Element
alkalmazást és saját Matrix homeservert használja, ezért a Linux-gép stabil
resident server elfogadása után read-only állapot és titkosított beszélgetés
már a teljes példányhálózattal párhuzamosan tesztelhető. A chatüzenet nem
engedély; low-risk távoli intent is csak eszközazonosság, visszavonás,
replay-védelem és a célgép Core–Policy döntése után nyílik meg. High-risk
művelet nincs az első read-only pilotban; később a párosított, hitelesített és
jogosult eszköz konkrét Core-kihívásra adott válasza a tulajdonos manuálisan
választott biztonsági profilja szerint elfogadható. Részletes terv:
`Docs/REMOTE_COMPANION_MATRIX_ELEMENT_PLAN.md`.

`COMMUNICATION 14.1` ettől külön a Mac–Windows–Linux ALL-is-One példányok
kölcsönösen hitelesített helyi kapcsolatát valósítja meg. A Remote Companion
nem helyettesíti a későbbi gép–gép, Trust vagy Distribution protokollt.

### TRUST 15.x — ◇ Vision

Publisher Trust, példányazonosság, kriptográfiai ellenőrzés, aláírt állapotok
és változtatási javaslatok, majd Trust Network. A rendszer kiadásokat és
bizonyítékokat értékel, nem embereket minősít.

### DISTRIBUTED CAPABILITY 16.x — ⏳ Planned (belépési kapuval zárolva)

**Állapotpontosítás:** `⏳ Planned — belépési kapuval zárolva`. Implementáció
csak a macOS–Windows–Linux helyi hálózat kölcsönösen hitelesített,
titkosított és személyesen elfogadott működése után indulhat.

Tervezett tartalom: aláírt manifest, tartalomcímzett csomag, engedélyezett
részletlekérés, példány–példány letöltés, karantén, rollback, publisher trust,
frissítési és capability felület, későbbi marketplace, platform-specializált
kiadások és külön Alapokmány-derivatíva nyilvántartás. A Trust Ledger, P2P
átvitel, publikus lánchorgonyzás és fizetés külön réteg; saját token nem
előfeltétel.

Kanonikus terv:
`Docs/DISTRIBUTED_CAPABILITY_EXCHANGE_PLAN.md`.

Hash-címezett, aláírt és kompatibilitással leírt képességcsomagok felfedezése:
Skillek, Platform adapterek, AI provider adapterek, dokumentáció, tesztcsomag
és fordítás. Nem központi frissítőrendszer, hanem ellenőrizhető képesség-
katalógus és decentralizált frissítésfelfedezés.

Ez a Trusttól külön terület: a Trust azt igazolja, hogy mi hiteles; a
Distributed Capability terület azt kezeli, hogy milyen ellenőrzött képesség
érhető el és milyen feltételekkel használható.

### RECOVERY 17.x — ◇ Vision

Backup, helyreállítás, eszközköltözés, sérült vagy hiányos állapot kezelése.
A cél a digitális identitás folytonossága, nem puszta fájlvisszamásolás.

### ORCHESTRATION 18.x — ◇ Vision

Több Skill, feladat, agent és később több ALL-is-One példány
együttműködésének koordinációja, felelősség- és eredményösszesítése.

### EXTENSION 19.x — ◇ Vision

Hiányzó képesség felismerése, új adapter vagy Skill fejlesztési javaslata,
majd felhasználói jóváhagyással végzett, tesztelt és integritással ellenőrzött
bővítés. Nincs automatikus önmódosítás.

### COGNITION 20.x — ✅ 20.0–20.30 alap; ◇ 20.9-B Vision

Az ALL-is-One saját, Core köré épülő kognitív rétege. Nem saját LLM és nem
helyettesíti a Core döntési, Security vagy Policy határait. Ellenőrzött
tényekből, memóriából, tudásból, kapcsolatokból, mintákból és tapasztalatból
készít forrásjelölt következtetést és természetes válaszjavaslatot.

```text
20.0 Cognition Boundary & Evidence Contract
20.1 Perception and Semantic State Model
20.2 Relationship and Pattern Model
20.3 Local Inference Engine
20.4 Planning Support
20.5 Response Composition Engine
20.6 Reflection Engine
20.7 Learning Proposal and Canonicalization
20.8 Provider Escalation Policy
20.9-A Human / AI / System Origin Model
20.9-B Local Model Adaptation
20.10 Cognition Orchestrator
20.11 Escalation Gateway
20.12 Provider Result Ingestion
20.13 Controlled Hybrid Round Trip
20.14 Response Evidence Manifest
20.15 Local Answer Sufficiency Policy
20.16 Clarification Request Contract
20.17 Provider Suggestion Comparison
20.18 Cognition Audit Event Contract
20.19 Core Cognition Runtime Boundary
20.20 Verified Canonical Learning Intake
20.21 Canonical Source Selection
20.22 Local Knowledge Response
20.23 Contradiction Resolution Proposal
20.24 Local Response Confidence Gate
20.25 Knowledge Query Contract
20.26 Local Answer Decision Pipeline
20.27 Answer Provenance View
20.28 Self Query Contract
20.29 Capability Development Explanation
20.30 Capability and Knowledge Graph Contract
20.31 Living Mind System Graph Projection (Planned)
20.32 Foundation Knowledge Object & Epistemic State (Planned)
20.33 Knowledge Ingestion / Review / Canonical Intake (Planned)
20.34 Controlled Teacher / Validator Mode (Planned)
20.35 Functional Cognitive Coordination View (Planned)
```

A helyi válasz csak akkor készülhet el provider nélkül, ha a szükséges tények,
források és bizonyossági küszöb rendelkezésre állnak. Elégtelen bizonyosságnál
a rendszer cserélhető helyi vagy távoli AI-providert kérhet segítségül. A
provider eredménye nem válik automatikusan kanonikus ténnyé, és a tanulás nem
jelent önmódosítást: megfigyelésből visszavonható, forrásjelölt tanulási
javaslat, majd a szabályok szerinti kanonizálás következhet.

`COGNITION 20.0 — Cognition Boundary & Evidence Contract` helyi alapja
elkészült. A Core meglévő State, Memory, Knowledge és Task Context objektumait
egységes, forrás- és bizonyosságjelölt bizonyítékhivatkozássá alakítja. A
payload nem kerül a diagnosztikába. A forrásállítás, következtetés,
provider-javaslat és tanulási javaslat külön típust és kötelező truth-statuszt
kap; a réteg nem ír memóriát, nem kanonizál, nem hív providert, nem ad
ApprovedActiont és nem hajt végre műveletet.

`COGNITION 20.1 — Perception and Semantic State Model` a címkézett állítások
skalár payloadját explicit alanyhoz és predikátumhoz rendezi. Az azonos
predikátumhoz tartozó eltérő, aktuális forrásértékeket `conflicted` állapotban
hagyja; lejárt bizonyítékból, inference-ből, providereredményből vagy tanulási
javaslatból nem ad vissza sourced értéket. A diagnosztika csak a predikátumot,
státuszt és darabszámot mutatja, az értékeket nem.

`COGNITION 20.2 — Relationship and Pattern Model` csak explicit módon átadott,
irányított alany–reláció–cél kapcsolatot vesz fel, és megőrzi az eredeti 20.0
állítás, truth-status és bizonyítékazonosítók kapcsolatát. Providereredmény és
lejárt kapcsolat nem kérhető le sourced kapcsolatként. Ismétlődési
mintajavaslat csak ugyanazon él legalább két külön sourced bizonyítékából
készülhet; nem jósol jövőbeli eseményt, nem ír memóriát és nem kanonizál.

`COGNITION 20.3 — Local Inference Engine` csak névvel és pontos verzióval
regisztrált deklaratív szabályt futtat. Az első szerződés kizárólag típusszigorú
egyenlőségi feltételt enged. Hiányzó, konfliktusos, lejárt, történeti, derived,
untrusted vagy proposed inputnál nem készül eredmény. A sikeres kimenet
kötelezően `derived`, bizonyossága nem haladhatja meg sem a szabálykorlátot,
sem a felhasznált bizonyítékokét, és nincs végrehajtási vagy kanonizálási joga.

`COGNITION 20.4 — Planning Support` explicit célból, sorrendezett, de nem
végrehajtható lépéseket készít. Minden lépéshez legalább egy szimbolikus
Capability-, Policy-, Approval-, Context- vagy User Choice kapu szükséges. A
függőség csak korábbi lépésre mutathat. A terv megőrzi a támogató állítás- és
evidence-azonosítókat, de nem Task, nem ApprovedAction, és nincs benne
strukturált parancs, útvonal, credential vagy végrehajtható callback.

`COGNITION 20.5 — Response Composition Engine` címkézett állításokból
nyelvfüggetlen fact, inference, uncertainty és suggestion szegmenseket készít,
majd explicit Language Profile alapján helyi szöveget állít össze. A `hu-HU`
az alapértelmezett, az első fallback `en-US`. A réteg nem hív providert, nem
ír memóriát, nem kanonizál és nem kezdeményez műveletet.

`COGNITION 20.6 — Reflection Engine` a válasz szegmenseinek állítás-,
evidence-, címke- és confidence-kapcsolatát ellenőrzi. Eltérésnél kizárólag
felülvizsgálatot kér; nem írja át a választ és nem tanul automatikusan.

`COGNITION 20.7 — Learning Proposal and Canonicalization` verified Reflection
és sourced/derived bizonyíték alapján visszavonható tanulási javaslatot ad.
Az explicit elfogadás sem ír rekordot; csak külön kanonizálási folyamatra teszi
jogosulttá a javaslatot.

`COGNITION 20.8 — Provider Escalation Policy` adatbesorolás, helyi/távoli
útvonal és felhasználói hozzájárulás alapján engedélyezi, tiltja vagy consent
kapura irányítja a providersegítséget. A policy maga nem hív modellt.

`COGNITION 20.9-A — Human / AI / System Origin Model` megőrzi, hogy egy
állítás, minta vagy tanulási javaslat embertől, pontos provider/modell-
verziótól vagy verziózott rendszerkomponenstől származik. Az AI-minta
tanulási javaslat lehet, de független emberi vagy rendszerellenőrzés nélkül
nem fogadható el kanonizálásra.

`COGNITION 20.10 — Cognition Orchestrator` a címkézett helyi állításokat
Response Composition és Reflection útvonalon vezeti végig. A `20.11 —
Escalation Gateway` csak elégtelen helyi eredménynél készít policy-alapú AI
handoff döntést; providert egyik réteg sem hív közvetlenül.

`COGNITION 20.12 — Provider Result Ingestion` az engedélyezett handoffból
visszatérő AI-választ kötelező provider/modell/verzió eredettel, untrusted
javaslatként vezeti vissza a Response–Reflection láncba.

`COGNITION 20.13 — Controlled Hybrid Round Trip` local-first sorrendben
összeköti az Orchestratort, az eszkalációs policy-t, az AI Interactiont és a
providereredmény visszavételét. Helyi válasznál nincs providerhívás;
providerhibánál látható retry-állapot keletkezik.

`COGNITION 20.14–20.18` hozzáadja a válasz bizonyítékmanifestjét, az explicit
helyi elégségességi küszöböt, a korlátos visszakérdezést, a több AI-javaslat
eredetmegőrző, győztes nélküli összevetését és a payloadmentes audit-eseményt.

`COGNITION 20.19 — Core Cognition Runtime Boundary` a teljes local-first
hibrid láncot a Core életciklusába köti. A szolgáltatás állapota explicit
`created`, `ready`, `degraded` vagy `stopped`; a Core egyetlen nyilvános
belépési ponton fogad Cognition-kérést, és nem függ Dashboardtól vagy más
Presentation-felülettől.

`MEMORY 9.2 — Approved Learning Canonical Write` a `20.7` által előkészített,
elfogadott tanulási review-t külön, egyszer használható írási kapun vezeti át.
Csak jogosult helyi reviewer, megfelelő proposal-kapcsolat és lezárt
független ellenőrzési igény mellett születhet privát Memory vagy Knowledge
rekord. Ha Storage van konfigurálva, a tartós mentés megelőzi a RecordStore
frissítését; automatikus tanulás továbbra sincs.

`COGNITION 20.20 — Verified Canonical Learning Intake` bezárja az első
ellenőrzött tanulási hurkot. A Core csak a felhasználó által explicit megadott,
hozzáférhető `approved_learning.v1` Memory vagy Knowledge rekordot olvassa
vissza sourced Cognition-állítássá. A rekord eredete, bizonyossága és alanya
megmarad; más rekord, teljes memóriabejárás, automatikus tanulás és providernek
történő automatikus átadás nincs.

`COGNITION 20.21–20.24` az explicit kanonikus forrásból helyi válaszig
vezető lánc. A requester rekordazonosítókat és opcionális predikátumlistát
választ; a Core konfliktusmentes forrásból provider nélküli, Reflection-
ellenőrzött választ készíthet. Ellentmondásnál csak felhasználói döntési
javaslat születik. A confidence gate állítható küszöbbel helyi választ,
clarificationt vagy providersegítségre jogosult állapotot jelez, de maga nem
hív providert.

`MEMORY 9.3 — Canonical Record Lifecycle Review` megtekinthető, explicit
javítási, visszavonási, törlési és lejárat-módosítási javaslatot ad a
rekord tulajdonosának. A foundation nem módosítja a rekordot; a tényleges,
tranzakcióbiztos Storage-végrehajtás külön jóváhagyott sprint marad.

`MEMORY 9.4 — Transactional Lifecycle Execution` a tulajdonos által külön
jóváhagyott javaslatot egyszer hajtja végre. A Storage és RecordStore
verziócsere közben együtt mozog; hiba esetén az eredeti rekord visszaáll.
A visszavonás nem törli a történetet, hanem Cognition által már nem
olvasható tombstone-t hagy. A törlés ettől külön, valódi eltávolítás.

`INTERACTION 5.30` a kanonikus rekord helyi review-nézete. A `COGNITION
20.25–20.27` strukturált, owner-scoped tudáskérdést vezet végig a helyi
döntési pipeline-on, majd payloadmentes eredetnézetet ad. Hiányzó tudásnál
csak providersegítségre jogosult állapot keletkezik; automatikus providerhívás
nincs.

`CORE 3.15–3.17` a technikai Self Modelt sourced Cognition-bemenetté,
explicit hiánylistává és feltételes képességtérképpé bővíti. A
`COGNITION 20.28–20.29` ebből strukturált önkérdést és provider nélküli,
lokalizált fejlődési magyarázatot ad. A rendszer mindig elkülöníti a
jelenlegi, fejlesztéssel potenciálisan elérhető és csak Vision szintű
képességet; egyik állapot sem jelent automatikus fejlesztést vagy jogkört.

`INTERACTION 5.29 — Multilingual Display Localization Foundation` a belső,
platformfüggetlen állapotkódok elé közös locale-alapú megjelenítési réteget
tesz. A Core-szerződések kompatibilitása nem változik, miközben a Cognition-,
Task- és Dashboard-felületek fordított állapot-, teendő- és területcímkét
kapnak. A magyar az alapértelmezett nyelvi csomag, az angol az első fallback;
a későbbi nyelvek ugyanebbe a katalógusba illeszkednek. A további felületeknek
ezt a szolgáltatást kell használniuk, nem saját fordításokat.

`INTERACTION 5.31 — Unified Self-Interface Control` első foundationje az
ALL-is-One saját kezelőfelületét ugyanazon, csatornafüggetlen szerződésen teszi
irányíthatóvá írásból, diktálásból, folyamatos beszédből, Widgetből,
Dashboardból. Az első hatókör csak Core-validált Presentation-utasítás:
ismert felület vagy funkcióablak megnyitása, bezárása, minimalizálása és
visszaállítása, valamint kommunikációs mód váltása. Az elrendezés
alaphelyzetbe állítása külön megerősítést igényel. A szerződés nem fogad
koordinátát, méretet, selectort, pathot vagy parancsot; nem hajt végre vizuális
változást, és nem örököl rendszer-, fájl-, alkalmazás- vagy végrehajtási
jogosultságot. A hitelesített mobil/VPN csatorna, az akadálymentesítési
beállítások és a Dashboard-oldali utasításalkalmazás külön későbbi lépés.

`INTERACTION 5.32 — Self-Interface Control Outcome Contract` az ellenőrzött
felületi utasításhoz egyedi azonosítót köt, majd csak ugyanahhoz az intenthez
és célhoz fogad `applied`, `rejected`, `failed` vagy
`confirmation_required` Presentation-eredményt. Megerősítetlen utasítás nem
jelölhető alkalmazottnak; a hiba és elutasítás indoka kötelező. Az outcome
payloadmentes és nem rendszer-végrehajtási bizonyíték.

## Következő közeli fejlődési lánc

```text
DASHBOARD Gateway Integration — meglévő Core-szerződések bekötése
        ↓
INTERACTION 5.31 — Core-validált sajátfelület-utasítás ✅
        ↓
INTERACTION 5.32 — korrelált Presentation-outcome ✅
        ↓
INTERACTION 5.33 — tokenvédett outcome Gateway ✅
        ↓
INTERACTION 5.34 — Dashboard Control Application ✅
        ↓
INTERACTION 5.35 — Self-Interface Confirmation Consumption ✅
        ↓
INTERACTION 5.36 — Self-Interface Rejection Completion ✅
        ↓
INTERACTION 5.37 — Self-Interface Confirmation Lifecycle ✅
        ↓
PLATFORM 1.11 — Native Fresh Authentication Execution ✅
        ↓
Native Fresh Authentication személyes validáció
        ↓
Voice személyes validáció és Dashboard-integráció
```

Az `INTERACTION 5.38` a Dashboard-integráció A.7 alapját és felületi bekötését elkészítette:
egy tokenvédett review-út egyetlen natív macOS átírást szerkeszthető,
`sent: false` diktálási piszkozattá alakít. Az átirat nem kerül Core-auditba,
Memoryba vagy automatikus üzenetküldésbe. A Dashboard és a widget külön
előkészítési és indítási lépést jelenít meg, majd az eredményt a szerkeszthető
üzenetmezőbe helyezi. A személyes macOS-próba még acceptance-kapu.

Az `INTERACTION 5.39` az A.8 folyamatos hangmunkamenetének vezérlési alapját
is beköti: a Dashboard és a widget ugyanazt az időkorlátos Core-munkamenetet
készíti elő, aktiválja, szünetelteti, folytatja és állítja le. Ez még nem
hangrögzítés vagy beszélőazonosítás; ezek külön, későbbi platformintegrációk.

Az `INTERACTION 5.40` ehhez platformfüggetlen capture portot ad. A port csak
aktív munkamenetben szolgáltathat egyszer olvasható, átmeneti átirati
szegmenseket; szüneteltetés és leállítás alatt nem dolgozhat. A natív macOS
megvalósítás az ezt követő `PLATFORM 1.12 / INTERACTION 5.41` feladata.

A `PLATFORM 1.12 / INTERACTION 5.41` macOS-en ezt a portot natív
Speech/AVFoundation felismerővel, a válaszoldalt pedig a rendszer `say`
hangjával kapcsolja össze. A Dashboard és a widget közül csak az aktuálisan
látható kommunikációs felület fogyasztja a szegmenseket. Felolvasás közben a
capture szünetel, ezzel megelőzve, hogy a rendszer saját válaszát új
utasításként hallja vissza.

Az `INTERACTION 5.49 — Live Operational Snapshot` megszünteti a Dashboard
szimulált monitorértékeit. A három desktop platformadapter ugyanazt a friss,
csak olvasható és tartalommentes szerződést adja a Core-nak CPU-, memória-,
tárhely-, aktív hálózati interfész-, akkumulátor-, hőmérséklet- és
folyamatszám-összesítésekkel. Folyamatnév, hálózati cím, mount útvonal és
historikus adatsor nem kerül a snapshotba. A hiányzó platformmérés látható
`unknown`, nem becsült vagy PREVIEW érték.

Az `INTERACTION 5.50 — Operational Capability Readiness` a „mire vagy képes
most?” kérdéshez Core-owned, payloadmentes igazságforrást ad. A pillanatnyi
platformképesség, adapter, Skill- és műveleti függőség, OS-engedély,
Core-jóváhagyás, fejlesztési readiness és személyes evidence külön mező.
Az `integrated` állapot ezért önmagában nem válhat „most használható”
állítássá. A tokenvédett Dashboard csak megjelenít; nem aktivál vagy hajt
végre képességet. A személyes próba `UT-015` alatt vár a kész Dashboardra.

A vizuális világ párhuzamos, külön gyártási folyamatban készül. A központi
sprintfában a Dashboard kizárólag a Core-kezelés, a Gateway, a Scene Model és
az Interaction Contract funkcionális bekötése miatt szerepel. A vizuális
master, modellek, animációk és témák a Visual-fejlesztés felelősségei.

## Képességérettségi dimenzió

A munkaterületi fa mellett minden konkrét képesség L0–L6 érettségi szintet
kaphat: Discovery, Orientation, Read, Approved Action, Workflow, Local
Cognition és Distributed Cognition. A részletes, kanonikus definíció a
`CAPABILITY_LEVELS.md` fájlban található. Ez nem helyettesíti a sprintet és
nem ad önmagában végrehajtási jogot.

A `SKILLS 7.4-A` Windows Explorer & Document Use Foundation, valamint a
`SKILLS 7.4-B` Discovery-igazolt Windows alkalmazásmegnyitás elkészült és
átvett. Az élő Windows alkalmazásindítás külön, explicit felhasználói
kérésre történik; a két batch nem nyit általános shell-, PowerShell- vagy
parancsvégrehajtási utat.

## Elvetett elemek

Jelenleg nincs tudatosan elvetett fő képességterület.

Egy jövőbeli elvetésnél az elem itt marad a következő formában:

```text
✖ Discarded — <azonosító és név>
Dátum: <YYYY-MM-DD>
Indok: <miért nem illeszkedik vagy mi váltotta fel>
```
