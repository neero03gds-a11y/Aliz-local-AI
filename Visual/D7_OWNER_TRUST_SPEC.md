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

## Első indítás

Az első indítás tájékoztató út, nem kötelező ALL-is-One-regisztráció. Három
rövid lépésben elmagyarázza:

1. az aktuálisan feloldott OS-felhasználó a helyi, értelmezhető tulajdonos;
2. a személyes működés és memória alapértelmezésben a géphez kötött;
3. külön megerősítés csak új gépnél, tulajdonosváltásnál vagy magas kockázatú
   műveletnél szükséges.

Az út átugorható és később újra megnyitható. Nem kér új jelszót, kötelező
profiladatot vagy olyan platformhitelesítőt, amelyet az OS már kezelt.

## Navigációs elhelyezés

A személyes és tulajdonosi beállítások nem jelennek meg a rendszerfunkciók
oldalsó navigációjában. A jobb felső profiljel nyitja meg a külön fiók- és
tulajdonosi teret, amelyből elérhető:

- a tulajdonosi központ;
- az opcionális személyes profil;
- az eszközök, mobilprofil, QR-belépés és gépváltás;
- az OS-bizalom, munkamenet és biztonsági megerősítések.

Így a rendszer működési beállításai és a tulajdonos személyes identitási
beállításai vizuálisan és fogalmilag is elkülönülnek.

A profiljel nem fix `G` ikon. A tulajdonos által választott megjelenített nevet
vagy becenevet mutatja, mellette pedig annak kezdőbetűjéből képzett kompakt
azonosító jelenik meg. A Preview ezt az adatot kizárólag helyi megjelenítési
beállításként tárolja; a becenév nem hitelesítési adat és nem módosítja az
Owner ID-t.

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

## Tulajdonosi eszközkezelés

A Tulajdonos felület egy közös Trust Network eszközlistán mutatja:

- az aktuális, helyben megbízható gépet;
- a hitelesített mobil ALL-is-One profilt;
- az újonnan jóváhagyott vagy még függőben lévő gépeket;
- a visszavont, lejárt vagy korlátozott kötéseket.

A tulajdonos ugyanitt kezdeményezheti egy mobilprofil vagy másodlagos eszköz
visszavonását. A valódi visszavonás magas kockázatú Core-művelet, naplózott,
következmény-előnézetet és szükség esetén natív OS-megerősítést igényel. A
Preview csak a várható állapotváltozást szimulálja.

## Nem tárolható adatok

- Apple Account- vagy más platformjelszó;
- OS-jelszó;
- Touch ID- vagy más biometrikus adat;
- visszafejthető hitelesítési titok.
