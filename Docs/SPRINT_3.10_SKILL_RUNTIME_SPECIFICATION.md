# Sprint 3.10 — Skill Runtime Foundation and System Orientation

**Állapot:** elkészült  
**Dátum:** 2026-07-23  
**Előfeltétel:** Core Architecture v0.1, Sprints 3.2–3.9

## Cél

Az első hivatalos Core-képesség létrehozása: a rendszer hitelesen,
read-only módon le tudja írni saját jelenlegi állapotát. A Core nem közvetlen
rendszerhívást végez; egy manuálisan bekötött, capability-ellenőrzött Skillt
hív meg.

```text
SkillRequest
    ↓
Core Skill Runtime
    ↓
Capability check
    ↓
System Orientation Skill
    ↓
SkillResult
```

## Hatókör

1. Platformfüggetlen `SkillDescriptor`, `SkillRequest`, `SkillResult` és
   `SkillRuntime` szerződés.
2. Manuálisan összeállított, megbízható Skill-készlet. Nincs dinamikus plugin
   betöltés vagy telepítés.
3. A Runtime a Skill deklarált capability-igényeit a CoreRuntime
   Capability Registryjén ellenőrzi.
4. Az első `system.orientation` Skill csak a CoreRuntime már hitelesen
   rendelkezésre álló állapotát olvassa.
5. Az eredmény jelzi a platformot, a jelenlegi képességeket, Storage- és
   Security-állapotot, a helyi Ollama provider/modell elérhetőségét, az
   implementált integritás-ellenőrzés állapotát és az elérhető Skilleket.
6. Az ismeretlen vagy még nem implementált területeket pontosan így jelöli;
   nem állít általános „OK” állapotot.

## Biztonsági határ

- A 3.10 Skill read-only; nincs fájl-, beállítás-, Storage- vagy
  rendszerállapot-módosítás.
- Nem futtat terminálparancsot és nem hív közvetlenül macOS API-t.
- Nem kér vagy kezel személyes adatot, identitást, hitelesítési adatot vagy
  kulcsot.
- A Skill nem indítható automatikusan AI-válaszból; egyelőre csak explicit
  Core-hívással érhető el.
- Nincs task-, agent-, approval- vagy execution-réteg.

## Kizárások

Nincs plugin loader, Skill telepítés/frissítés, külső Skill, több Skillből
összeálló munkafolyamat, automatikus Skill-választás, AI tool calling,
felhasználói felület, fájlkezelés vagy bármilyen író/vezérlő Skill.

## Készrejelentés

1. A Core READY állapotban explicit Skill-kérést tud kezelni.
2. Hiányzó Skill vagy capability esetén strukturált eredményt ad.
3. A `system.orientation` Skill nem használ közvetlen platformhozzáférést.
4. A Skill eredménye nem válik automatikusan Recorddá, döntéssé vagy tartós
   naplóbejegyzéssé.
5. Célzott és teljes releváns tesztkör igazolja a működést.

## Eredmény

- Elkészült a manuálisan összeállított, platformfüggetlen `SkillRuntime` és
  a hozzá tartozó Skill-leíró, kérés- és eredményszerződés.
- A Runtime explicit Skill-azonosítót és deklarált capability-ket ellenőriz;
  hiányzó Skill vagy capability esetén strukturált eredményt ad.
- Az első `system.orientation` Skill a CoreRuntimeból olvassa a platformot,
  képességeket, Storage- és Security-állapotot, az explicit Ollama provider
  állapotát és a rendelkezésre álló Skilleket.
- Integritásról `not_implemented` állapotot közöl, mert az Integrity Guard
  későbbi Security Hardening feladat. A Skill nem ér el közvetlenül macOS API-t
  és nem hajt végre rendszer- vagy adattár-módosítást.
