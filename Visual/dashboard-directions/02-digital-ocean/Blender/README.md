# Digital Ocean — Blender master

Ez a könyvtár a Digital Ocean Dashboard szerkeszthető vizuális forrásigazsága.
A `Presentation/Dashboard` tartalmát nem módosítja.

## Könyvtárak

- `Masters/` — jóváhagyható `.blend` master jelenetek.
- `Scripts/` — determinisztikus jelenetépítő és exportáló scriptek.
- `References/` — elfogadott kompozíciós referenciák.
- `DraftRenders/` — ellenőrző renderképek.
- `DraftExports/` — még nem integrált glTF/GLB exportok.
- `Specifications/` — kamera-, objektum-, anyag- és animációs szabályok.

## Első mérföldkő

`digital-ocean-core-v1.blend`: központi Core-sziget, óceán, mélységi gyűrűk,
áramlatok, végleges 16:9 kamera és stabil UI-horgonypontok.

Újragenerálás:

```bash
blender --background --python Scripts/build_core_scene.py
```
