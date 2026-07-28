# SECURITY 4.12 — High-risk megerősítési időablak

`HighRiskConfirmationService` egy memóriabeli, döntéshez kötött, alapból két
perces kérési ablakot kezel. Az időablak a tulajdonos által később manuálisan
30 másodperc és 15 perc között állítható. Nem tárol választ tartósan, és nem tárol személyes
hitelesítési adatot.

A `FreshPlatformAuthenticationEvidence` csak átlátszatlan platform-, alany- és
eseményazonosítót, valamint kiadás/lejárat időpontját tartalmazhat. A high
műveleti kapu kizárólag olyan bizonyítékot fogad el, amely:

- ugyanahhoz az ALL-is-One tulajdonoshoz tartozik;
- ugyanahhoz az egyetlen Core high-risk döntéshez van kötve;
- a tulajdonos aktuális, beállított időablakán belüli;
- még nem járt le;
- még nem volt felhasználva.

Az elfogadott bizonyíték egyetlen high-risk authorizációhoz fogy el.

Mielőtt a Platform rendszerablakot kérhetne, a Core a megerősítés után egy
ugyanilyen rövid életű, átlátszatlan `FreshPlatformAuthenticationRequest`
objektumot készít. Ez tartalmazza a platform-azonosítót, a tulajdonosi subjectet,
az egyetlen döntésazonosítót és a kihívásazonosítót, de nem tartalmaz útvonalat,
jelszót vagy biometrikus adatot.
