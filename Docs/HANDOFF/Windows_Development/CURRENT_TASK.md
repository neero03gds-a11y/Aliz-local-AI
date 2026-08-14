# Windows_Codi aktuális feladata és sprintlétra

## Állapot — 2026-08-12, W4 technikailag átvéve

Az `INTERACTION 5.5-W — Windows Dashboard Contract Validation` elfogadva és
a közös `main` ágba integrálva. A Mac és GitHub kanonikus commitja az átvétel
után `e463ead`. Windows_Codi minden további munkát ennek friss `main`
állapotából indítson; a korábbi W1 ágat ne használja új fejlesztési alapként.

Az `INTERACTION 5.6-W — Windows Action Review személyes próba` elfogadva és a
közös `main` ágba integrálva. A három látható Windows-művelet a közös Core
`propose → approve → consume → execute → outcome` láncán halad, a Dashboard
Windows-végpontjai tokenvédettek. A következő Windows-fejlesztés csak a friss,
Macen átvett `main` állapotából indulhat.

Windows_Codi Linux-telepítő munkája továbbra is **külön munkasáv**. Ez a
munka **külön munkasáv**: Linux-fájl, Linux-telepítőcommit vagy Linux-baseline
nem keverhető a lent kijelölt Windows-sprintekkel.

A W4 implementáció, a Mac-portabilitási javítások és az integritási manifest
a közös `main` része (`8e84bef4` → `e479bd55`). A technikai kapu elfogadott.
Az élő, ékezetes fájlmozgatási és recovery-visszaolvasási próba továbbra is
külön személyes evidence; a következő fejlesztési sprint megnyitását nem
blokkolja, de a Windows Alpha végső elfogadását igen.

## Mac–Windows állapotösszevetés

| Terület | macOS | Windows | Következtetés |
| --- | --- | --- | --- |
| Közös Core, Security, Policy, AI, Context, Tasks és Cognition alap | működő közös forrás és Macen élő Alpha-huzalozás | ugyanaz a hordozható forrás, de a teljes Windows Alpha-futás még nincs átvéve | szerződésparitás van, natív átvétel nincs |
| Discovery és read-only monitorok | fájlrendszer, folyamat, hálózat, hardver, eszköz, szolgáltatás, AI-modellek, session | ugyanezekhez létező Windows adapterek és natív eseményfordítók | közel paritásos Platform-alap |
| Helyi principal és session safety | helyi principal, lock/unlock, friss hitelesítés felderítése | token-SID principal és lock/unlock átvéve | az alap paritásos; a friss Windows-hitelesítés nincs kész |
| Látható alapműveletek | Finder-megmutatás, dokumentumnyitás, Discovery-igazolt alkalmazásindítás | Explorer-megmutatás, dokumentumnyitás, Discovery-igazolt `.exe` indítás | szerződésparitás megvan; élő Windows személyes teszt kell |
| Fájlműveletek | létrehozás, másolás, mozgatás, szövegszerkesztés recoveryvel, kuka és visszaállítás | létrehozás, másolás, mozgatás és recovery-s szövegszerkesztés integrálva; Recycle Bin/restore hiányzik | a fő rés most a visszaállítható eltávolítás |
| Platformos extra képességek | Shortcuts, beszédkimenet, egyszeri átírás, hangengedély-felderítés, Keychain/provider setup | nincs Windows megfelelő | későbbi, külön Windows-sprintek |
| Dashboard/Widget Alpha | Mac Developer Alpha, resident/runtime stack, Dashboard Gateway és Action Review működik | közös Dashboard forrás elérhető, de Windows runtime-, widget- és gateway-átvétel nincs | Windows Alpha bootstrap szükséges |
| Telepítés | macOS Developer Alpha build/install/verify/uninstall út létezik | kanonikus Windows installer még nincs | csak a runtime-átvétel után épülhet |

### Ellenőrzött céltesztek

```text
macOS platform/skill/integration célcsomag: 61 passed
Windows hordozható célcsomag Macen:       33 passed, 4 skipped
```

A négy Windows skip natív Windows-környezetet igényel; nem tekinthető élő
Windows-átvételnek.

## Kötelező indulási kapu — Linux és Windows szétválasztása

A Linux-telepítő aktuális munkája fejeződjön be a saját ágán és saját
handoff-bejegyzéssel. Ezután Windows_Codi:

1. frissítse a Windows fejlesztési ágát a Macen átvett `main` állapotából;
2. igazolja, hogy a Windows-diffben nincs Linux-installer vagy Visual/Blender
   fájl;
3. rögzítse a futtatott Windows teszteket a `REVIEW_REQUEST.md` fájlban;
4. egyszerre legfeljebb az alábbi létra egy kétlépéses csomagját nyissa meg.

## Windows-paritási sprintlétra

### W1 — INTERACTION 5.5-W: Windows Dashboard Contract Validation

- A közös Dashboard/Widget build és Gateway szerződés futtatása Windowson.
- Core snapshot, providerállapot, feladatlista, session pause/resume és
  provenance megjelenítésének ellenőrzése.
- Nincs Windows-specifikus másolat a Dashboardból és nincs új döntési logika.
- Kimenet: tesztjegyzőkönyv, ismert platformeltérések és célzott javítások.

**Átvételi kapu:** Mac_Codi review. W2 csak ezután zárható le.

### W2 — INTERACTION 5.6-W: Windows Action Review személyes próba

- Explorer-megmutatás, dokumentumnyitás és Discovery-igazolt alkalmazásindítás
  végigvezetése a `propose → review → approve → consume → execute → outcome`
  láncon.
- A Dashboard csak a Core kimenetét jelenítheti meg.
- Látható natív művelet kizárólag Gábor személyes tesztkérésére történhet.

**Első egyesítési pont:** W1+W2 review, Mac-átvétel és közös `main` frissítés.

### W3 — SKILLS 7.5-W: Windows File Creation & Copying

- Fájl, szövegfájl és mappa létrehozásának Windows Skill/Integration párja.
- Egy szabályos fájl másolása hiányzó célra, forráshashhez kötött reviewval.
- Nincs felülírás, glob, shell vagy PowerShell.

### W4 — SKILLS 7.6-W: Windows Move & Recoverable Text Editing

- Fájl vagy mappa mozgatása kizárólag absent target szerződéssel.
- Szövegfájl cseréje egyszer használatos payloadból, eredeti hash és recovery
  evidence mellett.
- A Mac műveleti szerződését kell újrahasználni; csak a natív Integration
  platformos.

**Második egyesítési pont:** W3+W4 céltesztek, élő Windows próba, Mac review.

### W5 — SKILLS 7.7-W: Recycle Bin & Restore

- Alapértelmezett törlés helyett Windows Recycle Bin.
- Visszaállítás csak az ALL-is-One által rögzített disposal evidence alapján.
- Végleges törlés nincs ebben a sprintben.

### W6 — SECURITY 4.11-W: Principal, Session és Fresh Auth paritás

- A Windows SID principal és a session safety közös Security bootstrapjének
  élő validálása.
- Natív, biztonságos friss hitelesítési lehetőségek felderítése; jelszó, PIN,
  Windows Hello vagy biometrikus minta nem kerülhet az ALL-is-One-ba.
- High-risk evidence rövid életű és egyetlen konkrét művelethez fogyasztható.

**Harmadik egyesítési pont:** W5+W6 security review mindkét platformon.

### W7 — PLATFORM / VOICE-W: Windows kommunikációs adottságok

- Telepített hangok, mikrofon- és beszédfelismerési adottságok read-only
  felderítése.
- Először csak capability és permission state; tartós hangminta, folyamatos
  felvétel vagy speaker identity nincs.
- A későbbi diktálás és beszélgetés ugyanazt az Interaction/Intent szerződést
  használja, mint az írott kommunikáció.

### W8 — DISTRIBUTION-W: Windows Developer Alpha

- Natív indító, lifecycle, Dashboard/Widget megnyitás és rendezett leállítás.
- Build, install, verify és uninstall dokumentált, újraépíthető folyamata.
- Titok nem kerülhet a csomagba; providerkulcs csak az OS biztonságos
  credential store-jában lehet.

**Negyedik egyesítési pont:** W7+W8 személyes Alpha-átvétel.

### W9 — CROSS-PLATFORM ACCEPTANCE

- Ugyanazon közös szerződéstesztek futtatása macOS-en és Windowson.
- A Dashboard outcome-ok, kockázati szintek és auditjelentés összevetése.
- A platformkülönbségek dokumentálása, nem elrejtése.

### W10 — FINAL BASELINE GATE

- Csak a végleges, Macen átvett közös forrásból regenerálható baseline.
- Ezután kötelező macOS- és Windows-ellenőrzés.
- A párhuzamos Linux-telepítő csak külön Linux-átvétel után csatlakozhat ehhez
  a kapuhoz.

## Lezárt W5/W6 csomag történeti állapota

Windows_Codi a `W5 — SKILLS 7.7-W: Recycle Bin & Restore` munkát nyithatja
meg, kizárólag a friss közös `main` állapotából, külön
`codex/windows-recycle-bin-restore` fejlesztési ágon.

**Aktuális állapot:** W1–W4 elfogadva és a közös `main` ágba integrálva. A W4
élő személyes Windows-próbája még nyitott evidence. A W5.1–W5.5 helyi
implementációja a `codex/windows-recycle-bin-restore` ágon elkészült és
automatizált kapui sikeresek; Mac-Codi technikai review-ra és személyes
Windows-próbára vár. W6 csak külön folytatási üzenet után indulhat.

Kötelező W5 határok:

1. alapértelmezett eltávolítás kizárólag Windows Recycle Bin;
2. visszaállítás csak ALL-is-One disposal evidence alapján;
3. végleges törlés, tömeges törlés, shell és PowerShell nincs;
4. a közös műveleti szerződést kell használni, csak a natív Integration lehet
   Windows-specifikus;
5. W6 a W5 Mac-Codi átvétele előtt nem nyitható meg.

Nem engedélyezett általános PowerShell-, shell- vagy parancsvégrehajtás, új
Core-döntési logika, Visual/Blender-módosítás vagy baseline-generálás.
Windows_Codi nem pushol közvetlenül `main`-re.

## Éjszakai, távolról felügyelt 2 × 5 lépcsős csomag

**Munkarend:** minden eredmény a Windows gépen, külön helyi ágon marad.
Éjszaka nincs push, `main`-merge, baseline- vagy integrity-manifest generálás.
Az OS- vagy környezeti engedélykérést Gábor mobilról hagyhatja jóvá; válasz
hiányában a kérdéses lépés megáll, az engedély nem kerülhető meg. A magyar
ékezetes fájl- és tartalomteszt minden csomagban kötelező.

### A csomag — W5 Recycle Bin & Restore

1. **W5.1 — Tiszta indulási kapu:** a dedikált Windows adapter-worktree,
   branch, HEAD, encoding és tiltott fájlkör ellenőrzése; más munkafa vagy
   Visual-terület érintése tilos.
2. **W5.2 — Disposal contract:** pontos célhoz kötött,
   payloadmentes `windows.files.recycle` művelet és disposal-evidence schema;
   nincs végleges vagy tömeges törlés.
3. **W5.3 — Natív Recycle Bin Integration:** kizárólag exact, konfigurált
   user-home alatti cél, reparse-point és időközi változás fail closed;
   shell/PowerShell nincs.
4. **W5.4 — Evidence-alapú Restore:** csak az ALL-is-One által létrehozott,
   tulajdonoshoz és eredeti célhoz kötött, egyszer használható evidence;
   foglalt vagy Unicode-near-match cél elutasítva.
5. **W5.5 — Első checkpoint:** pozitív, negatív, replay-, audit-, UTF-8/NFC/NFD
   és path-policy tesztek; `git diff --check`; helyi commit és teljes
   `REVIEW_REQUEST.md`, majd technikai Mac-Codi review. Push és merge nincs.

### B csomag — W6 Principal, Session & Fresh Authentication

6. **W6.1 — Paritási audit:** a meglévő SID-principal és lock/session evidence
   összevetése a közös Security szerződéssel; személyes adat és felhasználónév
   nem kerül a közös snapshotba.
7. **W6.2 — Fresh-auth discovery:** Windows Hello/PIN/jelszó/biometria
   végrehajtása nélkül csak a natív, biztonságos friss megerősítési lehetőség
   és readiness felderítése.
8. **W6.3 — Rövid életű evidence:** konkrét principalhoz, sessionhöz,
   művelethez és lejárathoz kötött, egyszer fogyasztható proof; általános vagy
   teljes rendszerre szóló felhatalmazás tilos.
9. **W6.4 — Policy és outcome paritás:** unavailable, denied, stale,
   mismatched és consumed állapotok közös, payloadmentes Security/Interaction
   eredményei; credential soha nem kerül Core-ba, logba vagy fixture-be.
10. **W6.5 — Második checkpoint:** szerződés-, replay-, expiry-, session-,
    Unicode-, platformguard- és regressziós tesztek; helyi második commit,
    frissített handoff, majd megállás. Push, merge, személyes acceptance és W7
    indítása nincs.

**W6 helyi állapot:** a W6.1–W6.5 csomag a külön
`codex/windows-principal-session-fresh-auth` ágon elkészült. A Windows SID
principal továbbra is opaque és felhasználónév-mentes; a session lock/unlock
boundary replayelhető a későn csatlakozó Core-nak; a WebAuthn readiness probe
prompt- és credentialmentes. A rövid életű evidence a meglévő közös Core
challenge/operation/subject/replay szerződést használja. Valódi Windows Hello
megerősítés és személyes acceptance nem történt. W7 nem indult el.

**W6-R technikai korrekció:** a WebAuthn `ready` értéke kizárólag a Windows
platform-hitelesítő jelenléti/readiness ténye. Review-zott credentialmentes
consent bridge hiányában a discovery külön, géppel olvasható mezőkben
`status=discovered_only`, `execution_enabled=false` és
`can_request_confirmation=false` állapotot közöl; natív UI nem indul. Személyes
Windows Hello acceptance csak egy későbbi, külön review-zott bridge után vehető
fel. A W5/W6 csomag technikailag elfogadva és a kanonikus `main` része;
UT-019 továbbra is blokkolt.

## Jelenleg megnyitható ötös csomag — W7.1–W7.5

1. **W7.1 — Hanglista discovery:** a telepített Windows beszédhangok
   tartalommentes, read-only leltára stabil azonosítóval és nyelvi adattal.
2. **W7.2 — Bemeneti readiness:** mikrofon- és beszédfelismerési capability,
   permission és availability promptmentes felderítése; hangfelvétel nem indul.
3. **W7.3 — Közös snapshot:** a Windows tények a platformfüggetlen speech
   capability szerződésre fordulnak; nincs Windows-specifikus Core-döntés.
4. **W7.4 — Interaction-kapcsolat:** az egyszeri diktálás és TTS későbbi útja
   a meglévő Interaction/Intent szerződéshez kapcsolódik; tartós hangminta,
   folyamatos felvétel és speaker identity nincs.
5. **W7.5 — Checkpoint:** Windows céltesztek, Unicode/UTF-8, platformguard,
   regresszió és `git diff --check`; helyi commit, teljes handoff, majd megállás.

Személyes hangteszt nem történt. A későbbi tesztigényt ez a Windows ág csak a
`REVIEW_REQUEST.md` fájlban jelzi; a kanonikus `Docs/USER_TESTS.md` rekordját
Mac-Codi kezeli. W8 a W7 kanonikus integrációja előtt zárva.

## W7 helyi checkpoint — 2026-08-14

- Kiinduló kanonikus ref: `codex/canonical-main-20260814`;
- kiinduló commit: `05fbb531e3835821593c8049f3ff65f7c71ef387`;
- fejlesztési ág: `codex/windows-voice-capability-foundation`;
- W7.1–W7.4 elkészült: read-only hanglista, promptmentes bemeneti discovery,
  közös speech capability snapshot és végrehajtás nélküli Interaction/Intent
  útvonal-leírás;
- a valós Windows discovery két telepített hangot talált, köztük `hu_HU`
  nyelvű hangot; permission prompt, hangfelvétel és hangadat-olvasás nem indult;
- W7 célcsomag: `18 passed`; teljes kijelölt Windows/security regresszió:
  `95 passed`;
- személyes hangteszt és acceptance nem történt; W8 nem indult el.

A checkpoint helyi commitja Mac-Codi technikai review-jára vár. Kanonikus
integráció, main merge és integrity-manifest regenerálás nem történt.

## Mac-Codi W7 technikai döntés

A W7.1–W7.5 csomag technikailag elfogadva. A Windows forráscommit
`62e4936`; a Macen újrajátszott hordozható capability-, adapter- és
Operation Contract célkapu `43 passed, 4 skipped`. A négy skip natív Windows
lifecycle-próba, amelyet a Windows-futás külön igazolt. A csomag promptmentes
és read-only: hangfelvételt, permission UI-t, TTS-t vagy diktálást nem indít,
és nem ad végrehajtási jogot.

A személyes Windows hangteszt nem történt; az igény `UT-021` néven a
kanonikus felhasználói tesztnaplóban marad halasztva. W8 nincs megnyitva.

## Következő tervezett ötös csomag — W8.1–W8.5

Csak külön folytatási döntés és a W7 kanonikus integrációja után nyitható:

1. **W8.1 — Distribution-paritási audit:** a közös Alpha runtime, Gateway és
   csomagszerződés Windows-eltérései külön Dashboard-, Core- vagy Policy-fork
   nélkül;
2. **W8.2 — Reprodukálható Windows Alpha staging:** verziózott csomag
   kanonikus forrásból, felhasználói adat, secret és gépspecifikus állapot
   nélkül;
3. **W8.3 — Natív indító és lifecycle:** Start menü/asztali indító, egyetlen
   felügyelt Core–Dashboard példány, rendezett leállítás és startup rollback;
4. **W8.4 — User-scope install/update/rollback/uninstall:** credential- és
   PowerShell-automatizálás nélkül, konfiguráció- és adatmegőrző alapértékkel;
5. **W8.5 — Automatizált kapuk:** reproducibility, package, path, integrity,
   lifecycle, no-secret/no-user-data és uninstall-preserves-data, natív
   Windows ideiglenes telepítési gyökéren.

**Kötelező megállás:** W8 után külön Mac-Codi review és kanonikus egyesítés.
W9 és személyes telepítés nem indulhat automatikusan.
