# INTERACTION 5.13 — Natural Application Launch

## Cél

Egy egyszerű, magyar helyi kérésből — például `Nyisd meg a Naptárat.` vagy
`Indítsd el a Naptár alkalmazást.` — a rendszer biztonságosan eljuthat a már
létező macOS alkalmazásmegnyitási képességhez.

## Lánc

```text
Felhasználói alkalmazásnév
→ szűk, determinisztikus Interaction parser
→ Core Platform Discovery-kérdés
→ pontos alkalmazásválasztás
→ Core-javaslat
→ egyszer használható jóváhagyás
→ macOS Use Integration: /usr/bin/open <felismert .app>
```

## Határok

- A parser csak explicit `nyisd meg` / `nyisd ki` / `indítsd el` igét kezel.
- Az eredmény alkalmazásnév, nem útvonal vagy shell-parancs.
- Csak a Platform Discovery aktuális alkalmazáskatalógusában szereplő `.app`
  indítható.
- Több találatnál a felhasználó választ; csak egyetlen, pontos találatnál
  számít maga az eredeti, explicit kérés egyszeri jóváhagyási forrásnak.
- Egyértelmű, low-risk helyi alkalmazásnál a kérés az egyszeri jóváhagyás
  forrása, de az Integrationhez továbbra is Core-issued, egyszer használható
  ApprovedAction jut el.
- Nincs argumentum, dokumentum-injekció, shell, háttérfolyamat vagy AI-alapú
  jogosultság.

## Ellenőrzés

- `test_user_interaction.py`: a `Naptárat` alak felismert alkalmazásnévhez
  normalizálódik; a válasz csak egy Platform által visszaadott választást ad.
- `test_action_review.py`: a választott alkalmazás csak a teljes Core- és
  macOS Use láncon keresztül eredményez fix `/usr/bin/open` hívást.
- `test_local_web.py`: a külön választási végpont kizárólag egy
  `application_path` értéket fogad.
