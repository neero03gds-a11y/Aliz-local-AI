# Windows Development — átvételi napló

## 2026-07-25 — PLATFORM 1.6-A Windows Local Principal Adapter

**Átadott commit:** `0a22a49 feat(platform): add Windows local principal adapter`

**Mac_Codi döntése:** elfogadva.

A Windows token átlátszatlan SID-je a közös `LocalPlatformPrincipal` szerződésre fordul. A megvalósítás nem kezel nevet, jelszót vagy biometrikus adatot, és nem módosít Core-, Storage- vagy végrehajtási állapotot.

**Következő megnyitható lépés:** `PLATFORM 1.6-B — Windows Session Safety Signal` a `codex/windows-platform-1.6-b` ágon.

## 2026-07-25 — PLATFORM 1.6-B Windows Session Safety Signal

**Átadott forráscommit:** `1b570e3 feat(platform): add Windows session safety signal`

**Mac_Codi döntése:** elfogadva, a közös `main`-be integrálva.

A `WindowsSessionMonitor` a natív `WM_WTSSESSION_CHANGE` üzenetből kizárólag
a `session.locked` és `session.unlocked` platformsemleges eseményt fordítja.
Nem kérdez le és nem kezel felhasználói hitelesítőadatot, nem zárolja vagy
oldja fel a Windowst, és nem ír semmilyen tartós állapotot.

**Átvételi pontosítás:** a natív `start()` / `stop()` ellenőrzés csak Windows
rendszeren futhat. Az átvétel során ezt a tesztet feltételes Windows-tesztté
tettük; a platformfüggetlen eseménytérkép ellenőrzése Macen is sikeres volt.

**Következő nyitható Windows-lépés:** `PLATFORM 1.6-C — Windows Principal
Adapter Integration`, kizárólag friss `main` alapból és új review-kéréssel.
Ez még nem owner-binding: csak a meglévő, átlátszatlan Windows SID-principal
kerül a közös Platform Adapter szerződésre.

## 2026-07-25 — PLATFORM 1.6-C Windows Principal Adapter Integration

**Átadott forráscommit:** `6009311 feat(platform): expose Windows local principal through adapter`

**Mac_Codi döntése:** elfogadva, a közös `main`-be integrálva.

A `WindowsAdapter.read_local_principal()` a már meglévő
`WindowsLocalPrincipalProvider` strukturált `LocalPlatformPrincipal` értékét
adja tovább. Ez kizárólag Platform-fordítás: nem jeleníti meg a SID-et, nem
ír Storage-ba, nem készít owner-bindinget vagy `AuthenticationContext`-et, és
nem hoz Security- vagy Policy-döntést.

**Ellenőrzés:** a hordozható adapter-szerződés és az eseménytérkép célzottan
sikeres volt Macen; Windows_Codi helyi Windows tesztje a natív, read-only
principal-olvasást is igazolta. A baseline manifest változatlan.

**Következő Windows-feladat:** nincs automatikusan megnyitva. A későbbi
platformfüggetlen Security/Core bootstrap általánosítása külön tervezést és
feladatkijelölést igényel.

## 2026-08-03 — INTERACTION 5.5-W Windows Dashboard Contract Validation

**Átadott forráscommit:** `8e808da fix: validate dashboard runtime on Windows`

**Mac_Codi döntése:** elfogadva, a közös `main`-be integrálva.

A közös Alpha runtime felismeri a Windows és Unix virtuális környezetet, a
readiness audit macOS és Windows desktop hostot fogad el, a Dashboard build-
parancsai hordozhatók, a Local Web Gateway pedig elutasított Windows POST-nál
is elfogyasztja a korlátozott request body-t a szabályos HTTP-válasz előtt.
Nem készült külön Windows Dashboard és nem bővült a végrehajtási hatókör.

**Windows-bizonyíték:** 41 Python célteszt, sikeres readiness audit,
`npm ci --ignore-scripts`, Dashboard build és 2 renderelési teszt.

**Mac-átvételi kapu:** a közös Dashboard/Core/Alpha célcsomag és a
platformfüggetlen build Macen is ellenőrzendő az egységesítés előtt. A W2
személyes Windows Action Review külön batch marad.

## 2026-08-03 — INTERACTION 5.6-W Windows Action Review

**Átadott forráscommit:** `3673562 feat: wire Windows action review`

**Közös main integráció:** `35cc48d feat: wire Windows action review`

**Mac_Codi döntése:** elfogadva.

A Windows Explorer-megmutatás, dokumentumnyitás és Discovery-igazolt `.exe`
indítás ugyanazon egyszer használatos Core-jóváhagyási láncon halad, mint a
macOS megfelelője. A Dashboard Windows catalog/propose/approve végpontjai
tokenvédettek; nincs általános shell-, PowerShell- vagy tetszőleges
parancsvégrehajtás.

**Bizonyíték:** Windows céltesztek és közös regresszió sikeres; a Mac-oldali
átvétel külön HTTP szerződésteszttel igazolja a tokenvédelmet és a Windows
propose/approve útvonalat. A repository-path ellenőrzés sikeres. A Visual,
Blender és integrity baseline változatlan maradt.

**Következő megnyitható Windows-lépés:** `W3 — SKILLS 7.5-W: Windows File
Creation & Copying`, friss közös `main` alapból.

## 2026-08-04 — SKILLS 7.5-W Windows File Creation & Copying

**Átadott Windows commit:** `c136bc5 feat(windows): add bounded file creation and copying`

**Közös main integráció:** `cefc24d feat(windows): add bounded file creation and copying`

**Mac_Codi döntése:** elfogadva.

A Windows Skill/Integration réteg üres fájlt, egyszer használható Core-
payloadból UTF-8 szövegfájlt és mappát hozhat létre kizárólag hiányzó célra.
Egy konkrét reguláris fájlt pontos forrás- és célút, SHA-256 hash és bájtméret
alapján másolhat, felülírás nélkül. A forrás változása új review-t igényel.
Minden végrehajtás a konfigurált felhasználói home-fán belül marad; nincs glob,
shell, PowerShell vagy általános parancsvégrehajtás.

**Bizonyíték:** Windowson `63 passed`; a kanonikus Mac-átvételen `58 passed,
4 skipped`. A négy skip natív Windows-eseményteszt, amelyet a Windows futás
igazolt. A repository-path és `git diff --check` ellenőrzés sikeres.

**Következő megnyitható Windows-lépés:** `W4 — SKILLS 7.6-W: Windows Move &
Recoverable Text Editing`, kizárólag a friss közös `main` állapotából.

## 2026-08-12 — SKILLS 7.6-W Windows Move & Recoverable Text Editing

**Átadott Windows implementáció:** `8e84bef4`

**Mac review-javítások:** `fc189096`, `eb4f576c`

**Integritási frissítés:** `e479bd55`

**Mac_Codi döntése:** technikailag elfogadva, a közös `main` része.

A pontos fájl- és mappamozgatás csak hiányzó célra, a konfigurált Windows
home-fán belül működik. A teljes UTF-8 szövegcsere eredeti hashhez és
egyszer használható payloadhoz kötött, exkluzív recovery példánnyal. Nincs
felülírás, glob, shell, PowerShell, Recycle Bin vagy végleges törlés.

**Kanonikus Mac-ellenőrzés:** a W4/L4-A összevont hordozható kapu
`59 passed, 6 skipped`; a skippek natív platformfüggő lifecycle-utak.

**Nyitott személyes evidence:** ékezetes Windows-fájlnév mozgatása,
recovery-példány visszaolvasása és case/reparse fail-closed outcome. Ettől a
technikai integráció elfogadott marad, de a Windows Alpha még nem
`personally_accepted`.

**Következő megnyitható Windows-lépés:** `W5 — SKILLS 7.7-W: Recycle Bin &
Restore`, kizárólag friss `main` alapból.

## 2026-08-14 — W5 Recycle Bin/Restore és W6 Fresh Authentication

**Átadott ágak:** `codex/windows-recycle-bin-restore`,
`codex/windows-principal-session-fresh-auth` és
`codex/windows-w6-review-corrections`

**Elfogadott Windows checkpointok:** `d22d714`, `8c6aacf`, `223c8dd`,
Git-lezárás `ba1e15d`

**Kanonikus integrációs tartalom:** `ada5650`

**Mac_Codi döntése:** technikailag elfogadva és a közös `main` része.

A W5 alapértelmezett eltávolítása Windows Recycle Bin-művelet; restore csak
ALL-is-One disposal evidence alapján történhet. A W6 opaque SID-principalt,
content-free session boundaryt és promptmentes WebAuthn readiness-t ad. A
platformhitelesítő jelenléte nem jelent végrehajtási képességet: consent bridge
nélkül a confirmation truthful `unavailable`.

**Bizonyíték:** Windows natív integrációs célkapu `34 passed`; Linux teljes
összevont regresszió `792 passed, 11 skipped`; GitHub Operational Baseline,
Cross-platform Paths, Dashboard és macOS Alpha-csomag sikeres; integritási
manifest 267 kezelt fájllal egyezik.

**Személyes acceptance:** nem történt. UT-019 blokkolt a review-zott,
credentialmentes Windows Hello consent bridge elkészültéig.

**Következő megnyitható Windows-lépés:** egyetlen W7.1–W7.5 ötös
kommunikációs-adottság csomag, friss `main` alapról.

## 2026-08-14 — W7 Windows Voice Capability Foundation

**Átadott Windows commit:** `62e49363d7c9dc11a00c6a58ebbe666e4577c62f`

**Mac_Codi döntése:** technikailag elfogadva.

A csomag a telepített beszédhangok, a mikrofon jelenléte, a
beszédfelismerési adottság és a permission állapot promptmentes, tartalommentes
felderítését adja. A tények a közös `speech_capability_snapshot` szerződésre
fordulnak; minden execution flag hamis. Nem indult hangrögzítés,
engedélykérés, diktálás, TTS vagy tartós hangprofil.

**Bizonyíték:** Windowson W7 `18 passed`, kijelölt Windows/security regresszió
`95 passed`; Macen a hordozható capability-, adapter- és Operation Contract
kapu `43 passed, 4 skipped`; `py_compile` és `git diff --check` sikeres.

**Személyes acceptance:** nem történt; `UT-021` halasztott.

**Következő tervezett lépés:** W8.1–W8.5 Windows Developer Alpha Distribution,
de csak külön folytatási döntés után.
