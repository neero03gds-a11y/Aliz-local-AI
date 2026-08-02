# ALL-is-One Dashboard Shell — Mac-Codi átadási csomag

**Kanonikus forrás:** `/Users/szabogabor/ALL-is-One_Project/Visual/Dashboard-Shell/Prototype`

**Állapot:** felhasználói vizuális jóváhagyásra kész PREVIEW. Nem szinkronizálható automatikusan a `Presentation` mappába.

## 1. Módosított és létrehozott fő fájlok

- `app/shell/DashboardShell.tsx` — teljes alkalmazáshéj és Window Manager;
- `app/shell/shell.css` — Shell-, ablak-, chat-, modal- és reszponzív stílusok;
- `app/windows/PreviewWindowContent.tsx` — minden funkcióablak PREVIEW-felülete;
- `app/windows/preview-windows.css` — funkcióablakok és mobilprofilok;
- `app/widget/DashboardWidget.tsx` — önálló lebegő widget;
- `app/widget/widget.css` — widgetállapotok és kompakt chat;
- `app/dashboard-contract.ts` — Dashboard Intent és Gateway-határ;
- `app/localization/hu-HU.ts`, `app/localization/en-US.ts` — Shell-katalógus;
- `app/state/preview-data.ts` — helyi mintaadatok;
- `components/orbital/CinematicEarthVisual.tsx` — Föld–gyűrű WebGL-vizuál;
- `config/orbital-layout.ts` — orbitális elrendezési konfiguráció;
- `tests/rendered-html.test.mjs` — szerverrenderelési és szerződésellenőrzés.

## 2. Változásösszefoglaló

- elkészült a statikus Dashboard és az üres orbitális Scene Slot;
- elkészült a fejléc, görgethető oldalsáv, parancspaletta, értesítési központ és kommunikációs dock;
- elkészült a mozgatható, nyolc irányból méretezhető, dokkolható, maximalizálható és minimalizálható Window Manager;
- elkészült az Ablakpolc, snap-előnézet, layoutmentés és alaphelyzet-visszaállítás;
- minden navigációs funkció saját interaktív PREVIEW-ablakot kapott;
- elkészült a mozgatható, elrejthető, dokkolható widget kompakt chattel;
- elkészült a desktop, tablet és mobil megjelenés;
- az `ALL-is-One` szójel az eredeti ikon színeit követi: kék `ALL`, arany `is`, zöld `One`.

## 3. Futtatás

```bash
cd /Users/szabogabor/ALL-is-One_Project/Visual/Dashboard-Shell/Prototype
npm run dev
```

Helyi cím: `http://localhost:3000/`

## 4. Build

```bash
npm run build
```

## 5. Lint és teszt

```bash
npm run lint
npm test
```

Utolsó ellenőrzött állapot:

- ESLint: hibamentes;
- vinext produkciós build: sikeres;
- Node tesztek: 2/2 sikeres;
- böngészőkonzol: nem talált hibát;
- ismert buildfigyelmeztetés: a Three.js-t tartalmazó klienscsomag 500 kB fölötti.

## 6. Ellenőrzött képernyőméretek

- desktop: `1440 × 960`;
- laptop: `1280 × 800` CSS-profil;
- tablet: `820 × 1180`;
- mobil: `390 × 844`;
- mobil funkcióablak: teljes szélesség és a fejléc alatti teljes magasság;
- vízszintes dokumentumtúlcsordulás: az ellenőrzött profilokon nincs.

## 7. Ismert hiányok és hibák

- az új funkcióablakok szövegének teljes `en-US` katalógusba emelése még hátravan;
- a modalok kezdőfókuszt kapnak, de teljes fókuszcsapda-audit még szükséges;
- automatikus Playwright screenshot-baseline még nincs repóba rögzítve;
- Storybook nincs készre konfigurálva;
- a Three.js klienscsomag mérete optimalizálható dinamikus betöltéssel;
- az orbitális nézet szándékosan üres Scene Slot, Blender-export nincs bekötve;
- a gyökérben megmaradt korábbi kompatibilitási másolatokat Mac-Codi a Presentation-szinkron előtt vizsgálja felül;
- asset- és licencmanifest külön Visual-Codi átadásból szükséges.

## 8. PREVIEW-only elemek

- minden rendszer-, provider-, platform-, monitor- és munkamenetadat;
- chatválaszok, diktálás és folyamatos beszélgetés;
- jóváhagyás és elutasítás;
- biztonsági és adatút-kapcsolók;
- feladat létrehozása, szüneteltetése és folytatása;
- provider-, képesség- és integrációválasztás;
- eszközkapcsolatok és engedélyek;
- beállítások alkalmazása, importja és exportja;
- widget állapotjelzései;
- monitorwidgetek;
- értesítések és aktivitási események.

Valós rendszerhatás, hálózati providerhívás, fájlművelet vagy platformvezérlés nincs.

## 9. Dashboard Intent Contract

Jelenlegi intentnevek:

- `navigation.surface.open`;
- `window.open`, `window.close`, `window.move`, `window.resize`;
- `window.dock`, `window.minimize`, `window.restore`;
- `layout.save`, `layout.restore`, `layout.reset`;
- `orbital.component.open`, `orbital.component.close`;
- `orbital.window.move`, `orbital.window.resize`;
- `communication.mode.write`;
- `communication.mode.dictate`;
- `communication.mode.conversation`;
- `communication.voice.pause`, `communication.voice.resume`, `communication.voice.stop`;
- `communication.message.submit`;
- `security.lock.toggle`.

A PREVIEW adapter kizárólag `all-is-one:dashboard-intent` böngészőeseményt küld. Közvetlen Core-, provider-, fájl- vagy platformimport nincs.

## 10. Felhasználói jóváhagyási képernyők

Ellenőrzött képernyők:

1. statikus Dashboard desktop nézet Föld–gyűrű modellel;
2. tablet statikus nézet;
3. mobil statikus nézet összecsukott oldalsávval;
4. mobil teljes képernyős Feladatközpont;
5. parancspaletta;
6. jóváhagyási Review modal;
7. értesítési központ;
8. lebegő widget és kompakt chat;
9. orbitális nézet üres Scene Slottal;
10. csökkentett mozgású profil.

A repóba rögzített végleges screenshot-baseline és Gábor kifejezett vizuális jóváhagyása még szükséges a `DASHBOARD ÁTADÁSRA KÉSZ` státusz előtt.

## Átadási szabály

- a `Presentation` mappa közvetlenül nem módosítható;
- Mac-Codi először diffet és tesztet futtat;
- csak Gábor jóváhagyása után készülhet egyirányú Presentation-szinkron és külön commit;
- a Gateway-huzalozás külön Alpha batch.

## Első személyes Alpha-teszt — kötelező átvételi feltételek

Az Alpha korábbi Dashboard/Widget-pillanatképe nem tekinthető aktuális
vizuális forrásnak. A következő Alpha-integráció során kötelező ellenőrizni:

1. a fejléc `Widget` gombja a teljes Dashboardot összecsukja, és kizárólag a
   lebegő widgetet hagyja láthatóan és interaktívan működni;
2. a widget Föld-modelljére kattintva a statikus Dashboard visszanyílik;
3. a widget bezárása nem hagy üres vagy kattinthatatlan felületet;
4. sem a Dashboard chat, sem a widget chat nem tartalmaz provider- vagy
   modellválasztót;
5. az alapértelmezett provider és modell kizárólag az `AI Providerek`
   funkcióablakban választható, helyileg tartósan menthető, és módosítását a
   widget újranyitás nélkül átveszi;
6. a távoli adatút egyszeri továbbítási jóváhagyása nem válik tartós
   providerpreferenciává;
7. a `app/personalization.tsx` teljes témázási, tipográfiai, felületi,
   elrendezési, orbitális és akadálymentességi profilja bekerül;
8. az olvasható betűméret és a személyes profil helyi mentése működik;
9. az Alpha-csomag forrását mindig a jelenlegi
   `Visual/Dashboard-Shell/Prototype` és a Presentation-specifikus integráció
   kézi, tesztelt összeolvasztása adja; korábbi Dashboard-másolat nem
   csomagolható;
10. lint, production build, renderelési teszt, widget-only visszanyitás és
    providerpreferencia-próba nélkül az Alpha nem vehető át.

A `Visual/Dashboard-Shell/check-presentation-sync.sh` csak olvasó előellenőrző.
Blokkolt eredménye azt jelenti, hogy az integrációs fájlokat kézzel kell
összeolvasztani; nyers `rsync --delete` alkalmazása tilos.
