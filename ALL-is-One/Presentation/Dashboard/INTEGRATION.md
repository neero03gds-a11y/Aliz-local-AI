# ALL-is-One Dashboard integráció

Ez a könyvtár a vizuális fejlesztési munkatérből átvett, futtatható
Dashboard-pillanatkép.

## Tartalom

- `app/page.tsx` — ikonindítás, minialkalmazás, teljes képernyős és orbitális nézet;
- `app/globals.css` — teljes vizuális rendszer és animációk;
- `app/dashboard-contract.ts` — a Core felé vezető stabil szándékszerződés;
- `public/` — ikonok, Föld-, Hold- és gyűrűtextúrák, műhold- és siklómodellek;
- `package.json` és zárolófájlok — reprodukálható JavaScript-környezet;
- `vite.config.ts`, `worker/`, `build/` — helyi indítási és futtatási réteg;
- `tests/` — renderelési ellenőrzés.

## Helyi indítás

```bash
npm install
npm run dev
```

Alapértelmezett ellenőrzés:

```bash
npm run build
```

## Core-bekötési határ

A vizuális komponensek nem hívják közvetlenül a Core-t. Minden felületi
szándék az `app/dashboard-contract.ts` fájlban meghatározott
`DashboardGateway.sendIntent()` határon halad át.

Az orbitális komponensekhez tartozó fontos szándékok:

- `orbital.component.open`
- `orbital.component.close`
- `orbital.window.move`
- `orbital.window.resize`
- `communication.mode.write`
- `communication.mode.dictate`
- `communication.mode.conversation`
- `communication.message.submit`
- `security.lock.toggle`

A jelenlegi `previewDashboardGateway` később Core Gateway-illesztőre
cserélhető a vizuális komponensek átírása nélkül.

## Fejlesztési szabály

Az elsődleges vizuális munkapéldány továbbra is:

`/Users/szabogabor/Documents/ALL-is-One_Project/Dashboard`

Ez a `Presentation/Dashboard` könyvtár integrációs pillanatkép. A két helyen
egyidejű, kézi szerkesztés kerülendő, mert eltérhetnek egymástól. A vizuális
finomítás az elsődleges példányban folytatható, majd ellenőrzött egyirányú
szinkronnal frissíthető ez a csomag.

Nem kerülhet ide API-kulcs, jelszó, beszélgetési adat vagy más titok.
