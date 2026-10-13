# Alíz — aktuális munkaszakasz- és sprintindex

**Frissítve:** 2026-10-13. **Forrásállapot:** `75e51be0`, a Macen kialakított Alíz-keret.
**Mostani munka:** dokumentációs egységesítés. Fejlesztési sprint nem indult.

Az új Developer Alpha célja a **determinisztikus szabályokkal és Guard Doggal
kontrollált kommunikáció, majd Hermes/OpenClaw-delegáció**. A pontos,
ellenőrizhető feltételek az [új Alpha-baseline-ban](ALIZ_DEVELOPER_ALPHA_BASELINE.md)
szerepelnek. A saját neurális háló nem belépési feltétel; a meglévő felhős
út használható a Core kapuin át. A teljes tananyag feltöltése külön ág.

Az aktuális működési és fizikai modultérkép az [Alíz-munkafa](ALIZ_WORK_TREE.md).
A [korábbi sprintindex](WORKSTREAM_AND_SPRINT_INDEX_DEVELOPER_ALPHA_ARCHIVE.md)
változatlan történeti törzsként megmaradt. A régi sprintszámok nem az új fa
sorrendjét vagy készültségét jelölik.

## Nyilvántartási szabály

Az A01–A09 azonosítók a munkafa felelősségi ágai. Az alábbi ALIZ-M jelölések
az új irány mérföldkövei; nem új könyvtárnevek és nem megnyitott fejlesztési
felhatalmazások. Azonosítójuk nem örökli a régi Alpha A0–A7 vagy 3.x státuszait.

- **Rögzített:** dokumentált és Gitben megőrzött forrásállapot.
- **Keret megírva / részleges:** van kód és bekötés, a teljes kapu nincs elfogadva.
- **Nyitott:** konkrét hiány, hiba vagy hiányzó elfogadási bizonyíték.
- **Későbbi / tiltott:** nem aktivált futtatás vagy külön döntésre váró ág.
- **Elfogadott:** csak az adott kapura, megnevezett technikai és szükség esetén személyes bizonyítékkal használható.

A kód megléte, az offline teszt, a látható felhasználói próba és a kiadás
négy eltérő bizonyítékszint. Jelenleg nincs teljesen elfogadott új Developer Alpha.

## Új mérföldkövek és lezárási feltételek

| Azonosító | Ág / cél | Jelenlegi állapot | Függőség és lezáráshoz szükséges eredmény |
| --- | --- | --- | --- |
| ALIZ-M0 | A01–A09: Mac/Git forrás és dokumentáció egységesítése | A forrás beemelve `75e51be0`; a munkafa és sprintindex ebben a dokumentációs körben rendezve. | A régi és új irány egyértelmű elválasztása, tényleges fájlhelyek, hiányok és bizonyítékok nyilvántartása. Nem termékelfogadás. |
| ALIZ-M1 | A01–A03: bizalmi és Core-alap elfogadása | Keret megírva; három offline hiba nyitott. | M0 után a hibák külön javítási köre; Core lifecycle/authority, explicit alkotmánykötés, Guard Dog restricted/recovery és provideradat-elutasítás igazolása. |
| ALIZ-M2 | A03–A05 + A09: ellenőrzött írásos és hangos kommunikáció | Pipeline, providerhíd, közös kommunikáció és strukturált MeaningDiff megírva; UI/natív végpontok részlegesek. | M1 után látható szöveg/ASR/értelmezés/válasz/TTS út; bizonytalanság és javítás; közös memória-scope; Guard Dog korlátozás; választerv és ellenőrzött kimenet. Külön offline és engedélyezett éles próba. |
| ALIZ-M3 | A08 + A02: kontrollált Hermes/OpenClaw-delegáció | Szerződés és planning keret megírva; mindkét adapter tiltott, valódi backend nincs. | M2 kommunikációs elfogadása után adapterenként licenc/supply-chain és capability audit, scope/budget/timeout/cancel, Core-jóváhagyás, ellenőrzött végrehajtás és eredmény, Guard Dog korlátozási út. A pontos delegálható képességek még kijelölendők. |
| ALIZ-M4 | A01–A09: új Developer Alpha elfogadása a Macen | Nyitott; nincs új runtime-, személyes vagy csomagelfogadás. | M1–M3 és az [Alpha-kapuk](ALIZ_DEVELOPER_ALPHA_BASELINE.md) igazolt teljesítése. Indítás, kommunikáció, jóváhagyott delegáció, eredmény, korlátozás/recovery és leállítás végigkövethető. Az éles próba nem indul ettől a tervtől. |
| ALIZ-K | A02 + A06: licencellenőrzött tudás és tanítás | Fogadókeret és curriculum megírva; teljes tananyag/licencaudit/import nincs. | Forrás/verzió/hash/használati cél → eredeti licencellenőrzés → staging → validation/review → Core-kanonizálás → kompetenciabizonyíték. Az Alphához szükséges minimum külön kijelölendő; a teljes curriculum nem M4 előfeltétel. |
| ALIZ-N | A07: saját neurális háló | Előkészítési keret; infer tiltott. | Külön erőforrás-, architektúra-, adatlicenc-, tanítási és értékelési döntés. Magyar, majd többnyelvű értelmezés; Core authority nem változik. Nem feltétele M2/M3/M4-nek. |
| ALIZ-X | A09: további platformok, trust/distribution/commerce és publikálás | Korábbi alapok és jövőbeli tervek; most nem megnyitott munka. | Külön hatókör és bizonyíték kell. A Mac Alpha elfogadása nem Windows/Linux vagy publikus release elfogadása. |

## A jelenlegi négy bekötési lépés helye

| Meglévő lépés | Új ág / mérföldkő | Státusz és bizonyíték |
| --- | --- | --- |
| 1. Strukturált API-válasz → nyelvi pipeline | A03 / M1–M2 | Explicit prepare/consume bekötés K; nagy egész confidence elutasítása hibás. Nincs automatikus API-hívás. |
| 2. Írás/hang/párbeszéd/memória közös út | A04–A05 / M2 | Kommunikációs szolgáltatás és gateway K; teljes Dashboard/natív audio út H. |
| 3. Külön Guard Dog → Core | A02 / M1, M2, M3 | Worker/bridge/retesz/recovery kód K; tartós incidens utáni újraindítás és hibaüzenet-kontraktus nyitott. Nem teljes OS-végrehajtásfigyelő. |
| 4. MeaningDiff és Core-felelősségek kiemelése | A01/A04/A05 / M1–M2 | Strukturált jelentésvizsgálat, fallback és facade-ok K/R; teljes szabad szöveges ellenőrzés és teljes Thin Core-költözés nincs. Az Alpha konkrét útjának biztonságát külön kell igazolni. |

Bizonyíték: [implementációs napló](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md),
[313 sikeres / 3 hibás offline teszt](ALIZ_INTEGRATION_VALIDATION_2026-10-13.json).
A részletes tesztterv és a három pontos hibás teszt:
[halasztott ellenőrzések](ALIZ_DEFERRED_TESTS_2026-10-08.md).

## Függőségi sorrend

```text
M0 meglévő forrás + aktuális dokumentáció
 └─ M1 authority / Guard Dog / ismert hibák elfogadása
     └─ M2 látható, kontrollált írásos és hangos kommunikáció
         └─ M3 Hermes és OpenClaw delegáció adapterenkénti elfogadása
             └─ M4 új Developer Alpha a Macen

K  tudás/licenc/tanítás: külön szakaszokban, az érintett termékút igénye szerint
N  saját háló: későbbi, erőforráshoz kötött; nem blokkolja a felhős Alpha-utat
X  több platform és további termékágak: külön későbbi döntés
```

Az M3-ba való továbblépés feltétele az M2 elfogadása. Az Alpha köréhez
szükséges tudás- és képességlista az elfogadási csomag része; nem
állítható általános nyelvi vagy tetszőleges feladatvégrehajtási készség.

## Régi azonosítók megfeleltetése

Ez történeti keresőkulcs, nem automatikus egy-az-egyben migráció vagy újratesztelés.
A teljes régi sorlista az [archív indexben](WORKSTREAM_AND_SPRINT_INDEX_DEVELOPER_ALPHA_ARCHIVE.md) marad.

| Korábbi ág | Mai szerep |
| --- | --- |
| ENGINE 2.x, CORE 3.x, POLICY 10.x, SECURITY 4.x | A01–A02 döntési/életciklus/biztonsági alap; A09 üzemeltetés. A korábbi teljes Core-felelősség több mai domainre oszlik. |
| INTERACTION 5.x, AI 6.x, CONTEXT 8.x | A03–A04 értelmezési és kommunikációs út; A05 scope/context; A09 felület. A provider nem Alíz identitása vagy authorityja. |
| MEMORY 9.x, COGNITION 20.x, KNOWLEDGE 21.x | A05–A06 és A01 fejlődő önkép. A régi implementáció megmarad; az új kapcsolatok elfogadása külön. |
| ALÍZ EDU-01-GATE | A01–A07 több ágra bontva: már megírt keret, még hiányzó UI/tudás/kompetencia és tiltott háló. Nem egyetlen „Planned” sor. |
| SKILLS 7.x, TASKS 11.x, AUTOMATION 12.x, INTEGRATIONS 13.x, EXTERNAL 22.x | A08; a natív alap megmarad, az új Hermes/OpenClaw Alpha-út M3. |
| PLATFORM 1.x, macOS / W1–W10 / L0–L10 | A09 infrastruktúra; most Mac. A régi platformlétra nem az új Alpha kritikus útja. |
| COMMUNICATION 14.x, TRUST 15.x, DISTRIBUTED 16.x, RECOVERY 17.x, ORCHESTRATION 18.x, EXTENSION 19.x | A09/ALIZ-X későbbi irányok; a Core restore és helyi recovery szükséges részei ettől elkülönülnek. |
| Developer Alpha A0–A7, Operational Baseline, régi személyes Alpha | Történeti kapuk/bizonyítékok. Helyettük M1–M4 és az új Alíz Alpha-baseline a cél. A biztonsági és kiadási ellenőrzések nem kerülhetők meg. |

## Folytatás és karbantartás

A következő kódmunka csak külön kijelölt mérföldkővel indulhat. Most nincs
új hibajavítás, modelltelepítés, API/hangpróba vagy runtime-aktiválás.
A dokumentációs körben alkalmazás- és tesztkód nem változik.

Frissítéskor az A-ág, a mérföldkő, az érintett fájl, a bizonyíték dátuma,
a futtatási határ és a nyitott hiány együtt változzon. A 749 követelménycsalád
újraauditja külön lefedettségi feladat marad; ezt ez az index nem helyettesíti.
