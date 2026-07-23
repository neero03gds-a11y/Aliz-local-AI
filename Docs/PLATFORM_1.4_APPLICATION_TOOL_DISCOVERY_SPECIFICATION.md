# PLATFORM 1.4 — Application & Tool Discovery

**Állapot:** elkészült és ellenőrzött  
**Dátum:** 2026-07-23  
**Előfeltétel:** `PLATFORM 1.3`, `CORE 3.7`

## Cél

A macOS Platform Discovery read-only, ellenőrizhető leltárt ad a telepített
alkalmazásokról és az ismert helyi fejlesztői eszközökről. Ez az ALL-is-One
Self Modeljének bizonyítéka; nem alkalmazásvezérlési vagy automatizálási
réteg.

## Hatókör

- `.app` bundle-ök neve, bundle-azonosítója, verziója és helye a szokásos
  macOS alkalmazáskönyvtárakból;
- a `git`, VS Code parancssori indítója, `rg`, Docker, Python, Shortcuts és
  Ollama helyi jelenlétének ellenőrzése futtatás nélkül;
- a leltár platformfüggetlen Capability Registry-be és a Self Modelbe való
  átadása.

## Kizárások

- alkalmazás indítása, bezárása vagy vezérlése;
- Finder-, VS Code-, Git- vagy Shortcuts-művelet;
- fájl-, projekt- vagy dokumentumtartalom olvasása;
- új macOS-jogosultság, Apple Events, Accessibility vagy Automation engedély;
- AI-hívás és automatikus integrációválasztás.

## Alapelv

Az ALL-is-One nem másolja le a Finder, VS Code, Git vagy más meglévő eszközök
képességeit. Előbb ellenőrizhetően felismeri, hogy mely eszközök állnak
rendelkezésre; későbbi, külön jóváhagyási határral rendelkező integrációk
használhatják őket.

## Készrejelentési feltételek

1. A Discovery egyetlen alkalmazást vagy eszközt sem indít el.
2. A bundle-metaadat és eszközjelenlét forrása elkülönül a Core-tól.
3. A Capability Registry az alkalmazás- és fejlesztőieszköz-leltárt
   explicit, nem döntéshozó képességként jelzi.
4. A tesztek igazolják a bundle-metaadatok és a parancsjelenlét read-only
   felismerését.

## Ellenőrzés

- A fejlesztői Mac egyszeri, read-only Discovery futásában 208 alkalmazás
  jelent meg; a Finder és a Shortcuts bundle-metaadatai felismerhetők voltak.
- A Git, VS Code parancssori indító, ripgrep, Docker, Python, Shortcuts és
  Ollama jelenléte futtatás nélkül felismerhető volt.
- Egy hibás alkalmazás-metaadat nem akadályozhatja a teljes leltárt: a bundle
  neve ilyenkor biztonságos fallbackként szerepel.
- Teljes projekt-tesztkör: **97 teszt sikeres**.
