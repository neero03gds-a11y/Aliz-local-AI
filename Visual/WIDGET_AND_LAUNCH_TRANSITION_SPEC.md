# ALL-is-One Widget and Launch Transition

## Alapelv

Az alkalmazásikon, az `ALL is One` wordmark, a kompakt asztali widget és a
Dashboard központi Földje ugyanannak az identitásnak különböző méretű állapota.
A widget és az indítási vizuál nem használhat külön, generikus vagy
leegyszerűsített földgömbgrafikát.

A vizuális mester minden felületen:

- a végleges ALL-is-One Föld-textúra;
- a végleges arany intelligenciagyűrű;
- az elfogadott gyűrűdőlés és takarás;
- azonos cián atmoszféra, arany fény és hálózati karakter;
- az Earth Theme Design System szín- és fényhierarchiája.

## Kompakt asztali widget

### Méret és képernyőhasználat

- alapértelmezett vizuális átmérő: körülbelül `128 px`;
- választható kompakt méret: `96 px`;
- választható részletes méret: `160 px`;
- a teljes gyűrű minden méretben a widget határán belül marad;
- nincs állandó nagy háttérpanel vagy fölösleges üres terület;
- a widget a kijelző széléhez illeszthető és áthelyezhető;
- a gyorsmenü csak explicit kattintásra jelenik meg.

Az alap widget kizárólag a Föld–gyűrű vizuált és a szükséges állapotjelzést
mutatja. Feliratok, rendszeradatok és menük alaphelyzetben nem növelhetik a
helyigényét.

### Vizuális hűség kis méretben

A widget ugyanazokat a végleges textúrákat és fényarányokat használja, mint a
Dashboard. Teljesítmény miatt alkalmazható részletességi szint, de nem változhat
meg a karaktere.

Kis méretben:

- a kontinensek és fő fényhálózat felismerhető marad;
- az atmoszféra pereme kissé optikailag erősíthető;
- a gyűrű arany pereme és fő csomópontjai tiszták maradnak;
- a túl finom háló ritkítható, hogy ne mosódjon össze;
- a fekete–arany gyűrűtest nem válhat egyszínű sárga ellipszissé;
- a Föld és a gyűrű közötti elülső–hátsó takarás megmarad.

### Állapotjelzés

#### Statikus / Készenlét

- a Föld és a gyűrű mozgása áll;
- nagyon lassú, alacsony intenzitású fénylélegzés jelezheti az elérhetőséget;
- nincs adatáramlást utánzó folyamatos fény;
- a megnyitott leírás egyértelműen `Készenlét` állapotot mutat.

#### Működő / Folyamatban

- a Föld a végleges Dashboard-vizuállal megegyezően lassan forog;
- az aranygyűrű a már elfogadott módon, a saját síkjában és ellenkező irányban mozog;
- a hálózati csomópontok finoman pulzálnak;
- a fényerő érzékelhetően aktívabb, de kis méretben sem villog;
- az állapot jelentése: az ALL-is-One ténylegesen feldolgoz vagy feladatot végez.

#### Beszélő / Beszéd

- a Föld megtartja a működési mozgását;
- az aranygyűrű a hang energiájára reagáló vizuális hullámot kap;
- halk hangnál finom, hangsúlynál erősebb arany reakció jelenik meg;
- beszédszünetben a gyűrű fokozatosan visszasimul;
- a vizuális reakció nem lehet előre rögzített díszanimáció, ha a valós
  hangamplitúdó rendelkezésre áll.

#### További jelzések

- `Jóváhagyásra vár`: kis arany jelzőpont vagy rövid fényimpulzus.
- `Korlátozott`: tompított fény és szöveges magyarázat a megnyitott menüben.
- `Hiba`: kisméretű vörös állapotjel, agresszív villogás nélkül.

Új mozgásmintát a widget kedvéért nem hozunk létre. A mozgás a Dashboard
központi vizuáljának állapotát követi.

Az állapotváltás rövid, folyamatos átmenet legyen; a grafika ne villanjon,
ne töltődjön újra és ne cserélődjön le másik képre. A három fő állapot
billentyűzettel és kisegítő technológiával is lekérdezhető legyen.

## Indítási vizuál újratervezése

### Követelmény

A jelenlegi egyszerű Preview-indítás csak technikai prototípus. A végleges
átmenetnek ugyanazt a professzionális Föld–gyűrű grafikát és wordmarkot kell
használnia, amely a Dashboardon és a widgetben is megjelenik.

### Vizuális folyamat

1. Az alkalmazásikon finom cián–arany peremfénnyel visszajelez a kattintásra.
2. Megjelenik az Earth Theme szerint megrajzolt `ALL is One` wordmark:
   - cián `ALL`;
   - ragyogó arany `is`;
   - zöld `One`.
3. A `One` szó `O` betűje rövid időre kiemelkedik a szójelből.
4. Az `O` belsejében a végleges Föld első cián háló- és városfényei jelennek meg.
5. Az aranygyűrű az `O` körül rajzolódik ki, a végleges dőléssel és textúrával.
6. A teljes, végleges Föld–gyűrű egység térben kibomlik az `O` betűből.
7. A wordmark visszafogottan elhalványul vagy kompakt márkajellé rendeződik.
8. A Föld–gyűrű a képernyő szélén `96–128 px` méretű widgetként állapodik meg.
9. Dashboard-megnyitáskor ugyanez az objektum nagyul fel a központi
   rendszerképpé; nem cserélődik másik grafikára.

### Visszazárás

Dashboard → widget átmenetnél:

1. a panelek elhalványulnak vagy visszahúzódnak;
2. a központi Föld ugyanazon képernyőpozíció-folytonossággal lekicsinyedik;
3. a végleges grafika a kiválasztott képernyőszélhez rendeződik;
4. a widget újrarajzolás vagy képcsere nélkül folytatja az állapotjelzést.

A teljes ikonba történő visszazárás csak alkalmazáskilépésnél vagy külön
felhasználói kérésre szükséges.

## Technikai vizuális elv

- Dashboard és widget lehetőleg ugyanazt a vizuális komponenst használja.
- A méretváltás részletességi szintet és renderfelbontást módosít, identitást nem.
- A textúrákat nem helyettesíti CSS-ből rajzolt egyszerű gömb.
- Az indítás során nincs észrevehető váltás raszterikon, Preview-gömb és
  végleges WebGL-grafika között.
- A nagy felbontású kijelzőkön a widget éles marad.
- Energiatakarékos és csökkentett mozgású módban statikus, de vizuálisan azonos
  változat használható.

## Elfogadási feltételek

- A widget első pillantásra ugyanaz az ALL-is-One Föld, mint a Dashboardon.
- A statikus, működő és beszélő állapot vizuálisan egyértelműen megkülönböztethető.
- Alapméretben nem foglal indokolatlanul nagy képernyőterületet.
- A teljes aranygyűrű látható, nem lóg ki és nem vágódik le.
- A kontinensek, a cián atmoszféra és az arany háló kis méretben sem mosódik össze.
- Az indítási átmenetben nincs generikus vagy ideiglenes földgömb.
- Az `O` → Föld–gyűrű átalakulás folytonos és visszafordítható.
- A Dashboard → widget átmenet ugyanazt a grafikai objektumot őrzi meg.
- A csökkentett mozgású változat rövid áttűnéssel ugyanazt a logikai sorrendet követi.
