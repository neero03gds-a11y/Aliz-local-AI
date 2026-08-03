# Dashboard vizuális baseline

Ez a készlet a `Visual/Dashboard-Shell/Prototype` megjelenését rögzíti. Nem tesztel Core-huzalozást, szolgáltatói választ vagy Alpha-csomagolást.

## Futtatás

A `Prototype` függőségeinek telepítése után, ebből a mappából:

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

- A magyar és angol statikus shell desktop-, tablet- és mobilbaseline-ja elkészült.
- A témák és az akadálymentesség ablaka mindhárom viewporton rögzítve van.
- A „Hang és beszéd” felület mindhárom viewporton rögzítve van; a választott hang helyi mentését a teszt ellenőrzi.
- A becsukott chat mindhárom viewporton rögzítve van, és a teszt a visszanyitást is ellenőrzi.
- A minimalizált „Feladatok” ablak Ablakpolc-állapota mindhárom viewporton rögzítve van.
- A bal és jobb dokkolás desktopon és tableten, a teljes képernyős visszaállítás mobilon rögzítve van; a teszt a dokkolás feloldását is ellenőrzi.
- A képességháló PREVIEW desktop-, tablet- és mobilbaseline-ja ellenőrzi a billentyűzetes node-bejárást, a három hálólapot és a HU/EN PREVIEW-jelölést.
- A nagy kontrasztú, rámutatásos billentyűsúgó desktop-baseline-ja elkészült.
- A rámutatásos súgó tablet- és mobilprojektben szándékosan kimarad, mert azok érintőprofilok.
- Az orbitális baseline továbbra is halasztott; a statikus csomag ettől függetlenül teljes.

## Orbitális aktiválási kapu

Az orbitális teszt csak akkor kapcsolható vissza, ha:

1. a 3D jelenet objektum- és kameraelrendezése jóváhagyott;
2. a fények, színek és anyagok stabilak;
3. a betöltési és hibaállapot elkészült;
4. a desktop-, tablet- és mobilkompozíció elfogadott;
5. az animáció determinisztikusan megállítható képernyőteszthez.
