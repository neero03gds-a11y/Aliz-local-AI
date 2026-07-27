# INTERACTION 5.16 — macOS Speech Preview Surface

**Állapot:** helyi implementáció és célzott teszt kész; Git-rögzítés előtt
**Dátum:** 2026-07-27

## Cél

A Local Web UI-ban a felhasználó a Platform által felismert macOS-hangok közül
választhasson, majd egy külön áttekintési és jóváhagyási lépésben meghallgathassa
annak helyi mintamondatát.

## Látható folyamat

```text
Platform Discovery hangkatalógus
        ↓
Web UI: hanglista + alapértelmezett Tünde (Premium)
        ↓
„Hangminta áttekintése”
        ↓
Core műveleti javaslat
        ↓
„Jóváhagyás és meghallgatás”
        ↓
INTEGRATIONS 13.4: macOS saját mintamondatának lejátszása
```

## Biztonsági határ

- A lista kizárólag helyi Platform Discovery-adatból készül.
- A választás önmagában nem játszik le hangot.
- A lejátszáshoz külön, látható felhasználói jóváhagyás és egyszer használható
  Core ApprovedAction szükséges.
- A felület nem küld hangot, szöveget vagy hangpreferenciát providernek.
- Nem olvassa fel a chatet, AI-választ, fájlokat vagy tetszőleges felhasználói
  szöveget.

## Tudatosan későbbre hagyva

- beszédfelismerés és mikrofonkezelés;
- automatikus beszélgetési válaszok felolvasása;
- tartós személyes hangpreferencia;
- hangos értesítési és automatizálási szabályok.

Az `INTEGRATIONS 13.5` külön, kézi „Válasz felolvasása” gombot ad a már
helyben megjelent AI-válaszokhoz. Ez nem azonos az automatikus felolvasással.

Az `INTEGRATIONS 13.5` helyi kapcsolója opcionális **állandó felolvasási
módot** is ad: a felhasználó ezt bármikor ki- vagy bekapcsolhatja; a bekapcsolt
mód az új válaszokat második kattintás nélkül olvassa fel, de a Core továbbra
is válaszonként rögzíti az ApprovedAction-végrehajtást.
