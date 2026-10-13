# ALL-is-One Core Architecture v0.1

> **2026-10-13-i kiegészítés:** ez a v0.1 történeti szerződés megmarad;
> a benne szereplő kizárások és „következő sprint” nem aktuális készültségi
> állítások. A jelenlegi Core közös composition/lifecycle és authoritygyökér,
> hét külön Alíz/domain/Guard Dog facade-modullal. A Policy és jóváhagyási
> lánc megmaradt. Részletek: [ADR-023](ARCHITECTURE_DECISIONS.md#adr-023--alíz-saját-domainjei-és-cserélhető-képesség-runtime),
> [metódustérkép](ALIZ_CORE_RESPONSIBILITY_SPLIT_2026-10-08.json).

**Állapot:** belső architekturális mérföldkő  
**Dátum:** 2026-07-22  
**Hatály:** ALL-is-One Core alapréteg, a 3.2–3.6 sprintek lezárása után

## Cél és szerep

Ez a dokumentum a Core v0.1-ben lezárt fogalomrendszerét, felelősségi
határait és tudatos kizárásait rögzíti. Nem új működési szabályzat és nem
teljes termékspecifikáció. A későbbi Core-képességek erre az alapra épülnek,
és nem értelmezhetik újra csendben az itt rögzített határokat.

Az ALL-is-One Alkotmánya továbbra is a legmagasabb szintű irányadó dokumentum.
Ez a mérföldkő annak műszaki-architekturális alkalmazását foglalja össze.

## Lezárt alaprendszer

| Réteg | Felelősség | Lezárt sprint |
| --- | --- | --- |
| Core Runtime | Életciklus, EngineRuntime használata, Discovery-alapú Capability Registry és Platform-eseményfogadás. | 3.2 |
| Döntés-előkészítés | `EvaluationRequest` értékelése és indokolt, nem végrehajtható `CoreDecision` / `ActionProposal` létrehozása. | 3.3 |
| Identity & Authorization | Helyi tulajdonos- és felhasználói szerepek, külső hitelesítési eredmény bizalmi szintje, jogosultsági határok. | 3.4 |
| Records | `State`, `Memory` és `Knowledge` elkülönített, metaadatokkal rendelkező memóriabeli rekordjai. | 3.5 |
| Security Foundation | Tulajdonosi folytonossági modell, nem titkos kulcs-szerephivatkozások, eszközbizalom és helyreállítási készültség. | 3.6 |

## Fő működési útvonal

```text
PlatformEvent vagy UserRequest
        ↓
EvaluationRequest
        ↓
Capability → Authorization → Security → Policy → Risk → Approval
        ↓
CoreDecision
        ↓
ActionProposal vagy nincs javaslat
```

Az `ActionProposal` nem parancs és nem végrehajtható művelet. A PlatformEvent
önmagában megfigyelés, nem felhasználói szándék; csak explicit átalakítással
válhat értékelési kéréssé.

## Stabil alapelvek

1. A Core platformfüggetlen: a Platform kizárólag Discovery-adatot és
   `PlatformEvent` eseményeket szolgáltat.
2. A Core minden jelentős döntési előfeltételt látható, strukturált és
   indokolható formában kezel.
3. Jelentős hatású javaslat nem kerüli meg az identity, authorization és
   security határokat.
4. A `State` megfigyelést, a `Memory` múltbeli kontextust, a `Knowledge`
   forrásolt állítást jelent; ezek nem cserélhetők fel.
5. A tulajdonosi identitás nem operációs rendszerhez, eszközhöz vagy központi
   szolgáltatóhoz kötött. A jelenlegi modell azonban még nem végez valódi
   kriptográfiai igazolást.
6. Személyes, hitelesítési és bizalmas adatot csak a szükséges célhoz és a
   megfelelő későbbi adatvédelmi szabályokhoz igazodva szabad megőrizni.
7. A Core v0.1 nem végrehajtó, nem autonóm ügynök és nem AI-provider.

## Tudatosan nem része a v0.1-nek

- tartós vagy titkosított adattárolás;
- valódi kulcsgenerálás, kulcstár, aláírás vagy titkosítás;
- biometrikus és operációsrendszer-szintű hitelesítés;
- helyreállítás, tulajdonosváltás vagy öröklés végrehajtása;
- hálózati eszközkapcsolat, családi szinkronizáció vagy távoli elérés;
- AI-provider integráció, modellválasztás vagy inference;
- Skill Runtime, Skill-végrehajtás vagy általános parancsvégrehajtás;
- tartós auditnapló, backup vagy felhőintegráció.

## Következő építési irány

A következő kijelölt munka a **Sprint 3.7: titkosított helyi perzisztencia és
helyreállítási végrehajtási alapok**. Ennek a v0.1 rekord-, identitás- és
Security Foundation-modellekre kell épülnie; nem szabad ezeket megkerülve
közvetlenül személyes vagy kulcsanyagot tárolnia.

## Kapcsolódó dokumentumok

- [ALL-is-One Alkotmány](Constitution/ALL_IS_ONE_ALKOTMANY.md)
- [Alkotmányértelmezési elvek](Constitution/ALKOTMANYERTELMEZESI_ELVEK.md)
- [Adat- és memóriakezelési szabályzat](DATA_AND_MEMORY_POLICY.md)
- [Security Foundation fenyegetési modell](SECURITY_FOUNDATION_THREAT_MODEL.md)
- [Projektállapot](PROJECT_STATUS.md)
