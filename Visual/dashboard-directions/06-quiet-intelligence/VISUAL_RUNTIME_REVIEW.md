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
