# KNOWLEDGE 21.2 — Alpha-minimum és integritási kötés

**Állapot:** technikailag implementált, automatizáltan önellenőrzött
**Személyes elfogadás:** nem történt

## Lezárt ötös csomag

1. `21.2-K`: hat új, kétnyelvű alapismeret.
2. `21.2-L`: hat új, kétnyelvű alapismeret.
3. `21.2-M`: hat új, kétnyelvű alapismeret.
4. Teljes, nyolc domaint ellenőrző, minimum 80 fogalmas read-only katalógus.
5. Exact release-manifest- és Birth State-integritási kötés.

A katalógus 13 packból és 80 egyedi fogalomból áll. Lekérdezhető stabil
azonosító és domain szerint, de nem ad authority-t, nem ír memóriát és nem
indít végrehajtást.

## Biztonsági invariáns

Birth State csak akkor köthető a Foundation Knowledge release-hez, ha a packok
azonosítója, sorrendje, elemszáma és SHA-256 digestje egyaránt egyezik, továbbá
a digestet a kanonikus release-manifest exact útvonalon tartalmazza.

## Következő irány

A következő csomag a katalógus Core-oldali szolgáltatása, a kognitív input/output
kapcsolat és a Dashboardnak adható payloadmentes, lokalizált állapot lesz.
