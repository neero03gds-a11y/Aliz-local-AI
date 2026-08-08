# Konszenzusos ellentmondásfeloldás — 2026-08-08

**Állapot:** elfogadott és a helyi kanonikus forrásban átvezetett

## Cél

Az Alapokmány, alapidentitás, fejlesztési önkép, személyes elfogadás és
állítható biztonság korábbi megfogalmazásainak egységesítése.

## Feloldott pontok

1. Az eredeti Alapokmány és alapidentitás változatlan kanonikus gyökér. A
   hitelesített tulajdonos új, jelölt derivatívát hozhat létre, de az eredetit
   nem írja felül.
2. A technikai készültség `readiness`, a bizonyítottság és elfogadás külön
   `evidence_status`. A többértelmű `verified` maturity megszűnt.
3. Személyes elfogadást kizárólag az Acceptance Registry hitelesített
   tulajdonosi rekordja adhat. A handoff és a USER_TESTS történeti bizonyíték,
   nem kanonikus döntésforrás.
4. Az Acceptance Registry aktuális nézete capability, platform, build,
   forrásrevízió, téma és konfiguráció szerint különül el. Azonos pontos
   hatókörben nincs csendes felülírás; explicit supersession szükséges.
5. Az authority és a technikai végrehajtás külön fogalom. A rendszer
   autonóm módosítása tiltott; hitelesített tulajdonosi döntés technikai
   végrehajtása és rögzítése engedhető.
6. A biztonsági időablak ajánlott felső értéke 15 perc. A tulajdonos `custom`
   módban, erős figyelmeztetéssel hosszabb értéket választhat; a véges
   technikai felső határ 30 nap, automatikus hosszabbítás nincs.
7. A tapasztalati reflexió öntesztet és javaslatot készíthet, de nem
   minősítheti fel önmagát, nem adhat saját jogosultságot és nem írhat
   kanonikus személyes elfogadást.

## Nem kész, de nem ellentmondás

- A derivatívák aláírt, többpéldányos Trust-ledgere még tervezett.
- Az Acceptance Registry hozzáfűző szabályát jelenleg a Core-validáció, Git és
  release-integritás védi; a kriptográfiai hash-lánc későbbi Trust-sprint.
- A registry igaz alappal, személyes elfogadási rekord nélkül indul. A korábbi
  próbák csak új tulajdonosi felülvizsgálat után migrálhatók.
- A 30 nap technikai korlát nem ajánlott biztonsági profil és nem jelent
  tartós vagy rendszer-szintű felhatalmazást.
