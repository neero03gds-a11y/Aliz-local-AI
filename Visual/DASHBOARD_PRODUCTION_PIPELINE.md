# ALL-is-One Dashboard — professzionális vizuális gyártási folyamat

**Állapot:** tervezési irány
**Alapelv:** a jóváhagyott látványból nem engedünk; az optimalizálás nem
változtathatja meg a vizuális identitást.

## Eszközlánc

| Feladat | Elsődleges eszköz | Kanonikus eredmény |
| --- | --- | --- |
| 2D panelek, oldalsáv, chat, komponensek | Figma | komponensspecifikáció, tokenek, méretek és állapotok |
| 3D világ, kamera, fények, objektumpozíciók, animáció | Blender | verziózott `.blend` master és optimalizált `.glb` export |
| Futó asztali Dashboard | közös React/TypeScript + Three.js renderer | egy közös Scene Model és UI-mag |
| Komponensállapotok izolált ellenőrzése | Storybook | állapotkatalógus és interakciós tesztek |
| Képi eltérés felismerése | Playwright screenshot baseline | platformprofilonként felülvizsgált vizuális referencia |
| Natív OS-élmény | platform Dashboard backend | macOS/Windows/Linux héj, bemenet és rendszerkapcsolat |

## 3D jelenet mint forrásigazság

A 3D világot nem szétszórt, indításkor újraszámolt CSS- vagy JavaScript-
koordinátákból kell kézzel tökéletesíteni. A jóváhagyott kompozíció Blenderben
készül:

- rögzített kamera, vetítés, fények és színkezelés;
- névvel és stabil szemantikai azonosítóval ellátott objektumok;
- rögzített transzformok, horgonypontok és címke-anchor objektumok;
- gyűjteményekbe rendezett állandó és eseményvezérelt objektumok;
- szerkesztett animációk és mozgáshatárok;
- glTF custom property az ALL-is-One Scene Model azonosítóihoz.

A Blender-masterből exportált glTF/GLB tartalmazhat geometriát, anyagot,
textúrát, kamerát, fényt, transzformot, animációt és custom propertyt. A futó
renderer ezt tölti be; nem helyezi el véletlenszerűen újra az objektumokat.

## Közös világ és platformbackend

Az elsődleges megoldás minden asztali platformon ugyanazt a scene assetet,
témacsomagot, betűkészletet, layout-szerződést és renderelőkódot használja.
Platformonként csak a natív alkalmazáshéj, ablakkezelés, beviteli adapter,
értesítés, hang és hitelesítési felület különbözik.

Külön OS-specifikus 3D megvalósítás csak akkor indokolt, ha mérés bizonyítja,
hogy a közös renderer nem teljesíti a jóváhagyott vizuális vagy teljesítményi
kaput. Ilyenkor sem szabad új vizuális világot tervezni: ugyanazt a Scene
Modelt, asseteket, kamerát, állapotnyelvet és megfelelőségi referenciát kell
reprodukálni.

## Vizuális determinizmus

- nincs véletlenszerű objektumpozíció vagy nem rögzített seed;
- a kamera és minden alaptranszform verziózott;
- a címke a 3D anchor vetített képernyőpozíciójához kötődik;
- a betűkészlet a termékkel együtt kerül csomagolásra;
- a színprofil, tone mapping és expozíció rögzített;
- a reszponzív viselkedés névvel ellátott layoutprofilokat használ;
- dinamikus állapot nélkül ugyanaz a bemenet ugyanazt a jelenetet adja.

Pixelazonos képet különböző GPU-kon és operációs rendszereken nem tekintünk
reális szerződésnek. A kötelező cél a vizuális és funkcionális azonosság:
azonos kompozíció, hierarchia, anyagkarakter, színek, mozgás és használat. A
platformonkénti képi baseline csak az elkerülhetetlen renderelési eltérést
kezeli, nem engedélyez dizájnbeli eltérést.

## Témacsomagok

Minden téma külön, cserélhető `Theme Package`:

```text
Theme Package
├── manifest és verzió
├── Scene Model mapping
├── Blender/GLB vizuális assetek
├── UI- és színtokenek
├── anyag- és fényprofil
├── mozgásprofil
├── hangreaktív profil
├── akadálymentes változatok
└── vizuális tesztreferenciák
```

A Föld az alapidentitás. A Naprendszer következő saját témacsalád lehet. Más
ismert univerzumok hangulata inspirációként használható saját, eredeti témákhoz;
védjegyezett nevek, szereplők, modellek, hangok és grafikai elemek csak megfelelő
jogosultsággal kerülhetnek terjesztett csomagba.

## Minőségi kapu

Egy jelenet vagy téma csak akkor válik futó assetté, ha:

1. a Blender/Figma master és a futó export verziója azonosítható;
2. a stabil kamera-, objektum- és címketeszt sikeres;
3. a támogatott képarányok és felbontások megfelelnek;
4. a teljesítmény- és memóriakeret teljesül;
5. a csökkentett mozgás és akadálymentes alternatíva megvan;
6. a vizuális baseline változását ember jóváhagyta;
7. a licenc és eredet dokumentált.
