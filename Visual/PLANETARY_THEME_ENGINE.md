# ALL-is-One Planetary Theme Engine

**Állapot:** hosszabb távú vizuális koncepció  
**Hatókör:** platformfüggetlen Dashboard, widgetek és natív alkalmazáshéjak  
**Core-kapcsolat:** nem szükséges a vizuális Preview elkészítéséhez

## Megvalósítási állapot

Az első ikonhű Föld-alaptéma Preview elkészült. Tartalmaz:

- az eredeti ALL-is-One ikon grafikus Föld-textúráját;
- az ikon kék–zöld–arany hálózati, csillag- és neonfény-világát;
- finom lélegző fény- és mélységreakciót;
- külön maszkolt, az eredeti textúrából származó aranygyűrű-réteget;
- működés közbeni lassú gyűrűpulzust;
- beszédállapotban intenzívebb, hangenergiát előkészítő gyűrűreakciót;
- külön animált digitális fénycsomópontokat;
- csökkentett mozgás támogatását.

Az ikon a vizuális master és minden későbbi bolygó-, widget- vagy Dashboard-
változat kiindulópontja. Ez továbbra is vizuális Preview, nem használ élő
hálózati vagy Core-adatot.

### WebGL 3D alap

Az ikonhű vizuális master alatt elkészült a ténylegesen animálható WebGL-alap:

- 360°-os, NASA Blue Marble-alapú gömbtextúra;
- külön shaderes óceán-, szárazföld-, városfény- és atmoszférakezelés;
- a gömb felszínével együtt forgó háromszögháló és csomópontok;
- önálló, teljes 3D aranygyűrű;
- a Föld előtt és mögött helyesen takart gyűrűszakaszok;
- külön Föld- és gyűrűsebesség;
- beszédállapotban hullámzó és fényerőre reagáló gyűrű;
- csökkentett mozgású statikus változat.

A következő vizuális finomítás célja nem új kompozíció létrehozása, hanem a
shader, a gyűrű anyaga és a hálózat további közelítése az eredeti ikon
fénykezeléséhez.

## Cél

Az ALL-is-One témái ne egyszerű színcserék legyenek. A Naprendszer égitestjei
önálló vizuális személyiséget, mozgásnyelvet, fényviszonyokat és felületi
sűrűséget adjanak a teljes élménynek.

A Föld marad az ALL-is-One alapértelmezett és elsődleges márkaidentitása. A
többi bolygótéma választható vizuális világ, amely nem változtatja meg a Core
működését, jogosultságait vagy döntéseit.

A témarendszer nem áll meg a bolygók egyszerű átszínezésénél. A Naprendszer
önálló, következő teljes témacsalád lehet; később további sci-fi, fantasy,
történelmi vagy teljesen személyes univerzumok is ugyanebbe a Theme Package
szerződésbe illeszthetők. A látványminőség ezeknél is azonos termékkövetelmény.
Ismert filmes vagy játékvilágok csak inspirációt adhatnak saját, eredeti
témához, kivéve ha a márka- és assethasználathoz megfelelő jogosultság van.

## Javasolt bolygótémák

| Téma | Karakter | Alapszínek | Mozgás és felületi viselkedés |
| --- | --- | --- | --- |
| Nap | aktív, nagy energiájú | fehér, arany, narancs | sugárzó fény, erősebb pulzálás, nagy kontraszt |
| Merkúr | gyors, precíz, minimalista | grafit, ezüst, hideg fehér | rövid átmenetek, kevés köd, feszes elrendezés |
| Vénusz | meleg, elegáns, atmoszferikus | arany, borostyán, krém | lassú ködfény, lágy üvegfelületek |
| Föld | kiegyensúlyozott alapidentitás | kék, zöld, arany | természetes ritmus, hálózatok és intelligenciagyűrű |
| Mars | energikus, technikai, Gamer | vörös, réz, narancs | gyorsabb reakciók, kontrasztos panelek |
| Jupiter | monumentális, információgazdag | barna, krém, arany, vörös | örvénylő háttér, nagyobb vizuális tömeg |
| Szaturnusz | prémium, rendezett, elegáns | arany, homok, mélykék | hangsúlyos gyűrűk, finom és lassú mozgás |
| Uránusz | tiszta, futurisztikus | világos cián, jégkék, fehér | lebegő panelek, hűvös fények |
| Neptunusz | nyugodt, fókuszált | mélykék, indigó, cián | lassú hullámzás, csökkentett vizuális zaj |
| Plútó | sötét, kompakt, diagnosztikai | grafit, ibolya, jégszürke | visszafogott fény, nagy információs kontraszt |

## A Theme Engine által vezérelt rétegek

- elsődleges, másodlagos és állapotszínek;
- háttér, csillagmező, atmoszféra és köd;
- központi bolygó vagy vizuális mag;
- gyűrűk, pályák, hálózatok és részecskék;
- üvegfelületek, keretek és fényudvarok;
- tipográfiai karakter és információs sűrűség;
- animációs sebesség, rugalmasság és pulzálás;
- beszéd- és hangreakció;
- widgetek megjelenése;
- navigáció, fókusz és kijelölés;
- rendszerállapotok hozzáférhető megkülönböztetése.

## Teljes spektrumú személyre szabás

A bolygótémák mellett a felhasználó teljes spektrumon hozhat létre egyedi
változatokat:

- elsődleges szín;
- másodlagos szín;
- kiemelő- és gyűrűszín;
- háttérfény és panelárnyalat;
- siker, figyelmeztetés, korlátozás és hiba állapotszín;
- fényerő, telítettség és kontraszt;
- animációs intenzitás;
- atmoszféra- és részecskesűrűség.

Az állapotszínek jelentése nem veszhet el témaváltáskor. Minden állapothoz
szöveg, forma vagy piktogram is tartozik; a szín önmagában nem lehet az egyetlen
jelzés.

## Témaváltozatok

Minden téma támogathat:

- nappali és éjszakai változatot;
- nagy kontrasztú módot;
- színtévesztés-biztos palettát;
- csökkentett mozgású változatot;
- energiatakarékos vizuális módot;
- Általános, Gamer és Fejlesztő elrendezési profilt.

## Dinamikus univerzum

Opcionálisan a téma finoman reagálhat:

- napszakra;
- készenlét, munka, beszéd, alvás és hiba állapotra;
- rendszerterhelésre;
- fókusz- vagy prezentációs módra;
- a felhasználó által választott hangprofilra.

A dinamikus változás mindig kikapcsolható, intenzitása állítható, és
csökkentett mozgás esetén statikus alternatívát kap.

## Platformfüggetlen témaszerződés

```text
Theme Definition
├── metadata
├── semantic color tokens
├── surface and typography tokens
├── planet and orbit parameters
├── motion profile
├── audio-reactive profile
├── accessibility variants
└── widget and shell variants
```

A Dashboard, a lebegő widget, a macOS/Windows/Linux héj és a későbbi mobil
kliens ugyanazt a szemantikus témaszerződést használja. Platformonként csak a
megjelenítő adapter különbözik.

A téma vizuális forrásigazsága szerkeszthető 2D és 3D masterből készül. A
panelek és komponensek Figma-specifikációt, a jelenet Blender-mastert és
verziózott glTF/GLB futtatási exportot kap. A részletes eszköz- és minőségi
kapu: `DASHBOARD_PRODUCTION_PIPELINE.md`.

A Föld téma teljes Dashboard-palettáját, felületi anyagait, komponensszabályait
és az `ALL is One` wordmark kezelését az `EARTH_THEME_DESIGN_SYSTEM.md`
rögzíti.

## Személyes témák

A felhasználó:

- létrehozhat saját témát;
- kiindulhat egy bolygótémából;
- valós időben előnézheti a módosításokat;
- mentheti és elnevezheti a változatokat;
- exportálhatja vagy importálhatja a platformfüggetlen témaleírást;
- bármikor visszatérhet a gyári Föld témához.

## Biztonsági és termékhatár

A téma kizárólag megjelenítési réteg. Nem módosíthat:

- Core-döntést;
- jogosultságot vagy Policy-t;
- adatforrás-hitelességet;
- `LIVE`, `PREVIEW`, `VISION`, `UNKNOWN`, `RESTRICTED` vagy `ERROR` jelentést;
- veszélyes művelet következményét vagy jóváhagyási igényét.

## Javasolt vizuális fejlesztési sorrend

1. szemantikus szín- és mozgástokenek;
2. professzionális Föld téma;
3. teljes spektrumú Theme Lab;
4. Szaturnusz, Mars és Neptunusz mint első alternatív témák;
5. akadálymentes és csökkentett mozgású változatok;
6. személyes témák mentése és exportálása;
7. további naprendszer-témák;
8. natív és mobil héjak témaszinkronja.

## Föld téma – rögzített vizuális alap

Az alap Föld téma mestervizuálja az `ALL-is-One-icon-v2.png`. A Dashboard
földgömbje nem közelítő színkezelést használ, hanem az ikonból származtatott,
teljes 360°-os, 2:1 képarányú textúrát:

`Dashboard/public/earth/all-is-one-world-360.png`

A WebGL-réteg ezt a textúrát valódi gömbgeometrián forgatja. A hálózat, a
fénypontok, a cián atmoszféra és az arany térháló-gyűrű külön 3D réteg, ezért
állapot szerint animálható. A kompozíció alapnézete Európa–Afrika, az ikon
nézőpontjához igazítva. A gyűrű teljes szélességében látható, az ikonéval
egyező irányba dől, elülső íve pedig a gömb alsó felén halad át.

Az alap téma vizuális egyezése termékkövetelmény: a későbbi optimalizálás nem
cserélheti le egyszerű, generikus földgömbre vagy pusztán átszínezett
műholdképre.

### Eredeti aranygyűrű

A gyűrű vizuális mestere közvetlenül az ikonból izolált és a takart részeken
kiegészített referencia-asset:

`Dashboard/public/ring/all-is-one-orbit-v1.png`

A valódi 3D szalag körbeforgatható, ikonból származtatott anyagtextúrája:

`Dashboard/public/ring/all-is-one-ring-strip-original-v4.png`

A korábbi két síkbeli képréteges maszkolás megszűnt, mert forgás közben hibás
elülső–hátsó takarást okozott. A Dashboard most vastagsággal rendelkező, zárt
3D szalaggeometriát használ, így a WebGL mélységi puffere minden szögnél
fizikailag helyesen dönti el, mi látható a Föld előtt és mögött.

Működés közben a gyűrű ikonból származó dőlésszöge rögzített. A gyűrű nem
precesszál és nem fordul glóriaszerű nézetbe; a fekete–arany hálótextúra fut
körbe a saját síkjában, a Földdel ellentétes irányban. Beszéd közben a mozgás
felgyorsul, a szalag pedig hangvezérelt, szinuszos felületi hullámot kaphat.
Készenlétben minden mozgás megáll.

Az alaparányokat az ikon határozza meg: a gyűrű külső átmérője a gömb
átmérőjének megközelítőleg `1,32×`-ese. A szalag síkbeli szélessége visszafogott,
a síkra merőleges anyagvastagsága viszont karikagyűrű-szerű tömeget ad. A gyűrű
ellentétes forgásának szögsebessége abszolút értékben megegyezik a Földével; a
felületi textúra körbefutása ugyanehhez az időalaphoz szinkronizált.

A végleges keresztmetszet folyamatos ovális profil. Nincs külön lapos fedőfelület,
függőleges oldalfal vagy ráhelyezett Torus-fényperem. Az ikonból származtatott
fekete–arany hálóanyag a teljes domború külső és belső felületen folytonosan fut
körbe.

A finomított profil radiális, középpont felé mutató félvastagsága `0,04`, míg
a gyűrű síkjára merőleges félvastagsága `0,205` 3D egység. A korábbi
háromszoros profil az ikonhoz képest túl testesnek bizonyult, ezért a végleges
alap közelebb került a 2,5-szeres lépcsőhöz. A már megdöntött gyűrű teljes
vetülete `0,22` radiános pozitív képsíkbeli fordítást kap, így bal alsó
irányból jobb felső irányba emelkedik, a mestervizuállal egyezően.

A használt gyűrűanyag nem újragenerált mintázat. Az izolált ikon-gyűrű tiszta
elülső felületének tényleges képpontjaiból, az ellipszis helyi normálisai mentén
perspektívakorrekcióval kiterített, ismételhető textúra. A 3D UV-kiosztás a
szalag valódi keresztirányát követi, ezért a háromszögháló és a csomópontok nem
nyúlnak függőleges fénycsíkokká:

`Dashboard/public/ring/all-is-one-ring-strip-original-v4.png`
