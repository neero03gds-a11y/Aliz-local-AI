# INTERACTION 5.8 — Developer Workflow 0.1

## Cél

Természetes, rövid magyar kérésből egy fejlesztői projekt megtalálása és
látható megnyitása Platform Discovery által igazolt VS Code alkalmazással.
Az ALL-is-One nem kér teljes elérési utat, és nem AI-ra bízza a fájl- vagy
alkalmazásazonosítást.

Példák:

> „Nyisd meg az ALL-is-One_Project projektet VS Code-ban.”

> „Nyisd meg az ALL-is-One mappát VS Code-ban.”

## Működés

```text
felhasználói szöveges kérés
        ↓
INTERACTION 5.8: szűk, helyi fejlesztői szándék felismerése
        ↓
Core: PLATFORM 1.7 mappajelöltek + Platform Discovery alkalmazáskatalógus
        ↓
egyetlen pontos projekt? ── igen → a kérés egyszeri, alacsony kockázatú engedély
        ↓                                      ↓
        └────────────── nem → pontos jelöltválasztás
                                               ↓
Core-javaslat → ApprovedAction → macOS Use Integration → VS Code
```

A látható megnyitás csak aktív `SECURITY 4.8` helyi tulajdonosi kontextusban
indulhat. A szöveges kérés vagy több jelölt esetén az adott jelöltre kattintás
az explicit felhasználói szándék. A Core-javaslat, az egyszer használható
engedély és a végrehajtási audit ettől még kötelező.

## Projekt- és Git-áttekintés

A `workspace.project_orientation` már létező read-only Skill. A VS Code-os
megnyitás után csak másodlagos javaslatként jelenhet meg. Nem fut le
automatikusan, nem helyettesíti a felhasználói kérést, és nem végez
Git-műveletet.

## Bizonyítható tényforrások

- A projektjelöltek a `PLATFORM 1.7` home-könyvtárra korlátozott, read-only
  kereséséből jönnek.
- A VS Code a Platform Discovery alkalmazáskatalógusából jön. A macOS
  megjelenített `Code` neve a `com.microsoft.VSCode` bundle-azonosítóhoz
  kötött, nem feltételezett alkalmazásúthoz.
- A Core csak Discovery-tényeket ad át az Interactionnek. Az Interaction nem
  indít közvetlenül macOS-parancsot.

## Korlátok

- Csak a VS Code-os projekt- vagy mappamegnyitási szándék része a sprintnek.
- Több egyformán releváns jelöltnél a rendszer nem találgat, választást kér.
- Nincs fájlírás, törlés, Git-módosítás, tesztfuttatás, shell vagy AI-hívás.
- A későbbi nyelvi modell csak strukturált szándékfordító lehet; a Core
  helyben ellenőrzi a valódi célt, a jogosultságot és a kockázatot.

## Ellenőrzés

- A célzott Core-, Action Review- és Local Web UI-tesztek sikeresek.
- A valós macOS Discovery ellenőrzése igazolta a VS Code `Code` /
  `com.microsoft.VSCode` leltárbejegyzését.
- Az élő, AI-mentes próba két `ALL-is-One_Project` jelöltet mutatott, ezért
  helyesen nem indított automatikus megnyitást.
