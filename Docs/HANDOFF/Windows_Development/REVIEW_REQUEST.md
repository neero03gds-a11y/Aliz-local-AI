# Windows fejlesztés — Review Request

## Aktív review — W7 / Windows Voice Capability Foundation

### Azonosítás

- Ág: `codex/windows-voice-capability-foundation`
- Kanonikus base ref: `codex/canonical-main-20260814`
- Base commit: `05fbb531e3835821593c8049f3ff65f7c71ef387`
- Worktree: `C:\Users\User\allisone_windows_adapter`
- Main merge, push, baseline- és integrity-manifest regenerálás nem történt.

### Elkészült hatókör

- telepített Windows beszédhangok tartalommentes, read-only discoveryje stabil,
  registry-tokenhez kötött azonosítóval, megjelenítési névvel és locale-lal;
- mikrofon-, beszédfelismerő-, permission- és availability-tények promptmentes,
  read-only felderítése hangfelvétel nélkül;
- natív tények fordítása közös, platformfüggetlen speech capability snapshotra;
- későbbi egyszeri diktálás és TTS operation/Interaction útjának leírása
  végrehajtás nélkül;
- minden execution flag hamis; folyamatos figyelés, tartós hangminta, speaker
  identity, permission prompt és hangadat-olvasás tiltott marad.

### Érintett fájlok

- `ALL-is-One/Core/operation_contract.py`
- `ALL-is-One/Platform/speech_capability.py`
- `ALL-is-One/Platform/Windows/adapter.py`
- `ALL-is-One/Platform/Windows/discovery.py`
- `ALL-is-One/Platform/Windows/voice_discovery.py`
- `ALL-is-One/test_windows_adapter.py`
- `ALL-is-One/test_windows_voice_capability.py`
- `Docs/HANDOFF/Windows_Development/CURRENT_TASK.md`
- `Docs/HANDOFF/Windows_Development/REVIEW_REQUEST.md`

### Tesztek és kapuk

- W7 capability + operation-contract célcsomag: `18 passed`;
- teljes kijelölt Windows/security regresszió és releváns Interaction csomag:
  `95 passed`;
- élő, promptmentes discovery: `2` hang, köztük Microsoft Szabolcs `hu_HU`;
  speech input státusz `permission_not_determined`, permission prompt és capture
  nem indult, hangadatot nem olvasott;
- a teljes Windows discovery snapshot UTF-8 JSON-ként sorosítható;
- `py_compile`, UTF-8/BOM, repository path-policy, platformguard,
  `git diff --check` és null-delimited status kapu: sikeres;
- nincs Visual, Blender, Presentation, macOS/Linux native, Distribution,
  baseline vagy integrity-manifest diff.

### Unicode / magyar ékezetek

- a célteszt tartalmazza az `Árvíztűrő tükörfúrógép — ő, ű, Í, Ó, Ő, Ú, Ű`
  round-trip adatot és a `hu_HU` locale-ot;
- a registryből felderített magyar hang neve és nyelve változatlanul kerül a
  snapshotba; nincs csendes útvonal- vagy tartalom-normalizálás;
- technikai fájlnevek ASCII-k; minden módosított forrás és Markdown UTF-8,
  Python forrás BOM nélkül;
- credential, jelszó, PIN, biometria és hangadat nincs forrásban, fixture-ben,
  logban vagy auditban.

### Ismert korlátok

- ez a csomag kizárólag capability foundation: nem beszél, nem diktál és nem
  nyit permission UI-t;
- a beszédfelismerő availability az ezen a gépen elérhető read-only registry
  tények szerint hamis, ezért a bemeneti státusz truthful
  `permission_not_determined`/nem végrehajtható;
- a Windows permission registry hiánya vagy ismeretlen értéke nem válik
  automatikus engedéllyé;
- a meglévő macOS-specifikus voice discovery teszt nem része a Windows kapunak,
  és macOS natív implementáció nem módosult.

### Engedély- és személyes tesztigény

- Automatizált ellenőrzéshez nem jelent meg engedélykérés.
- Személyes hangteszt nem történt és nincs elfogadottnak minősítve.
- Későbbi, külön engedélyezett acceptance során egy rövid magyar TTS-minta és
  egyetlen magyar diktálási kör ellenőrizhető, csak a review-zott execution
  adapterek elkészülte után. A kanonikus `USER_TESTS` rekordját Mac-Codi kezeli;
  ez az ág nem módosítja.

### Átvételi kapu

- [x] W7.1 hanglista discovery;
- [x] W7.2 promptmentes bemeneti readiness;
- [x] W7.3 közös capability snapshot;
- [x] W7.4 Interaction/Intent contract útvonal;
- [x] W7.5 automatizált checkpoint és helyi commit;
- [ ] Mac-Codi technikai review;
- [ ] kanonikus main integráció;
- [ ] későbbi személyes Windows acceptance.

W8 nem indult el.

## Mac-Codi review — 2026-08-14

- [x] A W7.1–W7.5 technikai tartalom elfogadva.
- [x] A hordozható Mac-kapu `43 passed, 4 skipped`; a bővített integritási
  célkapu `49 passed, 4 skipped`.
- [x] A promptmentes, read-only és execution-disabled határ megmaradt.
- [x] A személyes Windows hangteszt `UT-021` néven halasztva.
- [ ] Kanonikus main integráció és GitHub-kapuk — a Mac-Codi lezárási
  commitja után ellenőrizendő.

W8 továbbra sem indult el.
