# CONTEXT 8.1 — Provider Operating Contract Foundation

**Állapot:** Implemented baseline; provider-oldali tükör: Research
**Dátum:** 2026-07-26

## Kiinduló felismerés

Az ALL-is-One természetes nyelvű beszélgetéshez helyi vagy távoli nyelvi
providert használhat. A provider azonban nem az ALL-is-One, nem a rendszer
memóriája és nem rendelkezik saját döntési vagy végrehajtási joggal.

Nem célszerű minden beszélgetést az Alkotmány és a teljes rendszerleírás
átadásával kezdeni. Ugyanakkor a providernek tudnia kell, hogy melyik
rendszernek dolgozik, milyen szerepben van, és mely határokat nem lépheti át.

## Cél

Minden beállított providerhez tartozhasson egy **Provider Operating Contract**:

- helyben, a Core által kezelt és verziózott dokumentum;
- az ALL-is-One identitásának, szerephierarchiájának és alapvető
  kommunikációs szabályainak rövid, providerfüggetlen leírása;
- az átadható adatkategóriák és a tiltott adatok szabályzata;
- annak rögzítése, hogy a modell nyelvi szolgáltató, nem rendszerirányító;
- a providerhez kiadott tartós profil esetleges verziójának és állapotának
  helyi nyilvántartása.

## Koordinált ökoszisztéma elve

Az AI-provider nem elszigetelt külső eszköz, hanem kijelölt, produktív
résztvevő lehet az ALL-is-One ökoszisztémájában. A Core a feladathoz szükséges,
ellenőrzött információt átadhatja neki, hogy a nyelvi értelmezésben,
összefoglalásban vagy strukturált javaslatban segítsen. Az átadás célhoz
kötött, adatminimalizált és ellenőrizhető marad.

A provider nem kapja meg automatikusan a teljes helyi állapotot, és nem kap
döntési vagy végrehajtási jogot. Az eredménye javaslat; annak hitelesítése,
koordinációja és műveleti következménye továbbra is az ALL-is-One Core
felelőssége.

## Megvalósított baseline

Az első helyi alap elkészült:

- a `ProviderOperatingContract` Core-modell azonosítóval és verzióval;
- rövid, nem titkos Provider Passport minden normál AI Context Packben;
- kérésenkénti Handshake az adatútvonalról, a megosztási határokról és a
  beszélgetési módról;
- diagnosztikai nézetben látható szerződés- és Handshake-metaadat;
- nincs provider-oldali írás, memória vagy automatikus profiltelepítés.

## Három szintű kontextusmodell

### 1. Provider Passport

Ritkán változó, rövid, verziózott szerep- és működési kivonat:

- host rendszer: ALL-is-One;
- authority: az ALL-is-One Core;
- provider szerepe: nyelvi értelmezés és válaszgenerálás;
- a provider nem kap rendszerhatáskört;
- az Alkotmányra és a szerződésre hivatkozó verzióazonosító.

Ez a kivonat beállításkor átadható provider-specifikus profilnak, ha az adott
provider ezt támogatja és a felhasználó ezt engedélyezi. Nem helyettesíti a
helyi dokumentumot.

### 2. Request Handshake

Minden AI-kéréshez rövid, aktuális jelzés kerülhet:

- `contract_version` és opcionális tartalomhash;
- beszélgetési mód: közvetlen AI-beszélgetés, Core-kérdés vagy
  AI-segített szándékfordítás;
- adatútvonal: local vagy remote;
- a memória- és munkaterület-megosztás aktuális állapota;
- az adott kérésre vonatkozó engedélyek.

Ez biztosítja, hogy stateless API esetén is egyértelmű legyen a szerephatár,
anélkül hogy teljes kézikönyvet küldenénk.

### 3. Task Context Pack

Csak az adott feladathoz szükséges, Core által jóváhagyott tények:

- például egy kiválasztott rendszerállapot, projektösszefoglaló vagy
  felhasználó által engedélyezett részlet;
- forrás- és eredetjelöléssel;
- minimális adattovábbítással;
- a kérés befejeztével nem válik automatikusan tartós provider-memóriává.

## Három beszélgetési mód

1. **AI-beszélgetés ALL-is-One-on keresztül.** A modell közvetlenül válaszol
   a felhasználónak; a Core az adatútvonalat, a szerződést és a megosztási
   szabályokat felügyeli.
2. **ALL-is-One rendszerkérdés.** A Core és Skillek hiteles helyi tényekből
   adnak választ; a modell legfeljebb megfogalmazhatja a választ, kijelölt
   kontextussal.
3. **Műveleti kérés.** A modell szűk szándékot fordíthat, de csak a Core
   választ helyi jelöltet, alkalmaz szabályt, kér jóváhagyást és indít
   Integrációt.

## Adat- és bizalmi határ

| Adat | Providernek átadható? |
| --- | --- |
| Rövid, általános rendszer-szerepleírás | Igen, a választott szerződés szerint |
| Alkotmány verziója és nyilvános alapelvei | Igen, szükség szerint |
| Aktuális felhasználói üzenet | Igen, explicit remote engedéllyel |
| Helyi fájlútvonal, munkaterület, memóriatartalom | Csak külön, feladatspecifikus engedéllyel |
| API-kulcs, hitelesítőadat, titkosított tároló | Soha |
| Canonical local state teljes tartalma | Soha automatikusan |

## Provider-oldali tartósság

A provider-fiók vagy API-kulcs azonosítja a használatot, de nem egyenlő
biztonságos, kanonikus ALL-is-One-memóriával. A jelenlegi adapter stateless
módban működik.

Később lehet opcionális, felhasználó által engedélyezett **Provider Contract
Mirror**, amely egy provider-oldali profilban vagy tartós beszélgetési
beállításban őrzi a Provider Passportot. Ennek feltétele:

- a helyi szerződés marad az eredeti és mérvadó példány;
- a helyi rendszer nyilvántartja a kiadott verziót és annak állapotát:
  `not_deployed`, `deployed`, `outdated` vagy `unverifiable`;
- szerződésmódosításkor újra ki kell adni vagy a tükröt érvénytelennek kell
  jelölni;
- a felhasználó bármikor kikapcsolhatja és törölheti a provider-oldali tükröt;
- a provider által adott válasz soha nem bizonyítja önmagában, hogy a tükör
  helyes vagy naprakész.

## Következő tervezési kérdések

1. Mely provider-ek támogatnak valóban tartós profilt vagy kontextust az API
   használati módjában?
2. Milyen formában legyen a contract ID: verzió, hash vagy mindkettő?
3. Milyen felületen lássa a felhasználó, hogy az adott beszélgetés AI-chat,
   Core-kérdés vagy műveleti kérés?
4. Mely Context Packek küldhetők távoli providernek, és melyek maradnak
   kizárólag helyiek?

## Kizárások

- nincs automatikus provider-memória;
- nincs teljes Alkotmány minden kérésben;
- nincs titkos adat vagy teljes helyi állapot átadása;
- nincs modellre ruházott Core-, Security- vagy Integrációs hatáskör;
- nincs automatikus önmódosítás.
