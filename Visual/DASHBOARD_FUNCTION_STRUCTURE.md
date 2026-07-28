# ALL-is-One Dashboard – funkció- és információstruktúra

## Két egyenrangú megjelenítési mód

1. **Statikus nézet:** részletes, kezelhető munkafelület.
2. **Orbitális nézet:** gyors vizuális állapottérkép és navigációs munkatér.

A két nézet ugyanazt a Core által hitelesített állapotot jeleníti meg, eltérő
formában.

## Statikus Dashboard

- Áttekintés
- Beszélgetés
- Feladatok
- Jóváhagyások
- Képességek
- Rendszerkép
- Monitorok
- Aktivitás
- Tulajdonos és munkamenet
- Beállítások

Minden statikus felületi elem rendelkezik használati és eredetállapottal:

```text
aktív / használható
inaktív
jóváhagyást kér
korlátozott
hiba
PREVIEW / szimulált
VISION / tervezett
```

## Orbitális Dashboard

- **Föld:** ALL-is-One, Core, identitás, rendszerállapot és munkamenet.
- **Gyűrű:** Security, Policy, jogosultság, Trust és jóváhagyás.
- **Hold:** Memory, Knowledge, Context, Storage, mentés és helyreállítás.
- **Műholdak:** állandó rendszerterületek.
- **Siklók:** csak aktív esemény vagy folyamat idején megjelenő objektumok.

Minden orbitális objektum kötelező állapotjelzése:

```text
LIVE
PREVIEW
VISION
UNKNOWN
RESTRICTED
ERROR
```

## Kezelési alapelv

Az orbitális objektumra kattintás témához kötött lebegő ablakot nyit. A
részletes információk, listák, beállítások és Core által előkészített
műveletek ebben az ablakban jelennek meg. Így minden funkció elérhető az
orbitális térből anélkül, hogy az orbitális nézet hagyományos statikus menüvé
válna.

## Kommunikációs módok

Az orbitális és a statikus Dashboard ugyanazt a három, később adapterrel
beköthető kommunikációs szándékot használja:

| Mód | Működés |
| --- | --- |
| Írás | Gépelés → elküldés → szöveges válasz |
| Diktálás | Beszéd → szerkeszthető átirat a chatmezőben → visszaolvasás vagy javítás → explicit elküldés |
| Beszélgetés | Folyamatos, látható hangmunkamenet: beszéd → átirat → válasz → felolvasás |

A diktálás biztonságos „hangos gépelés”: önmagában nem küld el szöveget és
nem indít műveletet. A Beszélgetés külön munkamenet, jól látható `aktív`,
`szüneteltetett` és `leállított` állapottal. A beszédből felismert
rendszervezérlési szándék ugyanazon Dashboard Gateway → Core → Policy →
jóváhagyás útvonalon halad, mint az írott kérés.

## Orbitális interakciós és ablakkezelési szerződés

- A komponenscímke a komponens jobb felső környezetében jelenik meg, takarás
  nélkül.
- A komponens és címkéje közös kattintási/hover cél.
- Hoverkor statikus, halvány kék-cián aura jelzi a kiválasztást; az aura nem
  követi a modell belső forgását.
- Kattintáskor a lebegő munkapanel vizuálisan a komponensből nyílik.
- Bezáráskor ugyanoda húzódik vissza.
- Egyszerre több panel lehet nyitva.
- A panel a fejlécnél fogva mozgatható, a szélén vagy sarkán méretezhető.
- Minden panel stabil komponensazonosítót, eredetállapotot és későbbi
  Gateway-parancshelyet kap.
- A siklók rögzített helyen maradnak, saját hossztengelyük körül foroghatnak.
  Az esemény irányát külön, animált szaggatott fény-nyíl mutatja.

## Aktuális prioritás

A lebegő munkatér funkcionális bekötése előtt a Dashboard teljes vizuális
élményét kell véglegesíteni.
