# Asset- és licencmanifest

## Aktív assetek

| Fájl | Szerep | Eredet | Licenc/kezelés |
| --- | --- | --- | --- |
| `Blender/renders/resolution-gates-v22/quiet_fhd_live_v22.png` | A személyesen elfogadott v22 fényforma közvetlen vizuális alapja a Mac HTML/Canvas prototípusban | ALL-is-One saját Quiet Intelligence render | projektbelső asset |
| `quiet-intelligence-dashboard-static-v2.png` | A teljes Quiet conceptkompozíció sötét, statikus háttér- és formai referenciarétege; nem az aktív menüfények forrása | ALL-is-One saját vizuális csomag | projektbelső asset |
| `quiet-refraction-data.js` | A v22/v26 bináris részecskemezők generált, `file://`-biztos böngészős csomagja; aktív központi, Widget- és v18p5 menüforrás a v22 mező, a v26 adatok technikai kompatibilitásként maradnak | `scripts/build-web-refraction-data.mjs` reprodukálható kimenete | projektbelső generált asset |
| `scripts/build-web-refraction-data.mjs` | A kanonikus v22 és a történeti v26 mezők determinisztikus webes csomagolója; a v26 mezőket megőrzi, de az aktív v18p5 menü- és Widget-megjelenés v22-forrású | ALL-is-One saját buildscript | projektbelső forrás |
| `quiet-intelligence.tokens.json` | vizuális tokenforrás | ALL-is-One saját specifikáció | projektbelső dokumentum |

## Nem aktív referenciák

A témamappában lévő további PNG-k tervezési referenciák. A prototípus futás
közben nem tölti be őket. A mobil- és tablet-képek archivált kutatási anyagok,
nem implementációs célok.

## Ismert assethiány

A Mac-prototípus a személyesen elfogadott v22 Full HD rendert érintetlenül,
közvetlen forrásként használja. A reaktív központi, navigációs és Widget
Canvas-rétegek nem futás közben olvassák vissza a képeket: az előre generált
`quiet-refraction-data.js` adatot használják. V18p5-ben az aktív navigáció is a
v22 elfogadott részecskemezőből képzett irányított fényrést kapja; a v26 oldal-
és alsó mezők technikai kompatibilitási adatként maradnak, de nem aktív
menüforrások. A menümezők ugyanazt a rétegsorrendet kapják, mint az identitás:
folytonos concept-textúra, széles fényudvar, éles anyag/fénytörési mag és külön
reaktív részecske-mikrostruktúra.
Ez Safari `file://` megnyitáskor sem igényel CORS-érzékeny Canvas-pixelolvasást.
Technikai HTML/Canvas-kapcsolat, nem a v22 vagy v26 Blender master módosítása,
és még nem személyesen elfogadott teljes Visual World.

V18p4-től a fejléc-, panel- és visszahozó Widget-embléma tényleges képi
megjelenése ugyanazt a szöveg nélküli v22 renderforrást használja. A korábbi
örökölt CSS-kivágás nem alakíthatja át generikus jellé. A Widget-feliratok nem
képi assetek, hanem külön lokalizálható, akadálymentes HTML-szövegek.

Külső asset, stock kép, webfont vagy harmadik féltől származó ikon nem került a
prototípusba.

## Elfogadási és felbontási igazság — v18p5

- `PERSONALLY_ACCEPTED_REUSED`: a v22 Blender master és a
  `quiet_fhd_live_v22.png` 1920×1080, illetve a 3840×2160 quality-gate render.
- `TECHNICAL_ONLY`: a v26 marker master, bináris markermezők és 1920×1080
  kompozíciós renderek.
- `REJECTED`: a v17 aktív Widget-emblémaként használt, beégetett szöveget is
  tartalmazó `top_widget` képrészlet, valamint a v18p3 teljes Widgeten még
  megjelenő generikus háromágú CSS-kivágás.
- `PERSONALLY_ACCEPTED`: a v18p4 fejléc-, teljes és visszahozó
  Widget-identitásjel, valamint a teljes elrejtés javított állapota. Mindhárom
  jel az örökölt kivágás nélkül megjelenített v22 sziluettet használja.
- `NEW_PENDING_REVIEW`: a v18p5 v22-alapú irányított menüfényei, a nem
  jóváhagyott mozgás és a teljes Visual World.

A v26 markerkompozíció 1920×1080, de az oldalforrás aktív ROI-ja 29×214, az
alsó forrásoké körülbelül 70×30/74×30/72×30 pixel. Ezeket a runtime a tényleges
CSS-méret és legfeljebb 2× eszközpixelsűrűség szerint rajzolja. Ez nem hoz
létre új részletet, ezért önálló Full HD menüassetet nem állítunk. A v18p5
runtime nem ezeket nagyítja aktív menüfényként, hanem a valódi Full HD és 4K
renderkapuval rendelkező v22 mezőt irányítja át függőleges/vízszintes
fényréssé. Ez továbbra sem külön Full HD menümaster.

V18p4 nem módosított Blender-fájlt, nem csomagolt külső assetet, és nem írt be
platformfüggő abszolút assetútvonalat.

## v18p6 runtime-fényforrás

A v18p6 nem ad hozzá külső vagy új Blender-assetet. A meglévő, személyesen
elfogadott v22 részecskemezőből 2048 mintás, simított irányprofil készül; a
felületi és menüfény folytonos `Path2D` vonalrétegekkel, legalább 2×
célraszteren jelenik meg. Ez a v18p5 pixeles köztes rajzolás technikai
leváltása, nem önálló Full HD menümaster és még nem személyesen elfogadott új
vizuális asset.

A v18p8 szintén nem ad hozzá új képi vagy külső assetet. A tartós Quiet világ
fölött rétegződő PREVIEW ablakok a meglévő v22-alapú folytonos Canvas-
fényrést használják; a felirat külön élő HU/EN HTML-szöveg.
