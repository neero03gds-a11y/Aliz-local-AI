# Quiet Intelligence — Mac-Codi átadás

## 2026-08-20 — v18p8 tartós Quiet világ és valódi ablakrétegek

### PERSONALLY_ACCEPTED_REUSED

- A v22 Blender master és Full HD/4K identitásalap változatlan.
- A v18p4 fejléc-, teljes és visszahozó Widget-identitásjel, valamint a teljes
  elrejtés változatlanul személyesen elfogadott; ez a kör nem módosította.

### TECHNICAL_ONLY

- A v18p8 kizárólag a Mac HTML/CSS/JavaScript PREVIEW felület ablakréteg-
  kezelését javítja. Új Blender- vagy külső asset nincs.
- A v18p6 2048 mintás, v22-alapú folytonos fénytörése változatlan forrás.

### REJECTED

- A v18p7 egyetlen aktív olvasási síkja: a háttérablakok `inert` állapotba
  kerültek, eltűntek, a fő Quiet világ és kommunikáció pedig rejtődött.
- A 720×560 méreten kilógó, alsó találatokat és bezárást elérhetetlenné tevő
  keresőkompozíció.

### NEW_PENDING_REVIEW

- A központi Quiet világ, a fényforma és a fő fókuszréteg mindig látható
  marad; a munkatér, kontextus és kereső valódi, olvashatóan fedett ablakok.
- Minden látható felület interaktív marad; az utoljára pointerrel vagy
  billentyűzettel aktivált felület kerül legfelülre, de a többi nem tűnik el.
- Bezáráskor a következő legfelső felület kerül előre; nincs típusalapú,
  rögzített előnyt élvező első ablak.
- A kereső maximum `76vh`, belsőleg görgethető, a felső `×` bezárás minden
  támogatott desktop méreten elérhető.
- 1280×720 HU: három nyitott felület látható és interaktív; kereső `z=66`,
  kontextus `z=64`, munkatér `z=62`; bezárási sorrend
  `search → context → workspace`.
- 720×560 HU 100% és HU/EN 200%: dokumentum pontosan a viewport mérete,
  overflow nincs; az utolsó keresési találat belső görgetéssel látható, a
  bezárás közben is elérhető.
- HU→EN váltás megőrzi a nyitott felület állapotát és a kontextuscímet
  (`Idő → Time`).
- A `76vh` belső keresőgörgetés megmarad; 720×560 méreten a dokumentum nem
  lóg ki. A többablakos minimum-desktop személyes képi kontroll továbbra is
  nyitott.
- Státusz: `v18p8_persistent_world_window_stack_ready_for_review` és
  `visual_world_prototype_pending_personal_review`.

Módosított fájlkör: `index.html`, `quiet-intelligence.css`,
`quiet-intelligence.js`, `tests/static-contract.test.mjs`,
`theme-manifest.json` és a meglévő Quiet review/spec/handoff dokumentumok.
Blender, Core, Alpha, Presentation, Distribution, platformadapter és más téma
nem módosult. Git-művelet nem történt.

## 2026-08-14 — v18p6 simított fénytörés és aktív ablakréteg

### PERSONALLY_ACCEPTED_REUSED

- A v22 Blender master és Full HD/4K render érintetlen kanonikus vizuális alap.
- A v18p4 fejléc-, teljes és visszahozó Widget-identitásjel, valamint a teljes
  elrejtés változatlanul személyesen elfogadott; a v18p6 ezeket nem módosítja.

### TECHNICAL_ONLY

- A v26 marker master és mezők történeti/kompatibilitási checkpointok.
- A v18p6 a v22 mezőből 2048 mintás, simított, folytonos irányprofilt képez,
  majd legalább 2× célraszteren rajzolja a felületi és menüfényeket. Ez runtime
  eljárás, nem új Full HD menümaster vagy Blender-asset.

### REJECTED

- A v18p5 kemény téglalapokra és alacsony felbontású köztes textúrára épülő,
  képen pixeles felületi fénytörése.
- A felülettípushoz rögzített rétegsorrend, amelyben az elsőként megnyitott vagy
  magasabb alaprétegű ablak eltakarhatta a később aktivált munkafelületet.

### NEW_PENDING_REVIEW

- A v18p6 folytonos, kerekített élű, v22-alapú felületi fénytörése.
- A munkatér, kontextus, kereső és Widget utolsó pointeres vagy billentyűzetes
  aktiválás szerinti rétegsorrendje; bezáráskor a következő látható felület
  kerül előre.
- 1280×720 runtime: megnyitás után `workspace 62 < context 64 < search 66`;
  bezáráskor előbb a kontextus, majd a munkatér lett aktív.
- 1920×1080 runtime: minden létrejött felületi Canvas
  `continuous-v22-profile-2048`, minimum célraszter `2,00×`.
- 720×560 100% és 200%: dokumentumméret pontosan `720×560`, nincs
  dokumentum-overflow; 200%-on a később aktivált kereső `z=70` értékkel a
  munkatér (`z=68`) és kontextus (`z=62`) elé került.
- Böngésző warning/error: `0`. A statikus menürajzolás
  `event-driven-static`, így nyugalomban nincs folyamatos Canvas-terhelés.
- Státusz: `v18p6_smooth_refraction_and_active_window_stack_ready_for_review`
  és `visual_world_prototype_pending_personal_review`.

Módosított fájlkör: `index.html`, `quiet-intelligence.js`,
`quiet-refraction.js`, `tests/static-contract.test.mjs`, `theme-manifest.json`
és a meglévő Quiet specifikáció/review/handoff dokumentumok. Blender, Core,
Alpha, Presentation, Distribution, platformadapter és más téma nem módosult.
Git-művelet nem történt. A worktree-ben korábbról módosított
`Blender/LAYER_DECOMPOSITION_MANIFEST.md` nem ennek a körnek az eredménye.

## 2026-08-14 — v18p5 v22-alapú menüfény precíziós kapu

### PERSONALLY_ACCEPTED_REUSED

- A v22 Blender master és Full HD/4K render érintetlen kanonikus alap.
- A v18p4 fejléc-, teljes és visszahozó Widget-identitásjel, valamint a teljes
  elrejtés változatlanul személyesen elfogadott. Ebben a körben nem módosult.

### TECHNICAL_ONLY

- A v26 marker master és mezők megmaradnak történeti/kompatibilitási
  technikai adatként, de a v18p5 aktív navigáció nem használja őket.
- Önálló Full HD menümaster nincs. A v18p5 Canvas a valódi Full HD/4K kapuval
  rendelkező v22 részecskemezőt vetíti át irányított fényréssé; ez nem külön
  Full HD menüasset.

### REJECTED

- A v26 kis ROI-jainak aktív menüjelként történő nagyítása.
- A 720×560 @ 200% első köztes állapota, ahol háttérszöveg, kommunikáció és
  két menücím egyszerre keveredett az olvasási síkba.
- A teljes jobb oldali gomb tükrözése, kifelé nyíló/kilógó cím, generikus
  keret vagy személyesen nem jóváhagyott mozgás továbbra sem elfogadható.

### NEW_PENDING_REVIEW

- A tíz HU/EN cím v22-alapú irányított, saját szövegdobozára mért
  fénytörése.
- A 150/200%-os minimum-desktop egyolvasási sík és a visszahozott kompakt
  kontraszt/mozgás/nyelv sáv.
- Mért eredmény: 1280×720 HU/EN 100/130/150/200% és 720×560 HU/EN 150/200%
  minden futásában `10/10` viewport, `10/10` címlefedés, `10/10` v22 forrás.
  Minimum lefedési arány `1,058`, böngésző warning/error `0`.
- Teljes vonalforrás-audit: `10/10` menüjel, `37/37` felületi él és `3/3`
  Widget-embléma Canvas v22 forrású.
- High contrast + reduced motion együtt megfelelt; minden menü külön
  programozott billentyűfókuszban aktiválta a fényét. A natív fizikai
  Tab-sorrend és többplatformos hostteszt nyitott.
- Státusz: `v18p5_menu_refraction_static_precision_ready_for_review` és
  `visual_world_prototype_pending_personal_review`.

Módosított fájlkör: `index.html`, `quiet-intelligence.css`,
`quiet-refraction.js`, `tests/static-contract.test.mjs`, `theme-manifest.json`
és a meglévő Quiet specifikáció/review/handoff dokumentumok. Blender, Core,
Alpha, Presentation, Distribution, platformadapter és más téma nem módosult
ebben a v18p5 Mac-körben. A worktree-ben korábbról módosított
`Blender/LAYER_DECOMPOSITION_MANIFEST.md` külön Blender-handoff eredménye;
Mac-Codi ne tulajdonítsa ennek a körnek. Git-művelet nem történt.

## 2026-08-14 — v18p4 Widget-identitás korrekció

Az alábbi kategóriák a jelenlegi tartalmi igazságot rögzítik. Nem jelentenek új
státuszrendszert vagy integrációt; a személyes elfogadás kizárólag a lent
megnevezett v22 alapra és v18p4 Widget-részállapotra vonatkozik.

### PERSONALLY_ACCEPTED_REUSED

- `Blender/quiet_intelligence_pixel_particle_master_fhd_v22.blend` és a belőle
  készült 1920×1080/3840×2160 identitásalap változatlanul újrahasznált.
- A v18p4 fejléc-, teljes és visszahozó Widget-identitásjel, valamint a teljes
  elrejtés Gábor által személyesen elfogadott. Az elfogadás erre a pontos
  részállapotra vonatkozik, nem a teljes HTML-felületre, menükre vagy mozgásra.

### TECHNICAL_ONLY

- `Blender/quiet_intelligence_concept_markers_fhd_v26.blend`, a v26 markermezők
  és a korábbi screenshot-baseline-ok technikai bizonyítékok.
- A markerkompozíció Full HD, de az egyedi forrás-ROI-k 29×214 és körülbelül
  70×30 pixelesek; külön Full HD menümaster nincs.

### REJECTED

- A v17 szöveget tartalmazó `top_widget` kivágás nem használható aktív
  Widget-emblémaként.
- A v18p3 teljes Widget-jelét egy örökölt `.widget-mark span` szabály
  generikus, háromágú CSS-kite formára cserélte. A fájlhivatkozás v22 volt, de
  a tényleges böngészős sziluett nem; ez a rész elutasított.
- A teljes jobb oldali gomb tükrözése, a viewporton kívülre nyíló címek,
  generikus keretek és a személyesen nem jóváhagyott animáció nem tartható meg.
- A Widget mozgatásakor tapasztalt alaphelyzetre ugrás és a Projects alsó
  elemét blokkoló kommunikációs réteg a v18p3-ban javítva lett.

### NEW_PENDING_REVIEW

- A `v18p4` Mac HTML/CSS/JavaScript/Canvas checkpoint Widget-identitásjele és
  teljes elrejtése már személyesen elfogadott. A tíz címgeometriából számolt
  fénytörés, a további Widget-mozgás/paritás részletei, a teljes HU/EN felület
  és a teljes Visual World továbbra is külön review-kapu.
- Az alapértelmezett mozgáskapu `static`. Új vagy végleges animáció csak Gábor
  statikus képi döntése után készülhet.
- A személyesen elfogadott fejlécjel, teljes Widget-jel és visszahozó jel ugyanazt az érintetlen
  `quiet_fhd_live_v22.png` sziluettet használja. A régi clip-path, gradient és
  animációs felülírás célzottan semlegesítve; az élő felirat külön maradt.
- Státusz: `visual_world_prototype_pending_personal_review`.

Mért 1280×720 runtime: HU és EN oldalon `20/20` cím viewporton belül, minden
fénycél hosszabb a saját címénél, az öt jobb oldali cím között `0` átfedés.
Mind a tíz tartomány a saját munkaterét nyitja. A teljes Widget-út, a három
projekt, keresés, 6/6 kontextus, PREVIEW intentek, HU/EN másolat, reduced motion
és high contrast ellenőrzése megfelelt. A Widget valódi húzása és tartós
pozíciója újratöltés után is megfelelt. A fizikai natív Tab-sorrend, a
platformhostok, többmonitoros működés és a személyes Safari-vizuális döntés
nyitott.

Ebben a munkamenetben Blender-, Core-, Alpha-, Presentation-, Distribution-,
platformadapter- és Git-művelet nem történt.

## Windows Blender-átvétel — 2026-08-13

A Windows gépen leállított Blender-munka fájlszinten átvételre és
ellenőrzőösszeggel egyeztetésre került. Az elfogadási szintek nem mosódnak
össze:

- személyesen kijelölt kanonikus vizuális alap:
  `Blender/quiet_intelligence_pixel_particle_master_fhd_v22.blend`;
- legfrissebb menüfény-technikai checkpoint:
  `Blender/quiet_intelligence_concept_markers_fhd_v26.blend`;
- a v26 állapota:
  `concept_derived_marker_prototype_pending_personal_review`;
- Core-, Alpha-, Presentation- és élő UI-integráció: nincs.

A Gitben a v22 reprodukálható Full HD/4K alapja, a v26 concept-derived
marker csomagja, valamint a közös réteg-, állapot-, gyártási és
assetdokumentáció marad meg. A v1–v21 történeti kísérletek, az elutasított
v23–v25 irányok, a `.blend1` backupok és a köztes renderkészletek nem
kanonikus kiadási források.

A Windows-átvétel idején a következő vizuális kapu még a v26 fénymezők pontos
UI-elhelyezése volt. A későbbi v18p5 Mac-kör ezt aktív runtime-forrásként
meghaladta: a navigáció most v22-alapú irányított mezőt használ, a v26 csak
technikai checkpoint. A v18p5 személyes vizuális elfogadása továbbra is
nyitott. A Mac Blender 5.2.0 LTS háttérmódja ezen a gépen már üres
jelenettel is Metal-backend inicializáció közben összeomlik, ezért ez
környezeti korlátként van rögzítve; a Windows Blender build-, render- és
újranyitási ellenőrzései sikeresek voltak.

## Állapot — Mac-Codi technikailag átvette (2026-08-10)

Elkészült egy önálló desktop `visual_world_prototype`. Nem a Dashboard Shell
átszínezése: saját Quiet Reveal navigációja, fényből nyíló munkatere,
világba illesztett kommunikációja és saját Widgetje van.

Pontos státusz:

`visual_world_prototype_pending_personal_review`

Mac-Codi ellenőrzése lezárult. A prototípus a kanonikus munkafában követett
fájlokból áll, a statikus szerződésteszt, JavaScript-szintaxis, JSON-validáció,
assethivatkozások és a kritikus baseline-ok megfeleltek. A helyi runtime-próba
igazolta a funkcióbelépést, a Projects munkatér nyitását/zárását és a saját
Widget módot, böngészőhiba nélkül. Ez technikai átvétel, nem Gábor személyes
vizuális vagy használati elfogadása.

Nem állítható róla személyes elfogadás, Core-/Alpha-integráció vagy platformon
való működés. Minden adat `PREVIEW`; a műveleti vezérlők csak szándékot
szemléltetnek.

## Elkészült prototípus

- nyugodt alapjelenet és a személyesen elfogadott v22 identitásalap külön
  előre kinyert reaktív Canvas-réteggel;
- tíz Quiet Reveal funkcióbelépés oldalsáv nélkül;
- gyorskereső `Cmd/Ctrl+K` billentyűvel;
- nyitás, bezárás és peremfénnyé visszacsukás;
- teljes Feladatok és projektek PREVIEW vertikum;
- írás, diktálás és beszélgetés vizuális állapotai;
- világba integrált, felfelé növő kommunikáció;
- saját Quiet Intelligence Widget teljes PREVIEW-paritással, tartós
  mozgatással, dokkolással, elrejtéssel és oldalra csukással;
- környezeti kontextusbelépések;
- magyar–angol előnézeti váltás;
- reduced-motion és high-contrast előnézet;
- desktop kompozíciós töréspontok 1440, 1024 és 720 CSS px körül.

## Módosított és új fájlok

- `index.html`
- `quiet-intelligence.css`
- `quiet-intelligence.js`
- `quiet-refraction.js`
- `quiet-refraction-data.js`
- `theme-manifest.json`
- `README.md`
- `QUIET_INTELLIGENCE_THEME_SPEC.md`
- `MOTION_AND_AUDIO_SPEC.md`
- `CORE_UI_STATE_CONTRACT.md`
- `NAVIGATION_AND_WORKSPACE_SPEC.md`
- `ACCESSIBILITY_VISUAL_MATRIX.md`
- `FUNCTION_PARITY_MATRIX.md`
- `QUIET_WIDGET_SPEC.md`
- `ASSET_AND_LICENSE_MANIFEST.md`
- `KNOWN_DEVIATIONS.md`
- `CONSISTENCY_AUDIT.md`
- `VISUAL_RUNTIME_REVIEW.md`
- `tests/static-contract.test.mjs`

## Lefuttatott ellenőrzések

- JavaScript szintaktikai ellenőrzés: sikeres;
- statikus Visual World szerződésteszt: sikeres;
- JSON-validáció: sikeres;
- `git diff --check`: sikeres;
- hivatkozás- és tiltott Shell-minta ellenőrzés: sikeres.

## Ismert hiányok és kapuk

- A runtime- és screenshot-baseline teszt elkészült, de Gábor személyes
  vizuális és használati elfogadása továbbra is `pending_personal_review`.
- A v22 védjegyforma személyesen elfogadott, szerkeszthető Blender-forrásként
  változatlan. A Mac UI reaktív rétegei, menüi, Widgetje és teljes kompozíciója
  még személyes review-ra vár; Blender ebben a munkacsomagban tiltott volt.
- A magyar–angol főszöveg- és kontextusaudit elkészült; a PREVIEW tulajdonnevek
  és terméknevek szándékosan nyelvfüggetlenek.
- A 130%, 150% és 200% böngészős szövegnagyítás runtime tesztje elkészült.
  Képernyőolvasó-, Windows-, Linux- és többmonitoros hostteszt nem történt.
- A többi funkciótartomány saját belépési felületet kapott, de csak a Projects
  út teljes vertikum.

## Szigorú bekötési határ

Mac-Codi csak adat- és intentszerződést köthet később a prototípushoz. Tilos a
Dashboard Shell oldalsávját, fejlécét, panelrácsát, modális geometriáját vagy
ablakanimációját visszaemelni. Ha a Core-bekötés után a régi Shell elrendezése
felismerhető, az integráció elutasítandó.

Presentation-szinkron, Core-, Alpha-, platformadapter- és Blender-módosítás
nem történt. A korábbi kanonikus Git-követés állapotát ez a helyi munkamenet
nem változtatta; `git add`, commit, push vagy merge nem történt. További
integráció csak a személyes vizuális review után kezdhető.

## Pontos runtime-teszteredmények

| Teszt | Eredmény |
| --- | --- |
| Nagy desktop alapnézet | 1440×900; dokumentum 1440×900; nincs overflow; 10 Quiet Reveal tartomány + 2 közvetlen belépés; 0 console warning/error. |
| Nagy desktop Projects | munkatér `projects`; cím és fókusz helyes; 1440×900; nincs overflow. |
| Közepes desktop Projects | 1180×760; dokumentum 1180×760; 0 kilógó gomb. |
| Minimum desktop Projects, első futás | 720×560; 4 kilógó vezérlő — javítási kaput nyitott. |
| Minimum desktop Projects, javítás után | 720×560; dokumentum 720×560; 0 kilógó vezérlő; 0 látható, 44 px alatti fő célterület. |
| Projektváltás | `Cognition 20.x` kiválasztásakor a részlet `Szemantikus állapotmodell`; működik. |
| Kommunikáció | bevitelt követően 2 előzménysor és `processing` állapot; nincs Core-művelet. |
| Műveleti intent | natív review-dialog megnyílik; PREVIEW-korlátot közöl. |
| Visszacsukás | 1 peremfény létrejön; visszanyitás működik. |
| Widget | 1280×720 runtime-ban kb. 430×275 px teljes nyitott PREVIEW; külön v22 embléma és élő felirat; három mód, előzmény, állapotok, dokkolás, tartós mozgatás, elrejtés/visszahozás, kitűzés és Dashboard-visszanyitás működik. |
| Lokalizáció | `hu → en`; fő állapotcím: `The system is ready.` |
| Angol Projects vertikum | cím, 5 részletcímke, 3 művelet és 4 feladatlépés angolra vált; 0 runtime hiba. |
| Mind a 10 tartomány | mindegyik a saját kanonikus címével, látható munkatérben nyílik meg és bezárható. |
| Gyorskereső | `Ctrl+K`; látható és fókuszált; `Escape` bezárja. |
| Kontextusréteg | Naptár megnyílik; záráskor a fókusz visszatér a dátum kiváltójára. |
| Reduced motion | aktív osztály; számított animációidő 0,001 ms. |
| High contrast | aktív osztály; erősített élek és explicit címkék. |
| Alap olvashatóság | 1440×900 alapnézet: 0 darab 12 px alatti látható felirat; 0 darab 4,5:1 alatti látható szöveg a mért háttérhez képest. |
| Szövegnagyítás — nagy desktop | 130% megfelelt. A korábbi 150/200%-os baseline `failed_visual_layout` volt; javítás után 150%: 666/819 px, 200%: 666/928 px fedett, görgethető munkatér, háttérréteg és chat nélkül; vizuálisan újraellenőrizve. |
| Szövegnagyítás — minimum desktop | 130% megfelelt. Javítás után 150%: 372/664 px, 200%: 372/1045 px egyoszlopos belső görgetés; a három projekt teljesen látszik, a fő művelet aktiválható; vizuálisan újraellenőrizve. |
| Fókuszszerződés | 10/10 Quiet Reveal belépés natív `button`, mind külön fókuszálva aktiválta a címhez mért fénytörést; hagyományos téglalapkeret nincs. A beépített browser runtime natív fizikai Tab-sorrendet nem biztosított, ezért valódi billentyűzetes hostteszt nyitott. |
| Magyar–angol copy-audit | angol módban 0 magyar fő navigációs, Projects-, állapot- vagy kontextuscímke; 6/6 kontextus angol; dátum és projektértékek is váltanak. |
| High contrast mérés | 1440×900 Projects baseline; 70 látható levélszöveg; minimum mért kontraszt 7,24:1; 7:1 alatti elem 0. |
| Runtime napló | 0 warning, 0 error. |
| Szemantikai audit | 0 duplikált ID; 0 névtelen gomb; 1 `main`, 2 `nav`; 32 látható fókuszolható elem az alapnézetben. |

Baseline-ok:

- `tests/baselines/desktop-large-idle-1440x900.png`;
- `tests/baselines/desktop-large-projects-1440x900.png`;
- `tests/baselines/desktop-medium-projects-1180x760.png`;
- `tests/baselines/desktop-minimum-projects-720x560.png`;
- `tests/baselines/desktop-large-widget-1440x900.png`.
- `tests/baselines/desktop-large-projects-text-130.png`;
- `tests/baselines/desktop-large-projects-text-150.png`;
- `tests/baselines/desktop-large-projects-text-200.png`;
- `tests/baselines/desktop-minimum-projects-text-130.png`;
- `tests/baselines/desktop-minimum-projects-text-150.png`;
- `tests/baselines/desktop-minimum-projects-text-200.png`;
- `tests/baselines/desktop-large-projects-high-contrast-1440x900.png`.

## Vizuális forrásigazság

Elsődleges specifikáció:

- `QUIET_INTELLIGENCE_THEME_SPEC.md`
- `quiet-intelligence.tokens.json`
- `MOTION_AND_AUDIO_SPEC.md`

Közös témaszerződés:

- `../GLOBAL_THEME_SHELL_SPEC.md`

Jóváhagyott fő referenciák:

- `quiet-intelligence-dashboard-static-v2.png`
- `quiet-intelligence-system-status-v1.png`
- `quiet-intelligence-tasks-projects-v1.png`
- `quiet-intelligence-approvals-v1.png`
- `quiet-intelligence-memory-knowledge-storage-v2.png`
- `quiet-intelligence-ai-providers-v4.png`
- `quiet-intelligence-capabilities-integrations-platform-monitors-v1.png`
- `quiet-intelligence-owner-continuity-v1.png`
- `quiet-intelligence-appearance-audio-personalization-v1.png`
- `quiet-intelligence-notifications-activity-v1.png`
- `quiet-intelligence-communication-state-board-v1.png`
- `quiet-intelligence-widget-states-v1.png`
- `quiet-intelligence-tablet-v1.png` — archivált kutatási referencia
- `quiet-intelligence-mobile-v1.png` — archivált kutatási referencia

A korábbi `v1`–`v3` képek kísérletek. Azonos felületből mindig a fent megjelölt
legutóbbi jóváhagyott változat az irányadó.

## Megbonthatatlan védjegyszabály

Az eredeti hajtott-fényforma a téma védjegye. Minden nézetben pontosan ugyanaz
a sziluett és anyagkarakter marad:

- hosszú, sötét vízszintes ív;
- magas, aszimmetrikus elefántcsont–arany csúcs;
- lefelé futó finom cián él;
- sötét, finoman mintázott, térbeli anyag.

Nem készülhet felületenként új változat. Csak a méret, elhelyezés, fényerő és
az állapot által vezérelt finom alakreakció változhat.

## Kötelező állapotok

### Aktuális v18p9 technikai előnézet

- A központi Canvas-részecskemező `conversation` / `speaking` állapotban
  látható, fáziseltolásos rezonanciamozgást használ; `idle` / `writing`
  állapotban nyugodt.
- Ez nem élő hangkövetés: csak a helyi PREVIEW állapotgép mozgatja. A
  későbbi hangadapter a formát és a reduced-motion korlátot megtartva adhat
  hozzá valós amplitúdót.
- Nem személyesen elfogadott új vizuális alap, hanem
  `NEW_PENDING_REVIEW`; a v22 accepted master és a v18p4 Widget-identitás
  változatlanul `PERSONALLY_ACCEPTED_REUSED`.

1. `idle` — szinte álló forma, lassú peremfény-légzés.
2. `listening` — cián él ébred a felhasználó felőli oldalon.
3. `dictating` — finom cián mikrorefrakciók a hangból.
4. `processing` — meleg arany fény halad befelé a rétegeken.
5. `speaking` — az arany-elefántcsont él a hang ritmusára deformálódik.
6. `warning` — borostyán figyelemjelzés.
7. `locked` — szürke-fekete anyag, arany-vörös él.

Az állapotváltás nem cserél assetet és nem változtatja meg a védjegy alapvető
sziluettjét.

## Megvalósítási szerkezet

Javasolt komponensek:

```text
QuietIntelligenceTheme
├── QuietHeader
├── TrademarkLightForm
├── WorkspaceSurface
├── FoldedLightEntity
├── SelectedDetailLayer
├── EdgeWorkspaceSignal
├── CommunicationDock
├── QuietWidget
└── ResponsiveQuietLayout
```

A tartalom és a Core-szerződések ne kerüljenek a témakomponensekbe. A téma
csak a meglévő Dashboard-adatokat és műveleteket jelenítse meg.

## Desktop adaptációs szabály

- Nagy desktop: legfeljebb két elsődleges információs réteg és nagy negatív tér.
- Közepes desktop: kompakt védjegyforma, egy munkatér és annak részlete.
- Minimum desktop: egyetlen elsődleges munkatér, minimum 720×560 hostméret.
- Az írás–diktálás–beszélgetés minden támogatott desktop méreten elérhető.
- Aktív összecsukott munkaterületet vékony peremfény jelez.

## Widget

- Saját Quiet Intelligence Widget, nem a Föld–gyűrű grafika.
- Nincs külön állapotjelző doboz: a védjegyforma fénye és mozgása jelez.
- A chat egy sorból lefelé bővül.
- A vezérlők csak rámutatásra vagy fókuszra jelennek meg.
- Oldalra csukva csak fényrés és visszanyíl marad.
- A hárompontos menü nem lóghat ki a képernyőről.

## Interakciós alapelv

- Nincs hagyományos oldalsáv, kártyarács vagy állandó gombsor.
- A funkció helyét fényvillanás, fénytörés vagy kiszűrődő fény jelzi.
- A kattintható szöveg finom témaszínű aurát kap.
- A munkafelületek összecsukhatók; az aktív ablakok oldalsó fényréssel
  jeleznek.
- A fejléc hasznos adatai kattinthatók: óra, dátum, hely, időjárás, hálózat,
  tulajdonos és Widget.

## Megvalósítási sorrend

1. Theme tokenek és reszponzív töréspontok.
2. Védjegyforma reprodukálása és állapotvezérelt shader/animáció.
3. Fejléc és kommunikációs sáv.
4. Általános munkafelület- és részletréteg-komponensek.
5. Asztali felületek bekötése a meglévő funkciókhoz.
6. Widget és oldalra csukás.
7. Nagy, közepes és minimum desktop ablakméret-adaptáció macOS, Windows és
   Linux számára. A későbbi mobil távoli kliens külön, témától független
   termékhatár; nem ennek a Visual Worldnek a mobilnézete.
8. Hangreakció bekötése.
9. Csökkentett mozgás, kontraszt és akadálymentesség.
10. Képi regressziós ellenőrzés a jóváhagyott referenciákhoz.

## Átadási korlát

Az első implementáció nem írhatja felül a jelenlegi működő Dashboardot. A
Quiet Intelligence külön választható témaként készüljön el, és csak vizuális
jóváhagyás után válhat alapértelmezetté.
