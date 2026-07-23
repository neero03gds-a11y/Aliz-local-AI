# Sprint 3.9 — AI Interaction Boundary

**Állapot:** elkészült  
**Dátum:** 2026-07-23  
**Előfeltétel:** Sprint 3.8 — Local AI Provider Layer

## Vezérelv

> **A Core nem AI-alapú rendszer; a Core olyan rendszer, amely AI-t igénybe
> vehet.**

Az AI szolgáltatás marad a Core határán kívül. A modell válasza nem döntés,
nem utasítás, nem memória és nem automatikusan hiteles tudás.

## Cél

Egy egyfordulós, platformfüggetlen Core API alakítson egy explicit
felhasználói AI-kérést korlátozott provider-kéréssé, majd adjon vissza
strukturált, megjeleníthető AI-választ. A folyamat nem hajt végre műveletet,
nem ír tartós adatot és nem épít beszélgetési előzményt.

```text
AIInteractionRequest
        ↓
AIInteractionService
        ↓
AIProviderService
        ↓
AIInteractionResponse
```

## Hatókör

1. Önálló `AIInteractionRequest` providerrel, modellel, felhasználói szöveggel
   és leíró `purpose` mezővel.
2. Önálló `AIInteractionResponse` strukturált státusszal és
   `content_origin = AI_GENERATED` jelöléssel.
3. Egyfordulós interakció: nincs session, előzmény vagy automatikus kontextus.
4. A provider és modell minden kérésben explicit; nincs automatikus választás
   vagy fallback.
5. A Core csak az aktuális felhasználói szöveget adja át. Nem kerül az AI-hoz
   Alkotmány, Discovery-adat, Core-rekord, fájl vagy rejtett rendszerkontextus.
6. Minimális Engine-konfiguráció a helyi Ollama szolgáltatás engedélyezéséhez
   és loopbackes végpontjának beállításához. Alapértelmezésben kikapcsolt.
7. Tesztek a sikeres, modellhiányos, szolgáltatáshiányos, időtúllépési és
   hibás-válasz útvonalra.

## Metaadatok

- `purpose`: `chat`, `summarize`, `explain`, `translate` vagy `analyze`.
  A 3.9-ben csak leíró adat; nem változtat promptot, jogosultságot vagy
  provider-választást.
- `status`: `success`, `timeout`, `provider_unavailable`, `model_not_found`
  vagy `invalid_response`.
- `content_origin`: `AI_GENERATED`. Ez a származást jelöli, nem állítás a
  válasz igazságáról, minőségéről vagy felhasználói elfogadottságáról.

## Kizárások

Nincs felhasználói felület, cloud provider, API-kulcs, felhős adatküldés,
beszélgetési vagy session-memória, prompt- vagy válasznaplózás, automatikus
Storage-írás, RAG, fájlcsatolás, webes keresés, tool calling, Skill,
agent, Task Orchestration, automatikus döntés vagy külső végrehajtás.

## Készrejelentés

1. A Core READY állapotban explicit, egyfordulós AI-interakciót tud kezelni.
2. A válasz státusza és eredete akkor is egyértelmű, ha a provider hibázik.
3. Az Interaction API nem ír döntési naplóba, RecordStore-ba vagy Storage-ba.
4. A helyi Ollama csak engedélyezett, loopbackes konfigurációból épül fel.
5. A célzott tesztek és a meglévő Core-tesztkör sikeres.

## Eredmény

- Elkészült az explicit, egyfordulós `AIInteractionService`, a hozzá tartozó
  kérés-, válasz-, cél-, státusz- és tartalomeredet-szerződésekkel.
- A Core `interact_ai()` határa a provider-válaszokat kizárólag átmeneti,
  `AI_GENERATED` eredetű tartalomként adja vissza. Nem ír döntési naplóba,
  RecordStore-ba vagy Storage-ba.
- Hiányzó provider, nem elérhető szolgáltatás, hiányzó modell, időtúllépés és
  hibás provider-válasz strukturált interakciós státusz lesz.
- A helyi Ollama csak kifejezetten engedélyezett, loopbackes Engine
  konfigurációból kapcsolható be; alapértelmezésben nem épül provider.
