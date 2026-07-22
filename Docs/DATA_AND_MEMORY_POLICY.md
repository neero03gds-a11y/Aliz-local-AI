# ALL-is-One adat- és memóriakezelési szabályzat

**Verzió:** 0.1
**Állapot:** Sprint 3.5 kezdeti működési szabályzat
**Hatály:** ALL-is-One Core

## Cél

Ez a szabályzat az Alkotmány 5., 6., 11., 13. és 20. elvéből következő
adatkezelési határokat rögzíti. Nem helyettesít jogi vagy adatvédelmi
szabályzatot, és nem írja felül az Alkotmányt.

## Adattípusok

- **State:** időponthoz és forráshoz kötött megfigyelés. Nem állítja, hogy az
  érték a jelenben biztosan igaz.
- **Memory:** személyhez vagy eseményhez kötött korábbi tapasztalat, előzmény
  vagy emlék.
- **Knowledge:** forrásra és bizonyítékra hivatkozó általános ismeret vagy
  állítás.

## Adatminimalizálás

Az ALL-is-One alapértelmezés szerint csak a felhasználó által elvárt működéshez
szükséges adatot őrzi meg. Megőrzés nélküli megfigyelés és értékelés mindig
megengedett alternatíva marad, ha az adat tartósítása nem szükséges.

## Tulajdon, hozzáférés és érzékenység

Minden rekordhoz tartozik adatgazda, forrás, érzékenységi jelölés és megőrzési
szabály. A rendszer tulajdonosi szerepe nem írja felül más érintett személyek
személyes vagy bizalmas adatainak védelmét. Megosztott rekordokhoz csak az erre
jogosult felhasználók férhetnek hozzá.

## Megőrzés és felejtés

A felejtés az adat életciklusának része. Egy rekord megőrzési szintje lehet:

- `SESSION` — az aktuális futás végéig;
- `TEMPORARY` — meghatározott lejáratig;
- `PERSISTENT` — későbbi, biztonságos tartós tárolásra szánt adat;
- `UNTIL_DELETED` — kifejezett törlésig megőrzendő adat.

A jelenlegi Sprint 3.5 tárolója kizárólag memóriabeli. A `PERSISTENT` és
`UNTIL_DELETED` jelölések jelenleg megőrzési szándékot fejeznek ki, nem jelentenek
lemezes vagy felhőalapú tárolást.

## Bizonyosság és származás

A `confidence` a bizonyíték vagy forrás megbízhatóságát jelzi, nem egy állítás
abszolút igazságának valószínűségét. A `provenance` első változata csak a
forrást, annak azonosítóját és a rekord létrejöttének egyszerű útját rögzíti.
Teljes származási gráf későbbi fejlesztés lehet.

## Kizárások

Ez a szabályzat nem vezet be tartós adattárolást, titkosítást, kulcskezelést,
felhőszinkronizálást, automatikus adatgyűjtést, biometrikus adatkezelést vagy
családtagok követését. Ezek külön műszaki és működési szabályzatot igényelnek.
