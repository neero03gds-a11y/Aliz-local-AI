# Operational Baseline Consolidation

> **Történeti munkasorrend, 2026-10-13-tól.** Az alábbi régi Alpha-prioritásokat
> az [új Alíz Developer Alpha](ALIZ_DEVELOPER_ALPHA_BASELINE.md) és az
> [aktuális sprintindex](WORKSTREAM_AND_SPRINT_INDEX.md) váltja fel.
> A biztonsági, integritási és tényleges kiadási ellenőrzések megmaradnak;
> az új Alíz-állapot nincs kiadásra elfogadva. Ez a terv nem indít teljes CI-t
> vagy más fejlesztést a mostani dokumentációs körben.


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

### Technikai vertikum állapota

A tokenvédett Dashboard útvonal egyetlen regressziós tesztben igazolja a
Core `ready` állapotát, az írott kommunikációt, a végrehajtás nélküli macOS
javaslatot, a külön jóváhagyást, az érthető végrehajtási eredményt és a
felügyelt runtime-leállítás kérését. Ez technikai integrációs bizonyíték;
nem helyettesíti az ikonról indított személyes Mac-próbát vagy a tartós
stabilitási kaput.

### Python packaging foundation

A gyökér `pyproject.toml` a futási függőségeket, a külön fejlesztői extrát,
az `ALL-is-One` forrásgyökeret, a telepíthető Python-csomagcsaládokat és az
`all-is-one` parancssori belépési pontot deklarálja. Ez a fejlesztői és CI-
környezetet egységesíti; a macOS Developer Alpha továbbra is a kiadási
manifesttel ellenőrzött alkalmazáscsomagot használja.

### Fokozatos felelősségkiemelés

Az első kis koordinátorkiemelés a `local_web` HTTP-payload validálását és
JSON-biztonságos átalakítását helyezi külön `Interaction.http_payload`
modulba. A route-kezelő továbbra is ugyanazokat a hibaüzeneteket és Core-
szerződéseket használja. Ez minta a további bontáshoz: előbb teljes regresszió,
majd egyetlen, viselkedésváltozás nélküli felelősség áthelyezése.

### Ellenőrizhető Alpha-buildazonosság

A macOS Alpha `build-metadata.json` fájlja és az alkalmazás `Info.plist`
azonos `build_identity` értéket hordoz. Az azonosító a kanonikus integritási
snapshot SHA-256 hashéből származik. A verifier a verziót, a buildazonosítót
és a csomagolt integritási manifest hashét együtt ellenőrzi; a puszta
`0.1.0 (1)` verzió többé nem elegendő egy jelölt azonosításához.
