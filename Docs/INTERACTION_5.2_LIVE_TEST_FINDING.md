# INTERACTION 5.2 — Élő tesztmegállapítás

**Dátum:** 2026-07-23  
**Állapot:** nyitott, javításra váró megállapítás

## Megfigyelés

A helyi CLI session technikailag működött:

```text
Core introduction → explicit Ollama/Gemma request → attributed response → session close
```

Amikor azonban a felhasználó azt kérdezte, hogy „ki az ALL-is-One?”, a Gemma
nem rendelkezett a Core által hitelesen ismert önleírással. Emiatt nem tudott
az ALL-is-One-ról helyesen beszélni.

## Értelmezés

Ez nem provider-hiba és nem az AI helytelen viselkedése. A jelenlegi Session
Foundation tudatosan nem adott át ellenőrzött rendszerkontektsust a providernek.
Az élő teszt megmutatta, hogy a szerep- és eredetjelölés önmagában kevés a
felhasználó számára hasznos, mégis hiteles ALL-is-One-beszélgetéshez.

## Következő korrekció

A Session Core-rétege egy külön, minimalista `Session Context` objektumot fog
építeni a Self Model és az aktív Alkotmány-referencia alapján. Ez a providernek
csak a tényszerű, forrásjelölt önleírást adja át; nem teszi a providert az
ALL-is-One identitásának gazdájává.

## Határ

Nem vezetünk be automatikus memóriaírást, hosszú rendszerpromptot, személyes
adatátadást, Skill-végrehajtást vagy modelltől származó rendszerigazságot.
