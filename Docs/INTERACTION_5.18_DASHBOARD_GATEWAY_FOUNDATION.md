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
- a Hold számára a még érvényes Context reviewk darabszáma és a Core record
  típusainak helyi, tartalommentes darabszáma; a tartós Memory és Knowledge
  működés ettől továbbra is külön, tervezett felelősség;
- a helyi tulajdonosi felülethez a konfiguráltság, megjelenítési név, szerep
  és recovery-plan állapota; nincs jelszó, biometria, opaque platformazonosító
  vagy eszköztitok;
- rövid, efemer aktivitás-összesítés (Core-döntés, Platform-esemény,
  Integration-eredmény) paraméterek és szabad szöveges tartalom nélkül;
- legfeljebb tíz, még látható Core műveleti javaslat összesítése: állapot,
  kockázat, policy-osztály, action és capability, de paraméterek, indoklás és
  identity-adat nélkül;
- őszinte `unknown` monitor- és `planned` kommunikációs terület.

Minden domain eredetjelölést kap: `live`, `preview`, `vision`, `restricted`,
`unknown`, `planned` vagy `error`. A Preview és Vision felület nem állíthat be
magáról hiteles működő képességet.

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
