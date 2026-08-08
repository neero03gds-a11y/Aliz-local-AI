# Digital Ocean jelenetszerződés

## Koordináták és kamera

- A Core világközéppontja: `(0, 0, 0)`.
- A vízfelszín: `Z = 0`.
- A kamera és a kompozíció determinisztikus; nincs véletlen futásidejű eltolás.
- Munkaképarány: `16:9`, referenciafelbontás: `1920 × 1080`.
- A 3D jelenet nem tartalmaz végleges UI-szöveget.

## Kötelező azonosítók

- `DO_WORLD_ROOT`
- `DO_OCEAN_SURFACE`
- `DO_CORE_ISLAND`
- `DO_CURRENT_*`
- `ANCHOR_CORE_LABEL`
- `ANCHOR_CORE_WINDOW`

## Vizuális szabály

- Nem fotórealisztikus tájkép, hanem stilizált oceanografikus rendszerkép.
- A Core batimetrikus, rétegzett, nyugodt és elefántcsont–arany fényű.
- Az adatfolyamok cián fényáramlatok.
- A szöveg és az interaktív munkafelület HTML/React réteg lesz, a Blender csak
  stabil horgonypontot exportál hozzá.
