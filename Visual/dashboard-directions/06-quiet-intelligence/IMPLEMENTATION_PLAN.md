# 06 — Quiet Intelligence — részletes megvalósítási terv

**Jóváhagyott vizuális alap:** a `MAC_CODI_HANDOFF.md` dokumentumban felsorolt
desktop referenciák
**Jelenlegi helyes állapot:** `visual_world_prototype_pending_personal_review`
**Következő kapu:** Gábor személyes vizuális és használati review-ja
**Végső témacél:** személyesen elfogadott macOS, Windows és Linux desktop
Visual World
**Platformhatár:** nem készül mobil- vagy tablet-Dashboard és nem készülnek
témánkénti mobilváltozatok.

## 1. Kanonikus platformhatár

### Desktop Dashboard — macOS, Windows és Linux

- A teljes Quiet Intelligence vizuális világ macOS, Windows és Linux desktopon
  készül el.
- Saját kompozícióval, navigációval, mozgásrendszerrel és Widget-vizuállal
  rendelkezik.
- Nem lehet a közös Dashboard Shell egyszerű átszínezése.
- Több támogatott desktop ablakméretre külön elfogadott kompozíció szükséges.
- A vizuális identitás, navigáció és funkcióhierarchia mindhárom rendszeren
  azonos.
- Az ablakkezelés, hitelesítés, rendszeradatok és platformműveletek külön
  Platform Adapteren keresztül igazodnak az operációs rendszerhez.

### Későbbi iOS távoli kliens

A későbbi mobilalkalmazás külön termék, nem ennek a témának a mobilváltozata.

- Egységes, egyszerű és letisztult ALL-is-One megjelenést használ.
- Nem változik a desktopon kiválasztott vizuális témával.
- VPN-en keresztül kapcsolódik az ALL-is-One rendszerhez.
- Írásos, diktálásos és beszélgetéses távoli vezérlést biztosít.
- Párosítás után távoli mikrofon-, hangszóró- és kommunikációs végpontként
  működhet, ezért a beszéd akkor is használható, ha a desktop vagy Linux gépen
  nincs mikrofon és hangszóró.
- Távoli szándékot delegál, nem hajt végre közvetlen parancsot.
- A kérés továbbra is a Core, Policy, Approval és Execution láncon halad át.
- A VPN biztonságos csatorna, de önmagában nem jelent műveleti jogosultságot.
- A kapcsolat rövid élettartamú, egyszer használható QR-kód beolvasásával
  párosítható.
- A QR-kód nem marad tartós hozzáférési kulcs: sikeres párosításkor eszközhöz
  kötött hitelesítési kulcs jön létre.
- Csak párosított és vissza nem vont eszköz kapcsolódhat; a párosítás külön
  megszüntethető.
- Az eszköz, tulajdonos és munkamenet hitelesítése külön követelmény.
- A mobil kommunikációs munkamenet a desktopon látható és megszakítható.
- Saját specifikációval, implementációval és elfogadási kapukkal készül majd.
- Az első kliens iOS-re készülhet; későbbi más mobilplatform ugyanazt a
  témáktól független kliens-, párosítási és biztonsági modellt használja.

A `quiet-intelligence-tablet-v1.png` és
`quiet-intelligence-mobile-v1.png` nem kanonikus implementációs referencia.
Archivált vizuális kutatási anyagként maradnak meg.

### Távoli kommunikációs út

```text
párosított mobil eszköz mikrofonja vagy szövegbevitele
→ eszközhöz kötött hitelesítés
→ VPN-csatorna
→ ALL-is-One kommunikációs munkamenet
→ Core és Policy
→ válasz vagy jóváhagyási kérés
→ VPN-csatorna
→ mobil kijelző vagy hangszóró
```

A mobil eszköz a hang- és beviteli csatornát delegálja. Nem veszi át a Core,
Policy vagy végrehajtási réteg szerepét.

## 2. Vizuális cél

A Quiet Intelligence az ALL-is-One nyugodt, mindennapi felülete. Alapállapotban
visszahúzódik, és csak a felhasználói szándékhoz vagy rendszereseményhez
szükséges információt mutatja.

Nem hagyományos adminisztrációs Dashboard. A munkafelületek fényből és sötét
anyagból bontakoznak ki, majd használat után visszarendeződnek a tiszta vizuális
térbe.

## 3. Jóváhagyott desktop referenciák

- `quiet-intelligence-dashboard-static-v2.png`;
- `quiet-intelligence-system-status-v1.png`;
- `quiet-intelligence-tasks-projects-v1.png`;
- `quiet-intelligence-approvals-v1.png`;
- `quiet-intelligence-memory-knowledge-storage-v2.png`;
- `quiet-intelligence-ai-providers-v4.png`;
- `quiet-intelligence-capabilities-integrations-platform-monitors-v1.png`;
- `quiet-intelligence-owner-continuity-v1.png`;
- `quiet-intelligence-appearance-audio-personalization-v1.png`;
- `quiet-intelligence-notifications-activity-v1.png`;
- `quiet-intelligence-communication-state-board-v1.png`;
- `quiet-intelligence-widget-states-v1.png`.

Az azonos felülethez tartozó korábbi változatok csak kísérleti referenciák.

## 4. Változtathatatlan vizuális identitás

### Védjegyforma

A hosszú hajtott fényforma a téma megbonthatatlan identitása:

- hosszú, sötét vízszintes ív;
- magas, aszimmetrikus elefántcsont–arany csúcs;
- lefelé futó finom cián él;
- sötét, mintázott, térbeli anyag;
- visszafogott és lokális fényudvar.

Nem készülhet külön forma minden nézethez vagy állapothoz. Ugyanannak a
forrásgeometriának kell működnie:

- nagy központi jelenlétként;
- kompakt állapotjelként;
- Widget-vizuálként;
- kommunikációs állapotjelzőként.

Csak a méret, elhelyezés, emisszió, peremfény, belső fénytörés és legfeljebb
4,5%-os lokális alakreakció változhat.

### Színjelentés

- közel fekete: háttér és nyugalom;
- elefántcsont: elsődleges tartalom;
- arany: fókusz, figyelem és döntés;
- cián: szerkezet, adatkapcsolat és helyi aktivitás;
- smaragd: igazolt vagy egészséges állapot;
- borostyán: figyelmeztetés;
- vörös: veszély, hiba vagy romboló művelet;
- hideg szürke: inaktív, offline vagy zárolt felület.

### Kompozíció

- nagy negatív tér;
- legfeljebb két elsődleges információs réteg;
- nincs állandó navigációs sín;
- nincs hagyományos kártyarács;
- a felületek sötétségből és fénytörésekből emelkednek ki;
- a részletek nem versenyezhetnek a központi fókuszért.

## 5. A jelenlegi csomag megoldandó hiányai

### 5.1 Még nem működő Visual World

A referencia-képek és specifikációk önmagukban nem bizonyítanak működő témát.
Még szükséges:

- önálló scene/layout;
- saját navigáció;
- motion state machine;
- működő chat;
- legalább egy valódi funkciófelület;
- több desktop méretre reagáló kompozíció;
- vizuális regresszió;
- személyes használati elfogadás.

### 5.2 Shellhez való hasonlóság

A képeken ismétlődő fejléc, alsó kommunikációs sáv és jobb oldali részletoszlop
működés közben nem válhat hagyományos Dashboard-sablonná.

- A munkafelület a kiváltó fényformából vagy szövegből bontakozzon ki.
- A részletréteg alakját az adott funkció jelentése vezérelje.
- A navigáció nem lehet egyszerűen elrejtett oldalsáv.
- A megnyitás és visszacsukás a téma térélményének része legyen.

### 5.3 Nincs bizonyított, vezérelhető védjegyasset

A megvalósítás előtt létre kell hozni egyetlen szerkeszthető forrást, amelyből
minden méret és állapot előállítható. Külön állóképek állapotok közötti cseréje
nem elfogadható végleges megoldás.

### 5.4 Finom állapotok hozzáférhetősége

A szín és fény önmagában nem lehet állapotjel. Minden jelentős állapotot együtt
közöl:

- szín;
- forma vagy vonalminta;
- rövid felirat;
- szükség esetén ikon;
- képernyőolvasó-szöveg.

## 6. Navigáció — Quiet Reveal

A nyugodt főnézet nem mutat teljes menüt. A funkciók három módon érhetők el.

### 6.1 Szándék alapú belépés

A felhasználó írásban, diktálva vagy beszélgetésben kérhet felületet vagy
információt. A megfelelő munkaterület a kommunikációs szándékból bontakozik ki.

### 6.2 Fényalapú vizuális navigáció

A központi vizuális tér körül ritka, finom fényrések jelzik a fő területeket.
Kurzor vagy billentyűfókusz hatására megjelenik a nevük.

Fő csoportok:

1. Aktuális fókusz
2. Feladatok és projektek
3. Memória, tudás és tárhely
4. Rendszerállapot
5. Jóváhagyások és biztonság
6. AI-szolgáltatók
7. Képességek és kapcsolatok
8. Tulajdonos és folytonosság
9. Értesítések és aktivitás
10. Megjelenés és személyre szabás

### 6.3 Gyorskereső

- Billentyűzettel azonnal megnyitható.
- Vékony fényvonalból bontakozik ki.
- Funkcióra, objektumra és műveletre keres.
- Magyar és angol megnevezéseket kezel.
- A találat megmutatja az adatforrást és a jogosultsági szintet.

## 7. Nyugodt alapnézet

A `quiet-intelligence-dashboard-static-v2.png` a kompozíciós alap.

### Állandóan látható elemek

- ALL-is-One név;
- dátum;
- hely;
- időjárás;
- pontos idő;
- kapcsolat;
- tulajdonos;
- Csendes nézet;
- Widget-kapcsoló;
- központi hajtott fényforma;
- egy aktuális állapotösszefoglaló;
- írás, diktálás és beszélgetés belépési pontja.

### Viselkedés

- Normál állapotban nincs folyamatos mozgás a lassú fénylégzésen kívül.
- Ha nincs teendő, az állapotösszefoglaló visszahúzódhat.
- Új figyelmi állapotnál egyetlen lassú arany hullám jelenik meg.
- Kritikus esemény lehet hangsúlyos, de nem villoghat.
- A felület nem mutathat mesterséges rendszeraktivitást.

## 8. A védjegyforma technikai megvalósítása

Ez a teljes megvalósítás első technikai kapuja.

### Elsődleges irány

- Blenderben készített egyetlen 3D alapgeometria;
- UV-zott vagy procedurális mintázott anyag;
- elefántcsont, arany és cián emissziós maszkok;
- glTF/GLB export;
- WebGL megjelenítés;
- állapotvezérelt shader uniformok;
- lokális és korlátozott vertex-deformáció.

### Vezérelhető paraméterek

- állapot;
- emissziós intenzitás;
- arany és cián arány;
- peremfény haladási iránya;
- belső fénytörés eltolása;
- lokális alakdeformáció;
- méret;
- képernyőpozíció;
- reduced-motion mód;
- high-contrast mód.

### Elfogadási feltételek

- A sziluett vizuálisan hű a fő referenciához.
- Ugyanaz a mesh működik minden állapotban.
- Assetcsere nélkül létrejön minden kommunikációs állapot.
- A forma nagy és kompakt méretben is megőrzi anyagkarakterét.
- Reduced motion mellett deformáció nélkül is érthető.
- Inaktív ablakban a renderelés szünetel.
- Gyengébb GPU-n csökkenthető a részletesség a sziluett elvesztése nélkül.

### Átmeneti prototípus-tartalék

Ha az első WebGL-változat nem éri el a referencia minőségét, a korai
prototípus egyetlen nagy felbontású alapassetet használhat CSS/SVG
fényrétegekkel. Ez nem lehet a végleges hangreaktív megoldás.

## 9. Munkafelület-rendszer

### Megnyitás

1. A kiváltó fény vagy szöveg röviden megerősödik.
2. A védjegyforma kompakt állapotba húzódik.
3. A munkafelület 460 ms alatt olvashatóvá válik.
4. A fókusz a felület címére vagy első vezérlőjére kerül.
5. A kommunikációs sáv elérhető marad.

### Összecsukás

- A munkafelület 520 ms alatt a képernyő szélére húzódik.
- Aktív állapota keskeny fényrésként megmarad.
- A fényrés állapotszínt és nem színalapú formakódot is kap.
- Hover vagy fókusz megmutatja a nevét.
- Aktiváláskor ugyanabból a fényrésből nyílik vissza.

### Több munkafelület

- Egyszerre legfeljebb két elsődleges felület lehet látható.
- További aktív felületek peremfényként várakoznak.
- Biztonsági jóváhagyás elsőbbséget kaphat, de nem tüntetheti el váratlanul a
  felhasználó munkáját.
- Az állapot ablakátméretezés után is megmarad.

## 10. Funkciófelületek

### 10.1 Rendszerállapot

Referencia: `quiet-intelligence-system-status-v1.png`.

- Core;
- biztonság;
- munkatér;
- AI;
- platform;
- verziókezelés;
- kontextus;
- jóváhagyások;
- kapcsolat és adatfrissesség.

Minden sor valós belépési pont. A felület nem állíthat `stabil`, `védett` vagy
`ellenőrzött` állapotot bizonyított adatforrás nélkül.

### 10.2 Feladatok és projektek

Referencia: `quiet-intelligence-tasks-projects-v1.png`.

- projektlista;
- aktuális projekt;
- állapot és készültség;
- következő lépés;
- felelős;
- függőségek;
- mérföldkövek;
- feladatok;
- jóváhagyások;
- aktivitás.

Ez az első általános, nem biztonságkritikus vertikális implementáció.

### 10.3 Jóváhagyások

Referencia: `quiet-intelligence-approvals-v1.png`.

Kötelező Operation Contract tartalom:

- cél;
- hatókör;
- adatút;
- jogosultság;
- kockázat;
- megőrzés;
- visszavonhatóság;
- várható hatás;
- végrehajtó;
- előnézet;
- elutasítás;
- jóváhagyás;
- részletek.

A jóváhagyás csak intentet küldhet a Core és Policy láncába. Ez az első
biztonságkritikus vertikális implementáció.

### 10.4 Memória, tudás és tárhely

Referencia: `quiet-intelligence-memory-knowledge-storage-v2.png`.

- ellenőrzött tények;
- tapasztalatok;
- döntések;
- minták;
- kapcsolatok;
- források;
- bizonyosság;
- időbélyeg;
- tárolási hely;
- megőrzés;
- javítás;
- visszavonás.

A memóriaelem eredete és visszavonhatósága mindig látható.

### 10.5 AI-szolgáltatók

Referencia: `quiet-intelligence-ai-providers-v4.png`.

- helyi szolgáltató;
- távoli szolgáltatók;
- elérhetőség;
- kiválasztott modell;
- adatút;
- megőrzés;
- jóváhagyási követelmény;
- szolgáltatói beállítások.

A helyi és távoli adatút vizuálisan és szövegesen is elkülönül.

### 10.6 Képességek és kapcsolatok

Referencia:
`quiet-intelligence-capabilities-integrations-platform-monitors-v1.png`.

Külön navigálható alnézetek:

- képességek;
- eszközök;
- integrációk;
- alkalmazások;
- platform;
- monitorok;
- engedélyek.

Az új képesség hozzáadása nem lehet közvetlen telepítés. Előnézeti és
engedélyezési út szükséges.

### 10.7 Tulajdonos és folytonosság

Referencia: `quiet-intelligence-owner-continuity-v1.png`.

- identitás;
- platformhitelesítés;
- aktív munkamenet;
- eszközök;
- helyi és távoli állapot;
- bizalmi szint;
- memóriafolytonosság;
- új eszköz hozzáadása;
- későbbi iOS távoli kliens párosítása.

A párosítás külön biztonsági folyamat. A QR-kód csak időkorlátos, egyszer
használható párosítási adatot hordozhat. Sikeres párosítás után eszközhöz kötött
kulcs jön létre, amely a Tulajdonos és folytonosság felületen külön
visszavonható.

### 10.8 Megjelenés és személyre szabás

Referencia: `quiet-intelligence-appearance-audio-personalization-v1.png`.

- fényerő;
- kontraszt;
- szövegméret;
- mozgás;
- hang;
- beszéd;
- témarészletek;
- elrendezési preferenciák;
- alapértékek visszaállítása.

Nem módosítható:

- a védjegyforma sziluettje;
- az állapotszínek jelentése;
- a biztonsági figyelmeztetések láthatósága;
- az adatforrás-jelölések.

### 10.9 Értesítések és aktivitás

Referencia: `quiet-intelligence-notifications-activity-v1.png`.

- időrendi aktivitás;
- fontossági szűrés;
- rendszeresemények;
- jóváhagyások;
- kapcsolódó forrás;
- teljes előzmény;
- olvasott és elhalasztott állapot.

Minden eseményhez fókuszolható és olvasható szöveges megfelelő szükséges.

## 11. Kommunikáció

Az írás, diktálás és beszélgetés ugyanazt a Core kommunikációs szerződést
használja.

### Írás

- keret nélküli egyvonalas alapállapot;
- bevitelkor fokozatosan bővül;
- hosszabb válasz sík, jól olvasható rétegen jelenik meg;
- a kattintható javaslatok arany-cián jelölést kapnak.

### Diktálás

- látható mikrofonállapot;
- valós idejű, szerkeszthető átirat;
- kézi elküldés;
- szüneteltetés és törlés;
- mikrofonengedély állapota;
- nincs automatikus távoli szolgáltatói továbbítás.

### Beszélgetés

- láthatóan aktív munkamenet;
- szüneteltetés;
- némítás;
- megszakítás;
- befejezés;
- szolgáltató és adatút részletei;
- beszélgetési előzmény;
- műveleti kérésnél külön review/approval felület.

## 12. Állapotgép

```text
idle
├── listening
│   ├── dictating
│   └── conversation
├── processing
│   ├── speaking
│   └── waiting_for_approval
├── warning
├── offline
├── blocked
└── locked
```

További adatállapotok: `loading`, `stale`, `unavailable` és `unknown`.

Az adateredetet külön kell jelölni:

- `LIVE`;
- `PREVIEW`;
- `VISION`;
- `BLOCKED`;
- `UNKNOWN`.

## 13. Mozgás- és hangreakció

| Állapot | Mozgás | Fény |
| --- | --- | --- |
| `idle` | 7,2 másodperces alig látható légzés | elefántcsont, gyenge cián él |
| `listening` | finom fényébredés | cián a felhasználó felőli élen |
| `dictating` | mikrorefrakció | cián–fehér |
| `processing` | befelé haladó fény | meleg arany |
| `speaking` | legfeljebb 4,5%-os lokális élhullám | elefántcsont–arany |
| `warning` | egyetlen lassú figyelemhullám | borostyán |
| `locked` | közel álló forma | arany-vörös él, szürke anyag |

Hangvezérlésnél:

- zajkapu;
- simított amplitúdó;
- nyolc frekvenciasáv;
- 55 ms attack;
- 240 ms release;
- ugrás nélküli visszatérés;
- a szöveg és a teljes kompozíció nem deformálódhat.

`prefers-reduced-motion` esetén nincs geometriai deformáció, csak fényerő-,
szín- és statikus formakódváltozás.

## 14. Közös kontextusfunkciók

Az óra, dátum, időjárás és hely különálló, valódi gomb.

- Fényből kibomló témaspecifikus réteget nyitnak.
- Egyszerre csak egy kontextusfelület lehet nyitva.
- A felület nem rendezi át a fő munkateret.
- Bezáráskor a fókusz visszatér a kiváltó elemre.

Kötelező állapotok:

- loading;
- offline;
- unavailable;
- stale;
- permission denied;
- `PREVIEW`.

A kapcsolat, tulajdonos, Widget és rendszerállapot szintén valódi belépési
pont.

## 15. Widget

A kanonikus működő Dashboard Widget szerkezete és funkciói változatlanok. A
Quiet Intelligence kizárólag a központi témavizuált adja.

Kötelező állapotok:

- `idle`;
- `working`;
- `speaking`;
- reduced-motion statikus változatok;
- high-contrast változatok.

Megőrzendő:

- kompakt hajtott fényforma;
- lassú peremfény;
- kurzorra vagy fókuszra felfedett vezérlők;
- lefelé bővülő chat;
- oldalra csukott fényrés.

A téma nem cseréli le a Widget teljes szerkezetét és működését.

## 16. Desktop méretprofilok

### Nagy teljes képernyő

- teljes negatív tér;
- nagy védjegyforma;
- legfeljebb két elsődleges réteg;
- teljes fejléc és kommunikációs felület.

### Közepes ablak

- kisebb központi forma;
- egy fő és egy részletréteg;
- ritkább másodlagos adatok;
- változatlan funkcionalitás.

### Legkisebb támogatott desktop ablak

- egyszerre egy elsődleges munkafelület;
- a részletek egymást váltják;
- a kommunikáció mindig elérhető;
- a fejléc funkciói kompakt környezeti csoportba rendezhetők;
- semmi nem vágódhat le.

A pontos töréspontokat a működő prototípus mérései alapján kell rögzíteni.

## 17. Desktop platformprofilok

### Közös követelmény

- Ugyanaz a Quiet Intelligence világ, funkciókészlet és állapotjelentés működik
  macOS, Windows és Linux alatt.
- Nem készül operációs rendszerenként külön vizuális téma.
- A Core/Gateway szerződések platformfüggetlenek.
- A platformeltéréseket adapter és capability-discovery kezeli.
- Nem elérhető platformfunkció nem tűnhet működőnek; `UNAVAILABLE` vagy
  `BLOCKED` állapotot és magyarázatot kap.

### macOS

- natív ablakkezelési és teljes képernyős viselkedés;
- Keychain és elérhető platformhitelesítés;
- macOS hálózati, hang- és értesítési adapterek;
- Apple-specifikus funkció csak bizonyított capability alapján jelenik meg.

### Windows

- Windows ablakkezelés, skálázás és többmonitoros működés;
- Windows hitelesítési és biztonságos tárolási adapter;
- Windows hálózati, hang- és értesítési adapterek;
- eltérő DPI-beállítások külön vizuális regressziós ellenőrzése.

### Linux

- támogatott grafikus környezetek és ablakkezelők körének külön rögzítése;
- biztonságos helyi tárolás és hitelesítés elérhetőség alapú kezelése;
- Linux hálózati, hang- és értesítési adapterek;
- Wayland/X11 eltérések és hiányzó képességek látható kezelése.

### Platformonkénti elfogadás

Mindhárom operációs rendszeren szükséges:

- indítási és ablakkezelési próba;
- támogatott desktop méretek;
- teljes billentyűzetes használat;
- hangbevitel és hangkimenet;
- Widget-megnyitás és visszacsukás;
- platformadatok forrás- és hibakezelése;
- vizuális regressziós baseline;
- legalább egy teljes Projects és Approvals működési út.

## 18. Hozzáférhetőség és lokalizáció

- Minden rejtett vezérlő billentyűzettel is felfedezhető.
- A fókuszjel nem lehet kizárólag halvány fény.
- A fényrésekhez szöveges név és állapot tartozik.
- 200%-os szövegméretnél a kompozíció újrarendeződik.
- A kontraszt nem függhet HDR-kijelzőtől.
- High-contrast módban erősebb élek és explicit állapotcímkék jelennek meg.
- Reduced motion módban nincs alakdeformáció.
- A hangreakció nem lehet az egyetlen állapotjel.
- Logikus címsor-, régió- és fókuszszerkezet szükséges.
- Minden jelentős vizuális kapcsolatnak van szöveges megfelelője.
- A fontos műveletek célterülete legalább 44×44 CSS pixel.
- Magyar az alapértelmezett, angol választható.

## 19. Technikai szerkezet

```text
QuietIntelligenceWorld
├── QuietEnvironmentHeader
├── TrademarkLightEntity
├── QuietNavigation
├── WorkspaceManager
│   ├── WorkspaceSurface
│   ├── DetailLayer
│   └── EdgeWorkspaceSignal
├── CommunicationSurface
├── ContextUtilities
├── ApprovalReviewSurface
├── QuietWidgetVisual
└── AccessibilityLayer
```

Javasolt technológia:

- szemantikus HTML a tartalomhoz;
- CSS a kompozícióhoz és fényrétegekhez;
- SVG a vonalakhoz, állapotjelekhez és egyszerű geometriákhoz;
- WebGL kizárólag a védjegyformához és organikus témageometriához;
- elkülönített JavaScript állapotgép;
- Web Audio csak engedélyezett diktálási vagy beszédállapotban.

A renderhurok nem okozhat alkalmazásállapot-frissítést minden képkockán.
Inaktív vagy nem látható felületek animációja szünetel.

## 20. Megvalósítási fázisok és elfogadási kapuk

### 0. Kanonikus dokumentumok javítása

- állapot `design_package`;
- mobil/tablet Dashboard-követelmények eltávolítása;
- iOS távoli kliens külön termékhatárként rögzítése;
- közös Widget-szerződéshez igazítás;
- állapotlista kiegészítése;
- navigációs szerződés;
- funkcióparitási mátrix.

**Elfogadás:** nincs ellentmondás a gyökérszintű szabványokkal.

### 1. Védjegyforma proof of concept

- egyetlen forrásgeometria;
- `idle`, `listening`, `processing`, `speaking` és `locked`;
- nagy, kompakt és Widget-méret;
- reduced motion;
- teljesítménymérés.

**Elfogadás:** vizuális összevetés a jóváhagyott referenciaformával.

### 2. Nyugodt alapnézet

- fejléc;
- kontextusfunkciók;
- központi forma;
- állapotösszefoglaló;
- kommunikációs belépési pontok.

**Elfogadás:** hű a `dashboard-static-v2` referenciához, de szemantikusan
működő.

### 3. Navigáció és munkafelület-kezelés

- Quiet Reveal;
- keresés;
- megnyitás;
- visszacsukás;
- peremfények;
- több aktív felület;
- fókuszvisszaadás.

**Elfogadás:** minden fő tartomány egérrel és billentyűzettel elérhető.

### 4. Projektek vertikális szelet

- projektlista;
- projekt részletei;
- feladat;
- függőség;
- állapot;
- aktivitás.

**Elfogadás:** egy teljes `PREVIEW` munkafolyamat végigjárható.

### 5. Jóváhagyási vertikális szelet

- Operation Contract;
- review;
- elutasítás;
- jóváhagyási intent;
- outcome;
- blocked és error állapotok.

**Elfogadás:** a felület nem kerülheti meg a Core és Policy láncot.

### 6. Kommunikáció

- írás;
- diktálás;
- beszélgetés;
- átirat;
- hangállapotok;
- források;
- műveleti átadás jóváhagyásba.

**Elfogadás:** a kommunikáció a vizuális világ része.

### 7. Teljes funkcióparitás

- rendszer;
- memória;
- AI-szolgáltatók;
- képességek;
- integrációk;
- tulajdonos;
- személyre szabás;
- értesítések.

**Elfogadás:** ellenőrzött funkcióparitási mátrix.

### 8. Widget-vizuál

- `idle`;
- `working`;
- `speaking`;
- reduced motion;
- high contrast.

**Elfogadás:** a Dashboarddal együtt ugyanazt a vizuális identitást képviseli.

### 9. Desktop adaptáció és akadálymentesség

- három desktop méret macOS, Windows és Linux alatt;
- platformonkénti ablakkezelés, skálázás és többmonitoros ellenőrzés;
- 200%-os szöveg;
- billentyűzet;
- képernyőolvasó;
- reduced motion;
- high contrast;
- gyengébb grafikus profil.

**Elfogadás:** egyik támogatott operációs rendszeren sincs levágott vagy
elérhetetlen tartalom.

### 10. Vizuális regresszió és személyes elfogadás

- referencia-összevetések;
- méretenkénti baseline;
- állapotképek;
- interakciós ellenőrzés;
- teljesítménymérés;
- személyes vizuális és használati próba.

**Elfogadás:** csak személyes teszt után rögzíthető a
`personally_accepted` állapot.

## 21. Elkészítendő vagy frissítendő témaanyagok

- `QUIET_INTELLIGENCE_THEME_SPEC.md`;
- `MAC_CODI_HANDOFF.md`;
- `MOTION_AND_AUDIO_SPEC.md`;
- `FUNCTION_PARITY_MATRIX.md`;
- `NAVIGATION_AND_WORKSPACE_SPEC.md`;
- `ACCESSIBILITY_VISUAL_MATRIX.md`;
- `CORE_UI_STATE_CONTRACT.md`;
- `QUIET_WIDGET_SPEC.md`;
- `ASSET_AND_LICENSE_MANIFEST.md`;
- `theme-manifest.json`;
- `quiet-intelligence.tokens.json`;
- `index.html`;
- `quiet-intelligence.css`;
- `quiet-intelligence.js`;
- `assets/`;
- `prototype/`;
- vizuális regressziós baseline-ok.

## 22. Definition of Done

A Quiet Intelligence akkor lehet `visual_world_implemented`, ha:

1. a védjegyforma egyetlen állapotvezérelt forrásból működik;
2. nem a közös Dashboard Shell átszínezése;
3. saját navigációval és munkafelület-logikával rendelkezik;
4. a chat és a funkciófelületek a témavilágból bontakoznak ki;
5. a Projects és Approvals vertikális út működik;
6. minden kanonikus funkció elérhető;
7. macOS, Windows és Linux alatt, három desktop méretre elfogadott kompozíció
   készült;
8. támogatott a billentyűzet, képernyőolvasó, nagyított szöveg, magas kontraszt
   és reduced motion;
9. minden adat eredete és állapota látható;
10. a Dashboard és Widget közösen elfogadott;
11. automatizált vizuális regresszió működik;
12. Gábor személyesen kipróbálta és elfogadta.

Az iOS távoli kliens nem része ennek a Definition of Done feltételrendszernek.
