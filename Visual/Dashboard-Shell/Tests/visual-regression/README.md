# Dashboard vizuális baseline

Ez a készlet a `Visual/Dashboard-Shell/Prototype` megjelenését rögzíti. Nem tesztel Core-huzalozást, szolgáltatói választ vagy Alpha-csomagolást.

## Futtatás

Playwright telepítése után, ebből a mappából:

```sh
npx playwright test -c playwright.config.ts
```

Jóváhagyott baseline frissítése:

```sh
npx playwright test -c playwright.config.ts --update-snapshots
```

## Átvételi szabályok

- A mozgások minden képnél csökkentve vannak.
- A rendszeridő, kurzor és animált villogás nem lehet összehasonlítási jel.
- Jelenleg csak a jóváhagyott statikus nézet kötelező baseline.
- Az orbitális nézet baseline-ja halasztott: a 3D jelenet vizuális jóváhagyása előtt nem készül és nem blokkol átvételt.
- A magyar és angol felület külön baseline.
- Desktop, tablet és mobil külön projekt.
- A személyre szabási ablak, a nagy kontraszt és a billentyűsúgó külön állapot.
- Core-integráció után a változó élő mezőket stabil tesztadattal kell ellátni; képi maszkolás csak dokumentált kivételként használható.
- Baseline-kép nem tartalmazhat jelszót, tokent, beszélgetést vagy személyes fájltartalmat.

A képek a Playwright által kezelt `dashboard.visual.spec.ts-snapshots` könyvtárba kerülnek, ezért manuális fájlnév- vagy képszerkesztés nem megengedett.

## Jelenlegi baseline-állapot

- A képernyőmátrix, a Playwright-konfiguráció és a képernyőteszt elkészült.
- A magyar statikus shell desktop- és mobilképe, valamint az angol statikus
  shell desktopképe elkészült és vizuálisan átvételre került.
- A magyar tablet-, az angol tablet- és mobilkép, valamint a személyre
  szabási és akadálymentességi állapotképek még nyitottak.
- A készlet addig nem teljes Playwright-baseline, amíg minden kijelölt projekt
  és állapot ugyanazzal a rögzített futtatókörnyezettel újra nem készül és át
  nem megy az összehasonlításon.

## Orbitális aktiválási kapu

Az orbitális teszt csak akkor kapcsolható vissza, ha:

1. a 3D jelenet objektum- és kameraelrendezése jóváhagyott;
2. a fények, színek és anyagok stabilak;
3. a betöltési és hibaállapot elkészült;
4. a desktop-, tablet- és mobilkompozíció elfogadott;
5. az animáció determinisztikusan megállítható képernyőteszthez.
