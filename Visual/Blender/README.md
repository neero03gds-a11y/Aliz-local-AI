# ALL-is-One Blender visual source

> **FROZEN REFERENCE — 2026-08-03.** Az orbitális irány fejlesztése szünetel.
> A master és a reprodukálható segédszkriptek megmaradnak, de új Presentation-
> export vagy Alpha-bekötés nem készül belőlük külön felhasználói döntésig.

Ez a mappa az ALL-is-One orbitális Dashboard szerkeszthető 3D
forrásigazsága. A jelenlegi webes prototípust nem váltja le és nem módosítja.

## Kötelező munkafolyamat

1. A kompozíció, kamera, fények, anyagok, objektumok, horgonypontok és
   animációk itt készülnek.
2. A `DraftExports/` kizárólag vizuális ellenőrzésre szolgál.
3. A `Presentation/` csak külön jóváhagyás után kaphat verziózott exportot.
4. A React feliratok, chat, fejléc és munkapanelek nem kerülnek a Blender
   jelenetbe. A Blender stabil Empty horgonypontokat exportál számukra.
5. Semmilyen objektum nem kaphat véletlenszerű induló pozíciót vagy
   orientációt.

## Forrás és termékpéldány

```text
Visual/Blender  -> szerkeszthető vizuális forrásigazság
Presentation    -> jóváhagyott, futtatható termékpéldány
```

## Első master

A tervezett master neve `Masters/orbital-earth-v1.blend`. A fájl csak
Blenderben létrehozott, ellenőrzött jelenetként kerülhet ide; üres vagy
ál-master nem készül. A referenciafelbontás 2878 × 1794 pixel.

## Rögzített tartalmi döntések

- egyetlen ISS jelenik meg;
- az Atlantis része a kompozíciónak;
- a hét funkcionális terület külön szemantikai objektumot kap;
- a biztonsági gyűrű külön interaktív komponens;
- a Hold a tárhely, memória és tudás vizuális területe;
- a címkék a Blenderből exportált horgonyokhoz kötött Dashboard-elemek.
