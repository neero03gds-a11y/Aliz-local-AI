# INTERACTION 5.35 — Self-Interface Confirmation Consumption

**Dátum:** 2026-08-03
**Állapot:** implementáció és célzott ellenőrzés kész

## Cél

A megerősítést igénylő sajátfelület-utasítás ne vesszen el az első
`confirmation_required` visszajelzéskor, de ne is legyen megerősítés nélkül
alkalmazható. A felhasználó látható Dashboard-döntése ugyanazt az egyszer
használható Core-utasítást teszi végrehajthatóvá.

## Folyamat

```text
Core-validált layout.reset
        ↓
confirmation_required
        ↓
Dashboard megerősítő modal
        ↓
tokenvédett confirm végpont
        ↓
ugyanaz az instruction_id, ready állapot
        ↓
Presentation alkalmazás + applied outcome
        ↓
függő utasítás elfogyasztva
```

## Biztonsági tulajdonságok

- csak ismert, még élő és függő instruction ID erősíthető meg;
- az első `confirmation_required` outcome nem törli a függő rekordot;
- a megerősítés nem hoz létre új szándékot és nem bővíti a célt;
- az alkalmazás utáni outcome elfogyasztja a rekordot;
- ismételt megerősítés és visszajátszott outcome elutasított;
- a művelet kizárólag a Dashboard helyi elrendezését érinti;
- nincs fájl-, platform-, alkalmazás- vagy rendszer-végrehajtási authority.

## Ellenőrzés

- Core/Gateway állapotgép: függő → megerősített → elfogyasztott;
- tokenvédett HTTP confirm végpont;
- Dashboard modal és confirm Gateway bekötés;
- Presentation allowlist a megerősített `layout.reset` alkalmazásához;
- lint, production build és renderelési szerződésteszt.
