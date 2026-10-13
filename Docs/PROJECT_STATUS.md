# ALL-is-One Project Status

## 2026-10-13 — munkafa és új Developer Alpha

A korábbi Developer Alpha működési/sprintstruktúráját az
[aktuális Alíz-munkafa](ALIZ_WORK_TREE.md) és az
[új mérföldkőindex](WORKSTREAM_AND_SPRINT_INDEX.md) váltja fel.
A felhasználó pontosítása szerint az [új Alpha célja](ALIZ_DEVELOPER_ALPHA_BASELINE.md)
a determinisztikus szabályokkal és Guard Doggal kontrollált kommunikáció,
majd Hermes/OpenClaw-delegáció a Macen. Ez tervezett cél, nem elfogadott működés.

A forrásegyesítés megtörtént a `75e51be0` commitban. A mostani folytatás
kizárólag dokumentációrendezés: nincs új alkalmazáskód, hibajavítás vagy
tesztfutás. A korábbi 313 passed / 3 failed eredmény változatlanul érvényes
a megjelölt szűk offline körre. A saját háló opcionális későbbi ág;
a kommunikáció elfogadása előfeltétele a delegáció aktiválásának.


## 2026-10-13 — a Mac Alíz-állapota az egységesítés alapja

A felhasználó a meglévő Mac-tartalom és a GitHub egyesítését kérte, további
fejlesztés nélkül. Kiinduló GitHub main: `bcf2a818`; Mac-ág:
`codex/aliz-domain-scaffold`, helyi alapcommit `862f5cdf` és a 2026-10-08-i
munkacsomag. A főág nem tartalmazott eltérő új commitot. Az átvitel előtt
255 új és 8 módosított fájl volt a mainhez képest, törlés nélkül.

- Alíz saját domainjei és Core-kapcsolatai, kommunikációs híd, Guard Dog,
  strukturált MeaningDiff és kontrollált fallback: implementált keret.
- 67 Core-metódus 7 felelősségi modulban; az authority a Core-ban marad.
- Célzott Mac-ellenőrzés: **313 passed, 3 failed**; OS-szintű hálózattiltás,
  éles AI API nélkül. A három hibát nem javítjuk az egyesítési körben.
- A forrásintegritási manifest a Mac 488 kezelt fájljához igazítva. Ez
  tartalmi baseline, nem tesztelfogadás, aláírás vagy Guard Dog trust-anchor csere.
- Nincs új tudásimport, neurális aktiválás, Hermes/OpenClaw, Dashboard-átépítés
  vagy másik gépre történő telepítés. A régi platformágakat külön kezeljük.
- Következő fejlesztési kapu: a rögzített hibák külön javítási köre és a
  látható offline/integrációs ellenőrzés; a saját háló egyeztetése későbbi.

Részletek: [implementáció](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md),
[ellenőrzési eredmény](ALIZ_INTEGRATION_VALIDATION_2026-10-13.json),
[halasztott tesztek és hibák](ALIZ_DEFERRED_TESTS_2026-10-08.md).
A lenti korábbi számsorok és következő-lépés kijelölések dátumhoz kötött előzmények.

## 2026-10-05 — Alíz kiegészített modulváza

A `codex/aliz-domain-scaffold` ág a meglévő repóban készíti elő az új irányt.
Core által vezérelt Language/Cognition/Knowledge/Memory/Learning életciklus,
passzív kommunikációs burkolók, letiltott saját Neural és külső runtime készült.
Az OpenAI út és a Core/Policy/Alkotmány jogosultsági határa megmaradt.

Átadás és korlátok: [ALIZ_DOMAIN_SCAFFOLD.md](ALIZ_DOMAIN_SCAFFOLD.md).
Teljes tesztfutás a Macen: 1023 sikeres, 14 hibás, 12 kihagyott;
a 14 Linux/Windows hiba a módosítás előtti kódon is reprodukált.
Éles felhős/hangos próba nem történt. A saját háló aktiválása és tanítása,
valamint Hermes/OpenClaw bekötése nem indult el.
A következő lépés a saját háló feltételeinek felhasználói egyeztetése.

> **Történeti Developer Alpha-hivatkozások:**
> `Docs/DEVELOPER_ALPHA_PROGRESS_TREE.md` és
> `Docs/DEVELOPER_ALPHA_FULL_SYSTEM_AND_COGNITION_MAP.md`.
> Az aktuális állapotot az [Alíz-munkafa](ALIZ_WORK_TREE.md) követi.

## 2026-08-12 — Windows/Linux paritási állapot szinkronizálva

- Windows W1–W4 technikailag elfogadott és a közös `main` része; következő
  kapu W5 Recycle Bin/restore. A W4 személyes Windows-próbája külön evidence.
- Linux L0–L4-A elfogadott és a közös `main` része; következő kapu L4-B
  ablak/vágólap/értesítés.
- Összevont hordozható W4/L4-A ellenőrzés: `59 passed, 6 skipped`.
- A jelenlegi Macet 100%-os referenciának véve a mérnöki képességparitás
  Windowsnál 65–70%, Linuxnál 50–55%; a telepíthető, személyesen használható
  Alpha-becslés rendre 45–50% és 30–35%.
- Ezek nem acceptance százalékok. A technikai, natív, személyes és release-
  bizonyíték külön marad. Kanonikus részletek:
  `Docs/PLATFORM_ALPHA_PARITY_STATUS.md`.

## 2026-08-12 — Matrix/Element Remote Companion irány

- A távoli kommunikáció első kliensének az Element, protokolljának a Matrix
  lett kijelölve; az első teszthez nem készül saját iOS-alkalmazás és nincs
  App Store-kiadási függőség.
- A pilot a macOS, Windows és Linux Alpha-fejlesztéssel, valamint a
  háromgépes hálózat előkészítésével párhuzamosan haladhat.
- Belépési kapuja az állandó üzemre, újraindulásra, mentésre, monitorozásra és
  rollbackre személyesen elfogadott Linux resident server.
- A sorrend: read-only állapot/értesítés → titkosított beszélgetés →
  párosított, allowlistelt low-risk távoli kérés.
- Egy általános Matrix-üzenet csak Interaction-bemenet. A párosított,
  hitelesített és jogosult eszköz konkrét, egyszer használható Core-kihívásra
  adott válasza viszont a tulajdonos manuálisan választott biztonsági profilja
  szerint high-risk jóváhagyási bizonyíték lehet.
- A gép–gép `COMMUNICATION 14.1`, a Trust/Distribution hálózat és a későbbi
  saját mobil kliens ettől külön felelősség marad.
- Kanonikus terv: `Docs/REMOTE_COMPANION_MATRIX_ELEMENT_PLAN.md`.

## 2026-08-11 — személyes vizuális kapu az Alpha tesztelése előtt

Az Operational Baseline és a Developer Alpha technikai iránya változatlan,
de Gábor a következő személyes Alpha-tesztkört a Digital Ocean Visual World
elfogadásáig szünetelteti. Ez prioritási döntés, nem a kész Alpha-alapok
visszavonása és nem engedély a Core-, Policy-, Gateway- vagy platformmunka
összekeverésére a vizuális fejlesztéssel.

A Digital Ocean elfogadási kapuja a concept kép dokumentált, rétegenkénti
2,5D→3D rekonstrukciója: domborzat és tengerfenék az előtéri szakadékkal,
fénypontos mikrostruktúra, önálló víz és ködbe vesző vízesés, víz alatti
adat-/energiaháló, valamint rétegzett atmoszféra. A rögzített concept-kamerából
készült statikus összehasonlításnak el kell érnie a célkép minőségét, majd
Gábor személyes vizuális elfogadása szükséges. Csak ezután folytatódik az Alpha
személyes használati tesztje.

## 2026-08-08 — Operational Baseline Consolidation

A következő kötelező termékállomás egy végig használható Developer Alpha. A
Dashboard csak a teljes Shellt, menüket, ablakokat, Widgetet és reszponzív
állapotokat ténylegesen lefedő témákat engedi aktiválni; a színprofilok nem
nevezhetők teljes témának. Az integritási manifest explicit release-artifact,
a Python-, Dashboard-, útvonal-, integritás- és macOS-csomagolási ellenőrzés
pedig kiadási kapu. Kötelező sorrend:
`Docs/OPERATIONAL_BASELINE_CONSOLIDATION_PLAN.md`.

Az első technikai vertikum és jelöltkapu elkészült. Egyetlen regresszió
igazolja a `READY → kommunikáció → macOS-javaslat → külön jóváhagyás → eredmény
→ leállítás` láncot. A Python wheel és a macOS Alpha-csomag ellenőrzötten
épül. A read-only `verify_candidate.py` a futási, Dashboard-, integritási és
csomagolási előfeltételeket ellenőrzi; a jelenlegi próbacsomag
`preflight_ready=true`, miközben a személyes acceptance kötelező marad.
Az új Alpha-build metadata az integritási snapshot SHA-256 hashéhez köti a
telepített alkalmazás azonosítóját; a verifier a csomag, az `Info.plist` és a
bundled integrity manifest egyezését együtt bizonyítja.

## 2026-08-08 — Living Mind / Neural View terv

- Rögzítve az ALL-is-One önleíró, automatikusan újraépíthető vizuális
  rendszerképének terve.
- Az igazságforrás a Core Registry és a `COGNITION 20.30` hiteles,
  payloadmentes System Graphja; a Renderer nem tárol üzleti logikát vagy
  kanonikus állapotot.
- Az első közeli irány a gráfséma bővítése és egy könnyű, read-only technikai
  prototípus. A teljes organikus 3D megjelenés és Event Bus későbbi lépcső.
- A Living Mind külön rendszerismereti nézet, nem váltja le az egyszerű,
  mindennapi Developer Alpha Dashboardot, és nem blokkolhatja az Alpha,
  platformparitás vagy frissítési alap elkészítését.
- Kanonikus terv: `Docs/LIVING_MIND_NEURAL_VIEW_PLAN.md`.

## 2026-08-08 — Ötrétegű identitásmodell

- Az eredeti név, Alapokmány-gyökér, genesis, alapvető küldetés és
  authority-határok alkotják a változatlan alapidentitást.
- A gép- és telepítésazonosság külön, hitelesítetten migrálható
  példányazonosság.
- A tulajdonosi és kapcsolati identitás a szerepeket, jogosultságokat és
  hiteles kapcsolatokat kezeli.
- A Self Model, Knowledge, Memory, Experience és Relationship adja a fejlődő,
  forrás- és revíziókötött önképet; ez nem írhatja felül az alapidentitást.
- A nyelv, hang, kommunikációs stílus és Dashboard-téma külön megjelenési
  személyiség, authorityhatás nélkül.
- Kanonikus modell: `Docs/CORE_IDENTITY_LAYER_MODEL.md`.

## 2026-08-08 — Önteszt és személyes tapasztalati bizonyíték

- Az ALL-is-One engedélyezett tesztekkel saját működéséről `self_tested`
  bizonyítékot készíthet, de saját érettségi vagy release-státuszát nem
  minősítheti fel.
- A CI vagy másik hiteles példány külön `independently_verified` szintet ad.
- Felhasználó által érzékelhető eredménynél csak személyes próba adhat
  `personally_accepted` státuszt.
- Sikeres technikai teszt és sikertelen személyes tapasztalat együtt
  `evidence_conflict`; nem automatikus siker.
- Kanonikus modell: `Docs/EVIDENCE_AND_USER_EXPERIENCE_MODEL.md`.
- A készültség (`planned` → `operational`) és a bizonyítottság külön tengely.
  Tulajdonosi személyes próba vagy tudatos bizonyíték-elismerés nélkül nincs
  végleges `release_accepted` státusz.

## 2026-08-07 — Personal Mac Assistant Alpha-termékcél

- Kötelező baseline lett a telepíthető, tartósan futó és felügyelten
  használható otthoni Developer Alpha.
- A mérce nem a részben elkészült képességek száma, hanem a teljes felhasználói
  lánc: kérés → értelmezés/visszakérdezés → látható művelet → szükséges
  jóváhagyás → macOS-végrehajtás → érthető eredmény.
- A napi Alpha és a fejlesztés párhuzamosan haladhat, de csak verziózott
  candidate builddel, személyes smoke teszttel, konfigurációmegőrzéssel és
  `last-known-good` rollbackkel.
- Az Agent Runtime tudatosan későbbi mérföldkő. Előbb a kommunikációt, a
  telepítést, legalább nyolc hétköznapi Mac-műveletet és a frissítési láncot
  kell személyesen elfogadni.
- Kötelező Alpha-elem egy egyszerű, segítő Dashboard-téma: a beszéd és az
  írás ugyanazt a sessiont használja, a felület pedig folyamatosan megmutatja
  az átiratot, a Core állapotát, a visszakérdezést, a jóváhagyást és az
  eredményt. A Dashboard nem épít saját döntési logikát.
- Kanonikus részletek: `Docs/DEVELOPER_ALPHA_PERSONAL_USE_BASELINE.md`.

## 2026-08-07 — Alpha utáni többplatformos és hálózati cél

- **Történeti állapot:** a mobil kommunikáció sorrendjét a 2026-08-12-i
  Matrix/Element döntés pontosítja. Read-only kommunikáció és beszélgetés már
  a Linux resident server elfogadása után párhuzamosan tesztelhető; távoli
  művelet továbbra is a hitelesített Remote Access kapu mögött marad.
- A macOS Alpha napi használata és javítása mellett elkülönítetten haladhat a
  Windows- és Linux-adapterek teljes capability-paritása.
- A következő sorrend: platformparitás → példányazonosság → hitelesített helyi
  hálózati kommunikáció → decentralizált, aláírt frissítési bizonyítékok →
  mobil kommunikáció és feladatvégzés.
- A helyi hálózat önmagában nem megbízható. Minden kapcsolat párosított,
  kölcsönösen hitelesített, titkosított és visszavonható.
- Másik ALL-is-One példány nem dönthet a célgép helyett, és frissítést sem
  telepíthet automatikusan. A célgép Core-, Trust-, Constitution Integrity-
  és Policy-rétege marad az irányító.
- A mobil kliens a meglévő Interaction/Task szerződések távoli adaptere lesz,
  nem közvetlen, nyitott gépvezérlés.
- Kanonikus részletek: `Docs/ROADMAP_AND_RELEASE_TARGET.md`.

## 2026-08-03 — macOS-first sorrend és alkotmányos vészfék

- Elfogadott sorrend: macOS M1–M6 → Developer Alpha → Constitution Integrity
  Guard → Trust/Distribution Network → Windows végső felzárkózás.
- A Constitution Guard jogosulatlan változásnál fail-closed restricted/recovery
  módot, karantént és hiteles rollbacket használ; automatikus rendszertörlést
  nem enged.
- Elkészült az M1 első read-only eleme: frontmost macOS alkalmazás és
  tartalommentes ablakgeometria felismerése. Swift typecheck, 11 célteszt,
  repository-path ellenőrzés és személyes natív Mac-próba sikeres; a próba
  kizárólag alkalmazásazonosságot és geometriát adott, tartalmat nem.
- Elkészült a promptmentes Accessibility readiness discovery is. A natív
  személyes próba ezen a Macen `trusted` állapotot adott; új engedélykérő UI,
  ablakművelet vagy felhasználói tartalom olvasása nem történt.
- Helyben elkészült az első pontos ablakműveleti lánc: minimalizálás és
  visszaállítás csak friss PID/window/geometria snapshotból, Core-szerződéssel,
  egyszer használható engedéllyel és végrehajtási audittal. Az elavult vagy
  eltérő ablakcélat a natív adapter megtagadja. Látható személyes próba még
  nem történt.
- Az exact ablaklánc helyben már mozgatást, méretezést és fullscreen be/ki
  műveletet is támogat. A célgeometria pozitív és korlátozott, az eredeti
  snapshot egyezése továbbra is kötelező, tetszőleges natív attribútum vagy
  parancs nem adható át az integrációnak. Személyes látható próba még nem
  történt.
- Helyben elkészült a normál alkalmazásbezárás is: pontos PID és bundle
  identifier, medium-risk Core-szerződés, egyszer használható engedély és
  kizárólag AppKit `terminate()`. Force quit nincs; a mentetlen tartalomról az
  alkalmazás saját natív felülete dönt. Személyes látható próba még nem
  történt.
- Megkezdődött az M2. A vágólap-metaadat discovery csak normalizált típust,
  change countot és tartalom-jelenlétet ad, payloadot nem. A személyes próba
  `image + other` kategóriát jelzett `reads_content=false` mellett.
- A helyi értesítési readiness fail-closed módon felismeri, hogy a fejlesztői
  helpernek nincs valódi ALL-is-One app-bundle identitása; ezért küldés és
  engedélykérés helyett `can_deliver=false` állapotot ad. Az élő értesítés az
  installálható Alpha alkalmazáscsomag feladata.
- Helyben elkészült az explicit egyszeri szöveges vágólapolvasás is. Az
  engedély exact change counthoz és méretkorláthoz kötött, medium-risk, egyszer
  használható; változás vagy eredményeltérés esetén megtagad. A payload csak
  átmeneti visszatérési érték, auditba nem kerül. Valódi személyes
  vágólaptartalmat a fejlesztési próba nem olvasott ki.
- Helyben elkészült az explicit egyszeri szöveges vágólapírás. A legfeljebb
  65 536 bájtos UTF-8 payload öt percig él, identitáshoz és exact clipboard
  change counthoz kötött, majd csak egyszer fogyasztható. A Core-döntés és az
  audit a szöveget nem tartalmazza; a natív adapter stdin-en kapja meg, és
  változott vágólapnál fail-closed. Személyes vágólapírás nem történt.
- Megkezdődött az M3: elkészült a felülírásmentes mappamásolás. A Core csak a
  forrásfa hashét, elemszámát és összméretét őrzi; belső manifestet nem.
  Symlinket és speciális fájlt nem követ, a saját forrásfába nem másol, és
  futás közbeni eltérésnél a félkész, új célfát visszagörgeti. Személyes
  fájlművelet nem történt.
- Elkészült a dokumentumtípusonkénti képességkatalógus. A rendszer most külön
  és őszintén jelzi a megnyitást, a korlátozott helyreállítható szövegcserét,
  valamint a hiányzó dedikált alkalmazásadaptert. PDF-, kép-, Office- vagy
  ismeretlen fájlnál nem állít tartalmi megértést vagy általános szerkesztést.
- Elkészült a fájlütközés-feloldás Presentation-semleges review-ja. A
  felhasználó megszakíthat, vagy exact, előzetesen szabadnak jelölt alternatív
  célt választhat; felülírás nincs, és a kiválasztás nem kerülheti meg a külön
  Operation Contract-, Policy- és ApprovedAction-láncot.
- A Dashboard funkcionális handoff szerint az óra/dátum/hely/időjárás és
  kapcsolati állapot közös fejlécsávja egyben konfigurálható gyorsfunkciós
  belépőterület. A részletes funkciók saját ablakban nyílnak, az állapotjelző
  önmagában nem ad műveleti jogot.
- Elkészült az explicit natív macOS fájl-/mappaválasztó technikai lánca. A
  kiválasztott útvonal személyes, átmeneti eredményként marad a hívónál, nem
  kerül auditba, és önmagában nem enged megnyitást, másolást vagy módosítást.
  Élő választóablak-próba még nem történt.

## 2026-08-03 — vizuális irányváltás és teljes munkatér-egységesítés

- Az orbitális Dashboard és Blender-master fejlesztése `frozen reference`
  állapotba került; semmi nem lett törölve.
- Az aktív vizuális fejlesztési forrás a `Visual/dashboard-directions/`.
- Nyolc új Dashboard-metafora és a Digital Energy többképernyős rendszer
  közös, kanonikus témakatalógusba került.
- A korábbi koncepcióképek `00-legacy-concepts` referenciaként maradnak meg.
- A téma kiválasztása, Dashboard Shell implementációja és Alpha/Core-bekötése
  továbbra is három külön jóváhagyási lépés.

## 2026-08-03 — COGNITION 20.30 és macOS teljes vezérlési irány

- Elkészült a determinisztikus, payloadmentes
  `capability_knowledge_graph_snapshot.v1` Core-modell és validátor.
- A snapshot a Self Model, Capability Catalog, Skills, Integrations, Policy és
  provider metaadataiból készül; érzékeny payloadot nem ad át.
- A tokenvédett Dashboard Gateway read-only végpontja elkészült.
- A Dashboard-Codi Képesség/Tudás/Memória PREVIEW-je külön commitban rögzítve.
- Az Alpha Képességek lap élő Core-snapshotot olvas; a Tudás és Memória még
  egyértelműen PREVIEW.
- A következő macOS-fejlesztési sorrend az alkalmazás- és ablakéletciklussal
  indul, majd vágólap/értesítés, Finder/dokumentum, natív produktivitási appok,
  képernyő/UI-vezérlés és végül workflow következik.
- Részletes terv: `Docs/MACOS_FULL_CONTROL_SPRINT_PLAN.md`.

## Developer Alpha widget-first runtime

Az alkalmazásindítás most egy felügyelt Core–Dashboard futási tartományt hoz
létre, és elsőként a kompakt Widget felületet nyitja meg. A Dashboardot a
Widget hívja elő. Mindkét felület külön, tokenvédett teljes rendszerleállítást
kínál; a Widget egyszerű bezárása vagy elrejtése nem állítja le a Core-t. A
macOS műveleti hatókör jelenleg alkalmazás-, dokumentum- és mappamegnyitásra,
valamint Finder-megmutatásra korlátozott.

## Következő mérföldkő: Developer Alpha

A következő baseline-cél egy ezen a Macen telepíthető és tartósan futó
Developer Alpha. A sorrend: Resident Runtime → Personal Interaction →
Supervised Developer Integration. Az első Alpha az alkalmazásikon után
közvetlenül a meglévő widgetet nyitja; a jelenlegi átvezető animáció nincs a
scope-ban, a statikus és orbitális Dashboard pedig opcionális munkatér.

A Dashboard kanonikus vizuális forrása a
`Visual/Dashboard-Shell/Prototype`; onnan csak lezárt, felhasználó által
jóváhagyott állapot kerülhet egyirányú szinkronnal a Presentation csomagba.
A részletes célok és elfogadási kapuk:
`Docs/DEVELOPER_ALPHA_BASELINES.md`.

Last updated: 2026-08-03

## Primary objective

Az Operational Baseline stabil alapjaira építve az ALL-is-One valódi
felhasználói munkakörnyezetének kialakítása: közös Dashboard-szerződések,
professzionális és determinisztikus vizuális pipeline, platformnatív shell- és
input-integrációk, majd a hang és a friss platformhitelesítés személyes
validációja. A helyi értelmezés külön `COGNITION 20.x` munkaterület: a
bizonyíték-, szemantikai, kapcsolati, helyi inference-, tervezési,
válasz-összeállítási, Reflection, review-gated Learning Proposal, Provider
Escalation Policy és Human/AI/System Origin alap megvalósított. Nem keverhető össze a Core hatáskörével
vagy a Dashboard megjelenítési felelősségével.

```text
Operational Baseline 0.1
Architecture: Complete
Release validation: Pending
Product UI: In development
```

A Foundation korszak architekturálisan lezárult. Az Operational korszak aktív,
a Cognitive korszak a `COGNITION 20.0–20.4` alappal megnyílt, a Distributed
korszak továbbra is Vision. A `CAPABILITY_LEVELS.md` L0–L6 modellje a
konkrét képességek érettségét külön méri; nem helyettesíti a sprintfát.

## Kanonikus egységesítési pont — 2026-08-01

- A Core, Security, Voice, Tasks, Context, Policy és első Dashboard Gateway
  alapok Gitben rögzítettek; a részletes commitkapcsolat forrása a
  `Docs/WORKSTREAM_AND_SPRINT_INDEX.md`.
- Az egységesítés pillanatában nincs nyitott Core- vagy platformkód-sprint. A
  `Visual/Blender` külön vizuális munkafolyamatban épül, és nem része ennek a
  dokumentációs commitnak.
- A Local Web UI fejlesztői referenciaadapter marad; a termékfelület a saját
  Dashboard.
- A Dashboard egy közös vizuális világot és Scene Modelt használ. Az operációs
  rendszerek csak indokolt esetben kapnak külön natív shell-, input- vagy
  renderbackendet, közös vizuális megfelelőségi követelménnyel.
- A vizuális világ külön Visual-fejlesztésben készül. A központi sprintfában
  a Dashboard csak a Core Gateway, Scene Model, Interaction Contract,
  állapot-, jóváhagyás- és funkcióbekötés miatt szerepel.
- A `Visual/Blender` a szerkeszthető master és forrásassetek helye; a
  `ALL-is-One/Presentation` csak jóváhagyott, futtatható exportot fogad.
- A professzionális Dashboard-pipeline és a `COGNITION 20.x` dokumentált
  irány, de önmagában egyik sem jelent kész implementációt.
- A következő sprintet csak ebből a tiszta, egységesített állapotból nyitjuk.

Az alábbi részek a fejlesztési történetet és a részletes képességállapotot
őrzik; eltérés esetén a sprintindex és a képességfa az irányadó.

**Új helyi alap:** `COGNITION 20.0–20.9-A — Evidence, Semantic State,
Relationship, Local Inference, Planning, Response, Reflection, Learning Gate,
Provider Escalation Policy és Human/AI/System Origin Model`.
A rendszer a meglévő State, Memory, Knowledge és ellenőrzött Task Context
forrásokat immutábilis bizonyítékhivatkozással látja el. A forrásállítás,
következtetés, provider-javaslat és tanulási javaslat nem cserélhető fel, nem
válhat ezen a rétegen kanonikus ténnyé, és nem nyit végrehajtási vagy
memóriaírási utat. A szemantikai állapot az egyértelmű sourced értéket,
ellentmondást, lejáratot, következtetést, providereredményt és tanulási
javaslatot külön státuszban tartja. Az explicit kapcsolatok és ismétlődési
minták megőrzik a bizonyítékláncot; a mintajavaslat nem jóslat és nem
automatikus tanulás. A helyi inference csak pontosan verziózott, deklaratív
szabályból, aktuális és konfliktusmentes sourced inputból készíthet `derived`
állítást. A Planning Support csak bizonyítékhoz kötött, kapukkal ellátott,
nem végrehajtható tervjavaslatot készít; nem hoz létre Taskot vagy
ApprovedActiont. A Response Composition kizárólag címkézett állításokból,
explicit nyelvprofillal készít helyi, tény/következtetés/bizonytalanság/javaslat
szegmenseket; nem használ providert és nem fed el bizonytalanságot. A
Reflection visszaellenőrzi a szegmensek állítás-, evidence-, címke- és
confidence-kapcsolatát, de nem módosít és nem tanul. A Learning Gate csak
explicit review után tehet javaslatot külön kanonizálási folyamatra, maga nem
ír rekordot. A Provider Escalation Policy helyi/távoli útvonalról dönt, de nem
hív modellt. Az Origin Model elkülöníti az emberi, AI- és rendszereredetet;
az AI-minta csak független ellenőrzéssel léphet tovább. A `20.9-B` továbbra
is Vision.

A `COGNITION 20.10–20.11` a helyi Response–Reflection láncot egységes
Orchestratorba köti, majd elégtelen helyi eredménynél a Provider Escalation
Policy alapján biztonságos AI Interaction handoffot készít elő. A Gateway
nem hív modellt. Az `INTERACTION 5.26` ugyanebből Dashboard-kompatibilis,
Presentation-semleges választ, státuszt, eredetjelölést és szükséges
felhasználói lépést ad.

A `COGNITION 20.12` lezárja az első biztonságos oda-vissza providerkört: csak
engedélyezett handoff eredménye vehető vissza, pontos provider-, modell- és
verzióeredettel. A válasz untrusted AI-javaslatként kerül ugyanabba a helyi
Reflection és Interaction láncba; nem válik emberi vagy kanonikus ténnyé.

A `COGNITION 20.13` ezt futtatható, local-first hibrid szolgáltatássá köti.
Ellenőrzött helyi válasz esetén nem hív providert; távoli hívás csak policy és
consent után történhet. A sikertelen providerhívás tartalom nélküli,
felhasználóbarát retry-állapotként jelenik meg.

A `COGNITION 20.14–20.18` lezárja az első bizonyíthatósági csomagot: minden
válaszhoz payloadmentes evidence/origin manifest készíthető; explicit policy
dönti el, elég-e a helyi válasz; hiány vagy konfliktus lokalizált
visszakérdezést ad; több AI-javaslat összevethető automatikus győztes nélkül;
az egész Cognition-folyamat tartalommentes audit-eseményekkel követhető.

A helyi `COGNITION 20.19` a teljes hibrid Cognition-szolgáltatást beemeli a
Core életciklusába, explicit ready/degraded/stopped állapottal és egyetlen
Core-oldali kérésbelépési ponttal. A `MEMORY 9.2` külön, egyszer használható
kanonikus írási kaput ad az elfogadott tanulási review-khoz: csak jogosult
helyi reviewerrel, lezárt ellenőrzési igénnyel, privát Memory/Knowledge
rekordként és konfigurált Storage esetén tartós mentéssel. Automatikus tanulás
vagy Dashboard-függőség egyik új alapban sincs.

A `COGNITION 20.20 — Verified Canonical Learning Intake` a kanonikus írási
kapu ellenőrzött visszaútja. Csak explicit rekordazonosító, sikeres helyi
hozzáférés-ellenőrzés és `approved_learning.v1` séma mellett készül sourced
Cognition-állítás. Általános Knowledge rekord, automatikus memóriakeresés,
providerátadás vagy automatikus tanulás ezen az útvonalon sem lehetséges.

A `COGNITION 20.21–20.24` helyben lezárja az explicit forrásválasztás →
helyi válasz → konfliktusjavaslat → confidence gate első szerződésláncát.
A `MEMORY 9.3` ehhez tulajdonosi életciklus-review javaslatot ad. A rekord
tényleges javítása, visszavonása, törlése vagy lejáratának átírása még nem
engedélyezett: ahhoz később tranzakcióbiztos Storage-végrehajtás és külön
jóváhagyási lánc szükséges.

A következő helyi csomag ezt a végrehajtási láncot is elkészítette. A
`MEMORY 9.4` csak tulajdonosi approval után, egyszer használható javaslatból
módosít, és Storage/RecordStore hiba esetén rollbackel. Az `INTERACTION
5.30` Presentation-semleges review-adatot ad. A `COGNITION 20.25–20.27`
strukturált queryt, egységes helyi döntési pipeline-t és payloadmentes
provenance-nézetet biztosít. A provider-eligible eredmény nem providerhívás;
a korábbi policy, consent és adatkiválasztási határok továbbra is kötelezők.

Az új `CORE 3.15–3.17` és `COGNITION 20.28–20.29` csomag a Self Model
megfigyelt tényeit sourced Cognition-bemenetté alakítja, explicit Self Queryt,
Capability Gap modellt és current/potential/vision képességérettséget ad.
Az ALL-is-One így helyben el tudja különíteni, mit tud most, mihez van ismert
fejlesztési út, és mi csupán jövőkép. Az első deklarált cél a
`macos.full_use`; részletes, Dashboardtól független készültségi kapuja a
`Docs/MACOS_FULL_USE_READINESS.md` dokumentumban található.

Az `INTERACTION 5.29 — Multilingual Display Localization Foundation` rögzíti
a többnyelvű megjelenítés szabályát. A stabil, platformfüggetlen gépi kódok
(`ready`, `provider_failed` és társaik) megmaradnak a mentett adatokban és
diagnosztikában, a felületek viszont locale-alapú `status_label`,
`required_user_action_label` és felületcímkéket kapnak. A magyar (`hu-HU`) az
alapértelmezett teljes nyelvi csomag, az angol (`en-US`) az első fallback. A
Dashboard ugyanabból a Core snapshotból mindkét lokalizált nézetet elő tudja
állítani; a gépi kód közben nem változik. Nem támogatott locale a magyar
alapcsomagra tér vissza, ismeretlen állapot pedig soha nem jelenik meg nyers
`snake_case` formában.

## Roadmap and release target

The first user-facing delivery goal is deliberately macOS-first. The planned
`Operational Baseline 0.1 / Developer Preview` is the first stable version intended for local
development collaboration; `1.0 Personal macOS Release` follows with a simple
personal communication surface and carefully approved system capabilities.
Windows and Linux are later platform-expansion goals, not blockers for the
first usable release. The complete priority order, Skill taxonomy and release
criteria are recorded in `Docs/ROADMAP_AND_RELEASE_TARGET.md`. Functional
workstream identifiers and their chronological sprint equivalents are recorded
in `Docs/WORKSTREAM_AND_SPRINT_INDEX.md`.

**Új, helyi ellenőrzésre kész biztonsági lánc:** `PLATFORM 1.10`, `SECURITY
4.10`, `4.12` és `4.14`. High-risk művelethez a Core már egyetlen döntéshez
kötött visszakérdezési és friss platformhitelesítési kihívást készít. A
Platform jelenleg csak a natív lehetőség tényét fordítja; nincs Touch ID,
jelszó, biometria vagy rendszerablak-indítás. A tulajdonos későbbi Dashboard
felületén egyszerű profilokkal és egyedi időablakokkal állíthatja majd a
szabályokat. A javasolt tartomány 30 másodperc–15 perc; explicit `custom`
tulajdonosi döntéssel, erős figyelmeztetés mellett legfeljebb 30 nap
választható. A Core most már high-assurance, megbízható
eszközről érkező tulajdonos és explicit megerősítés után titkosított helyi
Storage-ba menti, következő indításkor visszatölti ezeket. A rendszer
önállóan nem hosszabbíthatja meg az időablakot.

**Jelenlegi, helyi ellenőrzésre kész lánc:** `CORE 3.10–3.12`, `POLICY 10.3`
és `INTERACTION 5.16`. A rendszer a szöveg-/hang-/provider-jelöltet
`CanonicalIntent`-té alakítja, azt aktuális Platform-tényekkel feloldja,
előzetes policy-gaten át csak regisztrált Operation Contractnak megfelelő
tervezetig viszi, majd útvonalmentes Review-adatot ad a jövőbeli felületnek.
Minden bizonytalan cél választást igényel. Nincs automatikus kiválasztás,
jóváhagyás vagy végrehajtás; a Dashboard és a Local Web UI továbbra sincs
bekötve.

**Korábbi, helyi ellenőrzésre kész munka:** `TASKS 11.1 — Persistent Task
Foundation`. Az explicit, Core-owned feladatok a meglévő, titkosított Core
Storage használatakor újraindítás után is visszaállíthatók. A feladat továbbra
sem automatizmus, nem AI-memória és nem végrehajtási jog; csak explicit cím,
forrás, rövid lépések és állapot tartozik hozzá.

**Új, helyi ellenőrzésre kész használati kiegészítés:** `TASKS 11.2 —
Explicit Task Closure Foundation`. A Core explicit kérésre végleg eltávolítja
a feladatot a Core-listából és a titkosított tárolóból. A külön
böngésző-megerősítéses Local Web UI-kapcsolat a folyamatban lévő Interaction
munka része. Ez nem töröl fájlt, nem indít Integrationt és nem végez
háttérműveletet.

**Párhuzamos, helyi ellenőrzésre kész munka:** `CONTEXT 8.6 — Verified Platform
Context for AI Intent Translation`. Az ALL-is-One a szűk, explicit AI-szándékfordításhoz
csak egy korlátos, név-only alkalmazáslistát adhat át. A modell nem kap
útvonalat vagy végrehajtási jogot: a Core a javasolt nevet minden alkalommal
újra helyben ellenőrzi, majd a korábbi választási és ApprovedAction-láncot
használja. Az élő OpenAI-próba a magyar „Naptár” kérést `Calendar`-ra fordította,
de két helyi találat miatt helyesen választást kért.

**Párhuzamos, helyi ellenőrzésre kész alap:** `MEMORY 9.1 — Local User
Vocabulary Foundation`. A felhasználó explicit módon bármely nyelvű aliaszt
taníthat egy pontosan Platform Discovery által felismert alkalmazásnévhez,
például: „Tanuld meg, hogy naptár = Calendar”. A Core a következő használatkor
újra helyben ellenőriz. A bejegyzés a konfigurált tulajdonos titkosított helyi
tárolójában marad meg, amíg kifejezetten el nem felejtik; nincs automatikus
tanulás vagy provider-memória.

**Új, helyi ellenőrzésre kész alap:** `INTEGRATIONS 13.3 — Approved Shortcut
Execution Foundation`. A már helyben felismert macOS Shortcut csak pontos
névvel, Core Operation Contracton, `high` Policy-n, aktív helyi munkameneten,
tulajdonosi HIGH assurance-ön, megbízható eszközön és explicit, egyszer
használható jóváhagyáson át futhat. Az Integration közvetlenül futtatás előtt
újra ellenőrzi a helyi katalógust. Nincs shell, flag, Shortcut-tartalom-olvasás
vagy automatikus természetesnyelvű futtatás.

**Új, helyi ellenőrzésre kész felület:** `INTERACTION 5.15 — Shortcut Action
Review Surface`. A Local Web UI külön Shortcut-szakasza csak a helyben
felismert neveket mutatja, egyértelműen `high-risk` jelöléssel. A „Shortcut
áttekintése” csak Core-javaslatot készít; a „Jóváhagyás és futtatás” kizárólag
utána jelenik meg használhatóként. Valódi Shortcut-teszt még nem történt.

**Előző lezárt munka:** `INTERACTION 5.13 — Natural Application Launch`. Egy szűk, determinisztikus magyar kérés — például
„Nyisd meg a Naptárat.” — csak Platform Discoveryben felismert `.app`
alkalmazást választhat. Egyértelmű találatnál a kérés a meglévő low-risk,
Core-javaslat → egyszer használható jóváhagyás → látható macOS Use
végrehajtási láncon halad; több találatnál választást kér. Nincs általános
shell, argumentum vagy AI-hatalom.

**Előző lezárt munka:** `INTERACTION 5.12 — Local Task Surface`. A Local Web UI a már Core-owned `TASKS 11.1` feladatokhoz ad
látható, explicit felületet: rövid cím és opcionális tervlépések létrehozása,
lista, valamint külön `planned → active → completed/cancelled`
állapotjelölés. Egyetlen gomb sem
indít AI-kérést, Integrationt vagy háttérműveletet; a lista a Core
leállításakor törlődik.

**Előző lezárt munka:** `TASKS 11.1 — Persistent Task Foundation`. A Core
explicit feladatcímet, forrást és rövid tervlépéseket kezel, és a konfigurált
titkosított helyi Storage használatakor újraindítás után visszaállítja őket.
A feladat nem automatizmus, nem Provider-memória és nem ApprovedAction.

**Előző lezárt munka:** `INTEGRATIONS 13.1 — Integration Catalog Foundation`.
A Core egy csak olvasható katalógusban deklarálja a már létező macOS- és
Windows-Use Integrationök platformját és Core-műveleteit. A felhasználó ezt
AI nélkül lekérdezheti, de a katalógus nem műveletindító, nem Policy és nem
jóváhagyás.

**Előző lezárt munka:** `INTERACTION 5.11 — Context Review Surface` és
`CONTEXT 8.5 — Context Transfer Outcome Transparency`. A Local Web UI a Core
által előkészített Workspace Context Packet pontos providerrel, modellel,
lejárattal és forrásjelöléssel mutatja meg. A remote consent hiánya nem
fogyasztja el az előkészített reviewt, a Human View pedig jelzi a tényleges,
egyszeri felhasználást.

**Előző lezárt munka:** `CONTEXT 8.4 — Verified Context Source Selection`.
A Core az explicit Workspace Orientation read-only Skill eredményéből
allowlist szerint készít útvonal- és tartalommentes Task Context Packot. A
felhasználó csak konkrét providerhez és modellhez kötött, lejáró, egyszer
használható reviewból adhatja azt az egyetlen AI-kéréshez. Távoli provider
esetén a `task_context` továbbra is külön látható adat-osztály a Remote
Provider Security egyszeri consentjében.

**Előző, helyi ellenőrzésre kész munka:** `CONTEXT 8.3 — Explicit Task
Context Review`. A Core egy nem érzékeny Task Context Packot rövid életű,
egyszer használható reviewhoz köt.

**Előző, helyi ellenőrzésre kész munka:** `CONTEXT 8.2 — Task Context Pack
Foundation`. A Core kapott egy kicsi, nem tartós, forrás- és
érzékenységjelölt Task Context Pack adatmodellt. Egy csomag csak korlátos
számú, explicit kiválasztott System / Session / Workspace tényt tarthat;
érzékeny tény provider-szöveggé már ezen a rétegen sem alakítható. A pack még
nem olvas munkaterületet és nem kerül automatikusan AI-kérésbe.

**Előző, helyi ellenőrzésre kész munka:** `POLICY 10.1 — Approved Action
Policy Foundation`. A Core a már regisztrált Operation Contract műveleteket
egyetlen, magyarázható policy-létrán osztályozza. A `reveal` és `open` low,
a jövőbeli `create` és `modify` medium, a jövőbeli `delete` high besorolást
kap. A medium szint aktív helyi munkamenetet és explicit jóváhagyást, a high
szint ezen felül owner szerepet és HIGH assurance-t követel. Ez még nem vezet
be író, módosító vagy törlő Integrationt; a meglévő Finder- és VS Code-utak
ApprovedAction-lánca változatlan.

**Jelenlegi, helyi ellenőrzésre kész munka:** `POLICY 10.6 — Recoverable
File Removal Foundation`. A felhasználói „törlés” alapértelmezése
visszaállítható Kukába helyezés. A végleges törlés ettől külön, opcionálisan
beállítható, figyelmeztetett high-risk út marad, explicit megerősítéssel és
friss hitelesítéssel. Ez a csomag csak platformfüggetlen Policy-szerződés;
nem regisztrál végrehajtható Operation Contractot és nem módosít fájlt.

**Jelenlegi macOS-bővítés:** `SKILLS 7.5` és `INTEGRATIONS 13.8`. A
`macos.files.trash` és `macos.files.restore_from_trash` immár regisztrált,
medium-policy művelet. A technikai végrehajtó kizárólag egyszer használható
ApprovedAction pontos útvonalait fordítja rögzített Finder-műveletre. A
visszaállítás csak az aktuális felhasználó Kukájából, létező célmappába,
névazonosan készíthető elő. Nincs végleges törlés; élő személyes elfogadási
teszt és felületi bekötés még szükséges.

**Jelenlegi macOS-bővítés:** `SKILLS 7.6` és `INTEGRATIONS 13.9`. Az
`macos.files.create_file` és `macos.files.create_folder` külön Core Contract,
medium Policy és egyszer használható ApprovedAction mögött atomikusan hozhat
létre új üres fájlt vagy mappát. A végrehajtás a felhasználó saját home fájára
korlátozott, meglévő célt nem ír felül, symlinkes kiszökést elutasít, és nem
ír fájltartalmat.

**Jelenlegi macOS-bővítés:** `SKILLS 7.7` és `INTEGRATIONS 13.10`. A
`macos.files.move` medium-policy szerződés meglévő fájl vagy mappa
mozgatását/átnevezését engedi a saját home fán belül, kizárólag nem létező
célra. A natív no-clobber végrehajtás után az Integration ellenőrzi, hogy a
forrás eltűnt és a cél létrejött; nincs felülírás, home-gyökér mozgatás vagy
mappa önmagába helyezése.

**Jelenlegi Core/macOS-bővítés:** `CORE 3.18`, `SKILLS 7.8` és
`INTEGRATIONS 13.11`. Új UTF-8 szövegfájl készülhet medium Policy és
egyszer használható ApprovedAction után, legfeljebb 1 MiB tartalommal. A
szöveg csak rövid ideig, helyi memóriában él; a döntés és audit kizárólag
payload-ID-t, SHA-256 digestet és bájtméretet lát. A payload ownerhez és pontos
célhoz kötött, lejár és nem használható újra; meglévő fájl felülírása továbbra
sem támogatott.

**Jelenlegi macOS-bővítés:** `SKILLS 7.9` és `INTEGRATIONS 13.12`. A
`macos.files.replace_text` meglévő, változatlan szövegfájlt módosíthat medium
Policy és egyszer használható ApprovedAction után. Az eredeti hash és méret
megakadályozza a felülvizsgálat óta megváltozott fájl felülírását. A tartalom
nem kerül döntésbe vagy auditba; az eredeti példány recovery-területre kerül,
az új UTF-8 tartalom pedig atomi cserével lép életbe. Ez még nem általános
dokumentumszerkesztés vagy korlátlan fájlírás.

**Jelenlegi macOS-bővítés:** `SKILLS 7.10` és `INTEGRATIONS 13.13`. A
`macos.files.copy_file` reguláris fájlok bináris tartalmát is képes pontos,
nem létező célra másolni medium Policy és egyszer használható ApprovedAction
után. A forrás hash- és méretbizonyítéka védi a felülvizsgálat és végrehajtás
közötti változástól; a home-határ, symlinktilalom és kizárólagos céllétrehozás
megakadályozza a kiszökést és felülírást. Mappamásolás még nincs.

**Jelenlegi Developer Alpha foundation:** `ALPHA A.1–A.4`. Elkészült a
read-only runtime-readiness audit, a saját Mac fejlesztői forrásához kötött
vékony `.app` builder, a meglévő owner- és Keychain-biztonsági parancsokra
delegáló onboarding-határ, valamint az egyszerre egy futó példányt engedő
resident supervisor. Az állapotfájl és a napló elkülönített helyi
könyvtárban, privát jogosultsággal készül; a célzott ellenőrzés `11 passed`.
Ez még nem telepített, aláírt vagy stabilitásmért Alpha: a személyes
telepítés, crash-retry szabály, widgetbekötés és hosszú futás későbbi kapu.
A Visual, Presentation és Blender területeket ez a csomag nem módosítja.

**Jelenlegi Dashboard Alpha-integráció:** `ALPHA A.5` és az `A.6` első
szelete. Gábor jóváhagyta a jelenlegi Dashboardot és widgetet Alpha-
alapként; a kanonikus Visual prototípus ellenőrzött, egyirányú snapshotja
átkerült a Presentationbe. A Presentation lintje és produkciós buildje
sikeres, renderelési tesztje `2 passed`. Az írott chathez elkészült a
szigorúan validált `dashboard_intent_result.v1` Core-belépési határ: csak
`LIVE communication.message.submit` fogadható, minden PREVIEW-, security-,
platform- vagy általános UI-intent elutasított. A kapcsolódó Python
Dashboard/Core regresszió `21 passed`. A böngésző és a helyi Core közötti
Alpha-transport és válaszmegjelenítés működik; a providerbeállítás még
folyamatban van.

Az A.6 transport foundation azóta tovább bővült: a Presentation Dashboard
Alpha-módban ugyanazon originen lévő Node proxyt használhat, amely csak a
`/api/dashboard/intent` loopback Core-útvonalat továbbítja. A Core-végpont
32–256 karakteres, folyamatonkénti session-token nélkül `403` választ ad; a
token nem jut el a böngészőhöz. Az írott Core-válasz már visszatérhet a
Dashboard és a widget beszélgetési nézetébe. A közös Core + Dashboard
runtime-stack most már egy rövid életű, parancssorban és naplóban nem megjelenő
session-tokennel indul, kizárólag loopback címeken figyel, és közös leállítási
tartományt alkot. A valós smoke teszt a Dashboardon keresztül sikeres helyi
rendszerállapot-választ adott; a szabályos leállítás mindkét gyermeket lezárta.
A provider/modell felületi bekötése elkészült. A Dashboard tokenvédett Core-
katalógusból választ; a helyi alapértelmezés menthető, a távoli adatküldési
jóváhagyás viszont mindig egyszeri és elküldés után törlődik. Az élő próba a
jóváhagyási határt helyesen érvényesítette, majd az engedélyezett kérés elérte
az OpenAI adaptert. A külső szolgáltató HTTP `403` választ adott, ezért az
aktuális API-hitelesítés/fiókjogosultság rendezése az Alpha acceptance nyitott
külső blokkolója.

Az Alpha Dashboard read-model behuzalozása újabb lépcsőt ért el. A Node
same-origin proxy és a Core között külön, session-tokennel védett
`/api/dashboard/snapshot` útvonal működik. A funkcióablakok tíz másodpercenként
frissülő, bounded Core-domain adatot jelenítenek meg; az eredet, státusz,
forrás és időbélyeg látható, technikai handle, titok és fájlútvonal nem kerül
a böngészőbe. A task-, Skill- és Integration-domainek korlátozott elemlistát
is tartalmaznak. A munkamenet szüneteltetése és folytatása külön tokenvédett
Dashboard-végponton, a Core `SessionSafetyService` szerződésén keresztül
történik. A nem létező monitor- és kommunikációs tények továbbra sem kapnak
szimulált `LIVE` állapotot.

A következő Dashboard műveleti szelet is elkészült. A Feladatközpont a Core
kanonikus Task Service-ét listázza, helyi feladatot hoz létre, és csak az
engedélyezett életciklus-átmeneteket kéri. Az Integrációs Központ a macOS
Use Action Review katalógusát olvassa; a megmutatás és megnyitás először
Core-javaslatot készít, majd külön felhasználói gombnyomással, ismételt
tulajdonosi ellenőrzés és egyszer használható ApprovedAction után kerülhet
az Integrationhöz. A böngésző nem kap közvetlen platform-handle-t vagy
általános végrehajtási jogosultságot. Minden új útvonal ugyanazt a rejtett
Alpha session-tokent és loopback-only proxyt használja.

**Előző lezárt munka:** `CORE 3.9 — Operation Contract Foundation`.
A jelenlegi macOS- és Windows-Use Skill-ek immár nem adhatnak át saját,
szabadon megválasztott Capability-, kockázati vagy paraméteralakot a Core-nak.
A közös, regisztrált Operation Contract a megmutatás és megnyitás hat műveletét
validálja, majd az eredeti Core döntés → ApprovedAction → Integration láncot
használja. A Foundation nem vezet be shellt, írást, törlést vagy új
automatikus végrehajtást.

**Előző lezárt munka:** `CONTEXT 8.1 — Provider Operating Contract
Foundation`. A Core helyi, verziózott Provider Operating Contract alapot
használ minden normál AI-kérés Context Packjében. A rövid Provider Passport
egyértelművé teszi, hogy az ALL-is-One Core az authority, a modell pedig csak
nyelvi szolgáltató; a Request Handshake jelöli a szerződés verzióját, az
adatútvonalat, a memória- és munkaterület-megosztás állapotát, valamint a
beszélgetési módot. A teljes Alkotmány, helyi állapot, fájlok és
hitelesítőadatok nem kerülnek automatikusan a providerhez. A provider-oldali
tartós profil továbbra is külön, opcionális későbbi munka.

**Jelenlegi helyi munka:** `CONTEXT 8.7 / INTERACTION 5.46 — Unified System
Voice`. A Provider Operating Contract 1.1 az AI-t az ALL-is-One felügyelt
gondolkodási és nyelvi közreműködőjeként mutatja be. A normál válasz egységes,
többes számú ALL-is-One hangot használhat, miközben a Dashboard röviden jelzi
a provider közreműködését. A Core továbbra is megtartja az identitás, hiteles
tények, szabályok, jóváhagyások és műveleti authority kizárólagos kezelését;
az egységes hang nem tehet AI-állítást helyi ténnyé és nem ad végrehajtási
jogot a modellnek. Az élő Alpha-validáció még hátravan.

**Előző lezárt munka:** `INTERACTION 5.9 — AI-Assisted Intent Translation Foundation`.
Az ALL-is-One a kijelölt nyelvi providert már nem rendszeridentitás vagy
végrehajtási szereplőként, hanem szűk, strukturált szándékfordítóként is
használhatja. Az első két AI-állítás: `open_in_vscode` és
`reveal_in_finder`. A modell csak JSON-os név- és szándékjavaslatot adhat;
nem küldhet vagy állíthat össze útvonalat, nem választ jelöltet és nem
engedélyez műveletet. A Core a valós Platform Discovery és PLATFORM 1.7
adatokkal ellenőriz, több találatnál visszakérdez, majd a korábbi
Core-javaslat → ApprovedAction → Integration láncot használja. Az élő
OpenAI/Luna teszt mind a VS Code-, mind a Finder-kérésnél sikeres volt.

**Kibővítés, helyi ellenőrzésre kész:** `CONTEXT 8.6 — Verified Platform
Context for AI Intent Translation`. Az `INTERACTION 5.9` fordítója új,
platformtól ellenőrzött, legfeljebb 30 alkalmazásnévből álló kontextust kaphat.
Ez kizárólag névlista, nem útvonal- vagy munkaterületátadás. Az AI csak JSON
javaslatot ad; a Core külön helyi kereséssel, választással és jóváhagyással
őrzi a műveleti határt.

**Folyamatban:** `INTERACTION 5.10 — Temporary Local Reference Context`.
A helyi Web UI egyetlen, böngészőben nyitott munkamenetében az ALL-is-One Core
ideiglenesen megőrizheti az utolsó, felhasználó által megnevezett erőforrás
keresőkifejezését. Emiatt a következő kérés lehet például: „És ezt nyisd meg
VS Code-ban.” A Core azonban ekkor is újra a Platform Discoveryből keres:
nem tárol vagy örököl abszolút útvonalat, találatot, választást, jóváhagyást
vagy végrehajtási engedélyt. Más Interaction forrás nem használhatja a Web UI
hivatkozását. A rövid személyes Web UI-próba megmutatta, hogy az alap
hivatkozás hasznos, de a teljes hétköznapi nyelvi párbeszédet nem szabad
mondatminták végtelen sorával helyettesíteni. Ezért az INTERACTION 5.10 itt
tudatosan megáll: a következő bővítés csak a Context, Policy és döntési lánc
felelősségeinek tisztázása után nyitható meg.

A Web UI-ban a felhasználó által kiválasztott provider és modell helyi,
böngészőnkénti alapbeállításként megmarad. Ez nem Core-konfiguráció, nem
provider-oldali memória és nem adatküldési engedély: a távoli AI-kéréshez a
jóváhagyás továbbra is minden elküldött üzenetnél külön szükséges.

**Előző lezárt munka:** `INTERACTION 5.8 — Developer Workflow 0.1`.
A Local Web UI már szűk, természetes magyar kérésből (`nyisd meg … projektet`
vagy `… mappát VS Code-ban`) készít helyi fejlesztői munkafolyamatot. A
projektjelöltek a PLATFORM 1.7 read-only kereséséből, a VS Code pedig a
Platform Discovery igazolt alkalmazáskatalógusából jön. Egyetlen pontos
jelöltnél a felhasználó szöveges kérése az egyszeri, alacsony kockázatú
engedély; aktív helyi tulajdonosi kontextus mellett a meglévő
Core-javaslat → ApprovedAction → macOS Integration lánc láthatóan megnyitja
a projektet. Több jelöltnél a rendszer nem találgat, hanem pontos választást
kér. A projekt- és Git-áttekintés csak másodlagos, read-only javaslat.

**Előző lezárt munka:** `INTERACTION 5.7 — Natural Local Action Proposal`.
A Local Web UI a szűk, determinisztikus `nyisd meg`, `nyisd ki` és `mutasd
meg` magyar kéréseket is helyi erőforrás-jelöltkeresésre fordítja. A kérés nem
indít AI-t és nem hajt végre automatikus műveletet: egy vagy több találatnál a
felhasználó a válasz alatt látható, pontos Finder-gombbal adhat jóváhagyást.
A gomb a meglévő Core-javaslat → egyszer használható ApprovedAction → macOS
Integration láncon fut. A személyes tesztben a konkrét projektnévre több, a
tágabb `ALL-is-One` névre három jelölt jelent meg; a rendszer minden esetben
választást kért.

**Előző lezárt munka:** `INTERACTION 5.6 — Natural Local Resource
Selection`. A Local Web UI általános, szöveges üzenetútja először szűk,
determinista helyi Core-kérdéseket próbál megoldani AI-hívás nélkül. A
`PLATFORM 1.7` home-könyvtárra korlátozott, csak olvasó fájl- és
mappajelöltjeit használja. A felhasználó több természetes magyar formában is
meg tud keresni egy mappát; több találat esetén a válasz alatt maradó,
kattintható Finder-választógombok jelennek meg. Egy konkrét gomb kattintása a
meglévő Core-javaslat → egyszer használható ApprovedAction → macOS Integration
láncon mutatja meg a célt. A személyes teszt sikeres volt; sem a keresés, sem
a nem létező névre adott válasz nem indított AI-kérést vagy automatikus
műveletet.

**Átvett platformbővítés:** `PLATFORM 1.6-B — Windows Session Safety Signal`.
A Windows adapter a natív munkamenet-zárolási és -feloldási értesítést kizárólag
`session.locked` és `session.unlocked` platformeseményre fordítja. A jelzés
nem olvas vagy kezel jelszót, PIN-t, Windows Hello- vagy biometrikus adatot,
nem vezérli a képernyőzárat, és nem módosít Core-, Storage- vagy
Policy-állapotot. A Mac-átvétel a platformfüggetlen eseménytérképet és a
hordozhatósági teszthatárt is ellenőrizte; a natív start/stop teszt csak
Windowson fut.

**Átvett platformbővítés:** `PLATFORM 1.6-C — Windows Principal Adapter
Integration`. A Windows Adapter a már létező, csak olvasó token-SID provider
strukturált `LocalPlatformPrincipal` értékét a közös Platform-szerződésen
keresztül adja tovább. Ez nem owner-binding, nem Security-állítás és nem
hitelesítés: nincs Storage-írás, `AuthenticationContext`, biztosítéki szint,
UI-kiírás vagy végrehajtási mellékhatás.

**Előző lezárt munka:** `INTERACTION 5.5 — Approved Action Review Surface`.
A Local
Web UI a három, már létező macOS Use lehetőséget most külön műveleti felületben
adja: a felhasználó pontos célt választ vagy ír be, az ALL-is-One előbb
Core-javaslatot készít, majd csak külön, egyszeri jóváhagyással ad át egy
Core-issued, rövid életű `ApprovedAction`-t a macOS Integrationnek. A
böngészőben a helyi tulajdonosi kontextus csak emberi státuszként látszik; a
nyers macOS principal és AuthenticationContext nem hagyja el a Security
határt. A célzott tesztek és az első személyes, látható Finder-teszt is
sikeresek voltak. A teszt közben azonosított UI-állapothiba javítva lett: a
végrehajtási gomb csak valóban elkészült Core-javaslat után aktív.

**Legutóbb lezárt munka:** `SECURITY 4.8 — Local Platform Authentication Context`.
Az ALL-is-One már explicit helyi tulajdonosi rekordot használ. A következő,
szűk réteg ezt a tulajdonost egyszer, titkosított Storage rekordban a jelenlegi
macOS-fiók átlátszatlan Directory Services `GeneratedUID` értékéhez köti. A
Core így láthatja, hogy a jelenlegi macOS principal a helyi tulajdonos-e, de
nem kap és nem tárol fióknevet, jelszót vagy biometrikus adatot. Egyezés csak
alacsony kockázatú, látható helyi művelethez ad `LOW` assurance-t; a nagyobb
kockázatú műveletekhez továbbra is külön, erősebb megerősítés kell. A célzott
automatikus tesztek, a személyes macOS bindingteszt és a teljes Core-indítás
sikeres volt.

**Előző lezárt munka:** `SECURITY 4.7 — Local Owner Identity Foundation`.
A rendszer első, explicit helyi tulajdonosi beállításból saját, véletlen
azonosítót hoz létre, és csak a minimális, nem titkos tulajdonosi rekordot
menti a már meglévő titkosított Storage adattárba. Újraindításkor ugyanez a
tulajdonos épül vissza; a sérült vagy védett adattár nem íródik felül.

**Legutóbb lezárt munka:** `SECURITY 4.6 — Platform Session Safety
Foundation`. A macOS-zárolás, feloldás, alvás és ébredés read-only,
platformsemleges jelként érkezik a Core-ba. A Core nem személyes,
nem perzisztens `active` / `restricted` / `unknown` állapotot vezet. A Local
Web UI-ból a felhasználó az ALL-is-One saját munkamenetét szüneteltetheti és
folytathatja: `restricted` állapotban a Core AI Interaction határa nem enged
AI-kérést providerhez, miközben a Mac nem zárolódik. A személyes macOS-teszt
sikeres volt. Hosszabb, felhasználó által beállított inaktivitás utáni
platform-hitelesítés külön, későbbi terv.

**Előző lezárt munka:** `INTERACTION 5.4 — Natural-language Core Query
Routing`. A szűk, determinisztikus útválasztó a rendszer képességeire,
állapotára, valamint az elérhető provider- és modellválasztékra vonatkozó
egyértelmű kérdéseket a Core hiteles forrásaihoz irányítja. Ezek a kérések nem
indítanak AI-hívást és nem küldenek adatot távolra. A `INTERACTION 5.3 — Local
Web UI Adapter` ezzel együtt magyar, emberi nézetet, elkülönített fejlesztői
részleteket és a Core által szolgáltatott provider-/modellválasztót kapott. A
célzott 5.3/5.4 tesztek sikeresek; a teljes hordozható futásban 127 teszt
sikeres és három ismert, a még nem frissíthető integritás-baseline eltéréséből
eredő ellenőrzés hibázik.

**Előző lezárt munka:** `SKILLS 7.2 — Platform & Development Environment
Orientation`. A Skill kizárólag a Self Modelből származó, platformfüggetlen
alkalmazás- és eszközleltárt jeleníti meg. Nem indít és nem vezérel külső
alkalmazást. A teljes projekt-tesztkörben 98 teszt sikeres.

**Előző lezárt munka:** `PLATFORM 1.4 — Application & Tool Discovery`. A
macOS Discovery read-only leltárt készít a telepített alkalmazásokról és a
helyi fejlesztői eszközökről. Nem indít, vezérel vagy automatizál alkalmazást;
a Capability Registry és a Self Model ellenőrizhető platformismerete bővült.
Az élő, csak olvasó ellenőrzés 208 alkalmazást, valamint a Git, VS Code
parancssori indító, ripgrep, Docker, Python, Shortcuts és Ollama jelenlétét
igazolta; a teljes projekt-tesztkörben 97 teszt sikeres.

**Előző lezárt munka:** `SKILLS 7.1 — Workspace Project Orientation`.
Egy kizárólag explicit paraméterként megadott workspace-ről készít helyi,
read-only projektképet a fájlrendszer metaadataiból és a Git állapotából. Nem
olvas fájltartalmat, nem használ AI-providert, és sem fájl-, sem Git-módosítást
nem végez. A teljes projekt-tesztkörben 94 teszt sikeres.

**Előző lezárt munka:** `AI 6.2 — Verified Core Context`. A Core minimális,
személyes adatmentes System Facts és Session Facts blokkot állít össze minden
explicit AI-kéréshez. A `gpt-5.6-luna` élő tesztben a modell helyesen
azonosította az ALL-is-One-t gazdarendszerként, saját magát pedig nyelvi
szolgáltatóként. Az AI 6.1-ben elkészült macOS
Keychain-alapú, rejtett kulcsbeállítás, a Responses API-adapter és az explicit
`--approve-remote` jóváhagyási kapu elkészült. A `gpt-5.6-luna` modellel
végzett élő ellenőrzés igazolta a `remote` adatutat és az `AI_GENERATED`
eredetjelölést. A helyileg engedélyezett, mindig explicit választandó
élő API-val ellenőrzött modell: `gpt-5.6-luna`; automatikus
modellválasztás vagy fallback nincs.

## Completed sprint: macOS Platform Adapter

The filesystem Monitor is the first completed event source. Complete the
remaining sources in this exact order, one at a time. Each step must be
implemented, tested on macOS, documented and committed before the next step
begins.

1. **Process Monitor** — complete. Read-only user-application lifecycle
   events through native `NSWorkspace`. Full Endpoint Security process
   monitoring is a separate, deferred capability.
2. **Network Monitor** — complete. Native `NWPathMonitor` network-path and
   interface-state changes.
3. **Hardware Monitor** — complete. Native power-source, thermal and
   sleep/wake state events.
4. **Device Monitor** — complete. Native camera and microphone device
   availability and connection state.
5. **Service Monitor** — complete. Native Ollama GUI application lifecycle
   events through `NSWorkspace`.
6. **AI Monitor** — complete. Native Ollama local-model inventory changes.
   It observes and publishes state only; it does not select models, send
   prompts, start inference or make decisions.
7. **MacOSAdapter integration** — complete. An explicit filesystem-path
   input, one shared EventBus, coordinated monitor lifecycle and a
   platform-neutral event subscription.

### Device Monitor scope

Devices are distinct from system hardware in ALL-is-One:

- **Devices:** camera, microphone, speakers, display, keyboard, trackpad and
  external USB or audio devices.
- **Hardware:** CPU, memory, storage, battery, power and system sensors.

The first Device Monitor observes availability, connection and disconnection;
it does not capture audio/video or inspect whether another application is using
the camera or microphone.

### Sprint completion criteria

The sprint is complete only when `MacOSAdapter` can:

- provide a Discovery snapshot;
- start and stop every implemented macOS event source;
- publish all platform events through the platform-neutral `EventBus`;
- expose no macOS-specific API to the future Core;
- pass a focused test for each event source and a final adapter integration
  test.

### Permission rule

Start with the least-privileged, read-only macOS API. Do not request broad or
permanent access by default. If an event source needs a macOS permission,
entitlement, administrator access or Full Disk Access, state the exact source,
scope and reason before asking the user to grant it. The user grants macOS
permissions in the system interface; the implementation then verifies the
result.

## Completed and verified

### macOS Discovery

`Platform/macOS/discovery.py` creates a read-only snapshot with these sections:

- identity and platform;
- CPU, memory and swap information;
- Python, installed packages and applications;
- runtime and filesystem information;
- network interfaces;
- Ollama availability and discovered models;
- battery and temperature data where macOS permits access.

The Discovery tolerates unavailable or permission-restricted optional system
values and returns `None` for them instead of failing the whole snapshot.

### Platform events and EventBus

`PlatformEvent` is the only event object exchanged from Platform toward the
Core. Its stable fields are `id`, `timestamp`, `source`, `category`, `type`,
`severity`, `payload` and `metadata`.

`EventBus` is platform-neutral. A Monitor publishes to it and never calls the
Core directly.

### macOS filesystem Monitor

`Platform/macOS/monitor.py` uses macOS `kqueue` directly, with no polling loop
and no external monitoring package. It listens only to paths supplied when
creating `MacOSMonitor`. A native change notification and clean shutdown were
verified locally.

### macOS Process Monitor

`Platform/macOS/process_monitor.py` receives user-facing application launch
and termination notifications from a small native Swift helper using
`NSWorkspace`. It publishes `process.application_launched` and
`process.application_terminated` `PlatformEvent` values through the EventBus.
It has no external Python dependency and needs no special macOS permission.

Native startup, shutdown and a real application-launch event were verified
locally. It intentionally does not monitor background processes; full-system
process monitoring through Endpoint Security is deferred.

### macOS Network Monitor

`Platform/macOS/network_monitor.py` receives network path updates from a small
native Swift helper using `NWPathMonitor`. It publishes `network.path_changed`
events containing path availability, active interface types, IPv4/IPv6/DNS
capabilities and constrained/expensive-path state. It does not inspect packets,
traffic content or remote destinations.

Native startup, shutdown and the initial network-path event were verified
locally. It needs no special macOS permission.

### macOS Hardware Monitor

`Platform/macOS/hardware_monitor.py` receives read-only power-source changes
from IOKit, thermal-state changes from `ProcessInfo`, and sleep/wake events
from `NSWorkspace`. It publishes `hardware.power_state_changed`,
`hardware.thermal_state_changed`, `hardware.system_will_sleep` and
`hardware.system_did_wake` events.

It does not control power settings, fans or any hardware device. Native
startup, shutdown and the initial power-state event were verified locally. It
needs no special macOS permission.

### macOS Device Monitor

`Platform/macOS/device_monitor.py` receives camera and microphone device
availability and connection changes from a native AVFoundation Swift helper.
It publishes `device.available`, `device.connected`, `device.disconnected` and
`device.capture_access_status` events. It never creates a capture session and
does not record audio or video.

macOS camera and microphone permission is required to enumerate the protected
built-in devices. Permission is requested only through the monitor's explicit
`request_access` mode, never during normal monitor startup. Device access and
the built-in FaceTime HD camera and MacBook Air microphone were verified
locally.

### macOS Service Monitor

`Platform/macOS/service_monitor.py` receives Ollama GUI application launch and
termination events from a native Swift helper using `NSWorkspace`. It publishes
`service.application_launched` and `service.application_terminated`
`PlatformEvent` values through the EventBus.

The monitor is event-driven and does not poll `localhost:11434` or process
lists. `ollama serve` started independently from a terminal is intentionally
outside this first version's scope; complete detection of arbitrary background
processes requires the separately deferred Endpoint Security capability. The
Discovery snapshot remains responsible for the one-time `installed` and
`service_available` Ollama state.

Native startup and shutdown, the Swift helper compilation, and event
normalisation were verified locally. Ollama is installed as a command-line
tool on this development Mac but its GUI application is not installed, so a
live GUI lifecycle event cannot be exercised here.

### macOS AI Monitor

`Platform/macOS/ai_monitor.py` observes the Ollama local model-manifest store
through native `kqueue` events. It publishes `ai.models_changed` events with
the added, removed and current local model names. The payload contains
`provider: "ollama"`, so its event contract is not tied to one provider even
though the first native source is Ollama's model store.

It does not start Ollama, prompt a model, inspect model content or perform
inference. Event normalisation and a real native manifest-store change were
verified locally using an isolated temporary model store. The installed local
Ollama manifests were also read successfully: `gemma3:4b` and `qwen2.5:3b`.

### macOS Adapter integration

`Platform/macOS/adapter.py` creates every implemented monitor and forwards
their events to one shared, platform-neutral EventBus. Its
`subscribe_events()` method is the future Core-facing event subscription; the
Core does not receive any macOS monitor object.

`filesystem_watch_paths` is an explicit constructor input and defaults to no
paths. The adapter never chooses or embeds a personal directory. It starts
monitors in order, stops them in reverse order, and stops monitors that it
started during a failed startup attempt. The complete native adapter startup
and shutdown sequence was verified locally with an isolated filesystem path.

## Known current boundaries

- Filesystem, user-application process, network-path, hardware-state,
  camera/microphone device, Ollama GUI service and Ollama local-model events
  are implemented.
- Filesystem monitoring remains inactive unless the adapter receives explicit
  `filesystem_watch_paths`.
- Independently launched background CLI processes, including `ollama serve`,
  remain outside the native monitor scope without Endpoint Security.
- Az Agent-réteg még nem indult el; a Core alaprétegei elkészültek.

## Completed sprint: Engine

The Engine builds and manages the runtime environment around the completed
macOS Platform Adapter. It coordinates lifecycle; it does not contain Core
logic or interpret platform data.

### Engine delivered scope

1. Load an optional local JSON configuration file into a validated
   `EngineConfig` object.
2. Initialise standard-library logging.
3. Recognise macOS and directly create `MacOSAdapter`; do not introduce a
   multi-platform Factory in this sprint.
4. Create an `EngineRuntime` containing the Platform adapter and Discovery
   snapshot, with a platform-neutral event subscription available to the
   future Core.
5. Manage `CREATED`, `STARTING`, `READY`, `STOPPING`, `STOPPED` and `FAILED`
   lifecycle states, including startup rollback and explicit restart.
6. Provide a `main.py` entry point with `SIGINT` and `SIGTERM` graceful
   shutdown handling.
7. Verify configuration, lifecycle, rollback, restart and end-to-end startup
   with focused tests.

`ALL-is-One/config/engine.example.json` is versioned as a safe template.
The actual local `engine.json` is ignored by Git because it may contain
personal filesystem paths.

### Engine exclusions

Do not implement Core decision logic, memory, knowledge, AI-provider logic,
Skills, a scheduler, plugin loading, dependency-injection infrastructure,
automatic restart policy, Event Pipeline, deduplication, priority queues or
cross-device transport in this sprint.

### Engine

`Engine/config.py` loads the optional local JSON configuration source into a
validated `EngineConfig`. The versioned `config/engine.example.json` contains
safe defaults; a real `config/engine.json` and local log files are excluded
from Git.

`Engine/engine.py` configures standard-library logging, directly constructs
the macOS adapter on macOS, collects Discovery, starts the Platform monitors
and exposes `EngineRuntime`. It implements `CREATED`, `STARTING`, `READY`,
`STOPPING`, `STOPPED` and `FAILED` states, startup rollback and explicit
restart. It does not automatically retry failures.

`main.py` is the standalone entry point. It accepts an optional `--config`
JSON path and handles `SIGINT` and `SIGTERM` by requesting a graceful Engine
shutdown. Unit tests cover configuration, runtime event forwarding, rollback,
explicit restart and shutdown requests. Native macOS startup/shutdown and the
`main.py` SIGTERM path were verified locally.

## Completed sprint 3.1: ALL-is-One Alkotmány v1.0

Az ALL-is-One legmagasabb szintű normarendszere véglegesítve és verziózva van:

- `Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md`;
- `Docs/Constitution/ALKOTMANYERTELMEZESI_ELVEK.md`;
- `Docs/Constitution/ALKOTMANYOS_FOGALOMTAR.md`.

Az Alkotmány v1.0 az identitás, felhasználói szuverenitás, adatvédelem,
helyi elsőbbség, jóváhagyás, identitásfolytonosság és dokumentációs hierarchia
irányadó elveit rögzíti. A Fogalomtár értelmez, az Alkotmányértelmezési elvek
pedig a hierarchia alkalmazását szabályozza; egyik sem írhatja felül az
Alkotmányt.

Működési szabályzatok, műszaki specifikációk és Skill-szabályzatok csak akkor
készülnek, amikor a megfelelő modulra valódi szükség van. Nem hozunk létre
üres szabályzatokat.

## Completed sprint 3.2: Core

The first Core implementation must be consistent with the ALL-is-One
Alkotmány v1.0. It receives an `EngineRuntime`, creates a read-only Capability
Registry from the Discovery snapshot and subscribes to platform-neutral events.
At this stage it records that an event arrived; it does not interpret the
event, choose an action or make a decision. The Engine starts the Platform
first, starts the Core after the runtime is available, then stops the Core
before the Platform.

### Core scope

1. `CoreRuntime` with the Engine runtime, constitutional document reference
   and Capability Registry.
2. `CoreState` lifecycle with startup rollback and clean shutdown.
3. Read-only Capability Registry built from Discovery.
4. Event subscription, transparent logging and minimal runtime telemetry.
5. `main.py` integration: Engine starts first, Core becomes ready next, and
   shutdown occurs in reverse order.
6. Unit and native Engine–Core integration tests.

### Core result

`Core/core.py` implements the initial constitutional Core lifecycle. It loads
the canonical Constitution document as a versioned, content-digested runtime
reference; this is a reference only, not an alternate source of constitutional
rules. `Core/capability_registry.py` maps the Discovery snapshot into a
read-only registry. The Core subscribes only through `EngineRuntime` and its
telemetry remains in-memory: received event count and the last received event.

`main.py` is now the composition root for the complete first runtime chain:
`Engine -> MacOSAdapter -> EventBus -> Core`. On shutdown it uses the reverse
order: `Core -> Engine -> MacOSAdapter`.

### Core exclusions

Do not implement decision-making, Memory, Knowledge, Language Manager, Skill
Manager, provider logic, Agent logic, an internal EventBus, Service Registry,
automatic action execution, user profiles, Personal Constitution or Soul
behaviour in this sprint. These require separate, constitution-aligned scopes.

## Completed sprint 3.3: Core decision preparation and approval boundary

The Core will turn a platform event or an explicit user request into a
deterministic, explainable decision proposal. It will not execute an action,
contact an external provider, or persist an audit record in this sprint.

### Target flow

`PlatformEvent / UserRequest -> EvaluationRequest ->`
`Capability + Policy + Risk + Approval evaluation ->`
`CoreDecision -> ActionProposal or no proposal`

`PlatformEvent` remains an observation, not an implicit execution request. The
Core may convert it into an `EvaluationRequest` only when it needs assessment.
An `ActionProposal` is not an approved or executable command.

### Constitutional alignment

This sprint operationalises only the following parts of the Constitution:

- §10: insufficient information remains explicit rather than becoming a
  confident conclusion;
- §11 and §13: every decision has a status, a reason and an in-memory,
  inspectable trace;
- §12: declared significant impacts are marked as significant risk;
- §19: proposals affecting personal data, external systems, the physical
  environment, finances or irreversible outcomes require approval.

The sprint does not verify a person, grant approval, execute an action or
persist data. Those responsibilities require the later identity,
authorisation, execution and data-governance work.

### Result

`Core/decision.py` provides the deterministic request, decision, risk,
approval and action-proposal contracts. The default evaluators classify only
the declared action impact; they do not interpret content or use AI.
`Core/core.py` records each result in a per-run in-memory decision log and
exposes a read-only snapshot for inspection and tests.

Platform events remain facts. They are only assessed when code explicitly
creates an `EvaluationRequest` from them. Significant proposals are marked
`approval_required`; they are not approved, executed or converted into a
command.

### Delivered scope

1. Structured `EvaluationRequest`, with source, requested outcome, capability
   context, identifier and timestamp.
2. Deterministic `CoreDecision`, with status, short reason and constitutional
   reference.
3. Small, explicit Capability, Policy, Risk and Approval evaluators; no generic
   rule engine or plugin system.
4. A memory-only, testable decision log.
5. An `ActionProposal` contract that can only be created from a valid decision;
   no external execution.
6. Tests proving that significant actions require approval and that no
   executable command is issued without it.

### Explicit exclusions

Do not add an Event Normalizer, Event Pipeline, generic Rule Engine, plugin
system, `ApprovedAction`, `ExecutionCommand`, persistent audit storage, real
user identity verification, external actions, Skills or AI-provider calls.
`ApprovedAction` requires the identity and authorisation work planned for 3.4;
an executable command requires a later, separately authorised execution
sprint.

### Subsequent direction (not yet sprint commitments)

- **3.7:** encrypted local persistence and recovery execution;
- **3.8:** constitution-aligned AI-provider connection;
- **3.9:** one-turn AI Interaction Boundary;
- **3.10:** Skill Runtime and first read-only System Orientation Skill.

## Completed sprint 3.4: Identity and authorisation model

Sprint 3.4 establishes a runtime-only, device-independent model for owner and
family-user identity boundaries. It connects an external authentication result
to Core decision preparation without authenticating a person itself or storing
credentials, raw biometric data or location data.

### Scope

1. Initial owner identity and local user roles: owner, authorised adult, minor
   and unverified user.
2. Explicit identity-setup and recovery-plan state, without a recovery
   mechanism or persistent storage.
3. A separate authentication-assurance context, supplied by a future
   platform-native authenticator.
4. Role-, owner-boundary- and risk-based authorisation before Core evaluates a
   user action proposal.
5. A minor's significant action proposal stops at an adult-approval boundary.
6. Tests for unconfigured identity, insufficient assurance, owner-only scope,
   minor protection and recovery-plan visibility.

### Constitutional alignment

- §5: the system supports the user's sovereignty without becoming a family
  decision-maker;
- §6: no biometric, credential or location data is stored by this model;
- §12 and §19: significant actions demand higher assurance and remain subject
  to the existing approval boundary;
- §20: the owner identity is modelled independently from a device or operating
  system, while transfer and recovery mechanisms remain separate work.

### Explicit exclusions

Do not implement cryptographic keys, credential persistence, Face ID, voice or
other biometric integration, operating-system authentication, device identity,
VPN, location sharing, family-device linking, remote communication, ownership
transfer, inheritance or recovery execution. These require separately scoped
security, data-governance and platform work.

### Result

`Core/Identity/identity.py` now holds the runtime-only owner and family-user
model, recovery-plan state and role/assurance evaluator. The initial owner is
independent of an operating-system account; the current UUID-based model is a
local placeholder, not a cryptographic identity or persistent registration.

`EvaluationRequest` can carry an external `AuthenticationContext` and an
`AuthorizationRequirement`. Before policy evaluation, the Core checks identity
setup, registration, role, owner-only scope and required assurance. It returns
an explainable non-executing decision when the boundary is not met. The Core
still does not authenticate people, accept an approval or execute a command.

## Completed sprint 3.5: State, Memory and Knowledge foundations

Sprint 3.5 establishes a Core data model with three distinct record types:
`State` for observations, `Memory` for past context and `Knowledge` for sourced
general assertions. It adds data-minimisation, ownership, sensitivity,
retention and simple provenance boundaries before any durable personal memory
exists.

### Scope

1. Common record metadata: identifier, type, owner, source, creation time,
   sensitivity, retention and provenance.
2. Type-specific fields: observed validity for State, event time for Memory,
   source review and evidence confidence for Knowledge.
3. An in-memory record store with explicit add, read, query, delete and expiry
   boundaries.
4. A small access rule separating private, shared and system records without
   overriding other users' private data.
5. `Docs/DATA_AND_MEMORY_POLICY.md` as the first derived operational policy.
6. Tests for type separation, expiry, access boundaries, confidence and
   provenance.

### Explicit exclusions

Do not add disk or database persistence, encryption, key management, backup,
cloud synchronisation, automatic event-to-memory conversion, AI extraction,
semantic search, vector database, full provenance graph or a complete family
sharing system. Persistent personal memory waits for a separate cryptographic
identity and secure-storage sprint.

### Result

`Core/records.py` provides immutable in-memory `StateRecord`, `MemoryRecord`
and `KnowledgeRecord` contracts and a `RecordStore`. Every record carries
common ownership, source, sensitivity, retention and provenance metadata.
State validity is distinct from retention: an expired observation is not
presented as current, but its record is only removed according to retention.

The store separates private, shared and system access. The system owner cannot
automatically read another user's private record; shared records require a
registered, non-unverified user. `SESSION` records are cleared during Core
shutdown, and temporary records have explicit expiry. The store never writes
to disk.

`Docs/DATA_AND_MEMORY_POLICY.md` records the initial operating rules for
minimal data retention, record lifecycle, evidence confidence and simple
provenance.

## Completed sprint 3.6: Security Foundation

Sprint 3.6 establishes the Core trust model and the contracts needed for a
future cryptographic identity and key lifecycle. It does not generate or store
keys, authenticate a real person or connect to another device.

### Scope

1. Device-independent owner trust identity with one current owner and an
   extensible future owner-group shape.
2. Owner-root, device and data key roles represented as non-secret lifecycle
   references.
3. Device trust states: `TRUSTED`, `PROTECTED`, `LOST` and `REVOKED`.
4. Explicit, owner-driven device loss, revocation, registration and
   re-registration model.
5. Recovery-plan status and last-verification metadata without recovery
   material or execution.
6. Structured, later-signable security evidence for lifecycle actions.
7. `Docs/SECURITY_FOUNDATION_THREAT_MODEL.md` and focused tests.

### Constitutional alignment

- §5: trust restrictions preserve user sovereignty and do not create a central
  authority;
- §6: no credential, biometric, recovery secret or personal contact is stored;
- §13: lifecycle decisions have explicit evidence and reason boundaries;
- §19: protected or revoked devices cannot participate in sensitive approval
  paths;
- §20: device replacement is distinct from owner identity continuity.

### Explicit exclusions

Do not implement cryptographic primitives, actual key material, platform key
storage, device networking, biometric authentication, persistent audit logs,
encrypted persistence, backup, sync, cloud services, blocks or blockchains,
multi-owner signing, recovery execution, inheritance or command execution.

### Result

`Core/Identity/security.py` provides the in-memory Security Foundation. It
models one current owner identity, non-secret Owner Root / Device / Data key
references, device trust states and a recovery-plan readiness record. It does
not create a keypair, retain key material, contact a service or attach a device
to a network.

For significant Core proposals, authorisation is now followed by an explicit
security boundary. An unconfigured foundation returns
`security_setup_required`; a missing or unknown device returns
`device_trust_required`; and a `PROTECTED`, `LOST` or `REVOKED` device returns
`device_not_trusted`. Only a configured, `TRUSTED` device reaches the existing
approval-proposal boundary. Every lifecycle change has a reason and an ordered
in-memory evidence record, designed for a later signing implementation.

`Docs/SECURITY_FOUNDATION_THREAT_MODEL.md` describes the threat-model limits:
Protected Mode does not claim malware detection or undo past disclosure, and
loss is only an explicit owner-driven state transition. Focused tests cover the
trust lifecycle, non-secret reference chain, recovery-plan status and Core
integration.

## Architectural milestone: Core Architecture v0.1

The Core infrastructure established by Sprints 3.2–3.6 is recorded in
`Docs/CORE_ARCHITECTURE_v0.1.md`. It is an internal baseline, not a claim that
the Core or the product is feature-complete. It fixes the responsibility
boundaries for Runtime, decision preparation, identity and authorisation,
records and Security Foundation before persistent storage, AI providers and
Skills are introduced.

## Completed sprint 3.7: Encrypted local Storage foundation

Sprint 3.7 introduces the first persistent Storage Service. The Core handles
business records through a platform-neutral service boundary and does not know
the file format, encrypted payload or macOS Keychain mechanism.

### Delivered scope

1. `StorageService` with open, close, save, load, delete, query, expiry and
   status operations for Core records.
2. A first macOS encrypted-store adapter with a Keychain `Data Key`,
   AES-256-GCM authenticated encryption, a minimal self-identifying header and
   atomic same-directory file replacement.
3. Explicit `UNINITIALIZED`, `READY`, `PROTECTED` and `CLOSED` storage states.
4. Persistent-record restoration through the Core Storage boundary; Session
   records are rejected and expired Temporary records are removed.
5. Tests for encrypted round-trips, missing stores, missing keys, tampering,
   unsupported versions, interrupted writes, expiry and Core integration.

### Constitutional alignment

- §6: local records receive confidentiality and integrity protection without
  exposing user identity in the plaintext file header;
- §7: the first store is local-only and does not contact cloud or remote
  services;
- §13: storage status and failure reasons are explicit and testable;
- §20: the store format carries a non-personal identifier and is designed for
  later verified restoration rather than device-bound data loss.

### Protected Mode and recovery boundary

A modified, unreadable, unsupported or keyless store enters `PROTECTED` mode.
It is never overwritten, migrated, deleted or automatically repaired by this
sprint. The implementation supplies the encrypted store and Keychain-key
boundary required for future recovery, but does not yet export recovery
material, transfer ownership or restore an identity on another device.

### Explicit exclusions

Do not treat this as a backup, cloud-sync, multi-device or owner-transfer
solution. There is no automatic recovery, recovery phrase, portable recovery
bundle, remote vault, Secure Enclave requirement, biometric gate, complete
audit system or agent/Skill Storage capability implementation yet.

## Completed sprint 3.8: Local AI Provider Layer

Sprint 3.8 adds a narrow, platform-neutral Core boundary for explicit model
requests. Its first implementation is a local Ollama adapter; it is a source
of model output only, not a decision-maker, agent or executor.

### Delivered scope

1. Immutable provider, model, request, response, availability and error
   contracts behind `AIProviderService`.
2. Explicit provider identifiers only: no model/provider selection, fallback
   or background discovery by the Core.
3. `LocalOllamaProvider` for `GET /api/tags` and non-streaming
   `POST /api/generate`, limited to an HTTP loopback endpoint.
4. Optional Core Runtime provider-service reference and explicit
   `Core.generate_ai()` boundary.
5. Targeted tests with an isolated temporary loopback server for successful
   inventory/generation, unavailable service and rejected non-loopback URLs.

### Constitutional and data boundary

Provider output is ephemeral data. The Core does not automatically turn it
into a decision, action, task, Memory, Knowledge, State record, audit entry or
Storage write. The adapter has no code path for tools, Skills, filesystem or
network capabilities beyond its explicitly requested local Ollama HTTP call.

### Explicit exclusions

No remote or cloud provider, API key, model download/start/management,
conversation history, RAG, embeddings, tool calling, agent, Skill execution,
automatic provider choice or AI-controlled Core action belongs to Sprint 3.8.

## Completed sprint 3.9: AI Interaction Boundary

Sprint 3.9 adds a deliberately narrow, one-turn Core boundary between an
explicit user AI request and ephemeral provider output. The Core remains the
system owner; it can use AI as a service but does not become AI-driven.

### Delivered scope

1. `AIInteractionRequest` with explicit provider, model, user text and a
   descriptive purpose (`chat`, `summarize`, `explain`, `translate` or
   `analyze`). Purpose is metadata only in this version.
2. `AIInteractionResponse` with `success`, `timeout`,
   `provider_unavailable`, `model_not_found` or `invalid_response` status.
3. `content_origin = AI_GENERATED` on successful content, separate from both
   confidence and trust.
4. Explicit validation of provider availability, declared model inventory and
   returned response identity before content is exposed.
5. Optional local Ollama composition from a default-disabled, loopback-only
   Engine configuration. No provider is selected or started automatically.

### Data and execution boundary

Each interaction contains only its current user text. There is no session,
history, hidden Core context, Constitution, Discovery snapshot, record, file
or automatic prompt enrichment. The response is not a Core decision, command,
Memory, Knowledge, State record, audit log or Storage write. It cannot call a
tool, Skill, agent or external operation.

### Explicit exclusions

This is not yet a chat UI, conversation system, cloud provider integration,
API-key solution, persistent interaction history, RAG, attachment mechanism,
web search, tool calling, agent system or Task Orchestration service.

## Completed sprint 3.10: Skill Runtime and System Orientation

Sprint 3.10 establishes the first official Core capability. Skills are not
ambient functions: the Core invokes an explicitly composed, trusted Skill
through a platform-neutral runtime which validates its declared capabilities.

### Delivered scope

1. Immutable `SkillDescriptor`, `SkillRequest`, `SkillResult` and
   `SkillRuntime` contracts.
2. Manual composition only; no plugin loader, dynamic discovery, installation
   or automatic Skill selection.
3. Structured `skill_not_found`, `capability_unavailable` and `failed` result
   paths in addition to successful Skill output.
4. A first read-only `system.orientation` Skill reporting only verifiable
   CoreRuntime state: platform, Discovery-derived capabilities, Storage,
   Security, configured local AI provider/models, integrity implementation
   state and available Skill identifiers.
5. Default application composition includes only this one trusted Skill.

### Safety boundary

The Skill neither calls macOS APIs directly nor executes terminal commands. It
does not modify records, Storage, Security, configuration or platform state;
it does not run from AI output and it does not claim an unimplemented Integrity
Guard is healthy. Missing or unimplemented information remains explicit.

### Explicit exclusions

This is not a plugin system, tool-calling system, agent runtime, task system,
user interface, automatic skill router, Skill installer or external-action
framework. Writing or controlling Skills require a later, separately scoped
execution boundary.

## Completed sprint 3.11: Self Model Foundation

Sprint 3.11 establishes the Core's read-only, evidence-labelled technical
self-model. It describes the current runtime; it does not invent information,
persist a new data set or claim that the system is intact.

### Delivered scope

1. Immutable `SelfModelSnapshot` and `SelfModelEntry` contracts with explicit
   source, timezone-aware observation time and status.
2. Separate Identity, safe Configuration, Capabilities, Runtime State and
   Integrity views, plus a declared runtime component inventory.
3. Explicit `Core.inspect_self()` access in `READY` state only.
4. Safe configuration reporting without filesystem paths, keys, tokens,
   usernames or other personal configuration values.
5. System Orientation now reads its report exclusively from the Self Model
   rather than querying individual Runtime components itself.
6. Focused tests for unconfigured identity, unavailable configured AI,
   evidence labels, safe configuration and the non-persistent boundary.

### Integrity boundary

The Integrity view deliberately reports `not_implemented`. Sprint 3.11 does
not scan files, detect malware, create manifests, compare hashes, validate
signatures or repair anything automatically. Those are the separately scoped
Sprint 3.12 System Integrity Foundation responsibilities. Until then the
system must not describe itself as trusted, intact or verified.

### Explicit exclusions

There is no persistent Self Model store, personal configuration export,
filesystem scan, antivirus function, automatic repair, new network connection,
AI-derived runtime truth or user communication interface in this sprint.

## Completed sprint 3.12: System Integrity Foundation

Sprint 3.12 supplies the first local evidence layer for the Self Model. It
checks only explicitly managed ALL-is-One resources and describes the result;
it is neither an antivirus product nor an automatic remediation mechanism.

### Delivered scope

1. Versioned `integrity_manifest.json` containing the managed resource path,
   component and SHA-256 baseline digest without personal data.
2. Checks for Core, Engine, Platform, Skills, Interaction, `main.py`, the versioned example
   configuration, requirements and the Constitution. It excludes tests,
   `.venv`, logs, cache, user files and the rest of macOS.
3. Evidence per resource: project-relative path, expected and observed digest,
   observation time, technical status and explanation.
4. Explicit technical states: `baseline_match`, `modified`, `missing`,
   `unreadable`, `unknown` and `corrupted`.
5. Separate trust origin: an intact local manifest is `local`; a missing or
   malformed manifest is `unknown`. This sprint does not assert publisher or
   community trust.
6. Self Model and System Orientation now expose this structured Integrity
   evidence instead of the former `not_implemented` placeholder.

### Safety boundary

The service detects and explains differences only. It never deletes, repairs,
overwrites, downloads or labels a file as malware. A difference is evidence to
investigate, not proof of maliciousness. Signed release verification,
Protected Mode policy, automatic response and the Trust Network remain later,
separately scoped work.

## Deferred Core direction: sovereign identity, recovery and family access

The following principles were clarified after Sprint 3.3. They guide later
identity and authorisation work; they are not implemented by Sprint 3.3 and do
not by themselves open a new sprint.

### Owner identity and continuity

- The owner identity is independent of a particular device, operating system,
  installation or distribution model. Its continuity must be verifiable
  without requiring a central online authority.
- A first trusted initialisation creates the initial owner identity. An
  installer alone is not a permanent source of ownership truth.
- Devices and installations have replaceable device identities associated with
  the owner identity. Reinstallation, hardware replacement or migration does
  not itself constitute an owner change.
- The system can prove the continuity of an owner identity and authorised
  transfers. It does not claim to establish real-world legal ownership.
- Later implementation may use a cryptographically verifiable identity chain;
  the constitutional requirement remains technology-neutral.

### Recovery, transfer and inheritance

- Recovery planning is part of responsible ownership, not an exceptional
  support process. During initial setup the system must make the recovery state
  visible: configured or not configured.
- There is no safe automatic recovery of a lost owner identity. The system can
  offer a verifiable recovery path only when the owner has prepared one.
- Without a usable recovery plan, a new owner identity and a new continuity
  line may be created, but the original continuity cannot be asserted.
- Ownership transfer and inheritance require separately defined, verifiable
  procedures. Later options may include an owner-approved transfer, a
  predesignated successor or other lawful arrangements; no one mechanism is
  assumed to fit every situation.

### Family users and risk-based assurance

- A future local user model distinguishes at least: owner, authorised adult,
  minor and unverified user. It is not identical to the operating-system user
  account.
- An authorised adult may act within their granted scope; the system does not
  become a family decision-maker. Owner-only operations remain separately
  protected, including constitutional change, ownership transfer, user
  administration, significant data export and enabling remote access.
- A minor or insufficiently identified initiator requires an authorised adult's
  approval for legally, financially, physically or otherwise significant
  proposals.
- Required assurance depends on action risk. Future authenticators may be
  platform-native or otherwise appropriate, but ALL-is-One must not assume that
  it stores raw biometric data.

### Optional family-device context and communication

- With explicit family permission, local-network presence, family-device
  connectivity and device location may help select an available approval or
  communication channel.
- Context is never authentication, proof of identity or a tracking mechanism.
- Encrypted family-device communication is a future optional capability. It
  belongs to a transport-independent Remote Access / communication Skill and
  must not create a mandatory VPN, cloud account or central service dependency.
- Biometrics, VPN integration, location sharing, device linking, remote
  communication and concrete recovery cryptography are outside Sprint 3.4
  unless a later sprint explicitly adopts them.

## Deferred Core direction: Observability and Policy Engine

These are later, likely 4.x-era Core capabilities. They are recorded here as
architectural directions only; they are not part of Sprint 3.7 and do not
authorise implementation work now.

### Observability

The future Core should be able to explain its own behaviour in a structured,
access-controlled and auditable way. A later Observability capability may link
a decision to the applicable policy, constitutional reference, input records,
evidence provenance, participating Skill and execution outcome where one
exists. It is more than application logging, but it must not become a channel
for retaining sensitive prompts, private records or credentials without an
explicit data-governance policy.

### Policy Engine

The current small PolicyEvaluator boundary may later evolve into a separate,
versioned Policy Engine. It can express owner-approved contextual operating
rules, for example time, household role, location context, network trust or
remote-access restrictions. Such a component must remain subordinate to the
Alkotmány, cannot bypass identity, security or approval boundaries, and must
produce explainable policy results. It must not be introduced as an implicit
rule system during another sprint.

## Future security direction: extended System Integrity / Self-Integrity Guard

Sprint 3.12 delivered the first local manifest and SHA-256 baseline check. The
following remains later Security Hardening work, still not a malware scanner:
recognising whether the managed runtime matches a signed or independently
verifiable release state.

### Scope and operating boundary

- The first scope is limited to ALL-is-One-managed code, release metadata,
  configuration schemas, installed Skill packages and other explicitly
  designated critical runtime resources.
- The Guard verifies logical trust objects rather than treating every file as
  an isolated security decision. A future signed or otherwise verifiable
  manifest can describe an object such as Core, Engine, Platform, Security,
  Storage, Identity, Decision, Runtime or a Skill, together with its expected
  components, version, dependencies and integrity identifiers.
- Startup checks and explicit filesystem change events can then report a trust
  object as trusted, locally modified, unknown, corrupted, missing or
  unreadable. `locally modified` is a meaningful, non-alarm state for a
  consciously accepted owner or development change; it is distinct from a
  verified release state.
- An integrity difference is evidence to investigate, not proof that a file is
  malware. The system must not automatically delete, repair, overwrite or
  publicly label a file as malicious.
- A critical integrity failure may later yield a transparent Security event or
  a constrained `PROTECTED` operating state, subject to the applicable policy
  and owner approval boundaries.

### Release provenance and independent verification

The later Decentralised Trust and Update Network can publish signed release
manifests which this local guard compares with its installed trust objects.
An integrity state must remain objectively verifiable: publisher identity,
manifest, version and integrity evidence may be shown, but the system must not
create an automatic social reputation or claim that a release is morally good.
Future independent reviews or verifications may be recorded as evidence about
an identifiable release, not as an authority over the owner's local system.

### Explicit exclusions

The capability does not imply unrestricted scanning of macOS, monitoring every
personal directory, antivirus classification, endpoint detection and response,
automatic remediation, or new macOS permissions. The existing filesystem
monitor continues to observe only explicitly configured paths. Broader system
coverage, if ever needed, requires a separately scoped platform and privacy
decision.

## Deferred Core direction: Agent & Task Orchestration / Secure Execution

This is a later direction, after a Skill Runtime and an explicit execution
boundary exist. It is not part of Sprint 3.7 and does not authorise an agent,
sandbox or execution implementation now.

### Core-owned task lifecycle

The Core owns a task from receipt through allocation, tracking, result review,
user delivery and closure. An AI model, agent, Skill or external service never
owns the task; it only receives a limited, revocable assignment within that
lifecycle. The Core remains responsible for the task state, applicable
authorisation and security boundaries, retries or reassignment where later
policies permit them, and the resulting audit record.

Normal user-facing status remains simple: request received, work in progress,
and completed or unable to complete. Agent identity, intermediate checks and
other implementation detail belong only to an explicitly enabled developer or
diagnostic view.

### Capability and execution boundary

Agents must not receive ambient access to the system, Core, Security
Foundation, key lifecycle or other users' private records. They receive only
the least-privileged capability required for a specific assignment. A future
executor, not the agent itself, must enforce that capability at the actual
filesystem, network, data or platform-operation boundary.

Capabilities are subject to identity, authorisation, security, policy and
approval requirements. An agent's output remains untrusted until the Core has
evaluated it through the applicable boundary.

### Isolated work and approval binding

For change-producing work, a future agent should operate in an isolated
workspace or sandbox rather than directly in a live environment. It produces a
reviewable result such as a diff, action plan or generated artifact. The Core
then validates the result and requests any required approval before promotion
or execution.

The approval must bind to the reviewed result, for example through a stable
integrity identifier of the diff or action plan, so that a different result
cannot replace it after review. The exact sandbox, integrity and signing
technology is intentionally undecided.

### Future multi-agent review

Complex work may later use independent specialist assignments, such as
developer, security and review agents. This is an optional verification
pattern, not a source of authority: all assignments and their results remain
within the Core-owned task lifecycle and cannot bypass constitutional or
approval boundaries.

## Deferred direction: Decentralised Trust and Update Network

This is a later update-discovery and trust direction. It is not a current Core
service and must not create an uncontrolled permanent connection between
individual ALL-is-One instances. The first planned validation network is a
permissioned, replicated Trust ledger formed by Gábor's authenticated macOS,
Windows and Linux instances. This ledger is distinct from a public
cryptocurrency network.

### Purpose

A significant public release may publish a minimal, independently verifiable
manifest. Relevant releases include Core versions, Skills, capabilities,
Constitution versions and security advisories. A local ALL-is-One can discover
that such a release exists without revealing its private records, active
tasks, location, owner identity or operational state.

The manifest contains only the information needed to discover and verify the
release:

- version and release type;
- publisher identity reference and digital signature;
- content hash or other integrity identifier;
- short non-sensitive description;
- compatibility requirements;
- reference to the detailed, separately retrievable source.

The registry does not hold the full content by default. A user-controlled
local instance chooses whether to retrieve, compare or install a release.

### Trust-ledger boundary

The architectural requirement is a decentralised, independently verifiable,
hash-linked and signed trust record. The home test network will implement this
as a permissioned blockchain-style replicated ledger. The original
Constitution v1.0 remains the immutable canonical root; every modification is
a derivative and cannot replace the root. Network verification records origin
and continuity but never means adoption. No instance may apply another
derivative without its own owner's fresh explicit authentication. No personal
data, private key or full private Constitution content may be published in the
trust record.

Community review may publish principle-specific percentages, uncertainty and
critical objections. A majority cannot rewrite the canonical root, grant a
derivative canonical status or force local adoption. The detailed model is
defined in `Docs/CONSTITUTION_DERIVATIVE_TRUST_MODEL.md`.

### Constitution and release comparison

A local ALL-is-One may compare a proposed Constitution version or release
manifest with a known base version and produce an advisory analysis. It can
identify changed provisions, compatibility effects, security-relevant changes,
the degree of declared philosophical divergence and the availability of
independent reviews.

The analysis is not an objective moral verdict and does not rank persons or
individual ALL-is-One instances as good or bad. It evaluates an identifiable
release or modification and remains advisory: the owner decides whether to
retrieve, trust, install or reject it.

### Capability discovery

The same manifest model may later describe what a release or Skill declares it
can do, which Core versions it supports, whether its signature is valid and
which security or constitutional constraints apply. Capability discovery never
authorises installation or execution by itself; those require the applicable
Core security, policy and approval boundaries.

## Working rules

- One sprint has one goal.
- Finish and verify the current goal before moving on.
- Do not redesign architecture during implementation.
- Do not pre-optimise or add future-only mechanisms.
- Record future ideas in `PLATFORM_ARCHITECTURE.md`; do not implement them
  unless a later sprint explicitly chooses them.

## Verification commands

Run from `ALL-is-One/`:

```bash
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_discovery import test_discovery_returns_complete_snapshot; test_discovery_returns_complete_snapshot()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_monitor import test_event_bus_delivers_normalized_events; test_event_bus_delivers_normalized_events()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_macos_adapter import test_adapter_forwards_monitor_events_to_one_platform_neutral_subscription; test_adapter_forwards_monitor_events_to_one_platform_neutral_subscription()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_core import test_core_builds_constitution_aligned_runtime_and_capabilities; test_core_builds_constitution_aligned_runtime_and_capabilities()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_core import test_significant_request_requires_approval_and_never_becomes_a_command; test_significant_request_requires_approval_and_never_becomes_a_command()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_core import test_minor_significant_request_requires_an_authorised_adult; test_minor_significant_request_requires_an_authorised_adult()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_records import test_private_shared_and_system_records_have_separate_access_boundaries; test_private_shared_and_system_records_have_separate_access_boundaries()"
```

The native kqueue check creates a temporary directory, subscribes a
`MacOSMonitor`, writes one temporary file, then verifies delivery and clean
shutdown. It is not yet stored as an automated test file.
## Kanonikus projektzárás — 2026-08-01

- A Dashboard fejlesztői forrása továbbra is a
  `Visual/Dashboard-Shell/Prototype`; a Presentation-példány külön Alpha
  Gateway-huzalozását az egyirányú szinkron nem írja felül.
- A Dashboard chat bezárása után külön fejlécgombbal nyitható vissza; a
  fejlesztői PREVIEW és a Presentation buildje egyaránt ellenőrzött.
- A Blender orbitális master, forrásmanifest, építőszkript és kalibrációs
  képek kanonikus vizuális munkaként kerülnek verziózásra. A manifestben lévő
  SHA-256 megegyezik a master fájllal.
- A macOS Keychain-helper natív, felhasználói cache-ből újrahasznált futtatási
  útra állt át. Az automata teszt igazolja az egyszeri fordítást; a meglévő
  Keychain-bejegyzés első natív hozzáférésének interaktív macOS-jóváhagyása az
  élő Alpha-átvétel része marad.
- A `dist/` helyi, újraépíthető Developer Alpha termék, nem kanonikus forrás és
  nem kerül Gitbe.

Az `INTERACTION 5.31` első csatornafüggetlen sajátfelület-vezérlési alapja
elkészült. Az írás, diktálás, beszélgetés, Widget és Dashboard ugyanazon
allowlistes Core-validáción kérhet ismert felület-, funkcióablak- vagy
kommunikációsmód-utasítást. Az eredmény csak Presentation-utasítás,
`grants_authority: false` jelöléssel: nem hajt végre DOM-, ablakkezelő-, fájl-,
alkalmazás- vagy rendszerhívást. Koordináta, méret, dokkolás, security-intent,
tetszőleges cél és hitelesítetlen remote csatorna elutasított. A Dashboard
oldali alkalmazás és eredmény-visszajelzés külön következő integrációs lépés.

Az `INTERACTION 5.32` ehhez korrelált, payloadmentes outcome-szerződést ad.
Az ALL-is-One csak exact instruction ID, intent és target egyezés után
fogadhatja el, hogy a Presentation alkalmazta, elutasította vagy hibával
lezárta a felületi utasítást. A megerősítést igénylő elrendezés-visszaállítás
nem jelenthető alkalmazottnak a megerősítés előtt. A tényleges vizuális
utasításalkalmazás továbbra is külön Dashboard-integráció.

Az `INTERACTION 5.33` létrehozta a kettő közötti tokenvédett Alpha Gateway-
kapcsolatot. A Core a függő sajátfelület-utasítást korlátozott memóriában
nyilvántartja, csak exact ID/intent/target egyezésű Presentation-outcome-ot
fogad el, majd az utasítást elfogyasztja. Az outcome nem ismételhető meg és
nem válik rendszer-műveleti bizonyítékká. A tényleges Dashboard-állapotváltozás
az `INTERACTION 5.34` külön Presentation-bekötése marad.

Az `INTERACTION 5.34` a Core-validált utasítást már alkalmazza a Developer
Alpha Presentation saját állapotára, és az eredményt automatikusan visszaküldi
az 5.33 outcome-végpontjára. A felület, ismert ablak, mentett elrendezés és
kommunikációs mód allowlistes; nincs koordináta-, platform- vagy rendszerjog.
A `layout.reset` továbbra is csak `confirmation_required` eredményt ad, ezért
a tényleges megerősítés és elfogyasztás az 5.35 külön feladata.

Az `INTERACTION 5.35` lezárja ezt a kört. A `confirmation_required` outcome
nem fogyasztja el idő előtt a függő utasítást. A Dashboard látható megerősítő
ablaka külön, tokenvédett végponton kéri ugyanannak az instruction ID-nak a
megerősítését; a Core csak az ismert, még élő utasítást emeli `ready`
állapotba. Az alkalmazott vagy elutasított végkimenetel után az utasítás
elfogy, ezért nem játszható vissza. Ez továbbra is kizárólag Presentation-
állapotot módosít, rendszer- vagy platformjogot nem ad.

Az `INTERACTION 5.36` a megszakítási ágat is teljessé teszi. A Dashboard
„Mégse” döntése nem pusztán eltünteti a modalt: indokolt `rejected` outcome-ot
küld ugyanarra az instruction ID-ra, ezért a Core a függő utasítást végleg
elfogyasztja. Ha a visszajelzés nem ér célba, a modal és a helyi függő állapot
megmarad, így a Presentation nem mutat hamis lezárást. Elutasításkor semmilyen
Dashboard- vagy rendszerállapot nem változik.

Az `INTERACTION 5.37` a megerősítés munkameneti életciklusát stabilizálja. A
Core tokenvédett, read-only státuszválasza csak az instruction ID-t, a
hátralévő időt és a már validált Presentation-utasítást adja vissza; új
authorityt nem képez. A Dashboard `sessionStorage` segítségével újratöltés
után ellenőrzi és helyreállítja a még élő modalt, a lezárt vagy lejárt kérést
pedig magyar visszajelzéssel eltávolítja. Feldolgozás közben mindkét döntési
gomb zárolt, ezért a párhuzamos jóváhagyás és elutasítás nem indítható el.

A `PLATFORM 1.11` létrehozta a natív macOS friss-hitelesítési végrehajtási
hidat. A Core csak saját, még élő high-risk challenge-ét engedi át a
Platformnak. A Swift helper a `deviceOwnerAuthentication` policy rendszerablakát
használja, így a macOS választhat Touch ID-t, Apple Watchot vagy felhasználói
jelszót; ezek egyikét sem olvassa vagy tárolja az ALL-is-One. Siker esetén
csak UUID-alapú, rövid életű, platform-, alany-, művelet- és challenge-kötött
evidence tér vissza. Az automata tesztek nem nyitottak rendszerablakot; az élő
személyes macOS-rendszerablak validáció 2026-08-03-án sikeres volt. A kapott
opaque evidence művelet-, challenge- és alanykötése igazolt, tényleges
élettartama 116 másodperc volt. A megszakítási ág külön személyes próba marad.

Az `INTERACTION 5.6-W` Windows Action Review átvéve. Az Explorer-megmutatás,
dokumentumnyitás és Discovery-igazolt alkalmazásindítás a közös Core
egyszer használatos jóváhagyási láncát használja; a Windows Dashboard
catalog/propose/approve végpontok tokenvédettek. A W3 Windows fájllétrehozási
és másolási sprint megnyitható, de csak friss közös `main` alapból.

A Dashboard-Codi 2026-08-03-i átadása integrációra elfogadva: az angol
lokalizáció bővült, a modális és menüfókusz kezelése, a billentyűzetes
ablakrendezés, az opcionális gyorsbillentyű-súgó és a vizuális regressziós
tesztváz elkészült. A lint, production build és 2 renderelési teszt sikeres.
A HU desktop, HU mobil és EN desktop statikus snapshotkép elkészült és
vizuálisan ellenőrzött; a teljes képernyő- és állapotmátrix még nem végleges
baseline. A Blender-munkasáv változatlanul külön marad.

Az `INTERACTION 5.38 — Developer Alpha Dictation Draft Gateway` Core-oldali
alapja elkészült. A Dashboard-token nélkül minden diktálási végpont tiltott.
Aktív helyi tulajdonosi kontextus és külön medium-policy javaslat/jóváhagyás
után pontosan egy natív macOS átírás indulhat. A visszatérő átirat kizárólag
szerkeszthető, `sent: false` helyi piszkozat: nem kerül a végrehajtási auditba,
Memoryba vagy automatikus üzenetküldésbe. Sikertelen felismerés nem hoz létre
piszkozatot. A Dashboard és a widget diktálási módja már ezen a Gatewayen
keresztül készíti elő a javaslatot, külön gombbal indítja az egyszeri felismerést,
majd az átiratot a felhasználó által szerkeszthető üzenetmezőbe helyezi. A
Presentation lintje, production buildje és 2/2 renderelési tesztje sikeres; a
személyes macOS diktálási próba az A.7 hátralévő acceptance-kapuja.

Az `INTERACTION 5.39 — Developer Alpha Voice Session Gateway` életciklus-
integrációja elkészült. A Core egyszerre egy, tulajdonosi helyi kontextushoz
kötött, legfeljebb egyórás munkamenetet kezel `prepared`, `active`, `paused`,
`stopped` vagy `expired` állapotban. A Dashboard és a widget ugyanazt a
munkamenetet készíti elő és vezérli; nem hoznak létre párhuzamos beszélgetést.
A Gateway nem rögzít hangot és nem tárol átiratot. A natív folyamatos
hangbevitel, az átírás és a későbbi beszélőazonosítás külön integrációs kapu
marad. A célzott Core- és tokenvédett HTTP-tesztek, a Dashboard lintje,
production buildje és 2/2 renderelési tesztje sikeres.

Az `INTERACTION 5.40 — Ephemeral Voice Capture Port` elválasztja a Core
hangmunkamenetét a későbbi natív rögzítőtől. A platformadapter csak aktív
munkamenetben indítható; a pause, resume és stop kötelezően követi a Core
állapotát. Az átmeneti átirati szegmensek tokenvédett, fogyasztó jellegű
végponton egyszer olvashatók, nem kerülnek auditba vagy Memoryba. Fake
capture adapterrel az életciklus és az egyszeri kiolvasás igazolt. Ezen a
sprintszinten a valós Swift adapter még külön integrációs kapu volt; ezt az
alábbi `PLATFORM 1.12 / INTERACTION 5.41` teljesíti.

A `PLATFORM 1.12 / INTERACTION 5.41 — macOS Continuous Voice Loop` beköti a
natív Speech/AVFoundation felismerőt a capture port mögé. Az aktív
hangmunkamenet szegmensenként átmeneti átiratot ad a Dashboardnak vagy a
widgetnek; az éppen látható felület továbbítja azt a közös Core-intent úton.
A válasz ugyanabban a chatben megjelenik, majd a Core által jóváhagyott macOS
hang felolvassa. A rendszer a felolvasás előtt szünetelteti a mikrofont, és
csak akkor folytatja, ha a munkamenetet közben nem állították le. Nincs
hangfájl, tartós átirat, háttérfigyelés vagy beszélőazonosítás. A személyes
Alpha-próba és a későbbi hangmintás jogosultságkezelés külön acceptance-kapu.

A 2026-08-03-i Dashboard Visual átvétel lezárta a „Hang és beszéd”
beállítási felület első Alpha-integrációját. A kanonikus Visual prototípus
külön magyar és angol válaszhangot, beszédsebességet, hangmagasságot,
hangerőt, automatikus felolvasást, beszéd közbeni megszakítást és opcionális
rendszerművelet-bemondást tárol a helyi személyes profilban. Az Alpha
Presentation nem statikus mintalistát használ: a Core Gateway élő macOS
hangkatalógusát tölti be, a hangminta gomb pedig a jóváhagyott helyi
felolvasó végpontot hívja. A sebesség-, hangmagasság- és hangerőértékek már
kanonikusan mentődnek; natív alkalmazásuk a következő adapterlépés feladata.
Az átvételkor mindkét Dashboard lintje, production buildje és 2/2
renderelési tesztje sikeres volt. A Visual regressziós mátrix 18 futásából
16 sikeres, a két érintőprofilos hover-próba dokumentáltan kihagyott. A
Blender-master és minden Blender-segédanyag ebből az átvételből kimaradt.

Az `INTERACTION 5.42 / PLATFORM 1.13 — Persistent Speech Profile Binding`
a Dashboard és a widget közös, helyben mentett hangprofilját a Core által
jóváhagyott macOS felolvasási művelethez köti. A kiválasztott magyar vagy
angol hang, a 80–260 szó/perces sebesség, a 0–100 közötti hangmagasság és
hangerő minden felolvasáskor explicit, tartományellenőrzött paraméterként
kerül az egyszer használatos Operation Contractba. A beszélgetési mód mindig
hangos választ ad; az írott és diktált válaszok automatikus felolvasása a
helyi profilban külön kapcsolható. A `say` adapter a sebességet és a macOS
helyi szintetizátor hangmagasság-/hangerő-parancsait alkalmazza. A
„megszakítás saját beszédnél” beállítás menthető, de csak a későbbi duplex,
visszhangszűrt adapterrel válik végrehajthatóvá; a jelenlegi biztonságos
fél-duplex működés felolvasás közben szünetelteti a mikrofont.

Az `INTERACTION 5.43 — Interruptible Local Readback Foundation` a macOS
felolvasást nem blokkoló, kizárólag az ALL-is-One által indított folyamattá
alakítja. Új felolvasás előtt az előző helyi folyamat leáll, és a tokenvédett
Dashboard Gateway külön stop-végpontja bármikor megszakíthatja. A
hangmunkamenet Leállítás művelete a Dashboardon és a widgeten előbb ezt a
felolvasást állítja meg, majd zárja le a Core hangmunkamenetet. Ez nem használ
globális folyamatleállítást, nem érint más alkalmazást és nem ad új
rendszerjogot. A beszéd által automatikusan kiváltott megszakítás továbbra is
a későbbi duplex/visszhangszűrt adapter acceptance-kapuja.

Az `INTERACTION 5.44 — Safe System Action Announcements` működővé teszi a
helyi hangprofil „Rendszerműveletek bemondása” kapcsolóját. A Dashboard csak
előre meghatározott, lokalizált állapotmondatokat olvashat fel: jóváhagyás
szükséges, felületi művelet kész vagy sikertelen, művelet megszakítva, illetve
jóváhagyott macOS-művelet befejeződött. A bemondás szándékosan nem tartalmaz
fájlnevet, útvonalat, parancsot, üzenetszöveget, döntésazonosítót vagy
hitelesítési adatot. Kikapcsolt profilkapcsolónál nem indul hang.

A `COGNITION 20.30 — Capability and Knowledge Graph Contract` tervezési
alapja elkészült. A későbbi „Memória és tudás” Dashboard-ablak három külön
read-only hálót mutathat: képesség, ellenőrzött tudás és felhasználó által
kontrollált memória. Minden csomópont és kapcsolat eredet-, állapot-,
bizonyosság- és jogosultságjelölt; a Dashboard nem találhat ki kapcsolatot,
nem tanulhat és nem aktiválhat képességet. Dashboard-Codi külön PREVIEW-
handoffot kapott, Core-huzalozás és hamis Memory-backend nélkül.

A `COGNITION 20.30` technikai foundation ezt követően elkészült. A Core a
Self Model, Capability Registry, Skill Runtime, Integration Catalog,
Operation Contract és Policy ellenőrzött metaadataiból determinisztikus
`capability_knowledge_graph_snapshot.v1` pillanatképet állít össze. A
capability-detail mezők, útvonalak, credentialek, üzenetek, átiratok és
rekordpayloadok nem kerülnek a kimenetbe. A read-only végpont kizárólag
Dashboard-session tokennel érhető el; a Presentation worker és a típusos
Dashboard Gateway már át tudja venni, de a vizuális gráf bekötése külön
Dashboard-Codi átadás marad. Négy közvetlen Core-célteszt, a tokenvédett
loopback Gateway-próba, a Dashboard production build és 2/2 renderelési
teszt sikeres.

A `PLATFORM 1.19 — Native Productivity Readiness` megnyitotta az M4 macOS
produktivitási csomagot. A közös Platform-szerződés és a natív Swift helper
prompt nélkül jelenti a Calendar, Reminders és Contacts jogosultsági állapotát,
valamint e három alkalmazás és a Mail helyi elérhetőségét. A snapshot
`reads_content=false` és `prompt_started=false` invariánst érvényesít: nem olvas
eseményt, emlékeztetőt, kontaktot vagy levelet, és nem kér új OS-engedélyt.
Az M4 régi, más sprintekkel ütköző számai kanonikusan `PLATFORM 1.19` és
`INTEGRATIONS 13.23–13.25` azonosítókra módosultak.

Az `INTEGRATIONS 13.23 — Bounded macOS Calendar Read` létrehozta az első szűk
naptáradat-határt. A Core-szerződés egy exact, legfeljebb 31 napos időablakot,
legfeljebb 100 eredményt és már engedélyezett natív jogosultsági állapotot köt
az egyszer használatos jóváhagyáshoz. A Swift adapter újra ellenőrzi az
engedélyt, de nem kér hozzáférést. Az események átmeneti eredmények, és személyes
tartalmuk nem kerül a Core végrehajtási auditjába. Élő naptáradat-próba nem volt.

Az `INTEGRATIONS 13.24 — Approved macOS Calendar Event Creation` egyetlen,
külön jóváhagyott esemény natív mentési útját készítette el. A személyes mezők
ötperces, tulajdonoshoz kötött, egyszer fogyasztható Core-payloadban maradnak;
az audit csak payload-hash és -méret bizonyítékot tartalmaz. Az adapter a mentés
előtt újra ellenőrzi a Calendar jogosultságot, és elfogadja a macOS `write_only`
állapotát is. Résztvevő, ismétlődés és élő személyes próba nincs ebben a sprintben.

Az `INTEGRATIONS 13.25 — Version-bound macOS Calendar Lifecycle` technikai
alapja elkészült. A módosítás és törlés az olvasott esemény pontos EventKit-
azonosítójához és `lastModifiedDate` értékéhez kötött; a natív adapter közvetlenül
a művelet előtt újraellenőrzi az engedélyt és a verziót. A módosított esemény
tartalma tulajdonos-, esemény- és verziókötött, egyszer fogyasztható Core-
payload, ezért nem kerül a döntési vagy végrehajtási auditba. A módosítás
`medium`, a törlés `high` Policy-szintű, utóbbi pontos visszakérdezést és friss,
rövid életű platformhitelesítési bizonyítékot igényel. Az automatizált célkapu
sikeres; élő személyes naptárpróba nem történt, a kész Dashboardon futtatandó
elfogadás kanonikus rekordja `UT-017`.

Az `INTERACTION 5.47 — Continuous Dashboard Conversation Context` megszünteti
a Dashboard három- és a Widget négyüzenetes vizuális levágását. Mindkét felület
közös, legfeljebb 200 elemű, munkameneti és visszagörgethető előzményt használ,
valamint ugyanazt az átlátszatlan `conversation_id`-t küldi a Core-nak. A Core
legfeljebb húsz, összméretében is korlátozott korábbi üzenetet ad át a
kiválasztott AI-providernek, és ezt
külön `conversation_history` távoli adatklasszisként kezeli. A rövid
visszautalás az előzmény segítségével szűk intent-jelöltté alakítható, de a
provider továbbra sem hajthat végre műveletet. A „naptár → akkor nyisd meg”
regressziós próba a hitelesített alkalmazásnyitási útig sikeres.

Az `INTERACTION 5.48 — Explicit Remote Provider Session Consent` a korábbi
nyers `remote_transmission_denied` hiba helyett a Dashboardon és a Widgeten is
felhasználói kaput ad. Az első távoli üzenet, illetve a folyamatos Beszélgetés
mód indítása világosan jelzi, hogy a kiválasztott provider távoli, és egyszeri
munkamenet-engedélyt kér. Elfogadás után a Dashboard és a Widget ugyanazt a
`sessionStorage`-hoz kötött engedélyt használja; elutasításkor a kérés nem kerül
a Gatewayhez, és a beszélgetésben közérthető helyi állapot jelenik meg. Ez nem
tartós, nem rendszerközi és nem általános adatküldési felhatalmazás. A
kommunikációs és hang regresszió 87/87 sikeres, a Dashboard lintje, production
buildje és 2/2 renderelési tesztje sikeres; a felhasználói élmény személyes
Alpha-próbára vár.

Az `INTERACTION 5.49 — Live Operational Snapshot` az első valódi
Dashboard-monitoradatokat köti be. A Platform réteg minden lekéréskor új,
nem tartósított összesítést készít; a Core csak stabil allowlisten át adja
tovább a mérésazonosítót, státuszt, értéket, mértékegységet, forrást és
időbélyeget. A Monitorok ablak és a statikus Dashboard-sáv ugyanazt a
tíz másodpercenként frissített Core-snapshotot használja. Nincs folyamatnév,
hálózati cím, mount útvonal, személyes tartalom vagy történeti telemetria. A
nem elérhető akkumulátor- vagy hőmérsékletadat `unknown`; a felület nem gyárt
helyette szimulált számot. A macOS-, Windows- és Linux-adapter technikai
bekötése kész; a Mac személyes töltő-/hőmérséklet-/terheléspróba még külön
acceptance-kapu. A próba kanonikus rekordja `Docs/USER_TESTS.md#ut-013`,
állapota `HALASZTOTT`; csak a funkcionálisan kész Dashboard-verzión fut.

Az `INTERACTION 5.50 — Operational Capability Readiness` megszünteti az
Alpha Képességek ablak statikus PREVIEW-listáját. A Core a Platform
Discovery, Capability Registry, Skill Runtime, Integration Catalog,
Operation Contract és géppel olvasható fejlesztési érettség külön
bizonyítékaiból ad determinisztikus, payloadmentes állapotképet. Külön
jelzi az elérhető, jóváhagyással kérhető, OS-engedélyre vagy beállításra
váró, blokkolt, tervezett és más platformhoz tartozó elemeket. A végpont
Dashboard-tokenhez kötött, read-only, és nem ad végrehajtási jogot. A
személyes érthetőségi próba `UT-015` alatt a kész Dashboardig halasztott.

A `CORE 3.23 — Personal Acceptance Registry Foundation` létrehozta a külön,
kanonikus forrást annak rögzítésére, amit a hitelesített tulajdonos valós
környezetben ténylegesen megtapasztalt és elfogadott, feltételesen elfogadott,
elutasított vagy bizonyítékütközés miatt visszatartott. A rekord konkrét
platformhoz, buildhez, forrásrevízióhoz, témához és konfigurációhoz kötött,
nyolc tapasztalati dimenziót tartalmaz, és hozzáfűző: új próba nem írhatja át
a régit. Az ALL-is-One fejlesztési önismerete csak payloadmentes darabszámot és
döntéseloszlást olvas ebből. A nyilvántartás szándékosan üresen indul; korábbi
beszélgetésekből nem gyártottunk visszamenőleges személyes elfogadást.

A konszenzusos `CORE 3.22` migráció megszüntette a többértelmű `verified`
maturity értéket. A képességnyilvántartás most külön `readiness` és
`evidence_status` tengelyt használ; a System Orientation és a fejlesztési
önismeret is külön összesíti őket. A korábbi személyes próbák
`personally_experienced` történeti bizonyítékok, de nem válnak automatikusan
kanonikus `personally_accepted` döntéssé. A 3.23 aktuális nézete összetett
hatókört használ, így platform, build, téma vagy konfiguráció nem írhatja
felül egymás elfogadását.

Az M5 első platform-előfeltétele `PLATFORM 1.21 — macOS Screen Observation
Readiness` néven elkészült. A natív CoreGraphics helper csak a folyamat már
meglévő Screen Recording jogosultságát olvassa a promptmentes preflight
hívással. Nem készít képernyőképet, nem olvas pixelt, ablakcímet vagy
alkalmazástartalmat, nem indít engedélykérést és nem ad végrehajtási jogot.
A Capability Registry külön `screen_observation` tényként jelzi az
`authorized` vagy `permission_required` állapotot. A helyi natív próba jelenleg
`permission_required` állapotot adott; ez megfigyelés, nem személyes acceptance
és nem indok új OS-jogosultság automatikus kérésére.
