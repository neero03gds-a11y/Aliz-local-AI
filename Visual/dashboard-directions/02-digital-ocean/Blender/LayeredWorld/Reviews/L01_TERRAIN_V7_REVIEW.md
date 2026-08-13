# Digital Ocean — L01 Terrain v7 review

Status: `pending_personal_acceptance`

## A változat célja

- A kilenc sziget mindegyike teljes egészében maradjon a concept-kamerán belül.
- A szigetek felfelé való emelkedése vízszintes teraszfelületekből és rövid, lágy emelkedőkből álljon.
- Az előtéri szakadék a forráskép alsó harmadában olvasható, valódi geometriai leszakadás legyen.
- Az L01 továbbra is semleges terrain-only proof; L02–L06 nem része ennek a rendernek.

## Teljesült

- Egyetlen folytonos tengerfenékből emelkedik ki 1 Core és 8 funkcionális sziget.
- Mind a kilenc sziget teljesen látható a rögzített, 1688×932 képarányú kamerában.
- A teraszmagasságok vízszintesek; a hosszú sík szakaszokat rövid, lágyított fellépők választják el.
- A szakadék nem takarja el az előtéri szigeteket, és külön cián derítőfényt kapott.
- A felülnézeti proofon mind a kilenc sziget külön megszámolható.

## Őszinte eltérések a forrásképtől

### P0 — személyes döntést igényel az L02 előtt

- A terrain proof még szándékosan egyszínű és ködös; a forráskép arany–cián hierarchiája, vízfelszíne és adatáramlatai hiányoznak.
- A teraszok geometriai rasztere a semleges fényben erősebb és technikaibb, mint a végső concept finom fényrétegei.
- A forráskép szakadékfala fény- és energiahálóval rétegzett; itt csak a valódi geometriai mélység és egy olvashatósági derítés látható.

### P1 — későbbi rétegek feladata

- A víz, mikrostruktúra, víz alatti energiaháló és atmoszféra csak személyes L01-elfogadás után indulhat.
- UI-feliratok és funkciójelölések szándékosan nincsenek a Blender-renderben.

## Bizonyítékok

- `Masters/digital-ocean-layered-l01-terrain-v7.blend`
- `Renders/digital-ocean-layered-l01-terrain-v7.png`
- `Renders/digital-ocean-layered-l01-terrain-v7-composition-proof.png`
- `Renders/digital-ocean-dashboard-overview-vs-l01-terrain-v7.png`
- `Scripts/build_l01_terrain_v7.py`

## Következő kapu

Gábor személyes döntése szükséges az L01 kompozícióról. L02 csak kifejezett elfogadás után indulhat.
