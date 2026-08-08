# Linux_Codi → Mac_Codi review-kérés

## Azonosítás

- dátum: 2026-08-08
- sprint/kapu: L1 — PLATFORM 1.x-L, Adapter + Discovery Foundation
- ág: `codex/linux-platform-foundation`
- commit: a review-kérést tartalmazó ág-HEAD
- kiinduló `main` commit: `5c16f8dc43f6ea7104c1695d5fb5322c27fb0dc8`

## Hatókör

- elvégzett lépések: `LinuxAdapter` közös EventBus-szal, idempotens lifecycle-lal és rollbackkel; `LinuxDiscovery` read-only OS/session/hardver/fájlrendszer/hálózat/alkalmazás/fejlesztőeszköz snapshot; Engine lazy Linux-adapter választás; céltesztek
- érintett fájlok: `ALL-is-One/Platform/Linux/{__init__,adapter,discovery}.py`, `ALL-is-One/Engine/engine.py`, `ALL-is-One/test_linux_adapter.py`, ez a review-kérés
- szándékosan nem érintett területek: monitorimplementációk; `Core/`; `Security/`; `Policy/`; `Visual/`; `Presentation/`; macOS/Windows Platform; Distribution; `integrity_manifest.json`

## Környezet

- Ubuntu/kernel: Ubuntu 26.04 LTS; Linux 7.0.0-29-generic x86_64
- Python/Node/npm: Python/venv 3.14.4; Node v22.22.1; npm 9.2.0
- desktop/session: LXQt/X11; a discovery a saját folyamatának XDG session környezetét jelenti
- alvási célok: mind a négy sleep/suspend/hibernate cél `masked`; LXQt idle action `Nothing`, monitor-off 15 perc
- GitHub-hozzáférés: HTTPS origin konfigurálva; Linux-hitelesítés és push továbbra sincs

## Ellenőrzések

```text
parancs: .venv/bin/python -m pytest -q test_linux_adapter.py
eredmény: 9 passed

parancs: .venv/bin/python -m pytest -q test_engine.py test_windows_adapter.py test_linux_adapter.py
eredmény: 43 passed, 4 skipped, 1 meglévő collection warning

parancs: .venv/bin/python -m pytest -q
eredmény: 626 passed, 11 skipped, 12 failed; az L1 céltesztek nem hibáztak

parancs: .venv/bin/python -m pytest -q test_local_web.py::test_dashboard_token_can_request_one_runtime_shutdown
eredmény: 1 passed (a teljes suite időzítésérzékeny hibája izoláltan nem reprodukálható)

parancs: python -m py_compile + git diff --check
eredmény: megfelelt
```

- célzott Linux-tesztek: EventBus forwarding; platform support; üres lifecycle idempotencia; start rollback; Engine lazy selection; teljes JSON snapshot; os-release; `.desktop` normalizálás és hibás rekord kihagyása; tool presence végrehajtás nélkül
- közös szerződéstesztek: Engine + Windows + Linux regresszió megfelelt
- `git diff --check`: megfelelt
- munkafa állapota: a review commit után tiszta ág elvárt

## Biztonság és adatkezelés

- kért új jogosultság: nincs
- használt natív API vagy eszköz: Python standard library, `psutil`, `/etc/os-release`, freedesktop `.desktop` metaadatok
- tárolt adat: nincs; a snapshot memóriában keletkezik
- kizárt érzékeny adat: nincs környezeti változóérték, alkalmazásindítás, shell, folyamatparancssor, tartalom, jelszó, token vagy providerkulcs
- rollback/leállítás: az adapter csak az adott `start_monitor()` hívásban sikeresen indított monitorokat állítja le fordított sorrendben; L1-ben natív monitor még nincs

## Ismert korlátok

- A natív monitorok szándékosan az L2 kapukra maradtak; az L1 event bus jelenleg injektált/teszt monitorokat fogad.
- A discovery csak közvetlen `.desktop` fájlokat olvas a szabványos alkalmazáskönyvtárakból, a `Hidden`/`NoDisplay` és hibás rekordokat kihagyja, az `Exec` mezőt nem adja tovább.
- A teljes suite 12 hibája közül 8 macOS-only teszt Linuxon hibás skip/feltétel miatt fut; 3 integrity-elvárás a tiltott, nem regenerált manifest miatt `unknown`; 1 időzítésérzékeny webteszt izoláltan átment. Ezek egyikét sem módosította az L1 csomag.

## Személyes tesztigény

- szükséges / nem szükséges: nem szükséges az L1 read-only adapter/discovery átvételéhez
- pontos lépések: opcionálisan futtasd a Linux discovery snapshotot és ellenőrizd az Ubuntu/LXQt/tool/app tényeket
- várható, látható eredmény: kizárólag strukturált, JSON-szerializálható helyi tények; nincs alkalmazásindítás vagy rendszerállapot-változás

## Következő kapu

Linux_Codi javaslata:

> Elfogadás után az L2 első kétlépéses csomagja — process/application lifecycle és network path/interface monitor — nyitható meg. A következő sprint nem indulhat Mac_Codi dokumentált átvétele előtt.
