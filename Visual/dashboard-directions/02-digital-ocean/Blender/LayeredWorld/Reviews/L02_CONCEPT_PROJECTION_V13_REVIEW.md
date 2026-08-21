# Digital Ocean — L02 concept projection v13 review

## Állapot

- Gate: `L02_CONCEPT_DERIVED_TEXTURE_PROJECTION_V13`
- Önellenőrzési állapot: `not_acceptance_ready`
- Személyes elfogadás: `nincs; Gábor döntése szükséges`
- Kiinduló checkpoint: v12, változatlan kamera és geometria
- Pixelpolitika: csak az elfogadott, UI-mentes célkép veszteségmentes kivágásai;
  új vagy helyettesítő textúra nem készült.

## Elkészült bizonyítékok

- Forrás- és hash-manifest:
  `Blender/LayeredWorld/Manifests/l02-concept-source-textures-v13.json`
- Tiszta forrásfoltok:
  `Blender/LayeredWorld/SourceTextures/v13/clean/`
- Első, teljes palástos projekció:
  `Blender/LayeredWorld/Renders/digital-ocean-layered-l02-concept-projection-v13.png`
- Finomított, csak teraszfelületre vetített projekció:
  `Blender/LayeredWorld/Renders/digital-ocean-layered-l02-concept-projection-v13b.png`
- Azonos kamerás döntési összehasonlítás:
  `Blender/LayeredWorld/Renders/digital-ocean-concept-v13b-comparison.png`
- Történeti négyes összehasonlítás (concept, v12, v13, v13b):
  `Blender/LayeredWorld/Renders/digital-ocean-concept-v12-v13-v13b-comparison.png`

## Mit bizonyít a v13?

1. Az elfogadott koncepció eredeti szín-, szintvonal- és mikrofény-karaktere
   Blender-anyagként közvetlenül átvihető a rögzített teraszgeometriára.
2. A teljes palástra vetítés hibás: a függőleges oldalakon a képi perspektíva
   téglás/segmentált mintává törik.
3. A v13b top-only megoldása megszünteti a legsúlyosabb palásthibát, megőrzi
   a v12 mélységi oldalfalait, és olvashatóbb Core-felületet ad.
4. Egyetlen téglalap alakú crop nem helyettesíti a koncepció külön rétegeinek
   tényleges szegmentálását.

## P0 eltérések

- A koncepció összefüggő óceáni mikrostruktúrája és elágazó adatáramlatai nem
  követik a v12/v13 kompozíciót; a forrásfoltok között megszakadnak.
- A víz és a háttér túl sötét, ezért eltűnik a concept mélységi textúrája.
- A koncepció előtéri szakadékának függőleges fénypont- és hálóstruktúrája
  hiányzik.
- A forrás szigeteinek képernyőpozíciója és a kanonikus nyolcszigetes v12
  geometria nem azonos; ezért a crop nem jelent geometriailag pontos UV-atlaszt.
- A koncepció szigeteinek belső áttetszősége, vízbe olvadó pereme és térbeli
  fényrétegzése nincs rekonstruálva.

## P1 eltérések

- A v13b külső palástjai továbbra is a v12 eljárási anyagát használják; ezek
  nem eredeti forráspixelek, csak a meglévő geometriai mélységet őrzik.
- A közvetlen kivágásokban a koncepcióba sütött perspektíva és világítás
  torzul a más alakú teraszokon.
- A teraszvonalak helyenként kettős vizuális ritmust adnak a forráspixel és a
  v12 geometriakontúr együttes megjelenése miatt.
- Az eredeti mikrostruktúra külön részecske-, emisszió-, víz- és áramlatmaszkra
  még nincs szétválasztva.

## Következő egyetlen kapu

`L02_SOURCE_LAYER_MASK_DECOMPOSITION`

Az elfogadott célképből külön, reprodukálható képrétegként kell leválasztani:

1. sziget-albedó és emissziós szintvonalak;
2. óceáni mikrostruktúra;
3. elágazó adatáramlatok és impulzuspontok;
4. előtéri szakadék függőleges fényhálója;
5. mélységi fátyol/fényhierarchia.

Ezek után a rétegek külön UV-/kamera-projekciót és külön fizikai takarást
kaphatnak. A célképben nem látható oldalak továbbra sem nevezhetők kinyert
igazságnak; azok csak dokumentált művészeti rekonstrukciók lehetnek.

## A következő kapu technikai proofja — v14 / 2026-08-14

Állapot: `personally_accepted_source_mask_proof`.

A közvetlen v13/v13b crop-projekció folytatása helyett elkészült egy külön,
reprodukálható képernyőtéri rétegbontás:

- script:
  `Blender/LayeredWorld/Scripts/extract_concept_source_layers_v14.py`;
- kimeneti gyökér:
  `Blender/LayeredWorld/SourceTextures/v14/concept-layers/`;
- döntési contact sheet:
  `concept-source-layer-contact-sheet.png`;
- egzakt rekonstrukció és összehasonlítás:
  `concept-source-reconstruction.png`,
  `concept-vs-source-layer-reconstruction.png`;
- mérés: `source-layer-metrics.json`.

A hat réteg az eredeti elfogadott kép RGB-pixeljeit változatlanul tartja meg;
csak az alfaeloszlás származtatott. A maszkok összege minden képponton 1, a
rekonstrukció 8 bites RGB MAE-je és RMSE-je 0. Ez bizonyítja, hogy a forrás
képi információ veszteség nélkül szétosztható kapcsolható rétegekre.

### Őszinte korlát

Az egzakt rekonstrukció önmagában nem bizonyít szemantikailag tökéletes
szegmentálást. A szakadék, szigettömeg, vízközeg és emissziós pontmező külön
olvasható; az energia- és ködfátyolréteg szándékosan finom. A maszkok csak a
látható képsíkot írják le, a takart és hátoldali geometriát nem. Gábor a v14
rétegbontási proof irányát 2026-08-14-én személyesen elfogadta. A v15
geometriai alkalmazás marad `NEW_PENDING_REVIEW`; v14 Blender-render nem
indult.

## Ellenőrzések

- Python AST: `OK` mindkét v13 scriptre.
- JSON parse: `OK` a source manifestre.
- Blender 5.2.0 LTS háttérrender: `OK` v13 és v13b.
- Kimeneti felbontás: `1688×932`, azonos a rögzített concept-kamerával.
- v12 script/master/render SHA-256: a munkamenet eleji manifesttel változatlanul
  egyezik.
- v14 Python AST: `OK`.
- v14 metrics JSON parse: `OK`.
- Hat `L` maszk és hat `RGBA` forrásréteg: `1688×932`, `OK`.
- Elfogadott forrás és v14 rekonstrukció dekódolt RGB-pixelazonossága: `OK`.
- Blender-futtatás/render: `nem történt`.
