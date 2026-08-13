# Digital Ocean — L01 anyagpróba v9

Status: `visual_gate_rejected_self_review`

Date: `2026-08-12`

## Határ és megőrzés

- A v8 nyolcszigetes teraszgeometria, kamera és kompozíció változatlan maradt.
- A v9 külön scriptből, külön Blender-masterbe és külön renderekbe készült.
- Víz, vízesés, végleges mikrostruktúra, energiaháló, köd és UI nem indult el.
- Git-, Core-, Alpha-, Presentation- és más témamódosítás nem történt.

## Megvalósított anyagpróba

- külön, közel fekete teal tengerfenékanyag;
- külön cián–zöld funkciósziget test- és tetőanyag;
- külön borostyán–pezsgő Core test- és tetőanyag;
- a valódi teraszgeometriát követő emisszív kontúrok;
- ritka, determinisztikus felszíni fénycsomópontok;
- több helyi Core-fényforrás;
- a negatív előtéri teraszokat követő halvány mélységi kontúrok.

## Összehasonlítási döntés

Az értékelés nem az önálló renderből, hanem a rögzített kamerás
`koncepció | v9` összehasonlításból történt.

### Megtartandó eredmény

- a v8 kompozíció és a nyolc felszíni sziget változatlan;
- a külön domain/Core anyaghierarchia technikailag működik;
- a textúra és a fénycsomópontok valóban a geometriához kötődnek;
- a tengerfenék és a negatív szakadékterasz továbbra is folytonos geometrián marad.

### P0 eltérések

- A teraszvonalak túl fehérek, túl vastagok és minden szinten azonos erősségűek.
- A szigetek még tömör topográfiai makettként olvashatók; hiányzik az áttetsző,
  belül világító, óceánból kinövő anyagkarakter.
- A Core meleg színű, de nem rendelkezik a referencia mély, réteges,
  szabálytalan borostyán–pezsgő belső fényével.
- A tengerfenék sötét sík marad; nincs még vízmélység, finom kausztika vagy
  organikus áramlatrendszer.
- A fehér fénycsomópontok túl nagyok és díszítő szegecsként hatnak.
- A szakadék vonalai műszaki kontúrok; a referencia batimetrikus mélysége és
  ködbe vesző alsó világa nem jelenik meg.

### P1 eltérések

- A koncepció finom cián–zöld színátmenete helyett a domain-szigetek közel
  azonos világos kontúrt kaptak.
- Hiányzik a parti sűrű–ritka mikrostruktúra, a felszínbe olvadó fény és a
  változó kontúrsűrűség.
- A kamera azonos a v8-éval, de a fényhiány miatt a felső képmező túl üres és
  a vizuális hierarchia kevésbé gazdag.

## Következő folytatási pont

Új iteráció csak a következő munkamenetben indulhat. A v9 geometriához kötött
technikai alapja megtartható, de a látható anyagnyelvet újra kell kalibrálni:

1. 60–75%-kal vékonyabb, ritkított és intenzitásban változó teraszvonalak;
2. sokkal sötétebb, áttetszőbb szigettestek belső rétegfénnyel;
3. kisebb, színben változó, csoportos mikropontok;
4. a Core-ban szabálytalan belső fénytestek, nem felszíni világos sapka;
5. csak ezután külön víz- és energiaháló-réteg.

## Bizonyítékok

- `Scripts/build_l01_material_lookdev_v9.py`
- `Masters/digital-ocean-layered-l01-material-lookdev-v9.blend`
- `Renders/digital-ocean-layered-l01-material-lookdev-v9.png`
- `Renders/digital-ocean-layered-l01-material-lookdev-v9-composition-proof.png`
- `Renders/digital-ocean-dashboard-overview-vs-l01-material-lookdev-v9.png`

## Hash-ek

- script: `937b9986af00505031a3495a006f4c30b09e263055af96f88383f7bb7ebad72e`
- master: `da7f30d32c75b42a7c3d787355028ba9b9e939f7193851fbb94e9c04ecf12220`
- render: `6cd6a709c48e2be261ffae283772205e97e96f04da2ba8d278b85808108a77f4`

## Megállási kapu

A v9 helyben mentett, stabil, reprodukálható, de vizuálisan elutasított
anyagpróba. Személyes elfogadást nem állít. Új renderkör nem indult.
