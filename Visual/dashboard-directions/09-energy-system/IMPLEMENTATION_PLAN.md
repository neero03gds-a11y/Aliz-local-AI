# 09 — Energy System — részletes megvalósítási terv

**Magyar név:** Energiarendszer
**Kiinduló állapot:** `design_package`
**Következő cél:** önálló `visual_world_prototype`
**Végső cél:** személyesen elfogadott macOS, Windows és Linux desktop Visual
World
**Platformhatár:** nem készül mobil- vagy tablet-Dashboard és nem készül
témánkénti mobilváltozat.

## 1. Referenciaeredet

A terv a `dashboard-energy-system` névről `09-energy-system` névre átnevezett
témamappa alábbi hat kanonikus referenciájának elemzéséből készült:

1. `01-energy-core-overview.png`;
2. `02-projects.png`;
3. `03-memory-knowledge.png`;
4. `04-automation.png`;
5. `05-relationships.png`;
6. `06-conversation-command.png`.

A hat kép és a hozzájuk tartozó `README.md` az aktív `09-energy-system`
témamappában marad. Az átnevezés nem változtatja meg a referenciaanyagok
tartalmát vagy kanonikus szerepét.

## 2. Termékcél

Az Energy System a rendszer működését egy élő digitális energiaszövetként
jeleníti meg. Az energia alakja, iránya, sűrűsége és csomópontjai adatot,
figyelmet, kapcsolatot, függőséget, feldolgozást, döntést és ellenőrzött
eredményt közölnek.

A végleges téma nem a referencia állandó oldalsávjának és panelrácsának
pixelpontos újraépítése. A Core és a munkaterületek egyetlen folyamatos vizuális
világot alkotnak. A részletes felületek az energiamezőből bontakoznak ki, majd
bezáráskor visszaoldódnak abba.

## 3. Megőrzendő vizuális identitás

- mélyfekete háttér;
- cián energia- és adatáram;
- arany fókusz, figyelem és döntési energia;
- smaragd igazolt állapot;
- vörös hiba, veszély vagy romboló művelet;
- vékony műszaki rács;
- ritka pontmező;
- hajlékony energiaszálak;
- levágott sarkú műszaki részletfelületek;
- széles betűközű monospace tipográfia;
- csomópontok és irányított energiautak;
- erős forrás–feldolgozás–eredmény kapcsolat.

## 4. Kerülendő megoldások

- azonos panelrács minden funkcióhoz;
- állandó generikus oldalsáv;
- dekoratív, folyamatos energiaáramlás;
- túl sok pont, bloom vagy részecske;
- minden elem neonként világítása;
- valós esemény nélküli aktivitás;
- közvetlen végrehajtás a vizuális témából;
- olvashatatlan 3D vagy Canvas-szöveg;
- funkció nélküli energiacsomópont;
- a referenciák egyszerű Shell-skinként történő másolása.

## 5. Alapmetafora

A teljes rendszer egyetlen, folyamatos energiaszövet. A középpont az
**Energy Core**. A többi tartomány nem külön alkalmazásoldal, hanem a Core
energiaszövetének eltérő rendeződése.

> A megjelenített energia csak kanonikus állapotból vagy eseményből származhat.
> Hiányzó adat esetén a világ nyugodt vagy `UNKNOWN`; nem generál dekoratív
> aktivitást.

Az energia vizuális jelentése:

- adat;
- figyelem;
- rendszeraktivitás;
- kapcsolat;
- függőség;
- feldolgozás;
- döntés;
- műveleti szándék;
- ellenőrzött eredmény.

Az energia nem jelent automatikusan elektromos fogyasztást, teljesítményt vagy
terhelést. Ilyen jelentést csak külön, névvel és mértékegységgel rendelkező
kanonikus adat kaphat.

## 6. Fő működési tartományok

### CORE — központi rendszerkép

- általános állapot;
- Core;
- platform;
- kapcsolat;
- aktív munkamenet;
- aktuális energiaútvonalak;
- fontos figyelmi állapotok;
- kommunikációs belépés.

### FLOW — folyamatok és projektek

- projektek;
- feladatok;
- automatizálások;
- ütemezések;
- műveleti folyamatok;
- függőségek;
- jóváhagyási kapuk;
- eredmények.

### SIGNAL — kapcsolatok és események

- személyek;
- csapatok;
- integrációk;
- alkalmazások;
- eszközök;
- értesítések;
- aktivitás;
- kommunikációs csatornák;
- adatútvonalak.

### MEMORY — memória, tudás és tárolás

- ellenőrzött tények;
- tapasztalatok;
- minták;
- döntések;
- források;
- bizonyosság;
- megőrzés;
- visszavonás;
- tárhely;
- mentések;
- verziók;
- naplók.

### CONTROL — biztonság és rendszerirányítás

- Policy;
- jogosultságok;
- jóváhagyások;
- automatizálási feltételek;
- AI-szolgáltatók;
- modellek és routing;
- képességek;
- rendszerkörnyezet;
- monitorok;
- diagnosztika;
- beállítások.

### PROJECTS gyorsfókusz

A referencia külön Projects belépési pontja megtartható gyorsfókuszként, de
szemantikailag a `FLOW` tartomány része. Nem külön alapvető energiaelem.

## 7. Navigációs modell

Az állandó bal oldali sín helyett a Core körül kompakt energiaspektrum jelenik
meg.

### Nyugalmi állapot

- középen az Energy Core;
- körülötte öt halvány energiahorgony;
- `CORE`, `FLOW`, `SIGNAL`, `MEMORY`, `CONTROL`;
- csak az aktív tartomány neve teljesen látható;
- a többi ikonként és rövid fényvonalként marad elérhető.

### Hover és billentyűfókusz

- a tartomány saját energiaformája előrajzolódik;
- megjelenik a név és rövid állapot;
- a Core-ból egyetlen kapcsolat vezet hozzá;
- az elrendezés nem mozdul el.

### Kiválasztás

1. A kiválasztott energiahorgony aktiválódik.
2. A Core rövid energiaimpulzust küld felé.
3. A központi energiaszövet átrendeződik a tartomány saját formájába.
4. A részletes munkafelület csak ezután válik olvashatóvá.
5. A többi tartomány peremhorgonyként elérhető marad.

### Közvetlen elérési utak

- parancskeresés;
- billentyűzetes tartományváltás;
- kommunikációs kérés;
- kanonikus funkciólista;
- legutóbbi munkafelületek;
- figyelmi vagy jóváhagyási esemény.

Egyetlen funkció sem függhet kizárólag az energiaforma vizuális felismerésétől.

## 8. Energy Core főnézet

A központi hullámzó energiaforma a rendszer összesített állapotát mutatja.

Lehetséges, dokumentált vizuális mezők:

- szélesség: aktív tartományok száma;
- sűrűség: igazolt feldolgozási aktivitás;
- irány: adat vagy szándék útja;
- cián: normál helyi adatfolyam;
- arany belső szál: figyelem vagy döntés;
- smaragd csomópont: igazolt eredmény;
- törés: blokkolt vagy offline út;
- halványodás: elavult vagy ismeretlen adat.

A vizuális paramétereket csak kanonikus read model vezérelheti.

### Core összefoglaló

A referencia jobb oldali `READY` panelje nem marad állandó általános kártya.
A Core jobb oldali energiarétege kisimul, ebből bomlik ki az összefoglaló, majd
bezáráskor visszaoldódik a mezőbe.

Kötelező tartalom:

- Core;
- Flow;
- Signal;
- Memory;
- Control;
- kapcsolat;
- frissesség;
- adatforrás;
- függő jóváhagyások;
- hibák és blokkolások.

## 9. Projektek és feladatok

A projekt stabil energiamag, a mérföldkő energiacsomópont, a feladat kisebb
impulzus vagy áramlási szakasz.

### Vizuális jelentés

- projektkapcsolat: dokumentált függőségi út;
- blokkolás: megszakadt út;
- jóváhagyás: arany kapu;
- elkészült állapot: smaragd záródás;
- zárolt projekt: sötét, lezárt mag;
- kiválasztás: arany fókusz.

### Munkafelület

- projektlista;
- aktuális cél;
- állapot;
- készültség;
- következő mérföldkő;
- következő művelet;
- felelős;
- függőségek;
- döntések;
- jóváhagyások;
- aktivitás;
- forrás és frissesség.

Projektkiválasztáskor csak a releváns függőségek maradnak hangsúlyosak. A
részletes idővonal a projekt energiaútjából egyenesedik ki. Az inspector csak
konkrét kiválasztott objektum esetén jelenik meg.

## 10. Memória, tudás és tárolás

### Vizuális modell

- kiválasztott memória: arany központi mag;
- ellenőrzött tény: stabil cián/smaragd csomópont;
- tapasztalat: lágyabb cián kapcsolat;
- döntés: irányított elágazás;
- minta: több forrásból kialakuló összekapcsolás;
- forrás: külön eredetcsomópont;
- visszavont memória: megszakított és elhalványított struktúra.

### Kötelező részletek

- tartalom;
- forrás;
- forrástípus;
- bizonyosság;
- időbélyeg;
- frissesség;
- tulajdonos;
- megőrzés;
- tárolási hely;
- kapcsolódó emlékek;
- javítás;
- visszavonás;
- audit.

A memória visszavonása nem azonnali törlés. Review, hatáskör, kanonikus intent
és ellenőrzött eredmény szükséges.

### Tárhely-mélység

- aktív memória;
- hosszú távú tudás;
- archívum;
- mentések;
- verziók;
- naplók;
- karantén.

Az energia sűrűsége nem helyettesíti a valós tárhelyértéket és mértékegységet.

## 11. Automatizálás és műveleti folyamat

```text
Trigger
→ Conditions
→ Decision
→ Policy / Approval
→ Action
→ Outcome
```

### Kötelező állapotok

- `draft`;
- `disabled`;
- `dry_run`;
- `waiting`;
- `running`;
- `approval_required`;
- `approved`;
- `blocked`;
- `failed`;
- `completed`;
- `cancelled`;
- `stale`;
- `unknown`.

### Biztonsági út

```text
Enable intent
→ Operation Contract
→ hatókör és bemenet
→ jogosultság és kockázat
→ dry run
→ review
→ szükség esetén approval
→ Core / Policy
→ outcome
```

A vizuális `Enable Flow` vezérlő nem hajthat végre közvetlenül automatizálást.

### Execution log

- forrás;
- pontos idő;
- szakasz;
- eredmény;
- időtartam;
- policy döntés;
- hiba vagy blokkolási indok;
- műveleti azonosító.

## 12. Kapcsolatok és Signal

### Vizuális modell

- a tulajdonos vagy aktív munkamenet központi jel;
- személy vagy csapat külön Signal-csomópont;
- az él kommunikációt, közös projektet vagy engedélyezett adatkapcsolatot jelent;
- az él vastagsága csak dokumentált mezőt jelenthet;
- az arany fókusz kiválasztást, nem érzelmi értékítéletet jelent;
- a kapcsolat erőssége csak definiált és magyarázható adatból jelenhet meg.

### Kötelező tartalom

- identitás;
- kapcsolat típusa;
- utolsó interakció;
- közös projektek;
- kommunikációs preferencia;
- adatút;
- engedélyek;
- hitelesítési vagy bizalmi állapot;
- eszközök;
- legutóbbi aktivitás.

### Adatvédelmi határ

- nincs automatikus érzelmi vagy személyiségértékelés;
- a kommunikációs preferencia forrása látható;
- a kapcsolati mutató magyarázható és visszavonható;
- érzékeny részlet jogosultsági határ mögött marad.

## 13. Conversation + Command

A helyes műveleti lánc:

```text
érkezett kérés
→ értelmezés
→ források és adatok ellenőrzése
→ válasz vagy műveleti javaslat
→ hatás és jogosultság
→ review
→ approval, ha szükséges
→ Core / Policy végrehajtás
→ ellenőrzött outcome
```

Javasolt megnevezések:

- `ÉRTELMEZÉS`;
- `ELLENŐRZÉS`;
- `JAVASLAT`;
- `JÓVÁHAGYÁS`;
- `VÉGREHAJTÁS`;
- `EREDMÉNY`.

A válasz elkészülte nem jelent végrehajtást.

### Kommunikációs módok

- írás;
- diktálás;
- beszélgetés;
- csatolmány;
- források;
- átirat;
- munkamenet;
- szüneteltetés;
- megszakítás;
- újrapróbálás.

### Műveleti inspector

- források;
- adatút;
- bizonyosság;
- frissesség;
- szükséges jogosultság;
- érintett rendszerek;
- érintett felhasználók;
- kockázat;
- visszaállítás vagy visszavonhatóság;
- várható idő;
- végrehajtó.

## 14. Teljes funkcióelhelyezés

| Funkció | Energy System helye |
| --- | --- |
| ALL-is-One áttekintés | CORE |
| Feladatok és projektek | FLOW |
| Automatizálások és ütemezések | FLOW / CONTROL |
| Jóváhagyások | CONTROL és minden releváns út kapuja |
| Memória és tudás | MEMORY |
| Tárhely, mentések, verziók | MEMORY mélységi nézet |
| Kapcsolatok | SIGNAL |
| Integrációk és alkalmazások | SIGNAL |
| Értesítések és aktivitás | SIGNAL |
| AI-szolgáltatók és modellek | CONTROL |
| Ügynökök | FLOW / CONTROL |
| Képességek és eszközök | CONTROL |
| Rendszerkörnyezet | CORE / CONTROL |
| Monitorok és diagnosztika | CORE / CONTROL |
| Biztonság és Policy | CONTROL |
| Tulajdonos és munkamenet | CORE |
| Megjelenés és beállítások | CONTROL |
| Kommunikáció | minden tartományból elérhető |
| Widget | Energy Core belépési pont |
| Parancskeresés | globális energia-kommandó |

A funkcióparitási mátrix minden funkcióhoz rögzíti az elsődleges és másodlagos
belépési pontot, adatforrást, intentet, jogosultságot, állapotokat és az
üres/offline/blocked viselkedést.

## 15. Globális kontextusfunkciók

Kötelező:

- óra;
- dátum;
- hely;
- időjárás;
- kapcsolat;
- tulajdonos;
- munkamenet;
- Widget;
- témaváltás;
- ablakkezelés.

Az Energy System rendszerívében:

- óra: időimpulzus;
- dátum: ciklusjel;
- időjárás: környezeti hullám;
- hely: pozícióhorgony;
- kapcsolat: útvonaljel;
- tulajdonos: identitásmag;
- Widget: kompakt Energy Core.

Mindegyik valódi, billentyűzettel elérhető gomb. Kiválasztáskor a jelből
témaspecifikus munkafelület bontakozik ki.

## 16. Munkafelület-rendszer

### Energy Inspector

Konkrét csomópont vagy energiaút részletei.

### Flow Surface

Idővonal, folyamat, függőség vagy automatizálás.

### Evidence Surface

Memória, forrás, bizonyosság és audit.

### Contract Surface

Operation Contract, kockázat, jogosultság és jóváhagyás.

### Conversation Surface

Beszélgetés, források, átirat és műveleti lánc.

### Összecsukás

- A munkafelület energiajelként a képernyő peremére húzódik.
- Minden aktív felület külön rövid energiaszakasz.
- Hover vagy fókusz megmutatja a nevét és állapotát.
- Aktiváláskor ugyanabból a jelből nyílik vissza.
- Minden felület bezárása után visszaáll a tiszta energiatér.

## 17. Állapotnyelv

| Állapot | Energiaforma | Nem színalapú jel |
| --- | --- | --- |
| aktív | folyamatos cián út | iránynyíl |
| figyelmet vár | arany csomópont | nyitott kapu |
| igazolt | smaragd érkezés | ellenőrző forma |
| approval szükséges | arany küszöb | rombuszkapu és felirat |
| blocked | megszakadt borostyán/vörös út | lezárt kapu |
| error | vörös törés | hibaikon és indok |
| offline | sötét, szaggatott út | offline felirat |
| stale | halvány energia | időbélyeg |
| unknown | üres mag | kérdőjel |
| loading | épülő pontsor | folyamatfelirat |
| cancelled | visszahúzódó út | megszakításjel |

Adateredet:

- `LIVE`;
- `PREVIEW`;
- `VISION`;
- `BLOCKED`;
- `UNKNOWN`.

A referenciaadatok mind `PREVIEW`.

## 18. Mozgásrendszer

### Nyugalom

- a Core lassan lélegzik;
- minimális belső energiaeltolódás;
- nincs állandó gyors részecskemozgás;
- az inaktív tartományok szinte állnak.

### Navigáció

- rövid energiaimpulzus indul a kiválasztott tartomány felé;
- a Core 500–800 ms alatt rendeződik át;
- a szöveg csak a szerkezet stabilizálódása után jelenik meg.

### Valós folyamat

- csak az aktuális szakasz animálódik;
- a korábbi szakasz statikus igazolt állapot;
- a következő szakasz halvány;
- approval esetén az energia a kapunál megáll;
- outcome esetén egyszeri érkezési jel jelenik meg.

### Reduced motion

- nincs részecskeáramlás;
- nincs térbeli morfolás;
- statikus irányított vonalak;
- rövid áttűnés;
- explicit állapotfelirat;
- teljes funkcióparitás.

## 19. Saját Energy System Widget-kép

Minden témához saját Widget-kép tartozik. Az Energy System központi
Widget-vizuálja kompakt, önmagába forduló energiahurok vagy energiacsomó.

### Vizuális forma

- átlátszó háttér;
- két összefonódó cián energiaszalag;
- középen meleg arany mag;
- három–öt elkülönülő csomópont;
- kis méretben is felismerhető sziluett;
- nincs szöveg;
- nincs miniatűr Dashboard;
- nincs sűrű részecskemező.

### `idle`

- nyugodt cián hurok;
- halvány arany mag;
- minimális fénylégzés.

### `working`

- egyetlen rövid energiaimpulzus halad végig a hurkon;
- az aktív csomópont fényesebb;
- a teljes forma nem villog.

### `speaking`

- az energiaív lokálisan reagál a beszéd ritmusára;
- az arany mag finoman pulzál;
- a sziluett nem esik szét.

### Akadálymentes változatok

- Reduced motion: külön statikus kép mindhárom állapothoz.
- High contrast: erősebb hurokkontúr és kitöltött csomópontok.
- A vizuál glow nélkül is felismerhető.

### Elkészítendő assetek

- `energy-system-widget-idle.png`;
- `energy-system-widget-working.png`;
- `energy-system-widget-speaking.png`;
- szerkeszthető nagy felbontású forrás;
- átlátszó hátterű exportok;
- reduced-motion baseline-ok;
- high-contrast baseline-ok.

A téma csak a Widget központi vizuálját adja. A kanonikus Widget működését nem
cseréli le.

## 20. Technikai megvalósítás

### Rétegezés

- szemantikus HTML a szöveghez és vezérlőkhöz;
- CSS a kompozícióhoz és munkafelületekhez;
- SVG a gráfokhoz, csomópontokhoz és statikus útvonalakhoz;
- Canvas/WebGL az Energy Core-hoz és nagy energiaszövethez;
- elkülönített JavaScript állapotgép;
- Web Audio csak aktív diktálási vagy beszédállapotban;
- Platform Adapter macOS, Windows és Linux rendszerhez.

Az energiaszövet prezentációs réteg. Nem számolja ki a rendszerállapotot, nem
figyeli önállóan a hálózatot, nem inferál aktivitást, és csak kanonikus
snapshotból vagy eseményből renderel.

### Komponensek

```text
EnergySystemWorld
├── EnergyCore
├── EnergyDomainNavigator
├── EnergyFieldRenderer
├── FlowWorkspace
├── SignalWorkspace
├── MemoryWorkspace
├── ControlWorkspace
├── ProjectsWorkspace
├── ConversationPipeline
├── EnergyInspector
├── OperationContractSurface
├── ContextUtilities
├── WorkspaceEdgeSignals
├── EnergyWidgetVisual
├── PlatformAdapter
└── AccessibilityRepresentation
```

## 21. Belső állapotmodell

- `activeDomain`;
- `selectedEntity`;
- `selectedRoute`;
- `energySnapshot`;
- `flowStages`;
- `routeProvenance`;
- `dataFreshness`;
- `operationContract`;
- `approvalState`;
- `outcomeState`;
- `openWorkspaces`;
- `conversationState`;
- `contextUtility`;
- `connectionState`;
- `platformCapabilities`;
- `motionPreference`;
- `contrastPreference`.

A vizuális energia intenzitása nem jogosultsági vagy végrehajtási állapot.

## 22. Desktop platformok

Azonos Energy System világ készül:

- macOS;
- Windows;
- Linux.

Platformonként ellenőrzendő:

- ablakkezelés;
- teljes képernyő;
- DPI és skálázás;
- többmonitoros működés;
- GPU/WebGL;
- hardveres gyorsítás nélküli fallback;
- billentyűzet;
- hang;
- biztonságos tárolás;
- rendszeradatok;
- értesítések;
- Widget.

Ha nincs helyi mikrofon vagy hangszóró, az egyszer használható QR-kóddal
párosított, eszközhöz kötött kulcsot használó mobil kliens távoli írás-,
mikrofon- és hangszóró-végpontként használható VPN-en keresztül.

## 23. Desktop méretprofilok

### Nagy teljes képernyő

- teljes Energy Core;
- tartománynavigáció;
- részletes inspector;
- kommunikáció;
- teljes energia- és gráftér.

### Közepes ablak

- kisebb Core;
- egy fő munkafelület;
- egy részletréteg;
- ritkább másodlagos energiaelemek.

### Legkisebb támogatott desktop ablak

- egyszerre egy fő munkafelület;
- az inspector váltott rétegként jelenik meg;
- a tartományhorgonyok kompakt spektrummá rendeződnek;
- a kommunikáció elérhető marad;
- nincs levágás;
- nem alakul mobil Dashboarddá.

## 24. Hozzáférhetőség és lokalizáció

- Minden energiacsomópont valódi fókuszolható vezérlő.
- A gráfoknak lineáris, szöveges megfelelőjük van.
- A billentyűzetes mozgás követi a vizuális kapcsolatokat.
- A fókusz nem csak glow.
- Az állapot nem csak szín.
- 200%-os szövegnél a munkafelületek újrarendeződnek.
- Reduced motion teljes értékű.
- High contrast glow nélkül is működik.
- A képernyőolvasó nem kap folyamatos részecske-eseményeket.
- A dinamikus változások összefoglalva kerülnek live regionbe.
- A gráf minden kijelölt kapcsolata szövegesen is megnyitható.
- A minimum interaktív célterület 44×44 CSS pixel.
- Magyar az alapértelmezett nyelv, angol választható.

## 25. Első működő vertikális szeletek

### Projects

```text
CORE
→ FLOW
→ projektmag
→ feladat
→ módosítási szándék
→ review
→ PREVIEW outcome
```

### Automation

```text
CONTROL
→ automatizálási folyamat
→ dry run
→ Operation Contract
→ review
→ approval intent
→ Core / Policy
→ ellenőrzött outcome
```

### Kommunikáció

```text
kérés
→ értelmezés
→ forrásellenőrzés
→ válasz vagy javaslat
→ hatás és jogosultság
→ approval, ha szükséges
→ végrehajtás
→ outcome
```

### Memória

```text
MEMORY
→ memória kiválasztása
→ forrás és bizonyosság
→ javítási vagy visszavonási intent
→ review
→ Core / Policy
→ outcome
```

## 26. Megvalósítási fázisok és elfogadási kapuk

### 0. Referencia- és státuszrögzítés

- A `09-energy-system` az aktív témamappa.
- A hat meglévő kép a kanonikus referencia-család.
- A mappa `README.md` fájlja az új névhez és Visual World-szabványhoz igazodik.
- Kezdő státusz: `design_package`.

**Elfogadás:** egyértelmű fájlhely, státusz és forrásigazság.

### 1. Témaspecifikáció és funkcióparitás

- metafora;
- öt fő tartomány;
- teljes funkciólista;
- állapotnyelv;
- platformhatár;
- Widget;
- adat- és biztonsági szabályok.

**Elfogadás:** nincs hiányzó kanonikus funkció.

### 2. Energy Core proof of concept

- energiahurok;
- csomópontok;
- állapotvezérlés;
- `LIVE/PREVIEW/UNKNOWN`;
- reduced motion;
- high contrast;
- GPU fallback.

**Elfogadás:** a Core hű a referenciához, de nem dekoratív animáció.

### 3. Tartománynavigáció

- CORE;
- FLOW;
- SIGNAL;
- MEMORY;
- CONTROL;
- billentyűzet;
- keresés;
- visszalépés;
- fókuszmegőrzés.

**Elfogadás:** nincs szükség hagyományos állandó oldalsávra.

### 4. Projects vertikális szelet

- projektmagok;
- idővonal;
- függőségek;
- feladatok;
- review;
- outcome.

**Elfogadás:** teljes `PREVIEW` út végigjárható.

### 5. Conversation + Command

- írás;
- diktálás;
- beszélgetés;
- forrás;
- bizonyosság;
- adatút;
- hatás;
- jogosultság;
- review/approval/outcome.

**Elfogadás:** a válasz nem mosódik össze a végrehajtással.

### 6. Automation és Operation Contract

- trigger;
- feltételek;
- döntés;
- policy;
- dry run;
- approval;
- execution;
- outcome;
- napló.

**Elfogadás:** nincs közvetlen végrehajtás a témából.

### 7. Memory és Signal

- memória;
- forrás;
- bizonyosság;
- visszavonás;
- kapcsolatok;
- integrációk;
- értesítések;
- aktivitás.

**Elfogadás:** minden kapcsolat magyarázható és hozzáférhető.

### 8. Teljes funkcióparitás

- AI-szolgáltatók;
- ügynökök;
- képességek;
- rendszerkörnyezet;
- tárhely;
- biztonság;
- tulajdonos;
- személyre szabás;
- kontextusfunkciók.

**Elfogadás:** kitöltött és ellenőrzött funkcióparitási mátrix.

### 9. Saját Widget-kép

- kompakt energiahurok;
- `idle`;
- `working`;
- `speaking`;
- átlátszó háttér;
- reduced motion;
- high contrast.

**Elfogadás:** kis méretben egyértelmű Energy System identitás.

### 10. Három desktop platform

- macOS;
- Windows;
- Linux;
- ablakméretek;
- DPI;
- több monitor;
- GPU fallback;
- hang;
- Widget;
- Platform Adapter.

**Elfogadás:** a fő vertikális utak mindhárom rendszeren működnek.

### 11. Vizuális regresszió és személyes elfogadás

- hat eredeti referencia összevetése;
- három desktop méret;
- három operációs rendszer;
- HU/EN;
- reduced motion;
- high contrast;
- 200%-os szöveg;
- empty/offline/error/blocked állapot;
- személyes használati próba.

**Elfogadás:** csak személyes teszt után rögzíthető a `personally_accepted`
állapot.

## 27. Elkészítendő témaanyagok

- `README.md`;
- `ENERGY_SYSTEM_THEME_SPEC.md`;
- `FUNCTION_PARITY_MATRIX.md`;
- `ENERGY_STATE_AND_MOTION_SPEC.md`;
- `CONVERSATION_OPERATION_CONTRACT.md`;
- `ACCESSIBILITY_VISUAL_MATRIX.md`;
- `CORE_UI_STATE_CONTRACT.md`;
- `DESKTOP_PLATFORM_MATRIX.md`;
- `ENERGY_WIDGET_SPEC.md`;
- `ASSET_AND_LICENSE_MANIFEST.md`;
- `energy-system.tokens.json`;
- `theme-manifest.json`;
- `prototype/`;
- Widget-assetek;
- vizuális baseline-ok.

## 28. Definition of Done

Az Energy System akkor lehet `visual_world_implemented`, ha:

1. nem egyszerű paneles Dashboard skin;
2. az Energy Core és az öt tartomány saját térélményt alkot;
3. az energia csak kanonikus állapotot jelenít meg;
4. minden funkció közvetlen navigációból és keresésből is elérhető;
5. a Projects, Automation, Conversation és Memory vertikális utak működnek;
6. a válasz, javaslat, approval, execution és outcome nem mosódik össze;
7. minden adat forrása és frissessége látható;
8. macOS, Windows és Linux alatt működik;
9. több desktop ablakméretre elfogadott;
10. teljes billentyűzetes és képernyőolvasós működése van;
11. reduced motion, high contrast és 200%-os szöveg támogatott;
12. saját energiahurok Widget-képpel rendelkezik;
13. a Widget és a Dashboard együtt elfogadott;
14. vizuális regresszió működik;
15. Gábor személyesen kipróbálta és elfogadta.
