# Windows_Codi → Mac_Codi — Review Request

Windows_Codi ezt a sablont töltse ki minden átadáskor. A korábbi tartalom maradjon meg az `ACCEPTANCE_LOG.md`-ben vagy egy dátumozott átadási fájlban.

## Azonosítás

- Workstream / batch: PLATFORM 1.6-B — Windows Session Safety Signal
- Fejlesztői ág: `codex/windows-platform-1.6-b`
- Átadott commit(ok): `1b570e3 feat(platform): add Windows session safety signal`
- Kiinduló `main` commit: `2c517f8 docs: direct Windows Codi to dedicated branch`

## Mit old meg?

- A `WindowsSessionMonitor` a kizárólag aktuális Windows munkamenetre érkező
  `WM_WTSSESSION_CHANGE` jelzést a közös `session.locked` vagy
  `session.unlocked` PlatformEventté fordítja.

## Felelősségi határ

- Platform / Core / Skill / Integration érintettség: csak `Platform/Windows`
  és Windows adapter teszt; Core, Storage, Skill és Integration érintetlen.
- Kizárások és nincs-mellékhatás állítás: nincs hitelesítés, jelszó/PIN/Hello,
  biometria, képernyőzár-vezérlés, alkalmazásindítás, shell/PowerShell vagy
  perzisztens írás. A monitor csak értesítést regisztrál, majd leállításkor
  feloldja azt.

## Ellenőrzés

- Unit tesztek: `test_windows_adapter.py` — `28 passed`; lefedi a lock/unlock
  térképet, ismeretlen broadcast eldobását és az EventBus-t.
- Windows élő vagy személyes teszt: a natív `start() → stop()` teszt sikeres;
  csak a WTS session notification regisztrációját/feloldását ellenőrzi, nem
  zárja vagy oldja fel a képernyőt. Személyes lock/unlock próba nem futott.
- Ismert hiba / korlát: teljes `pytest`: `146 passed, 7 skipped, 4 failed,
  1 warning`. A négy hiba a három ismert integrity-baseline eltérés és a
  Windows Local Web UI `ConnectionResetError [WinError 10054]`; nem ez a batch.
- Integrity megjegyzés: `git diff --check` sikeres; `integrity_manifest.json`
  érintetlen és nincs stage-elve.

## Mac_Codi döntésére vár

- [ ] elfogadás
- [ ] javításkérés
- [ ] további személyes teszt szükséges
