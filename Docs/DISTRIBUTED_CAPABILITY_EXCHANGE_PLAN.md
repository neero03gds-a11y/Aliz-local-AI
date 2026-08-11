# Distributed Capability Exchange — hiteles frissítési és képességpiaci terv

**Állapot:** `⏳ Planned — belépési kapuval zárolva`
**Munkaterület:** `COMMUNICATION 14.x` + `TRUST 15.x` +
`DISTRIBUTED CAPABILITY 16.x`
**Nem része:** a jelenlegi Developer Alpha vagy a még nem elfogadott
háromgépes helyi hálózat implementációja

## Kötelező belépési kapu

Ez a munkacsomag csak akkor válhat aktívvá, ha a macOS-, Windows- és
Linux-példány között már működik és személyesen elfogadott:

1. a stabil helyi hálózati elérés;
2. a külön példányazonosság;
3. a kölcsönös hitelesítés és titkosított kapcsolat;
4. a visszavonható párosítás;
5. a payloadmentes kapcsolat- és eredményaudit;
6. a Core–Policy határon átmenő, felhasználó által megszakítható kérés;
7. legalább egy ártalmatlan, aláírt tesztmanifest lekérése mindhárom gép
   között.

Az otthoni három gép fejlesztői teszthálózat. Nem nevezhető még közösségi,
Byzantine-hibatűrő vagy nyilvánosan decentralizált hálózatnak.

## Cél

Az ALL-is-One példányok észlelhessék az új, hitelesen regisztrált
frissítéseket és képességeket, majd a helyi felhasználó külön döntései alapján:

```text
új bejegyzés észlelése
→ rövid, minimális értesítés
→ részletek lekérésének engedélyezése
→ hitelesített példány–példány kapcsolat
→ részletes manifest
→ helyi kompatibilitási és kockázati elemzés
→ letöltés külön engedélyezése
→ tartalom- és aláírás-ellenőrzés
→ elkülönített teszt
→ telepítés külön engedélyezése
→ aktiválás
→ személyes elfogadás vagy visszaállítás
```

A részletek lekérése, a letöltés, a telepítés és az aktiválás négy külön
felhasználói döntés. Egyik sem következik automatikusan a másikból.

## Rétegek és felelősségek

### 1. Capability Registry / Trust Ledger

A nyilvántartás minimális, aláírt és verziózott tényeket őriz:

- csomagazonosító és tartalomazonosító;
- típus és verzió;
- kiadói identitás és aláírás;
- kompatibilitási összefoglaló;
- jogosultságigény és kockázati osztály;
- teszt-, build- és elfogadási bizonyítékok hivatkozása;
- visszavonási és helyettesítési állapot;
- Alapokmány- és identitáság esetén a származási kapcsolat.

A ledger igazolja a történetet és az eredetet. Nem állítja önmagában, hogy a
csomag biztonságos, hasznos vagy helyileg alkalmazandó.

### 2. Tartalomcímzett csomag

A tényleges csomag nem kerül blokkláncra. Determinisztikus csomagolással és
tartalomcímmel azonosítható. A manifest legalább ezeket köti össze:

- csomag CID/hash;
- fájl- és függőséglista;
- SBOM/CBOM;
- reprodukálható build-provenance;
- platform- és Core-kompatibilitás;
- jogosultságok;
- telepítési, migrációs, rollback- és uninstall-szerződés;
- kiadói aláírás;
- teszt- és auditbizonyítékok.

### 3. P2P felfedezés és átvitel

A blokklánc- vagy ledger-cím nem hálózati végpont. A példány elérését külön
P2P-réteg kezeli peer-azonossággal, rövid életű elérhetőségi hirdetménnyel,
titkosított csatornával, NAT/relay támogatással és visszajátszás-védelemmel.

Tartós személyes IP-cím vagy teljes helyi capability-lista nem kerülhet a
publikus ledgerbe. Több hiteles példány szolgáltathatja ugyanazt a csomagot;
minden átvett blokk és a teljes csomag helyben újraellenőrzendő.

### 4. Helyi szuverenitás

Három külön bizalmi eredmény marad:

1. **technikai hitelesség:** az-e a csomag, aminek állítja magát;
2. **közösségi megítélés:** milyen bizonyítékok és tapasztalatok érkeztek róla;
3. **helyi alkalmazás:** a tulajdonos és a helyi Policy engedélyezi-e.

Közösségi többség, vásárlás, népszerűség vagy ledger-bejegyzés nem kényszerít
helyi telepítést és nem ad új jogosultságot.

## Felület: Frissítések és képességpiac

A Dashboard később külön, teljes értékű felületet kap:

1. **Rendszerfrissítések** — Core, Engine, Security, platformadapter,
   kommunikáció, Memory/Cognition, Gateway és migrációk.
2. **Új képességek** — Skill, Integration, Agent, workflow, automatizálás,
   nyelv, tudás, vizuális világ és kognitív modul.
3. **Saját rendszer** — telepített csomagok, licencek, függőségek,
   frissítések, korábbi verziók, visszavonások és rollback.
4. **Kiadók és bizalom** — identitás, aláírás, múlt, audit, incidens,
   értékelés és visszavonás.
5. **Fejlesztői kiadás** — manifest, build-provenance, tesztek, jogosultság,
   kompatibilitás, ár, licenc, verzió és visszavonás.

Egy adatlap kötelezően mutatja a kiadót, verziót, platformot, Core-határt,
jogosultságot, kockázatot, árat/licencet, hash/CID értéket, aláírást,
teszteket, személyes elfogadásokat, közösségi bizonyítékot, adatkezelést és
rollback lehetőséget.

## Terjeszthető csomagtípusok

- rendszer- és biztonsági frissítés;
- platformadapter és hardver-/protokolladapter;
- alkalmazásintegráció;
- magasabb szintű Skill és workflow;
- Agent és agentprofil;
- AI-provider adapter és helyi modellruntime;
- nyelvi, kiejtési, szaknyelvi és beszédhangcsomag;
- ellenőrzött tudáscsomag és ontológia;
- Policy-profil;
- vizuális világ, Widget és hozzáférhetőségi profil;
- Memory/Cognition/Reflection modul;
- teszt-, benchmark-, audit- és bizonyítékcsomag;
- migrációs, recovery- és kompatibilitási csomag;
- Alapokmány-derivatíva külön, kiemelt és nem normál telepítési kategóriában.

Az operációs rendszer teljes kezelése az alapszintű kattintás- és
programnyitási csomagok szükségét csökkenti, de nem helyettesíti a mély,
strukturált alkalmazásintegrációt vagy a több lépésből álló szakértelmet.

## Platform- és feladatspecializált ALL-is-One kiadások

Megengedett és piactéri kategória lehet:

- macOS-, Windows- vagy Linux-optimalizált kiadás;
- Developer, Creator/Blender, Home Hub, Research, Privacy/Offline,
  Accessibility, Server Coordinator vagy Edge profil;
- Apple Silicon-, CUDA-/DirectML-, nagy memóriás vagy kis fogyasztású
  hardverprofil.

Három kategóriát külön kell tartani:

1. **optimalizációs profil:** azonos program és identitás, más beállítások;
2. **platformkiadás:** azonos Core és Alapokmány, eltérő natív adapterek;
3. **származtatott rendszer:** Core-, alapidentitás- vagy Alapokmány-eltérés,
   kötelező lineage- és névjelöléssel.

Minden hivatalos specializáció ugyanazt a Core-, Policy-, Operation Contract-,
Trust-, audit- és kommunikációs szemantikát teljesíti. A gyorsasági állítást
mérhető benchmarkkal, hardverrel, energia- és memóriaadattal, valamint az
elhagyott képességek felsorolásával kell bizonyítani.

## Gazdasági réteg

A hitelesítési hálózathoz nem szükséges saját, kereskedhető token. A
regisztrációs díj és a termékár külön tétel:

- **regisztrációs díj:** hálózati költség, ellenőrzés és spamvédelem;
- **termékár:** a fejlesztés licence vagy használati joga.

Első megoldásként forint/euró, bankkártya, átutalás vagy opcionális meglévő
kripto használható. Publikus lánc esetén relayer/paymaster fizetheti a gázt a
fejlesztő helyett. A belső ledger sok regisztrációját egy Merkle-gyökérben,
kötegelve lehet később publikus láncra horgonyozni. A díjat így nem kell minden
felhasználónak kriptotárcában tartania.

Saját kereskedhető token csak külön jogi, gazdasági, biztonsági és közösségi
döntés után nyitható meg. Nem előfeltétel és nem része az első hálózati
implementációnak.

Fizetős csomagnál a fizetési bizonylatból minimális, álnevesített,
kriptográfiailag ellenőrizhető licencbizonyíték készülhet. Vásárlás nem jelent
automatikus telepítést vagy jogosultságot.

## Visszaélési és csalási modell

Sem blokklánc, sem aláírás nem garantálja, hogy egy csomag jóindulatú vagy
hibamentes. Védelemként együtt szükséges:

- kiadói identitás, MFA/hardverkulcs és kulcsvisszavonás;
- aláírás és átláthatósági napló;
- reprodukálható, elkülönített build;
- SBOM/CBOM, dependency- és sérülékenységvizsgálat;
- peer review és dokumentált audit;
- karantén és minimális jogosultságú dinamikus teszt;
- egyszer használható capability-jogosultság;
- közösségi értékelés bizonyítéktípusonként, nem egyetlen csillagszámmal;
- Sybil-, kollúzió- és hamisértékelés-védelem;
- canary/staged rollout;
- gyors visszavonás, karantén és last-known-good rollback;
- fizetési letét, visszatérítés és vitarendezés;
- helyi tulajdonosi döntés.

A helyes ígéret nem a csalás lehetetlensége, hanem az eredet ellenőrizhetősége,
a kockázat többrétegű csökkentése, a visszaélés észlelhetősége és hatásának
korlátozhatósága.

## Alapokmány és identitás

A kanonikus Alapokmány nem közönséges piactéri csomag. Derivatívája csak:

- hiteles tulajdonosi módosítással;
- megőrzött eredeti gyökérrel;
- teljes diffel és lineage-dzsel;
- külön ártási/elvi közösségi értékeléssel;
- erős helyi hitelesítéssel;
- verziózva és visszavonható helyi aktiválási döntéssel

jelenhet meg. A közösség értékelhet, de nem írhatja át a kanonikus gyökeret és
nem kényszerítheti alkalmazásra a helyi példányt.

## Fokozatos megvalósítás

| Szakasz | Eredmény | Pénz / publikus lánc |
| --- | --- | --- |
| D16.0 | Háromgépes hálózati belépési kapu elfogadása | nincs |
| D16.1 | Aláírt manifest és hash/CID zárt otthoni hálózaton | nincs |
| D16.2 | Engedélyezett részletlekérés és P2P csomagátvitel | nincs |
| D16.3 | Karantén, ellenőrzés, rollback és visszavonás | nincs |
| D16.4 | Helyi append-only Trust Ledger és konfliktusteszt | nincs |
| D16.5 | Több forrás, közösségi evidence és publisher trust | nincs |
| D16.6 | Publikus lánc kutatása és kötegelt Merkle-horgonyzás | gázköltség |
| D16.7 | Read-only Updates & Capabilities Dashboard | nincs vásárlás |
| D16.8 | Fejlesztői kiadási és licencfolyamat | opcionális díj |
| D16.9 | Marketplace, fizetés, letét és vitarendezés | gazdasági réteg |
| D16.10 | Platform-/feladatspecializált kiadások katalógusa | opcionális ár |
| D16.11 | Alapokmány-derivatívák külön Trust-felülete | nem normál piac |
| D16.12 | Saját token szükségességének külön döntési auditja | alapból elvetve |

## Megállási szabály

Amíg a háromgépes helyi hálózati kapu nincs személyesen elfogadva, ebből a
tervből csak dokumentáció, fenyegetésmodell és interfészterv készülhet. Nem
indul blokklánc, token, Paymaster, publikus csomagközzététel, pénzkezelés vagy
automatikus frissítés.
