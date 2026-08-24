# Linux-Codi → Mac-Codi L8 review-kérés

## Azonosítás

- dátum: 2026-08-14
- sprint: L8.1–L8.5 — Linux Developer Alpha Distribution
- ág: `codex/linux-developer-alpha-distribution`
- hiteles kanonikus alap: `dede6eaf6e6bf36119e7f9882a2fde5e7711bd74`
- implementációs commitok: `0b6ea23b`, `9aaabfe6`, `74e14bb1`, `73461dcb`
- main merge: nem történt
- integrity manifest regenerálása: nem történt
- L9: nem indult el

## Az öt lépés eredménye

### L8.1 — Közös szerződésparitás

- A közös Alpha readiness, runtime stack, process supervisor és Dashboard build
  maradt az egyetlen szerződéses út.
- Linux-specifikus Core-, Policy-, approval- vagy Dashboard-fork nem készült.
- Presentation/Visual/Blender témák és macOS/Windows natív kód nem változott.

### L8.2 — Reprodukálható source-staging csomag

- A builder kizárólag Gitben követett, engedélyezett kanonikus forrásokat vesz
  át determinisztikus sorrendben és jogosultságokkal.
- A metadata Git HEAD-hez, verzióhoz és a kanonikus integrity manifest
  digestjéhez kötött; a checksum-katalógus pontos fájltagságot ír elő.
- `.git`, `.venv`, cache, `node_modules`, `.env`, log, runtime-state,
  felhasználói adat és ismert secret-formátum nem kerülhet a csomagba.
- Meglévő output csak saját, ellenőrzött Linux Alpha buildként cserélhető.

### L8.3 — XDG launcher és felügyelt lifecycle

- XDG-kompatibilis desktop-entry és a közös Dashboard ikon kerül a stagingbe.
- A launcher kizárólag `run`, `status`, `stop` parancsot fogad; tetszőleges
  parancs-, shell- vagy argumentum-végrehajtás nincs.
- A Linux resident a közös `AlphaProcessSupervisor` és runtime stack útját
  használja, XDG state alatt tartva a minimális állapotot.
- A telepített, ellenőrzött package futás közben nem kap bytecode-módosítást.

### L8.4 — User-scope install szerződés

- Telepítés csak user-scope prefixre engedélyezett; rendszerkönyvtár, HOME
  gyökér, sudo és credential tilos.
- Install, verify, explicit update, rollback és uninstall kezelt receiptből és
  pontos digestből dolgozik; idegen vagy módosított fájlnál fail closed.
- Az uninstall csak kezelt termékfájlokat távolít el, az XDG state-et megőrzi.
- Az ideiglenes prefix kivétel kizárólag a teszt API-ban használható.

### L8.5 — Automatizált és natív kapu

- L8-célkapu: `39 passed`
- minden `test_linux*.py`: `101 passed`
- teljes natív regresszió: `829 passed, 11 skipped`
- `git diff --check`: sikeres
- két külön natív build checksum-katalógusa azonos:
  `14699ba23ed46d53c39cf6488c3d8e3af09aa6d0160dea6830bfaacfb644da71`
- mindkét csomag önellenőrzése sikeres
- ideiglenes `/tmp` prefix install és verify: sikeres
- uninstall: kezelt termékfa eltűnt, külön XDG state tesztfájl megmaradt
- a csomag uninstall után is változatlanul ellenőrizhető maradt

## Valós readiness és ismert korlát

Ez a csomag `source-staging`, nem önmagában futáskész bináris disztribúció.
A kanonikus checkoutban nincs kész közös Dashboard production build és annak
szükséges Node runtime-eleme. Emiatt a metadata és az install-verification
kötelezően ezt jelenti:

```text
runtime_ready: false
runtime_reason: external_runtime_prerequisites_required
```

A verifier sikere kizárólag a csomag sértetlenségét és szerződésességét
bizonyítja, nem állít hamis futáskészséget. Runtime/GUI nem indult; a későbbi
futtatható Alpha-candidate-hez a közös Dashboard production buildet és az
ellenőrzött Python/Node runtime-prerequisite útvonalat Mac-Codinak kell a
kanonikus csomagfolyamatban rendeznie.

## Módosított fájlok

- `ALL-is-One/Development/Alpha/linux_resident.py`
- `ALL-is-One/Development/Alpha/runtime_readiness.py`
- `ALL-is-One/Development/Alpha/runtime_stack.py`
- `ALL-is-One/test_alpha_runtime_readiness.py`
- `ALL-is-One/test_alpha_runtime_stack.py`
- `ALL-is-One/test_linux_distribution.py`
- `Distribution/Developer-Alpha/Linux/INSTALLATION.md`
- `Distribution/Developer-Alpha/Linux/VERSION`
- `Distribution/Developer-Alpha/Linux/build_alpha.py`
- `Distribution/Developer-Alpha/Linux/install.py`
- `Distribution/Developer-Alpha/Linux/launcher.py`
- `Distribution/Developer-Alpha/Linux/org.allisone.DeveloperAlpha.desktop.in`
- `Distribution/Developer-Alpha/Linux/release-manifest.json`
- `Distribution/Developer-Alpha/Linux/verify.py`
- `Docs/HANDOFF/Linux_Development/CURRENT_TASK.md`
- `Docs/HANDOFF/Linux_Development/REVIEW_REQUEST.md`

Nem változott: Core/Policy, Presentation/Visual/Blender, macOS/Windows natív
kód, `Docs/USER_TESTS.md` és `integrity_manifest.json`.

## Biztonsági audit

- Nincs `shell=True`, általános shell, tetszőleges parancs, sudo, credential-,
  jelszó-, PIN- vagy biometria-kezelés.
- Nincs élő felhasználói telepítés vagy rendszerkönyvtári írás.
- A csomag verifier pontos tagságot, symlink-tiltást, path-policyt,
  checksumokat, secret- és user-data kizárást érvényesít.
- A launcher nem nyit új végrehajtási kerülőutat.
- A csomagfákat a verify/install próba nem módosította.

## Jogosultság és személyes teszt

- Kért OS-jogosultság: nincs.
- Sudo, credential és csomagtelepítés: nem történt.
- Élő felhasználói install, ikonos indítás és látható Dashboard: nem történt.
- Személyes acceptance: nem történt és nincs elfogadottnak jelölve.
- A későbbi személyes próba kizárólag a kanonikus `UT-020` rekord szerint
  végezhető; új USER_TESTS igazságforrás nem készült.

## Kért Mac-Codi döntés

- Technikai review az L8 commitokra és erre a handoffra.
- A futáskész prerequisite-kezelés, integrity manifest és kanonikus main
  integráció Mac-Codi feladata.
- L9 a dokumentált elfogadásig zárva marad.

## Mac-Codi technikai döntés — 2026-08-14

- döntés: `accepted` technikai source-staging csomagalapként;
- Mac hordozhatósági célkapu: `25 passed`;
- `py_compile` és `git diff --check`: sikeres;
- review-javítás: az explicit teszt-prefix a tényleges, feloldott platformos
  temp könyvtárhoz kötődik; ez csak a teszt API hordozhatóságát javítja;
- valós readiness változatlan: `runtime_ready=false`;
- személyes install/GUI/lifecycle acceptance: nem történt, `UT-020` halasztott;
- L9: nem indult el.
