# Dashboard directions

**Állapot:** aktív vizuális kutatási és tématervezési munkatér.

**Kanonikus pontosítás:** a mappában jelenleg nincs kész, Core-integrált Visual
World. A képek koncepciók, a csomagok design package-ek, a működő Shell-
változatok pedig skinek vagy prototípusok. Az állapotneveket és az átvételi
kapukat a [`VISUAL_WORLD_IMPLEMENTATION_STANDARD.md`](./VISUAL_WORLD_IMPLEMENTATION_STANDARD.md)
rögzíti.

Ez a mappa váltja az orbitális nézet további tökéletesítését mint elsődleges
Visual irányt. Az itt lévő képek koncepciók: nem élő Dashboard-adatok és nem
adnak Core-, Policy- vagy végrehajtási képességet.

Eight independent dashboard concepts, ordered from `08` back to `01` as
requested. Each direction has its own folder, concept image and design notes.

| Direction | Core metaphor |
| --- | --- |
| 08 Constellation OS | System areas as abstract geometric constellations |
| 07 Layered Reality | Navigation through information-depth layers |
| 06 Quiet Intelligence | Interface appears only when context requires it |
| 05 Timeline Universe | Past, present and future as primary navigation |
| 04 Infinite Canvas | Persistent spatial work zones on a zoomable canvas |
| 03 Cognitive Landscape | Facts, hypotheses and uncertainty made visible |
| 02 Digital Ocean | Data currents, project islands and memory depth |
| 01 Living Architecture | System domains represented as connected rooms |

## Fejlesztési menet

1. Téma metaforájának és használati céljának rögzítése.
2. Statikus desktop kompozíció és funkcióelhelyezés.
3. Ablak-, oldalsáv-, chat- és Widget-változat támogatott asztali méreteken.
4. Állapotnyelv: LIVE / PREVIEW / VISION / BLOCKED.
5. Akadálymentességi és lokalizációs ellenőrzés.
6. Felhasználói vizuális jóváhagyás.
7. Önálló Visual World implementáció saját layouttal, motion rendszerrel és
   regressziós baseline-nal; a közös Dashboard Shell nem lehet kötelező sablon.
8. Csak ezután Presentation/Alpha integráció.

## Minden témára kötelező közös funkció

Az óra, dátum, hőmérséklet/időjárás és hely minden témában elérhető, kattintható
Dashboard-funkció. A részletes működés, mobil összevonás és adatvédelmi szabály a
[`SHARED_CONTEXT_UTILITIES_CONTRACT.md`](./SHARED_CONTEXT_UTILITIES_CONTRACT.md)
dokumentumban található.

Minden témához saját, a téma vizuális metaforáját használó összecsukott Widget
tartozik. A közös funkció- és assetkövetelményeket a
[`SHARED_THEME_WIDGET_CONTRACT.md`](./SHARED_THEME_WIDGET_CONTRACT.md) rögzíti.

Nem készül mobil- vagy tablet-Dashboard. A mobileszközök későbbi, külön távoli
vezérlő- és kommunikációs klienst kapnak; a régebbi témadokumentumokban szereplő
„mobil Dashboard” vagy „tablet Dashboard” ennek fényében nem kanonikus
követelmény.

Az `00-legacy-concepts/` a korábbi irányokat őrzi. A
`dashboard-energy-system/` egy részletesebben kidolgozott, többképernyős
referenciacsalád.
