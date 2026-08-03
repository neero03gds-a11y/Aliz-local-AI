# Windows_Codi → Mac_Codi — Review Request

## Aktív review — W1 / INTERACTION 5.5-W: Windows Dashboard Contract Validation

### Azonosítás

- Workstream / batch: W1 — Dashboard/Gateway szerződés Windows-validációja
- Fejlesztői ág: `codex/windows-interaction-5.5-w-dev`
- Kiinduló `main` commit: `f5ff7b6`
- Átadott commit: `8e808da` (`fix: validate dashboard runtime on Windows`)

### Mit old meg?

- A Local Web Gateway jogosulatlan POST-kérése Windowson a várt HTTP-hibát
  válaszolja meg; a még olvasatlan, méretkorlátos request body nem okoz többé
  loopback `WinError 10054` kapcsolatbontást.
- Az Alpha runtime a projekt virtuális környezetének Windows (`.venv/Scripts/python.exe`)
  és Unix (`.venv/bin/python`) elrendezését is felismeri; a Dashboard-widget
  megnyitása platformsemleges böngészőindítást használ.
- A readiness audit támogatott desktop hostként kezeli a Windowst és a macOS-t;
  a Linux továbbra is őszintén blokkolt.
- A Dashboard `package-lock.json` ismét tartalmazza a deklarált `three@0.180.0`
  függőséget; a Unix-specifikus npm környezeti változó-előtag kikerült a build
  parancsokból, ezért a reprodukálható `npm ci` és `npm test` Windowson fut.

### Felelősségi határ

- Érintett: közös Alpha runtime/readiness, Local Web Gateway, Dashboard build
  szerződés és céltesztek.
- Nincs Windows-specifikus Dashboard-másolat, nincs új Core döntési logika,
  nincs Integration- vagy Skill-művelet.
- Nem indult Dashboard-ablak, Explorer-megmutatás, dokumentumnyitás vagy
  alkalmazásindítás; ezek a személyes jóváhagyásos W2 hatókörébe tartoznak.
- Nincs Linux-installer-, Visual/Blender- vagy integrity-baseline-módosítás.

### Ellenőrzés Windows alatt

- Python célcsomag:
  `41 passed` — Dashboard Gateway/Intent/Alpha Gateway/Scene, Action Review,
  Local Web, Alpha runtime stack és readiness tesztek.
- Read-only readiness audit: `runtime_ready: true`; az install readiness
  várhatóan `false`, mert nincs Developer Alpha alkalmazáscsomag és az owner
  nincs ebben a hordozható auditban vizsgálva.
- Dashboard: Node.js LTS `24.18.1`; `npm ci --ignore-scripts` sikeres;
  `npm test` sikeres (Vinext build + `2` renderelt HTML teszt).
- `git diff --check`: sikeres.
- Ismert, nem blokkoló jelzés: a Vinext build egy 500 kB fölötti chunkot jelez;
  ez optimalizálási feladat, nem szerződés- vagy Windows-kompatibilitási hiba.

### Mac_Codi döntése — 2026-08-03

- [x] elfogadás — Macen átvizsgálva és a közös `main` ágba integrálva
- [ ] javításkérés
- [ ] további személyes teszt szükséges
