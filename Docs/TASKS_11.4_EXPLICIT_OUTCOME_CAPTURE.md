# TASKS 11.4 — Explicit Outcome Capture

**Állapot:** helyi implementáció és célzott teszt kész; Git-rögzítés előtt

## Cél

A felhasználó egy aktív helyi feladatot rövid, saját megfogalmazású eredmény-
összefoglalóval zárhasson le. Ez a feladat kanonikus helyi állapotának része,
nem AI-által generált értékelés és nem automatikus végrehajtási napló.

## Szabályok

- csak `active` feladat zárható le eredménnyel;
- az eredmény legfeljebb 1000 karakteres, nem üres szöveg;
- rögzül hozzá a helyi forrás és időpont;
- a lezárás `completed` állapotba teszi a feladatot;
- `paused` feladatot előbb külön folytatni kell;
- a rekord a meglévő, titkosított `task.v1` tárolóba kerül, ha a Core Storage
  elérhető.

A célzott tárolási teszt a lezárt feladat eredményét is újraindítás után
ellenőrzi.

## Korlátok

Az eredményrögzítés:

- nem olvas fájlokat, képernyőt vagy vágólapot;
- nem kér AI-választ és nem küld providereknek adatot;
- nem állítja, hogy a rendszer ténylegesen elvégezte a feladatot;
- nem indít Integrationt, programot, időzítőt vagy háttérfolyamatot.

## Felületi irány

Az eredmény a Core-ban már rögzíthető, de a termékoldali kezelőfelületet a
saját Dashboard adja majd. A Local Web UI nem kap új termékfunkciót; csak
fejlesztői referencia marad. A későbbi mobilos eléréshez hitelesített
Communication és VPN-alapú kapcsolat szükséges.

## Következő lépés

A több szereplős eredmény, automatikusan gyűjtött bizonyíték, időzítés vagy
feladatlánc későbbi `TASKS`, `AUTOMATION` és `POLICY` munka. Ez a sprint csak
az explicit emberi lezáró állapotot vezeti be.
