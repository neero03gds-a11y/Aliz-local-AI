# INTERACTION 5.31 — Unified Self-Interface Control

## Cél

Az írás, diktálás, folyamatos beszéd, Widget és Dashboard ugyanazon szűk,
Core-validált szerződésen kérhesse az ALL-is-One saját felületének vezérlését.
A kommunikációs csatorna nem jelent jogosultságot: a beszéd pontosan ugyanazt
a cél- és művelet-ellenőrzést kapja, mint az írott kérés.

## Elkészült foundation

```text
helyi Interaction csatorna
        ↓
Dashboard Alpha intent
        ↓
SelfInterfaceControlService
        ↓
ellenőrzött Presentation-utasítás
        ↓
későbbi Dashboard alkalmazás
```

Támogatott első műveletek:

- Dashboard, Widget, statikus vagy orbitális felület megnyitási utasítása;
- ismert funkcióablak megnyitása, bezárása, minimalizálása vagy visszaállítása;
- mentett elrendezés visszaállítása;
- elrendezés alaphelyzetbe állításának külön megerősítést igénylő javaslata;
- írás, diktálás és beszélgetés kommunikációs mód kiválasztása.

## Biztonsági határ

- Az eredmény `presentation_only`; nem hajt végre DOM-, ablakkezelő-, fájl-,
  alkalmazás- vagy rendszerhívást.
- Az eredmény `grants_authority: false`; diktálás vagy felismert hang sem kap
  ettől műveleti jogot.
- Csak előre ismert felület- és ablakazonosító fogadható el.
- Koordináta, méret, dokkolási adat, tetszőleges selector, path vagy parancs
  nem vihető át.
- A későbbi mobil/VPN csatorna addig nem támogatott, amíg nincs hitelesített
  Remote Access session.
- Security-, approval- és platformművelet külön Core/Policy/Action Review
  szerződést igényel.

## Következő bekötési pont

A Dashboard későbbi, külön átadási sprintben alkalmazhatja az ellenőrzött
utasítást a saját helyi állapotára. A Presentationnek vissza kell jeleznie a
végrehajtott vagy elutasított felületi eredményt; a jelen foundation még nem
állítja, hogy a vizuális változás megtörtént.
