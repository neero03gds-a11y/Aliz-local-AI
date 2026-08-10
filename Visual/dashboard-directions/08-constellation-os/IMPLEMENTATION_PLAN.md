# 08 — Constellation OS — részletes megvalósítási terv

**Jóváhagyott tervezési alap:** `concept.png`
**Jelenlegi állapot:** `concept`
**Célállapot:** önálló `visual_world_prototype`, majd a személyes elfogadási
kapuk teljesítése után `visual_world_implemented`
**Platformhatár:** teljes értékű macOS, Windows és Linux desktop Visual World.
Nem készül mobil- vagy tablet-Dashboard. A későbbi, témáktól független iOS
alkalmazás egységes VPN-es távoli vezérlő- és kommunikációs kliens lesz. Egyszer
használható QR-kóddal párosítható, majd eszközhöz kötött kulccsal kapcsolódik;
szükség esetén a desktop gép távoli mikrofon- és hangszóró-végpontja lehet.

## 1. A referencia vizuális lényege

A koncepció két összekapcsolt térből áll:

- a bal oldali konstellációs tér a rendszerterületek navigációja;
- a jobb oldali kibontott geometria az aktuális munkafelület;
- a kiválasztott tartomány aranyra vált, miközben a többi konstelláció halvány,
  de látható marad;
- a csomópontok objektumokat, állapotokat vagy funkciókat jelölnek;
- az élek kapcsolatokat, adatáramot, függőséget vagy hierarchiát mutatnak;
- a hosszú fénycsíkok mozgási irányt és aktivitást érzékeltetnek;
- a felület monokróm, vékony vonalas és erősen visszafogott; a fény nem
  dekoráció, hanem állapotjel;
- a `MAP / ORBIT / FOCUS` módok különböző információs mélységet adnak;
- a jobb alsó parancssáv a billentyűzetes és beszélgetéses vezérlés kezdete.

### Megőrzendő vizuális elemek

- mélyfekete, zajmentes háttér;
- hideg fehér–cián szerkezeti vonalak;
- arany kijelölés;
- aszimmetrikus, tágas kompozíció;
- műszaki, monospace tipográfia;
- geometriai csillagképek egyedi sziluettje;
- finom és ritka fényudvar;
- a kiválasztott geometria folytonossága a navigáció és a munkafelület között.

### Kerülendő megoldások

- hagyományos kártyarács;
- állandó, általános bal oldalsáv;
- kész Dashboard-panelek egyszerű ráhelyezése;
- túl sok neonfény és részecske;
- olvashatatlan, kizárólag dekoratív csomópontok;
- szabad 3D kamera, amelyben a felhasználó elveszítheti a tájékozódást;
- minden adat csillagképpé alakítása világos szemantika nélkül.

## 2. Termékmetafora

A Constellation OS nem űr-témájú Dashboard, hanem kapcsolati operációs tér.

> Minden rendszerterület önálló konstelláció. A csomópontok funkciókat vagy
> valós objektumokat, az élek pedig tényleges kapcsolatokat jelentenek.

### Első rendszerterület-készlet

1. Projektek
2. Memória és tudás
3. Automatizálás
4. Kapcsolatok
5. Rendszer és környezet
6. AI-szolgáltatók
7. Képességek és eszközök
8. Biztonság és jóváhagyások
9. Értesítések és aktivitás
10. Beállítások és személyre szabás

A központi ALL-is-One jelenlét nem külön alkalmazás. Állandó, finoman pulzáló
navigációs csomópont, amelyből a beszélgetés és a parancsbevitel kibomlik.

## 3. Információs és interakciós módok

### MAP — áttekintés

- Az összes rendszerkonstelláció látható.
- A konstellációk helye stabil és megjegyezhető.
- A csillagképek kis állapotjeleket hordoznak.
- Hover vagy billentyűfókusz kiemeli a tartományt és megmutatja a nevét.
- Kijelöléskor a kapcsolódó éleken rövid fényfutás jelenik meg.
- A mód nem nyit meg részletes adatot.

### ORBIT — kiválasztott tartomány

- A kiválasztott konstelláció előrébb kerül.
- Megjelennek a közvetlenül kapcsolódó tartományok.
- A jobb oldalon kibomlik a tartomány munkafelülete.
- Az egyes csomópontok valós funkciókat vagy objektumokat jelölnek.
- Ez az alapértelmezett napi munkamód.

### FOCUS — konkrét objektum vagy feladat

- Egy kiválasztott csomópont kerül középpontba.
- Csak a releváns kapcsolatok és műveletek maradnak hangsúlyosak.
- Itt jelenik meg egy projekt, memóriaelem, automatizálás, jóváhagyás vagy
  beszélgetés részletes felülete.
- Az eredeti konstelláció halvány háttérként megmarad.
- Az `Escape` lépésenként tér vissza: objektum → tartomány → teljes térkép.

## 4. Desktop kompozíció

### Teljes képernyő

- Felső, vékony rendszerív:
  - ALL-is-One és Constellation OS;
  - rendszerállapot;
  - kapcsolat;
  - tulajdonos és munkamenet;
  - idő, dátum, hely és időjárás.
- Bal/középső 60–65%: konstellációs navigáció.
- Jobb 35–40%: kibontott munkafelület.
- Alsó közép: `MAP / ORBIT / FOCUS`.
- Alsó jobb: kommunikációs és parancsbeviteli csomópont.
- A munkafelület visszacsukásakor a konstellációs tér kitágul.

### Közepes desktop ablak

- A konstelláció és a munkafelület aránya körülbelül 50/50.
- A felső kontextusfunkciók két kompakt csoportba rendeződnek.
- Az alsó vezérlők nem fedhetik a csillagképeket.
- A munkafelület kevesebb segédnézetet mutat, de nem vágódik le.

### Legkisebb támogatott desktop ablak

- A navigáció és a munkafelület egymást váltja.
- Egy keskeny konstellációs orientációs sáv mindig látható marad.
- A `MAP` visszavisz a teljes navigációhoz.
- Ez nem mobil Dashboard.

A pontos desktop töréspontokat az első HTML-prototípus mérései és vizuális
elfogadási képei alapján kell rögzíteni. Ugyanazt a kompozíciót macOS, Windows
és Linux alatt is ellenőrizni kell; a platformeltéréseket Platform Adapter
kezeli.

## 5. A kiválasztott munkafelület

A referencia jobb oldali panelje kiindulás. A végleges munkafelületnek ugyanabból
a kijelölt konstellációból kell vizuálisan kinőnie.

### Tartalmi szerkezet

- tartománynév és állapot;
- domináns kapcsolati diagram;
- legfontosabb objektumok vagy mutatók;
- függőségi vagy hierarchikus nézet;
- időbeli aktivitás;
- kiválasztott objektum részletei;
- elérhető szándékok és műveletek;
- forrás, frissítési idő és adatállapot;
- bezárás, visszacsukás és fókuszváltás.

A panelek sarkai, bevágásai és összekötő vonalai a kiválasztott konstelláció
geometriájából származzanak. Ne legyen egyetlen univerzális panelforma minden
tartományhoz.

## 6. Első valódi funkciófelület: Projektek

A referencia a `PROJECTS` konstellációt emeli ki, ezért ez az első vertikális
mintafunkció.

### Navigációs szint

- Egy projekt egy fő csomópont.
- A mérföldkövek kisebb csomópontok.
- A függőségek irányított élek.
- A blokkolás megtört vagy vörös szakasz.
- Az aktív projekt arany, az igazolt mérföldkő smaragd.

### Projektek munkafelülete

- projektlista állapottal;
- kiválasztott projekt kapcsolati gráfja;
- jelenlegi cél és következő mérföldkő;
- függőségek;
- feladatok;
- döntések és jóváhagyások;
- idővonal;
- aktivitás;
- kapcsolódó memória és személyek;
- adatforrás és frissesség.

### Első végigjárható működési út

`Projektek → projekt kiválasztása → feladat megnyitása → módosítási szándék →
ellenőrzés → jóváhagyás → eredmény`

A téma csak szándékot küldhet. Végrehajtási jogosultságot nem vehet át a
Core-tól.

## 7. Beszélgetés és parancsbevitel

A chat nem hagyományos alsó szövegdoboz.

- Az ALL-is-One csomópont aktiválásakor rövid beviteli tengely nyílik ki.
- Gépeléskor a kérés új, ideiglenes csomópontként jelenik meg.
- Értelmezés közben kapcsolati élek épülnek a releváns tartományok felé.
- A válasz a kiválasztott csomópont mellől kibomló, olvasható felület.
- A források külön kapcsolódó csomópontok.
- Műveleti kérésnél vizuálisan elkülönül:
  - megértés;
  - ellenőrzés;
  - engedélykövetelmény;
  - jóváhagyás;
  - végrehajtási eredmény.
- A beszélgetési előzmény visszacsukható egy konstellációs fonallá.
- A hosszabb szöveg sík, jól olvasható rétegen jelenik meg; nem kerül
  perspektivikus vonalakra.

## 8. Közös kontextusfunkciók

Az óra, dátum, időjárás és hely a felső rendszerív különálló, valódi gombjai.

Megnyitáskor:

- a gombból kisebb segédkonstelláció bontakozik ki;
- egyszerre csak egy ilyen felület lehet nyitva;
- nem rendezheti át a fő munkateret;
- bezárás után a fókusz visszatér a kiváltó gombra.

### Kötelező adatállapotok

- betöltés;
- offline;
- nem elérhető;
- elavult adat;
- helyengedély megtagadva;
- `PREVIEW` adat.

### További állandó belépési pontok

- hálózati kapcsolat;
- tulajdonos és munkamenet;
- témaválasztás;
- Widgetre csukás;
- globális rendszerállapot.

## 9. Ablak- és munkafelület-kezelés

- Egy részletes felület becsukható egy képernyőszéli parkoló csomópontba.
- Több aktív felület külön csomópontként jelenhet meg a peremen.
- Hover vagy fókusz megmutatja a nevüket.
- Kattintáskor ugyanabból a csomópontból nyílnak vissza.
- Átméretezéskor az összekötő élek újraszámolódnak.
- A munkafelületek mozgathatók és méretezhetők, de előre meghatározott
  biztonságos területen belül.
- Minden felület bezárása után visszaáll a tiszta csillagképtér.

## 10. Állapotnyelv

A színek önmagukban nem hordozhatják az állapot teljes jelentését.

| Állapot | Vizuális kezelés |
| --- | --- |
| Aktív / adat | cián vonal és folyamatos él |
| Figyelmet vár | arany és lassú, koncentrikus impulzus |
| Igazolt / kész | smaragd és zárt csomópontjel |
| Hiba / veszély | vörös, megszakított él és ikon |
| Blokkolt | tompa vörös/borostyán és zárt út |
| Offline | szürke és szaggatott szerkezet |
| Ismeretlen | üres csomópont és kérdőjel |
| Betöltés | irányított, végigfutó él |
| Elavult | halványított szerkezet és időbélyeg |

Az adat eredetét külön jelölni kell:

- `LIVE`;
- `PREVIEW`;
- `VISION`;
- `BLOCKED`;
- `UNKNOWN`.

A referencia-képből épített prototípus minden mintadata `PREVIEW`.

## 11. Mozgásrendszer

### Alapállapot

- nagyon lassú, 2–4 pixeles lebegés;
- ritka csomóponti fényváltozás;
- az élek nem mozognak folyamatosan;
- nincs végtelen dekoratív részecskeeső.

### Hover és fókusz

- a csomópont enyhén kitágul;
- a közvetlen élek kirajzolódnak;
- megjelenik a név és rövid állapot;
- az elrendezés nem mozdul el.

### Kiválasztás

1. A kapcsolódó éleken fény fut végig.
2. A kiválasztott geometria előrébb kerül.
3. A munkafelület kontúrja ugyanebből a geometriából épül fel.
4. A tartalom csak a forma stabilizálódása után jelenik meg.

### Csökkentett mozgás

- nincs lebegés és térbeli közelítés;
- az állapotváltás rövid áttűnés;
- az adatáramlást statikus irányjel mutatja;
- minden funkció teljes értékű marad.

## 12. Technikai megközelítés

### Javasolt rétegezés

- szemantikus HTML az összes vezérlőhöz és szöveghez;
- CSS a kompozícióhoz, panelekhez és állapotokhoz;
- SVG a konstellációkhoz, élekhez, ikonokhoz és fókuszformákhoz;
- JavaScript állapotgép a navigációhoz és átmenetekhez;
- Canvas vagy WebGL csak opcionális háttér- és fényhatásokhoz.

Az első verzióban nem indokolt teljes WebGL-megvalósítás. Az SVG éles marad
nagyítva, hozzáférhetőbb, könnyebben tesztelhető, pontosabban összevethető a
referenciával, és egyszerűbben kapcsolható valós DOM-vezérlőkhöz.

### Javasolt belső adatszerkezet

- `domains`;
- `nodes`;
- `edges`;
- `status`;
- `provenance`;
- `availableIntents`;
- `selectedDomain`;
- `selectedNode`;
- `navigationMode`;
- `openWorkspaces`;
- `contextUtility`;
- `motionPreference`.

A geometria és a működési adat külön réteg legyen, hogy a vizuális elhelyezés
ne váljon Core-adatmodellé.

## 13. Hozzáférhetőség és lokalizáció

- Minden csomópont valódi gomb vagy fókuszolható gráfelem.
- A billentyűzetes mozgás a vizuális térbeli irányt kövesse.
- Készüljön külön lista-alapú alternatív navigáció képernyőolvasóhoz.
- A fókuszjel ne csak fényudvar legyen.
- A minimális interaktív célterület legalább 44×44 CSS pixel.
- 200%-os szövegnagyításkor a címkék ne ütközzenek a geometriával.
- Magyar az alapértelmezett nyelv; angol választható.
- A geometria ne függjön a felirat hosszától.
- Magas kontrasztnál vastagabb élek, kitöltött csomópontok és szöveges
  állapotok szükségesek.
- A gráfkapcsolatokhoz szöveges összefoglaló is tartozzon.

## 14. Téma Widget

A Widget központi vizuálja kompakt, felismerhető konstelláció.

### Állapotok

- `idle`: stabil, visszafogott fehér–cián geometria;
- `working`: a csomópontok között irányított fény fut;
- `speaking`: a külső pontok ritmikusan reagálnak a hangra;
- reduced motion: három külön statikus geometriai állapot.

A téma nem cseréli le a Widget meglévő funkcióit és szerkezetét; csak a központi
vizuált adja.

## 15. Elkészítendő téma-csomag

- `CONSTELLATION_OS_THEME_SPEC.md`;
- `FUNCTION_PARITY_MATRIX.md`;
- `INTERACTION_AND_MOTION_SPEC.md`;
- `ACCESSIBILITY_VISUAL_MATRIX.md`;
- `CORE_UI_STATE_CONTRACT.md`;
- `CONSTELLATION_WIDGET_SPEC.md`;
- `constellation-os.tokens.json`;
- `theme-manifest.json`;
- `index.html`;
- `constellation-os.css`;
- `constellation-os.js`;
- `assets/`;
- vizuális regressziós baseline-ok.

## 16. Megvalósítási fázisok és elfogadási kapuk

### 0. Követelmények rögzítése

- funkcióleltár;
- végleges tartománylista;
- állapotnyelv;
- támogatott desktop méretek;
- magyar és angol szövegstruktúra.

**Elfogadás:** nincs hiányzó kanonikus Dashboard-funkció.

### 1. Vizuális alaprekonstrukció

- háttér;
- tipográfia;
- vonalvastagságok;
- csomópontok;
- navigációs konstellációk;
- Projects kijelölés;
- jobb oldali kibontott geometria.

**Elfogadás:** a statikus desktop kompozíció vizuálisan hű a referenciához.

### 2. Navigációs prototípus

- `MAP / ORBIT / FOCUS`;
- egér, billentyűzet és `Escape`-logika;
- fókusz- és kiválasztási állapot;
- fix, kiszámítható térbeli átmenetek.

**Elfogadás:** minden tartomány elérhető egérrel és billentyűzettel.

### 3. Projects vertikális szelet

- valószerű `PREVIEW` adatmodell;
- projekt–feladat–függőség kapcsolatok;
- részletes munkafelület;
- review és approval állapotok.

**Elfogadás:** egy projektfolyamat elejétől a `PREVIEW` eredményig végigjárható.

### 4. Beszélgetési rendszer

- szövegbevitel;
- válasz;
- források;
- műveleti állapotlánc;
- visszacsukható beszélgetési fonal.

**Elfogadás:** a chat a konstellációs metafora része, nem ráhelyezett panel.

### 5. Közös Dashboard-funkciók

- idő;
- dátum;
- hely;
- időjárás;
- kapcsolat;
- tulajdonos;
- téma;
- Widget;
- rendszerállapot.

**Elfogadás:** mindegyik valódi, billentyűzettel is használható belépési pont.

### 6. Teljes funkcióparitás

- minden kanonikus rendszerterület;
- összecsukott munkafelületek;
- állapotok és adatforrás-jelölések;
- beállítások és személyre szabás.

**Elfogadás:** kitöltött és ellenőrzött funkcióparitási mátrix.

### 7. Desktop platformok, adaptáció és hozzáférhetőség

- több desktop ablakméret macOS, Windows és Linux alatt;
- platformonkénti ablakkezelés, skálázás, többmonitoros és hangellenőrzés;
- reduced motion;
- magas kontraszt;
- 200%-os szöveg;
- képernyőolvasó;
- teljes billentyűzetes használat.

**Elfogadás:** egyik támogatott operációs rendszeren sincs levágott tartalom
vagy elvesző funkció.

### 8. Widget-vizuál

- `idle`;
- `working`;
- `speaking`;
- statikus akadálymentes változatok.

**Elfogadás:** a Widget és a Dashboard egyértelműen ugyanahhoz a témához
tartozik.

### 9. Vizuális regresszió és személyes teszt

- referencia-összevetés;
- jóváhagyott baseline minden támogatott desktop mérethez;
- állapotképek;
- interakciós ellenőrzés;
- személyes vizuális és használati elfogadás.

Csak személyes elfogadás után rögzíthető a `personally_accepted` állapot. Core-
és Alpha-integráció csak ezután következhet.

## 17. Definition of Done

A Constellation OS akkor tekinthető `visual_world_implemented` állapotúnak, ha:

1. nem importálja kész layoutként a közös Dashboard Shellt;
2. saját navigációval, kompozícióval és motion state machine-nel működik;
3. a chat és legalább egy valós funkciófelület a metafora része;
4. minden kanonikus funkció elérhető és dokumentált;
5. macOS, Windows és Linux alatt minden támogatott desktop méreten jóváhagyott
   kompozícióvá alakul;
6. támogatja a billentyűzetet, a képernyőolvasót, a nagyított szöveget, a magas
   kontrasztot és a csökkentett mozgást;
7. a `LIVE`, `PREVIEW`, `VISION`, `BLOCKED` és `UNKNOWN` állapotok nem mosódnak
   össze;
8. rendelkezik automatikus vizuális regressziós bizonyítékkal;
9. a Dashboard- és Widget-vizuál együtt elfogadott;
10. Gábor a működő élményt személyesen kipróbálta és elfogadta.
