# ALL-is-One Developer Alpha baseline-ok

> **Történeti Developer Alpha-baseline.** A lenti állapot és „kötelező”
> cél az eredeti dátumra vonatkozik. Az aktuális cél és elfogadási kapuk:
> [új Alíz Alpha-baseline](ALIZ_DEVELOPER_ALPHA_BASELINE.md); állapotkövetés:
> [Alíz-munkafa](ALIZ_WORK_TREE.md), [sprintindex](WORKSTREAM_AND_SPRINT_INDEX.md).
> A régi fákat nem kell az új állapot szerint továbbvezetni.

**Dátum:** 2026-08-01
**Állapot:** jóváhagyott következő mérföldkő
**Platform:** elsőként macOS

## Kanonikus csomagolás

A verziózott build-, ellenőrzési és telepítési recept helye:

```text
Distribution/Developer-Alpha/macOS
```

A receptből létrejövő, Gitből kizárt futtatási csomag helye:

```text
dist/Developer-Alpha/macOS
```

A csomag tartalmazza az alkalmazást, a release-manifestet, a buildkori
integrity snapshotot, a telepítési leírást és az összes csomagfájl SHA-256
ellenőrzőlistáját. A jelenlegi Alpha továbbra is forráshoz kötött; titkot nem
csomagol, meglévő telepítést nem ír felül explicit kérés nélkül, eltávolításkor
pedig az alkalmazást a Kukába helyezi.

## Widget-first helyi életciklus

Az Alpha alkalmazásikon egyetlen felügyelt futási tartományban indítja a Core-t
és a helyi Dashboard Engine-t, de elsőként a kompakt Widget felületét nyitja
meg. A teljes Dashboard csak a Widget központi vezérlőjének kifejezett
megnyomásakor jelenik meg. A Widget elrejtése vagy bezárása nem állítja le a
Core-t.

Az Alpha Dashboard kizárólag a `127.0.0.1:3010` címen fut, elkülönítve a
`3000`-es vizuális fejlesztői előnézettől.

A macOS Keychain-híd az első használatkor egyszer natív helperré fordul a
felhasználó `Library/Caches/ALL-is-One/helpers` könyvtárában. A későbbi
indítások ezt használják újra, így a Core indulása nem függ a Swift interpreter
ismételt fordításától és annak 30 másodperces időkorlátjától.

A Widget gyorsmenüjében és a Dashboard tulajdonosi menüjében külön
`ALL-is-One leállítása` művelet található. Ez a munkamenet privát, rövid életű
Dashboard-tokenével a loopback Core-gatewayhez fordul, majd a felügyelő egy
leállítási tartományként állítja le a Core- és Dashboard-folyamatokat. A
felületi szüneteltetés, elrejtés és alvó mód ettől elkülönül.

Az Alpha macOS Use hatóköre továbbra is szándékosan szűk: Platform Discovery
által ismert alkalmazás megnyitása, létező fájl vagy mappa megnyitása, illetve
Finderben megmutatása. Általános kattintás, gépelés, menüvezérlés, fájlírás,
törlés vagy tetszőleges alkalmazásautomatizálás még nem része ennek a
baseline-nak.

## Cél

Az Operational Baseline után az ALL-is-One következő mérföldköve nem egy
nyilvános kiadás, hanem egy ezen a Macen telepíthető, tartósan futó és
felügyelten használható Developer Alpha.

```text
Operational Baseline
        ↓
Developer Alpha 0.1 — Resident macOS Runtime
        ↓
Developer Alpha 0.2 — Personal Interaction
        ↓
Developer Alpha 0.3 — Supervised Developer Integration
```

Az integritási baseline-t továbbra is csak a végleges, Macen átvett forrásból
generáljuk újra, majd az érintett platformokon ellenőrizzük.

### Kötelező személyes használati termékcél

A három technikai Alpha-lépcső közös, felhasználói elfogadási szerződése a
`Docs/DEVELOPER_ALPHA_PERSONAL_USE_BASELINE.md`. Ez rögzíti a mindennapi
otthoni használat kötelező vertikumait, a személyes Mac-műveleti próbasort, a
napi smoke tesztet, valamint a párhuzamos fejlesztés és biztonságos frissítés
szabályait. Új részfunkció nem tekinthető Alpha-képességnek, amíg ezen a
végpontközi láncon személyesen nincs elfogadva.

Az elfogadás része legalább egy funkcionális, egyszerű Dashboard-téma is. A
téma a beszédkommunikációt folyamatosan látható állapottal, átirattal,
visszakérdezéssel, jóváhagyással és eredménymegjelenítéssel támogatja. Nem
önálló döntési réteg: a Core állapotát és szerződéseit teszi emberileg könnyen
kezelhetővé.

## Vizuális forrásszabály

A Dashboard Shell kanonikus fejlesztési példánya:

```text
/Users/szabogabor/ALL-is-One_Project/Visual/Dashboard-Shell/Prototype
```

Az átadás egyirányú:

```text
Visual/Dashboard-Shell/Prototype
→ vizuális PREVIEW-fejlesztés és teszt
→ felhasználói jóváhagyás
→ ellenőrzött Presentation-szinkron
→ Developer Alpha build
```

A Visual-fejlesztés lezárásáig a Presentation és Blender forrásokat az Alpha-
munka nem módosítja. Az átvezető indítási animáció nem része az első Alpha
baseline-nak. Az alkalmazásikon után közvetlenül a widget jelenik meg. A
statikus és orbitális Dashboard opcionálisan megnyitható munkatér marad, és
nem blokkolja a Resident Runtime elkészítését.

## ALPHA 0.1 — Resident macOS Runtime

### Cél

Az ALL-is-One saját macOS alkalmazásként telepíthető, ikonról indítható,
láthatóan futó és biztonságosan leállítható legyen.

### Kötelező eredmény

- `ALL-is-One.app` alkalmazáscsomag és meglévő alkalmazásikon;
- közvetlen indulás a widgetbe, átvezető animáció nélkül;
- Core és Engine felügyelt indítása és szabályos leállítása;
- egyszerre egy futó példány;
- `indul`, `kész`, `korlátozott`, `hibás`, `leáll` állapotok;
- crash felismerése és kontrollált újraindítási szabály;
- helyi setup és tulajdonosi onboarding;
- API-kulcs kizárólag a macOS Keychainben;
- programkód, konfiguráció, helyi állapot és napló elkülönítése;
- eltávolítási és fejlesztői rollback folyamat;
- opcionális, külön engedélyezett bejelentkezéskori indítás.

### Elfogadási kapu

```text
telepítés
→ ikonról indítás
→ Core + Engine READY
→ widget megjelenik
→ szabályos leállítás
→ nincs hátramaradt folyamat
→ újraindítás sikeres
```

További minimum: húsz indítás/leállítás, egyetlen példány ellenőrzése és
legalább 24 órás felügyelt futás kritikus hiba nélkül.

## ALPHA 0.2 — Personal Interaction

### Cél

A tulajdonos a meglévő widgeten keresztül írásban, diktálással és folyamatos
hangmunkamenetben kommunikálhasson az ALL-is-One-nal.

### Kötelező eredmény

- widget → Dashboard Gateway → Interaction → Core kapcsolat;
- helyi Core-válasz és külön eredetjelölt AI-provider-válasz;
- provider- és modellválasztás;
- kapcsolat-, hiba-, session- és jóváhagyási állapotok;
- diktálás → látható, szerkeszthető átirat → küldés;
- aktív, szüneteltetett és leállított folyamatos hangmunkamenet;
- válasz megjelenítése és opcionális helyi felolvasása;
- ismeretlen vagy nem hitelesített beszélő nem kap automatikus műveleti jogot;
- hang és átirat nem válik automatikusan tartós memóriává;
- low/medium/high Policy-beállítások változatlanul a Core tulajdonában maradnak.

### Elfogadási kapu

- legalább 20 írott forduló;
- legalább 20 diktált kérés;
- legalább 15 perces folyamatos hangmunkamenet;
- providerhiba és újracsatlakozás;
- szüneteltetés és folytatás;
- egy low-, medium- és high-risk személyes teszteset.

## ALPHA 0.3 — Supervised Developer Integration

### Cél

Az ALL-is-One ellenőrzött fejlesztési munkamenetben kapcsolódhasson saját
projektjének fejlesztéséhez, automatikus önmódosítás nélkül.

### Kötelező eredmény

- repository-, branch-, commit-, worktree- és tesztállapot read-only nézete;
- explicit sprintből és jóváhagyott forrásokból összeállított Developer Context;
- beszélgetés vagy handoff explicit importja, forrás- és érzékenységjelöléssel;
- módosítási terv, diff és tesztterv;
- elkülönített munkapéldányon alkalmazható patch;
- tesztfuttatás és strukturált eredmény;
- felhasználói review;
- staging, commit és push külön jóváhagyási határa;
- verziózott Alpha build, smoke test és rollback;
- nyers beszélgetés nem válik automatikusan kanonikus memóriává.

### Végrehajtási lánc

```text
Feladat
→ Developer Context
→ terv
→ módosítási javaslat
→ elkülönített patch
→ teszt
→ diff és eredmény
→ felhasználói review
→ jóváhagyott integráció
→ build / install / smoke test / rollback
```

### Elfogadási kapu

Három teljes próbamunkamenet szükséges. Engedély nélkül nem történhet commit,
push vagy a futó alkalmazás cseréje; sikertelen változtatás után az előző
verziónak helyreállíthatónak kell maradnia.

## Telepítési és fejlesztési modell

```text
ALL-is-One_Project
→ kanonikus fejlesztési forrás

dist/ALL-is-One.app
→ tesztelt, verziózott build

/Applications/ALL-is-One.app
→ telepített Developer Alpha

~/Library/Application Support/ALL-is-One
→ konfiguráció, helyi állapot és memória

~/Library/Logs/ALL-is-One
→ helyi naplók
```

Nem másolunk kézzel részleges forrásfájlokat a futó alkalmazásba. A kezdeti
Alpha-frissítést fejlesztő vezérli; később az ALL-is-One előkészítheti és
jóváhagyás után végrehajthatja a build–teszt–telepítés–rollback láncot.

## Első implementációs csomag

| Azonosító | Cél |
| --- | --- |
| `ALPHA A.1` | Runtime Readiness Audit |
| `ALPHA A.2` | macOS Application Bundle |
| `ALPHA A.3` | Setup & Owner Onboarding |
| `ALPHA A.4` | Process Supervisor és single-instance életciklus |
| `ALPHA A.5` | Jóváhagyott Dashboard/widget Presentation snapshot beépítése |
| `ALPHA A.6` | Widget Chat Gateway Integration |
| `ALPHA A.7` | Dictation Integration |
| `ALPHA A.8` | Continuous Voice Session Integration |
| `ALPHA A.9` | Personal Test Logging és stabilitási futás |
| `ALPHA A.10` | Developer Alpha Acceptance és baseline-döntés |

Az `A.1–A.4` a vizuális fejlesztéssel párhuzamosan elkészíthető. Az `A.5`
csak a Visual-Codi által lezárt és felhasználó által jóváhagyott PREVIEW-
állapot Presentation-szinkronja után indul.

## Helyi implementációs állapot

| Azonosító | Állapot | Jelenlegi eredmény |
| --- | --- | --- |
| `ALPHA A.1` | ✅ elkészült helyben | Read-only readiness audit külön runtime- és install-kapuval |
| `ALPHA A.2` | 🟡 foundation kész | Forráshoz kötött, saját Macre szánt vékony `.app` builder; még nem aláírt vagy hordozható kiadás |
| `ALPHA A.3` | 🟡 foundation kész | Fix, ellenőrzött owner-, Mac-binding- és opcionális OpenAI-onboarding lépések; titkot nem tárol |
| `ALPHA A.4` | 🟡 foundation kész | Single-instance supervisor, privát állapotfájl, helyi napló és szabályos leállítás; crash-retry policy még nincs |
| `ALPHA A.5` | ✅ friss Dashboard átvéve | A jóváhagyott Visual Dashboard kézzel, a Presentation Core-integrációjának megőrzésével került át. A Dashboard Widget nézetbe csukható, a widget visszanyitja; a chatből kikerült a provider/modellválasztó, a személyre szabás és az AI Providerekben mentett alapbeállítás bekerült. Visual és Presentation lint/build, valamint 2/2 + 2/2 renderelési teszt sikeres. |
| `ALPHA A.6` | 🟡 személyes acceptance folyik | A `LIVE` írott intent, same-origin Node proxy, session-tokennel védett loopback Core-végpont, közös runtime-stack, Core-vezérelt providerlista és az AI Providerek ablakában menthető alapértelmezés elkészült. A Dashboard és a Widget külön jelöli a helyi ALL-is-One-választ és az AI-provider közreműködésével készült választ. A funkcióablakok védett Core-snapshotból kapják az élő állapotot. Az `INTERACTION 5.49` valódi, tartalommentes operációs méréseket kötött be; az `INTERACTION 5.50` külön tokenvédett Core-snapshotból mutatja a pillanatnyi képességhasználhatóságot, adaptert, OS-engedélyt, jóváhagyási igényt és fejlesztési/személyes bizonyítékot. Egy integrált elem nem állíthatja automatikusan, hogy operatív. A munkamenet szüneteltetése és folytatása, a helyi feladatok létrehozása/állapotváltása, valamint a macOS megmutatás és megnyitás kétlépcsős javaslat–jóváhagyás folyamata is tokenvédett Core-végponton működik. A személyes acceptance és a további műveleti ablakok bekötése még hátravan. |
| `ALPHA A.7` | 🟡 integráció kész, személyes próba vár | Tokenvédett, egyszeri macOS átírási review; a Dashboard és a widget külön előkészítési és indítási lépést mutat, az eredmény pedig szerkeszthető, el nem küldött helyi piszkozatként kerül az üzenetmezőbe. Automatikus küldés és tartós átirat nincs. |
| `ALPHA A.8` | 🟡 teljes hanglánc kész, személyes acceptance vár | Tokenvédett, legfeljebb egyórás Core-munkamenet; natív macOS Speech/AVFoundation capture, egyszer olvasható szegmensek, Dashboard/widget → Core/AI üzenetút és macOS hangválasz. A felolvasás alatt a mikrofon kötelezően szünetel. Hang- és átirattárolás, háttérfigyelés és beszélőazonosítás nincs. A késleltetés, megszakadásmentesség, automatikus visszabeszélés, látható állapotgép és Berta-hang természetességének közös személyes próbája `UT-014` néven a kész Dashboardig halasztott. |
| `ALPHA A.9–A.10` | ⏳ várakozik | Személyes stabilitási teszt és acceptance |

A runtime-stack, a diktálási Gateway és a kapcsolódó Alpha-kapuk célzott
ellenőrzése sikeres. A forráshoz kötött alkalmazáscsomag első személyes Alpha-próbája
megtörtént: ikonról indult, a Keychain saját adattitkosítási kulcsához kért
hozzáférést, majd a Widget felület megjelent. Ez még Safari-alapú fejlesztői
alkalmazásindító, nem végleges natív macOS-ablak. Az alkalmazás ikonja az építéskor csak olvasható
forrásként vehető át a Dashboard Shellből; a Visual könyvtárat az Alpha-munka
nem módosítja.

A Presentation-szinkron alapértelmezetten csak dry-runt végez. Az explicit
`--apply` mód kizárja a fejlesztői handoffot, a gyökérben maradt kompatibilitási
másolatokat és a Presentation saját integrációs dokumentációját. A Dashboard
Core-belépési pontja jelenleg kizárólag `communication.message.submit`, `LIVE`
eredettel, `communication` vagy `widget` célra; más UI-, security- vagy
platformintent ezen a kapun nem hajtható végre.

A böngésző nem kapja meg a Core session-tokenjét. A Dashboard azonos originű
`/api/core/...` végpontra küld, a helyi Node-réteg pedig kizárólag a rögzített
írott-chat útvonalat továbbíthatja egy ellenőrzött loopback Core-címre. A Core
`/api/dashboard/intent` végpontja token nélkül `403` választ ad. A token nem
kerül URL-be, böngészőtárba, naplóba vagy kanonikus állapotba. A két folyamat
közös Alpha-indítóval fut. Minden indítás új, csak a folyamatok környezetében
élő session-tokent hoz létre; a Core és a Dashboard egy leállítási tartomány,
ezért bármelyik kilépése lezárja a másikat is. Mindkét HTTP-szolgáltatás csak
loopback címre köt.

Az élő smoke tesztben a Dashboard `3000`-es végpontjáról küldött helyi
státuszkérés a Core `8765`-ös végpontján át sikeres, strukturált
`dashboard_intent_result.v1` választ adott, majd a teljes stack szabályosan
állt le. A Dashboard indítója közvetlenül a verziózárt Vinext production
servert használja, ezért futáskor nem tölti be a csak buildhez szükséges natív
Rolldown-modult. A hordozható Alpha-csomaghoz továbbra is külön döntés kell a
Node runtime csomagolásáról; ez az `A.2` kiadási kapujának része.

A provider- és modelllista nem UI-ba égetett adat: a Dashboard tokenvédett,
read-only végponton a Core aktuális katalógusát olvassa. Csak `available`
állapotú, legalább egy modellt kínáló provider választható. A provider és modell
helyi alapértelmezésként menthető, de a távoli adatküldési jóváhagyás nem
perzisztens: minden távoli üzenethez külön jelölés szükséges, elküldés után
automatikusan törlődik. A beszélgetési felület `talk` értéke a Core kanonikus
`conversation` módjára fordul.

Az élő providerpróbában a Dashboard sikeresen lekérte az `openai` providert és
a Core által közölt modelllistát. Jóváhagyás nélkül a Core helyesen
`remote_transmission_denied` eredményt adott. Egyszeri jóváhagyással a kérés
elérte az OpenAI adaptert, de a külső szolgáltató HTTP `403` választ adott. Ez
nem helyi transporthiba és nem sikeres AI-válasz: a telepített Alpha acceptance
előtt az API-hitelesítést vagy a fiók/modell jogosultságát rendezni kell.

A valós onboarding státuszlekérdezése ezen a környezeten időkorlátba ütközött
a macOS titkosított tároló/Keychain elérésénél. Ezt a coordinator nem tekinti
sikernek és nem vár rá korlátlanul: a szükséges lépéseket `action_required`,
az opcionális providert `optional` állapotban tartja. A tényleges állapotot a
telepített Alpha személyes macOS munkamenetében kell ellenőrizni.
