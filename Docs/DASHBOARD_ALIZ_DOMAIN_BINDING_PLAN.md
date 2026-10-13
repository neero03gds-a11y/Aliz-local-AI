# Dashboard–Alíz kanonikus domainbekötési terv

## Aktuális bekötési állapot — 2026-10-13

A közös `AlizCommunicationSession` és `Interaction/AlizCommunicationGateway`,
a státusz-read-model, a strukturált értelmezés és kontrollált válaszkapu
kódja elkészült. A webes Dashboard vezérlője még nincs teljesen ezekre átállítva;
az elfogadott grafikai elrendezés változatlan. Ebben az egyesítési körben UI-t
nem fejlesztünk és új audio/API utat nem aktiválunk.

Későbbi feladat: az új turn/revision, Guard Dog/recovery, MeaningDiff/fallback
és tanítási állapotok látható megjelenítése; tesztkörök követése; API-kérésenként
áttekinthető payload és eredmény. A jelenlegi sessionStorage-hozzájárulást és
a voice automatikus send útját át kell tekinteni az első éles próbához.
A mostani 313/3 offline eredmény nem Dashboard- vagy natív hangelfogadás.
[Nyitott tesztek](ALIZ_DEFERRED_TESTS_2026-10-08.md).

**Állapot:** jóváhagyott tervezési és Alpha-követelmény.
**Rögzítve:** 2026-08-24
**Kapcsolat:** `Docs/ALIZ_COGNITIVE_FOUNDATION_AND_EXTENSION_ROADMAP.md`
és `Visual/dashboard-directions/07-layered-reality/PLANNED_WINDOW_CASSETTE_SYSTEM.md`.
A háromszereplős Tanítási mód és a Befogadó tár teljes kivitelezési terve:
`Docs/ALIZ_TEACHING_MODE_AND_INTAKE_VAULT_IMPLEMENTATION_PLAN.md`.

## Cél

Ez a terv rögzíti, hogy az Alíz tanítása és fejlesztése során elkészülő
Core-képességek hol és milyen szerződésen jelennek meg a Dashboardon. Az Alíz
helyi dokumentumai tervezési források; a megvalósítás állapotának igazságforrása
a kanonikus repository, a tesztek és a sprintindex.

## Alpha-határ és az élő tanítás kezdete

A Developer Alpha részleges, de valóban működő tanulási és alaptudási
követelménye:

- verziózott Foundation Knowledge csomag, a személyes memóriától elkülönítve;
- közös `KnowledgeObject`, provenance, evidence, confidence és életciklus;
- szűk forrásbevitel: forrás → jelölt → review → kanonikus rekord;
- Teacher/Validator szerepek, emberi felügyelet és teljes tanítási napló;
- Dashboard-felület a forrás, értelmezés, konfliktus, bizonyosság, review és
  eredmény követésére;
- legalább egy személyesen ellenőrzött, végponttól végpontig tartó tanítási
  folyamat.

Az Alpha nem jelent teljes tananyagot vagy autonóm tömegtanítást. A Dashboard
személyes elfogadása után a tanítás és a kognitív fejlesztés az élő Alízon,
ugyanezeken a Core-, Policy-, review- és auditkapukon folytatódik. Az élő
tanítás tapasztalata visszacsatolhat fejlesztési javaslatokat, de nem írhatja át
automatikusan a Core-t, a Policyt, az identitást vagy az Alkotmányt.

## Kötelező bekötési lánc

```text
Dashboard-ablak
  → verziózott read model vagy intent
  → Core-domain és kanonikus szerződés
  → Policy + owner/session + approval
  → Skill / Agent / Provider / Integration / Platform
  → Core outcome + audit/evidence
  → friss Dashboard snapshot
```

- A Presentation nem hív közvetlenül providert, agentet vagy adaptert.
- Az olvasási szerződés nem ad írási vagy végrehajtási jogot.
- A felületi szándék önmagában nem jóváhagyás.
- Audit és bizonyíték a Core-ban keletkezik; a Dashboard megjeleníti.

## Közös állapotnyelv

Minden kártya és részletes nézet gépi kódokkal hordozza:

- `implementation_status`: `planned`, `in_development`, `under_review`,
  `available`, `restricted`, `failed`;
- `data_status`: `live`, `cached`, `preview`, `unavailable`;
- `provenance`, `evidence_status`, `confidence`, `review_status`;
- `permission_status`, `approval_status`, `license_status`;
- `health`, `version`, `compatibility`, `last_updated_at`.

A Dashboard magyar címkéket használ, a Core gépi kódjai stabilak maradnak.

## Nyolc főmenü és Core-kötéseik

### Felület

| Almenü | Core-kötés |
| --- | --- |
| Áttekintés | `system`, `tasks`, `activity`, `proposals`, `monitors` |
| Beszélgetés | Interaction session, rövid távú memória, voice turn-state |
| Munkafelületek | tervezett Workspace/Layout Registry |
| Projektek és feladatok | Tasks + verified project context |
| Jóváhagyások és értesítések | Proposals + owner/session + Policy outcomes |

### Rendszerek

| Almenü | Core-kötés |
| --- | --- |
| Platformok és eszközök | `platform`, Discovery és readiness |
| Monitorok és rendszerállapot | `monitors`, `system`, operational snapshot |
| Integrált programok | `integrations`, Integration Catalog |
| Automatizálások | Task/Automation Registry + Policy |
| Aktivitás és naplók | `activity`, audit/evidence index |

### Tudás

| Almenü | Core-kötés |
| --- | --- |
| Kontextus és tárhely | CONTEXT 8.x + Storage |
| Memória | MEMORY 9.x, scope és retention |
| Tudástár és Foundation Knowledge | MEMORY 9.5 + COGNITION 20.32 |
| Tudásgráf | COGNITION 20.30/20.32 |
| Források és bizonyítékok | provenance/evidence/confidence/conflict |
| Tudásbevitel és tanítási napló | COGNITION 20.33/20.34 |

A Foundation nézet elkülöníti a gyári alaptudást, személyes memóriát,
önismereti rekordokat és általános kanonikus tudást. A Dashboard nem ír
közvetlenül tudást.

### Kogníció

| Almenü | Core-kötés |
| --- | --- |
| Értelmezett válaszok | Cognition Runtime + Interaction |
| Eredet, bizonyosság és konfliktusok | COGNITION 20.32/20.35 |
| Nyelv és kommunikáció | INTERACTION 5.29/5.51 + Language contract |
| Tanulás és képzés | COGNITION 20.34 + Education Registry |
| Emberi felülvizsgálatok | COGNITION 20.33/20.34 review queue |
| Távoli AI-átadás | AI 6.x + CONTEXT 8.x + Security consent |

A tanítási ablak összeköti a forrást, Teacher-választ, Alíz értelmezését,
KnowledgeObject-jelöltet, Validator-eredményt, bizonytalanságot, konfliktust,
emberi döntést, teszteredményt és verziótörténetet.

A kanonikus Tanítási mód három látható résztvevője a Felhasználó, az LLM és
Alíz. Az LLM engedélykötött, cserélhető közvetítő; eredeti és közvetített
szövege nem olvadhat össze, és nem beszélhet észrevétlenül Alíz nevében. A
Core felügyeli a szerződést, a jogosultságot, a jóváhagyást és az auditot.

## Élő forrásrendezés és fájlkezelő-integráció

A szükséges Core-, Storage-, fájlkezelő- és tudásbeviteli szerződések
elkészülte után Alíz a tanítás részeként javasolhatja a dokumentumok,
lexikonok és más jóváhagyott források saját kanonikus helyre rendezését. A
tényleges fájlműveletet nem Alíz kognitív rétege és nem a Dashboard végzi,
hanem a Core által vezérelt fájlkezelő Skill/Integration.

Az elsődleges beviteli hely egy telepítésenként konfigurált, helyi Befogadó
tár. A Finderből bemásolt és a Dashboardból kiválasztott fájl ugyanabba az
Intake Registry-életciklusba kerül. A mappába érkezés csak `received`
forrásállapot, nem automatikus feldolgozás vagy tudáskanonizálás.

```text
forrás kiválasztása
  → típus-, hash-, méret- és eredetmanifest
  → Alíz besorolási és célgyűjtemény-javaslata
  → Core-validáció + Policy + szükséges jóváhagyás
  → fájlkezelő műveleti szerződés
  → no-clobber másolás vagy áthelyezés
  → célmanifest és integritás-ellenőrzés
  → tudásbeviteli rekord + audit/evidence
  → Dashboard outcome
```

Kötelező szabályok:

- a célhelyet kanonikus gyűjteményazonosító határozza meg, nem egy provider
  vagy modell által szabadon előállított útvonal;
- az import, a fájl elhelyezése, a szöveg feldolgozása és a tudás
  kanonizálása külön életciklus és külön jogosultság;
- nincs csendes felülírás; ütközéskor review vagy szabad alternatív cél kell;
- az eredeti fájl alapértelmezetten megmarad, amíg az ellenőrzött másolat és a
  manifest el nem készül;
- forrás, licenc, nyelv, kiadás/verzió, hash és importidő megőrzendő;
- törlés csak külön, visszaállítható fájlkezelési művelet lehet;
- személyes vagy érzékeny anyag nem kerülhet általános Foundation Knowledge
  gyűjteménybe;
- a dokumentum elhelyezése nem jelenti a tartalmának automatikus elfogadását.

A `Tudásbevitel és tanítási napló` ablak megmutatja a forrás jelenlegi helyét,
a javasolt célgyűjteményt, a besorolás indokát, a művelet kockázatát, a
jóváhagyási állapotot, az integritás-ellenőrzést és a későbbi ingestion
állapotát. Innen külön szándékként kérhető a rendezés, feldolgozás,
felülvizsgálat vagy visszavonás.

### Skillek

| Almenü | Core-kötés |
| --- | --- |
| Telepített skillek és képességek | CORE 3.16/3.17 + SKILLS 7.x |
| Készenléti állapot | INTERACTION 5.50 |
| Jogosultságok | Policy + Security |
| Erőforrások és függőségek | Resource Governance contract |
| Licencek és kompatibilitás | SECURITY 4.19 + License Registry |
| Új képességek és frissítések | DISTRIBUTED 16.7 + approval chain |

Felismerés, letöltés, telepítés, engedélyezés, aktiválás és használat külön
állapot; egyik sem következik automatikusan az előzőből.

### Ügynökök

| Almenü | Core-kötés |
| --- | --- |
| Ügynökkatalógus | Agent Registry |
| Aktív ügynökök és munkamenetek | Agent Runtime + Tasks |
| Feladatok és hozzárendelések | Tasks + Core coordination |
| Futási környezetek | AI 6.4: native/Hermes/OpenClaw/external |
| Jogosultságok, naplók és bizonyítékok | Policy + Security + Audit |

Külső runtime nem kap tulajdonosi, Policy-, approval- vagy
operation-authorityt.

### AI-szolgáltatók

| Almenü | Core-kötés |
| --- | --- |
| Szolgáltatók | `ai` Provider Registry |
| Modellek és helyi modellek | pontos modell/verzió/capability |
| Adatút és adatvédelem | local/remote út + explicit consent |
| Elérhetőség és rendszerállapot | health és readiness |
| Használati engedélyek és előzmények | session consent + payloadmentes audit |

### Központi mag

| Almenü | Core-kötés |
| --- | --- |
| Core és futtatókörnyezet | `system`, Core lifecycle |
| Alkotmány és Policy | Constitution integrity + Policy Registry |
| Identitás, tulajdonos és munkamenet | `owner_session`, Identity Layers |
| Biztonság és integritás | `security`, incident és revocation |
| Döntések, műveletek és audit | decision/operation/outcome chain |
| Jogi és megfelelőségi állapot | SECURITY 4.19 |
| Rendszerverzió és kiadási készenlét | readiness + evidence + acceptance |

## Implementációs sorrend

1. Core-domain és kanonikus adattípus.
2. Read-only snapshot és Gateway-validáció.
3. Dashboard-kazetta valós adatbekötése.
4. Visszirányú intent külön szerződésként.
5. Policy-, owner/session-, approval- és replay-védelem.
6. Core outcome, audit/evidence és Dashboard-visszajelzés.
7. Technikai teszt, majd személyes acceptance.
8. Ellenőrzött fájlkezelő-forrásrendezés és tudásbeviteli összekapcsolás.
9. A Dashboard elfogadása után folyamatos tanítás az élő Alízon.

Nem készül külön Oktatás, Nyelv, Jogi megfelelőség vagy Erőforrások főmenü.
Ezek a Kogníció, Tudás, Skillek és Központi mag szerződéses nézetei maradnak.
