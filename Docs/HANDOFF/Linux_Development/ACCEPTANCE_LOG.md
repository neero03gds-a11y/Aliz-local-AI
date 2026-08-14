# Linux Development — Mac_Codi átvételi napló

## Bejegyzési szabály

Minden átvétel külön bejegyzést kap:

- dátum;
- Linux-ág és commit;
- sprint/kapu;
- Macen futtatott hordozhatósági ellenőrzések;
- Linuxon igazolt natív tesztek;
- személyes teszt eredménye;
- döntés: `accepted`, `changes-requested` vagy `rejected`;
- kanonikus `main` commit, ha integrálva lett.

## Aktuális állapot

Az L0–L8 kapuk technikailag elfogadva. Az L8 kanonikus integrációs jelöltje
reprodukálható, ellenőrzött Linux source-staging csomagot ad, de őszintén
`runtime_ready=false` állapotú, mert a közös Dashboard production build és a
futtatási előfeltételek még nem részei a csomagnak. L9 személyes elfogadás nem
indult el. A platform-, session-, local-AI-, hang-, mikrofon-, credential- és
Dashboard-readiness tények továbbra sem adnak önálló végrehajtási
jogosultságot.

## 2026-08-08 — L0 ENVIRONMENT

- Linux-ág és commit: `codex/linux-platform-foundation`, `1add583`
- sprint/kapu: L0 — ENVIRONMENT
- Macen futtatott hordozhatósági ellenőrzések: commitútvonal-audit; tiltott területek érintetlensége; `git diff --check`; SSH-újracsatlakozás
- Linuxon igazolt natív tesztek: Python/venv, Node/npm, ripgrep, GCC; négy systemd sleep cél `masked`; LXQt AC/battery idle action `-1`; natív monitor-off `00:15:00`; gyorsított idle próba alatt SSH elérhető
- személyes teszt eredménye: a felhasználó 2026-08-08-án kifejezetten engedélyezte a továbblépést; a teljes 15 perces vizuális próba későbbi stabilitási ellenőrzésként megmarad
- döntés: `accepted`
- kanonikus `main` commit: még nincs integrálva; az L1 ugyanazon elkülönített Linux-ágon nyitható meg

## 2026-08-08 — L1 PLATFORM Adapter + Discovery Foundation

- Linux-ág és commit: `codex/linux-platform-foundation`, `5bf94fc`
- Mac review-javítás: `codex/linux-platform-foundation-reviewed`, `59db0bd`
- sprint/kapu: L1 — PLATFORM 1.x-L
- Macen futtatott hordozhatósági ellenőrzések: Linux + Engine + Windows szerződéstesztek; `git diff --check`; tiltott végrehajtási és érzékenyadat-minták auditja
- Linuxon igazolt natív tesztek: 43 sikeres, 4 szabályosan kihagyott, 1 meglévő collection warning
- Macen igazolt céltesztek: 43 sikeres, 4 szabályosan kihagyott, 1 meglévő collection warning
- személyes teszt eredménye: nem szükséges; a csomag kizárólag read-only adapter- és discovery-alap
- biztonsági eredmény: nincs shell-végrehajtás, alkalmazásindítás, tárolt snapshot, credential vagy tartalomgyűjtés
- döntés: `accepted`
- kanonikus `main` commit: `5dab516` (`Merge Linux platform foundation`)

## 2026-08-08 — L1 kanonikus utóellenőrzés

- ellenőrzött ág: `main`, `25de61e`
- integrált Linux commit: `9262b55`, merge commit: `5dab516`
- Macen futtatott szerződéstesztek: Engine + Windows + Linux
- eredmény: `43 passed, 4 skipped`, egy meglévő pytest collection warning
- teljes kanonikus Python-regresszió: `675 passed, 4 skipped`
- GitHub quality gates: Operational Baseline és Cross-platform Paths sikeres
- döntés: `accepted`
- következő megnyitható kapu: L2-A read-only monitorcsomag

## 2026-08-08 — L2-A process/application + network path monitorok

- Linux-ág és commit: `codex/linux-process-network-monitors`, `3dc4a3b`
- kanonikus integráció: `e2449e0`
- sprint/kapu: L2-A — PLATFORM 1.x-L read-only monitorcsomag
- Linuxon igazolt natív tesztek: X11 process/application és route-netlink
  lifecycle start/stop/restart sikeres
- Macen igazolt szerződéstesztek: `48 passed, 6 skipped`; a két Linux-natív
  lifecycle-teszt platformőre az átvételkor javítva
- teljes kanonikus Python-regresszió: integritási manifest regenerálása után
  hibamentes
- biztonsági eredmény: nincs ablakcím, parancssor, dokumentumtartalom,
  DNS-, forgalom- vagy csomagfigyelés
- döntés: `accepted`
- következő megnyitható kapu: L2-B power/sleep/thermal és
  device/service/local-AI monitorcsomag

## 2026-08-08 — L2-B power/sleep/thermal + device/service/local-AI monitorok

- Linux-ág és commit: `codex/linux-power-device-service-ai-monitors`, `892c1aa`
- kanonikus integráció: `e96f087`
- sprint/kapu: L2-B — PLATFORM 1.x-L read-only állapotmonitorok
- Linuxon igazolt natív tesztek: öt monitor közös start/stop lifecycle
  `[True, True, True, True, True]` → `[False, False, False, False, False]`;
  célregresszió `56 passed, 4 skipped`
- Macen igazolt szerződéstesztek: `57 passed, 9 skipped`; két inotify-teszt
  explicit Linux-platformőrt kapott
- teljes kanonikus Python-regresszió: `687 passed, 9 skipped`
- integritási eredmény: 239 kezelt fájl, a release-manifest egyezik a
  kanonikus forrásokkal
- biztonsági eredmény: nincs energia-, szolgáltatás-, eszköz- vagy AI-runtime
  vezérlés; nincs credential-, prompt-, inference-, DNS- vagy forgalomfigyelés
- döntés: `accepted`
- következő kapu: L3 csak új feladat és külön Mac-Codi átvételi feltételek
  után nyitható

## 2026-08-08 — L3 principal és session safety

- Linux-ág: `codex/linux-principal-session-safety`
- Linux implementációs commitok: `89e14d9`, `630ed2a`
- CI/manifest javítás: `13dbcd6`
- Mac-Codi szerződésparitási javítás és kanonikus integráció: `323218d`
- sprint/kapu: L3 — SECURITY 4.x-L principal és session safety
- Linuxon igazolt natív állapot: local principal, `active / unlocked / x11 / seat0`, valamint monitor start/stop/restart
- Macen igazolt céltesztek: `67 passed, 5 skipped`; az összevont L3/Core célregresszió korábban `84 passed, 5 skipped`
- teljes összevont Python-regresszió: `708 passed, 9 skipped`
- macOS Developer Alpha build, package verify és candidate preflight: sikeres
- integritási eredmény: 248 kezelt fájl, a release-manifest egyezik a kanonikus forrásokkal
- Mac-Codi review-javítás: a Linux események a közös `session.*` névteret használják; nincs külön Linux Security-eseményszerződés
- biztonsági eredmény: read-only OS/logind/polkit/PAM capability evidence; nincs jelszó-, credential- vagy biometrikus adatkezelés, hitelesítés-végrehajtás vagy tulajdonosi jogosultságállítás
- személyes elfogadás: nem történt; az L3 technikai kapu elfogadása nem helyettesíti a későbbi Linux Alpha személyes próbáját
- döntés: `accepted` és `integrated`
- következő megnyitható kapu: L4-A — alapvető, látható Linux-kezelés a közös Operation Contract és approval láncon

## 2026-08-09 — L4-A alapvető látható Linux-kezelés

- Linux-ág és commit: `codex/linux-basic-visible-actions`, `844fc0d5`
- kanonikus integráció: `d2c7a8fa`
- sprint/kapu: L4-A — fájlkezelő, dokumentum és alkalmazás megnyitása
- Linuxon igazolt natív próba: projektmappa megnyitása, README megnyitása és
  Discovery által `/usr/bin/featherpad` értékre feloldott alkalmazás indítása;
  mindhárom `consumable → success`
- Macen igazolt összevont W4/L4-A hordozható kapu: `59 passed, 6 skipped`
- biztonsági eredmény: nincs shell, szabad argumentum, credential,
  fájltartalom-napló vagy Linux-specifikus jóváhagyási út
- személyes Alpha-elfogadás: még nem történt; az élő natív próba technikai
  bizonyíték, nem a teljes Linux Alpha személyes elfogadása
- döntés: `accepted` és `integrated`
- következő megnyitható kapu: L4-B — ablak/vágólap/értesítés

## 2026-08-14 — L4-B és L5 biztonságos fájlműveleti paritás

- Linux-ágak: `codex/linux-window-clipboard-notifications` és
  `codex/linux-safe-file-operations`
- elfogadott L5-R5 implementáció: `62e573f`
- Linux Git-lezárás: `8a70aa7`
- kanonikus integrációs tartalom: `ada5650`
- sprint/kapu: L4-B ablak/vágólap/értesítés, majd L5.1–L5.5 biztonságos
  reguláris fájlműveletek és L5-R1–R5 race/recovery hardening
- Linux natív, összevont teljes regresszió: `792 passed, 11 skipped`
- Windows natív paritási célkapu: `34 passed`
- GitHub Operational Baseline és Cross-platform Paths: sikeres
- macOS Developer Alpha build/verify/candidate preflight: sikeres
- integritási eredmény: 267 kezelt fájl, a release-manifest egyezik
- biztonsági eredmény: no-clobber, home-határ, descriptor/inode kötés,
  bounded read, exact durable recovery, freedesktop Trash evidence; nincs
  shell, sudo, credential vagy végleges törlés
- személyes elfogadás: nem történt; UT-018 halasztott
- döntés: `accepted` és `integrated`
- következő megnyitható kapu: egyetlen L6.1–L6.5 ötös csomag

## 2026-08-14 — L6 helyi AI-, hang- és credential-readiness

- Linux-ág: `codex/linux-ai-voice-capability-foundation`
- Linux implementációs és handoff commitok: `c766d3c`, `7924370`
- Mac-Codi hardening commit: `3b5b3c8`
- integritási manifesttel lezárt integrációs tartalom: `fdc345e`
- sprint/kapu: L6.1–L6.5 — promptmentes helyi AI- és kommunikációs
  capability foundation
- Macen igazolt hordozható célkapu: `68 passed, 7 skipped`
- Linuxon igazolt L6 + adapter célkapu: `48 passed`; minden Linux-célteszt:
  `90 passed`
- Linuxon igazolt teljes regresszió a friss manifesttel: `804 passed,
  11 skipped`
- macOS Developer Alpha build, package verify és candidate preflight: sikeres
- integritási eredmény: 269 kezelt fájl, a release-manifest egyezik
- Mac-Codi review-javítások: descriptoros, futás közben is határolt
  metaadat-olvasás; 2000 bejegyzéses scan limit; mélyen immutable snapshot;
  szigorú URL-parszolt loopback endpoint; lusta Linux-only discovery
- biztonsági eredmény: nincs prompt, inference, modell-letöltés,
  hangfelvétel, tartós hangminta, credential-olvasás vagy -migráció; minden
  jövőbeli végrehajtási út letiltott
- személyes elfogadás: nem történt; a hangminőség és folyamatos kommunikáció
  az `UT-014` rekordban marad halasztva
- döntés: `accepted`; kanonikus `main`-integráció a GitHub-kapuk után
- következő megnyitható kapu: pontosan egy L7.1–L7.5 Dashboard Gateway csomag

## 2026-08-14 — L7 közös Dashboard/Gateway paritás

- Linux-ág: `codex/linux-dashboard-gateway-parity`
- Linux implementációs és handoff commitok: `9b5d7d5`, `8f7e9e8`
- Mac-Codi lokalizációs hardening: `928217f`
- integritási manifesttel lezárt integrációs tartalom: `5456df2`
- sprint/kapu: L7.1–L7.5 — közös, tokenvédett Linux Dashboard Gateway
- Macen igazolt hordozható célkapu: `52 passed, 1 skipped`
- Linuxon igazolt közös Gateway-célkapu: `53 passed`; minden Linux-célteszt:
  `90 passed`
- Linuxon igazolt teljes regresszió a friss manifesttel: `816 passed,
  11 skipped`
- GitHub Operational Baseline minden munkája és Cross-platform Paths:
  sikeres
- macOS Developer Alpha build, package verify és candidate preflight: sikeres
- integritási eredmény: 269 kezelt fájl, a release-manifest egyezik
- Mac-Codi review-javítás: az öt új L7-domain a közös magyar/angol
  lokalizációs katalógust használja; az angol Dashboardon nem marad magyarul
  beégetett munkamenet-, integritás-, képességérettség-, helyi AI- vagy
  beszédfelirat
- biztonsági eredmény: fix IPv4 loopback, process-scoped token, exact origin,
  payloadmentes snapshot; a Linux action review őszintén `unavailable` és
  `not_executable`, `execution_started=false`
- személyes elfogadás: nem történt; a grafikus Linux Dashboard indítás,
  leállítás és használhatóság a `UT-020` rekordban marad halasztva
- döntés: `accepted`; kanonikus `main`-integráció a sikeres kapuk alapján
- következő megnyitható kapu: pontosan egy L8.1–L8.5 Distribution csomag

## 2026-08-14 — L8 Linux Developer Alpha Distribution

- Linux-ág: `codex/linux-developer-alpha-distribution`
- Linux implementációs és handoff HEAD: `ff2cd8f`
- kanonikus integrációs tartalom: `72675e0`, Mac-Codi hordozhatósági javítással
- sprint/kapu: L8.1–L8.5 — reprodukálható source-staging, XDG launcher,
  user-scope install/verify/update/rollback/uninstall
- Linuxon igazolt célkapu: `39 passed`; minden Linux-célteszt: `101 passed`;
  teljes regresszió: `829 passed, 11 skipped`
- Macen igazolt hordozható célkapu: `25 passed`; `py_compile` és
  `git diff --check` sikeres
- Mac-Codi javítás: az explicit teszt-prefix a platform tényleges, feloldott
  ideiglenes könyvtárához kötődik, ezért macOS-en a `/private/tmp` alias sem
  okoz hamis teszthibát; a termék user-scope határa nem változott
- biztonsági eredmény: pontos csomagtagság és SHA-256 katalógus, symlink-,
  secret-, felhasználóiadat-, rendszerprefix-, sudo- és credential-tiltás;
  uninstall megőrzi az XDG felhasználói állapotot
- valós korlát: `packaging_mode=source-staging`, `runtime_ready=false`,
  `runtime_reason=external_runtime_prerequisites_required`; ez még nem
  önmagában futó Linux alkalmazáscsomag
- személyes elfogadás: nem történt; `UT-020` továbbra is halasztott
- döntés: `accepted` technikai csomagalapként; L9 csak futáskész jelölt és
  Gábor személyes tesztje mellett nyitható meg
