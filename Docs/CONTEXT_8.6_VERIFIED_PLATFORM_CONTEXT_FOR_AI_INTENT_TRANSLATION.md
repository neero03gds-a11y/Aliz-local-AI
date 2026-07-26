# CONTEXT 8.6 — Verified Platform Context for AI Intent Translation

**Állapot:** helyi implementáció, célzott teszt és élő OpenAI-validáció kész;
Git-rögzítés előtt

## Cél

Az ALL-is-One a természetes nyelvű, például magyar megfogalmazásból származó
szándékot egy nyelvi szolgáltatóval értelmezheti, miközben az alkalmazások,
elérési utak, döntések és végrehajtások továbbra is kizárólag helyi, Core által
ellenőrzött adatok maradnak.

## Szűk első szókészlet

- `open_in_vscode`
- `reveal_in_finder`
- `open_application`
- `unknown`

Az AI válasza kizárólag egy szigorú JSON-állítás lehet. Ez nem parancs és nem
engedély.

## Ellenőrzött együttműködési kontextus

Az alkalmazásmegnyitási fordításhoz a Core legfeljebb 30, Platform Discovery
által felismert **alkalmazásnevet** ad át. Nem ad át:

- elérési utat;
- fájlnevet vagy munkaterület-tartalmat;
- hitelesítő adatot;
- ApprovedActiont vagy műveleti eredményt.

Például a magyar „Naptár” kéréshez a provider csak a `Calendar` nevet láthatja
a hitelesített névlistában, majd legfeljebb ezt javasolhatja. A Core utána
újra helyben keresi meg a `Calendar` alkalmazást a Platform-katalógusban.

## Távoli provider szabálya

Távoli fordításnál az egyedi, explicit jóváhagyás a következő adat-osztályokra
vonatkozik:

- `user_message`;
- `verified_session_context`;
- `verified_platform_context`.

Ez továbbra is egyfordulós, nem tartós együttműködés. Felhőben tárolt
beszélgetési állapot vagy felhasználói produktivitási profil nem része ennek a
sprintnek.

## Határ

Az AI nem nyithat meg alkalmazást. A teljes út:

```text
felhasználói kérés
→ AI JSON-javaslat
→ Platform-katalógus helyi ellenőrzése
→ Core Action Proposal és jóváhagyás
→ macOS Integration látható végrehajtása
```

## Élő ellenőrzés

Az explicit jóváhagyással küldött „Szia. Nyisd meg a Naptárat.” kérésnél az
OpenAI provider a Core által átadott névlistából a `Calendar` nevet javasolta.
A Core a helyi katalogusban két találatot (`Calendar`, `Calendar / Reminders`)
talált, ezért nem indított automatikusan alkalmazást, hanem választást mutatott.
