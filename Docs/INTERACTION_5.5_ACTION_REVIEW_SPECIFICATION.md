# INTERACTION 5.5 — Approved Action Review Surface

**Állapot:** elkészült és személyes macOS-teszttel igazolt: 2026-07-25

## Cél

A már létező Core ActionProposal és ApprovedAction határt a felhasználó
számára előbb láthatóvá, később biztonságosan használhatóvá tenni.

## Miért ez a következő macOS-oldali lépés?

A SKILLS 7.3 már képes egy jól meghatározott macOS-műveletet Core-döntéssé
képezni, és egy Integration kizárólag már elfogyasztott ApprovedActiont tud
végrehajtani. Ez még nem használható személyes felület: a Local Web UI csak
állapotot, képességet és AI-választ kezel.

Az Interaction feladata nem az, hogy megnyissa a Findert vagy döntést hozzon,
hanem hogy a felhasználó pontosan lássa, mit kért, mit értett ebből a rendszer,
milyen műveletet javasol a Core, szükséges-e további megerősítés, és mi lett az
eredmény.

## Felelősségi lánc

Felhasználói explicit cél → Interaction látható kérés és megerősítés → Core
Identity, Capability, Policy, Risk és döntés → ApprovedAction, ha minden
feltétel teljesül → macOS Use Skill és Integration → eredmény vissza a Core-ba
és a felületre.

Az Interaction csak közvetít és bemutat. Nem ír alá, nem hitelesít embert,
nem gyárt engedélyt, és nem hív közvetlenül macOS API-t.

## Első implementációs határ

Az 5.5 első köre nem vezet be álazonosítást vagy automatikus végrehajtást. A
`SECURITY 4.8` által adott, explicit macOS-tulajdonosi kötés szükséges hozzá:
csak a jelenlegi, kötött helyi principal egyezésekor kap a Skill `LOW`
assurance kontextust. A böngésző sem principal-azonosítót, sem nyers
AuthenticationContextet nem kap.

Az első kör kötelezően:

- az ActionProposal emberi, magyar áttekintése;
- támogatott macOS Use műveletek és pontos célok megjelenítése;
- a jelenlegi Identity és Approval előfeltételek őszinte, érthető jelzése;
- a SECURITY 4.6 restricted állapotának tisztelete;
- a végrehajtás hiányzó feltételeinek jelzése, nem megkerülése;
- külön, egyszeri gombnyomásos jóváhagyás az előkészített Core-döntéshez;
- csak a már létező `macos.finder.reveal`, `macos.document.open` és
  `macos.application.open` út használata;
- az alkalmazásindítás kizárólag Platform Discovery által már felismert
  `.app` csomagból választható;
- az Integration kizárólag a Core által kiadott és elfogyasztott,
  rövid-életű `ApprovedAction` alapján indíthat látványos macOS-műveletet.

## Kizárások

- nincs jelszó, Touch ID, biometria vagy saját bejelentkezési képernyő;
- nincs ideiglenes fejlesztői identitás, amely valódi tulajdonosi
  hitelesítésnek tűnne;
- nincs automatikus Finder-, alkalmazás- vagy dokumentumindítás;
- nincs fájlírás, törlés, telepítés, shell vagy távoli művelet;
- nincs tartós személyes beállítás vagy beszélgetési memória.

## Kapcsolódó későbbi döntés

A tényleges végrehajtás kizárólag akkor nyílik meg, amikor a Core hitelesen
kapott aktív, kötött helyi platformkontextust **és** a felhasználó a pontos
javaslatot külön jóváhagyja. A jelenlegi `LOW` assurance kizárólag ezen a
szűk, látható, helyi műveleti körön belül használható. A nagyobb kockázatú
lépésekhez később platformi jelszóhoz vagy Touch ID-hoz igazodó erősebb
mechanizmus kell, második ALL-is-One-jelszórendszer nélkül.
