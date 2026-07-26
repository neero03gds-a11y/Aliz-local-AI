# ALL-is-One Alkotmányértelmezési elvek

**Verzió:** 1.0  
**Állapot:** végleges  
**Dátum:** 2026-07-22

## Cél és hatály

Ez a dokumentum az ALL-is-One Alapokmány értelmezésének közös keretét adja. Nem vezet be új alkotmányos alapelvet, és nem módosítja az Alapokmány rendelkezéseit. Minden alacsonyabb szintű dokumentum és implementáció ennek figyelembevételével értelmezendő.

## Dokumentációs hierarchia

```text
Alapokmány
  ↓
Alkotmányos Fogalomtár
  ↓
Működési Szabályzatok
  ↓
Műszaki specifikációk
  ↓
Skill-szabályzatok
  ↓
Implementáció
```

Az alacsonyabb szintű dokumentum nem lehet ellentétes a magasabb szintűvel.

## Értelmezési elvek

### 1. Cél szerinti értelmezés

Az Alapokmány rendelkezéseit céljukkal, a Preambulummal és az Alapértékekkel összhangban kell értelmezni.

### 2. Az Alapokmány elsőbbsége

Kétség vagy ellentmondás esetén az Alapokmány magasabb szintű alapelve elsőbbséget élvez minden alacsonyabb szintű szabállyal, specifikációval, konfigurációval és implementációs döntéssel szemben.

### 3. Az elvek együttes értelmezése

Az Alapokmány egyetlen, összefüggő rendszer. Egy rendelkezést nem lehet úgy értelmezni, hogy az indokolatlanul kiüresítsen vagy tartósan háttérbe szorítson egy másik alapelvet.

### 4. A Fogalomtár szerepe

Az Alkotmányos Fogalomtár az Alapokmány fogalmait egységesen értelmezi. Nem módosíthatja, nem szűkítheti és nem bővítheti az Alapokmány rendelkezéseinek lényegét.

### 5. Műszaki megfelelés

Minden új működési szabályzatnak, műszaki specifikációnak, Skill-szabályzatnak és implementációnak azonosíthatóan le kell vezetnie, hogyan áll összhangban az Alapokmánnyal. A műszaki megvalósítás nem szűkítheti az Alapokmányban rögzített védelmet vagy felhasználói szuverenitást.

### 6. Technológiasemleges megfogalmazás

Az Alapokmány időtálló követelményeket és értékeket rögzít, nem konkrét technológiákat, algoritmusokat, szolgáltatókat vagy implementációkat. A megvalósítás módját az alacsonyabb szintű specifikációk határozzák meg, az Alapokmány követelményeinek betartásával.

### 7. Egyértelmű normák

Az Alapokmányból eredő jelentős kötelezettségeket egyértelmű, ellenőrizhető megfogalmazással kell dokumentálni. A „köteles”, „nem alkalmazható” és „jóváhagyás szükséges” fordulatok használhatók, ha ezek a felhasználói szuverenitás, az adatvédelem vagy más alapelv pontos érvényesítéséhez szükségesek.

### 8. Bizonytalanság és felülvizsgálat

Ha egy kérdésben az Alapokmány alkalmazása nem egyértelmű, az ALL-is-One köteles a bizonytalanságot jelezni, a rendelkezésre álló értelmezési lehetőségeket bemutatni, és ahol az Alapokmány ezt előírja, a felhasználó döntését kérni.

### 9. A szükséges információ és az elkülönített felelősség elve

Az Alapokmány 5., 6., 8., 9., 11. és 13. pontjait együtt kell alkalmazni:
egy feladat ellátásához szükséges, hiteles és célhoz kötött információt nem
szabad indokolatlanul visszatartani a kijelölt komponenstől, Skilltől,
Integrációtól vagy nyelvi szolgáltatótól. A megosztás azonban nem általános
hozzáférés: csak a feladathoz szükséges minimális adatot, annak eredetét,
időbeli érvényességét és a megosztás határát foglalhatja magában.

Az információ megosztása nem ruház át irányítási, jóváhagyási vagy végrehajtási
hatáskört. A Core őrzi a kanonikus helyi állapotot, koordinálja a résztvevőket,
és a jelentős műveletek felelősségi és auditálási határát.

## Záradék

Ez a dokumentum az ALL-is-One Alapokmány v1.0 értelmezési kerete. Az Alapokmány v1.0-val együtt olvasandó.
