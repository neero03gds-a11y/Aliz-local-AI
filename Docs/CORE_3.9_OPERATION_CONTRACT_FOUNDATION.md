# CORE 3.9 — Operation Contract Foundation

**Állapot:** Implemented baseline
**Dátum:** 2026-07-26

## Cél

Az ALL-is-One ne mondatvariációk alapján közvetlenül cselekedjen. Egy
felhasználói kérésből előbb egy szűk, Core által ismert művelet legyen, amely
egyértelműen meghatározza:

- a művelet típusát;
- a szükséges paramétereket;
- a Capability-t;
- a kockázati hatást;
- azt, hogy melyik Integration hajthatja végre a már jóváhagyott lépést.

## Megvalósított alap

A `Core.operation_contract` a következő, már létező vizuális Use-műveletek
közös, Core-tulajdonú szerződését adja:

| Platform | Művelet | Típus | Capability | Kötelező paraméter |
| --- | --- | --- | --- | --- |
| macOS | `macos.finder.reveal` | megmutatás | `filesystem` | `target_path` |
| macOS | `macos.application.open` | megnyitás | `applications` | `application_path` |
| macOS | `macos.document.open` | megnyitás | `filesystem` vagy kijelölt alkalmazással `applications` | `target_path` |
| Windows | `windows.explorer.reveal` | megmutatás | `filesystem` | `target_path` |
| Windows | `windows.application.open` | megnyitás | `applications` | `application_path` |
| Windows | `windows.document.open` | megnyitás | `filesystem` | `target_path` |

A macOS és Windows Use Skill nem állíthat be tetszőleges Capability-t,
kockázatot vagy paramétert. Az ellenőrzött célparaméterekből egy
`OperationRequest` készül, majd a Core Contract Catalogja választja ki a
megfelelő Capability-t és `ActionImpact.LOCAL` besorolást, mielőtt a már
létező döntési láncot meghívná:

```text
User intent
    ↓
Use Skill validates an existing local target
    ↓
Core Operation Contract
    ↓
EvaluationRequest → CoreDecision → ApprovedAction
    ↓
Platform-specific Integration → execution evidence
```

## Biztonsági határ

- csak a Catalogban előre rögzített művelet kérhető;
- hiányzó vagy váratlan paraméter elutasításra kerül;
- nincs shell, Terminal, PowerShell, flag vagy szabad parancsparaméter;
- a Contract nem hagyja ki az Identity, Security, Policy, ApprovedAction vagy
  Integration határokat;
- a Contract maga nem hajt végre semmit.

## Következő bővítés

Új létrehozási, írási vagy törlési művelet csak külön Contract-bejegyzéssel,
kockázati besorolással, policyval, jóváhagyási felülettel és célzott
Integration-teszttel kerülhet be. Így a rendszer képességei bővülnek, nem egy
általános, korlátlan parancsvégrehajtó nyílik meg.
