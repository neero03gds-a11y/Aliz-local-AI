# Quiet Intelligence — helyi runtime és baseline review

**Dátum:** 2026-08-10
**Státusz:** `pending_personal_review`
**Adatmód:** kizárólag `PREVIEW`

## Desktop méretek

| Nézet | Viewport | Dokumentumméret | Kilógó vezérlő | Eredmény |
| --- | ---: | ---: | ---: | --- |
| Nyugodt alapnézet | 1440×900 | 1440×900 | 0 | megfelelt |
| Projects — nagy | 1440×900 | 1440×900 | 0 | megfelelt |
| Projects — közepes | 1180×760 | 1180×760 | 0 | megfelelt |
| Projects — minimum, javítás előtt | 720×560 | 720×560 | 4 | elutasítva és javítva |
| Projects — minimum, javítás után | 720×560 | 720×560 | 0 | megfelelt |

## Olvashatósági és nagyítási kapu

| Viewport | Szövegskála | Munkatér kliens/tartalom | Fő művelet | Eredmény |
| --- | ---: | ---: | --- | --- |
| 1440×900 | 130% | 654/723 px | aktiválható | megfelelt |
| 1440×900 | 150% | 666/819 px, görgethető, fedett olvasási sík | aktiválható | javítás után vizuálisan megfelelt |
| 1440×900 | 200% | 666/928 px, görgethető, fedett olvasási sík | aktiválható | javítás után vizuálisan megfelelt |
| 720×560 | 130% | 332/429 px | látható és aktiválható | megfelelt |
| 720×560 | 150% | 372/664 px, egyoszlopos és görgethető | görgetéssel aktiválható | javítás után vizuálisan megfelelt |
| 720×560 | 200% | 372/1045 px, egyoszlopos és görgethető | görgetéssel aktiválható | javítás után vizuálisan megfelelt |

- 1440×900 alapnézet: 0 látható, 12 px alatti felirat;
- 1440×900 alapnézet: 0 látható, 4,5:1 alatti mért szöveg;
- 720×560-on mindhárom skálán 720×560 maradt a dokumentumméret;
- a korábbi 150/200%-os baseline-ok `failed_visual_layout` minősítést kaptak;
  a javított változatban az aktív munkatér teljesen fedett, a kommunikáció,
  háttérjelenet, környezeti segédsor és kereső kikerül az aktív olvasási síkból;
- 720×560 @ 150/200% esetén a három projekt egyetlen függőleges oszlopban,
  teljesen olvashatóan jelenik meg, a részletek ugyanazon belső görgetésben
  következnek;
- high-contrast Projects nézet: 70 látható levélszöveg, minimum 7,24:1,
  7:1 alatti elem 0;
- 10/10 fő funkcióbelépés natív `button`, `tabIndex=0`, egységes fókuszstílus;
- a beépített böngésző nem adott át programozható natív Tab/fókusz eseményt,
  ezért a fizikai billentyűzetes hostteszt továbbra is személyes kapu.

## Magyar–angol copy-audit

- angol nézetben 0 magyar fő navigációs, Projects-, állapot- vagy
  kontextuscímke maradt;
- a három projekt állapota, részlete és művelete nyelvet vált;
- a dátum nyelvet vált;
- 6/6 környezeti kontextus teljes angol címet és törzsszöveget kap;
- a tulajdonnevek és terméknevek szándékosan nyelvfüggetlenek.

## Interakciók

- tíz Quiet Reveal funkciótartomány és két közvetlen funkcióbelépés jelen van;
- Projects megnyitása fókuszt ad a munkatér címének;
- projektváltás frissíti a részletet és a készültséget;
- műveleti gomb csak PREVIEW intent-dialogot nyit;
- visszacsukás peremfényt hoz létre, amelyből a munkatér visszanyílik;
- írás után két helyi előzménysor és `processing` vizuális állapot jelenik meg;
- Widget megnyitás, visszanyitás és oldalra csukás működik;
- magyar–angol fő szövegváltás működik;
- az angol Projects címkék, műveletek és feladatlépések működnek;
- mind a tíz Quiet Reveal tartomány helyes címmel nyílik;
- `Ctrl/Cmd+K` gyorskereső és `Escape` bezárás működik;
- kontextusréteg zárásakor a fókusz visszatér a kiváltó elemhez;
- high contrast és reduced motion előnézet működik;
- böngészőnapló: 0 warning, 0 error.
- szemantikai audit: 0 duplikált ID, 0 névtelen gomb, 32 látható
  fókuszolható elem az alapnézetben.

## Baseline fájlok

- `tests/baselines/desktop-large-idle-1440x900.png`
- `tests/baselines/desktop-large-projects-1440x900.png`
- `tests/baselines/desktop-medium-projects-1180x760.png`
- `tests/baselines/desktop-minimum-projects-720x560.png`
- `tests/baselines/desktop-large-widget-1440x900.png`
- `tests/baselines/desktop-large-projects-text-130.png`
- `tests/baselines/desktop-large-projects-text-150.png`
- `tests/baselines/desktop-large-projects-text-200.png`
- `tests/baselines/desktop-minimum-projects-text-130.png`
- `tests/baselines/desktop-minimum-projects-text-150.png`
- `tests/baselines/desktop-minimum-projects-text-200.png`
- `tests/baselines/desktop-large-projects-high-contrast-1440x900.png`

## Nyitott személyes kapu

Az automatizált helyi runtime megfelelése nem személyes vizuális elfogadás.
Gábor review-ja előtt nem használható a `personally_accepted`,
`visual_world_implemented`, Core-integrált vagy Alpha-integrált állapot.

## 2026-08-14 — v13 Mac technikai ellenőrzés

- A személyesen elfogadott v22 Full HD render közvetlen, érintetlen vizuális
  forrásként került a központi fényformába; a reakció külön Canvas-réteg.
- A bal/jobb és alsó fénytörés-jelek a jóváhagyott kompozíciós referencia
  pixelmezőiből származó Canvas-réteget kaptak.
- Mind az öt jobb oldali felirat normál koordinátarendszerbe került; a teljes
  interaktív elem tükrözése megszűnt, a címek befelé nyílnak és szélességük a
  viewporthoz kötött.
- A Widget PREVIEW-paritási szerződése kibővült. Provider/modell választó nincs
  benne, Core/Gateway nincs bekötve.
- `node --check quiet-refraction.js`: megfelelt.
- `node --check quiet-intelligence.js`: megfelelt.
- `node --test tests/static-contract.test.mjs`: 1/1 megfelelt.
- `git diff --check` a Quiet témakörben: megfelelt.
- Friss böngészős screenshot és interakciós audit nem futott le: az in-app
  Browser helyi URL-biztonsági szabálya megállította a navigációt. A korábbi
  baseline-ok történeti bizonyítékok; nem bizonyítják a v13 vizuális állapotát.

Aktuális kapu: `pending_personal_runtime_and_visual_review`.

## 2026-08-14 — v14 file-protokoll javítás

Gábor Safari-képernyőképe alapján a v13 vizuálisan elutasított részletei:

- az identitásjel megfelelt és érintetlen marad;
- a külön háromágú CSS-glint hibás állapotjel volt;
- az oldalsó fényrések nem jelentek meg;
- a felület emiatt funkcionálisan és vizuálisan hiányosnak látszott.

A feltárt ok: a v13 a betöltött képek Canvas-pixeljeit futás közben olvasta
vissza. Safari `file://` megnyitásban ez nem megbízható, miközben a CSS-háttér
ettől még megjelent.

v14 javítás:

- a v22/v26 bináris részecskemezőkből reprodukálható,
  `quiet-refraction-data.js` webes adatcsomag készül;
- futás közben nincs `getImageData`, `fetch` vagy `new Image`;
- a tíz oldal/alsó jel a conceptből kinyert v26 mezőt kapja;
- hover/fókusz közben a függőleges mező a conceptből kinyert vízszintes mezőbe
  folyik át;
- a külön állapotglint megszűnt; az állapotot az identitás teljes reaktív
  energiája és visszafogott HU/EN címkéje jelzi;
- a Widget kompakt fénye a v26 `top_widget` mezőből származik.

Automatizált `file://` screenshot nem készült, mert az in-app Browser URL-
biztonsági szabálya a helyi fájlt blokkolta. A kapu marad:
`pending_personal_file_runtime_review`.

## 2026-08-14 — v15 egységes fénytörési technika

A v14 személyes képi audit új eltérést talált: a menüjelek technikailag a
helyes concept-pixelmezőből származtak, de csak a ritkított pontokat mutatták.
Emiatt rombuszos részecskecsomónak látszottak, nem folytonos fényrésnek.

V15-ben minden menüjel ugyanazt a vizuális rétegsorrendet használja, mint az
identitás:

1. a teljes v26 mezőből visszaépített folytonos concept-textúra;
2. külön, széles és halk fényudvar;
3. éles elefántcsont/arany/cián anyag- és fénytörési mag;
4. külön, alacsony intenzitású reaktív részecske-mikrostruktúra.

Alapállapotban a rétegek függőleges fényrést alkotnak. Hover/fókusz során a
függőleges és vízszintes teljes anyagréteg keresztfolyik, miközben a
mikrorészecskék pozíciója ténylegesen interpolálódik. A hosszabb, 116 px-es
desktop jelterület megőrzi a concept fényrés arányát; 900 px alatti desktop
ablaknál 82 px-es adaptáció működik.

Státusz: `v15_layered_refraction_pending_personal_file_runtime_review`.

## 2026-08-14 — v16 feliratvezérelt animáció és felbontási igazság

- A menümezők a teljes 1920×1080 kompozícióból származnak, de az egyedi
  forrás-ROI-k oldalanként 29×214, alul 70×30/74×30/72×30 pixelesek. Ez nem
  önálló Full HD menüasset.
- A runtime Canvas az elem CSS-méretét a tényleges kijelző-DPR-rel, legfeljebb
  kétszeres belső pixelsűrűséggel rajzolja.
- A v16 minden frame-ben megméri az aktív magyar vagy angol felirat látható
  téglalapját.
- A vízszintes fényrés x-koordinátája és szélessége a felirat tényleges
  szélességéhez, y-koordinátája a felirat alsó éléhez és 3 px optikai hézaghoz
  igazodik.
- A részecskék ugyanebbe a dinamikus téglalapba interpolálódnak; a korábbi
  rögzített `12–88%` célgeometria megszűnt.
- Az átfolyási időállandó 125 ms-ról 260 ms-ra nőtt, hogy a mozgás ne legyen
  harsány.

Státusz: `v16_dynamic_label_light_pending_personal_animation_review`.

## 2026-08-14 — v18 tiszta Widget-embléma és címről címre mért fény

- A korábbi `top_widget` képrészlet szöveget is hordozott, ezért megszűnt aktív
  Widget-emblémaforrás lenni.
- A fejléc, a teljes Widget és a visszahozó jel most az elfogadott v22
  identitásmezőből és a v22 render tiszta, szöveg nélküli képi rétegéből épül.
  A `Widget`, illetve `Quiet Intelligence` felirat külön élő HTML-szöveg.
- A Widget-embléma billentyűzetes fókusza nem rajzol téglalapkeretet; a
  fénytörő anyag és az élő szöveg marad látható.
- Mind a tíz Quiet Reveal cím külön `before/after` optikai korrekciót kapott.
  Az aktív forrásmező átlátszó margói a rajzolás előtt levágódnak, ezért a
  látható fényanyag is kitölti a címhez számított teljes hosszt.

1280×720 runtime mérés, magyar/angol feliratdoboz → fénycél CSS px:

| Menü | HU | EN |
|---|---:|---:|
| Aktuális fókusz / Current focus | 112.68 → 136.50 | 103.23 → 127.00 |
| Feladatok és projektek / Tasks and projects | 159.12 → 187.00 | 134.37 → 162.50 |
| Memória és tudás / Memory and knowledge | 128.16 → 153.00 | 164.86 → 190.00 |
| Rendszerállapot / System status | 117.98 → 142.00 | 105.80 → 130.00 |
| Jóváhagyások / Approvals | 105.19 → 129.00 | 79.59 → 103.50 |
| AI-szolgáltatók / AI providers | 112.48 → 136.50 | 92.88 → 117.00 |
| Képességek és kapcsolatok / Capabilities and connections | 189.25 → 219.50 | 197.70 → 227.50 |
| Tulajdonos és folytonosság / Owner and continuity | 187.22 → 217.00 | 150.70 → 180.50 |
| Értesítések és aktivitás / Notifications and activity | 162.47 → 190.50 | 174.13 → 202.00 |
| Megjelenés / Appearance and personalization | 88.50 → 116.50 | 155.00 → 183.00 |

Minden mért fénycél tartalmazta a teljes cím bal és jobb szélét. A külön
720×560 HU és EN desktop minimum futtatásban mind a húsz mérés megőrizte ezt,
és minden cím a viewporton belül maradt. A billentyűzetes fókusz mind a tíz
menüpontot aktiválta. Konzolhiba nem jelent meg.

Automatizált állapot: `v18_runtime_measured_pending_personal_visual_review`.

## 2026-08-14 — v18p3 statikus precíziós és paritási újraellenőrzés

Státusz: `pending_personal_review`. Az alapértelmezett `data-motion-gate` értéke
`static`; személyesen nem jóváhagyott animáció nem futott és új animáció nem
készült.

### Statikus képi és geometriai eredmény — 1280×720

- A személyesen elfogadott v22 identitásalap változatlan.
- A Widget-embléma szöveg nélküli v22 forrás; a `Widget` és
  `Quiet Intelligence` külön élő HTML-szöveg.
- Magyar fénycél/felirathossz arány: minimum `1,159`, maximum `1,228`.
- Angol fénycél/felirathossz arány: minimum `1,152`, maximum `1,302`.
- HU/EN összesítés: `20/20` cím teljesen a viewporton belül; `20/20` fénycél
  lefedi a saját címét.
- Az öt jobb oldali cím közül `0` lóg ki és `0` pár fed át egymással.
- A statikus alapnézet és a leghosszabb jobb oldali cím vizuálisan is
  ellenőrizve lett. Új kanonikus baseline nem készült a személyes döntés előtt.

### Funkcióparitás

- Mind a tíz Quiet Reveal gomb a saját kanonikus munkaterét nyitotta; a cím
  fókuszt kapott és bezárható volt.
- A korábbi `state-trigger` rétegütközés megszűnt. Az alsó Platform Adapter
  projektet korábban a kommunikációs réteg fedte; a javítás után a tényleges
  találati elem a projekt saját szövege, állapota `41%`.
- Projektek: `68/24/41`, mindhárom váltás; három PREVIEW-intent; visszacsukás,
  peremjel és visszanyitás megfelelt.
- Kommunikáció: Írás/Diktálás/Beszélgetés; elküldéskor két előzménysor,
  `processing`, majd a kiválasztott mód állapota; Core-művelet nincs.
- Keresés: 10 kezdeti találat, magyar `Memória` szűrés egy találatra, helyes
  munkatérnyitás és fókusz.
- Környezeti kontextus: HU és EN módban 6/6 cím és törzsszöveg megfelelt;
  záráskor a fókusz visszatért.
- Ablakkezelési szándék: minimalizálás, teljes méret, bezárás mind PREVIEW
  dialogot nyitott, platformművelet nélkül.

### Widget

- Három kommunikációs mód, visszagörgethető előzmény, PREVIEW üzenet és válasz,
  `idle/working/speaking/paused/sleep` állapot megfelelt.
- Előzmény elrejtés/visszaállítás, bal/jobb dokkolás, oldalra csukás és
  visszanyitás, teljes elrejtés és visszahozás, bezárás, mindig látható mód,
  Dashboard-visszanyitás megfelelt.
- Kitűzve a Dashboard visszanyitásakor a Widget látható maradt; kitűzés nélkül
  elrejtődött.
- Valódi húzás: `826,144 → 766,188`; újratöltés után `766,188`, `free` dock.
  A teszt végén `right`, nem kitűzött tiszta alaphelyzetre állt vissza.
- Provider- vagy modellválasztó: `0`.

### Lokalizáció és hozzáférhetőség

- A látható HU/EN szöveg mellett a skip link, régiók, navigáció, állapotgomb,
  ablakkezelés, kereső, kontextus, kommunikáció és intent-dialog hozzáférhető
  neve is nyelvet vált.
- Az angol fő kommunikáció új üzenete `You` és angol PREVIEW-válasz; a projekt-
  és ablakintent törzsszövege is angol.
- Mind a tíz menügomb egyenként billentyűzetes fókuszt kapott, és a felirat/fény
  megjelent. A beépített böngésző a natív fizikai Tab-sorrendet továbbra sem
  adta át; ez személyes desktop hostkapu.
- Reduced motion: `aria-pressed=true`, osztály aktív, számított átmenet és
  animáció `0,001 ms`; a statikus alapkapu ettől függetlenül is aktív.
- High contrast: `aria-pressed=true`, osztály aktív, `--ivory: #fff`.

A korábbi 720×560 és 130/150/200% v18 baseline-ok változatlan történeti
bizonyítékok. A v18p3 módosításai nem változtatták meg a menük koordinátáit,
de a fizikai 720×560 v18p3 host-újrafuttatás és a többplatformos/másodlagos
monitoros ellenőrzés továbbra is nyitott.

Automatizált állapot: `v18p3_static_precision_and_parity_pending_personal_review`.

## 2026-08-14 — v18p4 Widget-identitás korrekció

A v18p3 dokumentációs állítása pontosításra szorult: a Widget forrásútvonala
valóban a v22 renderre mutatott, de a teljes Widgeten egy korábbi,
nagyobb prioritású `.widget-mark span` szabály clip-pathos, generikus
háromágú CSS-jelet rajzolt a forrás fölé. Emiatt a böngészőben nem a
személyesen elfogadott v22 hosszú ív/csúcs/cián él sziluettje látszott.

V18p4 javítás és mért eredmény:

- az örökölt gradient, clip-path, filter és animáció felülírása a Widget
  emblémarétegén semlegesítve;
- fejlécjel: `58×25`, teljes Widget-jel: `104×58`, visszahozó jel: `46×28`;
- mindhárom számított `background-image` közvetlenül
  `Blender/renders/resolution-gates-v22/quiet_fhd_live_v22.png`;
- mindhárom sziluett `clip-path: none`, a forrásarányos crop
  `background-size: auto 200%`, `background-position: left 40%`;
- a részecske-Canvas csak `0,08` intenzitású kiegészítő réteg, nem változtatja
  új szimbólummá az elfogadott sziluettet;
- az élő `Widget` és `Quiet Intelligence` szöveg továbbra is külön HTML;
- fejléc-, teljes Widget- és visszahozó állapot külön screenshoton vizuálisan
  ellenőrizve;
- a „Teljes elrejtés” korábbi vizuális rétegütközése javítva: teljes Widget
  `hidden=true`, számított `display:none`; visszahozó jel `display:grid`.

Automatizált állapot:
`v18p4_accepted_v22_widget_identity_runtime_verified`.

Személyes döntés — 2026-08-14:

- Gábor személyesen elfogadta a v18p4 fejléc-, teljes és visszahozó
  Widget-identitásjelét;
- Gábor személyesen elfogadta a teljes elrejtés javított állapotát;
- a korábbi generikus, háromágú/felülírt Widget-jel elutasított marad;
- a v26 markermezők továbbra is csak technikai checkpointok;
- ez a döntés nem terjed ki a menüfényekre, animációra vagy a teljes Visual
  World személyes elfogadására.

Részstátusz: `v18p4_widget_identity_and_full_hide_personally_accepted`.
Teljes témastátusz: `visual_world_prototype_pending_personal_review`.

## 2026-08-20 — v18p8 tartós Quiet világ és ablakréteg

Gábor pontosítása alapján a v18p7 egyetlen aktív olvasási síkja elutasított
interakciós irány: a fő Quiet világ mindig látható, a megnyitott felületeknek
pedig egymást fedő, állapotukat megtartó ablakokként kell viselkedniük.

### Mért runtime-eredmény

- 1280×720 HU: munkatér, kontextus és kereső egyidejűleg látható és
  interaktív; `workspace z=62`, `context z=64`, `search z=66`; egyik sem
  `inert`.
- A kereső bezárása után a kontextus (`z=64`), majd annak bezárása után a
  munkatér (`z=62`) marad elöl. A fő fényforma opacity-je `1`, a fókuszréteg
  `visible` mindkét lépésben.
- 720×560: a dokumentum `720×560`, overflow nélkül; a kereső `504×426 px`,
  belső görgetési szerződéssel. A minimum-desktop többablakos képi arány még
  személyes review-kapu.
- HU→EN: nyitott munkatér mellett `Tasks and projects`; a fő fényforma
  opacity-je `1`, fókuszréteg `visible`.
- Erős kontraszt és csökkentett mozgás nyitott munkatérrel is aktiválható;
  a vezérlősáv `z=90`, látható, és a fő világ változatlanul jelen marad.
- Böngésző warning/error: `0`. Statikus szerződés: `1/1 passed`.

Részstátusz: `v18p8_persistent_world_window_stack_ready_for_review`.
Személyes vizuális elfogadás: `nincs`; a teljes témastátusz:
`visual_world_prototype_pending_personal_review`.

## 2026-08-20 — v18p7 elutasított egyetlen aktív olvasási sík

A v18p6 utolsó aktiválás szerinti rétegsorrendje működött, de több nyitott
felület esetén az inaktív szövegek az áttetsző aktív kereső mögött még
összekeveredtek. A v18p7 ezt nem további z-index-emeléssel, hanem egyértelmű
olvasásisík-szerződéssel javítja.

### Ablak- és visszahozási viselkedés

- A munkatér, kontextus, kereső és Widget közül egyetlen felület aktív.
- A látható, de inaktív munkatér/kontextus/kereső `inert`, `aria-hidden`, és
  nem rajzolja a tartalmát az aktív sík alá.
- Minden inaktív felülethez élő HU/EN nevű, v22-fénytöréses jobb oldali jel
  tartozik. Kattintásra az adott felület kerül előre és kap fókuszt.
- Bezáráskor automatikusan a következő legfelső felület aktiválódik.
- A kitűzött Widget „mindig látható” szerződése változatlan.

### Kereső és minimum desktop

- Az aktív kereső maximum `76vh`, saját belső görgetéssel.
- A bezárás a felső jobb sarokban lévő, lokalizált `×` művelet; nem takarja a
  találatokat, és görgetés közben is elérhető.
- Aktív kereső vagy kontextus alatt a kommunikáció és fókuszszöveg rejtett,
  ezért nem keveredik az elsődleges olvasási síkba.

### Mért eredmények

- 1280×720 HU: viewport/dokumentum `1280×720`; aktív kereső `1`, inert
  háttérfelület `2`, visszahozó fényjel `2/2` viewporton belül.
- Visszahozás: munkatérjel → `workspace` aktív; kontextusjel → `context`
  aktív; fókusz a megfelelő címen/beviteli mezőn.
- Bezárási lánc: kereső után kontextus, kontextus után munkatér aktív.
- 720×560 HU 100%: dokumentum `720×560`; keresődoboz `425 px` belső magasság,
  `644 px` tartalom; az utolsó találat görgetéssel teljesen látható.
- 720×560 HU/EN 200%: dokumentum `720×560`; keresődoboz `380 px` belső
  magasság, `693 px` tartalom; `1` aktív és `2` inert felület.
- HU→EN aktív kereső mellett: aktív felület megmaradt, kontextuscím
  `Idő → Time`, jelek `Tasks and projects`, `Time`, bezárás `Close`.
- High contrast + reduced motion: `aria-pressed=true/true`, a fényjel Canvas
  számított opacity `0.62`.
- Böngésző warning/error: `0`.
- `node --check quiet-intelligence.js`: megfelelt.
- `node --test tests/static-contract.test.mjs`: `1/1 passed`.

Részstátusz: `v18p7_single_active_reading_plane_ready_for_review`.
Személyes vizuális elfogadás: `nincs`; Gábor további finomítást jelzett.
Teljes témastátusz: `visual_world_prototype_pending_personal_review`.

## 2026-08-14 — v18p6 simított fénytörés és aktív ablakréteg

Gábor v18p5 személyes ellenőrzése két hibát talált: a felületi fénytörések
pixelesek voltak, és több felület megnyitásakor a rögzített típusonkénti
rétegsorrend nem az utoljára használt ablakot tartotta elöl. A v18p5 ezen két
részlete elutasított köztes állapot; a v22 vizuális alap és a v18p4 Widget
személyes elfogadása változatlan.

### Folytonos fénytörési forrás

- Az alacsony felbontású köztes textúra és a kemény `fillRect`-pontok helyett
  a v22 részecskeenergia 2048 mintás, simított irányprofilt ad.
- A fényudvar, anyagmag és cián törési él folytonos, kerekített `Path2D`
  vonalrétegekből épül; a mikrostruktúra halvány, antialiasolt körökből áll.
- A menü- és felületi Canvas legalább 2× célraszteren rajzolódik, legfeljebb
  3× eszközpixelsűrűséggel.
- A statikus review-kapu eseményvezérelt: hover, fókusz és méretváltás rajzol
  újra, nyugalomban nincs folyamatos animációs ciklus.

### Utolsó aktiválás szerinti ablakréteg

- A munkatér, kontextusréteg, kereső és Widget közös monoton rétegsorrendet
  használ.
- Pointeres aktiválás és billentyűfókusz egyaránt előrehozza a felületet.
- Az aktív felület bezárásakor a legmagasabb még látható felület lesz aktív.

### Mért runtime-eredmények

- 1280×720: `workspace 62 < context 64 < search 66`; kereső bezárása után a
  kontextus, annak bezárása után a munkatér került előre.
- 1920×1080: minden létrejött felületi fénytörés
  `continuous-v22-profile-2048`, minimum célraszter `2,00×`; képi ellenőrzésen
  a vonalak folytonosak voltak.
- 720×560 100% és 200%: a dokumentum mérete `720×560`, overflow nincs.
- 720×560 @ 200%: a keresőből nyitott munkatér `z=68`, kontextus `z=62`;
  az újranyitott kereső `z=70` értékkel került legfelülre.
- Mind a tíz Reveal Canvas `event-driven-static`; hover/fókusz alatt a mért
  `refractionFlow=1.000`.
- Böngészőnapló: `0` warning/error.
- `node --check quiet-refraction.js`: megfelelt.
- `node --check quiet-intelligence.js`: megfelelt.
- `node --test tests/static-contract.test.mjs`: `1/1 passed`.

Részstátusz:
`v18p6_smooth_refraction_and_active_window_stack_ready_for_review`.
Személyes vizuális elfogadás: `nincs`; a v18p6 külön személyes review-kapu.
Teljes témastátusz: `visual_world_prototype_pending_personal_review`.

## 2026-08-20 — v18p9 központi beszéd-részecske PREVIEW

- A `Beszélgetés` állapot a központi v22-alapú részecskemezőn
  `speech-resonance-preview` mozgást aktivál. Két, 520 ms távolságú runtime
  képkocka eltérő volt; a mező ténylegesen újrarajzolódik.
- `Írás` módban a mező `still`; csökkentett mozgás mellett a Beszélgetés
  mód is `still`. Konzol: `0` warning/error.
- Képi korrekció: a kezdeti háttérfelhő-elhelyezés elutasítva. A mozgó
  szemcsék most kizárólag a fényrés előtti, megvilágított hajtott felületen
  rajzolódnak; a jel mögötti sötét térből ki vannak zárva.
- A validáció állapot-, Canvas-atribútum- és képkockaszintű; nem igazol
  élő hangkövetést. Mikrofon-, audioanalízis-, Core- és Gateway-kötés nincs.
- Státusz: `new_pending_personal_review`.

## 2026-08-14 — v18p5 v22-alapú menüfény statikus precíziós kapu

A v18p4 személyesen elfogadott Widget-identitás és teljes elrejtés érintetlen.
Ebben a körben kizárólag a tíz Quiet Reveal menüjel aktív fényforrása,
címgeometriája, minimum-desktop olvasási síkja és hozzáférhetőségi elérése
változott.

### Forrás- és képi döntés

- Az aktív oldal- és alsó jelek már nem a v26 kis marker-ROI-kat nagyítják.
- Mind a tíz jel a személyesen elfogadott v22 részecskemezőből képzett
  függőleges/vízszintes elefántcsont–arany–cián fényrést használ.
- A cím megjelenésekor a fényrés célhossza a tényleges HU/EN szövegdobozból
  számolódik; a jobb oldali szöveg normál koordinátarendszerben, befelé nyílik.
- A `data-motion-gate="static"` aktív, ezért ez statikus képi kapu, nem
  animációs elfogadás.
- Önálló Full HD menümaster nem készült: a Canvas a valódi Full HD/4K v22
  mezőt vetíti át irányított fényréssé. Ezt nem nevezzük külön Full HD
  menüassetnek.

### A javított 200%-os kompozíció

Az első 720×560 @ 200% képi futás nem felelt meg: a háttér-fókusz, a
kommunikáció és két menücím egyszerre keveredett az aktív olvasási síkba. A
futás elutasított köztes állapot volt. A javítás után 150/200%-os minimum-
desktop nézetben a háttér-fókusz és kommunikáció rejtve marad, és a hoverelt
menücím az egyetlen aktív olvasási sík. A korábban 900 px alatt teljesen
elrejtett kontraszt-, csökkentett mozgás- és nyelvváltó sáv visszakerült.

### Pontos runtime-mátrix

| Méret / nagyítás | HU | EN |
| --- | --- | --- |
| 1280×720 / 100% | 10/10 viewport, 10/10 lefedés, minimum 1,159 | 10/10 viewport, 10/10 lefedés, minimum 1,152 |
| 1280×720 / 130% | 10/10 viewport, 10/10 lefedés, minimum 1,128 | 10/10 viewport, 10/10 lefedés, minimum 1,123 |
| 1280×720 / 150% | 10/10 viewport, 10/10 lefedés, minimum 1,062 | 10/10 viewport, 10/10 lefedés, minimum 1,062 |
| 1280×720 / 200% | 10/10 viewport, 10/10 lefedés, minimum 1,062 | 10/10 viewport, 10/10 lefedés, minimum 1,058 |
| 720×560 / 150% | 10/10 viewport, 10/10 lefedés, minimum 1,100 | 10/10 viewport, 10/10 lefedés, minimum 1,095 |
| 720×560 / 200% | 10/10 viewport, 10/10 lefedés, minimum 1,128 | 10/10 viewport, 10/10 lefedés, minimum 1,132 |

Minden sorban `10/10` aktív jel `refractionFlow=1.000`, és `10/10` forrás
`v22-accepted-identity-directional-field`. A 720×560 @ 200% a11y-sáv mért
dobozmérete `324,54×44 px`, jobb széle `712 px`, tehát a viewporton belül és
kattintható marad. A leghosszabb `Tulajdonos és folytonosság` / `Owner and
continuity` jobb oldali cím képen is ellenőrizve; nincs kilógás vagy második
címke alatta.

A teljes megjelenített-vonal forrásaudit `10/10` navigációs jelet, `37/37`
fejléc-/munkafelület-/kommunikációs felületi Canvas-élt és `3/3` Widget-
emblémaréteget talált v22 forráson. A felületi élek
`v22-accepted-identity-directional-field`, a szöveg nélküli Widget-rétegek
`v22-accepted-identity-field-no-text` forrást jelentenek.

### További ellenőrzések

- mind a tíz natív menügomb külön programozott billentyűfókuszban aktiválta a
  saját v22 fényét; a fizikai host-Tab-sorrend továbbra is nyitott;
- high contrast és reduced motion egyszerre: mindkét `aria-pressed=true`, a
  megfelelő osztály aktív, a mozgáskapu `static`; a 10/10 menüaudit megfelelt;
- böngészőnapló: `0` warning/error;
- `node --check quiet-refraction.js`: megfelelt;
- `node --check quiet-intelligence.js`: megfelelt;
- `node --test tests/static-contract.test.mjs`: `1/1 passed`;
- `theme-manifest.json` és `quiet-intelligence.tokens.json`: érvényes JSON;
- `git diff --check -- .`: megfelelt;
- a v22 és v26 Blender master `git diff --quiet HEAD -- ...`: változatlan.

Részstátusz: `v18p5_menu_refraction_static_precision_ready_for_review`.
Személyes vizuális elfogadás: `nincs`; Gábor döntése szükséges.
Teljes témastátusz: `visual_world_prototype_pending_personal_review`.
