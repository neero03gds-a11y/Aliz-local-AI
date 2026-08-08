# Living Mind / Neural View terv

**Dátum:** 2026-08-08

**Állapot:** ⏳ Planned adat- és prototípusirány; a teljes vizuális rendszer
nem előzheti meg a személyesen használható Developer Alphát

**Kapcsolódó alap:** `COGNITION 20.30 — Capability and Knowledge Graph Contract`

## Cél

A Living Mind az ALL-is-One önleíró, folyamatosan újraépíthető vizuális
rendszerképe. Nem klasszikus neurális háló, nem a Core másolata és nem puszta
dekoráció. A felhasználó programozás nélkül megértheti belőle:

- miből áll a rendszer;
- milyen bizonyított képességei vannak;
- milyen tudásterületeket és forrásokat ismer;
- milyen memóriarétegeket kezel;
- mely platformokhoz, eszközökhöz és AI-providerekhez kapcsolódik;
- min dolgozik, hol vár jóváhagyásra, és hol van hiba vagy korlátozás.

A Living Mind külön, választható rendszerismereti nézet. Nem váltja le a
Developer Alpha egyszerű, napi használatra szolgáló segítő Dashboard-témáját.

## Kötelező architektúra

```text
Core Registry és hiteles domain-nyilvántartások
        ↓
verziózott System Graph snapshot
        ↓
verziózott, sorrendezett Event Bus
        ↓
Living Mind read-only view model
        ↓
Living Mind Renderer
```

### 1. Core Registry / System Graph

Az igazságforrás a Core és annak ellenőrzött domain-nyilvántartásai. Az első
alap a meglévő, determinisztikus és payloadmentes
`capability_knowledge_graph_snapshot.v1`.

Megjeleníthető fő területek:

- Core és alkotmányos rendszerterületek;
- Agentek, ha valódi Agent Runtime és regisztrált példány létezik;
- Skills és Capability Catalog;
- Knowledge területek, klaszterek és forrásmetaadatok;
- Memory-rétegek és tartalommentes életciklus-metaadatok;
- helyi és távoli AI-providerek és modellek;
- platformok, példányok és párosított eszközök;
- feladatok, jóváhagyások, hibák és korlátozott kapcsolatok.

Nem implementált elem csak `planned` vagy `unsupported` állapotban jelenhet
meg. PREVIEW-fixture nem keverhető élő Core-adattal.

### 2. Event Bus

Az indulási snapshot után az Event Bus részfrissítést közölhet. Minimum
eseménycsaládok:

```text
component.registered / updated / retired
relationship.created / removed
task.started / completed / failed
approval.requested / resolved
knowledge.imported / source_updated
device.connected / disconnected
provider.available / unavailable
error.raised / resolved
```

Minden esemény rendelkezik:

- séma-verzióval;
- monoton sorrend- vagy streamazonosítóval;
- kibocsátási idővel és eredettel;
- az érintett elem stabil azonosítójával;
- payloadminimalizált változásleírással.

Hiányzó vagy sorrenden kívüli eseménynél a Renderer nem találgat: új teljes
snapshotot kér. Eltávolításkor auditálható `retired`/tombstone állapot előzi
meg a vizuális eltűnést.

### 3. Living Mind Renderer

A Renderer nem tart üzleti logikát és nem tárol kanonikus rendszerállapotot.
Újraindítás után a Core snapshotjából teljesen újraépíthető. Kereshet,
szűrhet, kiemelhet és részletes adatlapot nyithat, de közvetlenül nem írhatja
a Core-t.

A felületen kezdeményezett átnevezés, csoportosítás vagy más módosítás külön
Core API-n, Policy-n, review-n és szükség szerinti jóváhagyáson halad át.

## Metaadat-szerződés

Egy megjelenített elem legalább az alábbi, jogosultság szerint szűrt
metaadatokat kaphatja:

- stabil technikai azonosító;
- lokalizálható megjelenítési név;
- típus és rövid leírás;
- életciklus- és működési állapot;
- eredet és truth-status;
- kapcsolatok és függőségek;
- szükséges capability, jogosultság és kockázati osztály;
- adat-, tudás- vagy konfigurációforrás;
- létrehozás, módosítás és utolsó aktivitás ideje;
- valós, forrásjelölt erőforrás-mérés, ahol elérhető.

Hiányzó mérés `unknown`; nem helyettesíthető szimulált értékkel. Érzékeny
Knowledge-, Memory-, beszélgetés- vagy feladatpayload nem kerülhet a gráfba.

A technikai nevet a Core determinisztikusan képezi. AI-provider embernek
szánt nevet vagy leírást csak javasolhat; a javaslat nem lesz automatikusan
kanonikus.

## Tudás, memória és képesség szétválasztása

- **Skill/Capability:** mit képes ellenőrzött szerződés szerint megtenni a
  rendszer.
- **Knowledge:** miről, milyen forrásból és milyen bizonyossággal rendelkezik
  információval.
- **Memory:** mit őrzött meg a közös működésből, milyen jogalappal és
  életciklussal.

A Knowledge hierarchikus: terület → klaszter → forrás/dokumentum → csak külön
megnyitáskor részlet. Egy mondat vagy memóriabejegyzés nem válik automatikusan
önálló vizuális csomóponttá.

## Vizuális és interakciós elv

Az egyedi megjelenés kozmikus–organikus rendszerképet használhat:

- Core: pulzáló kék–arany fénymag;
- Agent: önálló intelligenciasziget;
- Skill: kristályos ág vagy kibomló struktúra;
- Knowledge: klaszterezett tudásmező;
- Memory: időbeli fényfonal;
- Platform/eszköz: stabil távoli objektum;
- feladat: irányított fényimpulzus;
- jóváhagyás: várakozó fénykapu;
- hiba: megszakadt vagy torzult kapcsolat.

A fő elemek neve látható, az alárendelt részletek zoomra, rámutatásra,
kattintásra vagy keresésre jelennek meg. Kötelező a keresés, típus- és
állapotszűrés, komponens-adatlap, billentyűzetes használat, magas kontraszt,
csökkentett mozgás és teljesen kikapcsolható animáció.

Első technikai cél M1 Macen 50–200 valós komponens, könnyű dekoratív
részecskékkel. A determinisztikus elrendezés és olvashatóság fontosabb, mint a
folyamatos force-szimuláció.

## Hang és későbbi térbeli interakció

Az első verzió egérrel, trackpaddel, kereséssel és kattintással használható.
A későbbi hangutasítás ugyanazt az Interaction-szerződést használja, mint a
Dashboard többi része: elemet kereshet, kiemelhet vagy adatlapot nyithat, de
nem kerülheti meg a Core döntési láncát.

Kameraalapú kézgesztus, AR/VR és Vision Pro jellegű használat csak későbbi
Research. Kamerafeldolgozás alapértelmezetten helyi, explicit engedélyű és
láthatóan aktív lehet.

## Biztonsági határ

- A vizualizáció nem módosítja közvetlenül a Core állapotát.
- Az automatikus felismerés és megjelenítés nem jelent automatikus aktiválást.
- Új Skill, Agent, tudásforrás, eszköz vagy provider a saját regisztrációs,
  Trust-, Policy- és jóváhagyási szabályai szerint válhat aktívvá.
- A nézet csak a megtekintő jogosultságának megfelelő metaadatot kapja.
- A távoli vagy mobil Living Mind nézet külön Remote Access és eszköz-
  hitelesítési kaput igényel.
- A vizuális állapot nem bizonyíték; a Core által aláírt/azonosított snapshot
  és esemény eredete az ellenőrizhető forrás.

## Fejlesztési lépcsők

| Lépés | Cél | Kapu |
| --- | --- | --- |
| `LM.1` | A 20.30 gráfséma kibővítése Knowledge-, Memory-, Platform-, Task- és Approval-metaadatokkal | payload- és jogosultságaudit |
| `LM.2` | Determinisztikus teljes snapshot és validátor | stabil schema/version és tesztek |
| `LM.3` | Read-only 2D/egyszerű 3D technikai prototípus | keresés, szűrés, adatlap |
| `LM.4` | M1 teljesítmény- és akadálymentességi baseline | 50–200 valós elem |
| `LM.5` | Verziózott Event Bus és snapshot-resync | sorrend-, replay- és hibateszt |
| `LM.6` | Organikus vizuális nyelv és állapotanimáció | valós/preview szétválasztás |
| `LM.7` | Hangalapú keresés és navigáció | közös Interaction Contract |
| `LM.8` | Kód nélküli, Core-reviewzott nézetbeállítások | nincs közvetlen Core-írás |
| `LM.9` | Gesztus/AR/VR kutatás | külön privacy és platformengedély |

## Első prototípus elfogadási kapuja

1. A háló teljesen a Core snapshotból épül fel.
2. Nincs kézzel beégetett aktív Agent, Skill vagy rendszerállapot.
3. A típus, állapot, eredet és kapcsolat szűrhető.
4. Minden elemhez megnyitható payloadmentes adatlap.
5. Snapshotismétlés azonos bemenetből determinisztikus eredményt ad.
6. Ismeretlen adat őszintén `unknown`.
7. A nézet nem rendelkezik aktiválási, telepítési vagy végrehajtási joggal.
8. M1 Macen teljesíti a rögzített frame-, memória- és interakciós baseline-t.
9. Billentyűzettel és reduced-motion módban használható.
10. Rendererhiba nem befolyásolja a Core vagy a Developer Alpha működését.

## Prioritási döntés

Most fejleszthető a Core Registry/System Graph sémája és a könnyű technikai
prototípus. A teljes ikonikus 3D megjelenés, Event Bus és térbeli interakció
nem blokkolhatja:

1. a mindennap használható macOS Developer Alphát;
2. a Windows/Linux platformparitást;
3. a hitelesített frissítési és rollback-alapot.
