# ALL-is-One

Az ALL-is-One egy platformfüggetlen Core-ra épülő helyi rendszer. A Core nem
kommunikál közvetlenül az operációs rendszerrel: minden rendszeradatot és
rendszereseményt egy platformadapter szolgáltat neki.

## Jelenlegi állapot

A teljes macOS Platform Adapter elkészült. A `MacOSAdapter` egyesíti a
Discoveryt és a natív, eseményvezérelt Filesystem, Process, Network,
Hardware, Device, Service és AI Monitorokat egy platformfüggetlen EventBuson.
Fájlrendszerfigyelés csak explicit `filesystem_watch_paths` paraméterrel
engedélyezhető; személyes útvonal nincs beégetve.

Az Engine is elkészült: a `main.py` belépési pont betölti a helyi
konfigurációt, inicializálja a naplózást, elindítja a Platformot, és SIGINT vagy
SIGTERM esetén rendezett leállást végez. A következő, még nem megkezdett sprint
a Core lesz. A Core kizárólag az EngineRuntime Discovery-kimenetét és
platformfüggetlen eseményeit fogja látni.

A részletes, aktuális állapot és a következő munkacél a
[Docs/PROJECT_STATUS.md](Docs/PROJECT_STATUS.md) fájlban van.

Az ALL-is-One legmagasabb szintű működési alapelvei az
[Alapokmányban](Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md) találhatók. Minden
további fejlesztésnek összhangban kell állnia vele.

## Architektúra

```text
main.py
  ↓
Engine
  ├── konfiguráció, naplózás, életciklus
  └── MacOSAdapter
        ├── Discovery      # egyszeri állapotkép
        └── Monitor        # natív OS-események
                ↓
            EventBus
                ↓
         későbbi Core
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
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_engine import test_engine_builds_runtime_and_forwards_platform_events; test_engine_builds_runtime_and_forwards_platform_events()"
```

További architekturális elvek és későbbre rögzített ötletek:
[Docs/PLATFORM_ARCHITECTURE.md](Docs/PLATFORM_ARCHITECTURE.md).
