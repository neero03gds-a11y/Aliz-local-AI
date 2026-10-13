# Történeti referencia — Developer Alpha

> **Archivált szerep, 2026-10-13.** Ez a régi működési szerkezethez tartozó
> állapotfelvétel, nem Alíz aktuális munkafája vagy függőségi sorrendje.
> A lent megőrzött dátumok, százalékok és „kötelező/élő/aktuális” állítások
> történetiek. Az új kódhoz nem jelentenek elfogadási bizonyítékot.
> Aktuális: [Alíz-munkafa és modulállapot](ALIZ_WORK_TREE.md),
> [Alíz munkaszakasz- és sprintindex](WORKSTREAM_AND_SPRINT_INDEX.md).
> Ezt a történeti törzset új fejlesztésnél nem kell továbbvezetni.

---

# ALL-is-One Developer Alpha — belső fejlődési állapotfa

## Aktuális Alíz-integrációs réteg — 2026-10-13

A Mac tartalma az új Alíz-irány forrásegyesítésének alapja. Az Identity,
Governance, Language, Memory, Learning, strukturált értelmezés, közös
kommunikáció, Guard Dog és MeaningDiff keret, valamint a Core-facade
szétválasztás kódja megvan. Célzott offline eredmény: **313 passed, 3 failed**;
az ismert hibák ebben az egységesítési körben javítatlanok maradnak.
Ez nem személyesen elfogadott vagy kiadható Alpha.

A korábbi platform- és kognitív mérföldkövek megmaradnak történeti alapnak.
A saját háló és külső runtime letiltott; nincs külső tananyagimport vagy teljes
Dashboard/új kommunikációs út elfogadás. A részletes aktuális kódtérkép:
[implementáció](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md),
[nyitott hibák](ALIZ_DEFERRED_TESTS_2026-10-08.md).
Az alábbi alapcommitok, számsorok és jelölések korábbi pillanatképek; nem
minősítik késznek vagy teszteltnek az új kódot.

**Jelleg:** belső fejlesztési és koordinációs dokumentum

**Nyilvános termékdokumentáció:** nem

**Utolsó frissítés:** 2026-09-02

**A pillanatkép kanonikus alapcommitja:** `401f00e81fb75762ea0ae8ee524b72acac02009a`

**Aktív mérföldkő:** Operational Baseline Consolidation — használható,
telepíthető és végig ellenőrzött Developer Alpha

## Kognitív Alpha checkpoint — 2026-08-20

A Foundation Knowledge és a `COGNITION 20.31–20.50` egységes, kanonikus
állapot- és határösszefoglalója:
[`ALIZ_COGNITIVE_FOUNDATION_BASELINE.md`](ALIZ_COGNITIVE_FOUNDATION_BASELINE.md).

- `20.31–20.32` + `KNOWLEDGE 21.0–21.2-A`: commit `734b7c9`.
- `20.33–20.37`: commit `ca017a9`.
- `20.38–20.42`: commit `af68877`.
- `20.43–20.47`: commit `72783b7`.
- `20.48–20.50`, `KNOWLEDGE 21.2-B`, `KNOWLEDGE 21.3`: implementálva,
  automatizált review alatt.
- `KNOWLEDGE 21.2-C/D`, `21.4`, `21.5`, `SKILLS 7.12`: implementálva,
  automatizált review alatt.
- `KNOWLEDGE 21.2-E/F`, `SKILLS 7.13–7.15`: implementálva,
  automatizált review alatt.
- `KNOWLEDGE 21.2-G/H`, `SKILLS 7.16`, Registry-tranzakció és rollback proof:
  implementálva, automatizált review alatt.
- `KNOWLEDGE 21.2-I/J`, tartós Registry storage, trusted runtime loader és
  activation/rollback lifecycle: implementálva, automatizált review alatt.
- `KNOWLEDGE 21.2-K/L/M`, 80 fogalmas minimum, katalóguskapu és exact
  release/Birth State-integritási kötés: implementálva, automatizált review alatt.
- Foundation Knowledge Core-query, HU/EN lokalizáció, sourced Cognition bridge,
  helyi válasz és payloadmentes Dashboard-snapshot: implementálva.
- Valódi Core lifecycle-injektálás, READY-kapuk, Core local response és
  Dashboard Gateway-domain: integrálva, automatizált review alatt.
- Local-first Cognition router, negatív tudás, sufficiency, consent-kötött
  provider-handoff, system provenance és payloadmentes audit: integrálva.
- Kibővített Cognitive Alpha öt kapus, géppel olvasható readiness report:
  implementálva; technikai készültség és személyes release-elfogadás külön.
- Következő fő irány: a teljes felhasználói Developer Alpha termékútvonal
  konszolidációja és a `UT-030`–`UT-034` későbbi személyes végrehajtása.
- A teljes termékút öt rendezett szakaszának readiness-szerződése integrálva:
  indítás, kommunikáció, jóváhagyott művelet, leállítás/helyreállás,
  csomag/frissítés. A Core és a Dashboard ezt csak olvassa; `UT-035` előtt
  személyes vagy release-kész állapot nem állítható.
- Az öt szakasz strict evidence buildere elkészült: hiányzó, nem boolean vagy
  nem exact runtime/distribution tény blokkol; személyes elfogadás csak
  explicit bizonyítékkal állhat elő.
- A termékút bizonyítékai provenance- és freshness-kötöttek: exact séma,
  forrás, megfigyelési idő és lejárat nélkül egyik szakasz sem lehet kész.
- A supervisor/Core/Dashboard, kommunikáció, Action Review/Execution,
  lifecycle-regresszió és Distribution-verifier bounded forrásadapterei
  elkészültek; payloadot nem vesznek át és műveleti hatáskörük nincs.
- A Core dinamikus evidence providert is fogad, azt minden Dashboard/Core
  olvasáskor újraértékeli, és providerhiba vagy hibás típus esetén fail-closed
  állapotot ad; statikus és dinamikus forrás egyszerre nem konfigurálható.
- Az Alpha bootstrap élő evidence composerrel kapcsolódik a Core-hoz. A
  runtime, Dashboard, diktálás, hangmunkamenet és Action Review állapot frissen
  olvasható; a még artifact nélküli lifecycle és Distribution kapuk őszintén
  blokkoltak maradnak.
- A lifecycle release-evidence exact sémája, atomikus artifactírója és bounded,
  build/source-revision kötött runtime loadere elkészült. A macOS release-kapu
  az exact lifecycle-regresszió JUnit-eredményéből állítja elő, a csomagba
  másolja, és a launcher/verifier ugyanahhoz a buildhez és source revisionhöz
  köti. Hiányzó, hibás, kihagyott vagy duplikált teszt fail-closed.
- A Distribution release-evidence öt exact kapuja, platform/build/source
  kötése, atomikus artifactírója és runtime loadere elkészült. macOS-, Windows-
  és Linux-bizonyíték nem cserélhető fel; valódi artifact még release-kapuhoz
  kötött.

Az automatizált technikai kapu egyik csomagnál sem jelent személyes
elfogadást. A szükséges emberi próbákat kizárólag a `USER_TESTS.md` rögzíti.

## Folytatási checkpoint — 2026-08-14, használati keret 3%

- A kanonikus `main` és a GitHub egységes volt az `ef21485` commiton.
- A külön macOS fejlesztői munkafában a Core/Calendar/Screen/Voice munka még
  helyi és integrálatlan; a fejlesztő már megállt.
- A Quiet Intelligence legújabb munkája még helyi és integrálatlan; a
  fejlesztő már megállt.
- A Digital Ocean fejlesztője megállt, minden aktuális munka helyben mentett.
  A v12 érintetlen; a v15 renderelése nem indult el és Git-művelet nem
  történt. A `WORK_HANDOFF.md` és `MAC_CODI_HANDOFF.md` alapján review-ra
  átvehető.
- Windows W7 és Linux L8 már kanonikusan integrált.
- Következő sorrend: Mac-munka technikai review és integráció → Quiet
  Intelligence review és integráció → Digital Ocean handoff-review és
  integráció → minőségi kapuk → állapotfa frissítése.

## A dokumentum szerepe

Ez a fájl az ALL-is-One Developer Alpha **egyoldalas fejlődési térképe**.
Ezen vezetjük, hogy mi:

- kanonikusan integrált és automatizáltan ellenőrzött;
- natív platformon működőképes;
- személyes felhasználói elfogadásra vár;
- csak helyi fejlesztési checkpoint;
- tervezett vagy blokkolt;
- a következő kötelező fejlesztési út része.

Ez a napi főfejlesztői belépési pont. A részletes rendszer- és kognitív
felbontás a `DEVELOPER_ALPHA_FULL_SYSTEM_AND_COGNITION_MAP.md` fájlban marad;
új checkpoint esetén mindkettőt ugyanabban a munkacsomagban kell frissíteni.

Ez a fájl nem írja felül a részletes igazságforrásokat:

1. [`WORKSTREAM_AND_SPRINT_INDEX.md`](WORKSTREAM_AND_SPRINT_INDEX.md) — teljes
   funkcionális és történeti sprintindex;
2. [`DEVELOPER_ALPHA_PERSONAL_USE_BASELINE.md`](DEVELOPER_ALPHA_PERSONAL_USE_BASELINE.md)
   — a személyesen használható Alpha kötelező termékcélja;
3. [`DEVELOPER_ALPHA_BASELINES.md`](DEVELOPER_ALPHA_BASELINES.md) — az Alpha
   kiadási és életciklus-baseline részletei;
4. [`OPERATIONAL_BASELINE_CONSOLIDATION_PLAN.md`](OPERATIONAL_BASELINE_CONSOLIDATION_PLAN.md)
   — az aktuális konszolidációs sorrend;
5. [`USER_TESTS.md`](USER_TESTS.md) — a személyes tapasztalat és elfogadás
   egyetlen kanonikus nyilvántartása;
6. platformos `Docs/HANDOFF/*` dokumentumok — helyi fejlesztési checkpointok
   és technikai review-bizonyítékok.

## Állapotjelölések

| Jel | Jelentés |
| --- | --- |
| ✅ | kanonikusan integrált és a kijelölt automatizált kapun megfelelt |
| 🟢 | natív platformon is technikailag igazolt |
| 🟡 | elkészült alap vagy integráció, de személyes/release elfogadás vár |
| 🔵 | helyi vagy külön ági checkpoint; még nem kanonikus |
| ⏳ | tervezett következő munka |
| ⛔ | ismert blokk vagy hiányzó előfeltétel |

Az automatizált teszt, a natív technikai próba és Gábor személyes elfogadása
három külön bizonyíték. Egyik sem helyettesíti automatikusan a másikat.

## Pillanatkép — 2026-08-14

```text
ALL-is-One Developer Alpha
│
├── Operational Baseline
│   ├── Platform/Core/Policy szerződések                 ✅
│   ├── Interaction és jóváhagyási lánc                  ✅
│   ├── integritási és csomagolási kapuk                 ✅
│   └── teljes személyes termékút                        🟡
│
├── Közös Dashboard és kommunikáció
│   ├── tokenvédett loopback Gateway                     ✅
│   ├── Dashboard/widget chat és Core-válasz             ✅
│   ├── provider/modell Core-katalógusból                 ✅
│   ├── egyszeri diktálás                                 🟡
│   ├── folyamatos beszélgetés és hangválasz              🟡
│   ├── teljes téma- és funkcióparitás                    🟡
│   └── személyes használhatósági elfogadás               ⏳
│
├── macOS referencia
│   ├── discovery, monitorok és munkamenet-biztonság      ✅
│   ├── látható alkalmazás-/Finder-műveletek              ✅
│   ├── Core–Dashboard–hang technikai lánc                ✅
│   ├── Developer Alpha csomag foundation                 🟡
│   ├── teljes hétköznapi Mac-kezelési vertikum           🟡
│   └── napi személyes stabilitási acceptance             ⏳
│
├── Windows felzárkózás
│   ├── W1–W5 alap, látható és fájlműveletek              ✅
│   ├── W6 principal/session/fresh-auth foundation        ✅
│   ├── W7 helyi AI- és hangképesség foundation           ✅
│   ├── W8 Developer Alpha distribution                   ⏳
│   ├── W9 személyes Alpha acceptance                     ⏳
│   └── W10 cross-platform paritás                        ⏳
│
├── Linux felzárkózás
│   ├── L0–L5 platform- és biztonságos fájlműveletek      ✅
│   ├── L6 helyi AI- és hangképesség foundation           ✅
│   ├── L7 közös Dashboard/Gateway paritás                ✅
│   ├── L8 source-staging distribution                    ✅
│   ├── L8 futáskész hordozható runtime                   ⛔
│   ├── L9 személyes Alpha acceptance                     ⏳
│   └── L10 cross-platform paritás                        ⏳
│
├── Vizuális világok
│   ├── közös funkcionális felületi szerződések           ✅
│   ├── Digital Ocean elfogadott checkpoint               🟢
│   ├── Quiet Intelligence elfogadott checkpoint          🟢
│   ├── teljes vizuális világ és animáció témánként        🟡
│   └── Alpha Dashboardba kötött, személyesen jóváhagyott téma ⏳
│
├── Kiadás és frissítés
│   ├── determinisztikus csomagolási alap                 ✅
│   ├── macOS technikai telepítő/életciklus               ✅
│   ├── macOS személyes telepítő/életciklus               ⏳
│   ├── Windows telepítő/életciklus                       ⏳
│   ├── Linux source-staging csomag                       ✅
│   ├── Linux runtime-ready csomag                        ⛔
│   └── hitelesített helyi hálózati frissítés             ⏳
│
└── Személyes elfogadás
    ├── UT-013 operációs monitor-pillanatkép              ⏳
    ├── UT-014 természetes hangkommunikáció               ⏳
    ├── UT-015 képességállapot érthetősége                ⏳
    ├── UT-016 távoli felügyelet és mobil jóváhagyás      ⏳
    ├── UT-017 macOS naptár teljes életciklus             ⏳
    ├── UT-018 Linux biztonságos fájlműveletek            ⏳
    ├── UT-019 Windows natív friss hitelesítés            ⛔
    ├── UT-020 Linux telepítés és desktop lifecycle       ⏳
    └── UT-021 Windows TTS és egyszeri diktálás           ⏳
```

## Platform-létrák

### macOS — kötelező személyes Developer Alpha út

| Lépés | Állapot | Elfogadási eredmény |
| --- | --- | --- |
| M1. Indítás és single-instance runtime | 🟡 | ikonról indul, nem hoz létre párhuzamos példányt |
| M2. Dashboard/widget és helyi chat | 🟡 | folyamatos, visszagörgethető, érthető beszélgetés |
| M3. Diktálás, beszélgetés és hangválasz | 🟡 | látható állapot, automatikus visszabeszélés, stabil megszakítás |
| M4. Alap Mac-műveletek | 🟡 | alkalmazás, Finder, ablak, vágólap, értesítés és fájlműveletek |
| M5. Naptár és hétköznapi integrációk | 🔵 | teljes javaslat–jóváhagyás–eredmény életciklus |
| M6. Személyes stabilitás és leállítás | ⏳ | napi használat, újraindítás, napló, helyreállás, szabályos leállítás |

A macOS M4 fájlkezelési része technikailag konszolidált: a tíz kötelező
hétköznapi művelet Core-katalógus-, Platform-képesség- és Dashboard Action
Review-kötése egyetlen fail-closed read modelben ellenőrzött; a célregresszió
`45 passed`. Az M4 egésze és a fájlkezelés személyes elfogadása továbbra is
`🟡`; a következő bizonyíték `UT-036`, amely a minimális funkcionális
Alíz–Dashboard kezelőfelület elkészültéig blokkolt.

### Windows — W1–W10

| Csomag | Állapot | Következő bizonyíték |
| --- | --- | --- |
| W1–W5 | ✅ | személyes fájl-/Recycle Bin-élmény külön tesztben |
| W6 | ✅ technikai | `UT-019` natív, credentialmentes Windows Hello consent bridge |
| W7 | ✅ technikai | `UT-021` TTS és egyszeri diktálás személyes próbája |
| W8 | ⏳ | telepíthető, ellenőrzött Windows Alpha-csomag |
| W9 | ⏳ | személyes Windows Alpha használat |
| W10 | ⏳ | Mac–Windows szerződés- és eredményparitás |

### Linux — L0–L10

| Csomag | Állapot | Következő bizonyíték |
| --- | --- | --- |
| L0–L5 | ✅ | `UT-018` személyes, helyreállítható fájlműveleti próba |
| L6 | ✅ technikai | natív TTS/diktálás csak elérhető runtime után |
| L7 | ✅ | közös Gateway és desktop szerződés integrált |
| L8 | ✅ source-staging | runtime-ready csomaghoz Dashboard build és Node/runtime elemek kellenek |
| L9 | ⏳ | `UT-020` telepítés, indítás, státusz, leállítás, rollback |
| L10 | ⏳ | Mac–Linux szerződés- és eredményparitás |

## Következő kötelező Developer Alpha sorrend

### A. Konszolidáció és igazságforrások

- [ ] Minden külön platform- és vizuális checkpoint csak review után kerüljön
  a kanonikus `main` ágra.
- [ ] Az integritási manifest kizárólag ellenőrzött release-artifactként
  frissüljön.
- [ ] A capability maturity registry különböztesse meg az `implemented`,
  `integrated`, `operational`, `personally_accepted` és `release_accepted`
  állapotokat.
- [ ] A CI egyetlen teljes kapuban ellenőrizze a Pythont, integritást,
  Dashboardot, platformútvonalakat és csomagolást.

### B. Egyetlen teljes macOS termékút

- [x] Az öt szakasz technikai és személyes készültségét külön kezelő,
  géppel olvasható Core/Dashboard readiness-szerződés;

- [x] `indítás → Core → Dashboard/widget → kommunikáció` élő readiness-bekötése;
- [ ] `szándék → látható javaslat → jóváhagyás → Mac-művelet` egységesítése;
- [ ] `eredmény → érthető visszajelzés → audit` lezárása;
- [ ] írás, diktálás és folyamatos beszélgetés azonos beszélgetési
  kontextusban;
- [ ] szabályos leállítás, újraindulás és hibából helyreállás;
- [ ] a kötelező személyes Mac-műveleti lista végigtesztelése.

### C. Dashboard mint valódi kezelőfelület

- [ ] minden funkció a Core szerződéseit olvassa, ne építsen külön döntési
  logikát;
- [ ] teljes felületet váltó témák, nem egymásra húzott színrétegek;
- [ ] kezelhető ablakméretezés, görgetés, fókusz és chatelőzmény;
- [ ] funkciók egyszerű rendezése; állandó környezeti információk elkülönítése;
- [ ] hangmód állapotának egyértelmű `hallgat/dolgozik/beszél/szünetel` jelzése;
- [ ] személyesen elfogadott vizuális téma bekötése az Alpha-csomagba.

### D. Platformparitás

- [ ] Windows W8–W10;
- [ ] Linux runtime-ready L8, majd L9–L10;
- [ ] azonos Core/Policy/Interaction szerződés minden platformon;
- [ ] platformonként natív adapter, telepítés, lifecycle és személyes
  acceptance;
- [ ] nincs platformos Core- vagy Policy-fork.

### E. Kiadási kapu

- [ ] determinisztikus, verziózott és integritással kötött csomag;
- [ ] telepítés, frissítés, rollback és eltávolítás adatmegőrzéssel;
- [ ] titok- és felhasználóiadat-mentes release-artifact;
- [ ] minden kötelező `USER_TESTS` eredmény rögzítése;
- [ ] Developer Alpha baseline-döntés csak személyes elfogadás után.

## A Developer Alpha után kijelölt irányok

Ezek nem előfeltételei az első mindennap használható személyes Alphának:

1. háromgépes, hitelesített helyi hálózat;
2. Matrix/Element távoli kommunikáció és párosított mobil végpont;
3. Trust- és Distribution-hálózat, verzió- és képességterjesztés;
4. hitelesített frissítési és képességpiac;
5. eszközintegrációk: LG webOS, IP kamera, Apple/Siri/Shortcuts;
6. tartós Task, Automation és első alacsony kockázatú Agent Runtime;
7. Cognition, Self Model, Experience és helyi válaszképzés;
8. autonóm tanulási javaslatok forrással, bizonyossággal és
   visszavonhatósággal.

## Alíz-tervek kapcsolata az Alphával — 2026-08-20

- A Foundation Knowledge `21.0–21.5` külön, verziózott alaptudásrétegként
  kerül a tervbe. A `21.0–21.3` javíthatja az Alpha önismeretét és
  kommunikációját, de nem helyettesíti a teljes személyes termékutat.
- A következő Cognition-hullámból a bounded Working Memory és Cognitive
  Integration kapcsolódhat közvetlenül az írott/hang beszélgetési
  folytonossághoz. A Value, Prediction, Outcome és Experience ágak nem
  nyithatnak új végrehajtási jogot.
- Hermes Agent és OpenClaw nem kerül teljes rendszerként beépítésre. Csak a
  hiányzó képességhez szükséges minta vagy szűk, kikapcsolható adapter
  készülhet a `Docs/ALIZ_ARCHITECTURE_ADOPTION_PLAN.md` kapui szerint.
- Külső backend nem birtokolhat identitást, Alapokmányt, Policy-t,
  jóváhagyást, kanonikus tudást vagy végső végrehajtási döntést.
- A tulajdonosi döntés alapján a teljes funkcionális kognitív szerkezet az
  Alpha hatókörébe került. Ez szerkezeti és biztonsági teljességet jelent,
  nem emberi tudatot vagy kiforrott emberi szintű működést. A teljes térkép,
  komponensenkénti minimális Alpha-eredmény és függőségi sorrend:
  `Docs/DEVELOPER_ALPHA_FULL_SYSTEM_AND_COGNITION_MAP.md`.
- A `COGNITION 20.31` az Alpha bounded Working Memory sprintje. A Living Mind
  megőrzi külön `LM.1–LM.4` jelölését, így a két fejlesztési irány nem ütközik.

### Kognitív Alpha-csomagok helyi állapota

- Első ötös csomag (`KNOWLEDGE 21.0–21.2-A`, `COGNITION 20.31–20.32`):
  helyben implementált és célzottan tesztelt; commit `734b7c9`; személyes
  acceptance `UT-022` alatt halasztott.
- Második ötös csomag (`COGNITION 20.33–20.37`): helyben implementált és
  célzottan tesztelt; commit `ca017a9`; személyes acceptance `UT-023` alatt
  halasztott.
- Harmadik ötös csomag (`COGNITION 20.38–20.42`): helyben implementált és
  célzottan tesztelt; technikai review és Git-lezárás alatt; személyes
  acceptance `UT-024` alatt halasztott.

## Kötelező frissítési szabály

Ezt a fájlt a kanonikus integráció felelőse frissíti:

1. egy ötös sprintcsomag technikai átvételekor;
2. `main` integráció és sikeres minőségi kapuk után;
3. személyes teszt elvégzésekor, kizárólag a `USER_TESTS.md` eredményével
   együtt;
4. új blokk vagy baseline-döntés megjelenésekor;
5. minden frissítésnél pontos dátummal és kanonikus Git-committal.

Tilos ebben a fájlban személyes elfogadást állítani pusztán automatizált teszt,
szimuláció, vizuális checkpoint vagy fejlesztői handoff alapján. A helyi,
külön ági munka addig `🔵`, amíg review, integráció és a kijelölt kapuk nem
zárják le.

## Folytatási checkpoint — 2026-08-24

- A teljes kognitív Alpha-minimum, a Foundation Knowledge, a Birth State,
  a local-first Cognition router és a procedurális tanulási alap a korábbi
  kognitív checkpoint szerint technikailag integrált. A személyes
  érthetőségi és tanítási acceptance továbbra is nyitott.
- A Layered Reality Dashboard kanonikus vizuális és interakciós alapja Gitben
  rögzített: `2cdf36fc` menürendszer, `4af5fd35` adaptív chat- és
  energiaállapotok.
- A Dashboard jelenlegi eredménye vizuális/prototípus-elfogadás. Nem állít
  automatikusan teljes Core-domain-, személyes vagy release-elfogadást.
- Elkészült a nyolc főmenü és almenüinek Core-domain térképe, valamint az
  ellenőrzött Foundation-tanítási és fájlkezelő-forrásrendezési terv.
- A release-integritási baseline javítása: `c2ce4f44`; a minőségi kapuk
  zöldek.
- A teljes rendszer- és kognitív részlettérkép kanonikus helye:
  `Docs/DEVELOPER_ALPHA_FULL_SYSTEM_AND_COGNITION_MAP.md`.
- Következő kötelező irány: Layered Reality Presentation-bekötés, valós Core
  read modellek, közös írás–diktálás–beszéd személyes próba, első végpontközi
  Foundation-tanítás, majd stabilitási és rollback-kapuk.

### Layered Reality Dashboard checkpoint

| Terület | Állapot | Következő bizonyíték |
| --- | --- | --- |
| referencia-háttér és X–Z rács | 🟢 személyesen elfogadott vizuális alap | regresszióban megőrzött render |
| bal főmenü és összecsukás | 🟢 személyesen elfogadott prototípus | Presentation-bekötés |
| jobb állapot- és almenü-kazetták | 🟢 személyesen elfogadott prototípus | valós Core read model |
| központi ötablakos pakli | 🟢 személyesen elfogadott prototípus | tartalmi domainbekötés |
| kompakt/nagy chat | 🟢 személyesen elfogadott prototípus | közös élő Core-session |
| energiahelyek és fénykürtők | 🟢 személyesen elfogadott vizuális alap | élő állapotvezérelt renderer |
| munkaterek kazettás rendszere | ⏳ tervezett | Workspace/Layout Registry |
| teljes Alpha Dashboard-téma | 🟡 technikai és vizuális alap | funkcionális személyes acceptance |

### Tanulási és oktatási checkpoint

| Terület | Állapot | Következő bizonyíték |
| --- | --- | --- |
| `COGNITION 20.31–20.50` minimális Alpha-struktúra | ✅ technikailag integrált | személyes érthetőségi tesztek |
| `KNOWLEDGE 21.0–21.5` Foundation Knowledge | ✅ technikailag integrált | személyes Foundation acceptance |
| Birth State és release-kötés | ✅ technikailag integrált | telepített Alpha-próba |
| `SKILLS 7.12–7.16` procedurális tanulás | ✅ technikai alap | activation/rollback személyes proof |
| Teacher–Alíz–Validator tanítás | 🟡 szerződés és terv | első végpontközi tanítási folyamat |
| dokumentum-/lexikonrendezés | 🟡 szerződés és terv | Core-vezérelt no-clobber műveleti próba |

### ALÍZ EDU-01 fogadókeret — tervezett előkészítés, 2026-09-02

A `01 – Nyelv és kommunikáció` blokk végleges belső programstruktúrája csak
a teljes 01-es tananyag, a `01.X` integrációs próba és a `01.Z` kanonikus
szabvány lezárása után rögzíthető. Ezért az alábbi csomag most kizárólag
**fogadókeret-terv**: konkrét Language System-, neurális háló-, tudásontológia-
vagy Dashboard-mezőstruktúrát még nem véglegesít, és nem jelent
programimplementációt.

| Előkészítő elem | Állapot | Függőség / lezárási kapu |
| --- | --- | --- |
| Language System kanonikus belső helye; a külön Language Agent kizárása | ⏳ tervezett | 01.Z felelősségi és modulhatár |
| verziózott, platform- és Presentation-semleges Core-szerződések | ⏳ tervezett | 01.Z kanonikus fogalmak és kimenetek |
| semleges, bővíthető adatmodellek és modul-/adapterportok | ⏳ tervezett | 01.X integrációs próba |
| saját neurális réteg modellregisztere és életciklus-kerete | ⏳ tervezett | a hálóarchitektúra és tanítási algoritmus későbbi külön döntése |
| verziózott tanítási csomag import-, validáció-, provenance- és licencsémája | ⏳ tervezett | 01-es forráscsomag és 01.Z |
| tudásjelölt → ellenőrzött → jóváhagyott → kanonikus állapotlánc | ⏳ tervezett | Teacher–Alíz–Validator és Core-authority kapuk |
| biztonsági, tulajdonosi jóváhagyási, visszavonási és rollback-kapuk | ⏳ tervezett | Policy, Memory és Knowledge életciklus-szerződések |
| payloadminimalizált Dashboard read model és őszinte tervezett/korlátozott állapot | ⏳ tervezett | végleges domainmezők csak 01.Z után |
| migrációs határok, kompatibilitási fixture-ök és fail-closed tesztváz | ⏳ tervezett | verziózott szerződés- és csomagséma |
| Dashboard Tanítási mód: Felhasználó–LLM–Alíz közvetített kommunikáció | ⏳ tervezett | szerep-, eredet-, consent- és session-szerződés |
| helyi Befogadó tár és Intake Registry | ⏳ tervezett | no-clobber import, manifest, karantén és Core read model |
| Hermes/más források szelektív capability-gap és újrahasznosítási auditja | ⏳ tervezett, első végrehajtási lépés | reuse/adapt/adapter/clean-room-build döntés, licenc, supply chain, adatút, sandbox és rollback |

Kötelező authority-határ: a neurális réteg mintázatot, hasonlóságot,
rangsorolást és előrejelzést adhat, de nem kanonizálhat tudást, nem adhat
jogosultságot és nem hozhat végső Core-döntést. Az LLM cserélhető
segédkomponens; nem a Language System és nem az ALL-is-One authority-forrása.
A teljes kivitelezési és tesztfolyamat:
`Docs/ALIZ_TEACHING_MODE_AND_INTAKE_VAULT_IMPLEMENTATION_PLAN.md`.
