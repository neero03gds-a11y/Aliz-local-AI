# Developer Alpha — Personal Mac Assistant Baseline

> **Történeti Developer Alpha-baseline.** A lenti állapot és „kötelező”
> cél az eredeti dátumra vonatkozik. Az aktuális cél és elfogadási kapuk:
> [új Alíz Alpha-baseline](ALIZ_DEVELOPER_ALPHA_BASELINE.md); állapotkövetés:
> [Alíz-munkafa](ALIZ_WORK_TREE.md), [sprintindex](WORKSTREAM_AND_SPRINT_INDEX.md).
> A régi fákat nem kell az új állapot szerint továbbvezetni.

**Dátum:** 2026-08-07

**Állapot:** kötelező, aktív termékcél

**Első célplatform:** Gábor saját macOS gépe

**Kapcsolódó baseline:** `Docs/DEVELOPER_ALPHA_BASELINES.md`

## Kötelező cél

Az ALL-is-One Developer Alpha elsődleges eredménye egy telepíthető, tartósan
futtatható és felügyelten használható személyes Mac-asszisztens. A rendszernek
az otthoni mindennapokban már valódi segítséget kell adnia, miközben a Core,
a Policy, a platformadapter és az AI-provider szerepe világosan elkülönül.

```text
felhasználó ír vagy beszél
        ↓
ALL-is-One megérti vagy visszakérdez
        ↓
láthatóvá teszi a tervezett műveletet
        ↓
szükség esetén jóváhagyást kér
        ↓
a Mac végrehajtja
        ↓
ALL-is-One közérthetően visszajelez
```

Kevés, megbízható, végig működő művelet többet ér, mint sok részben elkészült
képesség. Új fejlesztés nem ronthatja el a már személyesen elfogadott napi
használati útvonalakat.

## Mit jelent az egységes ALL-is-One élmény?

- A Core a rendszeridentitás, a szabályok, a jóváhagyások és a hiteles helyi
  állapot gazdája.
- A platformadapter csak a Core által engedélyezett, pontos műveletet hajtja
  végre, majd ellenőrizhető eredményt ad vissza.
- Az AI-provider értelmező, nyelvi és gondolkodási közreműködő. Nem kap önálló
  rendszerhatáskört, de a felhasználó felé az ALL-is-One együttműködő
  rendszerének részeként kommunikál.
- A felhasználónak nem kell a Core és az AI között kézzel közvetítenie.
- A Core-tény, az AI-következtetés, a javaslat és a végrehajtott művelet
  eredete mindig megkülönböztethető marad.

## Kognitív Foundation-határ

A Developer Alpha tartalmazhatja az Alíz bővíthető kognitív szerkezetének
alapját: a `CORE 3.20` Identity Layer Contractot, a verziózott Foundation
Knowledge elkülönítését, a forrás- és review-kötött Knowledge Objectet, valamint
a kontrollált tanítási jelöltfolyamatot. Ettől még nem válik automatikusan
tanulóvá: a személyes memória, a kapcsolati ismeret, az értékválasztás és a
jelentős értelmezési kérdés tulajdonosi/review kapun marad.

A teljes tananyag, a hangminta-alapú személyazonosítás, az általános Agent
Runtime és bármely külső runtime átvétele későbbi, külön vizsgált terület.
Részletes munkaterv:
`Docs/ALIZ_COGNITIVE_FOUNDATION_AND_EXTENSION_ROADMAP.md`.

## Kötelező személyes használati vertikumok

| Vertikum | Alpha-kapu | Jelenlegi állapot |
| --- | --- | --- |
| Telepítés és életciklus | telepítés, ikonról indulás, egy példány, szabályos leállítás, újraindítás | 🟡 technikai alap kész; tartós személyes próba hiányzik |
| Írott kommunikáció | folyamatos, visszagörgethető és másolható session; rövid visszautalás működik | 🟡 implementáció kész; személyes acceptance szükséges |
| AI-közreműködés | mentett alapértelmezett provider/modell, érthető adatút és session-szintű engedély | 🟡 egyszeri Dashboard–Widget session-kapu kész; API- és személyes jogosultsági próba szükséges |
| Diktálás | beszéd → látható, javítható átirat → felhasználói küldés | 🟡 integráció kész; személyes próba szükséges |
| Folyamatos hang | aktív/szüneteltetett/leállított session, látható átirat és helyi hangválasz | 🟡 lánc kész; természetességi és stabilitási próba `UT-014` néven halasztva a kész Dashboardig |
| Mac-műveletek | legalább nyolc hétköznapi, teljesen végigtesztelt művelet | 🟡 több technikai lánc kész; egységes személyes próbasor hiányzik |
| Valós állapot | működő monitoradat vagy őszinte `unknown`/`planned`; PREVIEW nem látszhat élőnek | 🟡 élő, forrásjelölt Platform-pillanatkép bekötve; `UT-013` halasztva a kész Dashboardig |
| Beállítások | provider, modell, hang, felolvasás és biztonsági profil újraindítás után is megmarad | 🟡 részben kész; migrációs teszt szükséges |
| Segítő Dashboard-téma | egyszerű, következetes menük; a beszéd, az átirat, a javasolt művelet és az eredmény közös vizuális állapota | 🟡 vizuális alapok léteznek; Alpha-funkcionális acceptance szükséges |
| Hibaélmény | közérthető hiba, biztonságos állapot és egyértelmű következő lépés | 🟡 célzott hibák kezeltek; végpontközi próba hiányzik |
| Frissítés | tesztelt jelöltből telepítés, konfigurációmegőrzés és visszaállítható előző verzió | ⏳ Alpha frissítési kapu szükséges |

## Első személyes Mac-műveleti elfogadási lista

Az alábbi lista cél, nem készültségi állítás. Minden sor csak látható személyes
próba és érthető eredmény-visszajelzés után jelölhető elfogadottnak.

1. Ismert alkalmazás megnyitása.
2. Fájl vagy mappa megmutatása a Finderben.
3. Fájl, mappa vagy projekt megnyitása a megfelelő alkalmazásban.
4. Ablak minimalizálása és visszaállítása pontos, friss célból.
5. Ablak mozgatása vagy méretezése pontos, friss célból.
6. Szöveg felolvasása a mentett hangbeállítással.
7. Futó alkalmazások és releváns rendszerállapot lekérdezése valós adatokból.
8. Vágólap egyszeri, explicit olvasása vagy írása payloadmentes audittal.
9. Fájl vagy mappa biztonságos létrehozása/másolása felülírás nélkül.
10. Naptár megnyitása; a naptár tartalmi olvasása vagy esemény létrehozása
    csak dedikált integráció elkészülte után fogadható el.

A törlés alapértelmezett formája később is a Kukába helyezés. Végleges törlés
csak külön, manuálisan választható biztonsági beállítás és világos figyelmeztetés
mellett kerülhet a termékbe.

## Kötelező segítő Dashboard-téma

Az első mindennapi Alpha legalább egy olyan teljes Dashboard-témát tartalmaz,
amelynek elsődleges célja nem a látványos bemutató, hanem a természetes,
egyszerű és segítő használat. Ez lesz az Alpha funkcionális referencia-témája;
a későbbi vizuális világok ugyanazokat a Core-szerződéseket használhatják.

### Információs rend

- A legfontosabb napi állapotok azonnal áttekinthetők: rendszer, kapcsolat,
  munkamenet, folyamatban lévő művelet, jóváhagyás és hiba.
- A ritkábban használt funkciók nem zsúfolják a fő nézetet; kereshető vagy
  logikusan csoportosított menüből érhetők el.
- Egy funkciónak egy elsődleges, könnyen felismerhető helye van. Ugyanaz az
  állapot nem jelenhet meg egymásnak ellentmondó módon több panelen.
- A felület magyarul teljes, később ugyanazon kulcsokból más nyelven is
  megjeleníthető; a technikai azonosítók nem terhelik a hétköznapi nézetet.
- A betűméret, kontraszt, mozgás és panelsűrűség egyszerűen állítható.

### Beszéd és Dashboard közös működése

```text
felhasználó beszél
        ↓
Dashboard jelzi, hogy hallgat
        ↓
látható, javítható átirat
        ↓
ALL-is-One értelmez vagy visszakérdez
        ↓
látható javaslat / jóváhagyási állapot
        ↓
végrehajtás és eredmény a beszélgetésben
        ↓
opcionális helyi hangválasz
```

- Az írás, diktálás és folyamatos beszélgetés ugyanazt a sessiont és
  beszélgetési előzményt használja.
- A beszélgetés visszagörgethető, kijelölhető és másolható.
- A rendszer mindig láthatóan jelzi: hallgat, értelmez, visszakérdez,
  jóváhagyásra vár, végrehajt, beszél, szünetel vagy hibát észlelt.
- A hangos válasz minden lényegi tartalma a Dashboardon is megjelenik; a
  képernyő használata nem kötelező a beszélgetéshez, de ellenőrzési és
  akadálymentesítési felület marad.
- A hangparancs nem kerülheti meg a Core jóváhagyási és Policy-láncát.
- A provider és modell a beállításokban választott alapértelmezés; nem kell
  minden üzenetnél újra kiválasztani.

### Funkcionális elfogadási kapu

A téma akkor alkalmas az Alphára, ha új felhasználó külön technikai leírás
nélkül képes:

1. beszélgetést indítani írásban vagy hanggal;
2. megérteni, hogy az ALL-is-One éppen mit csinál;
3. megtalálni egy hétköznapi funkciót vagy szóban kérni azt;
4. felismerni és kezelni egy jóváhagyási kérést;
5. visszanézni a kérés, a döntés és az eredmény menetét;
6. elérni a hang-, AI-, biztonsági és akadálymentességi alapbeállításokat;
7. szüneteltetni vagy szabályosan leállítani a rendszert.

PREVIEW-adat vagy pusztán dekoratív vezérlő nem szerepelhet működő
Alpha-funkcióként. A Dashboard nem hoz saját döntést: a Core állapotát és
szerződéseit jeleníti meg, illetve felhasználói szándékot továbbít.

## Napi személyes tesztkör

A telepítés előtti read-only kapu:

```bash
./ALL-is-One/.venv/bin/python Distribution/Developer-Alpha/verify_candidate.py \
  --distribution dist/Developer-Alpha/macOS
```

Az ellenőrző nem telepít, nem indít rendszert és nem kér új jogosultságot.
Ellenőrzi a runtime-előfeltételeket, a Dashboard production buildet, a release-
integritást és a csomag kötelező fájljait. A `preflight_ready=true` nem váltja
ki a személyes acceptance-et; csak megnyitja annak biztonságos lehetőségét.

Minden telepített Alpha-jelölt ugyanazon rövid körön megy végig:

1. ikonról indul és READY állapotot ér el;
2. a Widget és a Dashboard ugyanazt a Core-sessiont látja;
3. egy helyi Core-kérdés, majd egy AI-val segített beszélgetési forduló működik;
4. rövid visszautalás megőrzi a session logikáját;
5. egy read-only és egy engedélyezett Mac-művelet végigfut;
6. a végrehajtás eredménye látható és érthető;
7. a beállítások és a beszélgetés felülete használható marad;
8. a beszéd és a Dashboard ugyanazt az állapotot és előzményt mutatja;
9. szabályos leállítás után nem marad hátra felügyelt folyamat;
10. újraindításkor a nem érzékeny beállítások megmaradnak;
11. hiba esetén az előző működő verzió helyreállítható.

A tapasztalatokat a `Docs/USER_TESTS.md` dokumentumban kell rögzíteni. Egy
hiba nem rejthető el vizuális PREVIEW-adattal vagy általános AI-válasszal.

## Párhuzamos fejlesztési rend

Az Alpha használata és a fejlesztés párhuzamosan folyhat, de eltérő
felelősségi sávokban:

```text
Kanonikus forrás (main)
        ↓
elkülönített fejlesztési változás
        ↓
automatikus tesztek + diff + handoff
        ↓
Alpha-jelölt build
        ↓
napi személyes smoke teszt
        ↓
jóváhagyott telepítés
```

- A Visual, Core/macOS, Windows és Linux munka explicit handoffal érkezik.
- A futó Alpha fájljait nem egészítjük ki kézi másolással.
- A fejlesztői forrás, a build és a telepített alkalmazás külön állapot.
- Commit és push nem telepíti automatikusan a napi használatú Alphát.
- Minden kiadás kap verziót, manifestet, teszteredményt és visszaállítási pontot.
- Minden macOS Alpha-build az integritási manifest hashéből képzett,
  csomagon belül ellenőrzött buildazonosítót kap. Így két azonos verziószámú
  fejlesztői csomag között is bizonyítható, melyik forrásállapot fut.
- Az ikonindító átadja ugyanezt az azonosítót a resident supervisor számára;
  a runtime állapotfájl és a `resident status` ezért a ténylegesen futó buildet
  jelzi, nem pusztán a forrás verziószámát.
- A konfiguráció és a helyi állapot migrációja külön ellenőrzési kapu.
- Frissítés nem módosíthatja észrevétlenül az Alkotmányt, a tulajdonosi
  kötést vagy a biztonsági alapértékeket.

## Frissítési csatornák

| Csatorna | Tartalom | Használat |
| --- | --- | --- |
| `development` | még változó, részben tesztelt fejlesztés | csak fejlesztői munkapéldány |
| `alpha-candidate` | automatikusan ellenőrzött, telepíthető jelölt | személyes smoke és acceptance |
| `alpha-current` | Gábor által elfogadott napi verzió | mindennapi felügyelt használat |
| `last-known-good` | utolsó bizonyítottan működő csomag | rollback |

A csatornák géppel olvasható, telepítési jogosultság nélküli alapja elkészült:
`Docs/DEVELOPER_ALPHA_RELEASE_CHANNEL_FOUNDATION.md`. Az implementáció csak
ellenőrzött jelöltet fogad, az `alpha-current` előléptetéshez kötelezővé teszi
a személyes elfogadást, és megőrzi az előző elfogadott verziót
`last-known-good` hivatkozásként. Tényleges telepítést vagy rollbacket még nem
hajt végre.

Az első frissítések fejlesztő által vezéreltek. Az ALL-is-One később
előkészítheti a diffet, a tesztet és a jelölt buildet, de saját futó verzióját
nem cserélheti le felhasználói review és jóváhagyás nélkül.

## Tudatosan későbbre hagyott területek

- általános Agent Runtime és szakosodott agentek;
- automatikus önmódosítás vagy öntelepítés;
- általános képernyő-, egér- és billentyűzetvezérlés;
- tartós, jóváhagyás nélküli beszélgetési memória;
- széles körű nyilvános kiadás;
- Trust/Distribution Network és többgépes automatikus frissítés.

Ezek hiánya nem blokkolja a személyes Alphát. Az Agent-rendszer csak a stabil
kommunikációs, jóváhagyási, végrehajtási és visszajelzési alapokra épülhet.

## Baseline elfogadása

A `Personal Mac Assistant Baseline` akkor zárható le, ha:

- teljesül az `ALPHA 0.1` életciklus- és 24 órás stabilitási kapuja;
- az írott és hangos kommunikáció személyesen használható;
- legalább egy segítő, egyszerű és teljes Dashboard-téma átmegy a
  funkcionális elfogadási kapun;
- legalább nyolc Mac-művelet egységes láncon, ismételhetően működik;
- nincs élő adatként megjelenített szimulált monitorállapot;
- a konfiguráció megmarad frissítéskor;
- egy hibás jelölt után működik a `last-known-good` rollback;
- az eredmény és a még ismert korlátok bekerülnek a felhasználói tesztnaplóba.
