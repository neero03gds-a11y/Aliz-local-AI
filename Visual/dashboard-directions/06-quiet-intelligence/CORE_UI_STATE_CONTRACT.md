# Quiet Intelligence — Core/UI állapotszerződés

## Aktuális bekötési határ

A prototípus nem olvas Core-, Gateway-, Platform Adapter- vagy Alpha-adatot és
nem küld valódi műveletet. Minden megjelenített érték `PREVIEW`.

## Későbbi bemeneti szerződés

| Mező | Értékek | UI-követelmény |
| --- | --- | --- |
| `origin` | `LIVE`, `PREVIEW`, `VISION`, `BLOCKED`, `UNKNOWN` | Mindig szövegesen látható. |
| `freshness` | `fresh`, `stale`, `loading`, `unavailable`, `unknown` | Szín, vonalminta és felirat együtt. |
| `worldState` | `idle`, `listening`, `dictating`, `conversation`, `processing`, `speaking`, `warning`, `offline`, `blocked`, `locked` | A védjegyforma fénye és olvasható állapotszöveg együtt. |
| `workspace` | kanonikus funkcióazonosító | A Quiet Reveal saját fényjeléből nyílik. |
| `operationIntent` | műveleti szerződés | Csak szándék; végrehajtást nem állíthat. |
| `approvalState` | `not_required`, `required`, `pending`, `approved`, `rejected`, `expired` | Külön review-felület, adatút és kockázat. |

## Adapterelv

A későbbi adapter csak adatot és intentet adhat át. Nem adhat át Dashboard Shell
geometriát, panelt, fejlécet, navigációt vagy animációt.

```text
Core/Gateway snapshot
→ Quiet Intelligence adatadapter
→ világállapot és tartalom
→ saját Quiet Reveal / Workspace / Communication megjelenítés
```
