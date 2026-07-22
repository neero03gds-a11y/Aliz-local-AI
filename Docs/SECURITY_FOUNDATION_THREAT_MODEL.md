# ALL-is-One Security Foundation fenyegetési modell

**Verzió:** 0.1
**Állapot:** Sprint 3.6 megvalósított alap
**Hatály:** ALL-is-One Core Security Foundation

## Cél

Ez a dokumentum a tulajdonosi identitás, a megbízható eszközök és a későbbi
kriptográfiai kulcs-életciklus fenyegetési határait rögzíti. Nem valósít meg
kriptográfiát, távoli kommunikációt vagy tartós adattárolást.

## Védendő értékek

- a tulajdonosi identitás folytonossága;
- a megbízható eszközök állapota;
- a későbbi adatkulcsok és helyreállítási terv integritása;
- a tulajdonosi jóváhagyások és bizalmi események ellenőrizhetősége;
- más felhasználók személyes adatainak elkülönítése.

## Vizsgált helyzetek

- elveszett vagy ellopott eszköz;
- visszavont vagy újratelepített eszköz;
- hiányzó vagy elégtelen hitelesítési bizonyíték;
- helyreállítási terv hiánya vagy elavulása;
- későbbi kulcscsere és eszközregisztráció;
- jogosulatlan kísérlet új eszköz vagy érzékeny művelet jóváhagyására.

## Bizalmi állapotok

- `TRUSTED`: az eszköz a nyilvántartott bizalmi lánc része;
- `PROTECTED`: nem áll rendelkezésre elég ellenőrizhető bizalmi bizonyíték,
  ezért az érzékeny műveletek és a szinkronizáció nem alkalmazhatók;
- `LOST`: csak tulajdonosi vagy később hitelesített esemény jelölheti meg;
- `REVOKED`: végleg visszavont eszköz; csak új eszközregisztrációval váltható ki.

Ezek az állapotok nem állítják, hogy a rendszer felismerte a kártevőt vagy a
valós fizikai lopást. A Protected Mode csak a jövőbeli működést korlátozhatja;
korábban kiszivárgott adatot nem képes visszavonni.

## Biztonsági garanciák határa

A rendszer nem ígér védelmet teljesen kompromittált operációs rendszer vagy
fizikai hozzáféréssel rendelkező támadó ellen. A későbbi platformkulcstárak,
hardveres hordozók és titkosított tárolás csökkenthetik a kockázatot, de ezek
nem részei ennek a sprintnek.

## Kulcsszerepek

- **Owner Root Key:** a tulajdonosi identitás, átadás, helyreállítás és
  Alkotmány-változat hitelesítésének jövőbeli gyökere;
- **Device Key:** egy adott eszköz jövőbeli hitelesítésének kulcsa;
- **Data Key:** személyes memória, tudás és más adatok későbbi titkosításának
  kulcsa.

A 3.6 csak e szerepek és életciklusuk strukturált modelljét tartalmazza; nem
tárol titkos kulcsot és nem hajt végre aláírást vagy titkosítást.

## Helyreállítás

A helyreállítási terv állapota lehet `NOT_CONFIGURED`, `CONFIGURED`,
`VERIFIED` vagy `REVIEW_REQUIRED`, utolsó ellenőrzési időponttal. A terv
később több módszert támogathat, de a 3.6 nem tárol helyreállítási kulcsot,
mondatot, kapcsolatot vagy öröklési adatot.

Helyreállítási terv hiányában nincs automatikus vagy központi helyreállítás.
Elveszett tulajdonosi folytonosság mellett új identitás hozható létre, de a
korábbi lánc folytatása nem állítható.

## Kizárások

Nem része: Keychain, Secure Enclave, TPM, FIDO2, passkey, biometria,
kulcsgenerálás, privát kulcsok, titkosított memóriaadatbázis, felhőmentés,
backup, szinkronizáció, blokklánc, többes aláírás, automatikus öröklés,
távoli eszközkapcsolat vagy adattörlés.
