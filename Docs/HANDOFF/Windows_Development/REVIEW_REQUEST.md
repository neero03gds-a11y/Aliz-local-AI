# Windows fejlesztés — Review Request

## Aktív review — W5 / SKILLS 7.7-W: Recycle Bin & Restore

### Azonosítás

- Fejlesztői ág: `codex/windows-recycle-bin-restore`
- Kiinduló, technikailag átvett W4 commit: `b5deae5`
- Fejlesztési hely: `C:\Users\User\allisone_windows_adapter`
- Push, merge, baseline- és integrity-manifest generálás nem történt.

### Elkészült hatókör

- egy pontos, konfigurált Windows user-home alatti fájl vagy mappa eltávolítása
  kizárólag a natív Windows Recycle Bin művelettel;
- fájlnál SHA-256- és bájtméret-kötött review, végrehajtás előtti ellenőrzés;
- path escape, hiányzó/megváltozott cél és reparse-point fail-closed;
- közös, platformfüggetlen disposal-evidence schema és registry;
- restore csak ALL-is-One által kiadott, tulajdonoshoz és eredeti célhoz kötött,
  egyszer fogyasztható evidence után;
- a Recycle Bin `$I` metadata eredeti útvonalának ismételt ellenőrzése;
- foglalt, case-insensitive vagy NFC/NFD Unicode-near-match cél elutasítása;
- payloadmentes review és audit; nincs shell, PowerShell, végleges vagy tömeges
  törlés, glob vagy wildcard.

### Érintett fájlok

- `ALL-is-One/Core/file_disposal_evidence.py`
- `ALL-is-One/Core/operation_contract.py`
- `ALL-is-One/Core/integration_catalog.py`
- `ALL-is-One/Skills/windows_file_disposition.py`
- `ALL-is-One/Integrations/windows/file_disposition_integration.py`
- `ALL-is-One/test_windows_file_disposition.py`
- `Docs/HANDOFF/Windows_Development/CURRENT_TASK.md`
- `Docs/HANDOFF/Windows_Development/REVIEW_REQUEST.md`

### Automatizált ellenőrzés

- W5 contract/Integration/Skill/evidence/policy célcsomag: `22 passed`;
- Windows regresszió + repository path-policy: `65 passed`;
- `py_compile`: sikeres;
- `git diff --check`: sikeres;
- `git status --porcelain=v1 -z`: null-delimited ellenőrzés sikeres;
- repository path-policy tesztek: sikeresek;
- UTF-8/BOM kapu: minden érintett Python és Markdown érvényes UTF-8, a Python
  források BOM nélküliek;
- scope kapu: nincs Visual, Blender, Dashboard, macOS-native, Linux-native,
  Presentation, Alpha, Distribution, baseline vagy integrity-manifest diff.

### Unicode / magyar ékezetek

- fájlnév és tartalom round-trip:
  `Árvíztűrő tükörfúrógép — ő, ű, Í, Ó, Ő, Ú, Ű`;
- a Recycle Bin/restore teszt bájtpontosan őrzi a magyar UTF-8 tartalmat;
- NFC/NFD eltérő nyers útvonalat nem nevez át és nem normalizál csendben; a
  normalizált casefold csak ütközés-felderítésre szolgál;
- case-insensitive és Unicode-near-match restore cél fail closed;
- minden új technikai fájlnév ASCII.

### Ismert korlátok

- a natív adapter a Windows `SHFileOperationW` recoverable delete API-ját és a
  `$I` metadata v2 formátumot támogatja; ismeretlen verzió truthful
  `NOT_EXECUTABLE` eredmény;
- a restore ugyanarra a kötetre támaszkodó natív rename; cross-volume emuláció
  nincs;
- az evidence registry process-local; tartós, újraindításon átívelő restore
  katalógus külön későbbi, közösen tervezendő képesség;
- automatizált tesztben injektált Recycle Bin adapter futott. Valódi személyes
  Recycle Bin műveletet nem végeztünk és nem minősítettünk elfogadottnak.

### Engedélyigény

- Az automatizált kapuhoz további OS- vagy környezeti engedély nem szükséges.
- Élő próbánál esetleg megjelenő Windows OS hozzájárulást Gábor adhatja meg;
  ezt a fejlesztés nem kerülte meg.

### Személyes tesztigény — javaslat a kanonikus USER_TESTS rekordhoz

- magyar ékezetes nevű és tartalmú tesztfájl Action Review utáni Recycle Bin
  eltávolítása;
- ugyanazon fájl evidence-alapú visszaállítása és bájtpontos ellenőrzése;
- foglalt/case-only/NFC-NFD near-match cél fail-closed outcome-ja;
- junction/reparse-point cél fail-closed outcome-ja.

Ezek nyitott személyes evidence-ek; elfogadottnak nincsenek minősítve.

### Átvételi kapu

- [x] W5.1–W5.5 implementáció és automatizált ellenőrzés;
- [x] helyi commit a külön W5 ágon;
- [ ] Mac-Codi technikai review;
- [ ] személyes Windows-próba;
- [ ] kanonikus Mac-integráció.

W6.1–W6.5 nem indult el, és csak külön folytatási üzenet után kezdhető meg.
