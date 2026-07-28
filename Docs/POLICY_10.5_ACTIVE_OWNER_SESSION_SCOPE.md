# POLICY 10.5 — Aktív tulajdonosi munkamenet hatóköre

## Döntés

Az ALL-is-One nem kap tartós vagy rendszerszintű „feloldott módot”.

Egy medium kockázatú `create` vagy `modify` művelet második, külön
jóváhagyási kérdés nélkül készíthető elő csak akkor, ha egyszerre igaz:

- az ALL-is-One helyi munkamenete aktív;
- a Platform friss, feloldott OS-munkamenetet jelez;
- az OS-principal előzetesen az ALL-is-One tulajdonosához van kötve;
- a kérelem azonos tulajdonosi és eszköz-kontextusból érkezik.

Ez nem ad örök jogosultságot. Zárolás, szüneteltetés, alvás/ébredés utáni
bizonytalan állapot, felhasználóváltás vagy principal-eltérés megszünteti az
útvonalat. A Core továbbra is csak rövid életű, egyetlen végrehajtási
próbálkozásra szóló authorizációt ad ki; az Integration ettől még külön,
látható műveletet hajt végre.

## High kockázat

High művelet (`delete`, `automate`) soha nem használhatja az aktív
tulajdonosi munkamenet kedvezményét. Kötelező:

1. a pontos művelethez kötött kérdés: **„Biztos ezt szeretnéd végrehajtani?”**;
2. legfeljebb kétperces, egyszer használható megerősítési ablak;
3. rövid (legfeljebb kétperces), friss, natív Platform-hitelesítési bizonyíték;
4. egyetlen, célhoz kötött Core-authorizáció.

A Core nem kezel jelszót, biometrikus mintát vagy OS-tokent. A Platform csak
az átlátszatlan, időbélyegzett hitelesítési bizonyítékot adhatja át.

## Nyitott bekötés

A macOS/Windows natív friss-hitelesítési adapter és a Dashboard/Interaction
felület későbbi feladata. A jelenlegi Core-szerződés már megakadályozza, hogy
egy high művelet a régi, általános `approve_action` úton átcsússzon.
