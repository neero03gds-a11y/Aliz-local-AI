# INTERACTION 5.3 — Local Web UI Adapter

**Állapot:** megvalósítva és tesztelve — helyi fejlesztői referenciaadapter
**Függőség:** `INTERACTION 5.1` — User Interaction Contract
**Történeti hivatkozás:** 2026-07-25

## Cél

Bizonyítani, hogy a felhasználói kommunikációs szerződés nem a CLI-hez kötött:
ugyanazt az explicit `UserInteractionRequest` → Core →
`UserInteractionResponse` utat egy második, böngészős adapter is használhatja.

```text
Browser
   ↓  HTTP / JSON (127.0.0.1)
LocalWebUIAdapter
   ↓  UserInteractionRequest (source=local_web)
Core User Interaction Contract
   ↓
UserInteractionResponse
   ↓
Browser
```

Az adapter nem hív Platform-, Security-, Provider- vagy Skill-API-t közvetlenül.
Kizárólag a Core publikus interakciós kapuján keresztül kommunikál.

## Kötelező képességek

1. A szerver kizárólag `127.0.0.1`-re köt; nincs LAN-, VPN- vagy publikus
   hálózati bind.
2. A böngészőből lekérdezhető a Core státusza és a `System Orientation`
   képességlista Human vagy Diagnostic nézetben.
3. A JSON API explicit `status`, `skill` és `ai` kérést tud a meglévő
   User Interaction Contracttá alakítani.
4. Az AI-kéréshez tartozó távoli adatküldési jóváhagyás csak explicit boolean
   mezőként mehet át a már meglévő Security 4.5 kapuhoz; nincs automatikus
   remote fallback.
5. A Human válasz nem ad vissza diagnosztikai adatot. A Diagnostic nézet
   tudatos kérésre adja vissza azt.
6. A szerver indítása/leállítása ismételhető, és nem hagy meg futó szálat vagy
   tartós állapotot.

## Helyi indítás

```text
cd /Users/szabogabor/ALL-is-One_Project/ALL-is-One
./.venv/bin/python main.py web
```

Alapértelmezett cím: `http://127.0.0.1:8765/`

Más, helyi port csak explicit módon választható:

```text
./.venv/bin/python main.py web --port 8766
```

Leállítás: `Ctrl-C`. A parancs nem indít böngészőt automatikusan és nem hoz
létre felhasználói, session- vagy böngészős konfigurációt.

## Tudatos kizárások

- Nem Remote Access, nem iPhone- vagy VPN-termékképesség.
- Nincs új hitelesítési, session-, CORS- vagy jogosultsági modell.
- Nincs tartós beszélgetési memória vagy automatikus kontextusmegosztás.
- Nincs automatikus Provider-választás és nincs háttérben futó AI-kérés.
- Nem natív Desktop UI és nem a későbbi, állandó oldalsávos felület.

A Docker/VPN/iPhone később csak ideiglenes, fejlesztői adaptertesztként
vizsgálható. Az általános távoli használat külön Remote Access munkaterületet,
eszközazonosítást, hitelesítést, session-védelmet és auditot igényel.

## Kötelező ellenőrzések

1. kizárólagos loopback bind;
2. indítás–leállítás–újraindítási életciklus;
3. státusz, `System Orientation` és explicit AI-kérés Core-gatewayen át;
4. Human/Diagnostic adat-elválasztás;
5. hibás nézet, ismeretlen mező vagy hibás JSON elutasítása;
6. a `main.py web --port` hibás portjának egyértelmű elutasítása.

## Aktuális ellenőrzés

- célzott, valódi loopback-tesztek: **3 sikeres**;
- `Interaction/local_web.py` és `main.py` fordításellenőrzése: sikeres;
- hibás CLI-port ellenőrzése: sikeres;
- a helyi virtuális környezetben jelenleg nincs `pytest`, ezért a célzott
  függvénytesztek közvetlen futtatással ellenőrzöttek; új tesztfüggőség nem
  került bevezetésre.

## Felhasználói tesztből beépített javítások

- a Human nézet beszélgetésszerű, magyar üzenet–válasz felület;
- a diagnosztikai JSON csak külön fejlesztői nézetben jelenik meg;
- a provider- és modellválasztó a Core által leírt, nem titkos opciókból épül;
- a távoli küldési jóváhagyás csak remote providerhez jelenik meg;
- a `System Orientation` Skill emberi összefoglalót ad.
