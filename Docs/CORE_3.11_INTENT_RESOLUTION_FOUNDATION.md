# CORE 3.11 — Intent Resolution Foundation

## Cél

Egy `CanonicalIntent` még csak egy címkét tartalmaz. Ez a sprint a címkét a
jelenleg, read-only módon a Platform által szolgáltatott jelöltekkel veti össze.

```text
CanonicalIntent
        ↓
Core → Platform read-only keresés
        ↓
nincs találat | egy cél | több cél
```

## Eredményállapotok

- `not_actionable`: ismeretlen szándékból nincs továbbvihető kérés;
- `not_found`: a jelenlegi Platform-tények között nincs jelölt;
- `resolved`: pontosan egy ellenőrzött helyi cél van;
- `ambiguous`: több ellenőrzött cél van, ezért később választás szükséges.

VS Code-os nyitásnál csak könyvtárjelölt maradhat. Alkalmazásindításnál csak a
Platform Discovery aktuális alkalmazáskatalógusának elemei fogadhatók el.

## Biztonsági határ

A feloldás Core-on belül kezelheti a Platform által adott helyi referenciát a
későbbi műveleti hídhez, de a `describe()` kimenetből abszolút útvonal nem
kerül ki. A feloldás nem választ több jelölt közül, nem készít
`OperationRequest`-et, nem értékel Policy-t és nem hajt végre műveletet.

## Nem része

- Dashboard- vagy Local Web UI-bekötés;
- hasonlósági keresés vagy automatikus szóhasználat-tanulás;
- célválasztás és alkalmazásmegnyitás;
- bármilyen távoli provider-hívás.
