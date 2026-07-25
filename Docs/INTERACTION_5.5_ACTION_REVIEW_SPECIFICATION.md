# INTERACTION 5.5 — Approved Action Review Surface

**Állapot:** tervezett; SECURITY 4.7 után nyitható meg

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

Az 5.5 első köre még nem vezethet be álazonosítást vagy automatikus
végrehajtást. Előbb a SECURITY 4.7-nek tartósan létre kell hoznia a helyi
tulajdonosi identitást. Az élő végrehajtás előfeltétele ezen felül a későbbi,
platform által igazolt jelenléti kontextus is.

Az első kör kötelezően:

- az ActionProposal emberi, magyar áttekintése;
- támogatott macOS Use műveletek és pontos célok megjelenítése;
- a jelenlegi Identity és Approval előfeltételek őszinte, érthető jelzése;
- a SECURITY 4.6 restricted állapotának tisztelete;
- a végrehajtás hiányzó feltételeinek jelzése, nem megkerülése.

## Kizárások

- nincs jelszó, Touch ID, biometria vagy saját bejelentkezési képernyő;
- nincs ideiglenes fejlesztői identitás, amely valódi tulajdonosi
  hitelesítésnek tűnne;
- nincs automatikus Finder-, alkalmazás- vagy dokumentumindítás;
- nincs fájlírás, törlés, telepítés, shell vagy távoli művelet;
- nincs tartós személyes beállítás vagy beszélgetési memória.

## Kapcsolódó későbbi döntés

A tényleges végrehajtás csak akkor nyílik meg, amikor a Core hitelesen tudja,
hogy a helyi felhasználói kontextus megfelel a meglévő Identity és Approval
előfeltételeinek. Ennek megoldása platformi jelszóhoz vagy Touch ID-hoz
igazodhat, de nem hozhat létre második ALL-is-One jelszórendszert.
