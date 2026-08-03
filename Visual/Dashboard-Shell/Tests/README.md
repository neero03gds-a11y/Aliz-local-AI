# Tests

A Visual Dashboard Shell kanonikus vizuális átvételi területe.

## Vizuális regresszió

- [Állapot- és képernyőmátrix](./visual-regression/matrix.json)
- [Playwright konfiguráció](./visual-regression/playwright.config.ts)
- [Képernyőteszt](./visual-regression/dashboard.visual.spec.ts)
- [Baseline-kezelés](./visual-regression/README.md)

A baseline-ok kizárólag jóváhagyott Visual-állapotból frissíthetők. Az élő Core-adat eltérése nem írható felül képi baseline-frissítéssel; Mac-Codi integrációjában az adatmezők maszkolása vagy stabil tesztadapter szükséges.

További tervezett rétegek:

- Storybook-állapotmátrix;
- Vitest és React Testing Library;
- billentyűzet-, touch- és akadálymentességi ellenőrzőlista.

Nem követendő:

- `node_modules`;
- build-output;
- `.next`, `.vinext`, `dist`, `.wrangler`;
- ideiglenes screenshot vagy személyes adat.
