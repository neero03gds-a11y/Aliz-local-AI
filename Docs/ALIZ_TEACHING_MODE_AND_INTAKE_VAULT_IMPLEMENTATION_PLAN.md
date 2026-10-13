# Alíz Tanítási mód és Befogadó tár — teljes előkészítési és kivitelezési terv

## Állapot-pontosítás — 2026-10-13

Knowledge/Memory/Learning/Governance keretek, scope-olt munkatér, titkosított
checkpoint-port, tantervi metaadat, Teacher/Validator callback és review
szerkezet már létezik. A Finder-/Dashboard-befogadás, teljes dokumentumparser,
kanonikus végponti tanítás és személyes elfogadás nem következik ebből.
A tananyagok licence és tényleges betöltése még külön feladat, saját háló nincs.
Az R0/01.X/01.Z kapuk megmaradnak megfelelőségi feladatnak; a mostani modulnevek
nem bizonyítják e kapuk teljes lezárását. A 2026-10-13-i kör csak a meglévő
Mac-kód egységesítése. [Kód és korlátok](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md).

**Állapot:** tervezési cél + részben implementált domain-fogadókeret; teljes Dashboard/Befogadó tár/élő tanítás még nincs lezárva

**Rögzítve:** 2026-09-02

**Tervezési azonosító:** `ALÍZ EDU-01-GATE`
**Végleges funkcionális azonosítók:** csak a teljes 01-es blokk, a `01.X`
integrációs próba és a `01.Z` szabvány lezárása után

## 1. Cél és határ

A rendszer kapjon egy helyi **Befogadó tárat**, amelybe a felhasználó Finderből
vagy a Dashboard Tanítási módjából dokumentumokat helyezhet. Alíz ezekből
forrásmanifestet, feldolgozási javaslatot és tudásjelölteket készíthet, de a
fájl bekerülése önmagában nem jelent tanítást, elfogadást vagy kanonizálást.

A Dashboard külön Tanítási módja három, egyértelműen jelölt résztvevő közös
munkafelülete:

- **Felhasználó:** célt ad, kérdez, javít, dönt és jóváhagy;
- **LLM:** engedélykötött nyelvi közvetítő, fordító, magyarázó, strukturálási
  segéd és opcionális Teacher/Validator komponens;
- **Alíz:** saját Language Systemén és Cognition-rétegén keresztül értelmez,
  kapcsolat- és tudásjelölteket készít, valamint bizonytalanságot és
  konfliktust jelez.

A **Core** nem negyedik beszélgető fél, hanem a szerződések, jogosultságok,
állapotok, jóváhagyások, kanonikus írás és audit felügyelője.

## 2. Nem cél

- nincs közvetlen dokumentumírás a kanonikus Knowledge vagy Memory tárba;
- nincs automatikus tömegtanítás vagy felhasználó nélküli kanonizálás;
- Alíz és az LLM nem állíthat elő szabad fájlrendszer-útvonalat;
- az LLM nem beszélhet észrevétlenül Alíz vagy a felhasználó nevében;
- a neurális réteg kimenete nem igazság, jogosultság vagy Core-döntés;
- a 01.Z előtt nem rögzítjük a végleges Language System-, neurális háló-,
  ontológia- vagy Dashboard-domainstruktúrát.

## 3. Logikai architektúra

```text
Finder / Dashboard fájlválasztó
        ↓
Befogadó tár — változatlan eredeti forrás
        ↓
Intake Registry + forrásmanifest
        ↓
technikai, biztonsági, licenc- és duplikációs ellenőrzés
        ↓
feldolgozási munkapéldány
        ↓
Felhasználó ↔ LLM-közvetítés ↔ Alíz Language System
        ↓
szegmentumok + értelmezés + KnowledgeObject-jelöltek
        ↓
Validator + konfliktus + bizonyosság + provenance
        ↓
emberi felülvizsgálat és külön jóváhagyás
        ↓
egyszer használható Core kanonizálási kapu
        ↓
Knowledge / Memory / Education Registry + audit
```

Az LLM elhagyható vagy lecserélhető. Ha nincs engedélyezett provider, a
munkamenet `restricted` állapotban helyi Language System-funkciókkal
folytatódhat, vagy őszintén jelezheti a hiányzó közvetítő képességet.

## 4. Befogadó tár

### 4.1 Logikai gyűjtemények

```text
Intake Vault
├── Beérkezett
├── Ellenőrzés alatt
├── Feldolgozásra kész
├── Feldolgozás alatt
├── Felülvizsgálandó
├── Jóváhagyott források
├── Karantén
└── Archívum
```

Ezek elsősorban Registry-állapotok. Nem kötelező minden állapotváltásnál
fizikailag másik mappába mozgatni a fájlt. A fizikai gyökér telepítéskor,
platformonként konfigurálható; a szerződések csak stabil gyűjteményazonosítót
használnak, abszolút útvonalat nem.

### 4.2 Fájlbiztonsági szabályok

- Az eredeti forrás változatlan, tartalomcímezett példánya megmarad.
- Importkor SHA-256, méret, típus, észlelt MIME, név, importidő és eredet
  kerül a manifestbe.
- Symlink, speciális fájl, túlméretes vagy nem engedélyezett formátum
  fail-closed eredménnyel elutasítandó vagy karanténba kerül.
- Nincs csendes felülírás; duplikátum esetén a meglévő rekordhoz kapcsolás
  vagy külön review szükséges.
- Feldolgozás csak izolált munkapéldányon történhet.
- Az eredeti törlése külön, visszaállítható, Core által jóváhagyott
  fájlművelet.
- Érzékenység, személyesadat-jelleg, forrásjog és licenc ismeretlen állapota
  blokkolhatja a feldolgozást vagy a kanonizálást.

### 4.3 Befogadási állapotgép

```text
received
  → inspecting
  → ready | duplicate | restricted | quarantined | rejected
  → processing
  → review_required
  → source_approved | source_rejected
  → archived
```

A `source_approved` csak azt jelenti, hogy a dokumentum felhasználható
forrásként. Nem jelenti, hogy minden állítása kanonikus tudás.

## 5. Kötelező, verziózott adatobjektumok

Az első implementáció semleges, minimális vázakat kap; végleges mezőiket a
01.Z után lehet lezárni.

| Objektum | Felelősség |
| --- | --- |
| `IntakeSource` | stabil forrásazonosító és logikai gyűjtemény |
| `SourceManifest` | hash, típus, méret, eredet, licenc, nyelv, érzékenység |
| `IntakeRecord` | befogadási állapot, blokkok, duplikáció és időbélyegek |
| `ProcessingRun` | feldolgozó komponensek, verziók, input/output hivatkozások |
| `TeachingSession` | cél, résztvevők, állapot, források és review-kapuk |
| `MediatedTurn` | eredeti üzenet, címzett, közvetített változat és átalakítási eredet |
| `KnowledgeCandidate` | állítás, típus, evidence, provenance, confidence, konfliktus |
| `ValidationResult` | validator-azonosság, eredmény, kifogás és szükséges lépés |
| `ReviewDecision` | emberi döntés, hatókör, indok, idő és egyszeri műveleti kötés |
| `CanonicalizationReceipt` | létrejött rekord, verzió, audit- és rollback-hivatkozás |

Nyers dokumentumtartalom, beszélgetési szöveg vagy személyes adat nem kerülhet
payloadként az általános auditnaplóba. Az audit azonosítókat, állapotokat,
hash-eket és döntési bizonyítékokat tartalmaz.

## 6. Háromszereplős Tanítási mód

### 6.1 Felületi szerkezet

1. **Források panel:** Befogadó tár, manifest, előnézet, státusz és blokkok.
2. **Tanítási beszélgetés:** Felhasználó, LLM és Alíz elkülönített üzenetei.
3. **Értelmezési panel:** eredeti szöveg, LLM-közvetítés és Alíz saját
   értelmezése egymás mellett összevethető.
4. **Jelöltek panel:** állítások, kapcsolatok, bizonyosság, konfliktus és
   forráshivatkozás.
5. **Felülvizsgálat:** elfogadás, javítás, visszaküldés, elutasítás vagy
   halasztás.
6. **Napló és verziók:** feldolgozási futások, modellek, döntések és
   kanonizálási bizonylatok.

### 6.2 Megjelenítési szabályok

- minden üzenet mutatja a beszélőt, címzettet és eredetet;
- az eredeti és a fordított/átfogalmazott szöveg külön megőrzött réteg;
- látható, hogy az LLM fordított, tömörített, magyarázott vagy strukturált;
- Alíz saját értelmezése nem keverhető össze az LLM javaslatával;
- minden bizonytalan vagy konfliktusos eredmény külön jelzést és indokot kap;
- a provider neve, modellverziója és local/remote adatútja látható;
- távoli providerhez küldés előtt Context Pack-előnézet és szükség szerinti
  explicit hozzájárulás kell;
- a felhasználó kikapcsolhatja az LLM-közvetítést vagy másik engedélyezett
  modellt választhat.

### 6.3 Kommunikációs állapotgép

```text
draft
  → user_sent
  → mediation_requested | direct_to_aliz
  → mediated
  → aliz_interpreting
  → clarification_required | candidates_ready | failed
  → validation
  → human_review
  → canonicalization_proposed
  → approved | rejected | returned_for_revision
```

Enter vagy egy felületi gomb csak üzenetet küldhet. Feldolgozás, provideradat-
átadás, forrásjóváhagyás és kanonizálás külön szándék és külön állapot.

## 7. Core-, komponens- és jogosultsági felelősségek

| Réteg | Megengedett | Tiltott |
| --- | --- | --- |
| Dashboard | read model megjelenítés, intent küldés | közvetlen fájl-, provider- vagy Knowledge-írás |
| Gateway | séma-, session- és replay-validáció | üzleti döntés vagy token továbbadása a böngészőnek |
| Core | állapotgép, Policy, approval, outcome, audit | dokumentumtartalom önkényes átértelmezése |
| File Skill/Integration | engedélyezett no-clobber import/másolás/mozgatás | szabad útvonal, felülírás, kanonizálás |
| Language System | helyi értelmezés és kommunikáció | authority, Policy vagy végrehajtás |
| LLM adapter | engedélyezett közvetítés/Teacher/Validator feladat | tény-, döntés- vagy Alíz-identitás tulajdonlása |
| neurális réteg | mintázat, hasonlóság, rangsor, előrejelzés | kanonikus írás, önaktiválás, végső döntés |
| Knowledge/Memory | jóváhagyott, verziózott rekordéletciklus | közvetlen nyers Inbox-import |

## 8. Dashboard read model és intent váz

Első körben read-only végpontok készüljenek:

- Befogadó tár összesítés és szűrt rekordlista;
- egy forrás manifestje és feldolgozási előzménye;
- tanítási munkamenet és résztvevői állapot;
- jelölt-, konfliktus-, review- és canonicalization-státusz;
- provider/adatút/hozzájárulás állapot;
- blokkoló ok és következő megengedett művelet.

Később, külön szerződéssel hozzáadható intentek:

- fájl kiválasztása vagy importjavaslat;
- technikai ellenőrzés indítása;
- tanítási munkamenet létrehozása, szüneteltetése és lezárása;
- közvetítés kérése vagy kihagyása;
- feldolgozás és validáció kérése;
- review-döntés rögzítése;
- kanonizálási javaslat készítése és külön jóváhagyása;
- forrás archiválási vagy visszaállítható eltávolítási javaslata.

## 9. Kivitelezési stratégia — átvétel, adaptálás, natív integráció

A Tanítási mód és az önfejlesztési előkészítés nem nulláról épül. Minden
részfeladat előtt kötelező megvizsgálni, hogy a repositoryban, Hermesben,
OpenClaw-ban, az operációs rendszer natív szolgáltatásaiban vagy érett,
megfelelő licencű komponensben létezik-e használható megoldás vagy minta.

Az átvétel három szintje:

1. **elv- vagy mintakölcsönzés:** az ALL-is-One saját kódjában valósítja meg
   a bevált állapotgépet, workflow-t vagy felületi mintát;
2. **könyvtár vagy komponens adaptálása:** verzió- és licencrögzített külső
   összetevő szűk wrapper mögött működik;
3. **cserélhető backend adapter:** külső runtime csak az ALL-is-One lezárt
   szerződésén keresztül, Core/Policy/Approval mögött használható.

Az alapértelmezés nem a külső kód lemásolása, hanem a legkisebb biztonságos
átvételi forma kiválasztása. Ha egy minta elegendő, nem építünk be teljes
runtime-ot. Ha egy jól karbantartott könyvtár biztonságosabb, nem írjuk újra
indokolatlanul.

### 9.1 Licenc szerinti kivitelezési szabály

- **Kompatibilis, szabadon felhasználható licenc:** a pontos verzió és licenc
  rögzítése után a kód vagy komponens wrapperrel, adapterrel és szükséges
  módosításokkal Alíz szerződéseihez igazítható.
- **Feltételesen kompatibilis licenc:** csak a notice-, forrásközlési,
  továbbadási és módosítási feltételek dokumentált teljesítése után építhető
  be; ha ez a kiadási modellel ütközik, nem használjuk.
- **Nem kompatibilis, nem szabad vagy bizonytalan licenc:** a kód, részlet és
  származtatott implementáció nem vehető át. A szükséges képességet saját,
  tiszta ALL-is-One specifikációból és független implementációval építjük meg.
- **Csak szolgáltatásként használható megoldás:** kizárólag cserélhető,
  engedélykötött adapter lehet, ha az adatút és a felhasználási feltételek
  elfogadhatók; nem válhat kötelező Core-függőséggé.

A „saját megépítés” ebben a tervben clean-room elvet jelent: a kívánt
viselkedést és interoperabilitási követelményt dokumentáljuk, de tiltott vagy
ismeretlen jogállású forráskódot nem másolunk, nem fordítunk át és nem
alakítunk át. Jogi bizonytalanság esetén az elem blokkolt marad a licenc-review
lezárásáig.

### 9.2 Átvételi döntési mátrix

| Kérdés | Kötelező bizonyíték |
| --- | --- |
| Milyen pontos hiányt old meg? | capability gap és elfogadási példa |
| Minta, könyvtár, backend vagy saját építés szükséges? | reuse/adapt/adapter/clean-room-build indoklás |
| Megfelelő a licence? | SPDX/egyedi licenc, notice-, módosítási és terjesztési kötelezettség |
| Megbízható a forrás? | upstream, verzió/tag, commit és checksum |
| Milyen adatot lát? | adatút, érzékenység és retention |
| Milyen jogosultságot kér? | legkisebb platform- és fájljogosultság |
| Megkerülhet-e Core-határt? | threat model és authority-negatív teszt |
| Izolálható és kikapcsolható? | sandbox/wrapper, timeout, kill és circuit breaker |
| Cserélhető-e? | port/protocol és fake referenciaimplementáció |
| Visszaállítható-e a bevezetés? | verziópin, feature flag és rollback-próba |
| Fenntartható-e? | upstream aktivitás, verziódrift és csereút |

Kódátvételi elutasítási ok a nem tiszta vagy nem kompatibilis licenc. Ilyenkor
a képesség saját clean-room implementációs jelöltként folytatható. Teljes
megoldási elutasítási ok a rejtett hálózati adatút, szükségtelen credential-
hozzáférés, közvetlen kanonikus írás, Core/Policy megkerülése,
determinálhatatlan verzió vagy teljes letilthatóság hiánya.

### 9.3 Elsődlegesen vizsgálandó források

| Terület | Elsőként vizsgálandó megoldás | Alízra szabott eredmény |
| --- | --- | --- |
| feladatbontás és futási ciklus | Hermes agent/tool-loop mintái | zárt `TeachingTask` és `LearningCandidate` workflow |
| képességkatalógus | Hermes tool registry/toolset mintái | Core-owned Capability Registry mapping |
| Skill-jelölt életciklus | Hermes Skill és progressive-disclosure mintái | inaktív Skill Proposal → sandbox → review → activation |
| session és visszakeresés | Hermes session/retrieval mintái | provenance-os tanítási forrás, közvetlen Memory-írás nélkül |
| izolált fejlesztési futás | Hermes coding/delegation és sandbox mintái | lezárt fejlesztési munkatér, diff, teszt és rollback |
| gateway/node védelem | OpenClaw pairing/approval mintái | másodlagos védelem, Core authority megtartásával |
| fájlfigyelés és fájlművelet | meglévő ALL-is-One adapterek és natív OS API-k | közös Operation Contract, natív végrehajtó |
| dokumentumkinyerés | formátumspecifikus, érett parser könyvtárak | izolált extractor port, verzió és forráskoordináta |
| tartalomcímzés és manifest | meglévő Knowledge/release hash-minták | `SourceManifest` és változatlan eredeti |
| workflow és tartósság | meglévő Core/Task/Registry minták | újraindítható Intake és Teaching állapotgép |
| provider-közvetítés | meglévő AI/Context/Consent adapterek | látható Felhasználó–LLM–Alíz közvetítés |
| neurális inference | cserélhető helyi modellruntime-ok későbbi felmérése | read-only inference-port és Model Registry |

A Hermesből átvett ön-tanulási és ön-fejlesztési ötletek natív ALL-is-One
állapotgéppé vagy cserélhető adapterré alakulnak. A Hermes saját authority-,
memória-, fájl- vagy aktiválási modellje nem válik kanonikussá.

### 9.4 Kötelező proof-lánc minden külső jelöltnél

```text
capability gap
  → jelöltforrás és pontos upstream-verzió
  → licenc + supply chain + adatút + threat review
  → izolált, írásmentes proof fake Core-környezettel
  → adapter vagy natív ALL-is-One implementáció
  → szerződés-, authority-, hiba- és rollback-tesztek
  → technikai review
  → külön aktiválási döntés
```

Külső komponens felmérése vagy proofja nem jelent automatikus függőséget,
beépítést, aktiválást vagy release-elfogadást.

## 10. Kivitelezési szakaszok

### R0 — újrahasznosítási és capability-gap audit

- meglévő ALL-is-One kód és szerződések újrafelhasználási térképe;
- Hermes, OpenClaw, natív OS API-k és parser/runtime jelöltek célzott leltára;
- reuse/adapt/adapter/clean-room-build döntés minden szükséges képességre;
- licenc-, supply-chain-, adatút-, sandbox- és authority-review;
- legfeljebb szűk, írásmentes proofok és fake adapterek;
- elfogadott komponensjegyzék, verziópin és elutasítási napló.

**Kilépési feltétel:** nincs olyan implementációs tétel, amelynél ne lenne
dokumentált újrahasználási döntés és indoklás.

### E0 — 01-es szerkezeti kapu és mintacsomag

- a 01-es tananyag verziózott, változatlan mintacsomagja;
- 01.X integrációs tesztforgatókönyv;
- 01.Z kanonikus fogalom-, felelősség- és állapottérkép;
- a végleges funkcionális sprintazonosítók kiosztása.

**Kilépési feltétel:** a változó tananyagból levezetett szerződéseknek van
jóváhagyott, verziózott alapja.

### E1 — Befogadó tár foundation

- telepítésfüggő fizikai gyökér és stabil logikai gyűjteményazonosítók;
- `SourceManifest` és `IntakeRecord` séma;
- atomikus, no-clobber import és eredetmegőrzés;
- karantén, duplikáció és formátumallowlist;
- read-only Core-katalógus és tesztfixture-ök.

**Kilépési feltétel:** egy ártalmatlan mintafájl importálható, újraindítás
után is azonosítható, és az eredeti hash visszaellenőrizhető.

### E2 — Dashboard Befogadó tár

- valós Core read model;
- listanézet, részlet, manifest, státusz és blokkoló ok;
- fájlválasztó és drag-and-drop ugyanabba az import-intentbe;
- tervezett, korlátozott, hibás és üres állapot;
- import outcome és auditbizonyíték megjelenítése.

**Kilépési feltétel:** személyes próba igazolja, hogy a felhasználó érti: a
feltöltött dokumentum még nem Alíz tudása.

### E3 — Háromszereplős munkamenet

- `TeachingSession` és `MediatedTurn` szerződés;
- Felhasználó/LLM/Alíz vizuális és gépi szerepelválasztása;
- eredeti és közvetített szöveg összekapcsolása;
- provider consent, timeout, hiba és local-only fallback;
- teljes, payloadminimalizált esemény- és állapotnapló.

**Kilépési feltétel:** egy rövid forrásrészletnél minden fél mondata és minden
LLM-átalakítás visszakövethető.

### E4 — Feldolgozás és tudásjelöltek

- biztonságos szövegkinyerő adapter szűk formátumkörrel;
- determinisztikus szegmentálás és forráshivatkozás;
- Alíz Language System feldolgozása;
- KnowledgeObject-jelöltek és kapcsolatjavaslatok;
- bizonyosság, negatív tudás és konfliktuskezelés.

**Kilépési feltétel:** minden jelölt pontosan visszavezethető a változatlan
forrás egy szegmentumára és a feldolgozó verziójára.

### E5 — Validator és emberi review

- Teacher és Validator szerepének technikai elkülönítése;
- ugyanazon provider/modell használatának látható kockázatjelzése;
- review queue és javítási kör;
- külön forrásjóváhagyás, állításjóváhagyás és kanonizálási jóváhagyás;
- lejáró, egyszer használható approval és replay-védelem.

**Kilépési feltétel:** konfliktusos állítás nem kanonizálható feloldás vagy
explicit, indokolt emberi döntés nélkül.

### E6 — Kanonikus írás és visszaállítás

- tranzakciós Knowledge/Memory írás;
- verzió, supersession, visszavonás és rollback;
- `CanonicalizationReceipt` és integritási bizonyíték;
- sikertelen tárolásnál teljes visszagörgetés;
- Dashboardon friss kanonikus állapot.

**Kilépési feltétel:** egy jóváhagyott jelölt egyszer írható be, duplikált
jóváhagyás nem ismételhető meg, a rekord visszavonható és auditálható.

### E7 — Saját neurális réteg csatlakozási alap

- modellregiszter és kompatibilitási szerződés;
- kikapcsolható, read-only inference-port;
- strukturált domainek és kimeneti korlátok;
- modellverzió-, provenance-, benchmark- és rollback-követelmény;
- javaslat és kanonikus döntés kötelező szétválasztásának negatív tesztjei.

**Kilépési feltétel:** a neurális komponens cserélhető vagy kikapcsolható a
Knowledge, Core és Dashboard működésének elvesztése nélkül.

### E8 — Első végponttól végpontig tartó Alpha-tanítás

- egy kicsi, jóváhagyott 01-es forráscsomag;
- Finder- és Dashboard-importút kipróbálása;
- LLM-mel és local-only módban végzett összehasonlító feldolgozás;
- legalább egy konfliktus és egy visszautasított jelölt;
- jóváhagyott kanonikus rekord és rollback-próba;
- személyes érthetőségi és használhatósági acceptance a `USER_TESTS.md`-ben.

**Kilépési feltétel:** a teljes út bizonyított, de ez még nem engedélyez
automatikus tömegtanítást.

## 11. Kötelező tesztmátrix

- séma- és verziókompatibilitás;
- sérült, tiltott, túlméretes, symlinkes és duplikált fájl;
- hash-eltérés és futás közbeni forrásváltozás;
- parser-, provider-, Language System-, Validator- és Storage-hiba;
- offline/local-only működés és hozzájárulás-visszavonás;
- szerep- és eredetjelölés elvesztésének regressziója;
- konfliktusos vagy alacsony bizonyosságú jelölt blokkolása;
- approval lejárat, replay és másik sessionből történő felhasználás;
- kanonikus írás részleges hibájának rollbackje;
- Dashboard token-, same-origin- és payloadszivárgási ellenőrzés;
- újraindítás, crash recovery és félbemaradt feldolgozás folytathatósága;
- személyes próba Finder-importtal és Dashboard-feltöltéssel.
- külső komponens verzió-, licenc-, checksum- és letilthatósági ellenőrzése;
- upstream verziódrift, komponenskiesés és natív/fake fallback próbája.

## 12. Kiadási és adatvédelmi kapuk

- A Befogadó tár tartalma nem release-artifact és nem kerül Gitbe.
- Tesztcsomag csak mesterséges vagy publikálható, licencelt tartalmat
  tartalmazhat.
- Távoli LLM csak látható provider/adatút és szükséges hozzájárulás mellett
  kaphat minimalizált Context Packet.
- Napló, telemetria és hibajelentés nem tartalmazhat nyers dokumentumot vagy
  beszélgetési payloadot.
- Backup és visszaállítás külön kezelje az eredeti forrást, a Registryt, a
  feldolgozási eredményt és a kanonikus tudást.
- A teljes funkció technikai zöld állapota nem jelent személyes vagy release-
  elfogadást.
- Külső kód vagy runtime csak rögzített upstream-verzióval, licencevidence-szel,
  SBOM-bejegyzéssel, integritásellenőrzéssel és visszagörgethető aktiválással
  kerülhet kiadási jelöltbe.

## 13. Döntési pontok a 01.Z lezárásakor

1. a Language System végleges belső moduljai és szerződései;
2. a 01-es tudásontológia és kanonikus fogalmi azonosítók;
3. a saját neurális modellek konkrét architektúrája és tanítási algoritmusa;
4. az LLM és a saját Language/Neural rendszer pontos munkamegosztása;
5. a Dashboard végleges tanítási mezői és műveletei;
6. a tervezési `ALÍZ EDU-01-GATE` felbontása végleges Core, Cognition,
   Knowledge, Memory, Context, Interaction, Security, Skill és Dashboard
   sprintazonosítókra.

Ezek lezárásáig csak olyan adapter, Registry, tesztfixture és állapotgép
implementálható, amely nem teszi véglegessé a még formálódó 01-es tartalmi
struktúrát.
