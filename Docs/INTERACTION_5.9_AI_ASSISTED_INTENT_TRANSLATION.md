# INTERACTION 5.9 — AI-Assisted Intent Translation Foundation

## Cél

Az ALL-is-One a hétköznapi, többféleképpen megfogalmazott helyi kérést ne
előre programozott minden szóvariációval, hanem kijelölt nyelvi provider által
adott, szűk strukturált szándékkal értse meg.

Példák:

> „Szia! Kérlek nyisd meg az ALL-is-One mappát.”

> „Legyen nyitva VS Code-ban az ALL-is-One_Project mappa.”

## Szerephatár

```text
felhasználói mondat
        ↓
nyelvi provider: szűk JSON-szándék
        ↓
Core: valós helyi jelöltek, jogosultság és kockázat ellenőrzése
        ↓
Interaction: választás vagy látható eredmény
        ↓
Core-javaslat → ApprovedAction → Integration
```

A provider kizárólag az alábbi deklarált értékeket adhatja:

- `open_in_vscode` + felhasználó által említett név;
- `reveal_in_finder` + felhasználó által említett név;
- `unknown`.

Nem adhat útvonalat, shell-parancsot, alkalmazásbinárist, jóváhagyást vagy
végrehajtási utasítást. Hibás, nem JSON, extra kulcsos vagy útvonalat tartalmazó
válasz érvénytelen; a Core nem hajt végre belőle semmit.

## Adat- és jóváhagyási határ

Távoli provider esetén a fordításhoz csak a felhasználó adott mondata kerülhet
ki `user_message` adat-osztályként, minden kéréshez külön, látható távoli
jóváhagyással. Nem kerül ki helyi jelöltlista, abszolút útvonal, fájltartalom,
workspace, memória, credential vagy tulajdonosi adat.

Helyi provider használatakor ugyanaz a strukturált szerződés érvényes, csak az
adatútvonal marad helyi.

## Core-ellenőrzés

Az AI által jelzett célnevet a Core a meglévő `PLATFORM 1.7` read-only helyi
jelöltkereséshez adja át. A VS Code csak a Platform Discovery katalogizált,
`com.microsoft.VSCode` azonosítójú alkalmazása lehet. Egyetlen pontos cél
esetén a közvetlen kérés alacsony kockázatú, egyszeri szándék; több jelöltnél
a rendszer választást kér. A tényleges művelet mindig a már meglévő
Core-javaslat → egyszer használható `ApprovedAction` → macOS Integration
láncon fut.

## Nem része ennek a sprintnek

- általános agent, szabad shell vagy alkalmazásvezérlés;
- fájlírás, törlés, Git-módosítás vagy tesztfuttatás;
- rejtett, automatikus távoli adatküldés;
- tartós beszélgetési memória;
- általános természetes nyelvű utasítások korlátlan végrehajtása.

## Élő validáció

OpenAI / `gpt-5.6-luna` explicit távoli jóváhagyással helyesen fordította:

1. `Legyen nyitva VS Code-ban az ALL-is-One_Project mappa.` →
   `open_in_vscode` → a Core két helyi projektjelöltet adott vissza.
2. `Szia! Kérlek nyisd meg az ALL-is-One mappát.` →
   `reveal_in_finder` → a Core három helyi Finder-jelöltet adott vissza.

Mindkét esetben a több találat miatt helyesen választást kért; a modell nem
választott, nem nyitott meg és nem állított össze útvonalat.
