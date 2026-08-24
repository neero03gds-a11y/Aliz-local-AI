# Layered Reality – tervezett ablak- és kazettarendszer

**Állapot:** egyeztetett koncepció, még nem implementált.

**Munkahatár:** ez a dokumentum kizárólag a közösen tisztázott működési tervet
rögzíti. Nem módosítja és nem minősíti új elfogadott alapnak a jelenlegi
dashboard-prototípust.

## 1. Alapmodell

A bal oldali főmenü minden eleme egy teljes funkcionális területet és a hozzá
tartozó főablakot képvisel. A bal oldal az elsődleges navigáció; a jobb oldali
kazetták nem alkotnak ettől különálló második menürendszert, hanem ugyanazon
főablakok becsukott állapotát jelenítik meg.

```text
bal oldali főmenü
        →
jobb oldalon becsukott főablak-kazetta
        →
középen megnyitott főablak
        →
görgethető tartalom vagy további részablak
```

## 2. A jobb oldali kazettacsomag

- A becsukott főablakok a jobb oldali Állapot-sáv mögött sorakoznak.
- Mindegyikből csak egy keskeny kazettaél látható.
- A kazettaélen a főmenü neve függőlegesen, egymás alá rendezett, önmagukban
  álló betűkkel olvasható.
- A kazetták sorrendje, egymástól mért távolsága és takarási rendje stabil.
- Egy kazetta kiválasztása a hozzá tartozó főablakot nyitja meg a középső
  munkatérben.

## 3. Együttmozgás az Állapot-sávval

Az Állapot-sáv és a mögötte sorakozó kazetták egyetlen összekapcsolt, jobb
oldali szerkezeti egységet alkotnak.

- Az Állapot-sáv becsukásakor a teljes kazettacsomag vele együtt csúszik
  jobbra.
- Az Állapot-sáv visszanyitásakor a kazettacsomag vele együtt tér vissza.
- Nyitott és becsukott állapotban is láthatók maradnak a szükséges kazettaélek
  és a függőleges feliratok.
- A kazetták nem maradhatnak leválva a képernyőn az Állapot-sáv elmozdulásakor.
- Az együttmozgás alatt az egymáshoz viszonyított sorrend és takarás nem
  változik.

## 4. Főablak megnyitása

- A kiválasztott kazetta kijön a jobb oldali csomagból.
- A mozgás során a térbeli, becsukott helyzetből a képernyő síkjába érkezik.
- Megnyitva teljes értékű ablakként, a középső munkatérben jelenik meg.
- A teljes tartalom az ablakon belül olvasható és szükség szerint görgethető.
- Összetettebb tartalmi részek újabb, különálló ablakokban nyílhatnak meg.
- Bezáráskor a főablak visszatér a jobb oldali kazettacsomagba.

## 5. Középső síkbeli ablakpakli

A középen megnyitott ablakok a jobb oldali kazetták takarási elvét követik,
de már a képernyő síkjával párhuzamos, teljes méretű ablakokként fedik egymást.

- Az aktív ablak teljes egészében elöl látható.
- A többi nyitott ablak mögötte, síkban egymást fedve helyezkedik el.
- A hátrébb lévő ablakok kilátszó részei körülbelül 45 fokos, felfelé haladó
  eltolási irányban jelennek meg.
- Ez az érték az elrendezés irányát jelöli; az ablakok maguk nem fordulnak el
  45 fokkal, hanem párhuzamosak maradnak a képernyő síkjával.
- A kilátszó rész alapján minden háttérben lévő ablak azonosítható és
  kiválasztható.
- Egy háttérablak kilátszó részére kattintva az adott ablak kerül előtérbe.
- A korábban aktív ablak visszakerül a pakli megfelelő rétegébe.

## 6. Görgetés és nagyobb ablakszám

- Ha a megnyitott ablakok száma meghaladja a középső munkatér nyugodtan
  megjeleníthető kapacitását, görgetési lehetőség jelenik meg.
- A görgetés lehet közvetlen görgetőfelület vagy látható görgetősáv.
- Görgetéskor az ablakok folyamatosan csúsznak egymáson.
- A mozgással együtt változhat, melyik ablak kerül előtérbe.
- A görgetés nem szakíthatja meg a paklit, és nem eredményezhet levágott,
  azonosíthatatlan ablakrészeket.

## 7. Tervezett állapotok

```text
Főablak állapota
├── becsukva: a jobb oldali kazettacsomag része
├── mozgásban: a kazetta és a középső sík közötti átmenet
├── nyitva, háttérben: a középső síkbeli ablakpakli része
├── nyitva, aktívan: a pakli legfelső, teljesen látható ablaka
└── visszazárás: visszatérés a jobb oldali kazettacsomagba
```

## 8. Még tisztázandó részletek

Az alábbi kérdésekben még nincs végleges döntés:

- a középső pakli pontos eltolási távolsága;
- egyszerre hány háttérablak kilátszó része jelenjen meg;
- mikor jelenjen meg külön görgetősáv;
- a görgetés pontos iránya és sebessége;
- az előtérváltás animációjának időzítése;
- a részablak bezárásakor visszaálló fókuszsorrend.

## 9. Bal oldali főmenü szélessége

- A jelenlegi bal oldali menüsávot a későbbi megvalósításkor keskenyebbre kell
  venni.
- Az ikonok, pontok és magyar feliratok olvashatósága nem sérülhet.
- A felszabaduló szélességet teljes egészében a középső ablakos munkatér kapja.
- A pontos méretet a középső ablakpaklival együtt kell vizuálisan beállítani.

## 10. Egyedi munkatérnézetek

- Szükséges egy külön munkatérkezelő ablak vagy oldalnézet.
- Egy munkatér saját nyitott ablakokat, azok sorrendjét, méretét, helyét és
  elrendezését őrzi meg.
- Több önálló munkatér hozható létre és váltható, a macOS külön asztalaihoz
  hasonlóan.
- A munkatérváltás nem zárja be és nem keveri össze a másik munkatér ablakait.
- A munkaterek elnevezhetők, menthetők és később ugyanabban az állapotban
  visszaállíthatók.
- Minden munkatérnézeten diszkrét, állandó jelzés mutatja, ha másik munkatér is
  nyitva van.
- A jelzésből látható a nyitott munkaterek száma és az aktív munkatér helye;
  később közvetlen munkatérváltási vezérlőként is működhet.
- A nyitott képernyő-munkaterek a már meghatározott kazettás logikával, a jobb
  oldalon jelennek meg.
- A kazettasor például: `Főoldal`, `Munkatér 1`, `Munkatér 2` és további
  elnevezett munkaterek.
- A munkatér-kazetta kiválasztása a teljes képernyő munkakörnyezetét váltja,
  nem csupán egy középső tartalmi ablakot hoz előtérbe.
- A munkatér-kazettákat vizuálisan és állapotkezelésben is egyértelműen el kell
  különíteni a főmenühöz tartozó ablak-kazettáktól.
- Egy munkatérre integrált programok, agentek, fájlkezelő felületek, közösségi
  médiafelületek és más támogatott eszközök vagy tartalmak helyezhetők el.
- Ugyanitt megnyithatók és olvashatók a rendszer naplói, fájljai, tudástára,
  memóriája, bizonyítékai és más belső információs nézetei.
- Ezek egy munkatérben tetszőlegesen kombinálhatók és a feladathoz igazodó
  elrendezésben menthetők.
- Minden elhelyezett elem a saját integrációs, jogosultsági és biztonsági
  szerződése szerint működik; a munkatér csak a megjelenést és az elrendezést
  fogja össze.
- A megjeleníthetőség nem jelent automatikus módosítási jogosultságot: az
  olvasás, szerkesztés és műveletvégzés külön engedélyekhez kötött.
- A munkatérkezelő pontos megjelenése és helye még tisztázandó.

## 11. Munkafelületek főmenüpont

- A bal oldali főmenüben külön `Munkafelületek` pont jelenik meg.
- Ez nem másolja le a munkafelületeket, hanem központi áttekintő- és
  kezelőnézetet biztosít.
- Megmutatja az aktív és mentett munkafelületeket, valamint a rajtuk elhelyezett
  ablakokat.
- Innen egy munkafelület megnyitható, aktiválható, átnevezhető és kezelhető.
- A felsorolt ablakok innen is megnyithatók, illetve másik munkafelületre
  helyezhetők át.

### Szerepek elkülönítése

- A jobb oldali munkatér-kazetták gyors munkatérváltásra szolgálnak.
- A `Munkafelületek` főmenüpont részletes áttekintésre és kezelésre szolgál.
- Minden ablak saját vezérlőjében elérhető a `Hozzáadás munkafelülethez`, az
  `Áthelyezés munkafelületre` és az `Eltávolítás a munkafelületről` művelet.
- Ugyanaz az információ csak a feladatához szükséges részletességgel jelenik
  meg, így a rendszer nem hoz létre párhuzamos navigációt.

## 12. Kommunikációs energiagömb és beszélgetési napló

- A kezdőképernyő közepén animált energiahalmaz vagy energiagömb jelenhet meg
  Alíz kommunikációs jelenlétének vizuális középpontjaként.
- A gömb állapota reagálhat a hallgatásra, beszédre, értelmezésre,
  válaszadásra, engedélykérésre és hibára.
- A gömb nem helyettesíti a szöveges beszélgetést: a chat továbbra is pontos,
  ellenőrizhető és görgethető kommunikációs felület marad.
- Minden résztvevő felismert beszéde névvel elkülönítve jelenik meg.
- Szükség esetén külön látható a felismert szöveg, annak értelmezett jelentése
  és a felismerés bizonyossága; a bizonytalan rész javítható vagy
  megerősíthető.
- Alíz válasza egyszerre lehet hallható és olvasható.

### Rövid távú memória

- A beszélgetés naplója a rövid távú memóriába kerül.
- Egy bejegyzés tartalmazhatja a résztvevőt, időpontot, felismert szöveget,
  értelmezett jelentést, bizonyosságot, kapcsolódó munkateret vagy feladatot,
  Alíz válaszát és az esetleges műveleteket.
- A nyers hang alapértelmezetten nem kerül tartós tárolásra.
- A rövid távú memória meghatározott idő után törölhető vagy tömöríthető.
- Hosszú távú memóriába csak indokolt, engedélyezett és forrással jelölt
  tartalom kerülhet.

## 13. A bal oldali főmenü becsukása

**Megvalósítás:** beépítve az elfogadott `checkpoints/01-background/` rétegbe.

- Nyitott állapotban az aktív, arany-sárga középpontból balra mutató nyíl
  indítja a főmenü becsukását.
- Becsukott állapotban a teljes menüsáv eltűnik, és csak az arany-sárga pont
  marad látható.
- Ha a kurzor a megmaradó pontra ér, megjelenik a `Főmenü` felirat.
- Ugyanekkor a pontból kiinduló, jobbra mutató nyíl jelzi a visszanyitást.
- A becsukás célja a középső munkatér szélesítése; az aktív menüpont és a
  megnyitott ablakok állapota közben nem változhat.
