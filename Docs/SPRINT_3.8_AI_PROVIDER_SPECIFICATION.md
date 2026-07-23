# Sprint 3.8 — Local AI Provider Layer

**Állapot:** elkészült  
**Dátum:** 2026-07-23  
**Előfeltétel:** Core Architecture v0.1, Secure Persistence Foundation

## Cél

A 3.8 egységes, platformfüggetlen Core-határt ad AI-modellek explicit eléréséhez. Az első megvalósítás a helyi Ollama API adaptere. A provider képességet ad; nem válik döntéshozóvá, nem kap rendszerszintű jogosultságot, és nem hajt végre műveletet.

```text
Core
    ↓
AI Provider Service
    ↓
helyi Ollama adapter
    ↓
helyi modell válasza
```

## Hatókör

1. Platformfüggetlen `AIProvider`, `AIProviderRequest`, `AIProviderResponse` és modellleíró szerződések.
2. Explicit provider-azonosító: nincs automatikus modell- vagy provider-választás.
3. Helyi Ollama adapter a modelllista és nem streamelő szöveggenerálás API-hoz.
4. Helyi végpont-korlát: az első adapter csak loopback címen működhet.
5. Hibák, időtúllépés és nem elérhető szolgáltatás strukturált kezelése.
6. A Core Runtime opcionális AI Provider Service-hivatkozása.
7. Tesztek a protokollra, modellleltárra, generálásra és hibaágakra.

## Működési alapelvek

- A modell válasza adat, nem döntés és nem parancs.
- A provider nem írhat közvetlenül Memoryba, Knowledge-be, Storage-ba vagy Security Foundationbe.
- Prompt, válasz és átmeneti kontextus alapértelmezetten csak memóriában él; nem kerül automatikusan naplóba vagy tartós adattárba.
- Nincs tool calling, Skill-futtatás, funkcióhívás, modellletöltés, modell-létrehozás vagy szolgáltatásindítás.
- Nincs felhős végpont, API-kulcs vagy külső adatküldés.
- A Core későbbi döntési és jóváhagyási határa határozza meg, hogy egy AI-válaszból lehet-e egyáltalán értékelési kérés vagy műveleti javaslat.

## Ollama első adapter

Az adapter a helyi `http://127.0.0.1:11434/api` végpontot használja. A `GET /tags` szolgáltatja a modellleltárt, a `POST /generate` pedig explicit, `stream: false` generálást végez. A hívások nem módosítják az Ollama telepítését vagy modellkészletét.

## Kizárások

Nem része: OpenAI, Anthropic, Gemini vagy más távoli provider; felhős Ollama; provider-regisztrációs/plugin rendszer; automatikus fallback; modellek közötti választás; hosszú beszélgetési memória; RAG; embedding; tool calling; agent; Skill-végrehajtás; modelltelepítés; modellkezelés; AI-alapú Core-döntés vagy felhasználói felület.

## Készrejelentés

1. a Core explicit provider-azonosítóval kérhet modellt és szöveggenerálást;
2. a helyi Ollama adapter listázza a helyben elérhető modelleket;
3. szolgáltatáshiba és időtúllépés strukturált providerhibaként jelenik meg;
4. az adapter nem ír a Storage-ba és nem tart meg promptot vagy választ;
5. az AI-válasz nem indít automatikus Core-műveletet;
6. minden viselkedést célzott teszt igazol.

## Eredmény

- Elkészült a platformfüggetlen `AIProviderService` és az explicit provider-,
  modell-, kérés- és válaszszerződés.
- Az első `LocalOllamaProvider` kizárólag loopback HTTP címet fogad el,
  modellleltárat kérdez le és nem streamelő szöveget generál. Nem indítja el az
  Ollamát és nem módosít modelleket.
- A Core csak explicit `generate_ai()` hívással kap választ; a válasz nem kerül
  automatikusan a döntési naplóba, rekordtárba vagy titkosított Storage-ba.
- A célzott tesztek ideiglenes, csak `127.0.0.1`-en futó Ollama-kompatibilis
  tesztszerverrel igazolják a sikeres és a hibaágakat. Valódi modell vagy
  személyes konfiguráció nem szükséges a teszthez.

## Élő helyi ellenőrzés

2026-07-23-án az adaptert a fejlesztői Mac helyi Ollama szolgáltatásával is
ellenőriztük. Sikeresen lekérte a `gemma3:4b` és `qwen2.5:3b` helyi
modellleltárat, majd a `gemma3:4b` modellen egy rövid, nem személyes tesztkérést
végrehajtott. A válasz `OK` volt. A teszthez indított helyi szolgáltatást a
vizsgálat után leállítottuk; sem modell, sem konfiguráció, sem rekord nem
változott.
