# Alíz — az új Developer Alpha célja és elfogadási kapui

**Döntés:** felhasználói iránypontosítás, 2026-10-13.
**Állapot:** kijelölt cél; még nem elfogadott működés, nem fejlesztésindítás.

Az új Developer Alpha a **determinisztikusan szabályozott, Guard Dog által
felügyelt írásos és hangos kommunikáció, majd az ezen keresztül végzett
Hermes/OpenClaw-delegáció** a Macen. Alíz saját identitása, nyelvi és
kognitív felelőssége, tudása és memóriája megmarad; a végső döntési és
jogosultsági határ a Core–Policy–Alkotmány.

Ez váltja fel a régi Developer Alpha munkasorrendjét. A meglevő natív
képességek és elfogadási bizonyítékok megmaradnak a saját hatókörükben.
A műszaki ágak az [Alíz-munkafában](ALIZ_WORK_TREE.md), a sorrend és
függőségek az [aktuális sprintindexben](WORKSTREAM_AND_SPRINT_INDEX.md) vannak.

## Mit jelent itt a determinisztikus kontroll?

Azonos explicit bemenet, rögzített szabályverzió és azonos releváns állapot
esetén a kapuk azonos engedélyezési vagy tiltási döntést adjanak. A hiányzó,
érvénytelen vagy bizonytalan adat előre meghatározott korlátozást,
visszakérdezést vagy ellenőrzött fallbackot váltson ki. Az állapot, verzió,
döntés és indok visszakereshető legyen.

Az LLM szabad szövege és egy külső runtime környezeti eredménye ettől még
nem determinisztikus és nem bizonyítottan helyes. Ezek ellenőrizendő
bemenetek. A provider nem adhat önmagának jogosultságot; egy tőle kapott
„sikeres” vagy „azonos jelentésű” jelzés nem elegendő bizonyíték.

## Kötelező Alpha-kapuk

Az alábbiak elfogadási követelmények. A jelenlegi kód csak egy részüket fedi le.

| Kapu | Ellenőrizendő eredmény | Mai helyzet |
| --- | --- | --- |
| Identitás és authority | Provider/runtime cseréjénél ugyanaz az ellenőrzött Alíz- és owner-kötés marad; minden döntés/engedély/kanonikus írás a Core kapuján halad át. | Identitás/governance keret és Core-bekötés létezik; teljes termékút nincs elfogadva. |
| Írás és hang | Szöveg és végleges ASR azonos párbeszédúton halad; partial nem indít feladatot; megszakítás, hiba és bizonytalanság látható; a kiadott beszéd és szöveg ugyanahhoz az elfogadott válaszhoz kötött. | Közös szolgáltatás/gateway megírva; teljes Dashboard/natív audio bekötés és személyes próba hiányzik. |
| Ellenőrzött értelmezés és válasz | Forrás/request/model kötés, szigorú séma, választerv és jelentésellenőrzési szabály; eltéréskor blokkolás vagy igazolt fallback, csendes állításmódosítás nélkül. | Strukturált híd/MeaningDiff/fallback létezik. Teljes szabad szöveges szemantikai ellenőrzés és természetes magyar realizáció nincs igazolva. |
| Látható API-használat | Küldés előtt látható kérés és adattovábbítási jóváhagyás; kérés/válasz/hiba/költségkorlát nyomon követhető. Offline tesztből nem lehet háttér API-hívás. | Előkészítő adapter nem küld; teljes UI-út külön audit és elfogadás tárgya. |
| Guard Dog | Explicit ellenőrzött konfiguráció; integritási eltérés vagy felügyeleti hiba korlátozza az új kommunikációt és delegációt; incidens látható. Nincs automatikus feloldás. | Fájlhash/heartbeat worker és Core-retesz megírva; nem teljes OS-monitor. Tartós incidens utáni recovery/restart hibás. |
| Helyreállítás | Tulajdonosi magas hitelesítés, trusted device, változatlan pinek és explicit review után rendezett recovery. Régi engedély nem éled újra. | Keret létezik; a dokumentált újraindítási hiba miatt a teljes kapu nyitott. |
| Delegációs szerződés | Alíz érthetően megmutatja, mit ad át melyik runtime-nak; konkrét feladat/scope/adat/erőforrás/időkorlát és szükséges jóváhagyás. Nincs authority-átruházás. | Bounded szerződések és tervezési állapot léteznek; Hermes és OpenClaw letiltott. |
| Runtime-korlátozás | A backend csak a jóváhagyott képességet használhatja. Tiltott művelet, scope-eltérés, timeout, megszakítás és Guard Dog restricted esetén biztonságos reakció; már futó feladat sorsa is igazolt. | Valódi backendre nincs ilyen bizonyíték. Az aktuális Guard Dog önmagában nem garantál külső folyamat- vagy OS-műveletleállítást. |
| Eredmény és audit | Delegált eredmény kötése a feladathoz; ellenőrzés, hiba/részleges állapot és forrás feltüntetése. Nem ellenőrzött receipt nem jelenhet meg bizonyított sikerként. | Strukturális verifier keret van; külső backenddel végigpróba nincs. |
| Hermes és OpenClaw külön | Licenc/supply-chain audit, kijelölt minimális képességkészlet, külön adapterteszt és negatív esetek mindkét runtime-nál. Egyik eredménye nem igazolja a másikat. | Mindkettő csatlakozóhely és tiltott runtime. Az első delegációs feladatok és képességlista még kijelölendők. |
| Követhetőség és Mac-életciklus | Dashboardon követhető státusz/teszt/delegáció; ellenőrzött start/stop, hiba, helyreállítás, adatok védelme és a ténylegesen átadott futtatási csomag ellenőrzése. | Státuszmodell és régi infrastruktúra van; új Alpha UI/build/személyes elfogadás nincs. |

## Hatókör és halasztott részek

- A kommunikáció igazolt elfogadása megelőzi a runtime-delegáció aktiválását.
- A meglévő OpenAI kapcsolat használható; éles próba kizárólag látható, külön engedélyezett kérésként történhet.
- Saját neurális háló nem Alpha-feltétel. Erőforrás, tanítás, adatlicenc és értékelés később egyeztetendő.
- A teljes 00–18 tananyag nem Alpha-feltétel. Az adott kommunikációs és delegációs körhöz szükséges tudásminimumot, licenceket és kompetenciát viszont igazolni kell.
- Általános intelligencia, tetszőleges feladatvégrehajtás, többplatformos paritás, piactér és publikus kiadás nem következik ebből az Alphából.
- A 749 követelménycsalád teljes újraauditja és az összes hosszú távú követelmény teljesítése külön lefedettségi feladat; az Alpha elfogadása nem a teljes dokumentumcsomag készre jelentése.

## Jelenlegi bizonyíték és következő lépés

A meglévő keret 2026-10-13-i célzott offline futása **313 sikeres, 3 hibás**
tesztet adott. A két Guard Doghoz kapcsolódó és az egy provideradat-kezelési
hiba szerepel a [tesztjegyzékben](ALIZ_DEFERRED_TESTS_2026-10-08.md).
A futás nem tartalmazott éles API-t, audioeszközt vagy Hermes/OpenClaw-t.

Most a cél és a munkafa rendezése történik. A következő külön fejlesztési
körben az M1 alapkaput kell lezárni, majd M2 kommunikáció, M3 delegáció,
végül M4 Alpha-elfogadás következhet. A kapuk konkrét próbaeredménnyel
zárhatók le; a „kód megírva” vagy a mappa megléte nem elég.
