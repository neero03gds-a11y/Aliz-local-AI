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

A Core statikus snapshot vagy dinamikus evidence provider közül pontosan
egyet fogad. A dinamikus providert minden read-only lekéréskor újra meghívja,
így a Dashboard nem egy indításkor beragadt állapotot lát. Providerhiba,
hibás visszatérési típus vagy hiányzó evidence fail-closed `not_configured`
állapotot eredményez. A Core ezt nem gyorsítótárazza, és a provider nem kap
jóváhagyási vagy végrehajtási hatáskört.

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

## Élő Alpha-összeállítás

A `DeveloperAlphaEvidenceComposer` minden Core/Dashboard lekéréshez ugyanabban
az időpillanatban állítja össze az öt bounded snapshotot. Az Alpha bootstrap
ezt adja dinamikus providerként a Core-nak. A runtime/Core/Dashboard,
írás/diktálás/hangmunkamenet és Action Review állapota ezért frissülhet a futó
munkamenetben anélkül, hogy a Dashboard saját készültségi logikát kapna.

A Distribution release-bizonyíték jelenleg nincs futás közbeni, hiteles
artifactként bekötve. Ezek a mezők szándékosan `false` értékkel blokkolják a
technikai készültséget. Tesztfájl létezése, korábbi CI-siker vagy implementáció
jelenléte önmagában nem változtathatja őket kész állapotra.

A lifecycle artifact sémája és bounded loaderje elkészült. Pontosan négy
bizonyítékot fogad: graceful shutdown, explicit restart, failure-state
publication és startup rollback. Az artifact build identityhez és source
revisionhöz kötött, digest-ellenőrzött, legfeljebb 64 KiB, és csak explicit
runtime környezeti kötésen keresztül olvasható. A macOS release-kapu pontosan
négy megnevezett regressziós teszt JUnit-eredményéből állítja elő; hiányzó,
kihagyott, hibás vagy duplikált tesztet elutasít. A csomagoló csak a saját build
identityjéhez és exact source revisionjéhez tartozó artifactot fogadja, majd a
verifier és a launcher ugyanezt a kötést ellenőrzi és adja át a Core-nak.
Kézzel megadott négy boolean ezért nem válhat release-bizonyítékká.

A Distribution artifact ugyanezt az elvet alkalmazza öt exact kapura:
integritás, platformcsomag-verifikáció, frissítés, rollback és felhasználói
adatmegőrzés. Az artifact platformhoz, build identityhez és source revisionhöz
kötött. A macOS, Windows és Linux natív verifier közös payloadmentes alakra
fordul, de egyik platform bizonyítéka sem használható fel egy másikon. A loader
nem telepít, nem frissít és nem indít rollbacket. Az első valódi artifactot
platformonként a külön release-kapunak kell előállítania.
