# Quiet Intelligence — teljes Dashboard téma

Ez a téma a `../GLOBAL_THEME_SHELL_SPEC.md` közös információs, interakciós és
ablakkezelési szerződését követi.

## Cél

A Quiet Intelligence az ALL-is-One nyugodt, mindennapi felülete. Nem hagyományos
adminisztrációs Dashboard: a felület alapállapotban visszahúzódik, és csak a
felhasználói szándékhoz vagy rendszereseményhez szükséges információt mutatja.

## Vizuális alapelvek

- Közel fekete háttér, nagy negatív tér.
- Meleg elefántcsont és visszafogott arany jelöli a fókuszt.
- Halvány cián jelöli a szerkezetet, adatkapcsolatot és helyi működést.
- Smaragdzöld csak igazolt, egészséges állapothoz használható.
- Piros kizárólag hibához, veszélyhez vagy romboló művelethez használható.
- Nincs állandó panelkeret, navigációs sín vagy gombsor.
- A munkafelületek sötétségből és fényből emelkednek ki, nem kártyaként ülnek a
  háttéren.
- A fejléc közhasznú adatai láthatók maradnak; a ritkán használt vezérlők
  optikai fénytöréssel fedik fel magukat.

## Állandó fejléc

- ALL-is-One név.
- Dátum, hőmérséklet és hely.
- Óra és helyi/online állapot.
- Tulajdonos neve és személyes menüje.
- Csendes nézet jelölése.
- Témához igazított Widget-kapcsoló.
- Minimalizálás, teljes méret és bezárás.

A fejlécnek nincs háttere vagy elválasztóvonala. A Widget és ablakkezelő jelek
alaphelyzetben visszafogottak; kurzorra rövid, meleg-fehér és cián fénytörés
fedi fel őket.

## Rejtett interakciók

- Rejtett menü helyét nem nyíl vagy gomb, hanem az él mögül kiszűrődő fény jelzi.
- Kurzor közeledésére rövid fényvillanás indul, majd a vezérlő szövege előúszik.
- A fény nem követi folyamatosan a kurzort és nem válik neon aurává.
- Billentyűzettel fókuszált elem ugyanilyen fénytörést kap.
- Csökkentett mozgás esetén a fény áttűnéssel, elmozdulás nélkül jelenik meg.

### Aktuális statikus elfogadási kapu

- A v22 személyesen elfogadott identitásalap változatlanul újrahasználandó.
- A v26 markermezők technikai kompatibilitási/történeti adatok, nem aktív és
  nem személyesen elfogadott menümasterek. A v18p6 aktív navigáció a v22
  elfogadott részecskemezőből képzett, 2048 mintás simított és folytonos
  irányprofilt használ; alacsony felbontású téglalap-textúra nem lehet aktív
  fényforrás.
- A v18p6 HTML/Canvas felület minden nem jóváhagyott mozgást `static` kapun
  tart. Animáció, reakció és hangkapcsolat csak a statikus kompozíció és a
  teljes PREVIEW-funkcióparitás személyes elfogadása után finomítható.
- A tíz fő menü fénye a tényleges HU/EN felirat geometriájából számolódik; a
  jobb oldali szöveg normál koordinátarendszerben, befelé nyílva marad.
- 150/200%-os szövegnagyításnál, minimum desktop ablakban a fő Quiet világ
  megmarad; a nyitott ablakok fedett anyaga megakadályozza, hogy a mögöttes
  ablakok szövege belekeveredjen. A kontraszt-, mozgás- és nyelvváltó vezérlő
  továbbra is elérhető marad.
- A Widget-jel a változatlan, szöveg nélküli v22 teljes sziluettje; örökölt
  CSS-kivágás nem helyettesítheti. A `Widget`, illetve
  `Quiet Intelligence` minden esetben külön, élő és lokalizálható szöveg. A
  v18p4 fejléc-, teljes és visszahozó Widget-jelet, valamint a teljes
  elrejtést Gábor 2026-08-14-én személyesen elfogadta; ez nem teljes
  témaelfogadás.
- Hagyományos keret, generikus Dashboard Shell panel vagy régi oldalsáv nem
  térhet vissza a funkciók hozzáadásakor.

## Ablakok és tiszta világ

- Minden részletes munkafelület teljesen visszacsukható a sötét vizuális térbe.
- A becsukott vagy képernyőszélre rögzített, de továbbra is aktív ablakot nem
  hagyományos tálca, ikon vagy fül jelzi.
- Az aktív ablak helyét a megfelelő képernyőél mögül kiszűrődő keskeny
  fénytörés mutatja.
- Több aktív ablak esetén különálló, visszafogott fénypontok vagy rövid
  fényrések jelennek meg ugyanazon az élen.
- A munkatér, kontextus, kereső és Widget közül mindig az utoljára pointerrel
  vagy billentyűzetfókusszal aktivált látható felület van legelöl; a sorrend
  nem lehet felülettípushoz kötött állandó érték.
- Az aktív felület bezárásakor a következő legfelső látható felület kerül előre,
  ezért egy korábban megnyitott ablak sem fedheti tartósan az újabb célfelületet.
- A központi Quiet világ, a hajtott fényforma és a fő fókuszréteg tartós
  kompozíció; megnyitott ablak nem rejtheti el őket.
- A munkatér, kontextus, kereső és Widget valódi, egymás fölé kerülő réteg.
  Az utolsó pointer- vagy billentyűzetes aktiválás kerül előre, de a többi
  látható felület nem válhat `inert`-té és nem húzódhat vissza kizárólag
  fényjelbe.
- Az ablak anyaga olvashatóan fedett, így a mögötte lévő nyitott felület
  szövege nem keveredhet bele; a fő világ az ablakokon kívüli térben látszik.
- Az állapotszín jelentést hordoz: cián = aktív vagy adatot fogad, arany =
  figyelmet vagy döntést vár, smaragd = elkészült, vörös = hiba vagy veszély.
- Kurzor vagy billentyűfókusz hatására a fényrés szélesedik, megjelenik az ablak
  neve, majd kattintásra a munkafelület ugyanabból a fénytörésből nyílik vissza.
- Bezáráskor a felület összehúzódik a saját fényjelébe; végleges bezárás után a
  fényjel is kialszik.
- Alaphelyzetben a központi vizuális világ, a hasznos fejlécadatok és a
  kommunikációs belépési pont marad látható.

## Kommunikáció

Három mód ugyanazon helyi/Core kommunikációs szerződésen:

1. Írás — gépelés és szöveges válasz.
2. Diktálás — beszéd, szerkeszthető átirat, kézi elküldés.
3. Beszélgetés — látható, szüneteltethető és leállítható hangmunkamenet.

A kommunikációs felület keret nélküli. Előzmények felfelé, fokozatosan jelennek
meg. A rendszer által javasolt kattintható szövegrész finom arany-cián
fénytörést kap.

## Hangreakciós állapotok

| Állapot | Vizuális viselkedés |
| --- | --- |
| Nyugalom | A központi forma szinte áll, peremfénye lassan lélegzik. |
| Figyelés | Finom cián fény fut a forma felhasználó felőli peremére. |
| Beszédbemenet | A hang amplitúdója és frekvenciasávjai apró fénytöréseket keltenek. |
| Feldolgozás | Meleg fény halad befelé, rétegesen, állandó forgás nélkül. |
| Válasz/beszéd | Az elefántcsont–arany peremfény a hang ritmusával formálódik. |
| Figyelmeztetés | Borostyán fény szakítja meg a nyugodt felületet. |
| Zárolás | A forma visszahúzódik, hideg szürke tónus és arany-vörös él jelenik meg. |

## Adaptív központi fényforma

### Változtathatatlan védjegyszabály

- Az eredeti, jóváhagyott hajtott-fényforma a Quiet Intelligence téma
  vizuális védjegye.
- Minden felületen ugyanaz a pontos sziluett, anyagkarakter és fényarány
  jelenik meg: hosszú sötét vízszintes ív, magas aszimmetrikus
  elefántcsont–arany csúcs és lefelé futó finom cián él.
- A forma nem rajzolható újra, nem egyszerűsíthető más szimbólummá, és nem
  cserélhető felületenként eltérő motívumra.
- Csak a mérete, elhelyezése és az aktuális állapot által vezérelt fénye,
  intenzitása vagy finom alakreakciója változhat.
- A részletes munkafelületek bal felső állapotjelzője ennek az eredeti
  motívumnak a pontosan kicsinyített változata.

- Nyugodt áttekintésben a fényforma a kompozíció nagy, központi vizuális
  identitáseleme.
- Ha a megnyitott munkafelületnek nagyobb helyre van szüksége, a forma finoman
  összehúzódik és a bal felső vizuális térbe rendeződik.
- A kisméretű állapot nem egyszerű ikon: ugyanaz a fénytörés és anyag marad,
  csak tömörebb kompozícióban.
- A kis forma továbbra is valós időben jelzi a nyugalom, figyelés,
  beszédbemenet, feldolgozás, válasz, figyelmeztetés és zárolás állapotát.
- Kurzor vagy fókusz hatására röviden megnevezheti az aktuális állapotot;
  kattintásra rendszerállapotot vagy a jelenlegi folyamat részleteit nyitja meg.
- A nagy és kis állapot közötti átmenet folyamatos morfológiai átrendeződés,
  nem hirtelen átméretezés vagy eltűnés.
- A fejléc adataival nem ütközhet: kompakt állapotban a fényforma a márkanév
  alatti vagy melletti, előre kijelölt biztonságos területre kerül.

## Quiet Intelligence Widget

- A Dashboard összecsukásakor nem a közös Föld–gyűrű kép jelenik meg, hanem a
  Quiet Intelligence saját Widget-vizuálja.
- A Widget képe a központi hajtott-fényforma kompakt, könnyen felismerhető
  változata: sötét anyag, elefántcsont–arany él és finom cián fénytörés.
- Nyugalomban a forma szinte mozdulatlan, csak nagyon lassú peremfény-légzést
  mutat.
- Figyeléskor a felhasználó felőli él cián fénnyel ébred fel.
- Feldolgozáskor meleg fény halad befelé a forma redőin.
- Beszéd közben a forma széle és fénytörése a hang ritmusára reagál.
- Figyelmeztetéskor borostyán fény, zároláskor hideg szürke felület és
  arany-vörös él jelenik meg.
- A Widgethez ugyanaz az írás–diktálás–beszélgetés sáv kapcsolható, de az
  alapállapotban rejtett marad.
- Kurzor hatására fénytörés jelzi a Dashboard megnyitását és a további
  vezérlőket; hagyományos gombsor csak kifejezett megnyitás után jelenhet meg.
- A Widget képe témán belüli asset, nem más témákból örökölt közös grafika.

## Teljes felületkészlet

1. Nyugodt áttekintés és aktuális fókusz.
2. Rendszerkép, Core és helyi állapot.
3. Feladatok és projektek.
4. Jóváhagyások és biztonsági döntések.
5. Memória, tudás és tárhely.
6. AI-szolgáltatók és adatút.
7. Képességek, integrációk, platform és monitorok.
8. Tulajdonos, munkamenet és eszközfolytonosság.
9. Megjelenés, hang és személyre szabás.

## Platformhatár

A Quiet Intelligence Visual World kizárólag macOS, Windows és Linux desktopra
készül. Mobil- és tablet-Dashboard nem készül. A korábbi mobil- és
tabletreferenciák archivált vizuális kutatási anyagok, nem implementációs
követelmények. Egy későbbi mobil távoli vezérlő külön termék és külön vizuális
szerződés.
10. Értesítések és aktivitás.
11. Írás, diktálás és folyamatos beszélgetés.
12. Widgetnézet és indítási átmenet.

## Működési szabály

A téma nem változtatja meg a Dashboard Gateway szerződését. A meglévő nézetek,
szándékok, jóváhagyási utak, ablakkezelés, widget és kommunikációs módok
ugyanazokat a funkcionális bekötéseket használják; kizárólag a megjelenés,
hierarchia és mozgásnyelv változik.
