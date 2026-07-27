# INTERACTION 5.19 — Dashboard Interaction Adapter

**Állapot:** helyi implementáció alatt

## Cél

A Dashboard vizuális rétege egyetlen, csak olvasható helyi szerződésen át
kapja meg a Core hiteles állapotát. Ez köti össze az `INTERACTION 5.18`
Dashboard Gatewayt a későbbi statikus és orbitális nézettel.

## Helyi szerződés

A már futó Local Web UI loopbackes végpontja:

```text
GET /api/dashboard
```

Sikeres válasznál a forma:

```json
{
  "status": "success",
  "dashboard": {
    "schema": "dashboard_snapshot.v1"
  }
}
```

A `dashboard` érték változatlanul a `Core.describe_dashboard()` által
összeállított, korlátos pillanatkép. A Local Web adapter csak HTTP- és
JSON-fordító; nem olvas közvetlenül Platformból, Storage-ból, providerből
vagy Integrationből.

## Biztonsági határ

- csak `127.0.0.1` loopbacken érhető el;
- nincs CORS, távoli elérés, böngésző-azonosítás vagy tartós session;
- nincs `POST` Dashboard-művelet;
- nincs jóváhagyás, task-módosítás, providerhívás vagy platformparancs;
- a kliens az `origin` jelölést változatlanul jeleníti meg, nem minősítheti
  a `preview`, `unknown` vagy `planned` adatot hiteles működésnek.

## Következő lépés

A Visual Dashboard a fenti, kizárólag olvasható végpontot használhatja egy
Core adapteren keresztül. A Föld–gyűrű–Hold objektumokhoz rendelt ablakok és
későbbi gombok továbbra sem kapnak közvetlen végrehajtási jogot: minden
műveleti szándék külön Interaction- és Core-szerződést igényel.
