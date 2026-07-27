# INTEGRATIONS 13.4 — macOS Speech Preview Foundation

**Állapot:** helyi implementáció és célzott teszt kész
**Dátum:** 2026-07-27

## Cél

Az ALL-is-One a Platform által felismert, telepített macOS beszédhangokhoz
biztonságos, látható minta-előnézetet adjon. A technikai felolvasás továbbra
sem kerülheti meg a Core döntési és egyszer használható engedélyezési határát.

## Megvalósult határ

```text
Felhasználó által kiválasztott telepített hang
        ↓
MacOSSpeechSkill
        ↓
Core Operation Contract: macos.speech.preview_voice
        ↓
egyszer használható ApprovedAction
        ↓
MacOSSpeechPreviewIntegration
        ↓
/usr/bin/say -v <ellenőrzött hang> -- <macOS mintamondat>
```

- A hang nevét a Platform Discoveryben szereplő katalógus ellenőrzi.
- Végrehajtás előtt az Integration újraolvassa a helyi hangkatalógust.
- A minta szövegét a macOS szolgáltatja; nincs felhasználói vagy AI-szöveg
  paraméter.
- A művelet helyi és alacsony kockázatú, de csak az aktív helyi felhasználói
  szándékból előálló, Core által kiadott Action után hajtható végre.
- A jelenlegi helyi alapértelmezett hang `Tünde (Premium)`, ha telepítve van.

## Tudatos kizárások

- nincs automatikus chat-válasz felolvasás;
- nincs tetszőleges mondat vagy fájltartalom kimondása;
- nincs mikrofon, felvétel, beszédfelismerés vagy folyamatos figyelés;
- nincs tartós felhasználói hangpreferencia-kezelés.

Az elkülönített, helyi Web UI hangválasztó és a kétlépcsős áttekintési felület
az `INTERACTION 5.16` része; ez továbbra sem ad automatikus vagy tetszőleges
szövegfelolvasási jogot.

Ezek külön Interaction-, Context- és Policy-feladatok lesznek, mert az
arbitrary szöveg felolvasása érzékeny tartalmat is hallhatóvá tehet. A helyben
már látható AI-válasz külön, 1500 karakteres kézi felolvasási útja az
`INTEGRATIONS 13.5`-ben szerepel; ez nem általános szövegfelolvasás.
