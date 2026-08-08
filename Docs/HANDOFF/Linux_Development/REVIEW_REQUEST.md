# Linux_Codi → Mac_Codi review-kérés

## Azonosítás

- dátum: 2026-08-08
- sprint/kapu: L2-A — process/application lifecycle + network path/interface
- ág: `codex/linux-process-network-monitors`
- commit: a review-kérést tartalmazó ág-HEAD
- kiinduló `main` commit: `2c804a96deb7869f39c4131ad64a2c11b8e70e5e`

## Hatókör

- elvégzett lépések: natív, eseményvezérelt `LinuxProcessMonitor` X11/EWMH alkalmazáséletciklussal; natív `LinuxNetworkMonitor` route-netlink interface/address/route eseményekkel; bekötés a közös LinuxAdapter lifecycle-ba és EventBusba
- érintett fájlok: `ALL-is-One/Platform/Linux/{adapter,process_monitor,network_monitor}.py`, `ALL-is-One/test_linux_adapter.py`, ez a review-kérés
- szándékosan nem érintett területek: L2-B monitorok; `Core/`; Security/Policy; Visual/Presentation; macOS/Windows; Distribution; `integrity_manifest.json`

## Környezet

- Ubuntu/kernel: Ubuntu 26.04 LTS; Linux 7.0.0-29-generic x86_64
- Python/Node/npm: Python/venv 3.14.4; Node v22.22.1; npm 9.2.0
- desktop/session: LXQt/X11; élő monitorpróba `DISPLAY=:0` és a felhasználó saját Xauthority állapotával
- alvási célok: L0 szerint maszkolva; ebben a sprintben nem módosultak
- GitHub-hozzáférés: közvetlen HTTPS fetch hitelesítés hiányában megállt; a Mac-Codi által GitHubra feltöltött, ellenőrzött `2c804a9` main teljes Git-bundle-ből került az `origin/main` refbe; credential nem került át

## Ellenőrzések

```text
parancs: .venv/bin/python -m pytest -q test_linux_adapter.py test_engine.py test_windows_adapter.py
eredmény: 50 passed, 4 skipped, 1 meglévő collection warning

parancs: élő LinuxProcessMonitor start/stop/restart LXQt/X11-en
eredmény: running=True; 2 user-visible PID felismerve; restart=True; stopped=True

parancs: élő LinuxAdapter start/start/stop/stop két natív monitorral
eredmény: process=True, network=True; idempotens start; mindkettő tisztán leállt

parancs: python -m pip wheel . --no-deps
eredmény: all_is_one-0.1.0-py3-none-any.whl sikeresen elkészült

parancs: teljes pytest quality gate
eredmény: 646 passed, 11 skipped, 12 failed; az L2-A céltesztek nem hibáztak

parancs: python -m py_compile + git diff --check + boundary rg audit
eredmény: megfelelt
```

- célzott Linux-tesztek: közös EventBus forwarding; process launch/termination normalizálás; változatlan appkészlet elnyomása; hiányzó X11 session tiszta startup rollback; több netlink üzenet/alignment; csonka datagram elutasítása; natív route-netlink restart; adapter idempotencia és rollback
- közös szerződéstesztek: Engine + Windows + Linux regresszió megfelelt
- `git diff --check`: megfelelt
- munkafa állapota: a review commit után tiszta ág elvárt

## Biztonság és adatkezelés

- kért új jogosultság: nincs; route-netlink multicast unprivileged felhasználóként működik
- használt natív API vagy eszköz: `libX11` EWMH `_NET_CLIENT_LIST`/`_NET_WM_PID`; Linux `AF_NETLINK/NETLINK_ROUTE`; `select` és socketpair leállítás
- tárolt adat: futás közben csak az aktuális user-visible PID→folyamatnév cache; leállításkor törlődik
- kizárt érzékeny adat: nincs ablak-/dokumentumcím, parancssor, process memory, DNS, címzett, csomag-, forgalom- vagy tartalomfigyelés
- rollback/leállítás: minden thread eseményvezérelt socketpair ébresztéssel áll le; adapter startup-hibánál az adott hívásban már elindított monitort fordított sorrendben leállítja

## Ismert korlátok

- Az alkalmazásmonitor ebben a kapuban X11/EWMH-specifikus. Waylandhez külön, compositor/protokoll-alapú review szükséges; nincs polling fallback.
- Az alkalmazás megszűnését az utolsó user-visible X11 ablak PID-jének eltűnése jelenti, nem a háttérfolyamat tényleges kilépése.
- A network monitor kernel interface/address/route változást jelent, de nem állít internetelérhetőséget és nem olvas címet, DNS-t vagy forgalmat.
- A teljes suite 12 hibája: macOS-only tesztek Linuxon futó platformguardjai, a szándékosan nem regenerált integrity manifest, valamint egy macOS Alpha preflight fixture. Ezeket az L2-A nem módosítja.

## Személyes tesztigény

- szükséges / nem szükséges: nem szükséges; mindkét natív forrás élő start/stop próbája megtörtént
- pontos lépések: opcionálisan nyiss/zárj egy LXQt alkalmazást vagy változtass hálózati interfészállapotot egy későbbi megfigyelési tesztben
- várható, látható eredmény: csak normalizált lifecycle/path esemény; nincs tartalom vagy automatikus művelet

## Következő kapu

Linux_Codi javaslata:

> L2-A elfogadás után nyitható az L2-B power/sleep/thermal és device/service/local-AI monitorcsomag. A következő csomag Mac-Codi dokumentált átvétele előtt nem indulhat.
