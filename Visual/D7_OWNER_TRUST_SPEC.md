# D.7 — Owner és helyi OS-bizalom

## Alapelv

Az operációs rendszer által hitelesített helyi felhasználó az ALL-is-One
értelmezhető tulajdonosa.

Az ALL-is-One:

- nem készít kötelező külön identitást;
- nem kér külön jelszót normál használathoz;
- nem kéri és nem tárolja a platformfiók jelszavát;
- elfogadja az OS által már feloldott helyi munkamenetet;
- csak valódi kockázatnál kér natív OS-megerősítést.

## Normál munkamenet

Az OS által hitelesített tulajdonos további belépés nélkül használhatja:

- a Dashboardot;
- a helyi chatet;
- a rendszerállapot megfigyelését;
- a Preview-funkciókat;
- az alacsony kockázatú felületi műveleteket.

## Újrahitelesítés

Natív OS-megerősítés csak indokolt esetben jelenik meg:

- magas kockázatú művelet;
- tulajdonosváltás;
- távoli hozzáférés engedélyezése;
- biztonsági szabály módosítása;
- érzékeny adat külső providerhez küldése.

Az újrahitelesítést a platform végzi, például Touch ID vagy rendszerhitelesítés
segítségével. A Dashboard csak a felhasználói szándékot jelzi.

## Preview és hitelesség

A D.11 és a natív platformadapter előtt az OS-identitás és munkamenet állapota
`PREVIEW` vagy `VISION`. A felület nem állíthatja, hogy az OS-principal
hitelesített, amíg ezt valódi adapter nem igazolja.

## Távoli hozzáférés

A helyi tulajdonosi munkamenet nem jelent automatikus távoli hozzáférést.
Távoli használathoz külön szükséges:

- eszközkötés;
- Trust Network;
- VPN vagy más védett csatorna;
- megfelelő assurance;
- tulajdonosi engedély.

## Tulajdonosi folytonosság

Ugyanazon a megbízható gépen nincs ALL-is-One-bejelentkezés, ha együtt
érvényes:

- a korábban létrehozott Owner ID;
- az eszközhöz kötött kulcs;
- az OS által feloldott helyi principal;
- az érvényes helyi tulajdonosi kötés.

Az OS-felhasználó megjelenített neve vagy profilképe változhat anélkül, hogy a
tulajdonosi folytonosság automatikusan megszakadna.

## Opcionális tulajdonosi adatok

Megadható:

- megjelenített név;
- opcionális kapcsolattartási cím;
- megbízható eszköz neve;
- helyreállítási értesítési preferencia.

Ezek kényelmi és helyreállítási adatok. Nem helyettesítik az Owner ID-t,
eszközkulcsot vagy natív hitelesítést.

## Gépváltás

Új telepítésnél vagy új eszközön tulajdonosi átkötés szükséges. Az egyező név,
e-mail-cím vagy rendszergazdai szerepkör önmagában nem elegendő.

Lehetséges átkötési út:

1. passkey;
2. meglévő megbízható eszköz jóváhagyása;
3. QR-kódos jóváhagyás egy már hitelesített mobil ALL-is-One profillal;
4. helyreállítási kulcs vagy biztonsági eszköz;
5. különálló új ALL-is-One példány létrehozása.

Tulajdonosátadás csak külön, kifejezett és magas kockázatú műveletként
végezhető.

## QR-kódos mobil belépés

A QR-kód csak akkor használható új gépes ALL-is-One-bejelentkezéshez, ha a
tulajdonosnak már van hitelesített, aktív mobil ALL-is-One profilja. A QR-kód
nem önálló hitelesítő és nem hoz létre automatikusan új profilt.

Tervezett folyamat:

1. az új gép egyszer használatos, rövid lejáratú párosítási kérést mutat;
2. a tulajdonos a mobil ALL-is-One alkalmazással beolvassa;
3. a mobilprofil igazolja a meglévő tulajdonosi kötést;
4. a tulajdonos mobilon kifejezetten jóváhagyja az új gépet;
5. a Core létrehozza az új eszközkötést és naplózza az eseményt.

A QR-kód nem tartalmazhat Owner ID-t, privát kulcsot, jelszót, tartós VPN-
hitelesítőt vagy személyes adatot. A kérés legyen egyszer használatos,
visszajátszás ellen védett, rövid lejáratú, visszavonható, és mindkét eszközön
azonos ellenőrző kódot kell megjelenítenie.

Mobil ALL-is-One profil hiányában a QR-belépés nem ajánlható fel működő
hitelesítési útként; ilyenkor passkey, megbízható eszköz vagy helyreállítás
szükséges.

## Nem tárolható adatok

- Apple Account- vagy más platformjelszó;
- OS-jelszó;
- Touch ID- vagy más biometrikus adat;
- visszafejthető hitelesítési titok.
