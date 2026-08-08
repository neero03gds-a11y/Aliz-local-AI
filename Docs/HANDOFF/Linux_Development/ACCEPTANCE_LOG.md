# Linux Development — Mac_Codi átvételi napló

## Bejegyzési szabály

Minden átvétel külön bejegyzést kap:

- dátum;
- Linux-ág és commit;
- sprint/kapu;
- Macen futtatott hordozhatósági ellenőrzések;
- Linuxon igazolt natív tesztek;
- személyes teszt eredménye;
- döntés: `accepted`, `changes-requested` vagy `rejected`;
- kanonikus `main` commit, ha integrálva lett.

## Aktuális állapot

Az L0 környezetkapu elfogadva; az L1 első, legfeljebb kétlépéses csomagja
megnyitható az elkülönített Linux-ágon.

## 2026-08-08 — L0 ENVIRONMENT

- Linux-ág és commit: `codex/linux-platform-foundation`, `1add583`
- sprint/kapu: L0 — ENVIRONMENT
- Macen futtatott hordozhatósági ellenőrzések: commitútvonal-audit; tiltott területek érintetlensége; `git diff --check`; SSH-újracsatlakozás
- Linuxon igazolt natív tesztek: Python/venv, Node/npm, ripgrep, GCC; négy systemd sleep cél `masked`; LXQt AC/battery idle action `-1`; natív monitor-off `00:15:00`; gyorsított idle próba alatt SSH elérhető
- személyes teszt eredménye: a felhasználó 2026-08-08-án kifejezetten engedélyezte a továbblépést; a teljes 15 perces vizuális próba későbbi stabilitási ellenőrzésként megmarad
- döntés: `accepted`
- kanonikus `main` commit: még nincs integrálva; az L1 ugyanazon elkülönített Linux-ágon nyitható meg
