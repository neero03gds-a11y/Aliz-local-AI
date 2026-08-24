# Layered Reality — reszponzív elrendezési szerződés

**Állapot:** kanonikus prototípus-szerződés<br>
**Érvényes nézet:** `Prototype/checkpoints/01-background/`

## Elfogadott alapállapot — 2026-08-24

Ez a nézet a további Dashboard-munka kötelező vizuális alapja. Új elem csak
erre rétegezhető; elfogadott geometria nem kalibrálható újra mellékhatásként.

Különösen rögzített a nagy chat harmadik energiaállapota:

- a kis chat eltűnik, amikor a nagy chat megnyílik;
- a megvilágított rácscella a kis chat eredeti, elfogadott `190 px` magas
  helyének középpontjához tartozik;
- a rácscella és a felfelé nyíló fénykürtő nem lóghat a nagy chatablak mögé;
- a cella és a nagy chat bal széle között látható szabad tér marad;
- a chat későbbi magasságváltozása nem választhat másik rácscellát;
- reszponzív átméretezés csak akkor frissítheti a referenciapontot, amikor a kis
  chat még látható.

Ennek forrásbeli kapuja a `compactChatHomePoint`, amely a tényleges bal
pozícióból és szélességből, valamint a kanonikus `min-height` értékből készül.
Az elfogadott állapot módosítása új, közvetlen vizuális jóváhagyást igényel.

## Alapelv

A Dashboard elemei nem különálló képernyő-koordinátákat használnak. A helyük a
képernyő széleihez és egymáshoz kötött horgonyokból következik. Emiatt a teljes
szélesség- és magasságtartomány folytonos; a referenciafelbontások csak
ellenőrzési pontok.

## Kötelező geometriai szabályok

1. A kompakt chat és a jobb oldali Állapot-sáv alsó éle mindig ugyanazon a
   `--layout-bottom` alapvonalon áll.
2. A jobb oldali almenü-kazetták az Állapot-sáv `top`, `right`, `bottom` és
   `width` horgonyát öröklik.
3. A központi munkatér bal széle a főmenü állapotából, jobb széle az
   Állapot-sávból és a látható kazettapakli szélességéből következik.
4. Nyitott Állapot-sávnál a munkatér nem nyúlhat a kazettapakli alá.
5. Összecsukott Állapot-sávnál a munkatér a kazettapaklival együtt jobbra
   tágulhat.
6. A kompakt chat a főmenü alatt kezdődik, és a közös alsó alapvonalig nő.
7. A nagy chat és az almenüablakok ugyanazt a központi munkatér-horgonyt
   használják.
8. `899 px` szélesség alatt a főmenü és az Állapot-sáv első megjelenéskor
   összecsukódik; kézzel továbbra is kinyitható.
9. `720 px` szélesség alatt a háttér-kazettapakli elrejtődik, hogy a chat és a
   központi munkatér ne fedje egymást.

## Képernyőosztályok

| Osztály | Szélesség | Alapértelmezett viselkedés |
| --- | ---: | --- |
| Tágas | `1440 px` vagy több | teljes főmenü, teljes kazettapakli és Állapot-sáv |
| Referencia | `1051–1439 px` | az elfogadott MacBook-elrendezés változatlan geometriája |
| Kompakt | `900–1050 px` | kisebb margók, keskenyebb oldalelemek és kazettalépés |
| Keskeny | `721–899 px` | induláskor csukott két oldalsáv, teljes központi munkatér |
| Minimum | `480–720 px` | csukott oldalsávok, rejtett háttér-kazettapakli |

## Magassági osztályok

| Osztály | Magasság | Elrendezés |
| --- | ---: | --- |
| Normál | `700 px` vagy több | referencia főmenü- és chatmagasság |
| Alacsony | `580–699 px` | rövidebb főmenü, feljebb kezdődő chat és Állapot-sáv |
| Minimum | `480–579 px` | minimális biztonságos margók és 150 px-es chatmagasság |

## Referencia-viewportok

A következő viewportokat minden elfogadott geometriai módosítás után ellenőrizni
kell:

- `1512 × 900` — 14 hüvelykes MacBook-osztály;
- `1728 × 1000` — 16 hüvelykes MacBook-osztály;
- `1920 × 1080` — Full HD külső kijelző;
- `2560 × 1440` — 2K külső kijelző;
- `3840 × 2160` — 4K külső kijelző;
- `1024 × 700` — kompakt/minimális asztali nézet.

## Elfogadási invariánsok

- nyitott Állapot-sávnál a chat–Állapot alsó eltérés: `0 px`;
- csukott Állapot-sávnál a kazetta teljes teste a rács síkját követő, kanonikus
  `18 px`-es függőleges eltolást kap;
- egyik fő felület sem lóghat ki a viewportból;
- a nyitott központi ablak szélessége és magassága pozitív;
- a központi ablak nem fedheti a nyitott Állapot-sávot;
- az öt látható főmenüpont és a két nyíl nem vágható le;
- a görgethető tartalom saját felületén belül marad;
- a jelenlegi referenciaosztály vizuális arányai nem változhatnak külön
  elfogadás nélkül.

Az elrendezési horgonyok statikus regressziós ellenőrzése:

```bash
node --test Prototype/tests/responsive-layout-contract.test.mjs
```
