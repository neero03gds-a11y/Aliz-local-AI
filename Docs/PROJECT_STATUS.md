# ALL-is-One Project Status

Last updated: 2026-07-20

## Primary objective

Build the complete macOS Platform Adapter so the future Core communicates with
macOS only through `MacOSAdapter` and platform-neutral events.

## Completed and verified

### macOS Discovery

`Platform/macOS/discovery.py` creates a read-only snapshot with these sections:

- identity and platform;
- CPU, memory and swap information;
- Python, installed packages and applications;
- runtime and filesystem information;
- network interfaces;
- Ollama availability and discovered models;
- battery and temperature data where macOS permits access.

The Discovery tolerates unavailable or permission-restricted optional system
values and returns `None` for them instead of failing the whole snapshot.

### Platform events and EventBus

`PlatformEvent` is the only event object exchanged from Platform toward the
Core. Its stable fields are `id`, `timestamp`, `source`, `category`, `type`,
`severity`, `payload` and `metadata`.

`EventBus` is platform-neutral. A Monitor publishes to it and never calls the
Core directly.

### macOS filesystem Monitor

`Platform/macOS/monitor.py` uses macOS `kqueue` directly, with no polling loop
and no external monitoring package. It listens only to paths supplied when
creating `MacOSMonitor`. A native change notification and clean shutdown were
verified locally.

## Known current boundaries

- `MacOSAdapter` currently constructs `MacOSMonitor()` without watch paths.
  Calling `start_monitor()` therefore starts no filesystem observation until
  the adapter receives a deliberate configuration interface.
- The adapter does not yet expose event subscription to the Core. The
  `EventBus -> Core` integration is consequently not complete.
- Only filesystem events are implemented. Process, network, hardware, service
  and AI/Ollama event sources are still part of the macOS Adapter objective.
- Core, Engine and Agent implementations remain intentionally out of scope
  until the macOS Adapter is complete.

## Required next work

Continue the macOS Adapter only. Start by defining its small public interface
for:

1. supplying deliberate monitor configuration, including watch paths;
2. subscribing the Core-facing consumer to `PlatformEvent` values;
3. keeping the Core independent of macOS-specific APIs and names.

Then add the remaining macOS event sources one at a time, with a test after
each source. Do not introduce Event Pipeline, deduplication, priority queues,
cross-device transport or Core decision logic during this objective.

## Working rules

- One sprint has one goal.
- Finish and verify the current goal before moving on.
- Do not redesign architecture during implementation.
- Do not pre-optimise or add future-only mechanisms.
- Record future ideas in `PLATFORM_ARCHITECTURE.md`; do not implement them
  unless a later sprint explicitly chooses them.

## Verification commands

Run from `ALL-is-One/`:

```bash
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_discovery import test_discovery_returns_complete_snapshot; test_discovery_returns_complete_snapshot()"
PYTHONDONTWRITEBYTECODE=1 ./.venv/bin/python -c \
  "from test_monitor import test_event_bus_delivers_normalized_events; test_event_bus_delivers_normalized_events()"
```

The native kqueue check creates a temporary directory, subscribes a
`MacOSMonitor`, writes one temporary file, then verifies delivery and clean
shutdown. It is not yet stored as an automated test file.
