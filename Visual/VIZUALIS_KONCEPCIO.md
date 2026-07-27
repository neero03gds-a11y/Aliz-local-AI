# ALL-is-One – vizuális koncepció

## A dokumentum célja

Ez a dokumentum összegyűjti az ALL-is-One vizuális identitásával és a tervezett Dashboarddal kapcsolatos első ötleteket. A cél egy egységes, felismerhető és funkcionális vizuális nyelv kialakítása, amelyből a rendszer állapota egyetlen pillantással megérthető.

## Fejlesztési és elérési alapelv

Ez a vizuális fejlesztési szál helyben dolgozik, és nem végez Git-, GitHub-, publikálási vagy szinkronizálási műveletet. A verziókezelést és a GitHub-szinkronizálást a külön fejlesztési szál végzi.

Az első Dashboard helyi asztali alkalmazásként, widgetként, menüsáv- vagy tálcafelületként működik. A Core-ral helyi folyamatkapcsolaton vagy kizárólag loopbackre korlátozott csatornán kommunikál.

Hosszabb távon az ALL-is-One hitelesített távoli eszközről, webes klienssel és VPN-en keresztül is kezelhető lehet. Ez nem a helyi Web UI egyszerű publikálása: külön Remote Gatewayt, eszközazonosítást, titkosított kapcsolatot, munkamenetvédelmet, távoli Policyt, jóváhagyási határt, auditot és visszavonást igényel. A távoli kliens sem dönthet és nem hajthat végre közvetlenül; minden kérés a Core ellenőrzött útján halad.

## Márka és alapszínek

Az ALL-is-One név három színe egyúttal három funkcionális jelentést is képvisel:

- **ALL – kéklő/cian:** megfigyelés, adatok, érzékelés és kapcsolatok.
- **is – aranyló:** intelligencia, gondolkodás, döntés és aktív folyamatok.
- **One – zöldellő:** sikeres végrehajtás, stabilitás és egészséges rendszerállapot.

Kiegészítő színek:

- mély fekete és tengerészkék a háttérhez;
- fehér és halványkék az elsődleges szövegekhez;
- vörös kizárólag hibához vagy sürgős figyelmeztetéshez.

Az összhatás futurisztikus, kozmikus és technológiai, de nyugodt, elegáns és megbízható. A felület ne váljon játékos HUD-dá vagy túlzsúfolt sci-fi vezérlőpulttá.

## Központi vizuális mag

A Dashboard központi eleme a hálózati kapcsolatokkal átszőtt digitális Föld. Körülötte fut az aranyszínű intelligenciagyűrű. Ez nem pusztán díszítés: az ALL-is-One aktuális működési állapotának fő vizuális jelzője.

## Ikonból kibomló vizuális átvezetés

Az alkalmazásikon, az `ALL is One` szójel, az asztali állapotwidget és a teljes Dashboard ugyanannak a vizuális rendszernek a különböző méretű állapotai legyenek. A megnyitás ne egyszerű ablakváltásnak, hanem az ALL-is-One életre kelésének hasson.

A végleges kompakt widget méreteit, részletességi szabályait és az
ikon–wordmark–Föld-widget–Dashboard átmenet elfogadási feltételeit a
`WIDGET_AND_LAUNCH_TRANSITION_SPEC.md` rögzíti.

### Nyitási animáció

1. A felhasználó rákattint az ALL-is-One ikonra.
2. Az ikon kerete finoman felragyog, ezzel azonnali visszajelzést ad a kattintásról.
3. Az ikonból vagy közvetlenül mellette megjelenik az `ALL is One` szójel:
   - `ALL` kéklő/cian;
   - `is` aranyló;
   - `One` zöldellő.
4. A szójel betűi rövid, egymásba folyó fényátmenettel rajzolódnak ki. A mozgás iránya kékből aranyon át zöldbe vezessen.
5. A zöld `One` szó `O` betűje vizuális kapuvá alakul:
   - az `O` belső tere mélyülni kezd;
   - megjelennek benne a Föld első hálózati fénypontjai;
   - az aranygyűrű egy vékony fényívként körbefut az `O` körül;
   - a digitális Föld és a gyűrű térben kiemelkedik a betűből.
6. A szójel többi része finoman elhalványul vagy a widget alatti kompakt névvé rendeződik.
7. A Föld–gyűrű egység felveszi az aktuális rendszerállapotának megfelelő mozgást.
8. Innen a felület két irányban folytatható:
   - kompakt asztali állapotwidgetként a képernyő szélén marad;
   - tovább tágul a teljes Dashboard központi vizuális magjává.

### Ajánlott időzítés

- kattintási fényreakció: 100–150 ms;
- szójel kibomlása: 350–500 ms;
- az `O` kapuvá alakulása: 250–400 ms;
- Föld és gyűrű kiemelkedése: 500–700 ms;
- widget vagy Dashboard végső elrendeződése: 300–450 ms;
- teljes átvezetés: megközelítőleg 1,4–2 másodperc.

Az animáció megszakítható legyen. Ismételt használatkor választható gyorsított változat is készüljön. A csökkentett mozgást kérő macOS-beállítás esetén az átalakulást rövid áttűnés és méretváltás helyettesítse.

### Visszazárási animáció

A teljes Dashboard bezárásakor vagy widgetté kicsinyítésekor az animáció visszafelé játszható:

1. a Dashboard panelei visszahúzódnak;
2. a központi Föld kompakt widgetméretre csökken;
3. szükség esetén a Föld visszasimul az `O` betűbe;
4. a szójel röviden megjelenik;
5. a teljes vizuális rendszer visszatér az ikon vagy menüsávjel állapotába.

### Állapotjelzés a kompakt Föld-widgeten

A leválasztott Föld–gyűrű widget a Dashboard bezárása után is folyamatosan mutassa az ALL-is-One állapotát:

- **Készenlét:** a Föld és a gyűrű áll; lassú, nyugodt fénypulzálás jelzi az elérhetőséget.
- **Működés:** a Föld lassan forog, az aranygyűrű eltérő sebességgel kering, a hálózati pontok pulzálnak.
- **Beszéd:** az aranygyűrű a tényleges hangjelből vezérelt, térbeli szinuszhullámként mozog.
- **Jóváhagyásra vár:** rövid, ismétlődő arany fényimpulzus és kis jelzőpont jelenik meg.
- **Korlátozott vagy szüneteltetett:** a mozgás megáll, a fényerő visszafogottabbá válik.
- **Hiba:** visszafogott vörös jelzés jelenik meg, de a teljes vizuális mag ne villogjon agresszíven.

### Rámutatásos gyorsmenü

Amikor a felhasználó az egérmutatót a kompakt Föld-widget fölé viszi, a widget körül vagy mellette három fő, jól elkülönülő választás jelenjen meg:

1. **Dashboard**
   - megnyitja vagy előtérbe hozza a teljes Dashboardot;
   - a Föld-widget vizuálisan a Dashboard központi magjává tágul.

2. **Tálcára / menüsávba**
   - a widgetet kompakt rendszerállapot-jellé csukja össze;
   - macOS alatt elsődlegesen a menüsávban vagy kisméretű lebegő állapotjelként jelenhet meg;
   - innen egy kattintással újra megnyitható a Föld-widget vagy a Dashboard.

3. **Energia**
   - külön biztonságos almenüt nyit;
   - az almenü elemei:
     - **Leállítás:** az ALL-is-One szabályos leállítása;
     - **Szünet:** az aktív feladatok és műveletek szüneteltetése;
     - **Alvó mód:** minimális aktivitás és visszafogott állapotfigyelés;
     - **Újraindítás:** az ALL-is-One szabályos újraindítása.

Az energiafunkciók az ALL-is-One saját állapotára vonatkozzanak. A teljes Mac leállítása, altatása vagy újraindítása csak külön, egyértelműen megnevezett és erősen jóváhagyott rendszerfunkció lehet.

### Biztonsági viselkedés

- A Leállítás és Újraindítás kérjen megerősítést, ha aktív feladat vagy nem mentett állapot van.
- A megerősítés mutassa meg, mely Agentek, feladatok vagy műveletek érintettek.
- A Szünet legyen azonnal visszafordítható.
- Az Alvó mód pontosan jelezze, milyen monitorok maradnak aktívak.
- A menü ne tűnjön el addig, amíg a felhasználó egy almenüt használ.
- Érintőpadon, billentyűzettel és kisegítő technológiával is teljesen használható legyen; a rámutatás ne legyen az egyetlen elérési mód.

### Vizuális folytonosság

Az átvezetés során ugyanazok az elemek maradjanak felismerhetők:

- az ikon kerete a Dashboard paneljeinek kontúrjává válhat;
- a kék hálózati vonalak a Dashboard adatkapcsolataiba futhatnak tovább;
- az aranygyűrű az aktív intelligencia és beszéd jelzője marad;
- a zöld `O` az egészséges működésből nyíló kapuként kapcsolja össze a márkanevet és a rendszermagot;
- a Föld a Dashboard közepén és az asztali widgetben ugyanazt az állapotot mutassa.

### Készenlét

- A Föld és az aranygyűrű áll.
- Nagyon finom fénylélegzés jelzi, hogy a rendszer elérhető.
- A mozdulatlanság tudatosan nyugalmat és stabilitást közvetít.

### Működés vagy gondolkodás

- A Föld lassan forog.
- Az aranygyűrű eltérő sebességgel, lehetőleg ellenkező irányban kering.
- A földgömb hálózati pontjai és kapcsolatai finoman pulzálnak.
- Az aktív feldolgozás arany fénykiemelést kap.

### Beszéd

- A Föld folytatja lassú forgását.
- Az aranygyűrű térbeli, körkörös audio-vizualizátorrá alakul.
- A gyűrű szinuszhullámként deformálódik, miközben megőrzi a Föld körüli pályáját és perspektíváját.
- A hullám amplitúdója, vastagsága és fényereje követi a tényleges hang energiáját.
- Halk hangnál alacsony, lágy hullám jelenik meg.
- Normál beszédnél folyamatos, természetes szinuszos mozgás látható.
- Hangsúlynál nagyobb amplitúdó és erősebb arany felvillanás jelenik meg.
- Szünetben a hullám fokozatosan visszasimul szabályos gyűrűvé.

A beszédhang később a macOS rendelkezésre álló hangjai közül választható ki. A vizualizáció lehetőség szerint ne előre elkészített animációt játsszon le, hanem a tényleges hangjel amplitúdójára reagáljon.

## Dashboard szerkezete

### Felső állapotsáv

- ALL-is-One Dashboard megnevezés;
- helyi idő;
- Online/offline állapot;
- értesítések;
- gyors felhasználói vagy rendszervezérlő menü.

### Bal oldali navigáció

- Áttekintés;
- Beszélgetés;
- Aktivitás;
- Integrációk;
- Engedélyek;
- Beállítások.

A navigáció felső részén jelenjen meg az `ALL is One` szójel a kék–arany–zöld színkiosztással.

### Központi terület

- animált digitális Föld;
- arany intelligenciagyűrű;
- aktuális rendszerállapot;
- Készenlét, Működés és Beszéd állapotjelzés;
- szükség esetén az aktuális feladat vagy folyamat rövid megnevezése.

### Beszélgetési felület

- felhasználói és ALL-is-One üzenetbuborékok;
- jól látható szöveges beviteli mező;
- mikrofonkapcsoló;
- küldés gomb;
- opcionális beszédfelismerési állapot;
- folyamatban lévő gondolkodás vagy végrehajtás visszajelzése;
- hivatkozások az üzenethez kapcsolódó döntésekre és műveletekre.

### A gép állapota

- CPU terhelés és órajel;
- memóriahasználat;
- tárhely és szabad kapacitás;
- hálózati forgalom;
- hőmérséklet, ha megbízható adatforrásból elérhető;
- szolgáltatások és rendszerfolyamatok állapota;
- rövid, emberi nyelvű összegzés, például: „Minden rendszer rendben”.

### Élő aktivitás

Időrendi nézet arról, hogy az ALL-is-One:

- mit érzékelt;
- milyen döntést hozott;
- mit hajtott végre;
- milyen eredményt kapott;
- hol vár emberi jóváhagyásra.

Az események színei:

- kék: érzékelés vagy adat;
- arany: gondolkodás vagy döntés;
- zöld: sikeres végrehajtás;
- vörös: hiba vagy sürgős beavatkozás.

### Autonómia és jóváhagyások

- az aktuális autonómiaszint egyértelmű jelzése;
- biztonsági mód;
- jóváhagyásra váró műveletek száma;
- gyors megtekintés, engedélyezés vagy elutasítás;
- érthető magyarázat arról, hogy a rendszer miért kér engedélyt.

### Integrációk

- macOS;
- hang és beszéd;
- hálózat;
- később további alkalmazások és szolgáltatások.

Minden integráció mellett jelenjen meg az elérhetőség, az aktivitás és az esetleges figyelmeztetés.

## Core-központú döntési és végrehajtási modell

A vizuális felület sem döntési, sem közvetlen végrehajtási jogosultságot nem kap. Minden felhasználói kérés, gombnyomás, Agent-javaslat és automatizálási esemény a Core ellenőrzött útján haladjon át.

```text
Felhasználó vagy UI
        ↓
szándék / kérés
        ↓
Core-értékelés és Policy
        ↓
szükség esetén tulajdonosi jóváhagyás
        ↓
egyszeri, szűk ApprovedAction
        ↓
Integration vagy platform-végrehajtó
        ↓
eredmény vissza a Core-ba
        ↓
hiteles állapotfrissítés a felületen
```

A Core:

- értelmezi és ellenőrzi a kérést;
- figyelembe veszi az identitást, munkamenetet, Policyt és kockázatot;
- döntést vagy műveleti javaslatot készít;
- szükség esetén emberi jóváhagyást kér;
- szűk, egyszer használható végrehajtási engedélyt ad;
- ellenőrzi és rögzíti az eredményt.

A tényleges technikai műveletet a kijelölt Integration vagy platform-végrehajtó végzi. Ez nem csökkenti a Core irányító szerepét: biztosítja, hogy a Core ne váljon közvetlen, korlátlan operációsrendszer-vezérlővé.

A nyers vizuális prototípusban ugyanez a szerződés maradjon meg, de a valódi végrehajtó helyén biztonságos szimulátor működjön. Később a szimulátor cserélhető valódi adapterre a UI átírása nélkül.

## Tulajdonos, bejelentkezés és munkamenet

### Első beállítás

Az első indításkor az ALL-is-One külön, rövid tulajdonosi beállítási folyamatot jelenítsen meg:

1. ismertesse, hogy az ALL-is-One személyes, helyi rendszer;
2. mutassa meg az aktuális helyi OS-fiók hitelesített rendszerkontextusát;
3. kérjen explicit megerősítést a tulajdonosi kapcsolat létrehozására;
4. hozza létre az ALL-is-One saját tulajdonosi rekordját;
5. kösse azt az aktuális helyi OS-principalhoz biztonságos, átlátszatlan azonosítóval;
6. mutassa be a jogosultságok, jóváhagyások és helyreállítás alapelveit.

Az alapértelmezett tulajdonos az a helyi OS-rendszergazda legyen, aki az első beállítás során explicit módon létrehozza és jóváhagyja ezt a kötést. Ne kapjon minden rendszergazdai OS-fiók automatikusan ALL-is-One tulajdonosi jogosultságot.

### Bejelentkezési élmény

Normál használatkor ne legyen szükség külön ALL-is-One-jelszó rendszeres begépelésére. A Dashboard a helyi OS-munkamenetből származó hitelesítési kontextust használja, és világosan jelezze:

- ki az aktív ALL-is-One tulajdonos;
- egyezik-e az aktuális OS-principal a tulajdonossal;
- milyen biztosítéki szinttel hitelesített a munkamenet;
- aktív, korlátozott, zárolt vagy ismeretlen-e a munkamenet;
- mikor szükséges erősebb, platformszintű megerősítés.

Nagyobb kockázatú műveletnél külön megerősítés szükséges. A felület később használhat Touch ID-t, Windows Hellót vagy más platform-hitelesítést, de biometrikus adatot az ALL-is-One ne tároljon.

### Szerepkörök

A személyre szabási és biztonsági felület készüljön fel több szerepkörre:

- **Tulajdonos:** teljes ALL-is-One konfigurációs és jóváhagyási felelősség;
- **Rendszergazdai felhasználó:** a tulajdonos által delegált, meghatározott adminisztrációs jogok;
- **Jogosult felhasználó:** engedélyezett képességek használata;
- **Korlátozott felhasználó:** szűkített képességek és erősebb jóváhagyási követelmények;
- **Nem ellenőrzött felhasználó:** nincs érzékeny hozzáférés vagy végrehajtási jog.

Az OS-rendszergazdai státusz fontos biztonsági jel, de az ALL-is-One szerepkörét mindig a saját, Core által ellenőrzött identitás- és jogosultsági modell határozza meg.

## Kényelmes Beállítások központ

A Beállítások ne technikai konfigurációs fájlok gyűjteménye legyen, hanem kereshető, közérthető és biztonságos személyre szabási központ.

### Fő kategóriák

#### Megjelenés

- világosabb, sötétebb és egyéni téma;
- kék–arany–zöld márkaszínek intenzitása;
- üveg, fény és kontraszt beállítása;
- betűméret és felületi sűrűség;
- központi vizuális mag kiválasztása;
- csökkentett mozgás;
- animációk sebessége és intenzitása.

#### Dashboard és widgetek

- panelek hozzáadása, eltávolítása és cseréje;
- elrendezés szerkesztése;
- widgetméretek;
- képernyőszél és kijelző kiválasztása;
- mindig látható vagy automatikusan elrejtődő mód;
- mentett elrendezési profilok;
- alapelrendezés visszaállítása;
- beállítások importálása és exportálása.

#### Hang és beszéd

- macOS- vagy más platformhang kiválasztása;
- beszédtempó, hangmagasság és hangerő;
- mikrofon és kimeneti eszköz;
- hangból vezérelt aranygyűrű érzékenysége;
- beszéd alatti és néma állapot vizuális reakciója;
- ébresztőszó vagy beszédaktiválás, ha később engedélyezett.

#### AI-providerek

- helyi és távoli providerek;
- aktív provider és modell;
- feladattípusonkénti modellválasztás;
- távoli adatküldési szabályok;
- költség- és használati limitek;
- kapcsolat tesztelése;
- kulcsbeállítás biztonságos platformtárolón keresztül.

#### Agentek és képességek

- engedélyezett Agentek;
- Agentenkénti képesség- és Skill-határok;
- párhuzamos feladatok korlátja;
- jóváhagyási szintek;
- alapértelmezett Agent-viselkedés;
- képességek és integrációk részletes állapota.

#### Programok és integrációk

- észlelt alkalmazások;
- ténylegesen kezelhető programok;
- Integration állapot;
- alkalmazásonként engedélyezett műveletek;
- szükséges OS-jogosultságok;
- kapcsolat megszüntetése vagy újraengedélyezése.

#### Biztonság és adatvédelem

- tulajdonosi és felhasználói szerepkörök;
- munkamenet állapota;
- jóváhagyási szabályok;
- autonómiaszint;
- helyi és távoli adatkezelés;
- naplózás és megőrzés;
- titkosított tároló és integritás állapota;
- vészleállítás és Protected Mode.

#### Értesítések

- eseménytípusonkénti értesítések;
- hang, jelvény, rendszerértesítés és widgetjelzés;
- jóváhagyásra váró műveletek prioritása;
- csendes időszakok;
- Agent- és feladateredmények.

#### Rendszer és diagnosztika

- ALL-is-One verzió és állapot;
- platformadapter;
- szolgáltatások és monitorok;
- teljesítmény;
- diagnosztikai nézet;
- integritás-ellenőrzés;
- biztonságos újraindítás és leállítás.

### Beállítási UX

- keresőmező természetes nyelvű találatokkal;
- minden opciónál rövid emberi magyarázat;
- kockázatos változtatásnál következmény-előnézet;
- azonnali vizuális előnézet megjelenési beállításoknál;
- visszavonás és alapérték visszaállítása;
- módosítások forrásának és idejének megjelenítése;
- tulajdonosi vagy erősebb hitelesítést igénylő opciók egyértelmű jelzése;
- technikai részletek külön, összecsukható fejlesztői nézetben.

## Képességek és kapcsolatok

A Dashboard külön, jól látható területet kapjon az ALL-is-One képességeinek, kezelhető alkalmazásainak, Agentjeinek és AI-providereinek áttekintésére. Ez ne egyszerű technikai lista legyen, hanem a rendszer valós lehetőségeinek és határainak közérthető térképe.

A központi Föld köré szervezett orbitális Self Model és a hozzá tartozó
Self Model, Focus és Workbench munkamód részletes tervezési iránya:

`CENTRAL_ORBIT_DASHBOARD_CONCEPT.md`

### Egységes állapotjelölések

Minden képességnél, programnál, Agentnél és providernél ugyanazokat az állapotokat kell használni:

- **Észlelt:** a rendszer felismerte, de nem feltétlenül használhatja.
- **Elérhető:** a szükséges helyi komponens vagy szolgáltatás rendelkezésre áll.
- **Engedélyezett:** a felhasználó és a Policy lehetővé tette a használatot.
- **Aktív:** jelenleg használatban van.
- **Jóváhagyásra vár:** konkrét művelethez emberi engedély szükséges.
- **Korlátozott:** a munkamenet, jogosultság vagy biztonsági szabály korlátozza.
- **Nem elérhető:** hiányzó program, szolgáltatás vagy kapcsolat.
- **Hiba:** a képesség elérhető lenne, de jelenleg nem működik megfelelően.

Az állapotokat szín, ikon és szöveg együtt jelezze. A pusztán felismert alkalmazás soha ne tűnjön automatikusan kezelhetőnek.

### Képességtérkép

A projekt jelenlegi képességfájának fő területei:

- Platform és rendszerfelismerés;
- Engine és futtatási életciklus;
- Core, döntési határok és rendszerállapot;
- Security, identitás, jogosultság és integritás;
- Interaction, CLI, helyi Web UI, később asztali és hangfelület;
- AI providerek;
- Skillek;
- Context;
- Memory;
- Policy;
- Tasks;
- Automation;
- Integrations;
- Communication;
- Trust;
- Distributed Capability;
- Recovery;
- Orchestration;
- Extension.

A felületen egyértelműen különüljön el:

- **Megvalósított:** működő, tesztelt alap;
- **Aktív fejlesztés:** jelenleg készül;
- **Tervezett:** előkészített, de még nem aktív;
- **Vízió:** hosszú távú irány, nem jelenlegi ígéret.

Egy képesség kártyáján látszódjon:

- neve és rövid, emberi leírása;
- állapota és verziója;
- forrása vagy adaptere;
- szükséges engedélyei;
- kockázati szintje;
- utolsó sikeres ellenőrzés;
- kapcsolódó Skill, Agent, provider vagy program;
- elérhető műveletek.

### Kezelhető felületek és programok

A rendszer már képes read-only módon felismerni a telepített macOS-alkalmazásokat és több fejlesztői eszközt. A jelenlegi projektellenőrzés többek között a következőket igazolta:

- Finder;
- Visual Studio Code;
- Git;
- ripgrep;
- Docker;
- Python;
- Shortcuts;
- Ollama.

A programkatalógusban minden alkalmazásnál külön jelezni kell:

- telepítve van-e;
- csak felismerhető vagy ténylegesen kezelhető is;
- milyen Integration és Skill biztosítja a használatát;
- milyen macOS-jogosultság szükséges;
- milyen műveletek engedélyezettek;
- az adott művelet kér-e külön jóváhagyást;
- mikor használta utoljára az ALL-is-One.

Az aktuális rendszerben a Finderben történő megmutatás és a VS Code-ban történő projektmegnyitás már szűk, ellenőrzött, jóváhagyott műveleti láncon működhet. A többi felismert alkalmazás nem jelenhet meg automatikusan vezérelhetőként.

### Agentek és feladatvégrehajtók

Az Agentek önálló, áttekinthető felületet kapjanak. Minden Agentnél látszódjon:

- név és szerep;
- aktuális feladat;
- állapot: várakozik, dolgozik, jóváhagyásra vár, kész vagy hibás;
- használt képességek és Skillek;
- használt AI-provider és modell;
- hozzáférési és végrehajtási határ;
- kezdési idő és futási idő;
- legutóbbi esemény;
- eredmény vagy létrehozott artefaktum;
- megszakítási, szüneteltetési és részletezési lehetőség.

A jelenlegi Agent- és Agent Manager-alap mellett a több Agent, Skill, feladat és később több ALL-is-One példány koordinációja hosszú távú Orchestration-képesség. A felület ezt jövőbeli lehetőségként, ne kész funkcióként mutassa.

Lehetséges megjelenítési módok:

- Agent-kártyák;
- hierarchikus Agent-fa;
- feladatfolyam;
- élő eseményidővonal;
- kompakt Agent-widget az asztal szélén.

### AI-providerek és modellek

A Dashboard külön Provider Center felületet kapjon. A jelenleg dokumentált providerek:

- **Ollama:** helyi, loopback kapcsolaton elérhető provider; a modellek helyben futnak.
- **OpenAI:** távoli provider; explicit hozzájárulással és biztonságos kulcstárolással használható.

Minden provider kártyáján látszódjon:

- helyi vagy távoli működés;
- kapcsolat állapota;
- kiválasztott modell;
- elérhető modellek;
- válaszidő és legutóbbi használat;
- elküldendő adat rövid összefoglalása;
- távoli adatküldés jóváhagyási állapota;
- költség- vagy használati információ, ha elérhető;
- adatmegőrzési és adatvédelmi jelzés;
- a provider aktuális szerepe.

Alapelvként mindig látható legyen, hogy az AI-provider szolgáltató, nem az ALL-is-One identitása, igazságforrása vagy automatikus döntéshozója. A modell válasza adat; önmagában nem válik műveletté.

A chat fejlécében kompakt formában jelenjen meg az aktív provider és modell, például:

`Helyi · Ollama · gemma3:4b`

vagy

`Távoli · OpenAI · kiválasztott modell · adatküldés jóváhagyva`

### Skills és Integrations különválasztása

A felület vizuálisan is különítse el a fogalmakat:

- **Skill:** a felhasználói célt képességgé fordítja.
- **Integration:** egy programhoz vagy szolgáltatáshoz biztosít szűk technikai kapcsolatot.
- **Platform adapter:** rendszeradatot és eseményt közvetít.
- **AI-provider:** nyelvi vagy modellképességet szolgáltat.
- **Agent:** feladatot koordinál a megengedett képességek segítségével.
- **Core:** ellenőrzi a döntési, biztonsági és jóváhagyási határokat.

Egy kapcsolati nézet mutathassa meg például:

`Felhasználói kérés → Agent → Skill → Core-jóváhagyás → Integration → Program → Eredmény`

### Gyors állapotösszegzés

A Dashboard főképernyőjén kompakt összegző sáv jelezze:

- elérhető képességek száma;
- aktív Agentek száma;
- csatlakoztatott programok;
- aktív AI-provider és modell;
- jóváhagyásra váró műveletek;
- korlátozott vagy hibás kapcsolatok.

Ezek mind külön widgetként is leválaszthatók legyenek.

## Vizuális megvalósítási elvek

- Sötét, áttetsző üvegpanelek és visszafogott fémes kontúrok.
- Erős vizuális hierarchia és bőséges térköz.
- A ragyogás mindig funkciót jelezzen; ne legyen öncélú.
- A központi Föld legyen a fő fókusz, a panelek pedig támogassák, ne versenyezzenek vele.
- A fontos állapotok szín mellett szöveggel és ikonnal is legyenek megkülönböztethetők.
- A felület legyen használható kisebb képernyőn és teljes méretű asztali kijelzőn is.
- Az animációk tartsák tiszteletben a csökkentett mozgásra vonatkozó rendszerbeállítást.

A központi Földből levezetett teljes Dashboard-színrendszer, fényhierarchia,
komponensanyagok és az `ALL is One` wordmark részletes specifikációja:
`EARTH_THEME_DESIGN_SYSTEM.md`.

## Személyre szabható, moduláris munkatér

A Dashboard minden fontos eleme önálló modul vagy widget legyen. A felhasználó ne egy rögzített elrendezést kapjon, hanem saját munkaterületet alakíthasson ki.

### Személyre szabási lehetőségek

- panelek megjelenítése és elrejtése;
- panelek szabad áthelyezése;
- átméretezés több előre meghatározott és egyéni méretre;
- panelek lecserélése más funkciójú modulokra;
- sorrend és csoportosítás módosítása;
- kompakt, normál és részletes megjelenítési mód;
- személyre szabható színek, fényerő és animáció-intenzitás;
- választható mérőszámok és adatforrások;
- saját gyorsműveletek és parancsok;
- több menthető elrendezési profil, például Munka, Megfigyelés, Beszélgetés és Minimalista.

### Leválasztható macOS-widgetek

Bármely alkalmas Dashboard-modul leválasztható legyen, és önálló miniablakként vagy widgetként az asztal szélén maradhasson.

Lehetséges önálló widgetek:

- az ALL-is-One központi földgömbje és állapotjelzője;
- kompakt chat és mikrofon;
- CPU, memória, tárhely és hálózat monitor;
- élő aktivitási napló;
- jóváhagyásra váró műveletek;
- integrációk állapota;
- gyors parancsmező.

A widgetek lehetséges viselkedése:

- illeszkedés a képernyő bal vagy jobb széléhez;
- mindig látható vagy automatikusan elrejtődő mód;
- rögzítés egy adott kijelzőhöz és asztalhoz;
- állítható áttetszőség;
- kattintáson kívül opcionálisan inaktív, hogy ne zavarja a munkát;
- kattintással visszanyitható teljes Dashboard;
- azonos állapot és adatok a teljes Dashboarddal;
- újraindítás után az elrendezés és a pozíció visszaállítása.

### Cserélhető vizuális identitás

A központi földgömb legyen az alapértelmezett ALL-is-One megjelenés, de hosszabb távon maga a központi vizuális mag is cserélhető legyen. Lehetséges alternatívák:

- minimalista fénygömb;
- hullámforma;
- hálózati csomópont;
- csak szöveges vagy akadálymentes állapotnézet;
- egyedi, felhasználó által választott vizuális téma.

### Naprendszer-alapú Theme Engine

A későbbi témarendszer a Naprendszer bolygóinak adottságait önálló vizuális
világokká alakítja. A témák nem puszta színcserék: saját atmoszférát,
mozgásprofilt, gyűrű- és pályarendszert, felületi sűrűséget, hangreakciót és
akadálymentes változatot kapnak.

A Föld marad az alapértelmezett ALL-is-One identitás. A teljes spektrumú egyéni
színválasztás és a részletes témaszerződés külön dokumentumban található:
`PLANETARY_THEME_ENGINE.md`.

A cserélhetőség mellett az állapotok jelentése maradjon következetes: kék az érzékelés, arany a gondolkodás és zöld a sikeres, egészséges működés.

## Jelenlegi vizuális anyagok

- `ALL-is-One-icon-v2.png` – az átdolgozott ikon a kék `ALL`, arany `is` és zöld `One` felirattal.
- `ALL-is-One-dashboard-concept-v1.png` – az első teljes Dashboard-látványterv.

## Következő tervezési lépések

1. A Dashboard információs hierarchiájának véglegesítése.
2. A központi földgömb három animációs állapotának részletes specifikálása.
3. A chatfelület interakcióinak és állapotainak kidolgozása.
4. A gépállapot-monitorok valós adatforrásainak meghatározása.
5. Az aktivitás, engedélyek és autonómiaszint képernyőinek megtervezése.
6. A moduláris rács, átméretezés és widget-leválasztás működésének megtervezése.
7. A menthető személyes elrendezések és profilok meghatározása.
8. Reszponzív és akadálymentes viselkedés meghatározása.
9. A vizuális terv átadása a fejlesztési szálnak.
