# Quiet Intelligence — Mac-Codi átadás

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

A következő vizuális kapu a v26 fénymezők pontos UI-elhelyezése élő
magyar–angol feliratokkal, viewport-ellenőrzéssel és személyes vizuális
elfogadással. A Mac Blender 5.2.0 LTS háttérmódja ezen a gépen már üres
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

- nyugodt alapjelenet és egyetlen forrásból maszkolt védjegyforma;
- tíz Quiet Reveal funkcióbelépés oldalsáv nélkül;
- gyorskereső `Cmd/Ctrl+K` billentyűvel;
- nyitás, bezárás és peremfénnyé visszacsukás;
- teljes Feladatok és projektek PREVIEW vertikum;
- írás, diktálás és beszélgetés vizuális állapotai;
- világba integrált, felfelé növő kommunikáció;
- saját Quiet Intelligence Widget és oldalra csukás;
- környezeti kontextusbelépések;
- magyar–angol előnézeti váltás;
- reduced-motion és high-contrast előnézet;
- desktop kompozíciós töréspontok 1440, 1024 és 720 CSS px körül.

## Módosított és új fájlok

- `index.html`
- `quiet-intelligence.css`
- `quiet-intelligence.js`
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
- A védjegyforma átmeneti, maszkolt referenciaasset; végleges szerkeszthető
  forrás nincs, Blender pedig ebben a munkacsomagban tiltott.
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
nem történt. A prototípus kanonikus Git-követése megtörtént; további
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
| Widget | 390×132 px; saját fényforma; dashboard mód elrejtve; visszanyitás működik. |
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
| Fókuszszerződés | 10/10 Quiet Reveal belépés natív `button`, mind `tabIndex=0`; egységes 2 px, high-contrast módban 3 px fókuszkontúr. A beépített browser runtime programozott natív Tab/fókusz eseményt nem biztosított, ezért valódi billentyűzetes hostteszt nyitott. |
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
