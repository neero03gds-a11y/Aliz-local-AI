# INTEGRATIONS 13.3 — Approved Shortcut Execution Foundation

**Állapot:** helyi implementáció és automatizált ellenőrzés kész; személyes,
valódi Shortcut-teszt és Git-rögzítés előtt.

## Cél

Az ALL-is-One egy már helyben felismert macOS Shortcutot kizárólag a meglévő
Core-döntési láncon keresztül indíthasson. A Shortcut tartalma és lehetséges
mellékhatása nem értelmezhető automatikusan biztonságosnak, ezért ez nem a
Finder- vagy alkalmazásnyitás low-risk útja.

## Műveleti határ

```text
Platform Shortcuts-katalógus (csak név)
→ Skill: pontos, helyben listázott név
→ Core Operation Contract: macos.shortcuts.run
→ POLICY: automate = high
→ aktív ALL-is-One munkamenet + owner/HIGH assurance + megbízható eszköz
→ explicit, egyszer használható ApprovedAction
→ Integration: katalógus ismételt ellenőrzése
→ /usr/bin/shortcuts run <pontos név>
→ Core execution audit
```

## Amit a rendszer garantál

- nincs általános shell, parancssor, flag, Shortcut-forrás vagy tetszőleges paraméter;
- a Skill csak a Core által éppen lekérdezhető, pontos Shortcut-nevet fogad el;
- az Integration közvetlenül futtatás előtt újra lekérdezi a helyi névlistát;
- hiányzó vagy időközben eltűnt Shortcut nem indul el;
- minden engedély rövid életű és egyszer használható;
- a Shortcut futtatása `high` policy: aktív helyi munkamenet, tulajdonosi magas assurance, megbízható eszköz és explicit jóváhagyás szükséges;
- a futási eredmény visszakerül a Core audit-határába.

## Ellenőrzés

Az új célzott tesztek szimulált native runnerrel ellenőrzik a pontos parancs alakját, az ismeretlen név elutasítását, a futtatás előtti újraellenőrzést és a nem-macOS tiltást. Valódi Shortcutot ez a sprint nem indít tesztből.

## Következő személyes teszt

Külön felhasználói jóváhagyással válasszunk egy kifejezetten ártalmatlan, látható teszt-Shortcutot. A teszt előtt a Web UI külön Action Review felületét kell bekötni ehhez a magas kockázatú művelethez; ez a foundation még nem ad természetes nyelvű automatikus Shortcut-indítást.
