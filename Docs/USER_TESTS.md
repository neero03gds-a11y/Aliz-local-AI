# ALL-is-One — Felhasználói tesztek és felismerések

**Cél:** a valós, személyes használat közben szerzett tapasztalatok rögzítése.
Ez a dokumentum az automatikus tesztek mellett azt is vizsgálja, hogy a
rendszer szerephűen, biztonságosan és közérthetően működik-e.

Minden platformon ugyanennek a dokumentumnak kell elérhetőnek lennie. A
Windows-oldali teszt ugyanazt a Core-, Interaction- és Provider-szerződést
ellenőrzi más adapteren; nem hoz létre külön igazságforrást.

## Kanonikus tesztnyilvántartási szabály

Ez a fájl a személyes és felhasználói elfogadást igénylő próbák központi
nyilvántartása. Minden új tesztigényt még a végrehajtása előtt külön
`UT-xxx` rekordként kell itt rögzíteni. Ugyanebbe a rekordba kerül később a
tényleges eredmény, a tesztelt build és konfiguráció, a személyes tapasztalat,
az ismert korlát és az elfogadási döntés is.

Engedélyezett tesztállapotok:

- `TERVEZETT` — a teszt szükséges, de még nem kezdődött el;
- `HALASZTOTT` — ismert előfeltétel vagy felhasználói döntés miatt később fut;
- `FOLYAMATBAN` — a személyes próba elkezdődött, de nincs végleges eredmény;
- `SIKERES` — a megadott builden és konfigurációval személyesen elfogadott;
- `FELTÉTELESEN ELFOGADOTT` — használható, de dokumentált korláttal;
- `SIKERTELEN` — a személyes élmény vagy működés nem felelt meg;
- `BLOKKOLT` — a próba külső feltétel miatt nem hajtható végre.

Automatizált regresszió, szimuláció vagy technikai ellenőrzés nem változtathat
egy rekordot `SIKERES` állapotú személyes elfogadássá. A végleges személyes
döntést csak a hitelesített felhasználó tapasztalata alapján lehet rögzíteni.
Más dokumentum hivatkozhat egy `UT-xxx` rekordra, de nem vezethet külön,
ellentmondó személyes teszteredményt.

## Nyitott tesztigények

| Azonosító | Terület | Állapot | Következő feltétel |
| --- | --- | --- | --- |
| `UT-013` | `INTERACTION 5.49 — Live Operational Snapshot` | `HALASZTOTT` | A Dashboard funkcionálisan kész és személyes tesztelésre kijelölt verziója |
| `UT-014` | Hangkommunikáció minőségi és folyamatossági acceptance | `HALASZTOTT` | Kész Dashboard, stabil natív hanglánc és személyes beszélgetési próba |

## Kötelező Developer Alpha napi teszt

Az itt felsorolt napi kör a kész Alpha-jelöltek ismételt ellenőrzése. Az új,
egyszeri vagy még halasztott személyes tesztigények és minden végleges
eredmény a fenti nyilvántartási szabály szerint, saját `UT-xxx` rekordban
maradnak ebben a fájlban.

### Távoli AI munkamenet-engedély — személyes acceptance előtt

1. Válassz távoli providert az AI Providerek ablakban, majd indíts új
   Dashboard-munkamenetet.
2. Küldj egy írott üzenetet. A rendszer egyszer, közérthetően kérjen
   munkamenet-engedélyt; elutasításkor ne küldjön adatot és ne nyers hibakódot
   mutasson.
3. Engedélyezd, majd küldj legalább két további üzenetet a Dashboardból és
   egyet a Widgetből. Ugyanabban a munkamenetben ne kérjen újra engedélyt.
4. Indíts új munkamenetet. A korábbi engedély ne maradjon érvényes.
5. Beszélgetés módban a jóváhagyó szöveg külön jelezze a felismert mondatok
   folyamatos távoli továbbítását; elutasításkor a hangmunkamenet ne induljon.

Az eredmény csak Gábor személyes próbája után kerülhet a Personal Acceptance
Registrybe; az automatizált teszt önmagában nem acceptance.

A személyes Mac Alpha minden új jelöltjét a
`Docs/DEVELOPER_ALPHA_PERSONAL_USE_BASELINE.md` napi tesztkörével kell
ellenőrizni. Az eredményhez rögzíteni kell a build verzióját, a tesztelt
műveleteket, a hibákat, az ismert korlátokat és azt, hogy szükség volt-e
rollbackre. Automatikus teszt önmagában nem helyettesíti a látható személyes
elfogadást.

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

## UT-004 — SECURITY 4.6: helyi munkamenet szüneteltetése

**Dátum:** 2026-07-25
**Platform:** macOS
**Felület:** loopbackes Local Web UI (`127.0.0.1`)

### Eredmény

**Sikeres.** A felhasználó a Web UI-ból szüneteltette, majd folytatta az
ALL-is-One saját helyi munkamenetét.

```text
Felhasználói gombnyomás
        ↓
Core Session Safety: restricted
        ↓
Web UI: piros, egyértelmű állapotjelzés
        ↓
AI-kérés, provider- és modellválasztó letiltva
        ↓
Folytatás
        ↓
Core Session Safety: active
```

A Mac közben nem lett zárolva, és a macOS saját képernyőzárát, Touch ID-ját
vagy jelszavát az ALL-is-One nem kezelte. A teszt előtti megfigyelés feltárta,
hogy a puszta állapotjelzés nem elég: a szüneteltetés után korábban még
elindulhatott AI-kérés. Ennek javítása bekerült a Core AI Interaction
határába, ezért `restricted` állapotban a kérés a provider elérése előtt
elutasításra kerül.

### Felismerés

A látható UI-tiltás használhatósági segítség, de nem biztonsági határ. A
tényleges korlátozást a Core-nak kell érvényesítenie; a felület ezt csak
érthetően mutatja.

## UT-005 — SECURITY 4.8: macOS helyi tulajdonosi kontextus

**Dátum:** 2026-07-25
**Platform:** macOS
**Felület:** Local CLI, majd Core státusz

### Eredmény

**Sikeres.** A már korábban explicit beállított ALL-is-One helyi tulajdonos
egyszer, kifejezett parancssal hozzá lett kapcsolva a jelenleg bejelentkezett
Mac stabil, belső Directory Services azonosítójához.

```text
configure-macos-owner-binding
        ↓
encrypted local Storage binding
        ↓
macos-owner-session-status: active
        ↓
Core status: Owner context: active (low)
```

A teszt során nem került ALL-is-One-ba macOS-jelszó, Touch ID/Face ID-adat
vagy macOS-fióknév. Az állapot csak azt igazolja, hogy az aktuális, már
bejelentkezett macOS-principal megfelel az explicit kapcsolásnak. Emiatt az
eredmény szándékosan csak `LOW` assurance: a későbbi magas kockázatú műveletet
nem engedélyezi automatikusan.

### Következő lépés

Az `INTERACTION 5.5` Action Review Surface egy későbbi, látható gombos
folyamatban ezt az állapotot használhatja a Finder-megmutatás, dokumentum-
megnyitás és alkalmazásindítás biztonságos, külön jóváhagyott előfeltételeként.

## UT-006 — INTERACTION 5.5: látható macOS Action Review és Finder-megmutatás

**Dátum:** 2026-07-25
**Platform:** macOS
**Felület:** loopbackes Local Web UI (`127.0.0.1`)
**Művelet:** `macos.finder.reveal`
**Cél:** explicit helyi projektmappa

### Eredmény

**Sikeres.** A felhasználó a Web UI-ban kiválasztotta a Finder-megmutatási
szándékot. Az ALL-is-One előbb csak a pontos célra kötött Core-javaslatot
mutatta, majd a külön **„Jóváhagyás és végrehajtás”** lépés után a Finder
láthatóan megmutatta a mappát.

```text
Felhasználói cél
        ↓
Action Review: cél és művelet áttekintése
        ↓
Core ActionProposal (mellékhatás nélkül)
        ↓
egyszeri felhasználói jóváhagyás
        ↓
Core-issued, single-use ApprovedAction
        ↓
macOS Integration → Finder megmutatás
```

### Felismerések

1. A látható, pontos javaslat jelentősen növeli a bizalmat: a felhasználó
   előbb látja, mit fog a rendszer tenni.
2. A műveletnek csak valódi, előkészített Core-javaslat után szabad
   jóváhagyhatóvá válnia. Egy korai UI-hibát a személyes teszt azonnal
   feltárt; a gomb korábban javaslat nélkül is aktívnak látszott, de nem
   hajtott végre semmit. Javítva: most csak érvényes `decision_id` után aktív.
3. A gombos fejlesztői felület a biztonsági lánc tesztelésére szolgál; a
   végcél természetes nyelvű vagy hangos, célalapú kérés, helyi keresés és
   kétértelműség esetén közérthető visszakérdezés.

## UT-007 — INTERACTION 5.6: természetes helyi mappakeresés és választás

**Dátum:** 2026-07-25
**Platform:** macOS
**Felület:** loopbackes Local Web UI (`127.0.0.1`)
**Adatútvonal:** nincs; a keresés helyi, AI-provider nélkül történt

### Eredmény

**Sikeres.** A felhasználó több, egymástól eltérő hétköznapi magyar
megfogalmazást adott meg, például:

> „hol van az all-is-one nevű mappa?”

A Core a szűk, determinisztikus helyi keresőútra irányította a kérést. A
Platform kizárólag a saját felhasználói könyvtárban keresett, majd több
mappajelöltet adott vissza. Nem küldött üzenetet AI-szolgáltatónak és nem
nyitott meg elemet automatikusan.

```text
szöveges, helyi cél
        ↓
Interaction 5.6: egyértelmű keresőforma
        ↓
Core: hiteles, csak olvasó Platform-kérés
        ↓
PLATFORM 1.7: home-könyvtári mappajelöltek
        ↓
Human View: válasz alatti, kattintható választási lehetőségek
        ↓
egy konkrét Finder-gomb kattintása
        ↓
Core-javaslat → egyszer használható ApprovedAction → Finder megmutatás
```

A kiválasztott mappa Finderben történő megmutatása láthatóan sikeres volt.
A többi jelölt a válasz alatt megmaradt, így a felhasználó sorban végig tudta
nézni az összes felkínált változatot.

### Felismerések és javítások

1. A valódi felhasználó természetes mondata eltér a specifikáció példájától;
   ezért a kereső támogatja a `hol van`, `keresd meg`, `keress rá`, `találd
   meg`, valamint a `… nevű mappát találsz?` formákat. Egy egyszerű elütés
   (`kered meg`) is helyi keresésre kerül.
2. Ha a kérés mappát vagy könyvtárat nevez meg, a találati lista csak
   mappákat tartalmaz; fájlt nem kever közéjük.
3. A választási gomboknak a saját válasz alatt kell maradniuk, nem a felület
   alján. Így az eredmény és a hozzá tartozó következő művelet együtt marad.
4. A nem létező helyi mappanévhez a rendszer őszintén „nem találtam” választ
   ad. Nem próbál AI-val vagy találgatással pótolni hiányzó tényt.

### Korlát

Az első változat még csak szűk magyar keresőmondatokat kezel. A `nyisd meg`
célalapú, többértelmű természetes nyelvi út későbbi bővítés: előbb ugyanilyen
helyi jelöltválasztást, majd a cél típusához illő Core-javaslatot igényel.

## UT-008 — INTERACTION 5.7: természetes helyi Finder-műveleti javaslat

**Dátum:** 2026-07-25
**Platform:** macOS
**Felület:** Local Web UI
**Adatútvonal:** kizárólag helyi; nincs AI-provider vagy távoli adatküldés

### Menet és eredmény

1. A felhasználó ezt írta: `Nyisd meg az ALL-is-One_Project mappát.`
   A rendszer több azonos nevű helyi mappát talált, nem választott közülük,
   és minden jelölthöz a válasz alatt pontos Finder-választógombot adott.
2. A felhasználó ezt írta: `Mutasd meg az ALL-is-One nevű mappát.`
   A tágabb névre három jelölt jelent meg. Ez igazolta, hogy a rendszer a
   bizonytalanságot választással kezeli, nem találgatással.
3. A Finder-gomb továbbra is csak a konkrét, látható célra ad explicit
   jóváhagyást; a művelet előtt nincs automatikus megnyitás.

### Felismerés

A természetes kérésből származó szándék lehet a felhasználói belépési pont,
de a tényleges helyi végrehajtásnak továbbra is pontos célhoz és a Core
egyszer használható jóváhagyási láncához kell kötődnie.

## UT-009 — INTERACTION 5.8: Developer Workflow 0.1 előzetes élő teszt

**Dátum:** 2026-07-26
**Platform:** macOS
**Felület:** loopbackes Local Web UI
**Adatútvonal:** kizárólag helyi; nincs AI-provider és nincs távoli adatküldés

### Eredmény

A felhasználó természetes VS Code-os projektmegnyitási kérést adott meg. A
Platform Discovery valós helyi leltára a VS Code-ot `Code` néven, a
`com.microsoft.VSCode` bundle-azonosítóval ismerte fel. A Core két
`ALL-is-One_Project` jelöltet talált:

- `/Users/szabogabor/ALL-is-One_Project`;
- `/Users/szabogabor/Documents/ALL-is-One_Project`.

A rendszer ezért helyesen nem választott és nem nyitott meg automatikusan
egyet sem. Minden jelölthez látható VS Code-os megnyitási lehetőséget és
elkülönített, csak olvasó projekt-/Git-áttekintési javaslatot adott.

### Felismerések

1. A közvetlen felhasználói kérés legyen az egyszeri jóváhagyás egyetlen,
   egyértelmű, látható, alacsony kockázatú cél esetén; a rendszer ne kérjen
   felesleges második jóváhagyó gombot.
2. Több azonos jelöltnél választás szükséges. A választás után az adott,
   pontos cél nyitható meg a meglévő Core-láncon.
3. A projekt- és Git-áttekintés a konkrét megnyitási kérésre adott válasz
   után csak másodlagos javaslat, soha nem helyettesítő művelet.
4. A felhasználó hétköznapi `mappát VS Code-ban` megfogalmazása is ugyanolyan
   támogatott, mint a `projektet VS Code-ban` forma.

### Következő használhatósági irány

A szűk szabályalapú minták a biztonsági alapot igazolják. A későbbi nyelvi
modell nem végrehajtóként, hanem strukturált szándékfordítóként kapcsolódhat
be; a Core továbbra is helyben ellenőrzi a valós célt, a jogosultságot és a
kockázati határt.

## UT-010 — INTERACTION 5.9: OpenAI-szándékfordítás élő teszt

**Dátum:** 2026-07-26
**Platform:** macOS
**Felület:** Local Web UI
**Provider / modell:** OpenAI / `gpt-5.6-luna`
**Adatútvonal:** explicit jóváhagyással távoli; csak a felhasználói mondat

### Eredmény

Sikeres volt a nyelvi provider két eltérő hétköznapi kérésének biztonságos
fordítása:

1. „Szia! Kérlek nyisd meg az ALL-is-One mappát.” → Finder-jelöltek.
   Három találat miatt az ALL-is-One választást kért. Egy kiválasztott Finder
   gomb megnyomására a jóváhagyott macOS-művelet láthatóan elindult.
2. „Most nyisd meg VS Code-ban az ALL-is-One projektet.” → VS Code-os
   projektjelöltek. Három találat miatt a rendszer nem találgatott.

### Felismerés

A nyelvi modellnek nem kell minden magyar szóragozási vagy mondatszerkezeti
változatot előre programozni. A feladata csak a szűk, strukturált jelentés
átadása. A Core viszont minden alkalommal helyben ellenőrzi a valós célokat,
és kizárólag ezekből épít látható végrehajtást.

## UT-011 — Context Passport és hasonlósági visszakérdezés

**Dátum:** 2026-07-26
**Platform:** macOS
**Felület:** Local Web UI
**Provider / modell:** OpenAI / `gpt-5.6-luna` az AI-beszélgetési résznél

### Eredmény

1. A felhasználó bemutatkozott, majd az ALL-is-One szerepéről kérdezett. A
   modell helyesen jelezte, hogy ő az OpenAI nyelvi szolgáltatója, míg az
   ALL-is-One Core kezeli az identitást, szabályokat, jóváhagyásokat és a
   helyi kanonikus állapotot. A válasz egyértelműen jelezte a távoli adatutat,
   a nem megosztott memóriát és munkaterületet, valamint azt, hogy egy
   modellválasz nem hajthat végre helyi műveletet.
2. A felhasználó ezt írta: `nyisd meg az ALL-is-One_projct mappát`.
   Pontos találat helyett három, ténylegesen létező, hasonló helyi mappa
   jelent meg. A rendszer világosan visszakérdezett, nem nyitott meg semmit,
   és minden választási gomb külön, látható Finder-művelet maradt.

### Felismerés

A természetes használathoz nem kell minden elírást vagy nyelvtani alakot
előre felsorolni. A Core a Platform által feltárt valós jelöltekből adhat
korlátozott, helyi hasonlósági javaslatot; a felhasználó dönt a pontos célról.
Ez nem AI-alapú fájlnév-kitalálás és nem automatikus végrehajtás.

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

## UT-012 — INTERACTION 5.10: rövid helyi hivatkozás és fejlesztési határ

**Dátum:** 2026-07-26
**Platform:** macOS
**Felület:** loopbackes Local Web UI
**Adatútvonal:** a helyi mappa- és projektkereséshez nincs AI- vagy távoli
adatküldés

### Eredmény

A Web UI ugyanazon böngésző-munkamenetben megtarthatja a legutóbbi, a
felhasználó által kimondott erőforrásnevet. Emiatt a korábbi
`ALL-is-One_Project` keresés után az „És ezt nyisd meg VS Code-ban”, illetve
az „Inkább a Finderben” kérés új, helyi Platform Discovery keresést indíthat.
Az útvonal, a találat, a kattintott választás és a műveleti engedély nem kerül
megőrzésre vagy újrafelhasználásra. Más Interaction forrás sem veheti át ezt a
helyi hivatkozást.

A provider–modell választó böngészőnkénti alapbeállításként megmarad, de a
távoli adatküldés jóváhagyása ettől külön áll.

### Felismerés és döntés

A természetes nyelv teljes lefedése nem produktív, ha minden új szórendet vagy
fordulatot külön, szabályalapú mintával vezetünk be. A jelenlegi alap csak a
biztonságos helyi hivatkozás működését igazolja. A szélesebb, beszélgetésből
értelmezett műveleti szándék későbbi munka: Context, Policy és a döntési lánc
felelősségeinek érettebb alapjára vár. Az INTERACTION 5.10 ezen a ponton
tudatosan elhalasztott.

## UT-013 — INTERACTION 5.49: élő operációs monitor-pillanatkép

**Állapot:** `HALASZTOTT`
**Rögzítés dátuma:** 2026-08-13
**Tervezett platform:** macOS
**Tervezett felület:** a Dashboard funkcionálisan kész, személyes tesztre
kijelölt verziója
**Személyes teszt:** még nem történt meg
**Personal Acceptance Registry:** nem rögzíthető eredmény a próba lezárásáig

### Halasztási döntés

A technikai implementáció és az automatizált regresszió elkészült, de Gábor
döntése alapján a személyes próbát most nem végezzük el. A teszt csak a
Dashboard kész, személyes használatra kijelölt változatán futtatható, hogy az
elfogadás a tényleges végfelület használhatóságáról és ne egy átmeneti
Presentation-állapotról szóljon.

### Tesztcél

Annak személyes igazolása, hogy a Monitorok ablak és a statikus Dashboard-sáv
valós, friss, forrásjelölt és tartalommentes gépállapotot mutat, valamint a
nem elérhető platformadatokat őszintén `Ismeretlen` állapotként jelöli.

### Előfeltételek

1. A Dashboard-verzió funkcionálisan lezárt és személyes tesztre kijelölt.
2. Az Alpha buildazonosító és a forrásrevízió rögzíthető.
3. A Core, a Platform Adapter és a Dashboard ugyanabban az Alpha runtime-ban
   fut.
4. A Monitorok felület nem PREVIEW-fixture-ből dolgozik.

### Tervezett személyes próba

1. Indítás után ellenőrizni kell a CPU, memória, tárhely, hálózat,
   akkumulátor, hőmérséklet és folyamatszám megjelenését.
2. Egy rövid, biztonságos helyi terheléssel láthatóvá kell tenni a CPU-érték
   változását a legfeljebb tíz másodperces frissítési ciklusban.
3. Ki-, majd vissza kell csatlakoztatni a töltőt, és ellenőrizni kell az
   akkumulátor töltési állapotának követését.
4. A tárhely- és memóriaértéket össze kell vetni a macOS által mutatott
   állapottal; kisebb mérési eltérés elfogadható, kitalált érték nem.
5. A platformon nem hozzáférhető hőmérséklet- vagy folyamatszámmérésnek
   `Ismeretlen` állapotban kell maradnia.
6. Ellenőrizni kell a látható forrást és frissítési időt, valamint azt, hogy
   nincs folyamatnév, hálózati cím, fájlútvonal vagy személyes tartalom.
7. Újraindítás után sem jelenhet meg korábbi mérés élő adatként; historikus
   telemetria ebben a képességben nem készülhet.

### Elfogadási feltételek

- valós változásra a felület érthetően és ésszerű időn belül reagál;
- az élő és az ismeretlen állapot nem téveszthető össze;
- nincs szimulált vagy statikus monitorérték élőként megjelölve;
- a fő Dashboard és a Monitorok ablak ugyanazt a Core-forrást követi;
- a megjelenítés olvasható, magyar és a kész Dashboard témájába illeszkedik;
- érzékeny rendszer- vagy felhasználói payload nem jelenik meg.

### Eredmény

**Nincs még eredmény.** A rekordot a kész Dashboardon végzett személyes próba
után ugyanitt kell kiegészíteni a buildazonosítóval, konfigurációval,
megfigyelésekkel, hibákkal és Gábor végleges elfogadási döntésével.

## UT-014 — Hangkommunikáció csiszolása és természetes beszélgetési élmény

**Állapot:** `HALASZTOTT`
**Rögzítés dátuma:** 2026-08-13
**Tervezett platform:** elsőként macOS, később Windows és Linux paritás
**Tervezett felület:** kész Dashboard és Widget kommunikációs felülete
**Személyes teszt:** a korábbi próbák működő bemenetet és hangválaszt
igazoltak, de végleges minőségi acceptance még nem történt
**Personal Acceptance Registry:** nem rögzíthető végleges elfogadás a teljes
próba lezárásáig

### Rögzített jelenlegi tapasztalatok

- A diktálás képes volt felismert szöveget a beszélgetésbe tenni.
- A Core és az AI-provider közös válaszlánca működött.
- A kiválasztott helyi Berta hang elindult és hallható volt.
- A hangválasz több próbában késve, körülbelül 4–8 másodperc után indult.
- Egyes hosszabb felolvasások megszakadtak.
- Beszélgetés módban a válasz nem minden esetben indult el automatikusan
  hangként.
- A hang természetessége még felolvasásszerű és élettelenebb a kívánt
  beszélgetési élménynél.
- A felületnek egyértelműen jeleznie kell a hallgatás, felismerés,
  értelmezés, válaszkészítés, beszéd és szünet állapotát.

Ezek tapasztalati megfigyelések és fejlesztési bemenetek, nem végleges
elfogadási eredmények.

### Fejlesztési cél

Olyan folyamatos hangkommunikáció, amelynél a felhasználó természetesen
beszélhet az ALL-is-One-nal, látja az átmeneti átiratot és a rendszer
állapotát, a válasz pedig külön gombnyomás nélkül, a mentett beszédprofil
szerint hangosan megszólal. A rendszer saját hangját nem hallhatja vissza új
utasításként, a mikrofon pedig csak a felolvasás biztonságos befejezése után
kapcsolhat vissza.

### Kötelezően vizsgálandó területek

1. **Bemenet:** stabil mikrofonindítás, magyar felismerés, rész- és végleges
   átirat, hallható mondatvesztés nélkül.
2. **Állapotjelzés:** `Hallgat`, `Felismer`, `Értelmez`, `Választ készít`,
   `Beszél`, `Szünetel` és `Leállítva` állapot olvashatóan és vizuálisan.
3. **Automatikus hangválasz:** Beszélgetés módra váltás után ez legyen a
   munkamenet alapértelmezett, már engedélyezett kimenete; ne kérjen minden
   válasznál új jóváhagyást.
4. **Késleltetés:** külön mérni kell a mondat végétől az átiratig, a Core/AI
   válaszig és az első hallható hangig eltelt időt.
5. **Folyamatosság:** rövid és hosszú válasz sem szakadhat meg indokolatlanul;
   hiba esetén legyen látható ok és újrapróbálási lehetőség.
6. **Megszakíthatóság:** a felhasználó beszéde vagy a látható leállítási gomb
   azonnal megszakíthatja a felolvasást, majd szabályosan visszaadhatja a
   mikrofont.
7. **Hangprofil:** Berta és más telepített helyi hangok listája, mintája,
   nyelve, sebessége, hangmagassága és hangereje menthető és újraindítás után
   is megmarad.
8. **Természetesség:** mondattagolás, szünetek, hangsúly és beszédtempó ne
   technikai felolvasásnak, hanem érthető beszélgetési válasznak hasson.
9. **Biztonság:** nincs háttérhallgatás, hangfájl- vagy tartós átirattárolás;
   a távoli providerhez csak a látható, engedélyezett session adatútján kerül
   szöveg.
10. **Csatornaparitás:** Dashboard és Widget ugyanazt a Core-munkamenetet,
    hangprofilt és állapotgépet használja, kettős mikrofonindítás nélkül.

### Elfogadási feltételek

- legalább tízperces, természetes magyar beszélgetés megszakadás nélkül;
- a felismert szöveg látható és szükség esetén javítható;
- Beszélgetés módban minden megfelelő rendszer- vagy AI-válasz automatikusan
  megszólal;
- a válaszindítás késleltetése személyesen elfogadható és dokumentált;
- a felhasználó bármikor megszakíthatja vagy leállíthatja a hangmunkamenetet;
- a rendszer nem értelmezi saját hangját felhasználói utasításként;
- a kiválasztott hang és beállításai újraindítás után megmaradnak;
- a Dashboard állapotjelzése végig megfelel a tényleges hangláncnak;
- a felhasználó a hangot és a teljes beszélgetési élményt személyesen
  elfogadhatónak minősíti.

### Eredmény

**Nincs még végleges eredmény.** A kész Dashboardon végzett próba után itt
kell rögzíteni a buildet, hangprofilt, mért késleltetéseket, megszakadásokat,
felismerési hibákat, személyes természetességi értékelést és a végleges
elfogadási döntést.

## UT-015 — INTERACTION 5.50: működési képességállapot érthetősége

**Állapot:** `HALASZTOTT`
**Rögzítés dátuma:** 2026-08-13
**Tervezett platform:** macOS; később Windows és Linux paritás
**Tervezett felület:** a Dashboard kész, személyes tesztre kijelölt
Képességek ablaka
**Személyes teszt:** még nem történt meg

### Tesztcél

Személyesen igazolni, hogy Gábor technikai háttértudás nélkül meg tudja
állapítani: mit lehet most kérni az ALL-is-One-tól, mihez kell Core-
jóváhagyás, mihez hiányzik OS-engedély vagy beállítás, mi blokkolt, mi csak
tervezett, és mi tartozik másik platform adapteréhez.

### Tervezett próba és elfogadási kapu

1. Ellenőrizni kell egy elérhető runtime-képességet, egy jóváhagyással
   kérhető macOS-integrációt, egy hiányzó OS-engedélyes képességet, egy
   integrált, de nem operatív termékképességet és egy tervezett elemet.
2. A részletekben látszódjon az adapter, függőség, jóváhagyási és OS-
   engedélyigény, readiness, evidence státusz és forrás.
3. Valós OS-engedélyváltozás után a friss állapot kövesse a platform tényét.
4. Más platform integrációja nem jelenhet meg helyben használhatóként.
5. A lista read-only marad; tényleges kérés csak a Core review-láncon mehet.
6. Nem jelenhet meg érzékeny útvonal, credential, alkalmazáskatalógus vagy
   más platformpayload.
7. Az `implemented` vagy `integrated` nem jelenthet automatikusan
   „használható most” állapotot, és a személyes evidence külön látszódjon.

### Eredmény

**Nincs még eredmény.** A kész Dashboardon futó próba után itt kell rögzíteni
a buildet, képernyőképet, félreérthető állapotokat, javításokat és Gábor
végleges személyes elfogadási döntését.
