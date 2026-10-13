# ALL-is-One Roadmap and First Release Target

> **Történeti munkasorrend, 2026-10-13-tól.** Az alábbi régi Alpha-prioritásokat
> az [új Alíz Developer Alpha](ALIZ_DEVELOPER_ALPHA_BASELINE.md) és az
> [aktuális sprintindex](WORKSTREAM_AND_SPRINT_INDEX.md) váltja fel.
> A biztonsági, integritási és tényleges kiadási ellenőrzések megmaradnak;
> az új Alíz-állapot nincs kiadásra elfogadva. Ez a terv nem indít teljes CI-t
> vagy más fejlesztést a mostani dokumentációs körben.


## Kötelező közeli termékirány

Az aktív főcím **Operational Baseline Consolidation**: release-integritás,
teljes CI, Capability Maturity Registry, egyetlen végig működő Developer Alpha
útvonal, rendezett packaging, majd regressziós kapuk mögötti fokozatos
felelősség-szétválasztás. Agent Runtime és további szélesítés csak ezek után
nyílhat meg. Részletes sorrend és állomáskapuk:
`Docs/OPERATIONAL_BASELINE_CONSOLIDATION_PLAN.md`.

**Dátum:** 2026-07-23  
**Állapot:** tervezési irány; a jelenlegi sprinten kívül nem engedélyez új
implementációt.

Az elsődleges funkcionális munkaterületi azonosítókat és a korábbi történeti
sprintszámok megfeleltetését a `Docs/WORKSTREAM_AND_SPRINT_INDEX.md` tartja
nyilván.

A teljes, hosszú távú képességfa — beleértve a Vision állapotú területeket és
a később tudatosan elvetett elemek naplóját — a `Docs/CAPABILITY_TREE.md`
dokumentumban található.

## Kiinduló termékcél

Az ALL-is-One a digitális világ bonyolultságát csökkenti. A felhasználó a
célját fogalmazza meg; a rendszer átláthatóan és biztonságosan segít annak
elérésében. Nem az a cél, hogy a felhasználót informatikussá képezze, és nem
az a cél, hogy a rendszer elvegye tőle az irányítást.

A rendszer különböző részletességi szinteken szolgál:

- **egyszerű használat:** közérthető, célközpontú kommunikáció;
- **haladó használat:** látható választások és nagyobb kontroll;
- **fejlesztői/diagnosztikai használat:** ellenőrizhető technikai részletek.

## Hosszú távú kommunikációs végcél

Az ALL-is-One végső felhasználói felülete nem parancsmezők és technikai
útvonalak halmaza. A felhasználó írásban vagy hanggal a **célját** mondja el;
a rendszer a meglévő, ellenőrizhető helyi képességekkel segít azt elérni.

Példa:

> „Nyisd meg az ALL-is-One projektmappát.”

A rendszer ilyenkor nem vár el pontos fájlrendszer-útvonalat. Helyi,
read-only kereséssel megkeresi a lehetséges célokat, a találatokat hiteles
tényként kezeli, majd a Core-on keresztül elkészíti a szükséges műveleti
javaslatot. Több találat esetén nem találgat és nem választ önkényesen:
közérthetően visszakérdez, írásban felsorolja, később hanggal felolvassa a
választási lehetőségeket.

```text
Felhasználó: írott vagy kimondott cél
        ↓
Interaction: strukturált szándék
        ↓
helyi keresés és Platform-tények
        ↓
Core: ellenőrzött javaslat vagy tisztázó kérdés
        ↓
felhasználói válasz / jóváhagyás
        ↓
ApprovedAction → Skill / Integration → látható eredmény
```

A nyelvi modell később segíthet a mondat értelmezésében és a válasz
megfogalmazásában, de nem választ fájlt, nem állít elő helyi tényt és nem
kezdeményez végrehajtást. A hang ugyanennek az Interaction-szerződésnek egy
bejövő és kimenő adaptere; nem külön döntési út.

## Living Mind / Neural View

Az ALL-is-One későbbi, egyedi rendszerismereti nézete a Core hiteles
nyilvántartásaiból és a `COGNITION 20.30` System Graph alapjából épül. A
Living Mind automatikusan, de read-only módon jelenítheti meg a Core-t,
képességeket, Skilleket, tudást, memóriarétegeket, providereket, platformokat,
feladatokat, jóváhagyásokat és hibákat.

Nem váltja le az egyszerű Developer Alpha Dashboardot, nem tárol kanonikus
állapotot, és nem hoz döntést. Az adatmodell és egy könnyű prototípus
párhuzamosan előkészíthető; a teljes 3D nézet nem blokkolhatja az Alpha,
platformparitás vagy frissítési alap fejlesztését.

Részletes terv: `Docs/LIVING_MIND_NEURAL_VIEW_PLAN.md`.

## Alíz kognitív Foundation és bővíthető architektúra

A meglévő `COGNITION 20.0–20.30` alapra épülő következő kognitív irány nem
önálló modelltréning és nem automatikus önmódosítás. A Developer Alpha
strukturális kiterjesztése a `CORE 3.20` Identity Layer Contract,
`COGNITION 20.32–20.35` (Knowledge Object, ingestion/review/canonical intake,
Teacher/Validator mód, funkcionális koordináció) és `MEMORY 9.5` Foundation
Knowledge csomag köré szerveződik.

Az első cél a bizonyítható eredetű, személyes memóriától elkülönített tudás;
nem egy teljesen feltöltött közös világnézet. A hangos Alpha később
`INTERACTION 5.51` alatt kap bizonytalanságkezelést és célzott
visszakérdezést. A beszélőazonosítás/biometria, a Hermes/OpenClaw külső runtime
adapter és a compliance-kontrollmátrix külön, nem blokkoló kutatási kapu marad.

Részletes sorrend és változatlan authority-határok:
`Docs/ALIZ_COGNITIVE_FOUNDATION_AND_EXTENSION_ROADMAP.md`.

## Első kiadási célok

## Fejlesztési korszakok és jelenlegi mérföldkő

```text
Foundation  — architekturális alapozás: elkészült
Operational — valódi felhasználói munkafolyamatok: aktív
Cognitive   — bizonyítékalapú helyi értelmezés: megnyílt
Distributed — több példány és hiteles képességcsere: Vision
```

Az Operational Baseline állapotát három külön tengelyen tartjuk nyilván:

```text
Operational Baseline 0.1
Architecture: Complete
Release validation: Pending
Product UI: In development
```

Ez nem teljes termékkiadási készültséget jelent. A személyes Voice-validáció,
a natív friss hitelesítés, egyes Integration-ellenőrzések, a teljes baseline
validáció és a termék Dashboard még nyitott. A sprintfa mellett a konkrét
képességek érettségét a `CAPABILITY_LEVELS.md` L0–L6 modellje jelöli.

### ALL-is-One Operational Baseline 0.1 — macOS Developer Preview

Ez az első olyan cél, ahol az ALL-is-One már stabilan bevonható a saját
fejlesztési munkába és az ember–rendszer kommunikációba. Nem általános
fogyasztói kiadás és nem többplatformos ígéret.

**Kiadási feltételek:**

1. Telepíthető, dokumentált macOS-indítás és tiszta leállítás.
2. Egyszerű helyi kommunikációs felület: szöveges kérés, állapotjelzés és
   közérthető válasz; fejlesztői módban diagnosztikai részletek.
3. A helyi AI explicit, adatminimalizált használata; provider- és
   modellállapot érthető megjelenítése.
4. Read-only System Orientation és első fejlesztői/workspace-orientált,
   capability-ellenőrzött Skill. Külső vagy író művelet csak külön,
   jóváhagyott határon keresztül jelenhet meg.
5. Stabil local Storage, indítási hibakezelés, alapdiagnosztika és a jelenlegi
   tesztkör automatizált ellenőrzése.
6. A támogatott macOS- és hardverkör egyértelmű dokumentálása.

### ALL-is-One 1.0 — Personal macOS Release

Az első szélesebb körben használható, egy személy saját macOS környezetében
futó kiadás. A cél nem a teljes operációs rendszer helyettesítése, hanem az
első valóban egyszerű és biztonságos digitális partnerélmény.

**További feltételek a 0.1-hez képest:**

1. Egyszerű, nem fejlesztői kommunikációs felület szöveges használathoz;
   hangalapú be- és kimenet csak külön, explicit engedéllyel.
2. Helyi fájl- és Workspace-segítség: olvasási műveletek, keresés és
   magyarázat; minden módosítás előnézettel és szükség szerinti jóváhagyással.
3. A macOS-adapter által biztonságosan elérhető hasznos képességek célzott
   használata: fájlok, értesítések, hang, kamera/videó és más eszközök csak
   külön Skillben, a minimális jogosultság elvével.
4. Első telepítési/onboarding folyamat, helyi tulajdonosi és helyreállítási
   terv állapotának egyértelmű kezelése.
5. Hordozható, ellenőrizhető backup/recovery alap és használható
   hibajelentés/diagnosztika.
6. Kiadási integritás és legalább első System Integrity Guard ellenőrzés a
   kezelt ALL-is-One összetevőkre.

## Sprint-sorrendezési elv

A sprint-ek sorrendjét elsődlegesen az egymásra építhetőség, a biztonság és a
bizonyítható használhatóság határozza meg; nem a látványosság vagy a Skill-ek
darabszáma.

1. Egy magasabb szintű képesség előtt elkészülnek és tesztelhetők az általa
   használt Runtime-, Identity-, Capability-, Storage- és Security-határok.
2. Kommunikációs felület csak olyan Self Modelre épülhet, amely egyértelműen
   jelzi az ismert, nem konfigurált, ismeretlen, módosult és nem implementált
   állapotokat.
3. Minden író, külső vagy fizikai hatású képességet megelőz a megfelelő
   előnézet-, policy-, jóváhagyás- és végrehajtási határ.
4. A platformképességek szerződése előbb készül el, mint az azokat használó
   platformfüggetlen vagy platform-specifikus Skill.
5. Egy kiadási mérföldkő egy teljes, ember által használható munkafolyamatot
   bizonyít — nem önkényesen kiválasztott funkciók vagy Skill-ek számát.
6. Egy sprint továbbra is egyetlen, konkrét célt valósít meg. A jövőbeli ötlet
   roadmapbe kerül, de nem tágítja ki a futó sprintet.

Az Operational Baseline 0.1 első referenciamunkafolyamata a saját fejlesztés
biztonságos támogatása: projekt áttekintése, keresés, elemzés, javaslat és
előnézet. A későbbi végrehajtás kizárólag külön jóváhagyási és integritási
határral válhat a folyamat részévé.

## Elfogadott közeli sorrend — 2026-08-03

1. teljes macOS-kezelés az M1–M6 csomag szerint;
2. használható, személyesen validált Developer Alpha;
3. Constitution Integrity Guard és helyreállítási kapu;
4. Trust/Distribution Network a hiteles frissítésekhez és verziókhoz;
5. Windows végső felzárkózás, majd közös Mac–Windows validáció.

A Windows-fejlesztés ezzel nem törölt, hanem tudatosan a hálózati és
alkotmányvédelmi alap utánra került. A részletes biztonsági terv:
`Docs/CONSTITUTION_INTEGRITY_GUARD_PLAN.md`.

## Developer Alpha utáni és párhuzamos többplatformos tengely — 2026-08-07

A személyesen használható macOS Developer Alpha marad az elsődleges
termékcél. Az ettől elkülönített platformmunka párhuzamosan előkészítheti a
következő korszakot, de nem késleltetheti és nem ronthatja az Alpha elfogadott
napi útvonalait.

Ez a pontosítás a 2026-08-03-i sorrend Windowsra vonatkozó utolsó pontját
felváltja: a Windows és Linux paritás előkészítése már az Alpha mellett
haladhat, míg a hálózati összekötés csak a megfelelő identitási és biztonsági
kapuk után indulhat.

```text
macOS Alpha ─────────────── napi használat és javítás
Windows Alpha ───────────── platformparitási munka ─────────────┐
Linux Alpha + resident server                                  │
        │                                                       │
        ├→ Matrix/Element Remote Companion                      │
        │   read-only → beszélgetés → low-risk → kapuzott high-risk
        │                                                       ↓
        └──────────────────────────────→ példány- és eszközazonosság
                                                ↓
                                   hitelesített helyi hálózat
                                                ↓
                              ALL-is-One példányok együttműködése
                                                ↓
                          decentralizált frissítés és validáció
```

**2026-08-12-i pontosítás:** a kész Element kliensre és saját Matrix
homeserverre épülő Remote Companion kommunikáció nem várja meg a teljes
decentralizált hálózatot. A Linux-gép igazolt, állandó szerverüzeme után
read-only állapottal és beszélgetéssel párhuzamosan megnyitható. Távoli
platformművelet azonban csak a külön eszközazonossági, visszavonási és
célgépi Core–Policy kapu után engedhető. Kanonikus terv:
`Docs/REMOTE_COMPANION_MATRIX_ELEMENT_PLAN.md`.

### 1. Windows és Linux teljes adaptáció

- ugyanaz a Core-, Constitution-, Policy-, Operation Contract- és
  Interaction-szerződés működik minden platformon;
- az adapterek csak a natív tényeket és végrehajtást fordítják;
- capability-paritás nem azonos implementációt, hanem azonos, őszintén jelölt
  felhasználói eredményt jelent;
- minden platform külön személyes tesztet, telepítőt, frissítési és rollback
  próbát kap;
- a hiányzó platformképesség `unsupported` vagy `planned`, nem szimulált adat.

### 2. ALL-is-One példányok összekötése a helyi hálózaton

A helyi hálózat nem bizalmi határ. A kapcsolat csak akkor nyílhat meg, ha
minden példány rendelkezik ellenőrizhető identitással, és a párosítást a
felhasználó mindkét oldalon kifejezetten jóváhagyta.

Kötelező alapok:

- kölcsönös példányhitelesítés és titkosított csatorna;
- explicit párosítás, visszavonás és eszközlista;
- minimális, capability-alapú jogosultság példányonként;
- kérés-, jóváhagyás-, eredmény- és hibaprotokoll;
- replay-, downgrade- és illetéktelen hálózati felfedezés elleni védelem;
- payloadminimalizált audit és offline/felosztott hálózati viselkedés;
- távoli példány nem kerülheti meg a célgép helyi Core- és Policy-döntését.

### 3. Decentralizált frissítési és hitelesítési rendszer

A rendszer nem egyszerűen „legújabb verziót” keres. Hash-címzett, aláírt és
ellenőrizhető csomagokat, manifesteket és tesztbizonyítékokat cserélhet.

Minden frissítési jelölt tartalmazza legalább:

- tartalomhash és aláíró/publisher identitás;
- célplatform, kompatibilitás és szükséges capability-k;
- Constitution- és Policy-kompatibilitási eredmény;
- jogosultsági igények és adatútvonal-változások;
- reprodukálható tesztbizonyíték és kiadási állapot;
- migrációs terv, rollback és `last-known-good` hivatkozás.

Egy másik példány csak felfedezést, letöltési forrást vagy bizonyítékot adhat.
A célgép saját Trust-, Constitution Integrity- és Policy-rétege validál, a
felhasználó pedig a beállított kiadási szabály szerint hagy jóvá. A LAN-ról
érkező csomag sem válik automatikusan megbízhatóvá.

### 4. Remote Companion kommunikáció — korai párhuzamos pilot

Az első mobil/desktop távoli kliens a kész Element alkalmazás. Alíz egy
minimális jogosultságú Matrix adapteren keresztül kapcsolódik, a homeserver
pedig az állandó üzemre elfogadott Linux gépen futhat. Így nincs saját iOS-
alkalmazás és App Store-kiadás az első teszthez.

A fokozatok:

1. read-only állapot és értesítés;
2. folytonos, titkosított írásos beszélgetés;
3. párosított eszközről érkező, allowlistelt low-risk műveleti kérés;
4. konkrét Core-kihíváshoz kötött high-risk jóváhagyás;
5. hang és további erős mobilhitelesítés külön későbbi szerződéssel.

Egy általános Matrix-üzenet nem automatikus jóváhagyás. A párosított,
hitelesített és jogosult eszközről egy konkrét, még élő, egyszer használható
Core-kihívásra adott „igen” viszont a manuálisan választott biztonsági profil
szerint high-risk jóváhagyási bizonyíték lehet. A Linux homeserver ettől nem
kap Core-authorityt, és másik gép helyett sem dönthet.

### 5. Saját mobil kommunikáció és feladatvégzés — későbbi kiterjesztés

A mobil kliens nem közvetlen gépvezérlő és nem nyitott Dashboard-port. A
meglévő Interaction- és Task-szerződések hitelesített távoli adaptere.

Kötelező termékhatárok:

- saját VPN vagy azzal egyenértékű titkosított elérési út;
- eszközpárosítás, visszavonható mobilidentitás és munkamenet-időkorlát;
- írás, diktálás, hangválasz, állapot és feladatkövetés;
- a tervezett művelet, kockázat, célgép és eredmény mobilon is látható;
- high-risk műveletnél a célgép Policy-je dönti el, elegendő-e a mobil
  megerősítés vagy helyi/friss hitelesítés szükséges;
- kapcsolatvesztés nem jelenthet ismeretlen állapotú, háttérben folytatódó
  műveletet;
- elveszett mobil azonnal visszavonható anélkül, hogy a Core állapota sérülne.

### Kapunyitási szabály

Az egymásra épülő rétegek nem ugorhatók át:

1. platformparitás előtt nincs közös többgépes képességígéret;
2. példányazonosság előtt nincs hálózati Core-kommunikáció;
3. Trust és rollback előtt nincs hálózati frissítéstelepítés;
4. hitelesített Remote Access előtt nincs mobil műveletvégrehajtás; a
   read-only Matrix/Element kommunikáció ettől korábban tesztelhető;
5. high-risk chatjóváhagyás csak pontos művelethez kötött, egyszer használható
   Core-kihívásra, hitelesített és jogosult eszközről, a tulajdonos által
   választott biztonsági profil szerint fogadható el.

Mindegyik szakasz először zárt otthoni tesztkörnyezetben készül el. A
decentralizált hálózat nem csökkentheti a helyi tulajdonos kontrollját.

## Későbbi Security / Policy irányok — éles használati tapasztalat alapján

Ezek a megfigyelések nem nyitnak most implementációs sprintet. Akkor
finomítjuk őket, amikor az ALL-is-One rendszeres, valódi felhasználói
tesztkörnyezetben fut, és a követelmények tapasztalattal igazolhatók.

### Platformhoz igazodó használati munkamenet

Az ALL-is-One alapértelmezésben nem hoz létre saját, zavaró második
beléptetőrendszert. A platform feloldási és zárolási szabályaihoz igazodik:

- aktív, feloldott macOS-munkamenetben az egyértelműen kért, alacsony
  kockázatú műveletek (olvasás, megmutatás, megnyitás) természetesen
  használhatók;
- írási vagy létrehozási művelethez látható felhasználói megerősítés kell;
- törléshez, jogosultságokhoz, kulcsokhoz vagy távoli adatküldéshez a
  platform- és felhasználói szabály alapján erősebb, szükség esetén friss
  macOS-hitelesítés tartozhat;
- a helyi ALL-is-One munkamenet érvénytelenné válik zároláskor, alváskor,
  felhasználóváltáskor vagy egy későbbi, tulajdonos által beállított
  időkorlát lejártakor.

Hosszabb, tulajdonos által beállított inaktivitási idő után egy későbbi
erősítési szabály kérheti a macOS saját Touch ID- vagy jelszó-hitelesítését
az ALL-is-One munkamenet folytatásához. Ez opcionális, platformkezeléshez
igazodó védelem: nem új ALL-is-One-jelszó és nem kötelező második belépés.

A platform hitelesítési mechanizmusa (például Touch ID vagy macOS-jelszó)
csak sikeres/nem sikeres eredményt ad át. Az ALL-is-One nem kapja meg és nem
tárolja a jelszót vagy biometrikus adatot.

### Inaktív és távolléti biztonsági mód

Ha a platform nem zárta le magát, de az ALL-is-One hosszabb ideje nem kapott
használati jelet, egy későbbi Policy réteg korlátozhatja kizárólag a saját
működését: ne indítson új műveletet, ne jelenítsen meg érzékeny információt,
és a függő kéréseket csak javaslatként tartsa meg. Visszatéréskor rövid,
ellenőrizhető összefoglalót adhat a saját észlelt állapotváltozásairól és a
várakozó jóváhagyásokról.

A felhasználó később önkéntes jelzéssel (például „elmentem”), megbízható
eszköz jelenlétével vagy platformállapottal kérhet óvatosabb módot. Telefon-
lokáció vagy más jelenlétadat nem lehet kötelező háttérfigyelés, és önmagában
nem válhat kizárólagos személyazonosítási bizonyítékká.

### Kijelölt védett munkaterületek és visszaállíthatóság

Az ALL-is-One nem készít rejtett, általános másolatot a teljes gépről. Egy
későbbi, külön jóváhagyott Storage / Recovery képességben a felhasználó
kijelölhet védett munkaterületeket. Csak ezekben a mappákban tarthat a rendszer
átlátható, rövid megőrzésű visszaállítási pontot vagy karantént:

- az ALL-is-One által kezdeményezett törlés előbb visszaállítható állapotba
  kerül;
- külső módosítás vagy törlés csak akkor őrizhető meg, ha az adott helyet a
  felhasználó előzetesen védett munkaterületként választotta;
- a megőrzési idő, tárhelykorlát, titkosítás és visszaállítási jóváhagyás
  látható, tulajdonosi szabály marad.

## Állandó fejlesztési alapelvek

Ezek az elvek minden új sprint specifikációjának és megvalósításának
ellenőrzési szempontjai.

A tartós réteghatárokat és a képesség-érettségi modellt a
`Docs/ARCHITECTURE_DECISIONS.md` rögzíti.

1. **Egyetlen felelősség sprintenként.** Egy sprint egy jól körülhatárolt
   problémát old meg; a jövőbeli ötlet nem tágítja ki a futó cél hatókörét.
2. **Core-központú képességhatár.** Minden új képesség a Core által felügyelt,
   explicit szerződésen és a megfelelő Capability-, Identity-, Security-,
   Policy- és Approval-határon keresztül érhető el. Nincs kerülőút.
3. **Bizonyítható állítások.** A rendszer állapotáról tett minden állításnak
   azonosítható forrása, időpontja és ahol alkalmazható, ellenőrizhető
   bizonyítéka van. Ismeretlen, nem konfigurált vagy nem implementált állapot
   nem jelenhet meg „rendben” állapotként.
4. **Az AI nem igazságforrás.** Az AI értelmezhet, javasolhat és magyarázhat,
   de nem határozhatja meg a rendszer tényleges állapotát, integritását,
   identitását vagy jogosultságait. Ezeket a Core és a Self Model hiteles
   forrásokból állapítja meg.
5. **Operational Baseline 0.1 iránytű.** Minden új sprintnél meg kell
   vizsgálni, hogy közvetlenül közelebb visz-e a kijelölt, biztonságos és
   ember által használható referenciamunkafolyamathoz. Ha nem, akkor a munka
   valószínűleg későbbi roadmap elem.

## Platformstratégia

Az első használható kiadást nem szabad Windows- és Linux-adapterhez kötni.
Az első stabil cél macOS-first, mert ezen a platformon készül az adapter és itt
ellenőrizhetők valós hardver- és rendszerképességek.

A többplatformos cél későbbi kiadás. Windows és Linux akkor válik kiadási
követelménnyé, amikor a Platform-szerződés és az első felhasználói Skills már
valós macOS-használatban igazoltak. Minden adapter ugyanazt a
platformfüggetlen Capability- és Event-szerződést teljesíti.

## Skill-rendszerezési elv

Egy Skill elsősorban a deklarált capability- és adatvédelmi határa alapján
azonosítható, nem csak a könyvtárneve alapján. A későbbi forrásstruktúra és
kiadási jegyzék azonban logikusan elkülönítheti:

- **platformfüggetlen Skillek:** például System Orientation, Knowledge,
  Calendar vagy fejlesztési munkafolyamatok;
- **macOS Skillek:** például natív hang-, kamera-, értesítés- vagy
  Finder-integráció;
- **Windows Skillek:** Windows-specifikus képességek;
- **Linux Skillek:** Linux-specifikus képességek;
- **integrációs Skillek:** például HomeKit, GitHub, Mail vagy Remote Access.

A helyi hálózati eszközök következő általános integrációs iránya a
`Connected Device és Apple Assistant Bridge`. Ennek első tervezett példái az
Apple App Intents/Shortcuts/Siri híd, az LG webOS TV és az ONVIF/RTSP IP
kamera. Siri nem belső Agent Runtime, hanem lecserélhető Apple-belépési és
végrehajtási híd; az első belső agent az Operational Baseline lezárása utáni
alacsony kockázatú `System Assistant`. Részletes sprint- és biztonsági terv:
`Docs/CONNECTED_DEVICE_AND_APPLE_BRIDGE_PLAN.md`.

Egy platformfüggetlen Skill a Platform adapteren keresztül kérhet környezeti
információt. Egy platform-specifikus Skill csak a saját platformján deklarálja
magát elérhetőnek; ettől a Core szerződése nem változik.

## Elkészült Sprint: 3.11 — Self Model Foundation

Ennek a lezárt sprintnek a célja az volt, hogy az ALL-is-One a kommunikáció
előtt ellenőrizhetően reprezentálja saját működő összetevőit, képességeit,
állapotát, határait és a még nem igazolható területeket.

A 3.10 `System Orientation` Skill kezdeti állapotnézetét a 3.11 egy
átfogóbb, ellenőrizhető Self Modelre állította át. A pontos műszaki határokat
a `Docs/SPRINT_3.11_SELF_MODEL_SPECIFICATION.md` rögzíti.

### A Self Model rétegei

A Self Model csak összefogja a különálló forrásokat; nem mossa őket össze és
nem válik új, általános adattárrá.

1. **Identity** — mely ALL-is-One identitás és alkotmányos vonal aktív;
2. **Configuration** — mely nem titkos, megjeleníthető működési beállítások
   aktívak; titok, kulcs vagy személyes adat nem része ennek a nézetnek;
3. **Capabilities** — mit jelentett a Platform Discovery és mely Skill-ek
   deklaráltan elérhetők;
4. **Runtime State** — milyen állapotban vannak a Runtime, Storage, Security,
   Provider és Skill komponensek;
5. **Integrity** — mi ellenőrizhető a kezelt komponensekről, és mi még csak
   ismeretlen vagy nem implementált.

**Megvalósított irány:**

1. ALL-is-One-komponensek és deklarált funkcióik forrásjelölt rendszerleltára;
2. a fenti különálló nézetek egységes, időbélyegzett, read-only Self Modelje;
3. ismert, módosult, ismeretlen, nem konfigurált, nem implementált és sérült
   állapotok egyértelmű elkülönítése;
4. az Integrity nézetben a jelenlegi ellenőrizhetőségi határ és a még nem
   implementált integritásbizonyítás egyértelmű jelölése; a tényleges
   manifest-, hash- és aláírásellenőrzés a következő Integrity sprint feladata;
5. a System Orientation Skill kizárólag ebből a bizonyítható önismereti
   modellből szolgáltat majd felhasználói összefoglalót.

Ez nem teljes macOS-vírusirtó, nem korlátlan fájlrendszerfigyelés és nem
automatikus javítás. A rendszer csak arról állíthat biztosat, amit a saját
kezelt objektumain és hiteles forrásain ellenőrizni tud.

## Elkészült Sprint: 3.12 — System Integrity Foundation

A 3.12 a Self Model Integrity nézetének korábbi `not_implemented` állapotát
helyi manifest- és SHA-256-alapú ellenőrzésre váltotta a kezelt ALL-is-One
komponenseknél. A módosult, hiányzó, olvashatatlan és ismeretlen összetevő
egyértelműen jelölt; a cél továbbra sem vírusirtó vagy automatikus javítás.
A helyi baseline eredete `local`, nem kiadói aláírás vagy általános `trusted`
állítás.

## Elkészült: INTERACTION 5.1 — Local User Interaction Shell

Az első közérthető, helyi felhasználói kommunikációs határ a már bizonyítható
Self Modelre és Integrity eredményekre épülhet. A sprint nem adhat az AI-nak
vagy a felületnek közvetlen döntési, Skill- vagy végrehajtási jogosultságot.
Az Interaction immár önálló workstream, mert felületfüggetlen szerződéssel,
saját adaptereivel és saját fejlődési irányával rendelkezik. Történeti
sprintazonosító: Sprint 3.13. A Local CLI Adapter Human és Diagnostic nézetben
kezeli a rendszerállapot, explicit read-only Skill és explicit egyfordulós
AI-kérés útvonalát. Nem vezet be állandó sessiont, távoli kapcsolatot vagy
végrehajtási jogosultságot.

## Elkészült: INTERACTION 5.2 — Session Foundation

Az első helyi, ideiglenes beszélgetési munkamenet a Core tulajdona. Az
ALL-is-One saját, ellenőrizhető bemutatkozást ad, majd szükség esetén explicit
helyi AI-providert használ a szövegválasz megfogalmazásához. A provider eredete
látható marad; a beszélgetés nem kerül automatikusan memóriába vagy tárolóba.

Az első élő tesztből következő korrekció megvalósult: a provider csak a Core
által összeállított, minimális és ellenőrizhető `VerifiedSessionContext`
tényhalmazt kapja meg. Ez tartalmazza az ALL-is-One azonosítóját, az aktív
Alkotmány verzióját, a Core- és Integrity-állapotot, az adatútvonalat és a
provider saját, nem döntéshozó szerepét. A provider továbbra sem válik az
ALL-is-One identitásává vagy igazságforrásává.

## Elkészült: SECURITY 4.5 — Remote Provider Security Foundation

Az első felhős provider később az OpenAI lesz. A Core továbbra is helyben
marad, és csak explicit felhasználói jóváhagyással adhat át megengedett
adatot egy távoli AI-szolgáltatónak. A Security-alap feladata a platformos
titoktárolási határ, a kulcs meglétének biztonságos ellenőrzése, az adatút
látható jelölése és a felhős kérés jóváhagyási szerződése. Valódi kulcs,
OpenAI-hívás vagy felhőbe küldött adat nem része ennek a biztonsági sprintnek.
A platformfüggetlen engedélyezési szerződés, a kontentmentes küldési
összefoglaló és a macOS Keychain-adapter tesztelten elkészült; a teszt
Keychain-bejegyzés törlődött.

## Elkészült: AI 6.1 — OpenAI Provider Adapter

Az első felhős adapter ugyanazt a Provider Contractot használja, mint a helyi
Ollama. Hálózati kérés előtt kötelezően
ellenőrzi a `SECURITY 4.5` döntését. A provider a saját Keychain-adapterén
keresztül olvashat hitelesítő adatot; a Core nem. Az első implementáció
explicit provider- és modellválasztású lesz, automatikus fallback nélkül.

## Elkészült: AI 6.2 — Verified Core Context

Az AI 6.1 utáni, különálló fejlesztési munka egy minimális, Core által
ellenőrzött kontextust adhat a helyi vagy távoli providernek. Két réteg
különül el:

1. **Verified System Facts:** az ALL-is-One azonosítása, rendszerszerepe és a
   Core irányítási határa.
2. **Verified Session Facts:** az explicit provider és modell, az adatút,
   valamint annak jelölése, hogy memória és workspace megosztása történt-e.

Az ALL-is-One Core és helyi adattára marad a kanonikus igazságforrás. A
provider csak az adott munkamenethez szükséges, Core által jóváhagyott
kontextust kapja meg. Az Alkotmány nyilvánosan megosztható identitás- és
értékdokumentum, de a teljes szövege csak explicit felhasználói kérésre vagy
külön jóváhagyott alkotmányos elemzéshez kerül provider-kontekstusba.

### Későbbi Interaction-adapterteszt

Az `INTERACTION 5.3` később egy loopbackes Local Web UI Adapter lehet a CLI
referenciamegvalósítás mellé. Célja annak bizonyítása, hogy ugyanaz a User
Interaction Contract több felületen is változatlan Core-logikával működik.
Docker, a fejlesztői VPN és iPhone-böngésző használható ideiglenes
adapterteszthez: tesztkérés küldése, Core-válasz fogadása. Ez nem Remote Access
termékfunkció, nem vezet be állandó hálózati szolgáltatást és nem hoz létre új
jogosultsági modellt.

Az iPhone-ról, VPN-en vagy más hálózaton történő **általános használat** külön
Remote Access és távoli hitelesítési problémakör. Nem része a Local Web UI
Adapter termékképességének, amíg nem létezik megfelelő eszközazonosítás,
hitelesítés, session-védelem, jogosultsági és audit-határ.

### Későbbi, állandó asztali kommunikációs felület

Egy későbbi natív Desktop Interaction adapter megvalósíthat egy mindig
elérhető, oldalsávos ALL-is-One kommunikációs felületet. Ennek célja nem egy
önálló döntési központ vagy rejtett háttér-automatizmus, hanem a Core által
kezelt kommunikáció, feladatállapot, jóváhagyáskérés és eredmény folyamatosan
látható, közérthető megjelenítése. A CLI és a Local Web UI után, külön
Interaction-sprintben tervezendő.

## Későbbi roadmap, fontossági sorrendben

1. **Első használható read-only és fejlesztői Skillek:** System Orientation
   után a `SKILLS 7.1 — Workspace Project Orientation` explicit
   workspace-paraméterrel és capability-határral elkészült. A következő
   közvetlen alap a lezárt `PLATFORM 1.4 — Application & Tool Discovery`: az
   ALL-is-One előbb leltározza a már meglévő platformeszközöket, és csak
   ezután a lezárt `SKILLS 7.2` segítségével közérthetően bemutatja őket.
   Csak ezt követően épülhet külön, jóváhagyott integráció rájuk. A következő
   lépések a valós használati tapasztalat alapján bővíthetők kereséssel,
   elemzéssel, majd külön jóváhagyott javaslati és írási határral.
2. **Felhasználóval való kommunikáció:** az elkészült helyi CLI-adapter után
   később további felületek — például loopbackes fejlesztői Web UI — ugyanarra
   a Core Interaction Contractra épülhetnek.
3. Biztonságos cselekvési határ: előnézet, jóváhagyás, majd korlátozott író
   vagy rendszerműveleti Skillek.
4. Tulajdonosi folytonosság és tartósság: onboarding, recovery, backup és
   eszközcsere.
5. Személyes macOS-képességek: hang, beszéd, kamera/videó, fájlkezelés és más
   eszközök, külön engedély- és Skill-határral.
6. Többplatformos bővítés: Windows és Linux adapterek, majd a rájuk épülő
   platform-specifikus Skillek.
7. Távoli és ökoszisztéma-funkciók: több eszköz, Remote Access, cloud provider,
   Trust Network, Agent és Task Orchestration.

E sorrend nem írja felül az Alkotmányt vagy a már rögzített biztonsági
határokat. Minden új Sprint továbbra is egyetlen, konkrét célra korlátozódik.
