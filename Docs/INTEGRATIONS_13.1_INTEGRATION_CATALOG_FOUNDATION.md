# INTEGRATIONS 13.1 — Integration Catalog Foundation

**Állapot:** helyi ellenőrzésre kész; Git-rögzítés előtt
**Dátum:** 2026-07-26

## Cél

Az ALL-is-One már meglévő, platform-specifikus Use Integrationjeihez egységes,
Core-tulajdonú, csak olvasható leírókatalógus tartozik. Ez azt válaszolja meg:

> Melyik technikai Integration mely platformon milyen, már regisztrált
> műveletet tud végrehajtani?

Nem azt válaszolja meg, hogy egy művelet most engedélyezett-e.

## Jelenlegi deklarációk

| Integration | Platform | Műveletek |
| --- | --- | --- |
| `macos.visual_use` | macOS | Finder-megmutatás, alkalmazásnyitás, dokumentumnyitás |
| `windows.visual_use` | Windows | Explorer-megmutatás, alkalmazásnyitás, dokumentumnyitás |

Az egyes azonosítók az `OperationContractCatalog` már létező, Core-owned
műveletazonosítóira hivatkoznak. A katalógus nem importál Integration-kódot és
nem hoz létre futtatható parancsot.

## Határ

```text
Integration Catalog
  -> ismert technikai határ leírása

Operation Contract
  -> művelet alakjának és capabilityjének Core-validációja

Policy + Approval
  -> eldönti, hogy egy konkrét kérés végrehajtható-e

Integration
  -> csak az elfogyasztott ApprovedAction egy látható kísérletét végzi el
```

Ezért az „elérhető integrációk” rendszerkérdésre adott válasz nem indíthat
alkalmazást, nem olvas fájlt és nem ad engedélyt.

## Interaction

A felhasználó kérdezheti például:

> „Milyen integrációk érhetők el?”

Az Interaction ezt közvetlenül a Core Integration Cataloghoz irányítja. Nem
AI-válasz, nem provider-kérés és nem bővíti a nyelvi modell hatáskörét.

## Következő irány

Az új alkalmazásintegrációk csak akkor kerülnek ide, amikor saját technikai
határuk, regisztrált Operation Contractjuk, Policy- és jóváhagyási viselkedésük
valamint célzott tesztjük már megvan. A katalógus nem plug-in betöltő és nem
dinamikus képességtelepítés.
