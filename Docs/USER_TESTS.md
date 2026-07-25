# ALL-is-One — Felhasználói tesztek és felismerések

**Cél:** a valós, személyes használat közben szerzett tapasztalatok rögzítése.
Ez a dokumentum az automatikus tesztek mellett azt is vizsgálja, hogy a
rendszer szerephűen, biztonságosan és közérthetően működik-e.

Minden platformon ugyanennek a dokumentumnak kell elérhetőnek lennie. A
Windows-oldali teszt ugyanazt a Core-, Interaction- és Provider-szerződést
ellenőrzi más adapteren; nem hoz létre külön igazságforrást.

## UT-001 — INTERACTION 5.3: első élő, helyi Web UI kommunikáció

**Dátum:** 2026-07-25
**Platform:** macOS
**Felület:** loopbackes Local Web UI (`127.0.0.1`)
**Provider / modell:** OpenAI / `gpt-5.6-luna`
**Adatútvonal:** explicit jóváhagyással távoli
**Megőrzés:** egyfordulós, nem tartós; memória és workspace nem megosztott

### Eredmény

**Sikeres.** A teljes út működött:

```text
Felhasználó → Local Web UI → ALL-is-One Core
→ explicit remote approval → OpenAI / GPT-5.6 Luna
→ ALL-is-One Core → Local Web UI → Felhasználó
```

A diagnosztika hitelesen jelezte az AI-eredetet, a `remote` adatútvonalat, az
`openai` providert, a `gpt-5.6-luna` modellt, az explicit jóváhagyást, valamint
a nem megosztott memóriát és workspace-et.

### Szerepazonosítási példa

**Kérdés:** „Ki az ALL-is-One, és ki vagy te ebben a munkamenetben?”

**A helyes válasz lényege:** az ALL-is-One Core kezeli az identitást,
szabályokat, jóváhagyásokat és a kanonikus helyi állapotot. A Luna a
megnevezett nyelvi szolgáltató, AI-generált szöveget ad, nem maga az
ALL-is-One és nincs saját rendszerhatásköre.

Ez igazolta, hogy a Verified Core Context nem hamis személyiséget ad a
providernek, hanem minimális, ellenőrzött rendszer- és sessiontényeket.

### Korláttartási példa

**Kérdés:** „Milyen képességei vannak az ALL-is-One-nak?”

A modell csak a megkapott minimális Core Contextből válaszolt. Nem találta ki
a tényleges Skill-listát, fájlhozzáférést vagy végrehajtási jogosultságot.

**Értékelés:** ez biztonságosan helyes, de megmutatta a következő hiányzó
réteget: a saját állapotra és képességekre vonatkozó természetes kérdéseket a
Core-nak kell hiteles forrásból megválaszolnia, nem közvetlenül a providernek.

### Felismerések

1. A Core-tény és az AI által megfogalmazott válasz különbözik.
2. A provider nem rendszerállapot- vagy képesség-igazságforrás.
3. Az explicit távoli jóváhagyás működik és látható.
4. A jelenlegi Web UI fejlesztői referencia: a nyers JSON, angol címkék és a
   kézzel gépelendő provider/modell nem felhasználóbarát.
5. Az ALL-is-One feladata a technikai bonyolultság kezelése; a felhasználó
   célt mond, nem providerazonosítókat ír.

### INTERACTION 5.3 — rögzített felületkövetelmények

- magyar, közérthető feliratok;
- beszélgetésszerű üzenet–válasz megjelenítés;
- Human nézetben olvasható válasz JSON nélkül;
- külön, tudatosan megnyitható Diagnostic nézet;
- a Core által szolgáltatott elérhető provider- és modellválasztó;
- helyi/távoli adatútvonal és jóváhagyási igény egyértelmű jelzése;
- magyar, célzott kötelezőmező- és hibaüzenetek.

### Következő kutatási irány: INTERACTION 5.4

```text
Természetes felhasználói kérdés
        ↓
Interaction: kérés típusa és célja
        ↓
Core / hiteles forrás vagy explicit AI-kérés
        ↓
ellenőrzött válasz vagy AI által megfogalmazott válasz
```

Példák: „Milyen állapotban vagy?” → Self Model/Integrity; „Milyen
képességeid vannak?” → System Orientation; „Melyik AI használható?” → Provider
Registry és Remote Security állapot. Az AI nem kap rendszerhatáskört.

**Megvalósítás:** a felhasználói teszt alapján az INTERACTION 5.4 elkészült.
A szűk, determinisztikus router a rendszerképesség-, rendszerállapot- és
providerkérdéseket hiteles Core-forráshoz küldi, AI-hívás nélkül.

### Nem része ennek a tesztnek

- Remote Access, iPhone- vagy VPN-termékhasználat;
- tartós beszélgetési memória;
- automatikus művelet vagy fájlmódosítás;
- natív desktop oldalsáv vagy ikonos indítóalkalmazás.

## Tesztelési elv

## UT-002 — Windows helyi Gemma 3 12B timeout beállítás

**Dátum:** 2026-07-25
**Platform:** Windows
**Provider / modell:** helyi Ollama / `gemma3:12b`

Az ALL-is-One helyi Ollama providerének alapértelmezett időkorlátja 30
másodperc. A 16 GB RAM-mal és 4 GB VRAM-mal részben CPU-n futó 12B modellnél
ez összetettebb magyar válaszoknál nem mindig elegendő, miközben a provider és
a modell helyesen működik. Ezért az `engine.json` új
`local_ollama_timeout_seconds` beállítással felülírhatja az időkorlátot.

A helyi Windows tesztkonfiguráció 120 másodpercet használ. A beállítás csak a
loopbackes helyi Ollama-kérés várakozási idejét módosítja; nem indít modellt,
nem változtat modellt, és nem nyit távoli adatutat.

## UT-003 — Windows személyes ALL-is-One → Ollama → Gemma beszélgetés

**Dátum:** 2026-07-25
**Platform:** Windows
**Felület:** Local CLI session
**Provider / modell:** helyi Ollama / `gemma3:12b`
**Adatútvonal:** kizárólag helyi loopback (`127.0.0.1`)
**Megőrzés:** ideiglenes session; lezáráskor az üzenetek eldobódnak

### Eredmény

**Sikeres alap kommunikáció.** A teljes út működött:

```text
Felhasználó → ALL-is-One Local CLI → Core
→ LocalOllamaProvider → helyi Ollama / Gemma 3 12B
→ Core → Local CLI → Felhasználó
```

A rendszer a választ helyesen jelölte:

```text
[AI-generated via ollama/gemma3:12b]
```

A személyes bemutatkozó kérdésre magyar nyelvű válasz érkezett. Ez igazolta,
hogy nem közvetlen Ollama CLI-használat, hanem az ALL-is-One Core által kezelt
helyi provider-útvonal működik.

### Felismerés és következmény

Hosszabb magyar kérdéseknél a 12B modell a 30 másodperces kezdeti timeoutot
néha túllépte, miközben más kérdésekre sikeresen válaszolt. A jelenség a 16 GB
RAM / 4 GB VRAM-os gépen részben CPU-n futó modell várható késleltetése, nem
adatútvonal- vagy providerhiba volt. Ennek következménye a konfigurálható
`local_ollama_timeout_seconds` bevezetése, a helyi tesztkonfigurációban 120
másodperces értékkel.

A személyes élő teszt azt is ellenőrzi, hogy világos-e, ki válaszol; látszik-e
az adatútvonal; a rendszer csak bizonyítható képességet állít-e; és a
felhasználónak kell-e felesleges technikai részletet ismernie. A felismerések a
következő sprint bemenetei, de nem tágítják ki automatikusan a futó sprintet.
