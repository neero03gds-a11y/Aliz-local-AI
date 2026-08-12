# Digital Ocean — kanonikus menü- és mélységarchitektúra

**Döntés dátuma:** 2026-08-12
**Állapot:** `approved_design_direction`
**Hatókör:** funkcionális jelentés és későbbi navigáció; nem Blender-geometria

## Kanonikus szerepcsere

Az eredeti Digital Ocean főmenü megmarad. Egyetlen felszíni szerep változik:

```text
korábban: Memória és tudás
most:     Frissítések és új képességek
```

A felszabaduló sziget a későbbi hiteles frissítési, képesség-felfedezési és
képességpiaci felület belépési pontja. A részletek lekérése, letöltés,
telepítés és aktiválás továbbra is külön Core–Policy döntés.

## Eredeti felszíni menürendszer

- Központi mag;
- Feladatok;
- Frissítések és új képességek;
- Képességek;
- Automatizálás;
- Rendszerkörnyezet;
- MI-szolgáltatók;
- Kapcsolatok.

Új felszíni menünevet vagy új funkcionális szigetet ez a döntés nem vezet be.
Az L01/v7 kilenc geometriai szigete történeti kompozíciós állapot; ez a
dokumentum nem nevez meg hozzá új, kilencedik menüfunkciót.

## Vízesés alatti mélységi munkatér

A korábbi memória- és tudásfunkciók nem szűnnek meg. A vízesés alatti, lefelé
feltáruló munkatérbe kerülnek:

1. Tárhely;
2. Memória;
3. Tudás.

A vízesés vizuális átjáró a felszíni, hálózati képességvilág és a helyben
megőrzött rendszerállapot között. Nem jelent törlést, adatvesztést vagy kisebb
bizalmi értéket.

## Kivitelezési korlát

- A jelenlegi L01/v7 Blender-fájl történeti fejlesztési bizonyíték; ez a döntés
  nem írja át és nem nevezi át automatikusan a geometriáját.
- A következő funkcionális kompozíciós kapunál a feliratokat és kattintási
  célokat ehhez a menürendszerhez kell igazítani.
- A vízesés alatti munkatér külön vizuális és navigációs kaput kap.
- Személyes vizuális elfogadás nélkül egyik felület sem jelölhető késznek vagy
  Alpha-integráltnak.
