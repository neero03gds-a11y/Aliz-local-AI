# INTERACTION 5.18 — Dashboard Gateway Foundation

**Állapot:** helyi megvalósítás alatt

## Cél

A későbbi statikus és orbitális Dashboard kizárólag a Core hiteles állapotát
olvashassa. A felület nem kaphat közvetlen Platform-, Storage-, provider- vagy
Integration-kezelőt.

## Szerződés

`Core.describe_dashboard()` a `Core.dashboard_gateway.DashboardGateway`
segítségével egy `dashboard_snapshot.v1` pillanatképet készít egy READY Core
nyilvános, csak olvasható felületeiből.

- rendszer, munkamenet és integritás;
- Capability Registry összesített, útvonalmentes állapota;
- provider- és modellkatalógus, titok és kérési tartalom nélkül;
- deklarált Integrációk;
- Core-owned feladatszámok;
- rövid, efemer aktivitás-összesítés (Core-döntés, Platform-esemény,
  Integration-eredmény) paraméterek és szabad szöveges tartalom nélkül;
- legfeljebb tíz, még látható Core műveleti javaslat összesítése: állapot,
  kockázat, policy-osztály, action és capability, de paraméterek, indoklás és
  identity-adat nélkül;
- őszinte `unknown` monitor- és `planned` kommunikációs terület.

Minden domain eredetjelölést kap: `live`, `restricted`, `unknown` vagy
`planned`.

## Tudatos korlátok

- nincs UI, HTTP-végpont vagy Visual bekötés;
- nincs műveletindítás, jóváhagyás, feladatmódosítás vagy providerhívás;
- nincs fájlútvonal, hitelesítő adat, provider prompt vagy alkalmazáskezelő;
- a Monitorok, távoli kommunikáció és tartós Memory még nem válik hamisan
  működő Dashboard-funkcióvá.

## Következő lépés

Egy külön Dashboard Interaction Adapter olvassa majd ezt a szerződést. Csak
utána köthető rá a Visual statikus nézete és az orbitális Föld–gyűrű–Hold
rendszerképe.
