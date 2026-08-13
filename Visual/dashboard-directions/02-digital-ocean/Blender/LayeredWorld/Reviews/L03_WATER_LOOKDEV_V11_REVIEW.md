# Digital Ocean — L03 vízréteg-próba v11

Status: `water_layer_technical_proof_visual_gate_not_met`

Date: `2026-08-13`

## Vizsgálati módszer

A döntés egyetlen, azonos kamerás háromoszlopos képből történt:

1. kanonikus koncepció;
2. száraz v10 anyagpróba;
3. v10 + külön v11 vízréteg.

## Megvalósított réteg

- külön `LW_WATER_V11` Blender collection;
- folytonos, közel fekete teal vízfelület;
- a szakadék peremén megszakított vízgeometria;
- kétléptékű shader-normal mikrostruktúra;
- gyenge áttetszőség, emisszió és Fresnel-jelleg;
- három, a szigetek partvonalát követő visszafogott fényhalo.

Vízesés, energiaáramlat, atmoszféra és UI nem készült.

## Összehasonlítási eredmény

### Hozzáadott érték

- A partok már nem teljesen üres fekete síkban állnak.
- A szigetek körül megjelent az első, geometriához kötött parti reakció.
- A szakadék peremén a víz valóban véget ér; a későbbi vízesés külön rétegként
  hozzáadható.
- A víz collection egy kapcsolással kikapcsolható, ezért a v10 változatlanul
  visszaállítható.

### P0 eltérések

- A víz túl sötét, a shader mikrostruktúrája a végső renderben alig olvasható.
- A parti halók koncentrikus kontúroknak hatnak, nem turbulens, elágazó
  áramlatoknak.
- Továbbra is hiányzik az erős mélységi közeg és a szigetek belső fénye.
- Nincs vízesés, permet, köd vagy víz alatti adat-/energiaháló.
- A koncepció képi gazdagságát a vízréteg önmagában nem közelíti meg.

### Döntés

A v11 technikailag hasznos, külön kapcsolható vízalap, de vizuális elfogadási
kaput nem teljesít. Nem indokolt az L01 geometria újraépítése pusztán emiatt.
A következő látványos előrelépéshez az L04 organikus áramlatréteg, a Core belső
fényrétege, majd a vízesés és atmoszféra szükséges.

## Bizonyítékok

- `Scripts/build_l03_water_lookdev_v11.py`
- `Masters/digital-ocean-layered-l03-water-lookdev-v11.blend`
- `Renders/digital-ocean-layered-l03-water-lookdev-v11.png`
- `Renders/digital-ocean-layered-l03-water-lookdev-v11-composition-proof.png`
- `Renders/digital-ocean-concept-vs-v10-dry-vs-v11-water.png`

Személyes elfogadást nem állít. Git-, Core-, Alpha-, Presentation- vagy más
témamódosítás nem történt.
