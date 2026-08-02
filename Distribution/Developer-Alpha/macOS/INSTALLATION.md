# ALL-is-One Developer Alpha — macOS telepítés

Ez a csomag személyes fejlesztői Alpha. A benne lévő alkalmazás a helyi,
kanonikus projektforrást használja; nem hordozható végfelhasználói kiadás.

## Ellenőrzés

```bash
./verify.sh
```

## Telepítés

```bash
./install.sh
```

Alapértelmezett cél: `~/Applications/ALL-is-One.app`. Meglévő telepítés csak
az explicit `--replace` kapcsolóval cserélhető.

## Eltávolítás

```bash
./uninstall.sh
```

Az eltávolító nem törli véglegesen az alkalmazást, hanem a felhasználó
Kukájába helyezi. A Core helyi adatai és Keychain-bejegyzései nem törlődnek.
