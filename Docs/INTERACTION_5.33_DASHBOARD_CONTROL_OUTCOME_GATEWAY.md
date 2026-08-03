# INTERACTION 5.33 — Dashboard Control Outcome Gateway

**Dátum:** 2026-08-03
**Állapot:** helyi implementáció és célteszt kész

## Cél

Az `INTERACTION 5.31` Core-validált sajátfelület-utasítása és az
`INTERACTION 5.32` korrelált outcome-szerződése között valódi, tokenvédett
Developer Alpha Gateway-kapcsolat legyen.

## Elkészült

- a Core legfeljebb 256 függő felületi utasítást tart nyilván;
- a függő utasítás öt perc után lejár és automatikusan törlődik;
- ugyanaz az utasításazonosító nem regisztrálható kétszer;
- a Dashboard kizárólag a privát Alpha munkamenettokennel jelenthet outcome-ot;
- az outcome csak pontos instruction ID, intent és target egyezésnél fogadható el;
- a sikeresen elfogadott outcome egyszer használható, majd a függő rekord törlődik;
- a megerősítésre váró `layout.reset` nem jelenthető végrehajtottnak;
- az outcome továbbra is `system_operation: false`: nem bizonyít platform- vagy
  rendszer-műveletet.

## Új helyi végpont

```text
POST /api/dashboard/control/outcome
```

A végpont ugyanazt a rövid életű Dashboard Alpha tokent igényli, mint a többi
élő Dashboard Gateway-művelet.

## Tudatos határ

Ez a sprint még nem módosítja a vizuális Dashboard állapotát. A következő
`INTERACTION 5.34 — Dashboard Control Application` feladata az engedélyezett
utasítások tényleges Presentation-oldali alkalmazása és az itt elkészült
outcome-végpont meghívása. A Visual prototípus párhuzamos módosításait ez a
sprint nem érinti.
