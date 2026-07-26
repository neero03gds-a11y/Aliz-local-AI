# INTEGRATIONS 13.2 — macOS Shortcuts Catalog Foundation

**Állapot:** helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt

## Cél

Az ALL-is-One ne építse újra minden macOS-alkalmazás saját automatizálását,
amikor a Shortcuts már közös, felhasználó által kezelhető automatizálási
felületet ad. Az első lépés azonban csak azt igazolja, milyen Shortcutok
érhetők el helyben.

## Megvalósított határ

```text
macOS /usr/bin/shortcuts list
→ Platform macOS adapter: névlista
→ Core: bounded, ellenőrzött tény
→ Interaction: embernek olvasható katalógus
```

- a Platform csak a natív parancs kimenetét fordítja névlistává;
- a Core legfeljebb 50 egyedi nevet ad tovább;
- a felhasználó kérdezheti: „Milyen Shortcuts vannak elérhetőek?”;
- a lista nem indít, szerkeszt, exportál vagy vizsgál meg Shortcutot;
- nincs AI-hívás, jogosultság, Action Proposal vagy háttérfolyamat.

## Miért Integration Foundation?

A Shortcuts a későbbi alkalmazás-integrációk közös hídja lehet. Nem maga a
Platform vezérli az alkalmazásokat: a Platform csak natív tényeket szolgáltat,
a Core pedig majd külön Policy- és jóváhagyási szerződés alapján dönthet egy
szigorúan kijelölt Shortcut futtatásáról.

## Következő lépés

`INTEGRATIONS 13.3` csak külön döntés után nyílhat meg: explicit név szerinti
Shortcut-javaslat, a Shortcuts-katalógus újraellenőrzése, Core Policy,
egyszer használatos jóváhagyás és látható futtatási eredmény. Sem általános
shell, sem tetszőleges parancs nem része ennek az útnak.
