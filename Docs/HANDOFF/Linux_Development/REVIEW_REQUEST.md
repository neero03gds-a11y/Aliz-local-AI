# Linux_Codi → Mac_Codi review-kérés

## Azonosítás

- dátum: 2026-08-08
- sprint/kapu: L3 — Security 4.x-L principal és session safety
- ág: `codex/linux-principal-session-safety`
- commit: a review-kérést tartalmazó ág-HEAD
- kiinduló kanonikus `main`: `2959061`

## Hatókör

- OS- és systemd-logind-alapú `LinuxLocalPrincipalProvider` készült strukturált principal snapshottal és a közös opaque `LocalPlatformPrincipal` szerződéssel.
- Natív `sd_login_monitor` + systemd D-Bus `LockedHint` session-safety monitor készült active/inactive, lock/unlock, start/end és seat-váltás eseményekkel.
- Discovery-only polkit/PAM/desktop-agent fresh-authentication capability készült; hitelesítés-végrehajtás nincs.
- A komponensek bekerültek a közös `LinuxAdapter` lifecycle- és EventBus-határába.
- Érintett fájlok: `ALL-is-One/Platform/Linux/{adapter,local_principal,session_safety_monitor,fresh_authentication_discovery}.py`, `ALL-is-One/test_linux_adapter.py`, `CURRENT_TASK.md`, ez a review-kérés.
- Szándékosan nem érintett: `Core/`, Security/Policy döntési logika, Visual/Presentation, macOS/Windows, Distribution, `integrity_manifest.json`.

## Principal és élő Linux-próba

- Élő snapshot: UID `1000`, username/session user `szabog`, forrás `linux.kernel_uid+systemd_logind`.
- Az SSH tesztfolyamat saját logind-sessionje helyesen `remote=true`, `seat_id=null`; nem vette át egy másik, `seat0` desktop-session identitását.
- Élő display/session evidence: SSH `active/unlocked/unknown`, a lokális `seat0` desktop-session `active/unlocked/x11`; mindkettő availability=true és logind-forrású.
- `is_administrator=true` a rendszer csoporttagságából származik, de `owner_verified=false`; ez platformtény, nem tulajdonosi vagy végrehajtási engedély.
- `observed_at` UTC időbélyeg jelzi a frissességet.
- A logind `sd_session_get_type` natív ténye `x11`, `wayland` vagy biztonságos `unknown` értékre normalizálódik; környezeti változó ezt sem írhatja felül.
- A `USER`/`LOGNAME` környezeti változó nem identitásforrás és tesztben nem tudta felülírni az OS-faktumot.

## Session safety és élő próba

- Normalizált események: `security.session_activated`, `security.session_deactivated`, `security.session_locked`, `security.session_unlocked`, `security.session_started`, `security.session_ended`, valamint releváns esetben `security.session_seat_changed`.
- Élő start/start, stop/stop, restart próba: `started True`, `restarted True`, `stopped False`; sessionazonosító minden ciklusban stabil volt.
- A jelenlegi SSH-session lock/unlock átmenete biztonságosan nem idézhető elő. Automatikus képernyőzárat, feloldást, logoutot vagy hitelesítést a próba nem kezdeményezett.
- A monitor csak a futó processhez kötött logind-sessiont követi, ezért más bejelentkezett session eseményét nem tulajdonítja a principalnak.
- Az egyszeri session evidence explicit `active/inactive/unknown`, `locked/unlocked/unknown`, `x11/wayland/unknown`, availability, reason, source, freshness és observed-at mezőket ad.

## Fresh authentication discovery

- Élő eredmény: polkit elérhető, PAM-integrációs alap elérhető, az SSH-sessionből aktív desktop-agent nem igazolható.
- Emiatt `available=false`, `interactive_system_authentication_ready=false`, `execution_enabled=false`, `reason=discovery_only`.
- A desktop-agent felmérése kizárólag allowlistelt `/proc/<pid>/comm` folyamatnevet olvas; parancssort nem.
- Nem történt PAM-hívás, polkit prompt, jelszó- vagy credential-olvasás.

## Ellenőrzések

- Security/cross-platform céltesztek: `71 passed, 4 skipped`.
- Teljes Linux regresszió: `676 passed, 11 skipped, 5 failed`, egy meglévő collection warning.
- Az öt hatókörön kívüli eltérés: két macOS continuous-speech platformguard Linuxon és három `baseline_match` elvárás, amely a szándékosan nem frissített integrity manifest miatt az ág módosított forrásain `unknown`.
- L3 célteszt nem hibázott.
- Élő principal snapshot, capability snapshot és session monitor start/stop/restart megfelelt.
- `py_compile`, `git diff --check`, forbidden-path és credential/shell audit: megfelelt.

## Biztonság és adatminimalizálás

- Kért új jogosultság: nincs; sudo nem kellett.
- Tárolt adat: nincs. Futás közben csak az aktuális session előző, tartalommentes állapota él memóriában a duplikáció elnyomásához.
- Eseménypayload: sessionazonosító, local/remote tény és seat azonosító; nincs account credential, fájlútvonal vagy személyes tartalom.
- Kifejezetten nem olvasott/tárolt adat: jelszó, PAM secret, polkit credential, begépelt szöveg, ablakcím, alkalmazástartalom, parancssor, személyes fájlútvonal, biometrikus adat.
- Nincs shell/subprocess, saját Linux engedélyezési lánc, automatikus jóváhagyás vagy authentication execution.
- Minden worker idempotens, megszakítható és tisztán leállítható; adapter startup-hibánál fordított sorrendű rollback marad érvényben.

## Platformeltérések és korlátok

- A Linux session monitor a feladatban kért `security.session_*` neveket adja; a meglévő macOS/Windows lock monitorok jelenlegi neve `session.locked/unlocked`. Mac-Codi review-ban döntsön a közös név migrációjáról; Linux-Codi a tiltás szerint nem módosított más platformot vagy Core-t.
- Az SSH principal szándékosan a távoli sessiont jelenti. A desktopból indított termékfolyamat a saját lokális seat-sessionjét fogja kapni.
- Desktop-agent jelenlét csak allowlistelt processnévből igazolható; ha nem igazolható, fail-closed `available=false` az eredmény.
- A lock/unlock normalizálást céltesztek, a natív előfizetés lifecycle-ját élő próba igazolja; valódi zárás/feloldás nem történt.

## Következő kapu

> Mac-Codi végezze el az L3 Security-, szerződésparitás- és integrity-review-t. Linux-Codi az L3 dokumentált elfogadásáig nem kezdi el az L4 Linux-kezelési műveleteket.
