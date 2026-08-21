# Layered Reality — önálló kezelőfelület-prototípus

Ez a mappa a Layered Reality új, önálló Dashboard-megközelítésének kizárólagos
vizuális és interakciós prototípusa. Nem módosítja a `Presentation` mappát, a
meglévő Dashboard Shellt, a Core-t vagy bármely platformadaptert.

## Alapelv

- **Bal oldal:** folyamatos főmenü.
- **Jobb oldal, előtér:** rögzített rendszer-, tulajdonosi-, biztonsági- és
  személyre-szabási állapot.
- **Jobb oldal, háttér:** az aktuális főmenü lapjai keskeny, egymás mögött
  lépcsőző kazettaszélekkel. A címek betűnként, álló oszlopban olvashatók.
- **Közép:** csak a felhasználó által megnyitott, sík munkalapok. A lapok
  mozgathatók, átméretezhetők és félképernyőre rendezhetők.
- **Alul:** a két oldalsáv között futó, felfelé növő kommunikációs mező.

## Kipróbálás

Nyisd meg a `index.html` fájlt böngészőben vagy indíts egy helyi statikus
szervert a mappából:

```bash
python3 -m http.server 8766
```

Ezután: `http://127.0.0.1:8766/`

## Interakciós szerződés

A megvalósítás kötelező működési határait az
[INTERACTION_CONTRACT.md](./INTERACTION_CONTRACT.md) tartalmazza. Ez az
elsődleges referencia a bal oldali mélységi navigációhoz, a végtelen
kazetta-körforgáshoz, a középre nyíló munkalapokhoz és a védett
kommunikációs sávhoz.

## Munkahatár

Minden adat demonstrációs. Core/Gateway, jóváhagyás, provider, hang és
platformművelet nincs bekötve. Elfogadás után ez a prototípus a meglévő
Dashboard Shell technikai szerződéseihez igazítható.
