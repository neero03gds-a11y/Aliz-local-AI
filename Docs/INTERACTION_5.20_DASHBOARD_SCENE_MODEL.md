# INTERACTION 5.20 — Dashboard Scene Model

**Állapot:** helyi implementáció és célzott teszt kész; Git-rögzítés előtt

## Cél

A Dashboard vizuális nyelve ne a Core részleteiből, hanem a már hitelesített
`dashboard_snapshot.v1` adatból épüljön fel. A jelenetmodell közös, stabil
elrendezést ad a statikus és az orbitális nézetnek.

## Objektumtérkép

| Vizuális objektum | Dashboard-domain | Jelentés |
| --- | --- | --- |
| Föld | `system` | Core és rendszerállapot |
| Gyűrű | `security` | Biztonság, munkamenet, jogosultsági állapot |
| Hold | `storage` | Context, tudás és tárhely — nem állít tartós Memory-funkciót, amíg az külön nem készül el |
| Műholdak | `platform`, `ai`, `skills`, `integrations`, `tasks`, `activity`, `proposals`, `monitors`, `communication` | Önálló támogató rendszerterületek |

A siklók és egyéb átmeneti objektumok továbbra is későbbi, eseményhez kötött
vizuális rétegek: nem kerülnek állandóan a jelenetbe.

## Szerződés

Az `Interaction.dashboard_scene.describe_dashboard_scene()` kizárólag
`dashboard_snapshot.v1` bemenetet fogad, és `dashboard_scene.v1` eredményt
ad. A Local Web UI a `/api/dashboard` válaszában mindkettőt továbbítja:

```text
dashboard  → hiteles Core Snapshot
scene      → hiteles Snapshotból származtatott vizuális elrendezés
```

A scene objektumai nem tartalmaznak Core-, Platform-, Storage- vagy
Integration-kezelőt, és nem kínálnak végrehajtható parancsot.

## Következő lépés

A Visual Dashboard később a `scene` objektumot a saját statikus és orbitális
nézetéhez kötheti. Objektumra kattintáskor egy csak megjelenítő overlay nyílhat
meg; a műveleti gombok külön, későbbi Core Interaction Contractot igényelnek.
