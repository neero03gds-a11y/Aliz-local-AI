# INTERACTION 5.32 — Self-Interface Control Outcome Contract

## Cél

A Dashboard ne csak megkapjon egy Core-validált felületi utasítást, hanem az
utasítás pontos azonosítójához kötve, strukturáltan jelezze vissza annak valós
eredményét. Az ALL-is-One csak ilyen visszajelzés után állíthatja, hogy a
vizuális változás megtörtént.

## Szerződés

```text
self_interface_control.v1
        ↓ exact instruction_id / intent / target
Presentation alkalmazás
        ↓
self_interface_control_outcome.v1
```

Lehetséges eredmények:

- `applied` — a Presentation alkalmazta;
- `rejected` — nem alkalmazta, indok kötelező;
- `failed` — megpróbálta, de hibázott, indok kötelező;
- `confirmation_required` — a felületi változás megerősítésre vár.

## Biztonsági és igazsághatár

- Eltérő instruction ID, intent vagy target nem fogadható el.
- Outcome kizárólag `dashboard_presentation` forrásból érkezhet.
- Megerősítetlen layout-reset nem jelölhető alkalmazottnak.
- A megerősítés csak az eredeti felületi utasítást teszi alkalmazhatóvá; nem
  ApprovedAction, és nem ad rendszer- vagy platformjogot.
- Az outcome payloadmentes, nem tartalmaz beszélgetést, koordinátát, fájlutat
  vagy végrehajtási handle-t.

## Még nem része

A Dashboard eseményfigyelőjének tényleges bekötése és az outcome visszaküldése
külön Presentation-integráció. Ez a sprint csak a Core-oldali, tesztelhető
igazságszerződést készíti elő.
