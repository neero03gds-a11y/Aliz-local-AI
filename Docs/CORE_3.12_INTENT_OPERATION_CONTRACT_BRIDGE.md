# CORE 3.12 — Intent-to-Operation Contract Bridge

## Cél

A Policy-gate által alkalmasnak jelölt, pontosan egy Platform-célra feloldott
szándékból a Core csak akkor készít `OperationRequest`-tervezetet, ha azt a
meglévő, regisztrált Operation Contract Catalog is változtatás nélkül
érvényesnek fogadja el.

## Jelenlegi utak

- helyi erőforrás megmutatása → platformhoz tartozó Finder/Explorer reveal;
- igazolt alkalmazás megnyitása → platformhoz tartozó application open;
- VS Code-os projektmegnyitás → macOS-en csak egyértelműen Discovery-igazolt
  Visual Studio Code alkalmazással készülhet dokumentummegnyitási tervezet.

## Határ

A tervezet már pontos paraméteralakot használhat a Core-on belül, de még nem
`CoreDecision`, nem Policy-értékelés eredménye, nem jóváhagyás és nem
Integration-hívás. Több VS Code-jelölt vagy hiányzó támogatói alkalmazás
esetén a híd megáll.
