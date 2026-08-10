# Digital Ocean — Static World v2 review

**Dátum:** 2026-08-10
**Státusz:** `visual_gate_rejected_supervisory_review`
**Hatókör:** megőrzött Blender-kísérlet, nem implementációs alap

## Artifactok

- `../Scripts/build_static_world_v2.py`
- `../Masters/digital-ocean-static-world-v2.blend`
- `../DraftRenders/digital-ocean-static-world-v2.png`
- `../DraftRenders/digital-ocean-static-world-v2-comparison.png`

## Elutasítás indokai

### P0

- Az óceáni mikrostruktúra túl erős, kontrasztos és egyenletesen zajos;
  finom víz és kausztika helyett térképszerű örvénymintává vált.
- A domain-szigetek sötét dróthálóknak hatnak, nem áttetsző, belül világító,
  óceánból kinövő képződményeknek.
- A Core továbbra is topográfiai kontúrtömeg.
- A belső fénytestek lapos, világos foltokként jelennek meg, nem réteges
  volumetrikus fényként.
- Az alsó meleg folt mesterséges maradt, nem hiteles batimetrikus polc.
- A kompozíció elvesztette a célreferencia sötét, elegáns mélységét és vizuális
  hierarchiáját.

### P1

- A nagyfrekvenciás vízminta elnyomja a szigeteket és a negatív teret.
- Az áramlatok még mindig túl tiszta, tervezett vonalak.
- A távolsági köd és kontrasztcsökkenés elégtelen.
- A részecskék különálló fehér jelekként olvashatók.
- A Core borostyán–pezsgő fényhierarchiája nem alakult ki.

## Provenance

### v1

A `build_static_world_v1.py` fájlt a v2 munka elején tévesen módosítottuk,
majd a rögzített változáselőzmény alapján visszaállítottuk. Korábbi source-hash
vagy byte-for-byte archív példány hiányában az állapota:

`v1_script_provenance_unverified_after_restore`

A v2 útvonalak hiánya és az AST-ellenőrzés önmagában nem bizonyítja a pontos
történeti azonosságot.

Rögzített SHA-256 értékek:

- visszaállított v1 script: `5b27c4aff510c5dfe49de2866613a1630aaeae8d2d06096f766cc857a8b2ba3e`
- megőrzött v1 master: `e1f65e715b3ecad1dd413ccbae74a002f121ef5f2e151bbf83221adf1f6b1d8c`
- megőrzött v1 render: `65da63d5e18aac5d48ff00088a8ecfce20aa546c43f6765ec3478591840997f3`

A v1 mastert és rendert a v2 körben nem rendereltük újra.

### v2

- script: `9dad9e7144c36a9f4df77d73b795be361719b4e84f1a409e0d4a05fba15603f6`
- master: `1cc65667569d3ad273c31c6d0d49d8c3759a980be0d7ab28b64c439e185c592b`
- render: `963152b6b52cca06f160669d3aad2c8960dd44f0c9f745e583d3f2b149d755dd`
- összehasonlítás: `53d22d7c96cc6a3237d9fe06aa3ace36c7b2e24fe45322510bf93a944c7ba1af`

## Ellenőrzések

- Blender 5.2 LTS háttérfuttatás: sikeres, kilépési kód 0.
- A v2 master és 1920 × 1080 PNG külön v2 néven létrejött.
- A v2 render eredeti felbontásban meg lett nyitva és vizsgálva.
- A v1 és v2 Python-szkript AST-ellenőrzése sikeres.
- A téma JSON-fájljainak szintaktikai ellenőrzése sikeres.

## Kanonikus elemszám

A világ egy Core-ból és nyolc funkcionális domain-szigetből áll: Tasks,
Memory, Relations, Capabilities, AI, System, Automation és Security. A hét
szigetre utaló korábbi QA-szöveg elavult.

## Következő kapu

Az elfogadott célreferencia:
`../References/digital-ocean-v1-textured-target-v1.png`.

Következő későbbi Blender-feladatként kizárólag külön Core look-development
jelenet készülhet. Teljes világot addig nem generálunk újra, amíg a Core-anyag,
belső fény, rétegvonalak és mélységi áttűnés személyesen nincs elfogadva.

Új renderkör ebben a review-ban nem indul. UI-, Core-, Alpha-, Presentation- és
Git-munka tilos.
