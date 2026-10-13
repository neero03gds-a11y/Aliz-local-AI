# Alíz kognitív Foundation — kanonikus dokumentációs baseline

**Állapot:** technikailag implementált és automatizáltan ellenőrzött Alpha-foundation

**Dátum:** 2026-08-21

**Személyes elfogadás:** nem történt

## Cél és igazságforrás

Ez a dokumentum egységes belépési pontot ad az Alíz-tervekből átvett
Foundation Knowledge és funkcionális kognitív architektúra jelenlegi
állapotához. Nem új specifikáció, és nem írja felül a kódot, a teszteket, a
Capability Maturity Registryt vagy a részletes sprintdokumentumokat.

Az értelmezési sorrend:

1. kanonikus Git-forrás és automatizált tesztek;
2. Capability Maturity Registry és release-integritási bizonyíték;
3. az alább hivatkozott részletes sprintdokumentumok;
4. ez az összefoglaló baseline;
5. az eredeti Alíz-tervek és kutatási anyagok.

## Egységes technikai állapot

| Terület | Alpha-foundation állapota | Kanonikus dokumentáció |
| --- | --- | --- |
| `COGNITION 20.31–20.32` | bounded Working Memory és eredetjelölt Perception Input implementálva | `COGNITION_20_31_WORKING_MEMORY.md`, `COGNITION_20_32_PERCEPTION_INPUT.md` |
| `COGNITION 20.33–20.37` | figyelem, csatornák, világmodell, kauzalitás és predikció minimális biztonságos alapja implementálva | `COGNITION_20_33_20_37_MODELING_FOUNDATION.md` |
| `COGNITION 20.38–20.42` | cél-, jelentőség-, érték-, integrációs és opciós alap implementálva | `COGNITION_20_38_20_42_GOAL_VALUE_INTEGRATION.md` |
| `COGNITION 20.43–20.47` | döntés, tisztázás, metakogníció, outcome és experience alap implementálva | `COGNITION_20_43_20_47_DECISION_EXPERIENCE.md` |
| `COGNITION 20.48–20.50` | kontrollált konszolidáció, társas modell és autobiografikus önmodell alap implementálva | `COGNITION_20_48_20_50_AND_KNOWLEDGE_21_2B_21_3.md` |
| `KNOWLEDGE 21.0–21.3` | felelősségi határ, verziózott séma, 13 packból álló 80 fogalmas katalógus és read-only Birth State kötés implementálva | `KNOWLEDGE_21_0_21_2A_FOUNDATION.md`, `KNOWLEDGE_21_2_ALPHA_MINIMUM_AND_INTEGRITY.md` |
| `KNOWLEDGE 21.4–21.5` | negatív tudás, konfliktuskapuk és release-integritási kötés implementálva | `KNOWLEDGE_21_2CD_21_4_21_5_AND_SKILLS_7_12.md`, `KNOWLEDGE_21_2_ALPHA_MINIMUM_AND_INTEGRITY.md` |
| Core/Cognition/Dashboard vertikum | lokalizált query, sourced cognition bridge, local-first router és payloadmentes read model integrálva | `FOUNDATION_KNOWLEDGE_CORE_COGNITION_DASHBOARD.md`, `FOUNDATION_KNOWLEDGE_CORE_LIFECYCLE_INTEGRATION.md`, `FOUNDATION_KNOWLEDGE_LOCAL_FIRST_COGNITION_ROUTER.md` |

## Kötelező határok

- A Foundation Knowledge nem Constitution, Policy, személyes Memory vagy
  provider által generált igazságforrás.
- A Cognition nem adhat magának authorityt, nem írhat közvetlenül kanonikus
  tudást vagy memóriát, és nem hajthat végre műveletet.
- A funkcionális kognitív architektúra nem emberi agy-, tudat- vagy
  érzelemrekonstrukció, és nem általános intelligencia állítása.
- A technikai foundation készültsége nem jelent személyes elfogadást,
  termékérettséget vagy release-készséget.
- Külső Hermes/OpenClaw minta csak szelektív, provenance- és Policy-kötött
  adapterként vizsgálható; külön authority nem kerülhet a rendszerbe.

## Bizonyíték és folytatás

A korábbi technikai lánc checkpointjai a történeti
[Developer Alpha fában](DEVELOPER_ALPHA_PROGRESS_TREE.md) maradnak.
A mai rendszerbeli helyet és hiányokat az [Alíz-munkafa](ALIZ_WORK_TREE.md)
A05–A06 ágai mutatják; az aktuális kapukat az
[új Alpha-baseline](ALIZ_DEVELOPER_ALPHA_BASELINE.md) és a
[sprintindex](WORKSTREAM_AND_SPRINT_INDEX.md) rögzíti. A fenti 2026-08-21-i
bizonyítékok nem jelentenek automatikus elfogadást az új integrációra.
Ez a dokumentációs egységesítés nem indít új implementációs sprintet.
