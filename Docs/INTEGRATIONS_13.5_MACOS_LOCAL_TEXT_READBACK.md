# INTEGRATIONS 13.5 — macOS Local Text Readback

**Állapot:** helyi implementáció és célzott teszt kész; Git-rögzítés előtt
**Dátum:** 2026-07-27

## Cél

Az ALL-is-One Web UI-ban már megjelent, konkrét AI-válasz egyértelmű, kézi
felhasználói kérésre hangosan is meghallgatható legyen a helyi macOS-hangon.

## Határ és folyamat

```text
Helyben látható AI-válasz
        ↓
„Válasz felolvasása”
        ↓
Core javaslat: pontos szövegrészlet + helyi alapértelmezett hang
        ↓
„Felolvasás jóváhagyása”
        ↓
egyszer használható ApprovedAction
        ↓
/usr/bin/say
```

- Egy alkalommal legfeljebb 1500 karakter olvasható fel.
- Az Integration nem olvas fájlt, vágólapot, más alkalmazást vagy rejtett
  állapotot.
- A szöveg nem kerül AI-providerhez vagy más hálózati célhoz.
- Alapértelmezetten nincs automatikus felolvasás: minden konkrét válaszhoz
  külön kattintás, javaslat és jóváhagyás kell.
- A felhasználó helyi Web UI-beállításban bekapcsolhatja az **állandó
  felolvasást**. Ez a böngészőben megmaradó, kifejezett helyi engedély; amíg
  aktív, az új AI-válaszokhoz nincs második felhasználói kattintás.
- Állandó módban is minden válaszhoz külön Core-javaslat, ApprovedAction és
  végrehajtási audit készül. A beállítás nem ad általános rendszerjogot.

## Tudatos kizárások

- felhasználói szöveg, fájltartalom vagy képernyőtartalom általános felolvasása;
- háttérben induló hang;
- mikrofon, beszédfelismerés és hangrögzítés;
- tartós hang- vagy felolvasási preferencia.

Az utolsó pont a jövőbeli, Core által tárolt többeszközös preferenciára
vonatkozik. A jelenlegi kapcsoló csak a helyi böngészőben él.
