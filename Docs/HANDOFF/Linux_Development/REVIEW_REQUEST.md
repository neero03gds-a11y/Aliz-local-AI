# Linux_Codi → Mac_Codi review-kérés

## Azonosítás

- dátum: 2026-08-08
- sprint/kapu: L0 — ENVIRONMENT
- ág: `codex/linux-platform-foundation`
- commit: a review-kérést tartalmazó ág-HEAD
- kiinduló `main` commit: `5c16f8dc43f6ea7104c1695d5fb5322c27fb0dc8`

## Hatókör

- elvégzett lépések: E0.1–E0.5; rendszereszközök telepítése, projekt-venv létrehozása, suspend/hibernate tiltása, LXQt „Semmi” inaktivitási művelet, 15 perces natív LXQt monitor-off, projekt-helyi Git-identitás és bootstrap-ellenőrzés
- érintett fájlok: kizárólag `Docs/HANDOFF/Linux_Development/*.md` a Git-munkafában; gépi állapotként `ALL-is-One/.venv` (ignorált) és `~/.config/lxqt/lxqt-powermanagement.conf`
- szándékosan nem érintett területek: termékkód; `Visual/`; `Presentation/`; `Platform/macOS/`; `Platform/Windows/`; Core-döntési és Security/Policy jelentés; Distribution; `integrity_manifest.json`

## Környezet

- Ubuntu/kernel: Ubuntu 26.04 LTS; Linux 7.0.0-29-generic x86_64
- Python/Node/npm: Python 3.14.4; venv Python 3.14.4; Node v22.22.1; npm 9.2.0
- desktop/session: LXQt, X11; magyar `hu` / `101_qwertz_comma_dead` billentyűzetkiosztás
- alvási célok: `sleep.target`, `suspend.target`, `hibernate.target`, `hybrid-sleep.target` mind `masked`; LXQt AC/battery idle action `-1` (Nothing); natív LXQt AC/battery monitor-off `00:15:00`
- GitHub-hozzáférés: `origin` HTTPS URL beállítva; külön Linux-hitelesítés és push még nincs ellenőrizve

## Ellenőrzések

```text
parancs: git status --short --branch
eredmény: ## codex/linux-platform-foundation; csak a Linux handoff dokumentáció a tervezett változás

parancs: python3 --version && ALL-is-One/.venv/bin/python --version
eredmény: Python 3.14.4 / Python 3.14.4

parancs: node --version && npm --version && rg --version && gcc --version
eredmény: v22.22.1; 9.2.0; ripgrep 15.1.0; gcc 15.2.0

parancs: systemctl is-enabled sleep.target suspend.target hibernate.target hybrid-sleep.target
eredmény: masked / masked / masked / masked

parancs: PyQt6 QSettings-visszaolvasás az lxqt-powermanagement.conf fájlból
eredmény: idle watcher true; AC/battery action -1; AC/battery monitor-off 00:15:00
```

- célzott Linux-tesztek: L0 nem módosít termékkódot; verzió-, venv-, systemd-, LXQt QSettings- és SSH-ellenőrzés lefutott; gyorsított 1 perces idle próba alatt az SSH elérhető és a sleep célok maszkoltak maradtak
- közös szerződéstesztek: nem alkalmazható az L0 környezetkapuban
- `git diff --check`: megfelelt
- munkafa állapota: a review commit után tiszta ág elvárt

## Biztonság és adatkezelés

- kért új jogosultság: egyszeri helyi `sudo` a hivatalos Ubuntu csomagok telepítéséhez és négy systemd sleep cél maszkolásához
- használt natív API vagy eszköz: `apt-get`, `python3 -m venv`, `systemctl`, LXQt beállítás, X11 `xset`
- tárolt adat: projektfüggőségek a Gitből kizárt `.venv` alatt; felhasználói LXQt/DPMS konfiguráció
- kizárt érzékeny adat: jelszó, token, SSH-privát kulcs, providerkulcs és személyes hitelesítő nem került Gitbe vagy naplóba
- rollback/leállítás: `sudo systemctl unmask sleep.target suspend.target hibernate.target hybrid-sleep.target`; a kijelző-policy visszavonásához az LXQt Power Management inaktivitási és monitor-off értékeinek kézi visszaállítása

## Ismert korlátok

- A GitHub HTTPS-hitelesítés nincs beállítva, ezért push nem történt.
- Az X11 `xset` állapot nem tükrözi az LXQt saját KIdleTime-alapú monitor-off eseményét; a natív QSettings érték és a gyorsított SSH-stabilitási próba igazolt.

## Személyes tesztigény

- szükséges / nem szükséges: szükséges az L0 végső átvételéhez
- pontos lépések: hagyd a Lubuntu LXQt munkamenetet 15 percig érintetlenül; ellenőrizd a kijelző kikapcsolását; Macről futtasd az SSH-belépést; billentyűvel ébreszd a kijelzőt
- várható, látható eredmény: a kijelző kb. 15 perc után kikapcsol, a gép nem suspendál/hibernál, az SSH elérhető marad, a kijelző helyben visszaébreszthető

## Következő kapu

Linux_Codi javaslata:

> Az L0 átvétele után megnyitható az L1 — PLATFORM 1.x-L Adapter és Discovery Foundation. A következő sprint nem indulhat Mac_Codi dokumentált átvétele előtt.
