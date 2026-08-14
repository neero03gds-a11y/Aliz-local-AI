# Linux_Codi → Mac_Codi review-kérés

## Lezárási döntés

**Mac-Codi döntés:** `accepted` és kanonikusan integrált.

**Közös main integrációs tartalom:** `ada5650`.

**Következő megnyitható kapu:** L6.1–L6.5, friss `main` alapból.

## Azonosítás

- dátum: 2026-08-14
- sprint: L5-R5.1–L5-R5.5 hardening
- ág: `codex/linux-safe-file-operations`
- megőrzött L5 commit: `2872bd2`
- közvetlen L5-R4 alap: `6d304ff`
- közvetlen L5-R5 alap: `77fc990`
- Mac-Codi által technikailag elfogadott L5-R5 commit:
  `62e573fa5d4dc0b0384e6669d082279a110f76e9`
- Git-lezárási HEAD: a kizárólag ezt a review-státuszt pontosító dokumentációs
  commit; exact azonosítója a lezáró handoffban szerepel
- kiinduló L4-B checkpoint: `45570d1`
- kanonikus integráció: `ada5650`; az integrity-manifest 267 kezelt fájllal
  regenerálva és ellenőrizve
- az elkülönített ág GitHub push-a e dokumentációs lezárás része

## Review-státusz

- Mac-Codi technikai review: **ELFOGADVA** (`62e573f`)
- kanonikus `main` integráció: **ELFOGADVA** (`ada5650`)
- UT-018 személyes acceptance: **HALASZTOTT / NEM TÖRTÉNT MEG**
- L6: **NEM INDULT EL**

## Javított hatókör

- Move, Trash és restore: glibc `renameat2` natív hívás
  `RENAME_NOREPLACE` flaggel; a közben létrejött cél atomikusan megmarad.
- UTF-8 replace: `RENAME_EXCHANGE` CAS-szerű csere; a displaced inode/content
  ellenőrzése után kerül exact recovery célra `RENAME_NOREPLACE` módban.
- Minden ancestor lookup home dirfd-ből, komponensenként `O_DIRECTORY |
  O_NOFOLLOW`; a source és a final target is descriptorhoz/inode-hoz kötött.
- Copy csak bounded reguláris fájlra támogatott. A könyvtárfa-copy szándékosan
  fail-closed/unsupported, mert a régi path-alapú rekurzió nem volt elég erős.
- Move/Trash/restore szintén reguláris fájlra szűkült ebben a kapuban.
- Copy source descriptorból olvas; final/ancestor symlink vagy közbeni content/
  identity változás esetén célfájl nem készül, illetve visszagördül.
- Disposal evidence: 32 karakteres lowercase ASCII hex ID, trash ApprovedAction
  ID, exact original/trash path, SHA-256 manifest, item/byte count és a szabványos
  `.trashinfo` SHA-256 digestje. Restore mindet ellenőrzi.
- `.trashinfo`: `[Trash Info]`, percent-encoded `Path`, helyi ISO
  `DeletionDate`; exclusive 0600 fájl. Collision, hamisítás és replay fail closed.
- A régi ág `UT-013` USER_TESTS-módosítása visszavonva. Mac-Codi külön UT-018-at
  rögzíthet az integrációkor; személyes teszt nem történt.

## L5-R2 végső race/bounds korrekció

- Private state: nincs `Path.mkdir(parents=True)`. A `.local`, `.all-is-one`,
  Trash, recovery és disposal minden komponense home dirfd-ből `mkdirat`, majd
  `openat(O_DIRECTORY|O_NOFOLLOW)`; owner és nem írható ancestor, a végső state
  könyvtárnál 0700 mód kötelező. Symlinkelt ancestor mellett külső írás nincs.
- `_read_fd` minden hívásnál előzetes `st_size` és futás közbeni byte limitet
  tart: copy/move/trash 256 MiB, replace/recovery 16 MiB, evidence 64 KiB,
  `.trashinfo` 4 KiB. A Skill proposal-oldali edit-read szintén 16 MiB-ra bound.
- Trash a `RENAME_NOREPLACE` után újranyitja a célt, és exact inode + manifest
  egyezést követel. Source-name swapnál az eredeti descriptor-inode visszalinkel,
  az evidence `failed` lesz, az info pedig diagnosztikai orphan marad.
- Replace az exchange után és a recovery move után is exact inode/content
  egyezést kér. Temp/recovery névcsere esetén nem töröl név alapján: az eredeti
  descriptor-inode recoveryként megmarad, az aktuális idegen név érintetlen.
- Restore rename után exact inode + manifest ellenőrzést végez. Target swapnál az
  eredeti trashed inode visszakerül a Trash névre, evidence/info megmarad retryra.
- Determinisztikus injection hook tesztek a tényleges rename utáni identitást,
  nem pusztán az előellenőrzést bizonyítják.

## L5-R3 descriptor-identity korrekció

- Copy az exclusive célfájlt `O_RDWR` descriptorral nyitva tartja, és a saját
  `(device, inode, type)` identityjét rögzíti. Post-write target-name swapnál az
  aktuális idegen inode-ot sem nem unlinkeli, sem nem mozgatja.
- Move a rename után megtartott eredeti source FD/inode-ból
  `linkat(AT_EMPTY_PATH)` + no-clobber semantics segítségével állítja vissza az
  exact source nevet. Az idegen target név/inode érintetlen marad.
- Determinisztikus `copy_after_write` és `move_after_rename` race tesztek
  igazolják a forrástartalom/inode helyreállását és az idegen target megőrzését.

## L5-R4 név szerinti destructive cleanup korrekció

- Az Integration teljes forrásában nincs `os.unlink` vagy check-then-unlink
  rollback. A descriptoros identity/content ellenőrzés nem jogosít fel későbbi
  név szerinti törlésre, mert a név közben más inode-ra cserélhető.
- Copy-verifikáció és exclusive-write hiba fail closed. Idegen target érintetlen;
  az action-owned inode orphanként megmaradhat, ha atomi eltávolítása nem
  bizonyítható.
- Replace rollback csak hiányzó célra linkeli vissza az eredeti nyitott inode-ot.
  Foglalt névnél `rollback_requires_manual_recovery`; sem az action payloadot,
  sem idegen inode-ot nem törli vagy mozgatja.
- Trash evidence descriptoron belül vált `prepared`, `active`, `failed`, majd
  sikeres restore után `consumed` állapotba. Evidence és `.trashinfo` nem kerül
  név szerint törlésre; a `consumed` állapot blokkolja a replayt.
- Determinisztikus copy-swap, write-after-open és replace temp/recovery swap
  tesztek bizonyítják, hogy idegen fájl minden hibaponton megmarad.

## L5-R5 exact durable edit-recovery invariant

- `_replace` az első mutáció előtt az eredeti nyitott FD inode-ját egy
  `emergency-<sha256(action.id)>.recovery` nevű hardlinkkel rögzíti a 0700-as
  privát recovery rootban, majd descriptor-identity alapján visszaellenőrzi.
- Minden sikertelen út a descriptor bezárása előtt bizonyít exact tartós linket
  ebben a sorrendben: eredeti target, review-zott recovery, action-kötött
  emergency recovery. Foglalt vagy idegen név nem kerül törlésre vagy mozgatásra.
- A hibaeredmény `edit_recovery_retained:reviewed_recovery` vagy
  `edit_recovery_retained:emergency:<action-hash-leaf>` markerrel azonosítja a
  helyet. A marker payloadmentes: személyes útvonalat vagy fájltartalmat nem
  tartalmaz.
- Ha a review-zott recovery foglalt, a már előre bizonyított emergency link
  tartja meg az exact inode-ot. Ha még a mutáció előtti emergency link sem
  hozható létre, az edit nem indul el és `edit_recovery_failure` állapottal zár.
- A kernel nulla linkszámú inode-jának utólagos visszalinkelésére nem támaszkodik:
  a tartós hardlink a race előtt létrejön. Sikeres edit után a reviewed recovery
  mellett a redundáns emergency link is megmarad; automatikus név szerinti
  takarítás nincs.
- Determinisztikus `replace_after_exchange` és `replace_after_recovery` teszt az
  eredeti köztes név tényleges unlinkelése után igazolja ugyanazt az inode-ot és
  tartalmat a privát recovery helyen, az idegen fájl változatlansága mellett.

## Közös szerződés és adatminimalizálás

- Core/Policy/Action Review marad az egyetlen döntési és jóváhagyási határ.
- A Linux Skill csak `OperationRequest`-et készít; az Integration pontosan egy
  elfogyasztott `ApprovedAction` végrehajtója.
- Nincs shell, subprocess, sudo, credential, általános D-Bus, automatikus
  approval vagy végleges törlés.
- Text/file content nem kerül decisionbe, review-ba, auditba vagy outcome-ba;
  csak hash, méret, identity és payload/evidence azonosító.

## Az L5-R5 commit módosított fájljai

- `ALL-is-One/Integrations/linux/file_operations_integration.py`
- `ALL-is-One/test_linux_l5.py`
- `Docs/HANDOFF/Linux_Development/{CURRENT_TASK,REVIEW_REQUEST}.md`

## Az összes L5-R checkpoint által érintett fájl

- `ALL-is-One/Core/operation_contract.py`
- `ALL-is-One/Skills/linux_file_operations.py`
- `ALL-is-One/Integrations/linux/file_operations_integration.py`
- `ALL-is-One/test_linux_l5.py`
- `Docs/HANDOFF/Linux_Development/{CURRENT_TASK,REVIEW_REQUEST}.md`
- `Docs/USER_TESTS.md` — a korábbi UT-013 hozzáadás pontos visszavonása

## Tesztek

- L5-R5 célkapu: `39 passed`
- elkülönített L5-R5 ág teljes Linux regressziója:
  `755 passed, 11 skipped, 5 ismert hatókörön kívüli failed`
- kanonikus integrációs ág teljes Linux regressziója a CI-korrekciók után:
  `792 passed, 11 skipped`
- az öt hatókörön kívüli eltérés változatlan: két macOS-only continuous-speech
  platformguard Linuxon, valamint három elvárt `unknown` integrity baseline a
  manifest-regenerálást tiltó review-ágon. L5-R teszt nem hibázott.
- negatív esetek: target collision race, final és ancestor symlink csere,
  stale manifest, forged evidence, hamis `.trashinfo`, restore replay,
  cross-mount move, edit és Trash partial-failure rollback.
- `py_compile`, `git diff --check`, forbidden-area és shell/subprocess audit: a
  végső checkpointnál ellenőrizve.

## Ismert korlátok

- Copy/move/trash/restore csak reguláris fájlt kezel, maximum 256 MiB méretig.
- Könyvtárfa-művelet truthful unsupported; külső tartalom átmenetileg sem kerül
  másolásra path/symlink csere esetén.
- Cross-mount move/trash/restore nincs, copy+delete fallback nincs.
- `renameat2` nélküli Linux libc/kernel esetén truthful unavailable; gyengébb
  `os.rename` fallback nincs.
- POSIX ACL/xattr paritás nem része e szűkített kapunak.

## Engedély és megállási pont

- Új OS-jogosultság, sudo vagy credential nem kellett.
- Személyes acceptance nem történt; az UT-018 változatlanul halasztott.
- A redundáns emergency recovery hardlink szándékosan megmarad. Automatikus
  név-alapú cleanup nincs; később külön evidence-alapú recovery/orphan kezelés
  szükséges.
- Linux-Codi csak ezt az elkülönített ágat pusholja; nem merge-el és nem indít
  L6-ot.

> Mac-Codi technikai review-ja elfogadta az L5-R5 threat-model szerinti
> no-clobber, exact durable recovery és fail-closed védelmeket. A technikai
> eredmény a kanonikus `main` része; ez nem jelent UT-018 felhasználói
> elfogadást.
