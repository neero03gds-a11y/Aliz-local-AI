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

## Timeline Universe téma

A `1.0.0-visual` állapotú Timeline Universe átadási csomagból a futó
Dashboardba bekerült:

- az új telepítések alapértelmezett Timeline Universe témája;
- a widget `idle`, `working` és `speaking` állapotú idővonal-vizuálja;
- az óra, dátum/naptár, időjárás és hely környezeti segédsávja;
- a magyar és angol állapotszövegek;
- a csökkentett mozgás és nagy kontraszt kezelése.

Az időjárás és a hely nem használ PREVIEW-fixture-t: hiteles Gateway-forrás
nélkül egyértelműen elérhetetlen állapotot mutat. A naptár belépési pontja
szintén nem kerülheti meg a jóváhagyott Calendar Gateway-t.

## Quiet Intelligence téma

A Quiet Intelligence külön választható téma; vizuális jóváhagyás nélkül nem
írja felül az alapértelmezett Timeline Universe témát. Az első futó réteg:

- a hivatalos szín-, felület-, tipográfiai és mozgástokeneket használja;
- egyetlen stabil védjegyformát jelenít meg külön assetcsere nélkül;
- a widget írás-, diktálás-, folyamatos hang- és válaszállapotait a
  `idle`, `listening`, `dictating`, `processing` és `speaking` vizuális
  állapotokra fordítja;
- csökkentett mozgásnál leállítja a geometriai mozgást;
- a működő Dashboard tartalmát és Core-szerződéseit nem másolja a témába.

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

Az elsődleges vizuális forrás és átadási csomag:

`Visual/dashboard-directions/05-timeline-universe`

Ez a `Presentation/Dashboard` könyvtár integrációs pillanatkép. A két helyen
egyidejű, kézi szerkesztés kerülendő, mert eltérhetnek egymástól. A vizuális
finomítás a Visual területen folytatható, majd mezőnként ellenőrzött,
egyirányú integrációval frissíthető ez a csomag. A Visual PREVIEW JavaScriptje
nem írhatja felül a Core Gateway-, chat-, widget- vagy jóváhagyási logikát.

Nem kerülhet ide API-kulcs, jelszó, beszélgetési adat vagy más titok.
