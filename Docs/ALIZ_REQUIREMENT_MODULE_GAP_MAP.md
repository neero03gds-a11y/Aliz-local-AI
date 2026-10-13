# Alíz — teljes követelmény–modul–hiány térkép

> **Aktuális állapotkövetés — 2026-10-13:** [Alíz-munkafa](ALIZ_WORK_TREE.md),
> [mérföldkőindex](WORKSTREAM_AND_SPRINT_INDEX.md) és
> [új Developer Alpha](ALIZ_DEVELOPER_ALPHA_BASELINE.md). A cél a kontrollált
> kommunikáció, majd Guard Doggal felügyelt Hermes/OpenClaw-delegáció.
> A régi Developer Alpha-sorrend történeti; a saját háló későbbi opcionális ág.


## 2026-10-13-i státusz-kiegészítés az egységesítéshez

Az alábbi 749 sor az implementáció ELŐTTI, 2026-10-08-i audit változatlan
pillanatképe. A 66 forrásdokumentum mind megvan és hash-azonos. Az audit 150
kód-/tesztbizonyíték-fájljából 9 azóta megváltozott, ezért a régi állapotszámok
nem a mostani váz készültségi mutatói.

A későbbi kód külön állapotréteg: [implementáció](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md),
[Core-metódustérkép](ALIZ_CORE_RESPONSIBILITY_SPLIT_2026-10-08.json),
[2026-10-13-i kód-/forrás- és tesztbizonyíték](ALIZ_INTEGRATION_VALIDATION_2026-10-13.json).
Ez az új réteg rögzíti a megváltozott bizonyítékfájlokat és a beemelt kód hash-eit.
A régi követelmények nem kapnak automatikusan kész vagy tesztelt minősítést.
A teljes soronkénti megfelelőségi újraaudit külön feladat; a mostani kör
csak a meglévő forrásállapot és dokumentáció egységesítése.

**Állapotfelvétel: 2026. október 8. · Kód: `862f5cdf` · Mac, helyi repó.**

A meglévő rendszer érdemi Core-, jogosultsági, tárolási és kognitív alapokkal
rendelkezik. Az új váz ezekhez kapcsolódó első szerkezeti lépés. **Alíz teljes
új önképe, saját nyelvértése, tudása, memória-életciklusa és tanulása még nincs
megvalósítva.** A `Neural/` helye letiltott szerződésváz, nem működő háló.

A térkép a teljes kijelölt csomagot, **66 fájlt / 65 egyedi tartalmat** lefedi,
749 követelménycsaládra bontva. A D01 és D64 azonos tartalom; ugyanazokra a
követelményekre mutatnak. Az egymást kiegészítő dokumentumok átfedő előírásai
forrásonként is szerepelnek, ezért a sorok száma nem egyedi funkciószám vagy
készültségi százalék.

## A részletes térkép használata

Minden sorhoz követelményazonosító, pontos DOCX-bekezdéshivatkozás, jelenlegi
modulfájl, kódmegfigyelés, kapcsolódó tesztforrás, állapot, konkrét hiány,
tervezett célmodul, elfogadási próba, szakasz és prioritás tartozik.
A bontás ellenőrizhető követelménycsaládokat követ: egy összetartozó séma mezői
vagy tesztesetcsalád egy sor lehet; nem minden példa vagy magyarázó mondat külön
implementációs feladat. Ez fejlesztési specifikációs és hiányelemzési alap,
nem kész rendszerre adott megfelelőségi tanúsítás.

| Rész | Tartalom | Tétel |
| --- | --- | ---: |
| [Architektúra és tudás](ALIZ_REQUIREMENTS_2026-10-08/architecture.md) | D01–D12, D64–D66; governance, ingestion, memória, kogníció, külső runtime, publikus kommunikáció | 158 |
| [Önazonosság és curriculum](ALIZ_REQUIREMENTS_2026-10-08/foundation.md) | D13–D21, D59–D63; önkép, tanulási keret, saját neural, trust/distribution | 169 |
| [Nyelvi rendszer — első rész](ALIZ_REQUIREMENTS_2026-10-08/language-a.md) | D22–D40; az egyes dokumentumok címét és részletes lefedését a forrásjegyzék mutatja | 211 |
| [Nyelvi rendszer — második rész](ALIZ_REQUIREMENTS_2026-10-08/language-b.md) | D41–D58; lexikai jelentés, referencia, szándék, inferencia és további nyelvi követelmények | 211 |
| [Modul → követelmény index](ALIZ_REQUIREMENTS_2026-10-08/module-index.md) | Visszafelé kereshető célmodulok, követelményazonosítók és hiányállapotok | — |
| [Forrásjegyzék](ALIZ_REQUIREMENTS_2026-10-08/source-index.md) | Mind a 66 eredeti dokumentum, számozott szöveg és lefedettség | 66 |
| [Géppel feldolgozható teljes térkép](ALIZ_REQUIREMENTS_2026-10-08/requirements.json) | Ugyanazok a sorok, kód-/tesztfájl-hashekkel, forrásazonosítókkal | 749 |

A forráshivatkozások `Pxxxx` jelölése az eredeti DOCX dokumentumsorrendjében
számolt bekezdés, táblázatcellákkal együtt; nem oldalszám. A mellékelt szöveges
kivonatok tartósan a repóban vannak, a hivatkozások nem függnek ideiglenes fájloktól.

## Állapotok értelmezése

| Állapot | Jelentés |
| --- | --- |
| Megvalósított, szűk hatókörben | Az adott, körülhatárolt követelményhez tényleges kód és kapcsolódó tesztforrás van. Nem a teljes termékút elfogadása. |
| Részleges alap | Van felhasználható működési rész, de a teljes előírás, integráció vagy bizonyíték hiányzik. |
| Passzív váz | Adatkontraktus, jelölt vagy letiltott hely létezik; nem működő értelmező/tanuló/végrehajtó képesség. |
| Hiányzik / nincs igazolt implementáció | A kijelölt kódban nem azonosítottunk kész megvalósítást. Külső projekt vagy jogi/tartalmi elfogadás is lehet a hiány tárgya. |

| Állapot | Követelménycsalád |
| --- | ---: |
| Megvalósított, szűk hatókörben | 5 |
| Részleges alap | 320 |
| Passzív váz | 148 |
| Hiányzik / nincs igazolt implementáció | 276 |

Ezek a darabszámok a különböző méretű követelménycsaládok megoszlását mutatják;
**nem számítható belőlük érdemi százalékos készültség**. A hiányzó végigfutó
integrációt nem pótolja az, hogy sok részmodul már létezik.

## Összesített modul- és hiánykép

| Terület | Meglévő alap | Fő hiány / következő eredmény |
| --- | --- | --- |
| Alapidentitás | Alkotmányhivatkozás, owner/IdentityRegistry | Egységes, verziózott FundamentalIdentity; szöveges önleírás és authoritygyökér következetes kapcsolata |
| Példányazonosság | Helyi owner/eszköz és kiadási alapok | InstanceIdentity, hiteles migráció és az előzmények folytonossága |
| Tulajdonosi/kapcsolati identitás | Szerepek, hitelesítési és jogosultsági alapok | OwnerRelationshipIdentity és személyes kapcsolatok közös, tartós életciklusa |
| Fejlődő önkép | SelfModel, capability/evidence/gap, autobiografikus snapshot | EvolvingSelf összekötése tényleges tudással, emlékekkel, tapasztalattal és kompetenciával |
| Megjelenési személyiség | Kommunikációs/felületi alapok | Nyelv/hang/stílus/beállítás külön, verziózott rétegként; ne írja át az alapidentitást |
| Alkotmány és védelem | Core/Policy/Approval, digest és integritásvizsgálat | Teljes ConstitutionGuard trusted binding/tamper/restricted/recovery; későbbi független Guard Dog |
| Tudástérkép | 13 saját Foundation csomag, 80 elem, hu/en és forráshivatkozások | A teljes curriculum fogalmi lefedése, relációk, példák, ellenpéldák, forráskritika és vizsga |
| Nyelvi/fogalmi tudás | Lexeme/Sense/Concept hivatkozások és kapcsolatjelölt | Verziózott magyar lexikon, sense–concept kapcsolatok, tudáscsomag és resolver |
| Saját nyelvértés | Passzív input/válasz burkolók és szűk régi routing | Normalizálás, morfológia, szintaxis, jelentés, referencia, szándék, inferencia, párbeszéd és javítás |
| Hangos kommunikáció | Voice session, transcript és natív hangalapok | Forduló- és uncertainty-kezelés, célzott javítás, hiteles speaker-evidence, tényleges TTS-delivery és személyes próba |
| Kogníció | Working Memory, world/causal/goal/value/outcome/experience foundation | Teljes nyelvi–kognitív–memória integráció; az explicit bemeneti sémák nem általános értelmezők |
| Tartós memória | RecordStore, Storage, WorkingMemory; új jelöltek | Scope-olt retrieval, konszolidáció, felejtés, korrekció, személyes/adatvédelmi életciklus |
| Tanulás és tanítás | Proposal/review/approved write/canonical intake | Source Manager, ingestion, Teacher/Validator, review queue, tanítási audit, vizsga és kompetenciaállapot |
| Erőforrás és licenc | Egyes képesség-/skill/kiadási alapok | Központi Resource/Dependency/License registry, eredeti licencbizonyíték, használati cél, provenance és importkapu |
| Saját neurális háló | Letiltott `NeuralRuntime`, magyar nyelvi szerep | Adat- és tesztlánc, architektúra, tanítási terv, modell és súlyok, mérés; külön aktiválási egyeztetés |
| Végrehajtás és külső runtime | Meglévő natív műveleti kapuk; disabled külső stub | Teljes AgentTask/PolicyEnvelope/Result/Receipt/Verifier, majd Hermes/OpenClaw proof a későbbi C szakaszban |
| Termék, trust és kiadás | Dashboard, capability-állapot, integrity és disztribúciós alapok | Új domainnézetek, személyes/kiadási elfogadás, hiteles átadás/restore, feltételes távoli és commerce irányok |

A táblázatban a célmodulnevek logikai felelősséget jelölnek. A részletes sorok
pontos jelenlegi fájlokat is adnak. Új mappák vagy kódfunkciók ebben a munkában
nem készültek; egy célfa létrehozása önmagában nem zárna le követelményt.

## Elsőbbség és feloldandó eltérések

| Ütközés | Alkalmazott döntés |
| --- | --- |
| Régi Master snapshot szerint hiányzó elem, amelynek azóta van kódja | A jelenlegi `862f5cdf` kód a megvalósítás bizonyítéka. A későbbi dokumentumok céljai ettől továbbra is követelmények. |
| D65 külső runtime-ot a saját háló elé soroló ütemezése | A felhasználó későbbi rendelkezése irányadó: A saját alapok és teljes írásos/hangos kommunikáció; B ellenőrzött saját feladatvégrehajtás; C Hermes/OpenClaw. |
| Dátum nélküli A/B dokumentumok eltérő enum-, confidence- vagy licencállításai | Az A/B betű és a fájlmtime nem dönt. A konkrét eltérés a sorokban nyitott séma-/forrásellenőrzési pont. |
| Régi általános „Alíz” név és személyes név/identitás különválasztása | ALL-is-One a rendszer; a személyes példány neve identitásadat. A hang/modell/UI nem identitás. |
| „Zöld” autonóm tanítás és jelenlegi explicit review/write út | A dokumentum tervezett, feltételes automatizálást ír le. Nincs új automatikus írási jog; forrás/validáció/kockázat és elfogadott policy nélkül marad a review. |
| Anti-loop hangkezelés és bizonytalan veszélyes művelet | A kérdezési ciklus lezárása nem igazolja a célpontot és nem engedélyez végrehajtást. |
| Régi licenc-/termékállítások és saját felhasználás | A térkép a forrásdokumentum követelményét rögzíti. Aktuális licencek és konkrét verziók ellenőrzése még külön feladat; a „saját” jelölés nem ellenőrzési bizonyíték. |
| Helyi Mac-fejlesztés és hosszabb távú többplatformos/távoli célok | Az utóbbiak megmaradnak a teljes térképen, de most nem indul másik gépen munka vagy remote integráció. |

## A felhasználó pontosított célja és a kész váz feltétele

A 2026. október 8-i pontosítás alapján az első átadandó eredmény **a teljes
dokumentumcsomagot lefedő, összekötött és tesztelhető programváz**. Ezután a
jóváhagyott tudásanyag betöltése következik. **A saját háló tényleges felépítése,
betanítása és aktiválása későbbi, erőforráshoz kötött mérföldkő.** Addig a meglévő
OpenAI-kapcsolat szolgáltathat értelmezési hátteret a saját döntési kapukon belül.

A részletes sorok `A/B/C/cross` címkéje funkcionális szakaszt jelöl, nem azt,
hogy az adott sor teljes képességének az első vázátadáskor már működnie kell.
A `P0` kritikus alap/kapu, `P1` további saját funkció, `P2` későbbi bővítés;
ez tervezési besorolás, nem a dokumentumok eltérő régi prioritásainak átvétele.
A saját háló A szakaszú sorai a teljes saját képesség célját rögzítik, de a
vázátadásnak csak a háló szerződése és ellenőrzött csatlakozási pontja feltétele.

| Mérföldkő | Elkészítendő eredmény | Elfogadási feltétel |
| --- | --- | --- |
| V1 — identitás és döntési védelem | CoreIdentity öt rétege; Core/Policy/Alkotmány bekötése; verziózás, helyreállítás és integritási állapotok | Modell, tudás vagy adapter cseréje nem módosít authorityt; tiltott út, sérülés és migráció próbái |
| V2 — tudás és erőforrás fogadórendszere | A teljes tantervhez sémák, katalógushelyek, Resource/Dependency/License registry, provenance, ingestion, jelölt/review/canonical állapotok | Kis szintetikus mintával végigfutó engedélyezett import; hiányzó licencadatnál tiltás; visszavonás és verzióváltás |
| V3 — nyelvi és kognitív lánc | Input → nyelvi feldolgozás → strukturált jelentés → kontextus/tisztázás → választerv → MeaningDiff; magyar és későbbi többnyelvű szerződések | Cserélhető API/fake adapterrel végigfutó szöveges párbeszéd; bizonytalanság, hibás válasz és providerkiesés kezelése |
| V4 — memória és fejlődő önkép | Személyes/projekt/kapcsolati/önéletrajzi tárolás; scope, retrieval, korrekció, felejtés, konszolidáció és self-model kapcsolat | Szintetikus életcikluspróbák, scope-szivárgás tiltása, helyreállítás; nincs jóváhagyatlan kanonikus tudásírás |
| V5 — írásos és hangos kommunikáció | ASR partial/final, turn-taking, bizonytalanság és javítás; ellenőrzött válasz és tényleges TTS-delivery | Szöveges integráció és helyi mikrofon/hangszóró próba; megszakítás, hiba és tisztázás állapotai igazolhatók |
| V6 — tanítás és vizsgáztatás fogadórendszere | Teacher/Validator/human review, audit, tantervi és kompetenciastátusz, tesztharness | Mintatananyag betöltése, korrekciója és vizsgája; a tárolt anyag nem kap automatikusan megértett státuszt |
| V7 — későbbi háló és végrehajtók csatlakozója | Verziózott Neural és ExternalRuntime szerződés; capability/provenance/timeout/cancel/result és policykötés | Fake adapter bizonyítja a szerződést; a valódi helyi háló és Hermes/OpenClaw letiltva marad; nincs megkerülő végrehajtási út |
| T — tudásanyag implementálása | Ellenőrzött forrásverziók és licencek; teljes curriculum, példák/ellenpéldák, relációk, nyelvi anyagok, vizsgakészletek betöltése | A kész V-rendszer fogadja az anyagokat; tartalmi lefedés és tényleges kompetencia külön vizsgáztatva |
| N — saját háló, később | Erőforrásmérés, architektúra és tanítási adatok, modell/súlyok, értékelés és aktiválás | Rendelkezésre álló erőforrás és külön egyeztetett feltételek; a Core döntési rétege változatlan |
| B/C — tényleges végrehajtási bővítés | Előbb ellenőrzött saját műveletek, utána Hermes/OpenClaw | Az elfogadott kommunikációra épül; a saját háló elkészülte nem kötelező, ha a felhős értelmezés megfelelő |

**A „kész váz” átadási kapuja:** minden követelménynek van kijelölt modulja,
adatszerződése és ellenőrzési helye; a V1–V7 fogadórendszerek össze vannak kötve;
a determinisztikus keret viselkedése és a hibautak teszteltek; az írásos/hangos
API-alapú út igazolt. A még tartalomra, saját hálóra vagy későbbi külső rendszerre
váró képességek név szerint letiltottak vagy korlátozottként jelöltek. Egy üres
mappa, `pass`, állandó sikerérték vagy végig nem kötött facade nem teljesíti ezt.

A tudásfeltöltés utáni megértés minőségét külön kompetenciatesztek igazolják.
Az elfogadott váz célja, hogy új anyaghoz ne kelljen újraépíteni az architektúrát;
a későbbi vizsgák által feltárt feldolgozási hibák javítása továbbra is fejlesztés.
A teljes követelménysorok elfogadási próbái ezért sokszor a T/N/B/C szakaszban
zárhatók le, miközben a hozzájuk tartozó keret a V szakaszban elkészül.

A dokumentumok dátum nélküli sémaütközéseit V2/V3 előtt explicit, verziózott
sémadöntéssel kell rendezni. A térkép nem talál ki időbeli elsőbbséget olyan
források között, ahol az nem bizonyítható.

## Ellenőrzési határ és eredmény

- Mind a 66 DOCX eredeti SHA-256 értéke egyezik az október 5-i leltárral.
- Mind a 66 dokumentum szerepel legalább egy követelmény forrásaként; a byteazonos
  biztonsági duplikátum közös követelményazonosítókat használ.
- Ellenőriztük az azonosítók egyediségét, a kötelező mezőket, az állapot/szakasz
  címkéket, a bekezdéstartományokat és minden hivatkozott kód-/tesztfájl létezését.
- A jelentés kód- és tesztforrás-olvasásból készült. **Most nem futtattunk új
  runtime tesztet.** A kapcsolódó tesztfájl nem bizonyítja önmagában a teljes
  követelmény elfogadását; a sorban megadott célpróba további munka lehet.
- Az október 5-i 1023 sikeres / 14 korábban is hibás / 12 kihagyott teszteredmény
  történeti baseline, nem a teljes új tanterv vagy nyelvi rendszer vizsgája.
- Nem történt adatletöltés/import, friss webes licencaudit, tréning, neural
  aktiválás, Hermes/OpenClaw integráció vagy alkalmazáskód-módosítás.
- A fájllétezési és lefedettségi ellenőrzés eredménye:
  [validation.json](ALIZ_REQUIREMENTS_2026-10-08/validation.json).

A következő megvalósítási cél a **V1–V7 teljes váz**, a meglévő repó kiegészítésével.
A tényleges anyagbetöltés és a saját háló létrehozása külön, későbbi lépés.
Ez az átadás a teljes térképet rögzíti; a felsorolt hiányok implementálását még
nem minősíti elkészültnek.
