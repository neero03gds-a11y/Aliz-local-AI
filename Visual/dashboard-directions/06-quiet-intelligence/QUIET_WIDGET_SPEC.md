# Quiet Intelligence Widget — prototípusszerződés

- Saját, a személyesen elfogadott v22 identitásból származó, szöveg nélküli
  kompakt render- és Canvas-fényformát használ. A `Widget` és
  `Quiet Intelligence` felirat külön élő HTML; nem kerülhet az emblémaképbe.
  Nem használ Föld–gyűrű grafikát. Örökölt CSS `clip-path`, gradient vagy
  generikus háromágú jel nem írhatja felül a v22 teljes sziluettjét.
- A Dashboard Widget szándékra visszahúzódik, de platformablakot nem módosít.
- Írás, diktálás és beszélgetés módot, visszagörgethető helyi előzményt és
  gyors beviteli sort biztosít.
- A vizuális állapotok: `idle`, `working`, `speaking`, `paused` és `sleep`.
- Mozgatható; a szabad pozíciót és a bal/jobb dokkolást helyileg tartósan
  megőrzi.
- A gyorsmenüben előzmény, mindig látható mód, dokkolás, szüneteltetés, alvó
  mód, teljes elrejtés és bezárás érhető el.
- Oldalra csukáskor csak a témába illő fényrés és visszanyitó jel marad. Teljes
  elrejtés után külön, hozzáférhető visszahozó vezérlő jelenik meg.
- A „mindig látható” mód a Dashboard visszanyitásakor is láthatóan hagyja a
  Widgetet.
- A Widgetből a Dashboard visszanyitható.
- Provider- és modellválasztó nem jelenik meg benne. A későbbi integráció az AI
  Provider beállításban kiválasztott alapértelmezést örökli.
- A Widget minden üzenete és válasza `PREVIEW`; Core/Gateway és hang nincs
  bekötve. A jelenlegi válasz kizárólag a későbbi adapterút vizuális helyőrzője.
- `prefers-reduced-motion` és helyi csökkentett-mozgás előnézet leállítja vagy
  minimálisra csökkenti a peremfény mozgását.
- A v18p4 Widget-identitásjelét és teljes elrejtését Gábor személyesen
  elfogadta. A Widget további mozgása és a teljes Visual World ettől még
  `static` mozgáskapun áll; ez nem végleges animáció.
