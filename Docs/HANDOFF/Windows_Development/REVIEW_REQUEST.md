# Windows fejlesztés — Review Request

## Aktív review — W3 / SKILLS 7.5-W: Windows File Creation & Copying

### Azonosítás

- Fejlesztői ág: `codex/windows-skills-7.5-w`
- Kiinduló kanonikus `main`: `9bf8881`
- Fejlesztési hely: `C:\Users\User\allisone_project`

### Elkészült hatókör

- üres fájl, UTF-8 szövegfájl és mappa létrehozása kizárólag hiányzó célra;
- egy konkrét, szabályos fájl másolása kizárólag hiányzó célra;
- a szöveg csak egyszer használható Core-payloadban él, nem kerül döntési vagy
  végrehajtási auditba;
- a másolási review a pontos forrás- és célúthoz, SHA-256 hashhez és
  bájtmérethez kötött;
- végrehajtás előtt ismét ellenőrzi a forrást, ezért változás esetén nem másol;
- minden cél és forrás a beállított Windows felhasználói home-fán belül marad;
- felülírás, glob, shell, PowerShell, szimbolikus link követése és általános
  parancsvégrehajtás nincs.

### Érintett területek

- `Core/operation_contract.py`: négy új, kötött Windows műveleti szerződés;
- `Core/integration_catalog.py`: Windows file creation és file copying tények;
- `Skills/windows_file_creation.py`;
- `Skills/windows_file_copying.py`;
- `Integrations/windows/file_creation_integration.py`;
- `Integrations/windows/file_copying_integration.py`;
- célzott szerződés-, katalógus- és végrehajtási tesztek.

### Windows ellenőrzés

- első célcsomag: `29 passed`;
- kibővített Windows regresszió és repository-path ellenőrzés: `63 passed`;
- `git diff --check`: sikeres;
- a diff csak a dokumentált W3-hatókört érinti;
- a Mac kanonikus munkapéldány a fejlesztés alatt változatlan maradt.

### Átvételi kapu

- [x] diff review;
- [x] W3 commit lezárása: `c136bc5`;
- [x] kanonikus Mac-integráció: `cefc24d`;
- [x] közös Mac-regresszió: `58 passed, 4 skipped`;
- [x] W4 megnyitható a friss kanonikus `main` állapotából.

### Kizárások

Nincs mappamásolás, mozgatás, szövegcserélés, lomtár, végleges törlés,
általános shell/PowerShell, Visual/Blender, Linux-installer vagy új Core
döntési logika.
