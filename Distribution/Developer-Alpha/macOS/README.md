# Developer Alpha Distribution — macOS

Ez a könyvtár az ALL-is-One macOS Developer Alpha kanonikus csomagolási
receptje. Nem tartalmaz buildelt alkalmazást vagy titkos adatot.

## Build

A projekt gyökeréből:

```bash
ALL-is-One/.venv/bin/python Distribution/Developer-Alpha/macOS/build_alpha.py --replace
```

Az eredmény a Gitből kizárt következő könyvtárba kerül:

```text
dist/Developer-Alpha/macOS/
```

Az elkészült csomag tartalmazza az alkalmazást, a release-manifestet, az
integrity snapshotot, a telepítési leírást és a SHA-256 ellenőrzőlistát.

## Határ

A recept verziózott és kanonikus. A `dist/` újraépíthető helyi termék, ezért
nem Git-forrás. A jelenlegi Alpha forráshoz kötött; önálló, aláírt és
notarizált kiadás egy későbbi mérföldkő.
