# Linux-Codi → Mac-Codi L7 review-kérés

## Azonosítás

- dátum: 2026-08-14
- sprint: L7.1–L7.5 — Linux Dashboard/Gateway parity
- ág: `codex/linux-dashboard-gateway-parity`
- hiteles kanonikus alap: `9e2d59f24fde047d28d065a1b2c4e4df2b168bef`
- implementációs commit: `9b5d7d5177503c1e75864300c6c29d287dcf3019`
- main merge: nem történt
- L8: nem indult el

## Az öt lépés eredménye

### L7.1 — Közös szerződésparitás

- A meglévő közös `DashboardGateway`, `LocalWebUIAdapter`, Alpha runtime,
  provider-, task-, review- és outcome-szerződés maradt az egyetlen útvonal.
- Linux Dashboard-fork, Linux-specifikus Core/Policy és külön approval-lánc
  nem készült.
- Presentation/Visual/Blender téma- vagy natív macOS/Windows fájl nem változott.

### L7.2 — Tokenes loopback lifecycle

- A Core Gateway továbbra is kizárólag `127.0.0.1` címre köt.
- A process-scoped token hossza 32–256 karakter; összehasonlítása constant-time.
- A runtime pontos `http://127.0.0.1:<dashboard-port>` origint ad át a Core-nak.
- Idegen origin érvényes token mellett is `403`; hiányzó/hibás token `403`.
- Native kliens Origin nélkül csak a privát tokennel használható.
- Start/start és stop/stop idempotens; thread-start hiba bezárja a listenert és
  tiszta adapterállapotot hagy.

### L7.3 — Valós, payloadmentes snapshotok

- Core/system, capability maturity/readiness, local-AI, speech, session és
  integrity külön, provenance- és timestamp-kötött domainek.
- Local-AI: csak runtime ID, availability, endpoint reachability és evidence;
  executable path és endpoint URL nincs a Dashboard-kimenetben.
- Speech: csak availability, permission, darabszám, locale és recognizer ID;
  hangnév, mikrofon-ID, command path és hangadat nincs a kimenetben.
- Session saját Core source/observed-at értéket kap.
- Integrity csak technikai/trust státuszt és számlálókat ad; fájlútvonal és
  digest nincs a Dashboard-kimenetben.
- Evidence hiányakor LIVE helyett truthful `unknown/unavailable` készül.

### L7.4 — Közös műveleti út és őszinte Linux-korlát

- Provider, task, intent és UI-control a meglévő közös gatewayn halad.
- Linux Dashboard action-review még nincs közösen integrálva; GET eredménye
  `unavailable`, propose/approve eredménye `not_executable` és
  `execution_started: false`.
- A beküldött action payload nem tükröződik az outcome-ba és nem kerül logba.
- Hamis siker, automatikus approval és natív Linux-végrehajtás nem történt.

### L7.5 — Automatizált és natív kapu

- célkapu: `81 passed`
- minden `test_linux*.py`: `90 passed`
- teljes natív regresszió: `812 passed, 11 skipped, 3 failed`
- a 3 hiba kizárólag a review-ágon szándékosan nem regenerált integrity
  manifest miatt várt `baseline_match`, miközben az új kezelt Python-fájlok
  helyesen `modified` állapotot adnak; funkcionális L7-hiba nincs
- `py_compile`: sikeres
- `git diff --check`: sikeres
- tiltott területek és `integrity_manifest.json`: változatlanok
- desktop viewport-szerződés: 1280×800, 1440×900, 1920×1080
- mobil/tablet Dashboard nem készült

## Élő Lubuntu-próba

- host: `szabo-eb1503`
- valós Linux discovery snapshotból Core Dashboard készült
- bind: `127.0.0.1`, dinamikus tesztport
- ismételt start ugyanazt a szerver-információt adta
- helyes token+origin: HTTP 200
- hibás token: HTTP 403
- idegen origin: HTTP 403
- snapshot schema: `dashboard_snapshot.v1`
- Core origin: `live`
- local-AI és speech origin: `live`
- readiness platform: `Linux`
- kétszeri stop után listener nincs

Az SSH headless sessionben a teljes Engine start a meglévő X11
alkalmazásmonitor `DISPLAY` hiánya miatt szabályosan rollbackelt. A Gateway
ezután valós discovery snapshottal, monitorindítás nélkül lett tesztelve. Ez
headless-korlát, nem lett kerülőúttal vagy környezeti hamisítással elfedve.

## Módosított fájlok

- `ALL-is-One/Core/dashboard_gateway.py`
- `ALL-is-One/Development/Alpha/runtime_stack.py`
- `ALL-is-One/Interaction/local_web.py`
- `ALL-is-One/main.py`
- `ALL-is-One/test_alpha_runtime_stack.py`
- `ALL-is-One/test_dashboard_gateway.py`
- `ALL-is-One/test_local_web.py`
- `Docs/HANDOFF/Linux_Development/CURRENT_TASK.md`
- `Docs/HANDOFF/Linux_Development/REVIEW_REQUEST.md`

Nem változott: Presentation/Visual/Blender, macOS/Windows natív kód,
Distribution, `Docs/USER_TESTS.md`, `integrity_manifest.json`.

## Biztonsági audit és korlátok

- Új shell, `shell=True`, tetszőleges parancs, sudo, telepítés, credential-,
  PIN-, biometria- vagy hangkezelés nincs.
- A Dashboard token környezeti átadású, nem jelenik meg argumentumban, logban,
  snapshotban vagy dokumentált élő eredményben.
- Az Origin-védelem a fix helyi Dashboard processre korlátozott; ez nem Remote
  Access és nem mobil kliens.
- A Linux action-review tudatosan nem végrehajtható, amíg a közös Core approval
  és Integration kötése külön sprintben nem készül el.
- Az SSH headless Engine-start teljes monitorlifecycle-ja DISPLAY nélkül nem
  igazolható; helyi grafikus sessionben későbbi acceptance szükséges.
- Az integrity snapshot ezen az ágon helyesen `modified`, mert manifest
  regenerálása tiltott.

## Jogosultság és személyes teszt

- Kért OS-jogosultság: nincs.
- Sudo, credential, csomagtelepítés és látható GUI: nem történt.
- Személyes Dashboard- vagy hang-acceptance: nem történt és nincs elfogadottnak
  jelölve.
- Későbbi személyes igény: grafikus Linux sessionben desktop Dashboard
  indítás/leállítás és supported operation review út; csak a kanonikus
  `Docs/USER_TESTS.md` meglévő rekordja szerint, új igazságforrás nélkül.

## Kért Mac-Codi döntés

- Technikai review az L7 implementációs commitra és erre a handoffra.
- Integrity manifest és kanonikus main integráció csak Mac-Codi átvételben.
- L8 a dokumentált elfogadásig zárva marad.
