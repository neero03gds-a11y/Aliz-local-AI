# 06 — Quiet Intelligence

A téma alapállapota szinte üres. A vezérlők, munkafelületek és kontextus csak
kérésre, eseményre vagy felismert igényre jelennek meg. Célja a nyugodt napi
használat, a természetes kommunikáció és az alacsony kognitív terhelés.

## Belépési pontok

- [Témaspecifikáció](QUIET_INTELLIGENCE_THEME_SPEC.md)
- [Mac-Codi átadás](MAC_CODI_HANDOFF.md)
- [Mozgás és hangreakció](MOTION_AND_AUDIO_SPEC.md)
- [Implementációs tokenek](quiet-intelligence.tokens.json)

## Vizuális forrásigazság

Az eredeti hajtott-fényforma a téma változtathatatlan védjegye. A jóváhagyott
asztali alapnézet:

- `quiet-intelligence-dashboard-static-v2.png`

Állapotok és eszközméretek:

- `quiet-intelligence-communication-state-board-v1.png`
- `quiet-intelligence-widget-states-v1.png`
- `quiet-intelligence-tablet-v1.png`
- `quiet-intelligence-mobile-v1.png`

Az összes jóváhagyott munkafelület pontos listája a
`MAC_CODI_HANDOFF.md` dokumentumban található. Az ugyanahhoz a felülethez
tartozó korábbi verziók kísérleti képek; implementációhoz mindig a handoffban
megjelölt legutolsó változat használandó.

## Helyi prototípusállapot — 2026-08-10

Elkészült az első önálló, Core-tól leválasztott desktop Visual World
prototípus:

- `index.html` — futtatható helyi belépési pont;
- `quiet-intelligence.css` — saját kompozíció és mozgásnyelv;
- `quiet-intelligence.js` — Quiet Reveal, munkatér, kommunikáció és Widget;
- `theme-manifest.json` — pontos státusz és bekötési határ;
- `tests/static-contract.test.mjs` — helyi szerződésellenőrzés.

A prototípus saját fényréses navigációt, világba ágyazott kommunikációt,
témaspecifikus Widgetet és egy teljes Feladatok és projektek PREVIEW vertikumot
tartalmaz. Nem Core-integrált, nem Alpha-integrált és személyesen még nincs
elfogadva. Státusza:

`visual_world_prototype_pending_personal_review`

Mobil- és tablet-Dashboard nem készül. A korábbi mobil/tablet képek archivált
vizuális kutatási anyagok.
