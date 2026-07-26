# CONTEXT 8.4 — Verified Context Source Selection

**Állapot:** helyi implementáció és célzott ellenőrzés kész

## Cél

Az első Task Context Pack nem böngészőből kapott szabad szöveg, hanem a Core
által elindított, read-only `workspace.project_orientation` Skill hiteles
eredményéből készül.

## Első engedélyezett forrás

```text
Explicit workspace
    ↓
Workspace Project Orientation (read-only Skill)
    ↓
Core allowlist
    ↓
Task Context Pack
    ↓
Provider- és modellkötött, egyszer használható review
    ↓
Egy explicit AI-kérés
```

## Átadható összesített tények

- workspace neve, de nem abszolút útvonala;
- Git felismerése, ág és tisztaság;
- feltérképezett fájl- és könyvtárszám;
- legfeljebb hat kiterjesztésből készített nyelvi összkép;
- dokumentumok és lehetséges belépési pontok száma;
- a scan csonkoltsági jelzése.

## Kifejezetten kizárt adatok

- abszolút fájlútvonal;
- fájl- vagy dokumentumnévlista;
- fájltartalom;
- helyi memória, hitelesítőadat vagy titkosított állapot;
- a modell által választott vagy szerkesztett context.

## Review és adatküldés

A pack pontos értékei a helyi review felületnek átadhatók. A review csak a
kiválasztott providerre és modellre érvényes, öt perc után lejár és egyszer
használható. Az AI-kéréshez csak elfogyasztott reviewból kerülhet pack.

Távoli providernél a meglévő Remote Provider Security a `task_context`
adat-osztályt is látja, ezért a szokásos egyszeri távoli adatküldési jóváhagyás
továbbra is szükséges. A Context Review és a remote consent két külön határ.

## Felületi állapot

A loopbackes Local Web UI már rendelkezik egy előkészítő API-vonallal:
`POST /api/context/workspace/prepare`. Ez a pontos, átnézhető review-objektumot
adja vissza; a végleges dashboard ezt a szerződést jelenítheti meg. A böngésző
nem állíthat össze saját Context Packot.
