# Linux_Codi — környezet-előkészítési kapu

## Jelenlegi állapot

Az SSH-kapcsolat és a projektmappa elkészült. A projekt Git-bundle-ből jött
létre, így teljes commitelőzménye van, de a privát GitHub-repozitóriumhoz a
Linux gépen még külön hitelesítés kell. A Python virtuális környezet létrehozása
azért állt meg, mert az Ubuntu `python3.14-venv` csomagja még nincs telepítve.

## E0.1 — Rendszercsomagok

Linux_Codi a felhasználó jóváhagyása után telepítse:

```bash
sudo apt-get update
sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y \
  python3.14-venv build-essential ripgrep curl jq nodejs npm
```

Nem telepíthet alternatív kernelt, drivert, konténerrendszert, távoli elérési
szolgáltatást vagy globális Python-csomagot ebben a kapuban.

## E0.2 — Fejlesztői Python-környezet

```bash
cd /home/szabog/ALL-is-One_Project
rm -rf ALL-is-One/.venv
python3 -m venv ALL-is-One/.venv
ALL-is-One/.venv/bin/python -m pip install --upgrade pip
ALL-is-One/.venv/bin/python -m pip install \
  -r requirements.txt -r requirements-dev.txt
```

Az `rm -rf` csak a pontos, félkész
`/home/szabog/ALL-is-One_Project/ALL-is-One/.venv` célra engedélyezett. Más
könyvtár törlése tilos.

## E0.3 — Alvás és kijelző

A fejlesztőgép ne suspendáljon és ne hibernáljon, de a kijelző külön
időzítéssel kikapcsolhat. A felhasználó jóváhagyása után:

```bash
sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target
```

Az LXQt inaktivitási műveletét külön kell `Do nothing`/`Semmi` értékre tenni.
A kijelző kikapcsolási célértéke 15 perc. Linux_Codi ne kapcsolja ki az SSH-t,
a hálózatot vagy a képernyőzárat.

Visszaállítási parancs, amelyet a handoffban is rögzíteni kell:

```bash
sudo systemctl unmask sleep.target suspend.target hibernate.target hybrid-sleep.target
```

## E0.4 — Git és GitHub

1. Ellenőrizze, hogy a munkafa tiszta és a `main` commitja a handoffban jelzett
   kiindulópont.
2. A privát GitHub-eléréshez külön Linux fejlesztői kulcs vagy GitHub CLI
   device login használható; Macről származó token másolása tilos.
3. A GitHub-hitelesítés elkészültéig helyi commit készülhet, push nem.
4. Állítsa be a Git identitást kizárólag a projektben, ne globálisan, ha nincs
   kifejezett felhasználói döntés.

## E0.5 — Bootstrap-ellenőrzés

Kötelező kimenet:

```bash
git status --short --branch
python3 --version
ALL-is-One/.venv/bin/python --version
node --version
npm --version
rg --version
gcc --version
systemctl is-enabled sleep.target suspend.target hibernate.target hybrid-sleep.target
```

Elvárt eredmény:

- tiszta Linux fejlesztési ág;
- működő Python virtualenv;
- elérhető build- és Dashboard-eszközök;
- mind a négy alvási cél `masked`;
- SSH a képernyő kikapcsolása után is elérhető.

## Megállási kapu

E0 után Linux_Codi dokumentálja az eredményt a `REVIEW_REQUEST.md` fájlban és
megáll. L1 implementáció csak Mac_Codi környezetátvétele után indulhat.
