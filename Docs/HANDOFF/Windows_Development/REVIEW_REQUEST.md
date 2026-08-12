# Windows fejlesztés — Review Request

## Lezárt technikai review — W4 / SKILLS 7.6-W

**Mac-Codi döntés:** `accepted` és kanonikusan integrált.

**Közös main commitlánc:** `8e84bef4`, `fc189096`, `eb4f576c`, `e479bd55`.

**Nyitott külön evidence:** élő személyes Windows-próba ékezetes névvel és
recovery-visszaolvasással. Ez nem teszi vissza review-állapotba az integrált
kódot, de szükséges a későbbi személyes Alpha-elfogadáshoz.

### Azonosítás

- Fejlesztői ág: `codex/windows-move-recoverable-editing`
- Kiinduló hiteles commit: `3631e51`
- Fejlesztési hely: `C:\Users\User\allisone_windows_adapter`
- Push és merge nem történt; az `origin/main` régebbi jelzése nem szolgált reset-alapként.

### Elkészült hatókör

- egy pontos fájl vagy mappa mozgatása hiányzó célra, kizárólag a konfigurált
  Windows home-fán belül;
- fájlmozgatásnál SHA-256- és bájtméret-kötött review, végrehajtás előtti
  újraellenőrzéssel;
- meglévő cél, case-insensitive névütközés, NFC/NFD Unicode-near-match,
  path escape és reparse-point fail-closed elutasítása;
- meglévő, BOM nélküli, szabályos UTF-8 fájl egyszer használható Core-payloadból
  történő teljes szövegcseréje;
- eredeti hash- és méretellenőrzés, exkluzív recovery példány és atomikus
  `os.replace`; sikertelen csere után nem marad részleges temporary fájl;
- payloadmentes döntési és execution audit, egyszer használható action/payload;
- nincs shell, PowerShell, glob, wildcard, append, regex, keresés-csere,
  tömegművelet, felülírás, Recycle Bin vagy végleges törlés.

### Érintett fájlok

- `ALL-is-One/Core/operation_contract.py`
- `ALL-is-One/Core/integration_catalog.py`
- `ALL-is-One/Skills/windows_file_movement.py`
- `ALL-is-One/Skills/windows_file_editing.py`
- `ALL-is-One/Integrations/windows/file_movement_integration.py`
- `ALL-is-One/Integrations/windows/file_editing_integration.py`
- `ALL-is-One/test_operation_contract.py`
- `ALL-is-One/test_windows_move_editing.py`
- `Docs/HANDOFF/Windows_Development/CURRENT_TASK.md`
- `Docs/HANDOFF/Windows_Development/REVIEW_REQUEST.md`

### Teszteredmények

- W4 operation-contract + Skill/Integration + W3 file regression:
  `25 passed in 0.99s`;
- Windows regressziós csomag: `52 passed in 1.29s`;
- repository path-policy és operation-policy: `7 passed in 0.38s`;
- `py_compile`: sikeres;
- `git diff --check`: sikeres;
- `git status --porcelain=v1 -z`: null-delimited ellenőrzés sikeres;
- UTF-8/BOM kapu: minden módosított forrás és Markdown érvényes UTF-8; a Python
  források BOM nélküliek;
- scope kapu: nincs `Visual`, `Blender`, `Linux`, `Presentation`, `Alpha` vagy
  `Distribution` diff.

### Unicode / magyar ékezetek

- pontos UTF-8 round-trip teszt:
  `Árvíztűrő tükörfúrógép — ő, ű, Í, Ó, Ő, Ú, Ű`;
- ékezetes fájlnév és mappanév mozgatási teszt ideiglenes Windows könyvtárban;
- NFC/NFD eltérő nyers útvonalak nem normalizálódnak vagy neveződnek át
  csendben; a normalizált near-match csak ütközés-felderítésre szolgál;
- case-insensitive és NFC/NFD near-match célütközés fail closed;
- UTF-8 BOM és nem UTF-8 bináris tartalom truthful `NOT_EXECUTABLE`, automatikus
  encoding-konverzió nélkül;
- új technikai fájlnevek ASCII-k, a forrás és tesztadatok UTF-8 magyar szöveget
  tartalmaznak.

### Ismert korlátok

- a mozgatás ugyanazon kötet `os.rename` képességére támaszkodik; kötetek közti
  move nem emulálódik másolás+törléssel;
- csak teljes UTF-8 szövegcsere támogatott; BOM, más encoding, append,
  keresés-csere és regex nincs;
- mappamozgatásnál nincs tartalommanifest; a szerződés pontos forrás- és
  célútvonalhoz kötött, reparse-point követése nélkül.

### Élő személyes tesztigény

- Action Review felületén egy ékezetes nevű fájl mozgatása, majd outcome
  ellenőrzése;
- egy magyar UTF-8 szövegfájl cseréje és a recovery példány kézi
  visszaolvashatóságának ellenőrzése;
- egy junction/reparse-point és egy case-only célütközés látható fail-closed
  outcome-jának ellenőrzése.

### Átvételi kapu

- [x] helyi W4 implementáció és automatizált ellenőrzések;
- [x] helyi commit a külön W4 ágon;
- [x] Mac-Codi diff review;
- [ ] élő személyes Windows próba;
- [x] kanonikus Mac-integráció.

W5 megnyitható a friss közös `main` állapotából.
