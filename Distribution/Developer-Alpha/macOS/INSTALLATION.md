# ALL-is-One Developer Alpha — macOS telepítés

Ez a csomag személyes fejlesztői Alpha. A benne lévő alkalmazás a helyi,
kanonikus projektforrást használja; nem hordozható végfelhasználói kiadás.

## Ellenőrzés

```bash
./verify.sh
```

## Telepítés és frissítés

```bash
./install.sh
```

Alapértelmezett cél: `~/Applications/ALL-is-One.app`. Meglévő telepítés csak
az explicit `--replace` kapcsolóval cserélhető. A telepítő a csomagot előbb
ellenőrzi, megtartja az előző buildet, és receiptet ír a felhasználói
Application Support könyvtárba.

```bash
./install.sh --replace
./install.py rollback
```

## Eltávolítás

```bash
./uninstall.sh
```

Az eltávolító az alkalmazást és csak a telepítő saját állapotát a felhasználó
Kukájába helyezi. A Core helyi adatai és Keychain-bejegyzései nem törlődnek.
