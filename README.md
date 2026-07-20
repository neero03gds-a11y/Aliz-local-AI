# ALL-is-One

Az ALL-is-One egy platformfüggetlen Core-ra épülő helyi rendszer. A Core nem
kommunikál közvetlenül az operációs rendszerrel: minden rendszeradatot és
rendszereseményt egy platformadapter szolgáltat neki.

## Jelenlegi állapot

A projekt elsődleges célja jelenleg a teljes macOS Platform Adapter
elkészítése. Elkészült az adapter alapja, a macOS Discovery és a natív,
eseményvezérelt fájlrendszer-Monitor.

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
