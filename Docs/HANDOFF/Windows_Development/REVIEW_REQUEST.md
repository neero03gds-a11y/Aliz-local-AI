# Windows_Codi → Mac_Codi — Review Request

Windows_Codi ezt a sablont töltse ki minden átadáskor. A korábbi tartalom maradjon meg az `ACCEPTANCE_LOG.md`-ben vagy egy dátumozott átadási fájlban.

## Aktív review-sablon — PLATFORM 1.6-C

Windows_Codi ezt a fájlt csak az 1.6-C átadásakor töltse ki. A konkrét
feladat és kizárások a [CURRENT_TASK.md](CURRENT_TASK.md) dokumentumban
vannak.

## Azonosítás

- Workstream / batch: PLATFORM 1.6-C — Windows Principal Adapter Integration
- Fejlesztői ág: `codex/windows-platform-1.6-c`
- Átadott commit(ok): `6009311 feat(platform): expose Windows local principal through adapter`
- Kiinduló `main` commit: `fdee72c docs(handoff): assign Windows principal adapter task`

## Mit old meg?

- A közös `PlatformAdapter.read_local_principal()` belépési ponton át a
  WindowsAdapter kizárólag a meglévő provider strukturált, átlátszatlan
  LocalPlatformPrincipal értékét adja tovább.

## Felelősségi határ

- Platform / Core / Skill / Integration érintettség: csak Platform adapter
  szerződés, WindowsAdapter és célzott teszt; Core, Storage, Security, Skill,
  Integration, Interaction és main.py érintetlen.
- Kizárások és nincs-mellékhatás állítás: nincs SID-diagnosztika/UI kiírás,
  owner-binding, Storage, AuthenticationContext, assurance, Policy vagy
  végrehajtási mellékhatás.

## Ellenőrzés

- Unit tesztek: Windows adapter + principal célkör: `31 passed`.
- Windows élő vagy személyes teszt: az adapteren át a provider élő,
  read-only token-SID olvasása lefut; a SID értéke nem kerül tesztkimenetbe.
- Ismert hiba / korlát: teljes pytest: `154 passed, 7 skipped, 7 failed,
  1 warning`. Három integrity-baseline, egy Local Web UI reset, három friss
  macOS Resource Discovery Windows-portabilitási teszthiba; nem e batch.
- Integrity megjegyzés: `git diff --check` sikeres; manifest érintetlen.

## Mac_Codi döntésére vár

- [ ] elfogadás
- [ ] javításkérés
- [ ] további személyes teszt szükséges
