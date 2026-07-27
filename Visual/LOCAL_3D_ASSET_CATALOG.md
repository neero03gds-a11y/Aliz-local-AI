# Helyi 3D eszközkatalógus

## Tárolási szabály

A `Visual/3D objektumok/` mappa a tervező Mac helyi eszköztára. A nagy
modellek, nyers textúrák, ZIP-ek és importforrások **nem GitHub-artefaktumok**;
ezért `.gitignore` alatt vannak. A Dashboard-kód csak a ténylegesen kiválasztott
és később optimalizált megjelenítési assetre hivatkozhat.

Ez a fájl a Gitben maradó, közös döntési jegyzék: megmutatja, mely helyi
anyag milyen vizuális rendszerobjektum jelöltje.

## Jelenlegi jelöltek

| Helyi anyag | Tervezett Dashboard-szerep | Állapot |
| --- | --- | --- |
| `moon/moon.glb` + `moon-surface-original.jpg` | **Hold** — Memory, Knowledge, Context, Storage, backup és recovery összefogott csomópontja | elsődleges Hold-jelölt |
| `simple-satellite-low-poly-free/*.glb` | kis, állandó **műhold** a képességcsoportokhoz | elsődleges általános műhold-jelölt |
| `satellite-spaceship729/*.glb` | kiemelt képesség- vagy Integráció-műhold | alternatív jelölt |
| `satellite-interstellar/*.glb` | csak eseménykor megjelenő **sikló**: aktív művelet, AI-kérés, jóváhagyás vagy riasztás | elsődleges sikló-jelölt |
| `international-space-station/iss.glb` | későbbi eszköz-, hálózat- vagy többpéldányos kommunikációs nézet | jövőbeli jelölt |
| `space-shuttle-*/*.glb` | speciális animáció vagy demonstráció; nem állandó Dashboard-objektum | jövőbeli jelölt |
| `solar-system/source-textures-*` | referencia- és textúrakészlet a bolygó/orbitális látványhoz | forrásanyag, nem közvetlen UI-asset |

## Bekötési feltétel

Egy helyi jelölt csak akkor válik tényleges Dashboard-assetként használhatóvá,
ha a Visual szál kiválasztja, optimalizálja és dokumentálja:

1. a pontos fájlnevet és verziót;
2. a licencet, eredetet és szükséges attribúciót;
3. a célobjektumot és az állapotjelentést;
4. a teljesítmény- és mobil/asztali méretkorlátot;
5. azt, hogy a végleges, kisméretű futtatási asset bekerülhet-e Gitbe vagy
   külön terjesztési csomagba.

Addig a Core és a Dashboard Gateway nem függ ezektől a fájloktól.
