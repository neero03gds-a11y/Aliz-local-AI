# Developer Alpha — Release Channel Foundation

**Dátum:** 2026-08-10

**Állapot:** helyi technikai alap elkészült

## Cél

A Developer Alpha build, telepítés és személyes elfogadás külön állapot maradjon.
Az ALL-is-One csak egy már sikeresen ellenőrzött jelöltet tarthat nyilván, és
nem nevezheti azt napi használatú változatnak Gábor személyes elfogadása nélkül.

```text
ellenőrzött build
        ↓
alpha-candidate
        ↓ személyes elfogadás
alpha-current
        ↓ következő elfogadott verziónál
last-known-good
```

## Elkészült szerződés

Az `ALL-is-One/Development/Alpha/release_channels.py`:

- csak `preflight_ready=true` jelöltet vesz nyilvántartásba;
- buildazonosítót, abszolút helyi csomagútvonalat és integrity SHA-256 értéket
  tárol;
- személyes elfogadás nélkül megtagadja az `alpha-current` előléptetést;
- új elfogadott verziónál az előző `alpha-current` hivatkozást
  `last-known-good` állapotba teszi;
- atomi, csak a helyi felhasználó számára olvasható állapotfájlt ír;
- nem telepít, nem indít, nem töröl és nem állít vissza alkalmazást.

## Biztonsági határ

A registry metaadat és döntési kapu. Nem frissítőmotor. A tényleges telepítés,
konfigurációmigráció és rollback csak külön review, diff, felhasználói
jóváhagyás és platformadapter után készülhet el. A `rollback_reference()` csak
megmutatja a bizonyított visszaállítási célpontot; nem alkalmazza azt.

## Automatizált bizonyíték

Az `ALL-is-One/test_alpha_release_channels.py` igazolja:

- ellenőrizetlen jelölt elutasítását;
- jelölt állapot tartós mentését telepítés nélkül;
- személyes elfogadás kötelező voltát;
- az előző elfogadott verzió last-known-good megőrzését;
- sérült vagy ismeretlen állapot biztonságos elutasítását.

## Következő kapu

Az első összekötő lépés elkészült:
`Distribution/Developer-Alpha/register_candidate.py`. A parancs teljes
preflightot futtat, majd alapértelmezetten csak megmutatja a regisztrációs
javaslatot. Állapotfájlt kizárólag az explicit `--apply` kapcsolóval ír, és
ekkor is csak az `alpha-candidate` csatornát módosíthatja. Nem telepít és nem
végez személyes elfogadást.

Az előléptetési metaadatkapu is elkészült:
`Distribution/Developer-Alpha/promote_candidate.py`. Alapértelmezetten ez is
csak előnézetet ad. Íráshoz egyszerre szükséges az explicit `--apply`, a
jelölt pontos buildazonosítója és a `--personally-accepted` megerősítés. Új
elfogadott verziónál az előző `alpha-current` automatikusan
`last-known-good` hivatkozássá válik. A parancs nem telepít alkalmazást.

## További kapu

Külön későbbi feladat:

1. konfigurációmigráció dry-run;
2. telepítés előtti diff és személyes review;
3. jóváhagyott install;
4. ellenőrzött rollback a `last-known-good` csomagra.

E lépések egyike sem válthatja ki a személyes használati acceptance-et.
