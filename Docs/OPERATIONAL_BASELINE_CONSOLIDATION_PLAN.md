# Operational Baseline Consolidation

## Kötelező fejlesztési irány

Az ALL-is-One következő fő célja nem további szélesítés, hanem egy telepíthető,
mérhető és végig ellenőrzött Developer Alpha. A vizuális fejlesztés párhuzamosan
haladhat, de új végrehajtó réteg csak a konszolidációs kapuk után nyílhat meg.

## 1. állomás — használható Dashboard és teljes témák

- A Dashboard, a Widget, a menük, ablakok, beszélgetés és beállítások egyetlen
  kezelhető termékfelületet alkotnak.
- Egy „teljes téma” a teljes Shellt, menüket, ablakokat, Widgetet, állapotokat,
  tipográfiát és reszponzív viselkedést lecseréli.
- A puszta színprofil nem jelenhet meg teljes témaként.
- Csak funkcióparitással, lokalizációval, akadálymentességi és regressziós
  bizonyítékkal rendelkező téma aktiválható.
- Minden PREVIEW, bekötött és nem támogatott funkció állapota látható marad.

## Konszolidációs sorrend

1. Integritási rendszer és ellenőrzött release-manifest.
2. Teljes CI: Python, Dashboard, hordozható útvonalak, integritás és macOS Alpha-csomagolás.
3. Géppel olvasható Capability Maturity Registry.
4. Egyetlen teljes Alpha-útvonal stabilizálása:
   `indítás → Core → Dashboard/Widget → kommunikáció → jóváhagyott Mac-művelet → eredmény → leállítás`.
5. Python packaging és fejlesztői környezet rendezése.
6. A túlterhelt `Core`, `user_interaction` és `local_web` fokozatos
   szétválasztása kis koordinátorokra, kizárólag regressziós kapuk mögött.
7. Csak ezután az első alacsony kockázatú Agent Runtime (`System Assistant`
   vagy `Developer Assistant`).

## Szeparálási szabályok

- A nagy modulokat nem egyszerre bontjuk fel.
- Előbb viselkedési teszt és szerződés, utána felelősségkiemelés.
- Az integritási manifest release-artifact; futás közben nem javítható és nem
  generálható automatikusan.
- A dokumentáció nem állíthat érettebb képességet annál, amit a telepített
  Alpha és a Capability Maturity Registry bizonyít.
- Kereskedő vagy más magas kockázatú agent csak példa marad, amíg nincs
  bizonyított alacsony kockázatú Agent Runtime.

## Állomáskapuk

Egy állomás akkor zárható, ha a forrás, a teszt, a CI, a dokumentáció és a
telepített Alpha ugyanazt az állapotot mutatja. A következő állomás nem írhatja
felül az előző biztonsági vagy működési szerződéseit.
