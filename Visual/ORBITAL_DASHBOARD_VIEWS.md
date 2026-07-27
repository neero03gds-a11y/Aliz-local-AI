# ALL-is-One Dashboard – választható nézetek

## 1. Klasszikus Dashboard

- Megmarad a jelenlegi kártyás kezelőfelület.
- Tartalmazza a központi Föld–gyűrű állapotvizualizációt, a gyors chatet,
  az állapotváltókat és a rendszerkártyákat.
- Elsődleges szerepe a részletes kezelés és az adatok áttekintése.

## 2. Orbitális rendszertér

- A fejléc alatt kizárólag az ALL-is-One vizuális rendszertér jelenik meg.
- A Föld a korábbi megjelenített méret kétharmada.
- A Föld a teljes ALL-is-One rendszer és a Core belépési pontja.
- A Hold a memória, tudás és tárhely összefogott csomópontja.
- A műholdak a képességcsoportokat jelölik: Agentek, AI, Biztonság,
  Képességek, Platform és Eszközök.
- Az objektumok mozgása állapotjelzés, nem öncélú dekoráció.
- Rámutatáskor a kiegészítő mozgás megáll az olvashatóság érdekében.

## Globális oldalsáv

- Minden Dashboard-nézetben elérhető.
- Teljesen becsukható a bal képernyőszél mögé.
- Becsukott állapotban csak egy keskeny nyitófül marad, ezért az oldalsáv
  egyetlen pixelnyi tartós munkaterületet sem foglal.
- A rajzszög vezérlővel nyitott állapotban rögzíthető.

## Arányelv

- A központi Föld nem töltheti ki a teljes munkaterületet.
- A Hold megjelenített átmérője a Föld átmérőjének megközelítőleg 25–27%-a.
- A műholdak vizuálisan a Holdnál kisebbek, a feliratok pedig nem fedhetik
  a Föld–gyűrű grafikát.
- A pályák a hierarchiát mutatják, nem valós csillagászati távolságot.

## Orbitális állapotok

- **Készenlét:** minden mozgás megáll; a rendszer színei halvány,
  enyhén szürkített állapotba kerülnek.
- **Folyamat:** a Föld, a gyűrű, a Hold és a képességobjektumok mozognak.
- **Beszéd:** a gyűrű hangreakciós alakváltozást kap; a képességobjektumok
  aktivitása intenzívebb.
- **Zárolva:** a biztonsági gyűrű arany–vörös jelzést kap.

## Widget

- Alapállapotban kizárólag az eredeti ikon képi világából származó,
  kisméretű Föld–gyűrű vizuál látható.
- A kezelőszervek csak rámutatáskor jelennek meg.
- Rámutatáskor rövid funkcióleírás jelzi a Dashboard-megnyitást,
  az áthelyezést és a gyorsmenüt.

## Orbitális lebegő munkatér

Az orbitális nézet nem csupán állapottérkép, hanem a teljes Dashboard
navigációs és vezérlési kiindulópontja.

```text
Orbitális nézet
      ↓ kattintás Földre / Holdra / gyűrűre / műholdra / siklóra
Témához kötött lebegő ablak
      ↓
Részletes információk, listák, beállítások és jóváhagyások
```

Az orbitális objektum közvetlenül nem hajt végre érzékeny műveletet. Megnyitja
a hozzá tartozó részletes statikus kezelőfelületet egy lebegő ablakban, miközben
az orbitális rendszerkép a háttérben látható és élő marad.

### Objektumok és munkafelületek

- **Föld:** teljes rendszerállapot, Core, identitás, aktív munkamenet,
  feladatok és koordináció.
- **Gyűrű:** Security, Policy, Trust, integritás, adatküldési szabályok és
  jóváhagyások.
- **Hold:** Context, memória, tudásbázisok, dokumentumok, tárhely, mentések
  és helyreállítás.
- **AI-műhold:** helyi és távoli providerek, modellek, elérhetőség és adatút.
- **Platform-műhold:** macOS, Windows és Linux adapterek, valamint natív
  képességek.
- **Skills-műhold:** elérhető és hiányzó felhasználói képességek.
- **Integráció-műhold:** észlelt, kezelhető és nem támogatott alkalmazások.
- **Monitorok-műhold:** CPU, memória, tárhely, hálózat, folyamatok,
  kapcsolatok és figyelmeztetések.
- **Feladatok-műhold:** aktív, várakozó, szüneteltetett, lezárt és sikertelen
  feladatok.
- **Eszközök-műhold:** helyi és későbbi távoli gépek, telefonok és kapcsolatok.
- **Kommunikáció-műhold:** chat, hang és későbbi gépek közötti csatornák.
- **Sikló:** az adott aktív esemény, művelet, riasztás vagy jóváhagyás részlete.

### Lebegő ablak kötelező vezérlői

- bezárás;
- visszatérés a részletekből;
- mozgatás és átméretezés;
- rögzítés a képernyő szélére;
- widgetté alakítás;
- teljes statikus nézetté nyitás;
- egyértelmű eredet- és állapotjelölés;
- a Core által előkészített, látható jóváhagyási út.

Az ablakok eredetjelölése:

```text
LIVE
PREVIEW
VISION
UNKNOWN
RESTRICTED
ERROR
```

Több lebegő ablak később egymás mellett is használható. Az orbitális háttér
eközben folyamatosan megőrzi és megjeleníti a teljes rendszer aktuális állapotát.

## Állandó műhold és esemény-sikló szabály

- A műholdak tartós rendszerterületeket jelölnek és mindig megtalálhatók.
- A siklók csak valós vagy szimulált aktív esemény idején jelennek meg.
- Az esemény lezárulásakor a sikló eltűnik.
- Az esemény eredménye az Aktivitás, Feladatok vagy Jóváhagyások felületén
  visszakereshető marad.

Példa siklóútvonalak:

```text
AI-kérés:    Kommunikáció / AI → Föld
Jóváhagyás:  Föld → Gyűrű
Fájlművelet: Föld → Integrációk → Platform
Mentés:      Föld → Hold
Riasztás:    Monitorok → Föld
```

## Fejlesztési sorrend

1. A Dashboard alap vizuális rendszerének véglegesítése.
2. Az orbitális kompozíció, objektumarányok, textúrák és animációk lezárása.
3. A klasszikus és orbitális nézet közös vizuális nyelvének egységesítése.
4. A lebegőablak-rendszer vizuális prototípusa.
5. Navigáció és ablakkezelés bekötése.
6. Core Gateway és hiteles élő adatok csatlakoztatása egy későbbi szakaszban.

Amíg az első három pont nincs vizuálisan lezárva, a lebegő ablakok teljes
funkcionális kiépítése nem elsődleges feladat.
