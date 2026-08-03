# INTERACTION 5.36 — Self-Interface Rejection Completion

**Dátum:** 2026-08-03
**Állapot:** implementáció és célzott ellenőrzés kész

## Cél

A látható megerősítési párbeszéd „Mégse” ága ugyanolyan egyértelműen zárja le
a Core-ban nyilvántartott utasítást, mint a jóváhagyási ág. A bezárt modal ne
hagyjon lejáratig függő, félreérthető kérést.

## Viselkedés

- manuálisan megnyitott helyi reset-modal egyszerűen bezárható;
- Core-utasításhoz tartozó modal elutasításkor `rejected` outcome-ot küld;
- az outcome exact instruction/intent/target korrelációjú és indokolt;
- sikeres elutasítás elfogyasztja a függő Core-rekordot;
- sikertelen Gateway-visszajelzésnél a modal nyitva marad;
- elutasítás nem módosítja az elrendezést és nem ad authorityt.

## Ellenőrzés

- a Core elutasítás után nem enged megerősítést ugyanarra az utasításra;
- a Dashboard szerződésteszt ellenőrzi a külön cancel-kezelőt;
- célzott lint, production build és renderelési teszt.
