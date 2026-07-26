# MEMORY 9.1 — Local User Vocabulary Foundation

**Állapot:** helyi implementáció és célzott ellenőrzés kész; Git-rögzítés előtt

## Cél

Az ALL-is-One a felhasználó bármely nyelven használt saját szavait,
rövidítéseit, szlengjét vagy elnevezéseit egy helyi, kanonikus célhoz
kapcsolhatja. A fogalomtár a felhasználó természetes nyelvét teszi
használhatóbbá; nem helyettesíti a Platform Discoveryt, a Core döntését vagy a
jóváhagyási láncot.

## Első, szűk megvalósítás

- csak alkalmazásnévhez tartozó aliasz kezelhető;
- az aliasz nyelvfüggetlen Unicode-szöveg lehet;
- a tanítás explicit: `Tanuld meg, hogy naptár = Calendar`;
- a kanonikus cél csak pontosan Platform Discovery által felismert alkalmazás
  lehet;
- a későbbi használatkor a Core ismét helyben keres a kanonikus névvel;
- az AI-válasz, egy kattintás vagy egy sikeres végrehajtás önmagában nem tanít
  meg új kapcsolatot.

## Jelenlegi megőrzés

Az explicit módon megtanított aliasz a meglévő, titkosított helyi Core-tárolóba
kerül, a konfigurált helyi tulajdonoshoz kötve. Újraindítás után visszatöltődik,
és addig marad meg, amíg a felhasználó kifejezetten el nem felejti. Nem küldődik
providerhez, nem felhőmemória és nem tanulható automatikusan AI-válaszból,
kattintásból vagy végrehajtási eredményből.

## Határ

```text
felhasználó explicit tanítása
→ Core ellenőrzi a helyi kanonikus célt
→ helyi aliasz bejegyzés
→ későbbi kérés
→ friss Platform Discovery
→ Core-javaslat / jóváhagyás / látható végrehajtás
```

Az aliasz nem útvonal, nem végrehajtható parancs és nem jogosultság.

## Következő lépések

1. explicit lista, javítás és törlés a Human Viewban;
2. több célfajta: projekt, mappa, kontakt, feladat;
3. AI-javaslat csak elkülönített, felhasználó által jóváhagyott tanítási
   felületen;
4. konfliktus- és többjelentésűség-kezelés.
