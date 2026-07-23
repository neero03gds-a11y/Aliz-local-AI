# macOS Storage Adapter — technikai terv

**Állapot:** Sprint 3.7 megvalósított első változat  
**Dátum:** 2026-07-23  
**Hatály:** első, helyi macOS Storage Adapter

## Határ és felelősség

A macOS adapter kizárólag a titkosított adattár technikai megnyitását, tárolását és védelmét végzi. Nem értelmezi a rekordok üzleti jelentését, nem dönt hozzáférésről, nem küld adatot hálózatra, és nem kezel valós felhasználói beállítást a fejlesztés során.

## Kiválasztott első megvalósítás

### Kulcstárolás

- Az adattárhoz tartozó véletlen adatkulcs nem kerül az adattárfájlba.
- macOS-en egy `kSecClassGenericPassword` Keychain-elem tárolja az adatkulcsot.
- A Keychain szolgáltatás- és fiókazonosítója generikus, a store-azonosító alapján képzett technikai hivatkozás; nem tartalmaz felhasználónevet vagy egyéb személyes adatot.
- A Python Core a `KeyStore` interfészt ismeri. A macOS adapter egy kis Swift helperen keresztül a `SecItem` API-t használja. Ezzel a Python-réteg nem kap PyObjC-függőséget, a platformos rész pedig a natív Security frameworkben marad.
- A fejlesztési tesztek csak átmeneti, véletlen azonosítójú tesztkulcsot használhatnak, és takarítás után eltávolítják azt. Valódi helyi adattár vagy kulcs kizárólag a későbbi első beállításkor jön létre.

Az Apple Keychain Services kis méretű titkok titkosított tárolására szolgál; a generikus jelszóelem megfelelő nem-fiókjellegű kulcsanyaghoz. [Apple Keychain Services](https://developer.apple.com/documentation/security/keychain-services/), [generic password item](https://developer.apple.com/documentation/security/ksecclassgenericpassword)

### Titkosítás és integritás

- Az első fájlformátum egyetlen teljes rekord-pillanatképet tárol.
- A titkosítás **AES-256-GCM**, minden írásnál új, kriptográfiailag véletlen, 96 bites nonce-szal.
- A nyílt fejlécet a ciphertexthez kapcsolt, hitelesített kiegészítő adatként (AAD) is védi. A fejléc módosítása ezért megnyitási hibát okoz.
- A Python `cryptography` csomag `AESGCM` implementációját használjuk; az adapter nem készít saját titkosítási primitívet.

Az AES-GCM egyszerre ad titkosságot és integritást, ugyanakkor egy kulcs alatt a nonce ismétlése tilos. [Cryptography AEAD dokumentáció](https://cryptography.io/en/stable/hazmat/primitives/aead/)

### Önaznosító, minimalista fejléc

```text
magic: "ALLIS_STORE"
format_version: 1
store_id: véletlen UUID
nonce: Base64
ciphertext: Base64
```

A fejléc nem tartalmaz tulajdonosi azonosítót, rekordot, dátumot vagy egyéb személyes adatot. A `magic`, a verzió és a `store_id` önmagában még nem ad hozzáférést a tartalomhoz.

### Fájlhely és atomikus írás

- Éles macOS adattár: `~/Library/Application Support/ALL-is-One/stores/`.
- A 3.7 nem fogad be személyes, beégetett útvonalat; tesztben kizárólag ideiglenes könyvtár használható.
- Íráskor ugyanabban a célkönyvtárban egyedi ideiglenes fájl jön létre, teljesen kiíródik és `fsync` után atomikus `replace` művelettel váltja fel a korábbi fájlt.
- Sikertelen írás a korábbi fő adattárat nem módosíthatja. Az esetleges ideiglenes maradvány nem válhat fő adattárrá.

Az Apple a cserélendő fájllal azonos könyvtárban létrehozott, egyedi átmeneti fájlt javasol adatvesztés elleni cseréhez. [File replacement](https://developer.apple.com/documentation/foundation/filemanager/replaceitemat%28_%3Awithitemat%3Abackupitemname%3Aoptions%3A%29?changes=l_8)

### Protected Mode és hibaút

Az adapter `PROTECTED` állapotba kerül, ha a fejléc ismeretlen, a formátum nem támogatott, a Keychain-kulcs hiányzik, vagy az AES-GCM integritásellenőrzése nem sikerül. Ilyenkor nem ír, nem migrál, nem töröl és nem próbál automatikus javítást. A Core csak a Storage állapotát kapja meg; export vagy helyreállítás külön későbbi, jóváhagyott folyamat.

### Migráció és rollback

Az első formátum már hordoz verziót, de tényleges régi formátum-migráció csak akkor készül, amikor új formátum jelenik meg. A migráció a régi adattár érintetlen meghagyásával, külön új példányon dolgozik; csak teljes ellenőrzés után váltható át rá. A rollback ezért az eredeti példány megtartásával lehetséges.

## Kötelező tesztek

1. generikus adattár létrehozása, lezárása és újbóli megnyitása;
2. rekordok titkosított tartósítása és visszaolvasása;
3. Session-rekord kihagyása és lejárt Temporary-rekord eltávolítása;
4. módosított ciphertext, fejléc vagy hibás kulcs → `PROTECTED`;
5. szimulált írásmegszakítás → a korábbi fő adattár megnyitható marad;
6. ismeretlen verzió → `PROTECTED`, írás nélkül;
7. Keychain tesztkulcs törlése teszt után.
