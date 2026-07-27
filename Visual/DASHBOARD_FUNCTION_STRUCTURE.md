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

## Aktuális prioritás

A lebegő munkatér funkcionális bekötése előtt a Dashboard teljes vizuális
élményét kell véglegesíteni.
