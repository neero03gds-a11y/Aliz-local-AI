# Developer Alpha Product Journey Readiness

Ez a szerződés a használható Alpha öt kötelező szakaszát egyetlen, rendezett,
gépileg olvasható állapotképpé fogja össze. Nem supervisor, nem műveletvégrehajtó
és nem release-döntő.

## Invariánsok

- Csak explicit technikai check számít bizonyítéknak.
- Egy blokkolt check az adott teljes szakaszt blokkolja.
- A személyes tesztigény nem technikai hibaként, hanem külön állapotként jelenik meg.
- `technical_ready` soha nem jelenti azt, hogy `personally_accepted`.
- `release_ready` csak mindkettő teljesülésekor lehet igaz.
- A Dashboard csak payloadmentes, read-only állapotot kap.
- A riport sem jóváhagyást, sem platformműveletet, sem frissítést nem indíthat.

## Következő implementációs hullám

Az evidence builder az öt szakasz bounded állapotképeit explicit checkekké
alakítja. Csak a pontos `true`, `ready` és nem üres build identity fogadható el;
hiányzó mező vagy például szöveges `"yes"` fail-closed blokkolást eredményez.
Minden állapotkép exact sémát, megnevezett forrást, időzónás `observed_at` és
`valid_until` időt hordoz. Jövőből érkező, lejárt vagy hibás sémájú bizonyíték
nem használható készültségi állításra.

Az elfogadott források:

- supervisor/Core/Dashboard runtime status;
- írás/diktálás/beszélgetés és shared-context readiness;
- proposal/approval/execution-outcome/audit állapot;
- graceful shutdown/restart/failure/startup rollback állapot;
- integrity/package/update/rollback/data-preservation állapot.

A következő hullám feladata, hogy a futó Alpha összeállítója ezeket a már
létező komponensek friss snapshotjaiból adja át a Core-nak. A builder maga
nem kérdez platformot és nem végez műveletet.

## Bounded forrásadapterek

Az öt forrásadapter már elkészült. A runtime-adapter a supervisor jelentését,
a Core állapotát és a Dashboard indulását kapcsolja össze. A kommunikációs
adapter csak útvonal-készültséget vesz át; hangot, átiratot vagy üzenetet nem.
Az operation-adapter az Action Review, approval, execution outcome és
payloadmentes audit szerződésazonosságát ellenőrzi. A lifecycle-adapter csak
automatizált regressziós bizonyítékot fogad. A Distribution-adapter exact
preflight- és platform-verifier sémából építkezik.

Ezek továbbra is passzív adapterek: nem indítanak hangot, műveletet,
telepítést, frissítést vagy rollbacket.
