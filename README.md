# ALL-is-One

Az ALL-is-One egy platformfüggetlen Core-ra épülő helyi rendszer. A Core nem
kommunikál közvetlenül az operációs rendszerrel: minden rendszeradatot és
rendszereseményt egy platformadapter szolgáltat neki.

## Jelenlegi állapot

A projekt elsődleges célja jelenleg a teljes macOS Platform Adapter
elkészítése. Elkészült az adapter alapja, a macOS Discovery, a natív,
eseményvezérelt fájlrendszer-Monitor és a felhasználói alkalmazások
életciklusát figyelő Process Monitor, valamint a hálózati útvonalváltozásokat
figyelő Network Monitor és az energia-, hő- és alvási állapotokat figyelő
Hardware Monitor, valamint a kamera- és mikrofon-eszközöket figyelő Device
Monitor.

A részletes, aktuális állapot és a következő munkacél a
[Docs/PROJECT_STATUS.md](Docs/PROJECT_STATUS.md) fájlban van.

## Architektúra

```text
macOS
  ↓
MacOSAdapter
  ├── Discovery      # egyszeri állapotkép
  └── Monitor        # natív OS-események
          ↓
      EventBus
          ↓
        Core
```

A Platform réteg kizárólag adatot és eseményt szolgáltat. Nem tartalmaz
Core-logikát, döntéshozatalt vagy értelmezést.

## Projektstruktúra

```text
ALL-is-One_Project
├── ALL-is-One
│   ├── Core
│   ├── Engine
│   ├── Platform
│   ├── Skills
│   ├── Memory
│   ├── Knowledge
│   ├── Workspace
│   ├── Development
│   ├── Archive
│   ├── Installer
│   ├── Logs
│   └── test_*.py
├── Docs
├── requirements.txt
└── README.md
```

| Mappa | Szerepe |
| --- | --- |
| `Core` | Platformfüggetlen intelligencia. |
| `Platform` | Operációs rendszer adapterek. |
| `Engine` | A Core futtatási infrastruktúrája. |
| `Skills` | Funkcionális képességek. |
| `Memory` | Hosszú távú memória. |
| `Knowledge` | Tudásbázis. |
| `Workspace` | Ideiglenes munkaterület. |
| `Development` | Fejlesztői segédeszközök és anyagok. |
| `Archive` | Régi verziók és mentések. |
| `Installer` | Telepítő és bootstrap. |
| `Logs` | Naplófájlok. |

## Fejlesztői környezet

```bash
cd ALL-is-One
./.venv/bin/python -m pip install -r ../requirements.txt
```

## Ellenőrzés

```bash
cd ALL-is-One
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_discovery import test_discovery_returns_complete_snapshot; test_discovery_returns_complete_snapshot()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_monitor import test_event_bus_delivers_normalized_events; test_event_bus_delivers_normalized_events()"
```

További architekturális elvek és későbbre rögzített ötletek:
[Docs/PLATFORM_ARCHITECTURE.md](Docs/PLATFORM_ARCHITECTURE.md).
