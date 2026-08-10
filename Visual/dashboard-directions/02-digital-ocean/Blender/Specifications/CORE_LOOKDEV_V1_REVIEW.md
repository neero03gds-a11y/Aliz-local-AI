# Digital Ocean — Core Look-Development Gate v1 review

**Dátum:** 2026-08-10
**Állapot:** `visual_gate_rejected_self_review_pending_gabor_decision`
**Személyes elfogadás:** nincs

## Artifactok

- terv: `CORE_LOOKDEV_V1_PLAN.md`
- script: `../Scripts/build_core_lookdev_v1.py`
- master: `../Masters/digital-ocean-core-lookdev-v1.blend`
- render: `../DraftRenders/digital-ocean-core-lookdev-v1.png`
- összehasonlítás:
  `../DraftRenders/digital-ocean-core-lookdev-v1-comparison.png`
- célreferencia:
  `../References/digital-ocean-v1-textured-target-v1.png`

## Eredmény

A külön Core-jelenet technikailag elkészült, de a render nem teljesíti a
személyesen elfogadott célreferencia anyag- és fénykarakterét. Újabb renderkör
nem indult.

## P0 eltérések

1. **Makettszerű forma:** a Core továbbra is topográfiai tárgyként ül a
   felszínen, nem az óceánból organikusan kinövő fényképződményként.
2. **Túl világos környezet:** a petrol háttér és a cián megvilágítás elveszi a
   célkép sötét, elegáns mélységét és kontraszthierarchiáját.
3. **Vastag rétegvonalak:** a fehér kontúrok uralják a formát, és műszaki
   maketté teszik a Core-t.
4. **Különálló belső gömbök:** a hotspotok világos gömbökként/babformákként
   olvashatók; nincs egybefüggő, réteges volumetrikus fénytömeg.
5. **Hibás fényhierarchia:** a pezsgő-arany belső fény nem központi fókusz,
   miközben a cián héj és a fehér vonalak túl hangsúlyosak.

## P1 eltérések

- A kamera túl közel van, ezért a forma levágott tárgynak hat, nem a nagyobb
  óceáni világ természetes csomópontjának.
- A héj felső nyílása és a világos belső foltok túl szabályosak.
- Az óceán mikrostruktúrája a renderben alig olvasható, a háttér homogén.
- A célreferencia finom arany átcsorgása és apró fénycsomópontjai hiányoznak.
- A Core és az óceán találkozásánál nincs hihető áttűnés vagy batimetrikus
  mélységi kapcsolat.
- A részletek eredeti felbontásban is szemcsések, de nem finoman rétegzettek.

## Ami technikailag igazolható

- A Core külön masterben és külön scriptből épült fel.
- A korábbi statikus v1/v2 artifactokat nem írta felül.
- A jelenet nem tartalmaz domain-szigeteket, UI-t vagy animációs rendszert.
- A script Python szintaktikai ellenőrzése sikeres.
- A Blender 5.2 háttérfuttatás és a PNG-mentés sikeres.
- A render és az összehasonlítás eredeti felbontásban meg lett vizsgálva.

## Döntési pont Gábor számára

Ezt a változatot nem javaslom vizuális elfogadásra. Gábornak az összehasonlító
képen elsősorban a forma anyagszerűségét, a belső fény térbeliségét, a
rétegvonalak finomságát és a sötét óceáni hierarchiát kell megvizsgálnia.

Újabb Blender-kör csak külön döntés után indulhat.
