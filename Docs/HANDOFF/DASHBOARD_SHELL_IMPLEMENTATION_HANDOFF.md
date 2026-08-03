# ALL-is-One Dashboard Shell — megvalósítási handoff

**Cél:** a Blenderben párhuzamosan készülő orbitális 3D világ érintése nélkül
elkészíteni a Dashboard teljes 2D alkalmazáshéját: fejléc, oldalsáv, menük,
ablakok, chat, értesítések, elrendezés, személyre szabás és későbbi Core-bekötési
pontok.

**Állapot:** megvalósításra kész specifikáció. A felület kezdetben PREVIEW
adatokkal működhet. Valós rendszerállapotot vagy végrehajtást nem állíthat.

## 1. Kötelező munkahatár

### Szabadon fejleszthető

- Dashboard Shell és alkalmazáselrendezés;
- fejléc, oldalsáv, alsó kommunikációs sáv;
- menük, popoverek, lebegő panelek és modális ablakok;
- ablakkezelő, mozgatás, átméretezés, dokkolás és elrejtés;
- statikus Dashboard-nézet;
- chat vizuális és lokális PREVIEW állapotgépe;
- lokalizáció, billentyűzet-kezelés és akadálymentesség;
- elrendezés helyi mentése és alaphelyzet-visszaállítás;
- Storybook-komponensek és vizuális tesztek;
- üres 3D Scene Slot és Preview adapter.

### Nem szabad módosítani

- `Visual/Blender/` bármely fájlja;
- Blender-master, GLB-export, kamera, fény, anyag vagy objektumpozíció;
- Core-, Security-, Policy- vagy ApprovedAction-döntési logika;
- közvetlen Platform-, provider-, Skill- vagy Integration-hívás;
- API-kulcs, jelszó, hangminta, beszélgetési adat vagy más titok;
- a jelenlegi orbitális látvány kompozíciója a vizuális munkaszál jóváhagyása nélkül.

## 2. Kanonikus forrás és szinkronizálás

A repóban jelenleg két Dashboard-példány látható:

```text
Visual/Dashboard-Prototype
ALL-is-One/Presentation/Dashboard
```

A `Presentation/Dashboard` a futtatható, integrációra átadott példány. A
`Visual/Dashboard-Prototype` korábbi vizuális munkapéldány. A jelenlegi
`ALL-is-One/Presentation/SYNC_DASHBOARD_FROM_VISUAL.sh` régi abszolút útvonalra
mutat:

```text
/Users/szabogabor/Documents/ALL-is-One_Project/Dashboard/
```

és másik célpéldányt használ:

```text
/Users/szabogabor/ALL-is-One_Project/ALL-is-One/Presentation/Dashboard/
```

Ezért a szkriptet a Dashboard Shell fejlesztése során **tilos automatikusan
futtatni**, amíg a kanonikus forrás és cél nincs külön jóváhagyva és javítva.

Az alteregó egyetlen kijelölt munkapéldányon dolgozzon. Ne szerkessze kézzel
ugyanazt a komponenst egyszerre a Visual és Presentation példányban. Az első
lépésben készítsen forrás–cél diffet, és külön jelezze, melyik példányt tekinti
kanonikus fejlesztési forrásnak. A jóváhagyott futó állapot később egyirányú
szinkronnal kerülhet a Presentation könyvtárba.

## 3. Eszközlánc

### Kötelező alap

| Terület | Eszköz | Szerep |
| --- | --- | --- |
| 2D komponens- és elrendezéstervezés | Figma | panelek, méretek, állapotok, tokenek, képernyőprofilok |
| Futó felület | React 19 + TypeScript | közös, platformfüggetlen Dashboard-mag |
| Jelenlegi alkalmazáskeret | vinext / Vite / Next-kompatibilis szerkezet | a meglévő build megőrzése |
| 3D helyfoglaló | jelenlegi Three.js komponens vagy semleges Scene Slot | Blender-export későbbi fogadása |
| Izolált komponensfejlesztés | Storybook | minden állapot külön ellenőrzése |
| Funkcionális teszt | Vitest + React Testing Library | állapot- és interakcióteszt |
| Vizuális regresszió | Playwright screenshot | jóváhagyott képernyőprofilok összevetése |
| Lokalizáció | Core locale-szerződés + UI-katalógus | `hu-HU` alap, `en-US` fallback |

### Javasolt, csak szükség esetén felveendő könyvtárak

- `react-rnd`: lebegő ablak mozgatása és átméretezése;
- `@floating-ui/react`: menük, tooltip, popover és képernyőszél-kezelés;
- `zustand`: rövid életű Dashboard Shell- és Window Manager-állapot;
- `zod`: mentett elrendezési profil validálása és migrációja;
- `react-aria-components`: billentyűzettel használható, akadálymentes vezérlők;
- `react-resizable-panels`: rögzített oldalsáv és statikus munkaterület osztása.

Ne kerüljön be több, egymást átfedő UI- vagy drag-and-drop keretrendszer. Új
függőség csak konkrét feladathoz, build- és licencellenőrzéssel vehető fel.

## 4. Alkalmazásszerkezet

```text
DashboardShell
├── GlobalHeader
├── GlobalSidebar
├── MainWorkspace
│   ├── StaticDashboardView
│   └── OrbitalSceneSlot
├── WindowLayer
│   ├── FloatingWindow[]
│   ├── DockedPanel[]
│   └── ModalLayer
├── CommunicationDock
├── NotificationCenter
├── CommandPalette
├── ToastLayer
└── AccessibilityAnnouncer
```

A 2D Shell mindig a 3D Scene fölött külön DOM-rétegben fusson. A 3D renderer
nem kezelhet menüt, chatet, jóváhagyást vagy ablakot. A Scene kizárólag stabil
szemantikai objektumazonosítót adhat át, amelyből a Shell ablakot nyit.

## 5. Globális elrendezés

### 5.1 Fejléc — mindig látható

Bal oldal:

- ALL-is-One szójel és aktív témacsomag;
- statikus/orbitális nézetváltó;
- vissza/előre navigáció, ha van paneltörténet.

Közép:

- Core állapot magyar vagy kiválasztott nyelvű címkével;
- munkamenet: aktív / szüneteltetett / korlátozott / leállított;
- adatút: helyi / távoli / vegyes;
- futó feladat vagy beszéd rövid aktivitásjelzője.

Jobb oldal:

- keresés és parancspaletta;
- függő jóváhagyások számlálója;
- értesítési központ;
- kapcsolat- és szinkronállapot;
- tulajdonos/profil menü;
- Dashboard minimalizálása, teljes képernyő és bezárás a natív héj szabályai szerint.

A fejléc nem mozgatható panel. Kis képernyőn tömörödhet, de a Core állapot, a
függő jóváhagyás és a profil mindig elérhető marad.

#### Környezeti és gyorsfunkciós sáv

Az óra, dátum, hely, időjárás/hőmérséklet és kapcsolati állapot nem pusztán
passzív dekoráció. Ez a fejléc elsődleges, sűrűn használt gyorsfunkciós
területe. A legtöbb rövid állapot- és funkcióbelépő itt jelenjen meg, miközben
a részletes tartalom továbbra is saját mozgatható ablakban nyílik meg.

- óra → idő, időzítők, ébresztések és naptárablak;
- dátum → naptár, mai feladatok és közelgő események;
- hely → helyadat-forrás, adatvédelmi állapot és helyfüggő szolgáltatások;
- hőmérséklet/időjárás → részletes időjárási és környezeti ablak;
- kapcsolat/szinkron → hálózat, helyi/távoli adatút és példánykapcsolatok;
- Core-állapot → rendszerállapot, monitorok és aktív korlátozások;
- aktivitás → futó feladat, beszéd vagy automatizálás;
- számláló → függő jóváhagyások és cselekvést igénylő értesítések.

Elsődleges kattintás a hozzá tartozó funkcióablakot nyitja meg; másodlagos
kattintás vagy hosszú érintés rövid popovert adhat. A sáv sorrendje és látható
elemei tulajdonosi beállításként módosíthatók. Egy állapotjelző önmagában nem
adhat végrehajtási jogot és nem kerülheti meg a Core review-ját.

### 5.2 Globális oldalsáv — bal oldal

Alapmenü sorrend:

1. Áttekintés
2. Beszélgetés
3. Feladatok
4. Jóváhagyások
5. Rendszerkép
6. Memória, tudás és tárhely
7. AI-szolgáltatók
8. Képességek
9. Integrációk és programok
10. Platform és eszközök
11. Monitorok
12. Aktivitás
13. Tulajdonos és munkamenet
14. Beállítások

Viselkedés:

- nyitott, kompakt ikonsáv és teljesen becsukott állapot;
- becsukva csak keskeny nyitófül marad;
- rajzszöggel rögzíthető;
- szélessége egérrel és billentyűzettel állítható;
- a sorrend tulajdonosi beállításként módosítható;
- kedvencek külön felső blokkba tűzhetők;
- minden elem mutathat állapotpontot vagy számlálót;
- hoverre lokalizált tooltip;
- mobilprofilban alsó navigációvá vagy teljes képernyős menüvé alakul.

### 5.3 Fő munkaterület

- a fejléc, oldalsáv és kommunikációs sáv közötti teljes rendelkezésre álló tér;
- statikus és orbitális nézet ugyanazt a Window Layert használja;
- a Blender-jelenet helyét `OrbitalSceneSlot` foglalja el;
- a Scene Slot lehet `loading`, `ready`, `reduced_motion`, `unavailable` vagy
  `error`, minden esetben lokalizált üzenettel;
- a háttér nem nyelhet el billentyűzetfókuszt;
- nyitott lebegő ablak mellett a 3D tér látható és használható maradhat, kivéve
  valódi modális biztonsági helyzetben.

### 5.4 Kommunikációs sáv / chat

Alaphelyzetben a munkaterület alján vagy jobb alsó részén dokkolt. Három
kommunikációs mód:

- Írás;
- Diktálás: átirat szerkeszthető, elküldés előtt visszanézhető;
- Beszélgetés: aktív/szüneteltetett/leállított hangmunkamenet.

Kötelező elemek:

- üzenetmező;
- küldés;
- csatolási/jelenlegi kontextus-jelző;
- módválasztó;
- mikrofon és beszélgetési munkamenet vezérlő;
- aktív provider és modell;
- helyi/távoli adatút egyértelmű jelzése;
- AI-, emberi és rendszereredet megjelölése;
- streaming/folyamat állapot;
- megszakítás;
- tisztázó kérdés és választható lehetőségek;
- függő műveleti javaslat hivatkozása;
- diagnosztikai nézet külön kapcsolóval.

A chat:

- összecsukható egy egyvonalas beviteli sávra;
- felnyitható normál panelméretre;
- leválasztható lebegő ablakká;
- oldalsó dokkba helyezhető;
- teljes beszélgetési nézetté nagyítható;
- nem zárható be végleg: legalább egy kommunikációs nyitópont mindig marad;
- nem indít közvetlen műveletet, csak Interaction-szándékot küld.

## 6. Ablak- és paneltípusok

### Lebegő munkapanel

Általános információs és kezelési felület. Mozgatható, méretezhető, dokkolható,
minimalizálható, elrejthető, bezárható és widgetté alakítható.

### Rögzített oldalpanelek

Bal vagy jobb oldalra dokkolható, átméretezhető panelek. Példa: chat,
értesítések, részletes inspector. Nem fedhetik le tartósan a teljes Scene Slotot.

### Modális ablak

Csak valódi felhasználói döntéshez:

- high-risk megerősítés;
- friss platformhitelesítés;
- destruktív törlés;
- mentetlen beállítás elvesztése;
- elrendezés alaphelyzetbe állítása.

A modális ablak nem mozgatható a képernyőn kívülre, nem kerülhet más ablak
mögé és nem rejthető el döntés nélkül. `Escape` csak akkor zárhatja be, ha az
elutasítással azonos és biztonságos.

### Popover / gyorsmenü

Rövid, kontextuális választásra. Kattintási célhoz kötődik, képernyőszélnél
automatikusan átfordul, fókuszvesztéskor bezárható.

### Inspector

Forrás, eredet, időpont, bizonyosság és diagnosztika. Alapból elrejtett;
felhasználói vagy fejlesztői kérésre jelenik meg.

### Toast és értesítés

Toast csak rövid, visszavonható visszajelzés. Tartós vagy cselekvést igénylő
esemény az Értesítési központba kerül, és nem tűnhet el automatikusan.

## 7. Minden lebegő ablak kötelező szerkezete

Fejléc:

- ikon és lokalizált cím;
- LIVE/PREVIEW/VISION/UNKNOWN/RESTRICTED/ERROR eredetcímke lokalizálva;
- állapot és utolsó frissítés;
- vissza gomb, ha van belső navigáció;
- rögzítés/dokkolás;
- minimalizálás;
- maximalizálás/visszaállítás;
- widgetté alakítás, ha támogatott;
- bezárás.

Tartalom:

- rövid összefoglaló;
- szükséges állapot-, lista- vagy beállítási komponens;
- forrás és frissítési idő;
- üres, betöltési, korlátozott és hibaállapot;
- műveleti terület csak Core Review-szerződéshez kötve.

Lábléc, ha szükséges:

- elsődleges és másodlagos művelet;
- jóváhagyási követelmény;
- adatút és kockázati szint;
- „Mégse” mindig egyértelműen elérhető.

## 8. Window Manager szerződés

### WindowState

```ts
type WindowState = {
  id: string;
  kind: "panel" | "inspector" | "modal" | "widget";
  surfaceId: string;
  titleKey: string;
  origin: "LIVE" | "PREVIEW" | "VISION" | "UNKNOWN" | "RESTRICTED" | "ERROR";
  position: { x: number; y: number };
  size: { width: number; height: number };
  minSize: { width: number; height: number };
  maxSize?: { width: number; height: number };
  zIndex: number;
  dock: "none" | "left" | "right" | "bottom";
  mode: "normal" | "minimized" | "maximized" | "hidden";
  pinned: boolean;
  widgetCapable: boolean;
  previousGeometry?: { x: number; y: number; width: number; height: number };
};
```

### Kötelező viselkedés

- fejlécnél fogva mozgatható;
- nyolc irányból méretezhető;
- képernyőn belüli minimum látható fejléc mindig megmarad;
- viewport-változáskor automatikusan biztonságos területre kerül;
- fókuszba kerülő ablak előre jön;
- z-index normalizálódik, nem nő korlátlanul;
- bal/jobb/felső/alsó szélhez illeszthető;
- félképernyős és negyedképernyős snap támogatott;
- `Shift` mellett szabad mozgás, opcionálisan rács nélkül;
- `Alt` vagy dedikált parancs mellett középről méretezhető, ha a könyvtár támogatja;
- minimalizált ablak az Ablakpolcra kerül;
- rejtett panel a sidebar vagy Ablak menüből visszahívható;
- bezárt ablak tartalma nem fut tovább szükségtelenül;
- panelenként csak egy példány az alap, de ahol értelmes, explicit többpéldányos mód engedhető;
- a high-risk modal mindig legfelül marad;
- a háttérben maradt ablak `aria-hidden` csak valódi modal esetén legyen.

### Billentyűzet

- `Cmd/Ctrl + K`: parancspaletta;
- `Cmd/Ctrl + ,`: Beállítások;
- `Cmd/Ctrl + L`: Beszélgetés fókusza;
- `Cmd/Ctrl + Shift + A`: Jóváhagyások;
- `Cmd/Ctrl + W`: aktív panel bezárása, nem az egész alkalmazásé;
- `Cmd/Ctrl + M`: minimalizálás;
- `Cmd/Ctrl + Shift + F`: panel maximalizálása;
- `Escape`: popover bezárása vagy biztonságos modal elutasítása;
- `Tab` és nyílbillentyűk: teljes kezelhetőség egér nélkül.

## 9. Ablakpolc és elrejtés

A fejléc vagy alsó sáv tartalmazzon kompakt Ablakpolcot:

- minden minimalizált ablak ikonja és címe;
- függő állapot vagy számláló;
- kattintásra visszaállítás;
- kontextusmenü: visszaállítás, dokkolás, bezárás;
- „Minden ablak megjelenítése”;
- „Minden nem rögzített ablak elrejtése”;
- „Elrendezés alaphelyzetbe állítása”.

A felhasználó ne tudja úgy elrejteni az összes kommunikációs és navigációs
belépési pontot, hogy csak újraindítással lehessen visszatérni.

## 10. Funkciók és a hozzájuk tartozó ablakok

### Áttekintés / Föld / Rendszer

Nyitandó ablak: `SystemOverviewWindow`

- Core és Runtime állapot;
- aktuális munkamenet;
- tulajdonos és assurance;
- aktív feladatok és folyamatok;
- függő jóváhagyások;
- AI/provider rövid állapot;
- utolsó fontos esemény;
- rendszer szüneteltetése/folytatása csak Review útvonalon.

### Biztonsági gyűrű

Nyitandó ablak: `SecurityPolicyWindow`

Lapok:

1. Áttekintés
2. Jóváhagyások
3. Jogosultságok és szerepkörök
4. Munkamenet-biztonság
5. Adatküldési szabályok
6. Integritás és Trust
7. Biztonsági beállítások

High-risk művelet ebből is külön modális Review ablakot nyit.

### Hold / memória és tárhely

Nyitandó ablak: `KnowledgeStorageWindow`

Lapok:

1. Context
2. Memory
3. Knowledge
4. Dokumentumok
5. Tárhely
6. Mentés és helyreállítás
7. Tanulási javaslatok

Minden rekordnál forrás, tulajdonos, megőrzés, érzékenység és törlési út
látható. Nyers tartalom alapból nem kerül távoli providerhez.

### Beszélgetés

Nyitandó ablak: `CommunicationWindow`

- teljes chat-előzmény az aktuális engedélyezett munkamenetben;
- írás/diktálás/beszélgetés mód;
- provider/model és adatút;
- kontextuscsomag;
- válasz eredete és bizonyíték/diagnosztika;
- hangmunkamenet állapota;
- megszakítás, újrapróbálás és tisztázás.

### Feladatok

Nyitandó ablak: `TaskCenterWindow`

- tervezett, aktív, szüneteltetett, befejezett és megszakított feladatok;
- feladat részlete, lépések, eredmény és forrás;
- szűrés és keresés;
- létrehozás, szüneteltetés, folytatás és lezárás;
- automatizálás nem indulhat pusztán a panelből.

### Jóváhagyások

Nyitandó ablak: `ApprovalCenterWindow`

- függő, jóváhagyott, elutasított és lejárt kérelmek;
- cél, hatás, kockázat, paraméter-összefoglaló és időablak;
- high-risk friss hitelesítés állapota;
- jóváhagyás/elutasítás külön Core Interaction útvonalon;
- tömeges high-risk jóváhagyás nincs.

### AI-szolgáltatók

Nyitandó ablak: `ProviderCenterWindow`

- helyi és távoli providerek;
- modellek és elérhetőség;
- alapértelmezett választás;
- adatút és adatkezelési figyelmeztetés;
- képességek és korlátok;
- használati és hibastátusz;
- titok vagy API-kulcs soha nem jelenik meg.

### Képességek

Nyitandó ablak: `CapabilityCenterWindow`

- Capability Tree;
- érettségi szint;
- elérhető, korlátozott, hiányzó és tervezett képesség;
- Skills és alkalmazható műveletek;
- szükséges Platform/Policy/Integration függőség;
- hiányzó képesség fejlesztési javaslata, automatikus önmódosítás nélkül.

### Integrációk és programok

Nyitandó ablak: `IntegrationCenterWindow`

- észlelt, kezelhető és nem támogatott programok külön;
- platformadapter és Skill kapcsolat;
- engedélykövetelmény;
- látható megnyitás/megmutatás javaslat;
- alkalmazásspecifikus integrációk;
- közvetlen általános shell vagy tetszőleges programindítás nincs.

### Platform és eszközök

Nyitandó ablak: `PlatformDeviceWindow`

- aktuális OS és adapter;
- natív képességek és engedélyállapotok;
- helyi eszköz;
- későbbi hitelesített távoli eszközök;
- kapcsolat, visszavonás és utolsó észlelés;
- platformfüggő funkciók közérthető jelölése.

### Monitorok

Nyitandó ablak: `MonitorCenterWindow`

- CPU, memória, swap, tárhely, hálózat;
- akkumulátor és hőmérséklet, ahol elérhető;
- folyamatok és szolgáltatások;
- forrás és frissítési idő minden értéknél;
- hiányzó adat `ismeretlen`, nem nulla;
- külön leválasztható monitorwidgetek.

### Aktivitás

Nyitandó ablak: `ActivityTimelineWindow`

- időrendi rendszer-, feladat-, provider-, jóváhagyási és műveleti esemény;
- szűrés forrás és típus szerint;
- tartalomminimalizált audit;
- hang és beszélgetésszöveg nem kerül automatikusan auditba;
- kapcsolódó feladat vagy eredmény megnyitható.

### Tulajdonos és munkamenet

Nyitandó ablak: `OwnerSessionWindow`

- aktuális helyi tulajdonos/profil;
- OS-munkamenetből származó hitelesítési kontextus;
- szerepkör és hangutasítási jogosultság;
- aktív/szüneteltetett/korlátozott állapot;
- újrahitelesítés kérése csak Platform-határon;
- jelszó vagy biometrikus adat nem jelenik meg és nem tárolódik.

### Beállítások

Nyitandó ablak: `SettingsWindow`

Bal oldali kategóriák:

1. Megjelenés és témák
2. Dashboard és ablakok
3. Nyelv és lokalizáció
4. Hang és beszéd
5. AI-szolgáltatók
6. Képességek és integrációk
7. Biztonság és adatvédelem
8. Értesítések
9. Rendszer és diagnosztika
10. Import, export és alaphelyzet

Minden változtatásnál azonnali Preview, visszavonás és alapérték. Biztonsági
beállítás csak külön review és szükség esetén hitelesítés után menthető.

## 11. Statikus Dashboard alapelrendezés

Alapértelmezett nagy képernyős profil:

```text
┌──────────────────────────── GlobalHeader ────────────────────────────┐
│ Sidebar │ System summary / current focus │ Approval + Activity stack │
│         │                                  │                          │
│         │ Tasks / Capabilities             │ Monitor widgets          │
│         │                                  │                          │
│         └──────────── CommunicationDock / Chat ───────────────────────│
└───────────────────────────────────────────────────────────────────────┘
```

- bal: navigáció;
- közép: aktuális fő munkafelület;
- jobb: függő döntések, aktivitás és kompakt monitorok;
- alul: kommunikáció;
- minden blokk átméretezhető vagy lebegő ablakká alakítható;
- a felhasználó elrendezési profilt választhat és menthet.

## 12. Orbitális nézet és a Shell kapcsolata

- a 3D világ a MainWorkspace háttere;
- Föld, gyűrű, Hold, műhold vagy sikló kattintása csak `surfaceId`-t küld;
- a Window Manager a `surfaceId` alapján nyitja a megfelelő 2D ablakot;
- az ablak az objektum képernyőre vetített anchor-pontjából animálható;
- bezáráskor ugyanoda húzódhat vissza;
- a 3D objektum nem tartalmaz üzleti vagy biztonsági logikát;
- Blender-export cseréje nem módosíthatja a panelkomponenseket;
- hiányzó Scene esetén a teljes statikus Dashboard továbbra is használható.

## 13. Elrendezés mentése

Csak eszközhelyi preferencia menthető böngészőtárba a Preview során. Kanonikus
Core- vagy felhasználói adat nem.

Javasolt séma:

```ts
type LayoutProfile = {
  schema: "dashboard-layout.v1";
  profileId: string;
  name: string;
  locale: string;
  viewMode: "static" | "orbital";
  sidebar: { mode: "open" | "compact" | "hidden"; width: number; pinned: boolean };
  communicationDock: { mode: "collapsed" | "docked" | "floating"; height: number };
  windows: WindowState[];
  updatedAt: string;
};
```

Kötelező:

- Zod-validálás betöltéskor;
- séma-verzió;
- migrációs függvény;
- hibás adatnál biztonságos alapelrendezés;
- export/import csak explicit felhasználói művelettel;
- „Alaphelyzet visszaállítása” megerősítéssel;
- kijelzőazonosítóhoz vagy képernyőprofilhoz kötött geometria;
- leválasztott kijelző ablakai automatikusan az elsődleges kijelzőre térnek.

## 14. Képernyőprofilok

### Nagy asztali: 1440 px fölött

- teljes oldalsáv;
- szabad lebegő és dokkolt ablakok;
- többpaneles statikus elrendezés;
- orbitális Scene teljes részletességgel.

### Laptop: 1024–1439 px

- kompakt oldalsáv;
- legfeljebb két dokkolt oszlop;
- chat alapból összecsukott;
- lebegő ablakok viewport-korláttal.

### Tablet: 768–1023 px

- overlay oldalsáv;
- egy fő panel és opcionális inspector;
- korlátozott lebegőablak, inkább teljes panel;
- touch cél legalább 44×44 px.

### Mobil: 767 px alatt

A mobil nem a desktop szabadon lebegő ablakainak lekicsinyített változata.

- alsó navigáció;
- teljes képernyős lapok és sheetek;
- chat elsődleges felület;
- nincs tetszőleges ablakmozgatás;
- high-risk review teljes képernyős;
- orbitális világ egyszerűsített navigáció vagy statikus kép lehet;
- később külön mobil alkalmazáshéj és VPN-kommunikáció használhatja ugyanazt a
  Core/Interaction szerződést.

## 15. Lokalizáció

- belső gépi kód nem fordítandó és nem jelenítendő meg;
- a UI kizárólag locale-katalógusból olvas címkét;
- `hu-HU` alapértelmezett;
- `en-US` első fallback;
- új nyelv külön katalógus és teszt;
- dátum, idő, szám, tárhely és százalék locale szerint formázandó;
- nincs szöveg közvetlenül komponensbe égetve a fejlesztői placeholderen kívül;
- hosszabb fordítás nem vágható le; a panelnek rugalmasan kell nőnie;
- jobb-bal írásirány későbbi támogatására az elrendezés logikai CSS-tulajdonságot
  használjon (`inline-start`, `inline-end`).

## 16. Akadálymentesség

- WCAG 2.2 AA cél;
- teljes billentyűzet-kezelés;
- látható fókusz;
- megfelelő kontraszt;
- állapot nem közölhető csak színnel;
- minden ikonhoz név és tooltip;
- ablakmozgatás/átméretezés menüből és billentyűzettel is elérhető;
- `prefers-reduced-motion` esetén animáció csökkentése;
- `prefers-contrast` és nagyított betű kezelése;
- screen reader számára ablaknyitás, állapotváltozás és hiba bejelentése;
- 3D Scene külön, rövid rendszerleírást és alternatív statikus navigációt kap.

## 17. Állapot- és eredetmodell

Minden megjelenő komponens külön kezelje:

- üzemi állapotot;
- eredetet;
- utolsó frissítést;
- forrást;
- szükséges felhasználói teendőt.

Gépi kód például `provider_failed`; megjelenített címke a kiválasztott locale
szerint készül. A Dashboard a Core `status_label`, `origin_label` és
`required_user_action_label` mezőit használja, vagy ugyanazt a közös
lokalizációs katalógust alkalmazza. PREVIEW adat soha nem jelenhet meg LIVE-ként.

## 18. Gateway- és szándékhatár

A jelenlegi `dashboard-contract.ts` jó kiindulás, de bővítendő:

```text
window.open / close / move / resize / dock / minimize / restore
navigation.surface.open
communication.mode.select
communication.message.submit
task.review.request
approval.review.request
settings.preview / review / apply
layout.save / restore / reset
```

A `window.*`, `layout.*` és tisztán vizuális navigációs szándék helyi Shell-
állapot lehet. Minden rendszer-, adat-, biztonsági vagy végrehajtási kérés a
Dashboard Gateway → Core Interaction → Policy → Review útvonalon halad.

## 19. Javasolt fájlszerkezet

```text
app/
├── page.tsx
├── layout.tsx
├── globals.css
├── dashboard-contract.ts
├── localization/
│   ├── index.ts
│   ├── hu-HU.ts
│   └── en-US.ts
├── shell/
│   ├── DashboardShell.tsx
│   ├── GlobalHeader.tsx
│   ├── GlobalSidebar.tsx
│   ├── MainWorkspace.tsx
│   ├── CommunicationDock.tsx
│   └── WindowShelf.tsx
├── windows/
│   ├── WindowManager.tsx
│   ├── FloatingWindow.tsx
│   ├── ModalLayer.tsx
│   ├── window-registry.ts
│   └── layout-storage.ts
├── surfaces/
│   ├── SystemOverviewWindow.tsx
│   ├── SecurityPolicyWindow.tsx
│   ├── KnowledgeStorageWindow.tsx
│   ├── CommunicationWindow.tsx
│   ├── TaskCenterWindow.tsx
│   ├── ApprovalCenterWindow.tsx
│   ├── ProviderCenterWindow.tsx
│   ├── CapabilityCenterWindow.tsx
│   ├── IntegrationCenterWindow.tsx
│   ├── PlatformDeviceWindow.tsx
│   ├── MonitorCenterWindow.tsx
│   ├── ActivityTimelineWindow.tsx
│   ├── OwnerSessionWindow.tsx
│   └── SettingsWindow.tsx
├── state/
│   ├── dashboard-store.ts
│   ├── preview-data.ts
│   └── schemas.ts
└── components/
    ├── StatusBadge.tsx
    ├── OriginBadge.tsx
    ├── EmptyState.tsx
    ├── ErrorState.tsx
    ├── LoadingState.tsx
    └── ApprovalSummary.tsx
```

Az orbitális renderer maradjon külön `components/orbital/` és `config/`
könyvtárban. A Shell ne importáljon Blender-forrásfájlt.

## 20. Megvalósítási sorrend

### Shell Batch A — szerkezeti alap

1. kanonikus forráspéldány ellenőrzése;
2. tokenek és lokalizációs katalógus;
3. DashboardShell, fejléc, oldalsáv, munkaterület;
4. Scene Slot;
5. statikus Preview adatszerződés;
6. Storybook/alap komponenspróba.

**Átvételi pont:** nincs ablakmozgatás és nincs Core-bekötés; a szerkezet minden
képernyőprofilon stabil.

### Shell Batch B — Window Manager

1. WindowState és registry;
2. nyitás, fókusz, z-index és bezárás;
3. mozgatás és átméretezés;
4. dokkolás, snap, minimalizálás és Ablakpolc;
5. billentyűzet-kezelés;
6. layout persistencia és hibás séma fallback.

**Átvételi pont:** több ablak biztonságosan mozgatható, elrejthető és
visszahozható; semmi nem veszhet el képernyőn kívül.

### Shell Batch C — globális felületek

1. chat/CommunicationDock;
2. értesítési központ;
3. parancspaletta;
4. jóváhagyási modal keret;
5. beállítási keret;
6. üres/hiba/korlátozott/PREVIEW állapotok.

### Shell Batch D — funkcióablakok

Először csak Preview adat és vizuális állapotgép:

1. System Overview;
2. Security + Approval Center;
3. Communication;
4. Tasks;
5. Memory/Knowledge/Storage;
6. Provider + Capability + Integration;
7. Platform/Device + Monitor + Activity;
8. Owner/Session + Settings.

### Shell Batch E — minőség és átadás

1. reszponzív profilok;
2. akadálymentesség;
3. `hu-HU` és `en-US` vizuális ellenőrzés;
4. Playwright screenshot baseline;
5. teljes build;
6. jóváhagyott egyirányú Presentation-szinkron.

Core-bekötés csak külön következő batchben induljon.

## 21. Tesztmátrix

Kötelező automata tesztek:

- ablak nyitása és egyedi azonosító;
- fókusz és z-index;
- mozgatás viewport-határon belül;
- minimum/maximum méret;
- dokkolás és visszaállítás;
- minimalizálás és Ablakpolc;
- elrejtés után visszahívás;
- modal prioritás;
- hibás layout visszaállítása;
- locale-váltás gépi kód módosítása nélkül;
- PREVIEW/LIVE eredet elkülönítése;
- reduced motion;
- billentyűzetes teljes út;
- mobilprofilban lebegő ablak helyett sheet/fullscreen felület.

Vizuális baseline profilok:

- 2560×1440;
- 1920×1080;
- 1440×900;
- 1366×768;
- 1024×768;
- 768×1024;
- 390×844 külön mobilnézetként.

## 22. Kész definíció

A Dashboard Shell első változata akkor átvehető, ha:

1. Blender nélkül is teljesen használható statikus munkafelületet ad;
2. a Scene Slot később cserélhető a panelrendszer átírása nélkül;
3. minden panel mozgatható, méretezhető, dokkolható, minimalizálható és
   visszahozható, ahol ez az adott paneltípusnál biztonságos;
4. a high-risk modal nem rejthető el és nem kerülhet háttérbe;
5. az elrendezés újraindítás után visszaáll, hibás adatnál biztonságosan javul;
6. magyar és angol felület ugyanazokat a gépi kódokat használja;
7. PREVIEW nem állít LIVE működést;
8. nincs közvetlen Core-, Platform-, Security-, provider- vagy Integration-hívás;
9. egér, billentyűzet és touch profil támogatott;
10. a támogatott képernyőméreteken nincs levágott vagy visszahozhatatlan panel;
11. build, komponens-, interakciós és vizuális teszt sikeres;
12. a Blender-munkát és annak fájljait a fejlesztés nem módosította.

## 23. Első feladat az átvevő alteregónak

1. Olvasd el teljesen ezt a handoffot.
2. Olvasd el:
   - `Visual/DASHBOARD_FUNCTION_STRUCTURE.md`;
   - `Visual/ORBITAL_DASHBOARD_VIEWS.md`;
   - `Visual/DASHBOARD_PRODUCTION_PIPELINE.md`;
   - `Visual/EARTH_THEME_DESIGN_SYSTEM.md`;
   - `ALL-is-One/Presentation/Dashboard/INTEGRATION.md`.
3. Készíts diffet a két Dashboard-példány között.
4. Ne futtasd a jelenlegi szinkronszkriptet.
5. Jelöld meg a javasolt kanonikus munkapéldányt.
6. Készíts Shell Batch A tervet fájlszintű bontásban.
7. Csak a forráspéldány jóváhagyása után kezdj kódot módosítani.
8. A Blender-könyvtárhoz ne nyúlj.
