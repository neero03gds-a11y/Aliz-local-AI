# SECURITY 4.7 — Local Owner Identity Foundation

**Állapot:** megvalósítás alatt

## Cél

Egy ALL-is-One példányhoz egyetlen, helyileg létrehozott tulajdonosi identitás
tartós és ellenőrizhető visszaállítása minden újraindításkor.

## Megvalósított határ

- Az első beállítás kifejezett helyi felhasználói művelet.
- A felhasználó csak egy helyi megjelenítési nevet ad meg.
- Az ALL-is-One véletlen, saját tulajdonos-azonosítót hoz létre.
- A minimális identitásrekord a meglévő macOS Keychain-kulcsú, titkosított
  Storage adattárba kerül.
- A normál indítás ezt a rekordot ellenőrzi, majd ugyanazzal a tulajdonosi
  azonosítóval építi fel az Identity Registryt és a Security Foundationt.
- Hiányzó, sérült vagy védett adattár nem kerül felülírásra.
- Már létrehozott tulajdonos nem írható felül ezzel a folyamattal.

## Apple platformi tulajdonosi modell

Az első, tudatos összekapcsolás után a macOS-be bejelentkezett, platform által
hitelesített felhasználó az ALL-is-One helyi tulajdonosi és teljes jogú
használati kontextusának alapja. Az ALL-is-One nem kér külön jelszót.

Ez nem ad felhatalmazást néma első beállításra: több macOS-fiókos gépen az
első összekapcsolásnak látható és kifejezett felhasználói műveletnek kell
lennie.

## Amit nem tárolunk

- macOS-fióknevet automatikus felismerésből;
- jelszót;
- Touch ID-, Face ID- vagy más biometrikus adatot;
- helyadatot vagy személyes eszközprofilt.

## Kizárások

- nincs saját ALL-is-One bejelentkezési képernyő;
- nincs platformos jelszó- vagy biometriaellenőrzés;
- nincs több felhasználó, tulajdonosátruházás vagy recovery folyamat;
- nincs élő alkalmazás-, Finder- vagy dokumentumművelet engedélyezése.

## Következő biztonsági függőség

A SECURITY 4.8 Local Platform Authentication Context a már létező helyi
tulajdonost egy macOS által igazolt, rövid életű jelenléti állapothoz kapcsolja.
A rendszer nem hoz létre második ALL-is-One-jelszórendszert. A kockázatosabb
műveleteknél a platform kérhet új, saját hitelesítést.
