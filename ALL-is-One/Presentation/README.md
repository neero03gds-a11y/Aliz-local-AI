# Presentation

Ez a mappa az ALL-is-One futó felületéhez tartozó, stabil szerződések és
választott vizuális erőforrások helye.

## Határ

- `Visual/` — a futó Dashboard vagy más felület által ténylegesen használt
  vizuális eszközök és azok stabil leírásai.
- `Config/` — csak nem titkos, felülethez tartozó alapbeállítások és sémák.
- `Dashboard/` — az ikonindítástól az orbitális nézetig terjedő futtatható
  vizuális csomag, a 3D erőforrásokkal és a Core Gateway szerződésével.
- `SYNC_DASHBOARD_FROM_VISUAL.sh` — ellenőrzött, egyirányú frissítés a
  vizuális fejlesztési munkapéldányból.

Ez nem a Core, nem a Policy és nem a Security döntési helye. A felület a
Core által adott, olvasható szerződéseket jeleníti meg; saját jóváhagyási vagy
végrehajtási logikát nem épít.

## A projektgyökér `Visual/` mappája

A gyökérben levő `Visual/` továbbra is a koncepciók, nyers képek, modellek,
prototípusok és vizuális tervek munkaterülete. Csak egy később kiválasztott,
licencelt és dokumentált elem kerülhet a jelen mappába vagy kaphat innen
stabil hivatkozást.

## Titkok és személyes adatok

Ide nem kerül API-kulcs, jelszó, beszédminta, biometrikus adat vagy
felhasználói beszélgetés. A `Config/` kizárólag megjelenítési és
felhasználói élményhez tartozó, nem érzékeny beállításokra való.
