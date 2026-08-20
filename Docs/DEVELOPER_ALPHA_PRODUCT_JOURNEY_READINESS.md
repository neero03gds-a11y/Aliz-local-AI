# Developer Alpha Product Journey Readiness

Ez a szerződés a használható Alpha öt kötelező szakaszát egyetlen, rendezett,
gépileg olvasható állapotképpé fogja össze. Nem supervisor, nem műveletvégrehajtó
és nem release-döntő.

## Invariánsok

- Csak explicit technikai check számít bizonyítéknak.
- Egy blokkolt check az adott teljes szakaszt blokkolja.
- A személyes tesztigény nem technikai hibaként, hanem külön állapotként jelenik meg.
- `technical_ready` soha nem jelenti azt, hogy `personally_accepted`.
- `release_ready` csak mindkettő teljesülésekor lehet igaz.
- A Dashboard csak payloadmentes, read-only állapotot kap.
- A riport sem jóváhagyást, sem platformműveletet, sem frissítést nem indíthat.

## Következő implementációs hullám

Az egyes szakaszok bizonyítékait ezután a meglévő supervisor-, Interaction-,
Action Review/Execution-, lifecycle- és Distribution-szerződésekből kell
összeállítani. A bekötés csak igaz állapotot adhat; hiányzó bizonyítéknál
`blocked` vagy `not_configured` az eredmény.
