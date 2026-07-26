# INTERACTION 5.15 — Shortcut Action Review Surface

**Állapot:** helyi implementáció és automatizált ellenőrzés kész; személyes, valódi Shortcut-teszt és Git-rögzítés előtt.

## Cél

A `INTEGRATIONS 13.3` biztonságos, de önmagában nem látható Shortcut-láncát egyértelmű Local Web UI-felülettel összekötni.

## Felület és API

```text
GET  /api/actions/macos/shortcuts
POST /api/actions/macos/shortcuts/propose
POST /api/actions/macos/shortcuts/approve
```

A felület csak a Platform által felismert Shortcut-neveket mutatja. Egy név kiválasztása először Core-javaslatot készít; a külön „Jóváhagyás és futtatás” gomb csak javaslat után válik használhatóvá.

## Fontos határ

Ez nem természetes nyelvű automatikus Shortcut-indítás, és nem általános automatizálási konzol. A Shortcutot a rendszer nem olvassa vagy minősíti ártalmatlannak; ezért a felület láthatóan `high-risk` folyamatként kezeli.

## Ellenőrzés

Az API külön tesztet kapott: a katalógus, javaslat, jóváhagyás és ismeretlen JSON-mező elutasítása mind ellenőrzött. A Core-oldali Review teszt bizonyítja, hogy a native runnerhez csak a külön approval után jut el a pontos név.
