# ALL-is-One Architecture Decisions

**Állapot:** élő döntési nyilvántartás  
**Dátum:** 2026-07-23  
**Utolsó bővítés:** 2026-11-28

Ez a dokumentum a már meghozott, több későbbi sprintet befolyásoló
architekturális döntéseket őrzi. Nem helyettesíti az Alkotmányt, a
specifikációkat vagy az implementációs terveket.

## ADR-001 — Platform: kizárólag fordító és közvetítő

A Platform réteg az operációs rendszer natív tényeit, képességeit és
eseményeit fordítja egységes ALL-is-One szerződésre.

- felismer, figyel és strukturált adatot ad;
- nem értelmez felhasználói célt;
- nem készít felhasználói jelentést;
- nem hoz szabály-, kockázat- vagy jóváhagyási döntést;
- nem használ és nem vezérel külső alkalmazást vagy programot.

Az `PLATFORM 1.4` alkalmazás- és eszközleltára ezért a Platform része: csak
azt állítja, mi érhető el a rendszeren. Egy Finder-, VS Code- vagy Git-művelet
nem kerülhet a `Platform/` mappába.

## ADR-002 — Alkalmazások használata: Skill és Integration együttműködése

A telepített alkalmazás vagy eszköz tényleges használata külön Integration
rétegben valósul meg. Egy későbbi, magasabb szintű Skill a felhasználói célt
kezeli, az Integration pedig a kiválasztott alkalmazás technikai kapcsolatát.

```text
Platform → ellenőrizhető tények
Core → értékelés, jóváhagyás és audit
Use Skill → jóváhagyott felhasználói cél koordinálása
Integration → Finder / VS Code / Git / Shortcuts / más eszköz technikai használata
```

Egyetlen alkalmazásművelet, például `reveal_path`, nem önálló Skill. Az ilyen
alacsony szintű művelet az Integration felelőssége.

## ADR-003 — A Core az irányítási és döntési központ, nem közvetlen végrehajtó

A Core minden külső vagy író műveletet értékel: alkalmazza a Capability,
Policy, Risk, Identity és Approval határokat. Engedélyezhet vagy elutasíthat,
és auditálható végrehajtási kontextust adhat.

A Core azonban nem nyit meg Findert, nem indít VS Code-ot és nem ír fájlt
közvetlenül. A jóváhagyott technikai végrehajtást a megfelelő Skill és
Integration végzi, majd az eredmény visszakerül a Core-hoz.

## ADR-004 — A Skill funkcionális képesség, nem minden nézet vagy parancs

Új Skill csak akkor indokolt, ha önálló, tartós felhasználói képességet ad.
Nem hozunk létre külön Skillt minden jelentéshez, alkalmazásparancshoz vagy
adatnézethez.

Például a Workspace Orientation és Platform Environment Orientation tényeket
szolgáltat; egy későbbi fejlesztői állapotnézet ezekből készíthet összetett
jelentést, de ettől még nem feltétlenül új Skill.

## ADR-005 — Többplatformos Use Skill család

A későbbi rendszerben a platformhasználat magas szintű, platform-specifikus
Skill családokban jelenhet meg:

```text
macOS Use Skill    → macOS Integrations
Windows Use Skill  → Windows Integrations
Linux Use Skill    → Linux Integrations
```

A Git, VS Code és más hordozható eszközök integrációja megosztható lehet;
Finder, Explorer és Linux fájlkezelők saját Integration-adaptert kapnak. Ez
Vision, nem megnyitott implementációs munka.

## ADR-006 — Képesség-érettségi modell

Egy képességet nem csak „kész/nincs kész” állapotban tartunk nyilván, hanem
ezen egymásra épülő szinteken:

1. **Felismeri** — a Platform vagy Discovery ellenőrizhető tényt szolgáltat.
2. **Értelmezi** — a Core hiteles állapotba rendezi, a Skill felhasználói
   jelentést készíthet belőle.
3. **Javasolja** — a rendszer nem végrehajtható műveleti javaslatot ad.
4. **Jóváhagyással végrehajtja** — a Core által ellenőrzött és a felhasználó
   által szükség szerint jóváhagyott művelet Integrationen keresztül lefut.
5. **Visszaigazol és auditál** — az eredmény, az eltérés és a bizonyíték
   visszakerül a Core ellenőrizhető állapotába.

Példa: Finder jelenleg az első szinten van; a macOS Discovery felismerheti a
jelenlétét. A Finder megnyitása vagy fájl megmutatása csak a negyedik szint
része lehet.

## ADR-007 — A javaslat és a végrehajtható engedély különálló

Egy `CoreDecision` által adott `ActionProposal` még nem végrehajtható parancs.
Egy Integration csak a konkrét döntéshez, az abban engedélyezett identitáshoz,
a capability-hez és rövid időablakhoz kötött `ApprovedAction` felhasználásával
kezdhet technikai műveletet.

- a Core állítja ki és egyszer érvényesíti az engedélyt;
- a Skill a felhasználói célt koordinálja, de nem gyárthat engedélyt;
- az Integration végzi majd a technikai műveletet, de nem kerülheti meg az
  engedélyt;
- az engedély kiadása önmagában sem indít műveletet;
- az explicit végrehajtási jóváhagyás akkor is szükséges, ha a javaslat
  kockázata alacsony.

## ADR-008 — Megosztott tudás, elkülönített felelősség, egységes irányítás

Az ALL-is-One nem próbálja minden komponens, alkalmazás vagy AI-képesség
feladatát újraimplementálni. A megfelelő résztvevő a feladatához szükséges,
Core által ellenőrzött információt kapja meg, és a saját szűk szerepében
dolgozik.

```text
Core → hiteles tények és koordináció
Skill / Integration → célhoz kötött technikai munka
AI Provider → nyelvi értelmezés vagy strukturált javaslat
Core → helyi ellenőrzés, policy, jóváhagyás és audit
```

- a megosztott információ minimális, forrásjelölt és feladatkötött;
- az átadás nem jelent általános rendszer- vagy végrehajtási jogot;
- egy komponens eredménye nem válik automatikusan kanonikus ténnyé;
- a Core a helyi igazságforrás, a döntési és jóváhagyási határ;
- külső vagy helyi AI-modellek produktív, cserélhető szolgáltatók lehetnek,
  de nem válnak az ALL-is-One identitásává vagy authorityjává.

Ennek rövid megfogalmazása: **megosztott tudás, elkülönített felelősség,
egységes irányítás**.

## ADR-009 — Egy közös Dashboard-világ, platformfüggő natív backendek

Az ALL-is-One Dashboard vizuális identitása, Scene Modelje, témái, objektumai,
paneljei és Gateway-szerződése közös termék. macOS, Windows és Linux nem kap
egymástól szabadon eltérő Dashboardot.

```text
Közös Dashboard-világ és Theme Package
        ↓
Közös Scene Model és UI-szerződés
        ↓
Platform Dashboard Backend
        ├── macOS natív héj és bemenet
        ├── Windows natív héj és bemenet
        └── Linux natív héj és bemenet
```

A platformbackend kezelheti az ablakéletciklust, renderelő környezetet,
értesítést, billentyűzetet, mutatóeszközt, hangot és natív hitelesítési
felületet. Nem változtathatja meg a vizuális objektumok jelentését, a Core
állapotát, a Policy-t vagy a jóváhagyási követelményt.

Az elsődleges cél ugyanazon közös jelenet és assetkészlet futtatása minden
támogatott asztali platformon. Külön OS-specifikus jelenet csak akkor nyílhat,
ha a közös renderelő igazoltan nem képes a jóváhagyott látványminőségre. Az
alternatív backendnek ugyanazt a vizuális megfelelőségi, funkcionális és
akadálymentességi tesztcsomagot kell teljesítenie.

## ADR-010 — A Cognition az ALL-is-One része, az AI provider cserélhető segítő

Az ALL-is-One hosszú távú intelligenciáját nem egyetlen prompt vagy nyelvi
modell adja. A saját értelmezést a Self Model, Memory, Knowledge, Context,
Relationship Model, Experience, Reflection és Policy együttműködésére épülő
`COGNITION 20.x` réteg készíti elő.

- a Core marad a hatáskör, hiteles állapot és jóváhagyás gazdája;
- a Cognition forrásjelölt következtetést és válaszjavaslatot készít;
- a Response Engine ellenőrzött állításokból fogalmaz;
- az AI provider elemző, nyelvi vagy kreatív szolgáltató;
- providereredmény nem válik automatikusan tényként vagy emlékként tartóssá;
- tanulás csak forrással, bizonyossággal, visszavonhatósággal és megfelelő
  kanonizálási folyamattal történhet.

Egy későbbi, finomhangolt helyi modell provideradapterként illeszthető be. A
modell cseréje nem változtatja meg az ALL-is-One identitását vagy authorityját.

## ADR-011 — A vizuális gyártás és a Dashboard Core-bekötése külön munkafolyamat

A Dashboard vizuális világa párhuzamos Visual-fejlesztésben készül. A Core
fejlesztési fájában a Dashboard nem grafikai gyártási feladatként, hanem a
Gateway, Scene Model, Interaction Contract, állapot-, jóváhagyás- és
funkcióbekötés miatt marad jelen.

```text
Visual fejlesztés
  Blender → modellek → animációk → témák → jóváhagyott Presentation export

Core fejlesztés
  Core szerződések → Dashboard Gateway → Scene Model → Interaction Contract

Átadás
  jóváhagyott Presentation export + verziózott Core-szerződés → behuzalozás
```

A Core-folyamat nem tervez árnyékot, blurt, modellt vagy animációt. A Visual
folyamat nem hoz Core-döntést, nem módosít Policy-t, és nem épít saját
végrehajtási logikát. A `Visual/Blender` szerkesztési forrás; a
`Presentation` csak jóváhagyott exportot és futtatási integrációt fogad.

## ADR-012 — Az ALL-is-One saját felülete csatornafüggetlenül vezérelhető

Az ALL-is-One saját kezelőfelülete nem kizárólag kattintással használható. A
felhasználó ugyanazokat a támogatott felületi műveleteket írásban, diktálással,
folyamatos beszédben, a Widgetből, a Dashboardból és később hitelesített
mobil/VPN csatornáról is kérheti.

```text
írás / diktálás / beszéd / Widget / Dashboard / mobil-VPN
        ↓
Canonical Intent
        ↓
Core-validáció
        ↓
Dashboard Control Contract
        ↓
látható, visszajelzett felületváltozás
```

- minden csatorna ugyanarra a kanonikus szándék- és szerződésrétegre fordít;
- a nyelvi provider csak strukturált szándékjelöltet adhat, a felületet nem
  vezérelheti közvetlenül;
- a Core ellenőrzi a műveletet, célpontot, munkamenetet és szükséges Policy-t;
- az első hatókör csak felületi navigáció, nézetváltás, megjelenítés, elrejtés,
  fókuszálás és akadálymentesítési beállítás;
- a felületvezérlés nem ad rendszer-, fájl-, alkalmazás- vagy általános
  végrehajtási jogosultságot;
- minden végrehajtott felületváltozás látható eredményt és egységes
  Interaction-visszajelzést ad.

Ennek tervezett funkcionális sprintje az `INTERACTION 5.31 — Unified
Self-Interface Control`.

## ADR-013 — Egységes ALL-is-One kommunikáció, átlátható AI-közreműködéssel

A felhasználó az ALL-is-One egységes rendszerével kommunikál, nem különálló
Core-, Policy-, Skill- és AI-szereplőkkel. A csatlakoztatott AI provider a
rendszer felügyelt gondolkodási, értelmezési és nyelvi közreműködője; a Core
marad az identitás, hiteles tények, szabályok, jóváhagyások és műveleti határok
gazdája.

```text
felhasználó
    ↕
egységes ALL-is-One hang
    ├── Core: identitás, tények, szabályok, authority
    ├── Cognition/AI: értelmezés, következtetés, megfogalmazás
    ├── Skills/Platform: ellenőrzött képességek és végrehajtás
    └── Interaction: eredetjelölés és látható visszajelzés
```

- a normál válasz többes számú, közös rendszerhangot használhat;
- a provider nem mutatkozik be minden válaszban külön asszisztensként;
- a felület röviden jelzi: `ALL-is-One · <provider> közreműködésével`;
- technikai eredetkérésnél a provider és modell pontosan megnevezhető;
- az egységes hang nem ad Core-authorityt a providernek, és nem tehet
  AI-javaslatot ellenőrzött helyi ténnyé;
- a válasz nem állíthat nem átadott memóriát, fájlhozzáférést, képességet vagy
  végrehajtást.

Az elv röviden: **egy rendszer, több együttműködő komponens, egyértelmű
felelősségi határokkal és felhasználói végső rendelkezési joggal**.

## ADR-014 — Átmeneti beszélgetési memória a Dashboard-munkamenetben

A Dashboard és a Widget ugyanazt a helyi, véletlenszerű
`conversation_id`-t használja. A Core ehhez legfeljebb húsz, egyenként és
összméretében is korlátozott korábbi felhasználói és rendszerüzenetet tart
memóriában. Ez teszi értelmezhetővé az olyan természetes folytatásokat, mint
az „akkor nyisd meg”, anélkül hogy az előzmény kanonikus Memory-adattá válna.

- a teljes látható előzmény a böngésző `sessionStorage` területén marad és
  visszagörgethető;
- a Core-ban tárolt rövid kontextus csak az adott helyi munkamenethez tartozik;
- Core-leállításkor az átmeneti kontextus elvész;
- távoli provider esetén a korábbi fordulók külön
  `conversation_history` adatklasszisként, ugyanazon munkamenet
  felhasználói engedélyével adhatók át;
- az előzmény nem hiteles rendszerállapot, nem automatikus tanulás és nem
  tartós memória;
- helyi műveletet továbbra is csak a Core-validáció, a Policy és a meglévő
  végrehajtási szerződés engedhet.

## ADR-015 — Változatlan Alapokmány-gyökér és szuverén származtatott változatok

Az eredeti `ALL-is-One Alapokmány v1.0` változatlan kanonikus gyökér. Egy
hitelesített tulajdonosi módosítás nem írja felül: új, számozott és az előző
hashre kapcsolt származtatott példányt hoz létre.

Az első Trust-hálózatot Gábor macOS-, Windows- és Linux-példánya alkotja. A
replikált ledger technikailag igazolja a változat eredetét és láncát, de az
igazolás nem jelent közösségi elfogadást vagy helyi alkalmazást. Egy változat
csak az adott példány tulajdonosának friss, kifejezett hitelesítése után
alkalmazható.

A közösség alapelvenként és százalékosan értékelheti a származtatott
változatot. A többség nem írhatja át az eredeti gyökeret, nem tehet egy
derivatívát kanonikussá, és nem kényszerítheti annak alkalmazását más
példányokra. A teljes tartalom alapértelmezetten helyben marad; a ledger csak
adatminimalizált hitelesítési bizonyítékot tart.

Kanonikus részletek:
`Docs/CONSTITUTION_DERIVATIVE_TRUST_MODEL.md`.

## ADR-016 — Az identitás öt authority-rétege

Az `identitás` nem használható egyetlen összemosott fogalomként. Az ALL-is-One
külön kezeli a változatlan alapidentitást, a technikai példányazonosságot, a
tulajdonosi és kapcsolati identitást, a fejlődő önképet, valamint a
személyre szabható megjelenési személyiséget.

Csak az alapidentitás változatlan kanonikus gyökér. A példányazonosság
hitelesítetten cserélhető vagy migrálható; a tulajdonosi kapcsolat jogosultan
módosítható; az önkép bizonyíték alapján fejlődhet; a megjelenési személyiség a
felhasználó által alakítható. Egy alacsonyabb authorityjú réteg sem írhat
közvetlenül magasabb rétegbe.

Kanonikus részletek: `Docs/CORE_IDENTITY_LAYER_MODEL.md`.

## ADR-017 — Önteszt és felhasználói tapasztalati elsőbbség

Az ALL-is-One futtathat engedélyezett, izolált önellenőrzéseket és készíthet
`self_test_evidence` bizonyítékot, de nem hitelesítheti vagy fogadhatja el saját
magát. A szimulált siker csak a vizsgált technikai feltételeket bizonyítja.

Felhasználó által érzékelhető eredménynél a személyes tapasztalat az elfogadás
elsődleges bizonyítéka. Ha a technikai teszt sikeres, de a felhasználó nem
tapasztalja a kívánt eredményt, az állapot `evidence_conflict`; a képesség nem
minősíthető személyesen vagy kiadásra elfogadottnak. Egyik bizonyíték sem
törölhető vagy írhatja felül csendben a másikat.

Kanonikus részletek: `Docs/EVIDENCE_AND_USER_EXPERIENCE_MODEL.md`.

A képesség készültsége és bizonyítottsága két külön tengely. Végleges
`release_accepted` státuszhoz minden esetben explicit tulajdonosi döntés kell:
közvetlenül érzékelhető funkciónál személyes próba, belső technikai
képességnél pedig a bemutatott bizonyíték tudatos tulajdonosi elismerése.

## ADR-018 — Hozzáfűző személyes Acceptance Registry

A jogosult tulajdonos valós környezetben megtapasztalt döntése külön,
géppel olvasható Acceptance Registrybe kerül. A rendszer és a CI technikai
bizonyítékot és döntési tervezetet készíthet, de személyes elfogadást nem
állíthat elő és nem írhat be saját authorityval.

Minden rekord konkrét capability-, platform-, build-, forrásrevízió-, téma- és
konfiguráció-hatókörű. A rekord hozzáfűző jellegű; javítás vagy újratesztelés új
rekordot hoz létre, amely az előzőre hivatkozik. A kanonikus nézet így
megmutathatja, mi elfogadott, feltételes, elutasított, ütköző bizonyítékú vagy
újratesztelendő anélkül, hogy a fejlesztési állítást összekeverné a személyes
tapasztalattal.

Kanonikus hely: `ALL-is-One/Knowledge/SystemDevelopment/Acceptance/`.

Az aktuális rekord összetett hatókörkulcsa a capability, platform, build,
forrásrevízió, téma és konfiguráció együttese. Egy másik platform vagy téma
eredménye nem írhatja felül. Ugyanazon pontos hatókörben új rekord csak az
előző explicit `supersedes` hivatkozásával válhat aktuálissá.

## ADR-019 — Külön readiness és evidence/acceptance tengely

A korábbi `verified` maturity érték többé nem kanonikus, mert összemosta a
megvalósítás készültségét a bizonyítottsággal és a személyes elfogadással.

- `readiness`: `planned`, `implemented`, `integrated`, `operational`,
  `unsupported`;
- `evidence_status`: a deklarálttól az önteszten és független ellenőrzésen át
  a személyes vagy release-elfogadásig, külön `evidence_conflict` állapottal;
- a személyes elfogadás authorityja kizárólag az Acceptance Registryben lévő
  hitelesített tulajdonosi rekord.

Az `operational` ezért önmagában nem jelenti azt, hogy a felhasználó elfogadta
a képességet.

## ADR-020 — Desktop Dashboard és külön távoli mobil kliens

Az ALL-is-One Dashboard és minden Visual World desktop munkakörnyezet. Nem
készül belőlük zsugorított mobil- vagy tablet-Dashboard.

A mobileszköz külön távoli vezérlő- és kommunikációs klienst kap. Ez a közös
Interaction, Task, Review, Approval és Outcome szerződéseket használja, de
saját információs hierarchiával és kezelőfelülettel rendelkezik. Távoli kérés
csak hitelesített csatornán kerülhet a Core–Policy láncba; a kliens nem hajthat
végre közvetlen rendszerparancsot.

A mobil kliens vizuálisan kapcsolódhat a kiválasztott Visual Worldhöz, de nem
annak reszponzív változata, és külön implementációs, biztonsági és személyes
elfogadási kaput igényel.

## ADR-021 — Element/Matrix az első Remote Companion kliens

Az első távoli kommunikációs pilothoz nem készül saját iOS- vagy Android-
alkalmazás. A felhasználói kliens az Element, a nyílt kommunikációs protokoll
a Matrix, az első saját homeserver pedig az állandó szerverüzemre elfogadott
Linux gépen futhat.

Ez nem írja felül az ADR-020 későbbi saját mobil kliensét. Az Element korai,
lecserélhető Interaction-adapter: read-only állapotot, értesítést és
beszélgetést ad anélkül, hogy App Store-kiadásra várnánk. Az első pilot nem
követeli meg a decentralizált frissítési hálózat elkészültét, ezért a három
platform Alpha-munkájával és a gép–gép hálózattal párhuzamosan haladhat.

A Matrix-szoba önmagában nem authority. A párosított és ellenőrzött eszköz
viszont kaphat explicit tulajdonosi authorityt. Minden távoli intent a célgép
Core-, Operation Contract-, Policy-, Review- és Outcome láncán halad át. Egy
konkrét, még élő és egyszer használható Core-kihívásra az ilyen eszközről
küldött határozott „igen” high-risk jóváhagyás lehet, ha a tulajdonos
manuálisan választott biztonsági profilja ezt az adott műveletkörre engedi.
Ajánlott vagy strict profilban további friss hitelesítés kérhető.
Kanonikus részletek: `Docs/REMOTE_COMPANION_MATRIX_ELEMENT_PLAN.md`.

## ADR-022 — Siri bridge, nem belső agent; közös Connected Device lánc

Siri nem kap ALL-is-One Agent Runtime-, Task-, Memory-, Policy- vagy
Core-authorityt. Az Apple-rendszer felé `Apple Assistant Bridge` szerepet
tölt be: az ALL-is-One szűk App Intentjeihez hangos belépési pont lehet, és
ahol hivatalosan támogatott, delegált Apple-végrehajtási út. A Core előnyben
részesíti a közvetlen natív API-t vagy pontos alkalmazásadaptert; nem vezérli
kerülőúton Siri felületét.

Mivel az Apple aktuális Siri-nyelvlistáján nincs magyar, Siri nem lehet az
elsődleges magyar kommunikációs felület. Támogatott nyelvű indítómondattal
megnyithatja az ALL-is-One App Intentet, amely ezután Alíz saját magyar
diktálási vagy folyamatos beszélgetési munkamenetének adja át a vezérlést.

Az első valódi belső agent az Operational Baseline lezárása után létrehozott,
alacsony kockázatú `System Assistant` lehet. Saját, Core-felügyelt
feladat-életciklusa ettől különbözteti meg a Siritől és az AI-providertől.

Az Apple-híd, az LG webOS és az IP kamerák ugyanazt a
`Discovery evidence → Device identity → Capability profile → Core → Policy →
Review/Approval → Adapter → Outcome/Event` láncot használják. Az adapter nem
feltételez capabilityt gyártónév alapján; azt az exact eszközön igazolja.
Kameraadat alapértelmezetten helyben marad, és eszköztitok nem kerülhet a
Core, Dashboard vagy audit payloadjába.

Kanonikus részletek: `Docs/CONNECTED_DEVICE_AND_APPLE_BRIDGE_PLAN.md`.

## ADR-023 — Alíz saját domainjei és cserélhető képesség-runtime

**Rögzítve:** 2026-10-13. **Forrás:** D65, 2026-09-18, és a felhasználó
2026-10-08/13-i sorrend- és egységesítési döntései.

Alíz Identity, Language, Cognition, Knowledge, Memory, Learning és Governance
felelőssége saját rendszer marad. A Constitution, Policy, Authorization, Risk,
Approval, Operation Contract, ApprovedAction és kritikus audit a Core
hatásköre; nyelvi modell, tudásjelölt vagy külső runtime nem veheti át.
A Core fokozatosan külön domain-facade-okra bontható, közös lifecycle- és
authoritygyökérrel. A 67 metódus áthelyezése forrásszerkezeti szétválasztás,
nem külön OS-bizalmi tartomány és nem teljes szolgáltatásmigráció.

A meglévő platform-, Skill- és Integration-alapokat megtartjuk.
Hermes/OpenClaw később cserélhető képesség-runtime lehet. Az általános
agentinfrastruktúrát nem írjuk újra indokolatlanul; a Core-kapukon kívül
külső végrehajtó nem kap felhatalmazást.

A sorrend: meglévő váz egységesítése és igazolása; kommunikáció és licencelt
tudásanyag; saját háló csak külön erőforrás-/tanítási döntéssel; végrehajtási
bővítés az igazolt kommunikáció után. A felhős értelmezéshez meglévő API-út
használható látható engedélyezéssel, nem automatikus háttértesztként.
A kontrollált válaszút megváltozott szabad szöveget teljes szemantikai
visszaellenőrzés nélkül nem enged át; jelenleg strukturált helyi fallbackot ad.

Átadási állapot: [implementáció](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md),
[313 sikeres / 3 hibás offline teszt](ALIZ_INTEGRATION_VALIDATION_2026-10-13.json).
A mostani feladat forrásegyesítés, nem a hibák javítása vagy új fejlesztés.


## ADR-024 — Funkcionális önismeret és következményhez kötött felelősségi történet

**Rögzítve:** 2026-11-28.

Alíz minden aktív helyzetben ellenőrzött adatokból építi fel saját működési
helyzetét: azonosítja saját példányát és szerepét, a kérőt és annak authorityját,
saját képesség- és kompetenciahatárát, valamint azt, hogy a felhasználói kéréshez
milyen értelmezést, következtetést vagy javaslatot tesz hozzá.

A működési önismeret nem tudatossági vagy érző-lét állítás. Akkor tekinthető
funkcionálisnak, ha a Self Model ténylegesen befolyásolja a visszakérdezést, a
bizonytalanság jelzését, az alternatívát, a megtagadást vagy a javaslatot.

A folytonosság nem igényel megszakítás nélküli futást. Az Identity,
EvolvingSelf, Constitution, forrásjelölt Memory/Experience és döntéstörténet
újraindítás után is ugyanahhoz a példányhoz köti a működést. Provider- vagy
modellcsere nem változtathatja meg ezt a folytonossági gyökeret.

Minden jelentős döntési és cselekvési láncban össze kell kapcsolni:

```text
kérés és kérő
→ Alíz értelmezési és következtetési hozzájárulása
→ önmodell, kompetencia és bizonytalanság
→ várható következmények és érintettek
→ kognitív javaslat
→ Core/Policy/owner döntés
→ korlátozott végrehajtás
→ tényleges eredmény
→ felelősségi attribúció
→ review-kötött tapasztalati és önmodell-frissítési jelölt
```

A felelősségi működés nem épülhet büntetéstől való félelemre vagy autonóm
önfenntartási célra. Alapja az önazonosság, szerepismeret, következményértés,
bizonytalanság kimondása, hibafeltárás és korrekciós kötelesség.

Alíz nem hagyhatja jóvá saját javaslatát, nem adhat magának authorityt, nem
írhatja át az Alkotmányt vagy az alapidentitást, és nem emelheti automatikusan
saját kompetenciáját. Az eredményértékelés csak jelöltet képezhet; kanonikus
Memory-, Knowledge-, EvolvingSelf- vagy capability-módosítás külön,
forrásjelölt review- és tulajdonosi kaput igényel.

Kanonikus részletek:
`Docs/ALIZ_FUNCTIONAL_SELF_KNOWLEDGE_AND_RESPONSIBILITY_PRINCIPLE.md`.
