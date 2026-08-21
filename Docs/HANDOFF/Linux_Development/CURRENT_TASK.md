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
- Desktop-, tablet- és mobilméret csak a közös Dashboard képessége szerint.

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

**L4-B — ablak, vágólap és értesítés capability**:

1. ablakorientáció és csak szerződéssel igazolható alacsony kockázatú
   ablakműveletek;
2. vágólap capability és explicit, payloadminimalizált műveletek;
3. értesítési readiness és jóváhagyott kézbesítés.

Az L0–L4-A kapuk elfogadva és kanonikusan integrálva; az L4-A merge commitja
`d2c7a8fa`. Az L4-B külön `codex/linux-window-clipboard-notifications` ágon,
friss `main` alapból indulhat. Minden műveletnek a közös `intent → operation
contract → review → approval → consume → execute → outcome` láncot kell
használnia. Nem készülhet általános shell, Linux-specifikus döntési lánc,
automatikus jóváhagyás vagy tartalomnaplózás.

**Aktuális állapot:** az L4-A technikailag és élő Lubuntu-próbával elfogadva,
a közös `main` része. Az L4-B megnyitható. Az L5 csak az L4-B Mac-Codi
átvétele után indulhat.

## Éjszakai, távolról felügyelt 2 × 5 lépcsős csomag

**Munkarend:** minden eredmény a Linux gépen, külön helyi ágon marad.
Éjszaka nincs push, `main`-merge, baseline- vagy integrity-manifest generálás.
Az OS- vagy környezeti engedélykérést Gábor mobilról hagyhatja jóvá; válasz
hiányában a kérdéses lépés megáll, az engedély nem kerülhető meg. A már létező
helyi L4-B commitot először fel kell mérni; tilos észrevétlenül újraírni vagy
elveszíteni.

### A csomag — L4-B Window, Clipboard & Notification hardening

1. **L4-B.1 — Tiszta indulási kapu:** a Linux L4-B worktree, branch, base és
   helyi commit azonosítása; diff- és tiltottfájl-audit. Ha eltérés van a
   handoff és a gép között, dokumentálva meg kell állni.
2. **L4-B.2 — Ablakcél-szerződés:** X11/Wayland/unknown capability és friss,
   tartalommentes exact window evidence; csak bizonyítható low-risk művelet,
   elavult vagy unsupported cél fail closed.
3. **L4-B.3 — Vágólaphatár:** típus- és változásmetaadat tartalom nélkül;
   explicit read/write csak rövid életű payloaddal, méretkorláttal és
   auditmentes tartalommal.
4. **L4-B.4 — Értesítés:** readiness és pontos, jóváhagyott helyi kézbesítés;
   nincs előzményolvasás, tartalomnapló vagy általános D-Bus/shell képesség.
5. **L4-B.5 — Első checkpoint:** contract-, platformguard-, stale-, replay-,
   permission- és regressziós tesztek; szükség esetén új helyi commit és teljes
   `REVIEW_REQUEST.md`, majd technikai Mac-Codi review. Push és merge nincs.

### B csomag — L5 Safe File Operations Parity

6. **L5.1 — Létrehozás:** üres fájl, UTF-8 szövegfájl és mappa csak hiányzó,
   exact célra, a konfigurált Linux home-határon belül.
7. **L5.2 — Másolás:** exact reguláris fájl vagy bounded mappafa SHA-256/
   manifest bizonyítékkal, no-clobber és symlink/special-file tiltással.
8. **L5.3 — Mozgatás:** exact forrás és hiányzó cél, időközi változás,
   mount-/symlink-határ és névütközés fail closed; másolás+törlés emuláció
   nincs külön szerződés nélkül.
9. **L5.4 — Visszaállítható UTF-8 szerkesztés:** eredeti hash, egyszer
   fogyasztható payload, exkluzív recovery evidence és atomikus csere;
   tartalom nem kerül auditba.
10. **L5.5 — Kuka/restore és második checkpoint:** alapértelmezett desktop
    Trash, visszaállítás kizárólag ALL-is-One disposal evidence alapján;
    végleges törlés nincs. Teljes pozitív/negatív/replay/path regresszió,
    helyi commit és handoff, majd megállás. Push, merge, személyes acceptance
    és L6 indítása nincs.
