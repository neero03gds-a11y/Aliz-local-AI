# Linux_Codi — teljes felzárkóztatási sprintlétra

## Közös cél

A Linux-rendszer ugyanazokat a platformsemleges Core-, Security-, Policy-,
Interaction- és Operation Contract szerződéseket használja, mint a macOS.
A cél nem a macOS API-k másolása, hanem azonos felhasználói eredmény Linux-
natív, ellenőrzött megvalósítással.

## Capability-állapotok

- `discovered`: natív tény read-only módon felismerhető;
- `implemented`: a Linux komponens és célteszt elkészült;
- `integrated`: a közös Core-láncba bekötve és Mac_Codi által átvéve;
- `personal-accepted`: Gábor élő Linux-próbával elfogadta.

Egy sprint nem nevezhető késznek pusztán attól, hogy Macen mockkal tesztelhető.

## L0 — ENVIRONMENT: fejlesztői környezet

- Hajtsa végre az `ENVIRONMENT_BOOTSTRAP.md` E0.1–E0.5 lépéseit.
- Hozzon létre `codex/linux-platform-foundation` ágat.
- Ne módosítson termékkódot.

**Kapu:** környezet-handoff és Mac_Codi jóváhagyás.

## L1 — PLATFORM 1.x-L: Adapter és Discovery Foundation

- `LinuxAdapter`, `LinuxDiscovery`, közös `EventBus` és idempotens lifecycle.
- OS, session, fájlrendszer, hálózat, alkalmazások és fejlesztői eszközök
  read-only snapshotja.
- Nincs `subprocess(..., shell=True)`, általános shell vagy személyes hardcode.
- A Core nem importálhat Linux-modult.

**Teszt:** adapter lifecycle, discovery schema, rollback, platformsemleges
event forwarding.

## L2 — PLATFORM 1.x-L: natív read-only monitorok

Első kétlépéses csomag:

1. process/application lifecycle;
2. network path/interface változás.

Második kétlépéses csomag csak L2-A átvétel után:

3. power/sleep/thermal state;
4. device/service/local-AI state.

Natív forrás előnyben; bounded polling csak dokumentált indokkal és leállítható
workerrel. Nincs tartalom-, csomag-, DNS- vagy folyamatmemória-figyelés.

**Kapu:** két komponensenként külön review.

## L3 — SECURITY 4.x-L: principal és session safety

- A helyi Linux principal hiteles, OS-ből származó azonosítása.
- lock/unlock és active/inactive session állapot read-only felderítése.
- grafikus session protokoll normalizálása: `x11`, `wayland`, `unknown`.
- friss hitelesítési lehetőségek felmérése PAM/jelszó kezelés nélkül.
- jelszó, biometrikus adat vagy credential nem kerül az ALL-is-One-ba.

**Kapu:** Security review macOS/Windows szerződésparitással.

## L4 — SKILLS / INTEGRATIONS: alapvető Linux-kezelés

Első csomag:

1. mappa megmutatása az aktív fájlkezelőben;
2. dokumentum megnyitása alapértelmezett alkalmazással;
3. Discovery-igazolt alkalmazás indítása.

Második csomag:

4. ablak orientáció és alacsony kockázatú ablakműveletek, ha a desktop
   protokoll biztonságosan támogatja;
5. vágólap és értesítés capability, tartalomnaplózás nélkül.

Minden látható művelet:

```text
intent → operation contract → review → approval → consume → execute → outcome
```

Linux_Codi nem hozhat létre külön Linux-döntési láncot.

## L5 — SKILLS: biztonságos fájlműveleti paritás

- fájl/mappa létrehozás csak hiányzó célra;
- másolás és mozgatás pontos forrás/cél szerződéssel;
- szövegszerkesztés eredeti hash és recovery evidence mellett;
- alapértelmezett törlés a desktop kukájába;
- visszaállítás csak ALL-is-One disposal evidence alapján;
- végleges törlés nincs az első Linux Alphában.

**Kapu:** élő, ideiglenes tesztkönyvtáras személyes próba.

## L6 — AI / VOICE / CREDENTIALS: helyi kommunikációs adottságok

- helyi Ollama vagy más támogatott runtime read-only discovery;
- telepített beszédhangok, mikrofon és speech capability felderítése;
- egyszeri diktálás és TTS ugyanazon Interaction-szerződéssel;
- providerkulcs csak támogatott OS credential store-ban;
- tartós hangminta és speaker identity ebben a szakaszban nincs.

## L7 — DASHBOARD GATEWAY: közös felület Linuxon

- Ugyanaz a közös Dashboard build és Gateway contract; nincs Linux-fork.
- Valós Core snapshot, capability maturity, provider, session, task, review és
  outcome adatok.
- Platformos natív héj lehet külön, döntési logika nem.
- A közös Dashboard kizárólag desktop felület; a kisebb desktop ablakméreteket
  ugyanaz a szerződés kezeli. A későbbi mobil kliens külön, távoli vezérlési
  végpont, nem a Dashboard összenyomott változata.

**Kapu:** minden PREVIEW adat egyértelműen jelölt vagy valódi backenddel
helyettesített; hamis monitoradat nem maradhat Alpha-útvonalon.

## L8 — DISTRIBUTION-L: Linux Developer Alpha

- reprodukálható build;
- natív vagy desktop-szabványos indítóikon;
- resident lifecycle és rendezett leállítás;
- install, verify, update és uninstall;
- felhasználói adat és titok nem része a csomagnak;
- eltávolítás nem töröl felhasználói adatot külön jóváhagyás nélkül.

## L9 — PERSONAL ALPHA ACCEPTANCE

Kötelező teljes útvonal:

```text
ikonos indítás
→ Core ready
→ Dashboard/widget
→ folyamatos beszélgetési kontextus
→ egy read-only állapotkérés
→ egy low-risk Linux-művelet
→ egy jóváhagyott medium-risk művelet
→ érthető outcome
→ rendezett leállítás
→ újraindítás
```

Legalább egy hosszabb, képernyőkikapcsoláson átmenő stabilitási próba kell.

## L10 — CROSS-PLATFORM PARITY ÉS HÁLÓZATI ELŐKÉSZÍTÉS

- ugyanazon szerződéstesztek macOS, Windows és Linux alatt;
- capability maturity külön platformonként, valós bizonyítékkal;
- platformeltérések dokumentálása, nem elrejtése;
- csak ezután kapcsolódhat a Linux Alpha a hitelesített többpéldányos
  kommunikáció és decentralizált frissítési rendszer későbbi munkájához.

## Jelenleg megnyitható munka

**Aktuális állapot:** az L4-B hardening tiszta `45570d1` checkpointja megőrizve.
Az L5.1–L5.5 automatizált implementáció külön
`codex/linux-safe-file-operations` ágon elkészült:

1. home-határos, no-clobber üres fájl-, UTF-8 szövegfájl- és mappalétrehozás;
2. descriptor- és SHA-256 manifesthez kötött reguláris fájlmásolás;
3. azonos mounton, atomikus `RENAME_NOREPLACE` reguláris fájlmozgatás;
4. eredeti hashhez és egyszer használható payloadhoz kötött atomikus UTF-8
   csere, exkluzív recovery copy mellett;
5. reguláris fájl freedesktop Trash/restore kizárólag akció- és
   tartalomkötött ALL-is-One disposal evidence alapján.

Symlink, special file, home-escape, időközi forrásváltozás, célütközés és
cross-mount move/trash fail closed. A könyvtárfa copy/move/trash/restore az
L5-R-ben szándékosan unsupported, amíg descriptor-alapú rekurzív paritása külön
nem bizonyítható. Végleges törlés nincs.

**Megállási pont:** L5 Mac-Codi technikai review és külön, függőben lévő
személyes teszt előtt nem integrálható; L6 nem kezdhető el.

**L5-R2 állapot:** a private-state könyvtárlánc `mkdirat/openat` +
`O_NOFOLLOW` alapú; minden descriptor-read futás közben is bounded; Trash,
replace és restore a rename utáni exact inode/content azonosságot is ellenőrzi,
determinista race rollback tesztekkel. Mac-Codi végső review előtt L6 zárva.

**L5-R3 állapot:** copy target-swap esetén csak a nyitva tartott, saját
descriptor/inode példány tekinthető takaríthatónak; idegen target érintetlen.
Move target-swap rollbackje az eredeti source FD/inode exact visszalinkelése,
idegen target mozgatása vagy törlése nélkül. L6 továbbra is zárva.

**L5-R4 állapot:** minden hibakezelő és rollback `os.unlink(name, dir_fd=...)`
ág megszűnt. Linuxon nincs inode-feltételes `unlinkat`, ezért ellenőrzés utáni
név szerinti takarítás nem tekinthető biztonságosnak. Copy/write/replace race
esetén az idegen inode érintetlen; az action-owned maradvány biztonságos
orphan/recovery állapotban megmaradhat kézi review-ra. A disposal evidence
descriptoron frissül `prepared → active → consumed`, hibánál `failed`; a
`.trashinfo` és a lezárt evidence replay-bizonyítékként megmarad. L6 zárva.

**L5-R5 állapot:** edit előtt, még az első `RENAME_EXCHANGE` előtt létrejön és
exact inode-ként visszaellenőrződik egy action-ID SHA-256 hashéhez kötött hardlink
a 0700-as privát recovery rootban. Így a target, temp vagy review-zott recovery
név versenyszerű eltávolítása után is marad ALL-is-One által ismert tartós név az
eredeti inode-hoz a descriptor bezárása előtt. Hibánál a target/reviewed/emergency
hely payloadmentes markerrel azonosítható; idegen név továbbra sem törölhető vagy
mozgatható. Az emergency hardlink sikeres edit után is megmarad redundáns recovery
evidence-ként, mert név szerinti automatikus törlés az R4 határ szerint tilos.
Az L5 technikailag elfogadva és a kanonikus `main` része; UT-018 továbbra is
halasztott.

## L6.1–L6.5 implementációs checkpoint

Az ötös csomag a `codex/linux-ai-voice-capability-foundation` ágon, a hiteles
`05fbb531e3835821593c8049f3ff65f7c71ef387` kanonikus alapból elkészült:

1. **L6.1:** Ollama és llama.cpp executable + rögzített loopback endpoint
   readiness, prompt/inference/download nélkül.
2. **L6.2:** legfeljebb 2000 fájlrendszer-bejegyzést vizsgáló, fájlonként
   descriptoron legfeljebb 16 KiB-ot olvasó eSpeak/eSpeak-NG, valamint
   legfeljebb 200 elemes opcionális helyi neurális TTS-katalógus
   stabil `voice_id`, név, locale és engine azonosítóval; mintaszöveg nélkül.
3. **L6.3:** ALSA capture-eszköz, hozzáférési állapot és ismert helyi recognizer
   executable readiness; eszközmegnyitás, permission prompt és hangolvasás nélkül.
4. **L6.4:** immutable, platformfüggetlen local-AI/speech snapshotok; a későbbi
   egyszeri diktálás `voice_capture_port`, a TTS az
   `approved_speech_output_operation` útvonalhoz kötött, végrehajtás nélkül.
   Secret Service csak readiness tény, credential-olvasás vagy migráció nincs.
5. **L6.5:** a Mac-Codi hardening után 68 hordozható capability/voice teszt,
   90 teljes Linux-célteszt és a friss integritási manifesttel futó natív
   teljes regresszió `804 passed, 11 skipped`; L6 hiba nincs.

Élő Lubuntu-próba: Ollama/llama.cpp unavailable; 198 bounded TTS-metaadat; egy
hozzáférhető capture device, recognizer nélkül `discovered_only`; credential
store unavailable. Prompt, inference, letöltés, hangfelvétel és credential-read
nem történt.

**Mac-Codi technikai döntés:** elfogadva a `3b5b3c8` hardeninggel és az
`fdc345e` integritási tartalommal. A személyes hangteszt nem történt; a
minőségi és folyamatossági acceptance az `UT-014` kanonikus rekordban marad.
L7 a GitHub-kapuk és a kanonikus L6 `main`-integráció előtt zárva.

## Következő egyetlen csomag — L7.1–L7.5

Csak a kanonikus L6-integráció után nyitható:

1. **L7.1:** a közös Dashboard/Gateway szerződés Linux-paritási auditja;
   Linux-fork és platformspecifikus döntési logika nélkül;
2. **L7.2:** tokenvédett, fix loopback Alpha Gateway lifecycle Linuxon,
   rendezett indítás/leállítás és idegen origin fail-closed kezelése;
3. **L7.3:** valós Core-, capability maturity-, local-AI-, speech-, session-
   és integritási snapshotok bekötése, érzékeny payload nélkül;
4. **L7.4:** provider-, task-, review- és outcome útvonalak közös szerződésen;
   nem támogatott Linux-művelet nem kaphat hamis sikert vagy PREVIEW-adatot;
5. **L7.5:** automatizált token-, lifecycle-, schema-, provenance-,
   platformguard- és hamisadat-mentességi regresszió, desktop ablakméretekkel.

**Kötelező megállás:** L7.1–L7.5 után külön Mac-Codi review, Git és kanonikus
egyesítés. L8 nem indulhat automatikusan. Személyes Dashboard- vagy hangteszt
ebben a csomagban nincs; minden ilyen igény a `Docs/USER_TESTS.md` fájlban
marad halasztva.

## L7.1–L7.5 implementációs checkpoint

Az ötös csomag a `codex/linux-dashboard-gateway-parity` ágon, a hiteles
`9e2d59f24fde047d28d065a1b2c4e4df2b168bef` kanonikus alapból elkészült.
Implementációs commit: `9b5d7d5177503c1e75864300c6c29d287dcf3019`.

1. **L7.1:** a közös `DashboardGateway`, `LocalWebUIAdapter` és Alpha runtime
   szerződések auditja; Linux Dashboard-fork és Linux-specifikus Core/Policy
   döntési lánc nem készült.
2. **L7.2:** fix IPv4 loopback listener, process-scoped token, pontosan
   validált `http://127.0.0.1:<port>` Dashboard-origin, idempotens start/stop és
   startup-hiba rollback. Hibás/hiányzó token és idegen origin fail closed.
3. **L7.3:** külön, payloadmentes local-AI, speech, session, integrity és közös
   capability-readiness domainek valós startup-discovery/Core evidence-ből.
   Executable path, endpoint, mikrofon-ID, hangnév, credential és tartalom nem
   kerül a Dashboard snapshotba; evidence hiányában az origin `unknown`.
4. **L7.4:** a meglévő provider-, task-, intent-, review- és outcome útvonalak
   közös Interaction/Core szerződésen maradtak. A Linux Dashboard action review
   még nincs integrálva, ezért katalógusa `unavailable`, propose/approve
   eredménye `not_executable`; végrehajtás vagy hamis siker nem indul.
5. **L7.5:** token/origin/lifecycle/schema/provenance/no-fake-data tesztek,
   1280×800, 1440×900 és 1920×1080 desktop viewport-szerződéssel. Mobil/tablet
   Dashboard útvonal nem készült.

Natív Lubuntu-próba: a valós Linux discovery snapshottal a Gateway kizárólag
`127.0.0.1`-en indult; start/stop idempotens; helyes token+origin `200`, hibás
token és idegen origin `403`; a Linux readiness, local-AI és speech provenance
LIVE volt. SSH headless sessionben a teljes Engine alkalmazásmonitora DISPLAY
hiányában szabályosan rollbackelt; csomagtelepítés, GUI, credential vagy hang
nem indult.

**Megállási pont:** az L7 implementáció Mac-Codi technikai review-ja és
kanonikus integrációja előtt L8 zárva. Személyes Dashboard/hang acceptance nem
történt; új USER_TESTS igazságforrás nem készült.

## Mac-Codi L7 technikai döntés

Az L7 technikailag elfogadva a `928217f` lokalizációs hardeninggel és a
`5456df2` integritási tartalommal. Natív Linuxon a közös Gateway-célkapu
`53 passed`, minden Linux-célteszt `90 passed`, a teljes regresszió pedig
`816 passed, 11 skipped`. A GitHub Operational Baseline és Cross-platform
Paths minden munkája sikeres. Személyes Dashboard-elfogadás nem történt.

## Következő egyetlen csomag — L8.1–L8.5

Csak a kanonikus L7-integráció után nyitható:

1. **L8.1:** a közös Distribution- és Alpha-csomagszerződések Linux-paritási
   auditja; Linux-forkolt Core, Policy vagy Dashboard nélkül;
2. **L8.2:** reprodukálható, verziózott Linux Developer Alpha staging-csomag
   kanonikus forrásból, felhasználói adat, secret és gépspecifikus állapot
   nélkül;
3. **L8.3:** XDG-kompatibilis desktop launcher, ikon és felügyelt
   Core–Dashboard lifecycle előállítása; élő felhasználói telepítés nélkül;
4. **L8.4:** user-scope install, verify, update/rollback és uninstall
   szerződés, amely a felhasználói adatot alapértelmezetten megőrzi, és nem
   igényel sudo-, credential- vagy jelszókezelést;
5. **L8.5:** automatizált reproducibility-, package-, path-, integrity-,
   lifecycle-, no-secret/no-user-data és uninstall-preserves-data kapuk,
   natív Lubuntu ideiglenes prefix-próbával.

**Kötelező megállás:** L8.1–L8.5 után külön Mac-Codi review, Git és kanonikus
egyesítés. L9 nem indulhat automatikusan. Ikonos indítás, látható Dashboard,
leállítás és újraindítás személyes elfogadása kizárólag a kanonikus `UT-020`
rekordban történhet később.

## L8.1–L8.5 implementációs checkpoint

Az ötös csomag a `codex/linux-developer-alpha-distribution` ágon, a hiteles
`dede6eaf6e6bf36119e7f9882a2fde5e7711bd74` kanonikus alapból elkészült.

1. **L8.1:** a közös Alpha runtime-, readiness-, supervisor- és Dashboard-
   szerződés maradt az egyetlen futási út. Linux Core-, Policy- vagy Dashboard-
   fork nem készült.
2. **L8.2:** determinisztikus, verziózott Linux Developer Alpha source-staging
   csomag készül kizárólag Gitben követett kanonikus forrásból. A build kizárja
   a repó-, venv-, cache-, felhasználói állapot-, secret- és logfájlokat; pontos
   fájllistát és SHA-256 ellenőrzőlistát ad.
3. **L8.3:** XDG desktop-entry, közös Dashboard ikon, fix parancskészletű
   launcher és a közös `AlphaProcessSupervisor`-ra kötött Linux resident
   lifecycle készült. A csomag létrehozása és próbája nem indított GUI-t.
4. **L8.4:** user-scope install/verify/update/rollback/uninstall szerződés
   készült; kezelt fájlokat és release-eket receipt köt, idegen vagy módosított
   telepítést fail closed kezel, az XDG state-et eltávolításkor megőrzi.
5. **L8.5:** reproducibility-, package-, path-, integrity-, lifecycle-,
   no-secret/no-user-data és adatmegőrzési kapuk, natív Lubuntu ideiglenes
   prefix-próbával.

Natív eredmény: két külön build azonos `CHECKSUMS.sha256` fájlt adott
(`14699ba23ed46d53c39cf6488c3d8e3af09aa6d0160dea6830bfaacfb644da71`).
A `/tmp` alatti install és verify sikeres, az uninstall eltávolította a kezelt
termékfát és megőrizte a külön XDG state tesztfájlt. Élő `~/.local` telepítés,
GUI-indítás, sudo, credential és személyes acceptance nem történt.

A csomag szándékosan és őszintén `packaging_mode: source-staging`, valamint
`runtime_ready: false` állapotot jelent. A kanonikus közös Dashboard production
build és annak Node runtime-elemei nincsenek a forrásalapban, ezért a verifier
nem állít futáskész sikert. Ez az L8 ismert korlátja és Mac-Codi integrációs
döntési pontja, nem Linux-specifikus kerülőút.

Automatizált eredmény: L8-célkapu `39 passed`, minden `test_linux*.py`
`101 passed`, teljes natív regresszió `829 passed, 11 skipped`; `git diff
--check` sikeres. Az integrity manifest nem változott és nem regenerálódott.

**Megállási pont:** az L8 technikai review-ja és kanonikus integrációja
Mac-Codi feladata. `UT-020` továbbra is halasztott; L9 nem indult el.

## Mac-Codi L8 technikai döntés

Az L8 technikai csomagalapként elfogadva. A Macen futtatott hordozható
ellenőrzés `25 passed`; `py_compile` és `git diff --check` sikeres. Az explicit
teszt-prefix útvonalkezelése a platform tényleges, feloldott ideiglenes
könyvtárához lett kötve, így a macOS `/private/tmp` aliasa nem okoz hamis
teszthibát. A Linux user-scope termékhatár nem változott.

Az elfogadás nem jelenti, hogy a Linux Alpha futáskész: a csomag továbbra is
`source-staging`, `runtime_ready=false`, mert hiányzik belőle a közös Dashboard
production build és az ellenőrzött futtatási előfeltétel. `UT-020` és L9
változatlanul zárva marad; új Linux sprint nem indult el.
