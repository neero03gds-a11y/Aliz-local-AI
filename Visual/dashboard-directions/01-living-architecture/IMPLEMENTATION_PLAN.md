# 01 — Living Architecture — részletes megvalósítási terv

**Kanonikus vizuális alap:** `concept.png` és
`living-atrium-3d-v10-hungarian-room-signs.png`
**Jelenlegi helyes állapot:** `visual_world_prototype`
**Következő cél:** szerkeszthető, vezetett 3D Visual World-prototípus
**Végső cél:** személyesen elfogadott macOS, Windows és Linux desktop Visual
World
**Platformhatár:** nem készül mobil- vagy tablet-Dashboard és nem készül
témánkénti mobilváltozat.

## 1. Termékcél

A Living Architecture az ALL-is-One rendszerét egy vezetett, funkcionális
épületként jeleníti meg. A központi Atrium a jelenlegi munkamenet és az
ALL-is-One kommunikáció helye. A rendszerterületek szobákban, a funkciók pedig
értelmes fizikai objektumokban élnek.

A végső világ nem szabadon bejárható játék és nem hagyományos Dashboard Shell.
A felhasználó rögzített, kiszámítható kameraátmenetekkel jut az Atriumból a
helyiségekbe, majd az adott szoba fizikai tárgyaiból nyitja meg a kanonikus
funkciófelületeket.

## 2. Kanonikus forrásprioritás

Az egymásnak ellentmondó régebbi dokumentumok és képek esetén az alábbi sorrend
érvényes:

1. `concept.png` — anyag, fény, tipográfia és építészeti interfész;
2. `living-atrium-3d-v10-hungarian-room-signs.png` — végleges Atrium-kompozíció;
3. `ATRIUM_10_COMPONENT_PLAN.md` — pontosan tíz komponenscél;
4. `PHYSICAL_INTERACTION_GRAMMAR.md` — fizikai objektumból induló interakció;
5. `DATA_FLOW_LIGHT_SYSTEM.md` — épületbe integrált adatút-fény;
6. `HOLOGRAPHIC_CONVERSATION_SYSTEM.md` — egységes kommunikáció;
7. a `README.md` dokumentumban megnevezett aktív szobareferenciák;
8. a többi specifikáció csak akkor, ha nem mond ellent a fentieknek.

A korábbi Studio, Observatory, Connection Hall, Projects, Operations és Memory
szobaelrendezések nem kanonikusak, ha ellentmondanak a tízkomponenses döntésnek.

## 3. Vizuális alapelvek

### Anyagok

- közel fekete grafitkő;
- sötét fém és füstüveg;
- polírozott, de nem tükörszerű padló;
- meleg arany építészeti küszöbfény;
- cián rendszer- és adatfény;
- visszafogott smaragd igazolási jel;
- vörös csak veszélyhez, hibához vagy lezárt határhoz.

### Építészeti karakter

- monumentális, de funkcionális belső terek;
- az információ falba, asztalba, szekrénybe vagy gépbe épül;
- a feliratok követik az épület és az objektum perspektíváját;
- a világ nem kártyákból vagy lebegő panelekből épül;
- minden holografikus felületnek fizikai kibocsátója van;
- minden helyiség azonos anyag-, fény- és tipográfiai családba tartozik;
- a világ alapállapotban tiszta, nyugodt és kevéssé világító.

### Kerülendő

- szabad FPS-szerű mozgás;
- egérrel forgatható vagy húzható kamera;
- generikus lebegő menük;
- minden szobában azonos munkapanel;
- dekoratív, funkció nélküli hotspotok;
- folyamatos részecskeeső;
- állandóan futó adatfény;
- az építészeti világot eltakaró hagyományos Dashboard Shell;
- élőnek látszó, de nem valós rendszeradat.

## 4. Kanonikus épületszerkezet

Az Atriumban pontosan tíz komponenscél szerepel.

| # | Komponens | Építészeti hely |
| --- | --- | --- |
| 1 | ALL-is-One | központi Atrium-hologram |
| 2 | AI-szolgáltatók | szerverterem |
| 3 | Ügynökök | koordinációs terem |
| 4 | Képességek | képességkönyvtár |
| 5 | Rendszerkörnyezet | felső rendszergaléria |
| 6 | Eszközök | műhely |
| 7 | Automatizálás | garázs |
| 8 | Biztonság | Atrium fali széf |
| 9 | Kapcsolatok | felső kapcsolati galéria |
| 10 | Tárhely | pince |

A `FŐMENÜ` külön építészeti navigációs tér, nem tizenegyedik rendszerkomponens.

### Központi Atrium

- ALL-is-One központi jelenléte;
- Biztonság;
- általános tájékozódás;
- beszélgetés;
- környezeti funkciók;
- Főmenü elérése.

### Földszint

- Ügynökök;
- Eszközök;
- AI-szolgáltatók;
- Automatizálás.

### Felső szint

- Képességek;
- Rendszerkörnyezet;
- Kapcsolatok;
- Főmenü-galéria.

### Alsó technikai szint

- Tárhely;
- archívum;
- mentések;
- verziók;
- megőrzés;
- naplók;
- karantén;
- helyreállítási javaslatok.

## 5. Navigációs modell

### Atrium mód

- Mind a tíz komponenscél látható vagy egyértelműen felfedezhető.
- A célok helye stabil és megjegyezhető.
- Az ALL-is-One központi hologram nem takarja el a bejáratokat.
- Hover vagy billentyűfókusz csak a kiválasztott cél helyi fényét emeli meg.
- A képréteges prototípusban a teljes kép egy rögzített 16:9 síkban marad.
- A kép, maszk, felirat és hotspot ugyanazt a koordinátarendszert használja.
- Átméretezéskor nincs hover-ugrás, külön crop vagy képernyőtúlfutás.

### Helyiség megközelítése

1. A fizikai felirat vagy küszöb röviden világít.
2. Az oda vezető építészeti út egyszer végigfut.
3. A kamera rögzített pályán közelít.
4. A nézet az ajtó vagy helyiség tengelyére fordul.
5. Megjelenik a doorway-view.
6. A fókusz a helyiség első interaktív objektumára kerül.

A felhasználó nem irányítja szabadon a kamerát.

### Szobamód

- A teljes doorway-view vagy 3D helyiség látható.
- Csak valódi funkcióval rendelkező fizikai objektum interaktív.
- A kiválasztott objektum saját fénye, anyaga vagy mechanikája reagál.
- Az objektum természetes mozgása indítja a részletes felületet.
- A `Vissza az Átriumba` vezérlő mindig elérhető.

### Visszalépési hierarchia

Az `Escape` sorrendje:

1. részletes kanonikus munkafelület bezárása;
2. objektum-almenü visszazárása;
3. objektum fizikai alapállapotának visszaállítása;
4. helyiség elhagyása;
5. Atrium visszaállítása.

A visszalépés nem hagyhat félbehagyott kameraátmenetet, nyitott fizikai tárgyat
vagy elveszett billentyűfókuszt.

## 6. Főmenü és közvetlen elérhetőség

A kanonikus funkciólista fizikailag a felső jobb oldali Főmenü-galériában él.

- Megőrzi a kanonikus sorrendet és elnevezéseket.
- Magyar az alapértelmezett nyelv.
- Angol választható.
- Függőlegesen görgethető.
- Minden funkció elérhető innen térbeli felfedezés nélkül.
- A helyiségek és objektumok másodlagos, tematikus belépési pontok.
- Parancskeresésből minden funkció közvetlenül elérhető.
- A funkciólista megmarad, de a közös Shell elrendezése nem kötelező.

A jelenlegi Főmenü-referencia üres sorfelületeit a végleges változatban
lokalizálható fizikai szöveg tölti ki:

- a fal és a sorok 3D geometriák;
- a menüszöveg perspektívába illesztett 3D/SDF szöveg;
- magyar és angol tartalom ugyanazon a felületen;
- párhuzamos szemantikus DOM-navigáció képernyőolvasóhoz.

## 7. Fizikai feliratok és lokalizáció

A látható felirat fizikailag a jelenet része, de nem kötelező véglegesen a
textúrába vagy állóképbe égetni.

### Látható felirat

- perspektívába illesztett 3D szöveg, SDF vagy decal;
- falhoz, gerendához, polchoz vagy objektumhoz kötött;
- nincs kártyaháttér vagy lebegő HTML-címke;
- magyar és angol feliratkészlet támogatott;
- nem mozdulhat el a fizikai céljától átméretezéskor.

### Akadálymentes interakciós réteg

- azonos koordinátasíkon elhelyezett szemantikus gombok;
- lokalizált `aria-label`;
- fókusz esetén ugyanazt a fizikai fényt aktiválják;
- képernyőolvasóhoz lineáris helyiség- és objektumlista;
- a hotspot nem lehet indokolatlanul nagyobb a fizikai célterületnél.

## 8. Fizikai interakciós nyelv

Minden funkcióhoz kötelező oksági lánc:

```text
fizikai hely
→ fizikai felirat
→ lokális hover/fókuszfény
→ természetes objektummozgás
→ rögzített kamera
→ az objektum anyagából kibomló almenü
→ kanonikus funkciófelület
```

### AI-szolgáltatók

- Forrás: központi routingasztal.
- Mozgás: a kiválasztott holografikus lap aktiválódik.
- Kamera: közelít a kiválasztott lap síkjára.
- Felület: cián holografikus üveg.
- Funkció: szolgáltató, modell, adatút, megőrzés és engedélykövetelmény.

### Képességek

- Forrás: négy fizikai funkciórekesz.
- Mozgás: rekesz vagy könyv kinyílik.
- Kamera: a kiválasztott rekeszre közelít.
- Felület: könyv, katalógus vagy falba épített kijelző.
- Funkciócsoportok:
  - kommunikáció;
  - alkalmazásvezérlés;
  - dokumentumkezelés;
  - önálló automatizálás.

### Eszközök

- Forrás: fiók, szekrény vagy mintatár.
- Mozgás: a kiválasztott fiók kihúzódik.
- Felület: tablet, mintakönyv, mechanikai kártya vagy jegyzetfüzet.
- Funkció: témák, tipográfia, fény, mozgás, hang és beállítások.

### Automatizálás

- Automatizálások: fizikai vezérlőszekrény.
- Ütemezések: mechanikus idővonalpad.
- Jóváhagyások: védett szervizöböl.
- Egyik objektum sem indíthat közvetlen végrehajtást.

### Biztonság

- Szabályzat: védett bal oldali rekesz.
- Engedélyek: központi zárt szekrény.
- Adatvédelem: üveg mögötti felület.
- Auditnapló: csak olvasható irattár.
- A széf csak a kanonikus biztonsági folyamatot nyitja meg.

## 9. Szobánkénti funkcióterv

### 9.1 ALL-is-One — központi hologram

- közös kérésbevitel;
- írás;
- diktálás;
- beszélgetés;
- állapot;
- átirat;
- munkamenet;
- forrás- és adatútjelzés;
- review/approval állapot;
- ellenőrzött eredmény.

A szolgáltató és modell kiválasztása nem jelenik meg az ambient hologramban.

### 9.2 AI-szolgáltatók

- helyi és távoli szolgáltatók;
- modellek;
- feladattípus szerinti routing;
- tartalék útvonal;
- elérhetőség;
- adatút;
- megőrzés;
- költség vagy keret, ha a kanonikus adatmodell biztosítja;
- engedélykövetelmény.

### 9.3 Ügynökök

- ügynökazonosság;
- állapot;
- feladatkiosztás;
- aktuális és várakozó feladatok;
- jogosultság;
- eredmény;
- aktivitás;
- leállítási vagy visszavonási intent.

A korai verzió csak `PREVIEW` vagy olvasási felület lehet.

### 9.4 Képességek

- aktív képességek;
- elérhető képességek;
- függőségek;
- engedélyek;
- forrás és eredet;
- telepítési vagy aktiválási javaslat;
- eltávolítási javaslat.

A könyvtár nem telepíthet közvetlenül képességet.

### 9.5 Rendszerkörnyezet

- CPU;
- memória;
- tárhely;
- hálózat;
- szolgáltatások;
- monitorok;
- környezeti állapot;
- frissesség;
- diagnosztika;
- platformadapter.

A platformadatok macOS, Windows és Linux alatt külön adapterből érkeznek.

### 9.6 Eszközök

- megjelenés;
- témák;
- tipográfia;
- sűrűség;
- fény és szín;
- kontraszt;
- mozgás;
- hang;
- beszédhang;
- általános beállítások.

### 9.7 Automatizálás

- automatizálások;
- ütemezések;
- futási előzmény;
- dry run;
- függőségek;
- jóváhagyások;
- szüneteltetés;
- leállítási vagy módosítási javaslat.

### 9.8 Biztonság

- Policy;
- engedélyek;
- adatvédelem;
- audit;
- kockázat;
- Operation Contract;
- jóváhagyás;
- visszavonhatóság;
- eredmény.

### 9.9 Kapcsolatok

- emberek;
- alkalmazások;
- integrációk;
- eszközök;
- adatútvonalak;
- engedélyek;
- bizalmi szint;
- kapcsolati állapot;
- távoli kliens jelenléte.

### 9.10 Tárhely

- archívum;
- mentések;
- verziók;
- megőrzési szabályok;
- naplók;
- karantén;
- helyreállítási javaslat;
- forrás;
- tulajdonos;
- ellenőrzött, elavult és offline állapot.

Törlés, visszaállítás és karanténfeloldás csak kanonikus jóváhagyási úton
történhet.

## 10. Holografikus kommunikáció

A kommunikáció minden helyiségben ugyanazt az anatómiát és állapotnyelvet
használja, de mindig helyi fizikai felülethez kötődik.

### Kötelező rétegek

1. jelenlét és helyi/távoli állapot;
2. aktuális mondat;
3. legfeljebb három előzménysor;
4. diktálási előnézet;
5. stop, ismétlés, átirat, másolás és bezárás;
6. állapotfény;
7. `LIVE`, `PREVIEW`, `BLOCKED` vagy `UNKNOWN` jelölés.

### Állapotok

- `idle`;
- `listening`;
- `dictating`;
- `interpreting`;
- `processing`;
- `speaking`;
- `paused`;
- `waiting_for_approval`;
- `offline`;
- `blocked`;
- `error`.

### Távoli mobil kommunikáció

A Living Architecture nem kap mobil témaváltozatot. A későbbi általános mobil
kliens:

- egyszer használható, rövid élettartamú QR-kóddal párosítható;
- párosítás után eszközhöz kötött, visszavonható kulcsot használ;
- VPN-en kapcsolódik;
- távoli mikrofon, hangszóró és írásos végpont lehet;
- a desktop Atriumban párosított kommunikációs jelenlétként látható;
- a mobilról érkező kérés ugyanazon Core és Policy láncon halad át;
- nem kapja meg az épület 3D felületét vagy témaassetjeit.

## 11. Adatáramlási fényrendszer

A fény csak kanonikus útvonal- vagy állapoteseményből indulhat.

### Szekvencia

1. A forrásobjektum éle röviden ciánra vált.
2. Rövid fényszakasz halad a regisztrált építészeti útvonalon.
3. Csak az érintett csomópontok világítanak.
4. A cél egyetlen érkezési impulzust ad.
5. Az út visszasötétedik.

| Jelentés | Fény | Statikus megfelelő |
| --- | --- | --- |
| helyi adat | cián futás | név és iránynyíl |
| igazolt eredmény | smaragd érkezés | ellenőrző forma |
| jóváhagyás szükséges | küszöbnél megálló arany | kapu és szöveg |
| blokkolt | cél előtt megálló korall | törött út és indok |
| offline | nincs futófény | sötét, szaggatott út |
| `PREVIEW` | visszafogott minta | állandó `PREVIEW` jelzés |

Reduced motion esetén az út statikus, irányjelölt és szöveges.

## 12. Implementációs stratégia

### 12.1 Átmeneti stabil képréteges prototípus

A meglévő előrenderelt rendszer megtartható implementációs baseline-ként:

- egyetlen 16:9 képsík nézetenként;
- azonos koordinátarendszer a képhez, maszkhoz, fényhez és hotspothoz;
- képkivágás nélküli `contain` elrendezés;
- pixelazonos hover-fényréteg;
- szemantikus DOM-gombok;
- determinisztikus képes kameraátmenet.

Ez bizonyítja:

- navigáció;
- funkcióparitás;
- fókuszlogika;
- munkafelület-kezelés;
- kommunikáció;
- desktop méretváltozás.

### 12.2 Végleges szerkeszthető 3D világ

- Blender master scene;
- Atrium és helyiségek moduláris geometriája;
- közös anyagkönyvtár;
- közös világítás;
- LOD-szintek;
- rögzített kamerák;
- névvel ellátott interaktív objektumok;
- fényútvonalak;
- animációs klipek;
- magyar és angol építészeti szöveg;
- glTF/GLB export;
- asset- és licencmanifest.

A végleges világ modulárisan tölthető:

- az Atrium az alapscene;
- a szobabelsők külön modulok;
- belépéskor csak a szükséges helyiség töltődik;
- a doorway-view elfedi a streamelési átmenetet;
- visszatéréskor az Atrium és a munkamenet állapota megmarad.

## 13. Technikai architektúra

```text
LivingArchitectureWorld
├── AtriumScene
├── FixedCameraDirector
├── RoomRegistry
├── RoomSceneLoader
├── ArchitecturalLabelSystem
├── PhysicalObjectInteraction
├── DataFlowLightRouter
├── HolographicConversation
├── CanonicalWorkspaceBridge
├── ContextUtilities
├── WindowShelf
├── LivingWidgetVisual
├── PlatformAdapter
└── AccessibilityMap
```

### Technológiai irány

- WebGL/Three.js vagy az alkalmazás kanonikus 3D rétege;
- glTF/GLB szerkeszthető Blender-forrásból;
- szemantikus HTML a hosszabb szöveghez és kanonikus munkafelületekhez;
- SVG/CSS a hozzáférhető állapotjelzésekhez;
- elkülönített JavaScript állapotgép;
- Platform Adapter macOS, Windows és Linux rendszerhez.

Hosszú szöveg, táblázat, review és approval nem kerülhet 3D textúrára.

## 14. Kameraállapotgép

```text
atrium_idle
→ room_hover
→ route_preview
→ room_approach
→ doorway_view
→ object_focus
→ object_opening
→ surface_view
→ canonical_workspace
```

Minden átmenethez rögzíteni kell:

- kezdő és célkamera;
- időtartam;
- easing;
- fókuszcél;
- megszakítási pont;
- reduced-motion megfelelő;
- betöltési és hibaváltozat.

A `Vissza az Átriumba` vezérlő kameraút közben is működik.

## 15. Desktop platformok

Azonos vizuális világ készül:

- macOS;
- Windows;
- Linux.

Platformonként külön kezelendő:

- ablakkeret és teljes képernyő;
- DPI és skálázás;
- többmonitoros elrendezés;
- GPU/WebGL-képességek;
- hardveres gyorsítás hiánya;
- billentyűzetkiosztás;
- hang- és mikrofonelérhetőség;
- biztonságos tárolás;
- rendszeradatok;
- értesítések.

Ha nincs helyi mikrofon vagy hangszóró, a párosított mobil kliens használható
távoli kommunikációs végpontként. Linux alatt külön rögzítendő a támogatott
Wayland/X11 és grafikus környezetek köre.

## 16. Desktop méretprofilok

### Nagy teljes képernyő

- teljes 16:9 Atrium;
- minden építészeti cél olvasható;
- külön pillérfunkciók;
- alsó chat;
- teljes kameraátmenetek.

### Közepes ablak

- az Atrium teljes egészében látható;
- a környezeti adatok tömörebbek;
- a hotspotok ugyanazon képsíkhoz kötődnek;
- a munkafelületek kevesebb párhuzamos részletet mutatnak.

### Legkisebb támogatott desktop ablak

- a világ nem vágódik le;
- egy elsődleges munkafelület látható;
- a részletek egymást váltják;
- az Atriumhoz visszatérés folyamatosan elérhető;
- szükség esetén az épület letterbox formában jelenik meg;
- nem alakul mobil felületté.

## 17. Hozzáférhetőség

- Billentyűzettel minden helyiség és objektum elérhető.
- A fókusz sorrendje a fizikai tér logikáját követi.
- Lineáris helyiség- és objektumlista is rendelkezésre áll.
- A kameraút átugorható.
- Reduced motion esetén crossfade történik.
- High contrast módban fény mellett vastag kontúr és címke jelenik meg.
- Zárolás, offline állapot és jogosultság nem csak színnel jelzett.
- 200%-os szövegnagyítás nem tolhatja el a 3D objektumok koordinátáit.
- A hosszabb szöveg mindig HTML-rétegen jelenik meg.
- A teljes átirat billentyűzettel elérhető.
- A beszédhez felirat tartozik.
- A képernyőolvasó nem olvassa fel a dekoratív építészeti részleteket.

## 18. Saját Living Architecture Widget-kép

Minden témához saját Widget-kép tartozik. A Living Architecture központi
Widget-vizuálja egy kompakt, izometrikus ALL-is-One ház vagy épületmag.

### Vizuális forma

- sötét grafitkő házsziluett;
- meleg arany ajtó- és ablakfény;
- középen finom cián Atrium-mag;
- felismerhető tető- és homlokzati geometria;
- néhány üvegezett felső helyiség;
- visszafogott alsó pincefény;
- rövid, épületbe integrált fényutak;
- átlátszó háttér;
- nincs apró szobafelirat vagy Dashboard-tartalom.

Nem fotórealisztikus miniatűr Dashboard készül, hanem egyszerűsített, ikonikus
épületkép, amely kis méretben is jól felismerhető.

### Widget-állapotok

#### `idle`

- nyugodt ház;
- alacsony intenzitású, meleg ablakfény;
- halvány cián Atrium-mag;
- nincs folyamatos adatmozgás.

#### `working`

- az aktív helyiség ablaka vagy ajtaja ciánnal világít;
- egyetlen rövid fényút halad a helyiségtől az Atriumig;
- nem világít egyszerre az egész épület.

#### `speaking`

- a központi Atrium cián fénye visszafogott építészeti gyűrűkkel reagál;
- néhány ablak fényereje finoman együtt lélegzik;
- a ház geometriája nem deformálódik.

#### Későbbi figyelmi állapot

Ha a közös Widget-szerződés támogatja:

- arany fény a főbejáratnál vagy biztonsági küszöbnél;
- explicit geometriai figyelemjel;
- nincs villogás.

#### Későbbi zárolt vagy veszélyállapot

Ha a közös Widget-szerződés támogatja:

- lezárt bejárat;
- sötétebb ház;
- vörös-arany küszöbfény;
- külön zárgeometria.

### Akadálymentes változatok

- Reduced motion: külön statikus kép minden támogatott állapothoz.
- High contrast: erősebb házkontúr, kitöltött ablakformák és elkülönülő
  Atrium-mag.
- Az állapotot nem csak a fény színe jelöli.
- A ház sziluettje kis méretben is megmarad.

### Elkészítendő Widget-assetek

- `living-architecture-widget-idle.png`;
- `living-architecture-widget-working.png`;
- `living-architecture-widget-speaking.png`;
- nagy felbontású szerkeszthető forrás;
- átlátszó hátterű exportok;
- reduced-motion baseline-ok;
- high-contrast baseline-ok;
- opcionális animálható 3D vagy réteges forrás.

A téma nem cseréli le a kanonikus Widget működését. Megnyitás, bezárás,
mozgatás, chat, diktálás és állapotinformáció továbbra is a közös Widget
feladata; a házkép kizárólag a Living Architecture vizuális identitását adja.

## 19. Első működő vertikális szeletek

### Általános út — Képességek

```text
Atrium
→ Képességek helyi fénye
→ rögzített kamera
→ Könyvtár
→ fizikai funkciórekesz
→ rekesz vagy könyv megnyitása
→ képesség részletei
→ aktiválási javaslat
→ review
→ PREVIEW eredmény
```

### Biztonságkritikus út — Automatizálási jóváhagyás

```text
Atrium
→ Automatizálás
→ jóváhagyási szervizöböl
→ Operation Contract
→ review
→ jóváhagyási intent
→ Core/Policy eredmény
→ építészeti fényút
```

### Kommunikációs út

```text
Atrium hologram
→ írás vagy diktálás
→ értelmezés
→ releváns helyiség fényútja
→ válasz
→ szükség esetén jóváhagyás
→ ellenőrzött eredmény
```

## 20. Dokumentációs konszolidáció

### Frissítendő dokumentumok

- `README.md`;
- `LIVING_ARCHITECTURE_THEME_SPEC.md`;
- `FUNCTION_PARITY_MATRIX.md`;
- `INTERACTIVE_OBJECT_MAP.md`;
- `HOLOGRAPHIC_CONVERSATION_SYSTEM.md`;
- `LEGACY_COMPONENT_PLACEMENT.md`;
- `WORK_STATUS_2026-08-03.md`;
- `theme-manifest.json`.

### Javítandó ellentmondások

- régi szobarendszer → végleges tíz komponens;
- mobil/tablet remote profilok → eltávolítandók;
- macOS-only utalások → macOS, Windows és Linux;
- látható HTML-ajtófeliratok → fizikai 3D felirat és szemantikus hotspot;
- kanonikus funkciólista → megmarad, de nem kötelező Shell-layoutként;
- Discovery/Atlantis/shuttle → nincs szobaként vagy járműként;
- régi angol Atrium-feliratok → lokalizálható fizikai feliratrendszer;
- generikus Widget-vizuál → saját ikonikus ház-kép.

## 21. Megvalósítási fázisok és elfogadási kapuk

### 0. Kanonikus dokumentáció

- forrásprioritás;
- tíz komponens;
- helyiségek és objektumok;
- platformhatár;
- lokalizáció;
- állapotnyelv;
- funkcióparitás;
- saját Widget-kép.

**Elfogadás:** nincs egymásnak ellentmondó aktív specifikáció.

### 1. Asset- és jelenetaudit

- minden referencia és forrásasset leltára;
- Blender-források állapota;
- licencek;
- képfelbontások;
- anyagok;
- kamerák;
- helyiségek;
- interaktív objektumok.

**Elfogadás:** pontosan ismert, mi szerkeszthető és mit kell újraépíteni.

### 2. Atrium képréteges baseline

- pixelazonos v10 Atrium;
- hotspot-koordináták;
- hover/fókusz maszkok;
- magyar feliratok;
- kameraátmenetek;
- platformonkénti méretellenőrzés.

**Elfogadás:** stabil, ugrásmentes és teljesen billentyűzhető Atrium.

### 3. 3D Atrium proof of concept

- moduláris Blender-jelenet;
- közös anyagok;
- rögzített kamera;
- központi hologram;
- egy helyiség;
- egy fényút;
- dinamikus fizikai felirat.

**Elfogadás:** a 3D világ vizuálisan eléri a v10 referencia karakterét.

### 4. Főmenü és globális funkciók

- kanonikus funkciólista;
- HU/EN;
- keresés;
- tulajdonos;
- Widget;
- idő;
- dátum;
- hely;
- időjárás;
- kapcsolat.

**Elfogadás:** minden alapfunkció térbeli felfedezés nélkül elérhető.

### 5. Képességek vertikális szelet

- Könyvtár;
- négy fizikai funkciórekesz;
- természetes objektummozgás;
- részletes felület;
- review;
- `PREVIEW` outcome.

**Elfogadás:** teljes fizikai oksági lánc működik.

### 6. Holografikus kommunikáció

- írás;
- diktálás;
- beszélgetés;
- átirat;
- helyi/távoli adatút;
- állapotok;
- távoli mobil audio-végpont;
- approval átadás.

**Elfogadás:** a chat nem külön ráhelyezett panelként működik.

### 7. Automatizálási és biztonsági vertikum

- automatizálások;
- ütemezések;
- jóváhagyások;
- Operation Contract;
- Policy;
- audit;
- blocked/error/outcome.

**Elfogadás:** nincs közvetlen végrehajtás a vizuális objektumokból.

### 8. Minden helyiség implementációja

- AI-szolgáltatók;
- Ügynökök;
- Képességek;
- Rendszerkörnyezet;
- Eszközök;
- Automatizálás;
- Biztonság;
- Kapcsolatok;
- Tárhely;
- ALL-is-One.

**Elfogadás:** teljes és ellenőrzött funkcióparitási mátrix.

### 9. Adatút-fény és állapotreakció

- útvonal-regiszter;
- forrás és cél;
- approval threshold;
- blocked;
- offline;
- reduced motion;
- konkurens útvonalak korlátozása.

**Elfogadás:** nincs dekoratív vagy hamis adatmozgás.

### 10. Saját ház Widget-kép

- ikonikus házforma;
- `idle`;
- `working`;
- `speaking`;
- átlátszó hátterű exportok;
- reduced motion;
- high contrast;
- Dashboard–Widget közös vizuális ellenőrzés.

**Elfogadás:** kis méretben is azonnal felismerhető Living Architecture
identitás, a kanonikus Widget működésének módosítása nélkül.

### 11. Három desktop platform

- macOS;
- Windows;
- Linux;
- ablakkezelés;
- skálázás;
- több monitor;
- GPU fallback;
- hang;
- Platform Adapter;
- Widget.

**Elfogadás:** mindhárom platformon végigjárható a három elsődleges vertikális
út.

### 12. Vizuális regresszió és személyes elfogadás

- Atrium baseline;
- helyiségenkénti doorway-view;
- objektumállapotok;
- három desktop méret;
- három operációs rendszer;
- HU/EN;
- high contrast;
- reduced motion;
- 200%-os szöveg;
- teljesítmény;
- személyes használati próba.

**Elfogadás:** csak személyes vizuális és használati teszt után rögzíthető a
`personally_accepted` állapot.

## 22. Elkészítendő új témaanyagok

- `CANONICAL_ROOM_AND_OBJECT_REGISTRY.md`;
- `CAMERA_AND_SCENE_STATE_CONTRACT.md`;
- `DESKTOP_PLATFORM_MATRIX.md`;
- `ACCESSIBILITY_VISUAL_MATRIX.md`;
- `CORE_UI_STATE_CONTRACT.md`;
- `ASSET_AND_LICENSE_MANIFEST.md`;
- `LIVING_WIDGET_SPEC.md`;
- frissített `theme-manifest.json`;
- Blender master scene-ek;
- glTF/GLB exportok;
- Widget-forrás és állapotképek;
- platformonkénti vizuális baseline-ok.

## 23. Definition of Done

A Living Architecture akkor lehet `visual_world_implemented`, ha:

1. a tízkomponenses épületszerkezet az egyetlen kanonikus térkép;
2. az Atrium és minden helyiség ugyanahhoz a szerkeszthető anyag- és
   fényvilághoz tartozik;
3. nincs szabad kamera;
4. minden kameraút determinisztikus és megszakítható;
5. minden funkció fizikai objektumból és oksági interakcióból nyílik;
6. a Főmenü és keresés minden funkciót térbeli felfedezés nélkül elérhetővé
   tesz;
7. a kommunikáció fizikailag a jelenethez kötött;
8. legalább egy általános, egy biztonságkritikus és egy kommunikációs út
   működik;
9. a fényút csak igazolt rendszereseményt jelenít meg;
10. minden adat eredete és állapota látható;
11. macOS, Windows és Linux alatt működik;
12. több desktop ablakméretre elfogadott;
13. billentyűzet, képernyőolvasó, reduced motion, high contrast és 200%-os
    szöveg támogatott;
14. saját, ház alakú Widget-képpel rendelkezik;
15. a Widget a Dashboarddal együtt elfogadott;
16. automatizált vizuális regresszió működik;
17. Gábor személyesen kipróbálta és elfogadta.
