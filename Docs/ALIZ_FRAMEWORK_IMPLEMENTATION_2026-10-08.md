# Alíz — a működési keret implementációja, 2026-10-08

> **Aktuális állapotkövetés — 2026-10-13:** [Alíz-munkafa](ALIZ_WORK_TREE.md),
> [mérföldkőindex](WORKSTREAM_AND_SPRINT_INDEX.md) és
> [új Developer Alpha](ALIZ_DEVELOPER_ALPHA_BASELINE.md). A cél a kontrollált
> kommunikáció, majd Guard Doggal felügyelt Hermes/OpenClaw-delegáció.
> A régi Developer Alpha-sorrend történeti; a saját háló későbbi opcionális ág.


## Aktuális átadás — 2026-10-13, Mac → közös Git-forrás

A felhasználó a meglévő Mac-változat egységesítését engedélyezte, új fejlesztés
nélkül. A 2026-10-08-i 240 fájlos mentés egyezik az átvétel előtti munkafával;
66 eredeti DOCX-forrás hash-e változatlan. Az egyesítési körben alkalmazáskód
és tesztforrás nem változik; a dokumentáció, ellenőrzési eredmény és a 488
kezelt fájlt tartalmazó forrásintegritási jegyzék követi a meglévő állapotot.

A most engedélyezett célzott tesztkör **313 sikeres és 3 hibás** esetet adott,
`Python 3.14`, macOS, `sandbox-exec` OS-szintű hálózattiltás mellett. A tesztek
fixture-Core példányokat és a Guard Dog tesztworkerét futtatták; éles alkalmazás,
AI API, mikrofon vagy lejátszás nem indult. A pontos fájllista és hibák:
[eredmény](ALIZ_INTEGRATION_VALIDATION_2026-10-13.json),
[tesztjegyzék](ALIZ_DEFERRED_TESTS_2026-10-08.md).

Az egyesítés nem release-elfogadás. A régebbi szakaszok „nem futott”,
„nincs commit/push” és „itt megállunk” mondatai a 2026-10-08-i történeti
átadásra vonatkoznak. Az aktuális Git-átvitel külön, a felhasználó kérésére történik.

A meglévő `codex/aliz-domain-scaffold` munkapéldányban elkészült a kibővített,
Core-hoz kapcsolt keretrendszer. A változások helyben, a Macen vannak; nincs
commit, push vagy main-egyesítés. A korábbi 13 Foundation tudáscsomag tartalma
változatlan. Külső tananyag, modell és futtatókörnyezet nem került betöltésre.

**Az átadás tárgya az implementált, még nem teljeskörűen tesztelt szoftverkeret.** Az összes dokumentált képesség
elfogadását, a saját nyelvértést és az éles hangos kommunikáció teljes
végigpróbálását ez nem igazolja. A [749 követelménycsalád térképe](ALIZ_REQUIREMENT_MODULE_GAP_MAP.md)
továbbra is külön tartalmi és képességszintű ellenőrzési alap; a sorait nem
minősítettük automatikusan késznek a könyvtárak létrehozásával.

## Megvalósított felelősségek

| Terület | Működő keret és bekötés | Megmaradó határ |
| --- | --- | --- |
| Identitás | Öt immutable, verziózott réteg; JSON-körút; egymást követő revíziók ellenőrzése; owner/instance folytonosság; explicit titkosított telepítés és Core-indításkori visszatöltés | Nincs automatikusan kitalált személyes identitás vagy tulajdonoscsere |
| Alkotmány és governance | Explicit, áttekintett hash/verzió/owner-kötés; sérülésnél reteszelt restricted állapot; külön recovery; Core ellenőrzi a döntés, engedélykiadás, felhasználás és kanonikus írás határán | Hash-egyezés nem aláírás; trust anchor nélkül unbound; külön Guard Dog kód és Core-kapcsolat a 3. lépésben; nem OS-sandbox |
| Erőforrások | Discovery → staging → validation → active → revoked; exact verzió/hash függőségi gráf; licencartefaktum, használati cél, review és tranzitív visszavonás | Az active állapot metaadat-alkalmasság, nem telepítés vagy végrehajtási jog; eredeti licencek ellenőrzése későbbi munka |
| Nyelv | Raw/NFC bemenet, tokenspanok; hat sorrendezett adapterkapu; szerződés-/függőségellenőrzés; cancellation, hibák és bizonytalanság; Core-bemeneteken ténylegesen lefut | Morfológiai/szintaktikai/szemantikai backend hiányában explicit unavailable/blocked. A keret nem állít megértést |
| Párbeszéd és hang | Verziózott, korlátos context/repair/dialogue állapotok; ASR partial/final; egyszeri final átadás; megszakítható delivery; többnyelvű scope | A natív mikrofon/TTS és az új párbeszédállapotok teljes, éles közös útja külön integrációs elfogadás; a delivery report nem bizonyít meghallgatást |
| Válasz | Rögzített tartalmi választerv, strukturált MeaningDiff, szöveghash-kötés és determinisztikus helyi fallback | A strukturált egyezés nem a szabad szöveg teljes jelentésének vagy a tények igazságának bizonyítéka |
| Tudás | Source/hash/licenc, claim/concept/relation/lexeme/sense típusok; staging, validation, független review; dependency revoke; 00–18 tantervi katalógus címekkel és 93 alfejezeti hivatkozással | A tantervi hely nem betöltött tartalom; a reviewed candidate sem kanonikus tudás |
| Memória | Owner/project szerinti retrieval, lejárat, korrekciólánc, konszolidáció, felejtés és függőségi visszavonás; titkosított checkpoint-port | A háttérben nem indul automatikus mentés; a kanonikus MemoryRecord írás továbbra is a meglévő Core-folyamat |
| Tanítás és vizsga | Teacher/Validator callback valódi futtatása; inputhoz kötött eredmény és audit; review queue; expected/actual kompetenciateszt; hibák nem válnak PASS-szá | Nincs tananyag, betanítás vagy általános kompetenciaállítás; a callback megbízható alkalmazáskód, nem izolált sandbox |
| Közös munkatér | Core tulajdonosi és trusted-device ellenőrzése; rögzített owner/project scope; minden híváskor élő lifecycle/authorization ellenőrzés; forrás-visszavonás átvezetése | Nyers, felhasználótól érkező owner_id nem jogosultság; a facade nem ad Core- vagy végrehajtó-handle-t |
| Kogníció és feladatok | Új felelősségi könyvtárak a meglévő WorkingMemory/WorldModel/Goals/Values/Reflection/Experience és Task szolgáltatásokra mutatnak | A meglévő implementációk újrafelhasználása nem teljes Thin Core-költöztetés |
| Saját háló | Dataset/verzió/hash/split/licenchivatkozás, erőforrásbecslés, tanítási terv és értékelési metaadat; split-azonosság tiltása; életciklus | `infer()` továbbra is tiltott; nincs modell, súly, tanítás, mért erőforrásigazolás |
| Külső runtime | Bounded task/scope/timeout/budget/provenance, tervállapot, cancel/expiry, szerkezeti ResultVerifier; Hermes/OpenClaw külön letiltott csatlakozó | A kapott receipt és eredmény állítás; nincs backend vagy valódi végrehajtás |
| Megjelenítés | Tartalommentes státuszmodell az új kerethez | A korábban elfogadott grafikus felületet nem alakítottuk át |

## Könyvtárstruktúra

```text
ALL-is-One/
  Aliz/                  composition, scope-fixed workspace, resource-policy bridge
  Core/CoreKernel/       meglévő döntési/jogosultsági szolgáltatások stabil határa
  Core/                  titkosított checkpoint- és identitástároló adapter
  Identity/              öt identitásréteg és ellenőrzött revízió
  Security/ConstitutionGuard/
  Governance/            alkotmányőr, resource/dependency/license életciklus
  Language/
    Contracts/ Runtime/ Input/{Text,Normalization,Speech}/
    Morphology/ Syntax/ Semantics/{Lexical,Context,Reference,Intent,Inference}/
    Dialogue/ UncertaintyRepair/ Multilingual/
    Generation/{Planning,Realization,MeaningDiff}/ Neural/ Learning/
  Cognition/             WorkingMemory, WorldModel, Reasoning, Goals, Values,
                         Reflection, Experience
  Knowledge/
    Language/{Common,hu,en}/
    Concepts/{Concepts,Relations,Definitions,Domains,Provenance,Versions}/
    framework.py state.py curriculum_structure.json
  Memory/                Episodic, Semantic, Personal, Project, Relationships,
                         Autobiographical, Consolidation, Retrieval, Forgetting,
                         Provenance; egy közös, scope-olt store
  Learning/              Teaching, Validation, Review, Competency, Intake
  Neural/                Data, Training, Evaluation, Runtime
  Capabilities/          Registry, Native,
                         ExternalRuntime/{Contracts,Verification,Hermes,OpenClaw}
  Tasks/Automation/      a meglévő Core task szolgáltatás határa
  Presentation/          tartalommentes állapotnézet
```

A felelősségi csomagok egy része szándékosan a közös, tesztelt szolgáltatást
exportálja. Így például a személyes és projektemlékezet nem két eltérő, egymástól
elszakadó tárolót használ. A pontos állapotgép a `framework.py`, `domain.py`,
`Runtime/pipeline.py` és `state.py` fájlokban van.

## Core-belépési pontok és adatbetöltési szerződés

- A Core indítja és leállítja a domaineket; hibás induláskor visszazárja őket.
- `handle_user_interaction()` megőrzi a korábbi, jóváhagyáshoz kötött API-utat;
  hozzáadja a nyelvi pipeline és a felszíni válaszellenőrzés diagnosztikáját.
- `install_aliz_identity(identity, binding, authentication)` explicit,
  high-assurance owner/trusted-device konfiguráció. A review-hivatkozást és
  a trust anchort nem egy modell állítja elő. Az adatot titkosítva menti;
  egy új Core-indítás is ugyanazt a kötést ellenőrzi.
- `aliz_workspace(authentication, project_id=...)` rögzített scope-ú, kizárólag
  staging/review/memória/teszt munkateret ad. A forrás aktiválása, jelölt
  validálása, független review és a kanonikus írás külön művelet marad.
- `checkpoint_aliz_framework(...)` és `restore_aliz_framework(...)` explicit
  mentés és ellenőrzött visszatöltés. A restore külön megbízható checksumot kér;
  a JSON saját hash-e önmagában nem hitelesítés.
- A review/restore során meghívott callback után a lifecycle/generation és a
  függőségek újraellenőrződnek. Leállított vagy visszavont állapot nem éledhet
  fel egy korábban megkezdett validációból.

A tudásbetöltési út mintája a [workspace integrációs tesztben](../ALL-is-One/test_aliz_workspace.py)
látható szintetikus tartalommal. Valós adatnál előbb az eredeti forrás/licenc és
a felhasználási cél kerül ellenőrzésre. A hiányzó saját háló nem akadálya a
keret tesztelésének vagy az eddigi, Core-on átmenő felhős kommunikációnak.

## Mi nincs még lezárva a teljes váz elfogadásához?

1. A strukturált API-válasz nyelvi pipeline-bekötése elkészült külön, explicit
   Core-belépési pontokon (lásd az alábbi 1. lépést). A normál chat nem
   indítja ezt automatikusan; a felhasználói felület integrációja a 2. lépés.
   A backend nélküli alap pipeline továbbra is unavailable állapotot jelez.
2. A közös kommunikációs szolgáltatás, Core-bekötés és felületi adapter kódja
   elkészült (lásd a 2. lépést). A képernyős vezérlő aktiválása, a natív
   mikrofon/hangszóró próba és a működési elfogadás még hátravan;
   az új bekötést nem futtattuk.
3. A szemantikai MeaningDiff és a teljes Thin Core felelősség-áthelyezés
   még hátravan. A Guard Dog integritás-/folyamatfelügyeleti vázának
   Core-bekötése elkészült, a futási elfogadás és OS-szintű izoláció nélkül
   (lásd a 3. lépést).
4. A 749 követelménycsalád teljes, új kódra vonatkozó újbóli elfogadási auditja
   külön szükséges. A meglévő térkép a munka előtti állapotfelvételt őrzi.

Ezek egy része további programozás, nem puszta tudásbetöltés. Ezért a „már csak
a tudásanyagot kell feltölteni” teljes átadási feltételt még nem jelöljük
teljesítettnek. A saját háló, a valódi tananyag és a Hermes/OpenClaw aktiválása
a felhasználó által meghatározott későbbi mérföldkő marad.

## Ellenőrzés és helyi folytatás

A leállítás előtti tesztfutás összesítése az
[ellenőrzési jegyzékben](ALIZ_FRAMEWORK_VALIDATION_2026-10-08.json) található.
Ez nem a teljes dokumentumcsomag elfogadási igazolása.
A tesztek szintetikus adatokat, helyi titkosított teszttárat és tesztadaptereket
használtak. Nem történt éles providerhívás vagy személyes mikrofon/hangszóró-próba.
A valódi integrity baseline-t nem generáltuk újra automatikusan.

A munka a meglévő ágon, commit nélkül folytatható. A következő kódfeladat a
strukturált nyelvi/API-adapter és a közös kommunikációs út lezárása; utána
következhet a tényleges tudásbetöltés elfogadási kapuja.

## Felhasználói megállítás — 2026-10-08

Keretkímélés miatt további tesztelés nem indul. A helyi módosítások megmaradnak,
commit/push nélkül. A strukturált provideradapter és a külön Guard Dog
folyamat munkaközi fájljai külön ellenőrzés és Core-bekötés előtt állnak;
a puszta jelenlétük nem jelent kész integrációt. A további működési és
elfogadási tesztelés későbbi közös kör, lehetőleg dashboardos követéssel.
Dashboard ebben a körben nem készült.

## 1. lépés lezárva — strukturált nyelvi válasz bekötése

A kód és Core-bekötés elkészült; futási elfogadás még nem történt.
A felhasználó kérésére itt megállunk, a 2–4. lépés nem indul el.

- `Core/language_interpretation.py`: külön, állapotmentes, I/O nélküli híd.
- `Language/Runtime/interpretation.py`: szigorú JSON-séma, hat szakasz,
  eredeti bemenet SHA-256-kötése, request/input ID és nyelv ellenőrzése.
- `Core.prepare_language_interpretation(source, provider_id=..., model=..., language="hu")`:
  helyben előállítja az áttekinthető AIInteractionRequest-et. Nem küldi el.
- A felületnek meg kell mutatnia a pontos kérést. Küldés csak külön, kifejezett
  felhasználói engedéllyel, a meglévő `Core.interact_ai` és távoli adattovábbítási
  jóváhagyás útján történhet. Ez a kör semmilyen küldést nem végzett.
- `Core.consume_language_interpretation(source, request, response, language="hu")`:
  már rendelkezésre álló válasz helyi feldolgozása. Morfológia, szintaxis,
  szemantika, referencia, szándék és következtetés szakaszai egyetlen válaszból,
  újabb providerhívás nélkül kapják meg a jelölteket.
- Nem végleges hangátirat, megváltozott prompt, eltérő request/provider/model,
  hibás séma és érvénytelen szöveghatárok nem adnak elfogadott értelmezést.
- Core READY, session safety és a konfigurált alkotmánykötés ellenőrzése megmarad.
- A jelöltek nem kanonikus tudás, nem engedélyek, nem bizonyított jelentések.
  A híd a válasz eredetét sem hitelesíti; kizárólag adatkapcsolatot ellenőriz.

Ellenőrzés: öt Python-fájl AST/szintaktikai olvasása és `git diff --check`.
Nem történt projektimport, tesztfutás, éles AI API-hívás vagy új függőségtelepítés.
A későbbi offline ellenőrzésekhez elkészült a
`test_aliz_interpretation_bridge.py`, socket-tiltással és providerhívást tiltó
Core-próbával; ezeket MOST NEM futtattuk. A tiltás erre a tesztmodulra vonatkozik,
nem a teljes alkalmazás globális hálózati tiltása.
A dashboard, a közös hang/párbeszéd/memória út és az automatikus UI-bekötés
külön következő lépés. A jelenlegi adapter nem indít háttérfeladatot.

## 2. lépés — kommunikációs szolgáltatás és Core-bekötés

A felhasználó erre a modulra engedélyezte a folytatást. A szolgáltatási váz és
bekötés elkészült; itt megállunk, Guard Dog és a további architektúra nem indul.

### Megvalósított út

- `Core.open_aliz_communication(authentication, project_id=..., duration_seconds=...)`
  a jelenlegi tulajdonoshoz/projekthez kötött munkamenetet nyit. Minden művelet
  újraellenőrzi a Core, alkotmánykötés, session safety, owner és trusted device állapotát.
- `Aliz/communication.py`: legfeljebb 8 közös munkamenet, munkamenetenként
  32 forduló, 30–3600 másodperc élettartam. Nincs háttérszál; lejáratellenőrzés
  hozzáféréskor és új munkamenet nyitásakor történik.
- `submit_text` és `submit_transcript` ugyanabba a Dialogue/Language útba érkezik.
  Részleges átiratból nincs nyelvi forduló; végleges átirat egyszer fogyasztható el.
- `Interaction/aliz_communication.py`: a meglévő natív `VoiceTranscriptSegment`
  szerződésből typed Transcript készül. A `prepare_message` a meglévő
  `UserInteractionRequest` szerződést állítja elő. A `Core.handle_user_interaction`
  felismeri a regisztrált kommunikációs munkamenetet és az eredeti bemenetet,
  modalitást, véglegességet és helyi pipeline-eredményt használja.
- A vezérlő a már rendelkezésre álló választ `complete_message` útján köti
  a közös választervhez. A strukturált jelentés külön az 1. lépés
  `prepare_interpretation` / `consume_interpretation` útját használja.
- `ask` / `set_field` verziózott párbeszédjavítást ad. Kontextusváltozás után
  régi függő válasz nem fogadható el. A szolgáltatás nem állít automatikus
  szemantikai referenciafeloldást vagy helyes nyelvértést.
- `plan_speech_reply`, `report_delivery`, `interrupt_delivery`: a szöveges
  választervhez kötött, részleges vagy megszakított hangos kézbesítés nyilvántartása.
  Ez az adapter által jelentett állapot, nem független bizonyíték a hallható hangra.
- `remember`: kizárólag külön megadott összegzésből, forráshivatkozással,
  reported/non-canonical memória. `recall` / `forget` az azonos owner/project
  munkateret használja. Nincs automatikus memóriaírás vagy memória-feltöltés providerhez.
- Lezárás, Core-stop vagy session-restrict törli a belső átmeneti beszélgetést,
  átiratokat, függő értelmezéseket és a régi Core-beszélgetéstörténetet.
  Régi handle újraindítás után sem éled fel. A kifejezetten megjegyzett memória
  külön életciklusú; tartósításához továbbra is külön titkosított checkpoint kell.

### Felületi csatlakozás és ellenőrzési határ

Az új gateway hívható a meglévő Core-ral, de ebben a lépésben nincs automatikusan
beregisztrálva a meglévő web/dashboard képernyő vezérlőjébe. Az adapter nem
indít mikrofont, lejátszást vagy AI-hívást. A felület explicit műveletei és a
meglévő natív engedélyezési folyamat szükségesek a tényleges működtetéshez.
A már meglévő API-kommunikáció útja változatlanul külön indítandó, a megfelelő
adattovábbítási jóváhagyással; a híd elkészítése nem jelent éles API-próbaengedélyt.

Most kizárólag 6 Python-fájl AST/szintaktikai olvasása és `git diff --check`
történt. Nincs projektimport, tesztfutás, éles AI API-hívás vagy audioeszköz-használat.
A későbbi, sockettiltással és tiltott providerhívással előkészített ellenőrzések:
`test_aliz_communication.py` (8 teszteset, most nem futtatva).
A kód működési elfogadása és a képernyős/hangos végpontok próbája későbbi kör.

## 3. lépés — Guard Dog és Core-kapcsolat

A külön integritás-/folyamatfelügyeleti kód és bekötése elkészült. A felhasználó
kérésére nincs tesztfutás; a működési elfogadás későbbi közös kör. Itt megállunk.

### Megvalósított szerkezet

- `Security/GuardDog/worker.py`: külön Mac/POSIX folyamat, stdlib-only,
  `Python -I -S` indítás, üres örökölt környezet. A gyerek nem importál Core-t,
  AI/agent kódot, nem hív hálózatot és nem javít fájlt.
- Csak explicit abszolút fájlút + SHA-256 konfiguráció. Maximum 32 fájl,
  8 MiB/fájl és 32 MiB/ellenőrzési kör. Symlink végpont, nem reguláris fájl,
  olvasás közbeni változás, hiány, olvasási hiba vagy hash-eltérés korlátozást ad.
- `watchdog.py`: korlátozott JSON-pipe, sorszám- és heartbeat-ellenőrzés,
  0,25 s alap ellenőrzési idő, 2 s heartbeat-határ és indulási várakozás.
  A leállítás csak a saját gyermekfolyamatot érinti; terminate, majd szükség
  esetén kill, mindkettő határolt várakozással.
- A gyerekben és a szülőben is megmarad a megfigyelt hiba. A fájl visszaállítása
  és ugyanazon Guard Dog stop/start művelete nem törli az incidenst.
- `Core/guard_dog_bridge.py`: felügyeleti értesítés, tartalommentes, 32 elemre
  korlátozott helyi incidenslista és a Core reakciójának bekötése. A Core
  engedélyezési és AI-belépési pontjai közvetlenül is ellenőrzik az állapotot.
- Hiba esetén a Core korlátozza a munkamenetet, visszavonja a függő
  ApprovedAction példányokat, lezárja az új kommunikációs munkameneteket és
  korlátozottnak jelöli az alkotmányvédelmet. Az engedélyezetthez képest eltérő
  action/capability/parameters végrehajtási jelentés is reteszeli a Guard Dogot.
- `Core/guard_dog_state.py`: ha a meglévő owner-private titkosított tár READY,
  a legutóbbi incidenszár külön STATE rekordként mentődik. Új Core-példány
  ugyanazzal a tulajdonossal és ellenőrzött konfigurációval visszatölti.
  Sérült vagy eltérő konfigurációhoz tartozó rekord nem fogadható el.
- A Core domain snapshot `preparation.guard_dog` részében külön látható a
  running/restricted/recovery, heartbeat, incidens és tárolási állapot.

### Bekapcsolás és bizalmi határ

A későbbi Core-indítás akkor kapcsolja be a folyamatot, ha explicit
`ConstitutionTrustBinding` van konfigurálva vagy az ellenőrzött titkosított
identitástárból visszatöltve. E nélkül `unconfigured` állapotot mutat;
nem készít automatikus trust anchort. A kötés az Alkotmány fájlját védi.
További Core/Policy/kódfájlok csak előre jóváhagyott `guard_dog_pins` mappinggel
vonhatók be; ezek hash-eit most nem állítottuk elő és nem fogadtuk el automatikusan.

### Mi oldhatja fel?

`Core.recover_aliz_guard_dog(authentication, review_reference=...)` kizárólag:

1. magas hitelesítési szintű tulajdonos és megbízható eszköz ellenőrzése után;
2. az eredeti, változatlan pin-konfiguráció új, külön folyamatban végzett
   sikeres ellenőrzésével;
3. a változatlan Alkotmány-verzió/digest és tulajdonos ellenőrzésével;
4. explicit review-hivatkozással és — ahol van — a titkosított incidensrekord
   felülvizsgált helyreállításával.

Nincs automatikus fájljavítás vagy új hash elfogadása. A helyreállítás READY,
STOPPED és FAILED Core-ból is kezdeményezhető megfelelő owner-hitelesítéssel.
Leállított Core-ban csak a szükséges Governance ellenőrzés indul ideiglenesen;
a kognitív, AI- és végrehajtó rendszerek nem indulnak el a helyreállítástól.
A munkamenet folytatása külön lépés marad, és a régi jóváhagyások nem térnek vissza.

### Pontos korlátok és ellenőrzés

- Titkosított tár nélkül az incidenszár csak a Core-példány élettartamán belül
  marad meg. Tárolási hiba külön látható, az aktuális korlátozás megmarad;
  ilyenkor nem állítunk új folyamaton át garantált tartósságot.
- A tartós rekord a legutóbbi zár/helyreállítás, nem teljes, append-only vagy
  rollback-biztos incidensnapló.
- Külön folyamat és izolált Python interpreter készült, nem külön OS-felhasználó
  vagy jogosultsági sandbox. Az azonos OS-jogosultsággal futó támadó elleni
  teljes módosításvédelem nincs igazolva.
- A supervisor mintavételezett fájlintegritást és heartbeatet figyel. Nem lát
  minden OS/network műveletet, nem állít le tetszőleges már futó integrációt.
  A jelentett végrehajtási eltérés Core-ellenőrzése nem független OS-megfigyelés.
- Sem a gyerekfolyamat, sem a monitor, sem a Core nem lett most elindítva.
  AI API-hívás és működési teszt nem történt. Nyolc Python-fájl AST-olvasása
  és `git diff --check` készült.
- Későbbi offline ellenőrzéshez: `test_aliz_guard_dog.py`, 7 tesztfüggvény,
  paraméterezéssel 9 eset. Ezek most nem futottak.

A fenti 3. lépés utáni megállást a felhasználó következő utasítása feloldotta;
a 4. lépés állapota alább szerepel.

## 4. lépés — jelentésmegőrzés és Core-felelősségek szétválasztása

Forrás: D54 P0010–P0127 és az újabb D65 P0191–P0232. A felhasználó az utolsó
architekturális lépést, helyi mentést és a hiányzó tesztek feljegyzését kérte.
Működési teszt, projektimport, Core-/Guard Dog-indítás vagy AI API-hívás most sem történt.

### Jelentésmegőrző válaszút

- `Language/Generation/Planning/meaning.py`: változtathatatlan tartalmi választerv,
  állításazonosítók, predikátum, referensek, számok, időpontok, tagadás,
  bizonyosság, tényellenőrzöttség, források, feltételek, logikai kapcsolatok,
  kommunikációs cél, nyelv, műveleti és jóváhagyási állapot, megfogalmazási korlátok.
- `MeaningDiff/semantic.py`: determinisztikus mező- és állításösszevetés;
  hiányzó/új állítás és az egyes jelentéselemek eltérései külön eredményt adnak.
  A visszaértelmezett adat a terv azonosítójához, tartalmi hash-éhez és a
  jelölt szöveg pontos SHA-256 hash-éhez kötött. Nincs hálózati parserhívás.
- `Realization/controlled.py`: helyi végső válaszválasztó. Szabad szövegű
  átírás ellenőrzött visszaértelmező nélkül nem kerül ki ezen az útvonalon.
  A provider által visszaadott, egyező JSON sem bizonyítja a szöveg jelentését.
  A fallback a rögzített tartalom veszteségmentes, strukturált megjelenítése;
  nem állítunk róla gördülékeny magyar mondatgenerálást vagy tényellenőrzést.
- Bekötés: LanguageDomain → AlizDomainComposition → Core facade, valamint
  a közös kommunikációs munkamenet `plan_reply_content` / `record_controlled_reply`
  útja. A tervet a jelölt megfogalmazás előtt kell rögzíteni. A rögzített terv
  mellett a régi `record_reply` nem kerülheti meg a kaput; párbeszédváltozás
  érvényteleníti a tervet. A szöveg és a későbbi beszéd ugyanazt a kiválasztott
  ResponsePlant használja. A turnhöz tartalommentes diagnosztika érhető el.
- A hagyományos, tartalmi terv nélküli válaszút kompatibilitási okból megmaradt,
  továbbra is szemantikailag nem ellenőrzött. A dashboard nincs automatikusan
  az új kontrollált válaszútra állítva. Nincs automatikus újragenerálás/API-próba.

### A Core szétválasztása

67 metódus 7 konkrét felelősségi modulba került:

| Modul | Felelősség |
|---|---|
| `Aliz/core_facade.py` | domainállapot, munkatér, kommunikációs munkamenet, checkpoint |
| `Language/core_facade.py` | nyelvi burkolók, értelmezési híd, párbeszéd routing, választerv |
| `Cognition/core_facade.py` | kognitív válasz, önvizsgálat, képességmagyarázat |
| `Knowledge/core_facade.py` | tudáslekérdezés, forrásolvasás, szókincs, életciklus-javaslat |
| `Tasks/Automation/core_facade.py` | feladatállapotok és eredményjelentés |
| `Capabilities/core_facade.py` | integrációk, read-only skillek és helyi erőforrások |
| `Core/CoreKernel/aliz_authority.py` | identitás/alkotmány/owner kapuk, Guard Dog és feloldás |

A `Core` továbbra is kompatibilis facade és közös composition/lifecycle root.
A Policy, Authorization, Risk, Approval, műveleti szerződés, ApprovedAction,
végrehajtási ellenőrzés és kritikus audit a Core határán marad. A kanonikus
tanulási írás és életciklus-jóváhagyás/végrehajtás ugyancsak itt maradt.
Az új facade-ok ugyanazt a Core-példányt, lockot és kapukat használják.

A `CoreState` és `CoreTelemetry` külön leaf modulba került, régi importhelyük
újraexportálja őket. Az áthelyezéskor mind a 148 Core-metódus teljes AST-je
(törzs, dekorátor, szignatúra, alapértékek) megegyezett az áthelyezés előtti
állapottal; nincs duplikált vagy elveszett metódus. Ez statikus szerkezeti
bizonyíték, nem import-, MRO-, vagy működési teszt.

Ez a D65 által megengedett fokozatos facade-szétválasztás. A korábbi szolgáltatások
egy része kompatibilitási okból továbbra is `Core/*` útvonalon található, és a
szolgáltatás-példányosítás a Core konstruktorában maradt. Nem készült egymástól
független folyamatokra vagy bizalmi tartományokra bontott teljes Core-újraírás.

Részletes metódustérkép: [Core-felelősségek](ALIZ_CORE_RESPONSIBILITY_SPLIT_2026-10-08.json).
Kötelező későbbi ellenőrzések: [halasztott tesztek](ALIZ_DEFERRED_TESTS_2026-10-08.md).
A 749 követelménycsalád teljes elfogadása továbbra sincs igazolva.

**Itt megállunk.** A következő kör a felhasználó által követhető tesztelés;
tudásimport, hálóaktiválás és Hermes/OpenClaw bekapcsolás nem indult.
