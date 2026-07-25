# ALL-is-One Platform Architecture

## Current scope

The current primary objective is the complete macOS Platform Adapter. Do not
add Core logic, decision-making, interpretation, pipelines or cross-device
features while completing that objective. Future ideas belong in this document
only until a separate sprint explicitly adopts them.

## Constitutional alignment

This technical architecture is subordinate to the ALL-is-One Alkotmány v1.0
and its interpretation documents in `Docs/Constitution/`. Technical choices
must demonstrate alignment with those higher-level principles and may not
weaken them.

## Stable event contract

Every platform adapter communicates with the Core only through `PlatformEvent`
and `EventBus`. A platform event has these stable fields:

`id`, `timestamp`, `source`, `category`, `type`, `severity`, `payload`, and
`metadata`.

The Core must not import or depend on macOS, Linux, Windows, kqueue, FSEvents,
inotify, watchdog, or any other platform mechanism.

## Event flow

`Platform adapter -> Monitor -> EventBus -> Core`

A Monitor never calls the Core directly.

`MacOSAdapter` owns one EventBus and forwards every implemented macOS Monitor
to it. The future Core subscribes only through the adapter's platform-neutral
event subscription; it does not receive a macOS monitor instance.

## Monitor principle

Monitors are event-driven. They use operating-system notifications and do not
poll in a loop. The macOS filesystem monitor uses `kqueue` directly.

The macOS monitor observes only explicitly configured directory trees. It must
not silently monitor the user's entire home directory.

`MacOSAdapter(filesystem_watch_paths=[...])` receives its filesystem paths
explicitly. The adapter does not contain personal paths or decide what should
be watched; future configuration or the Core supplies that choice.

## Application and Tool Discovery

The macOS Discovery snapshot may describe installed application bundles and
the presence of known local tools. This is a read-only platform observation:
bundle metadata is read from the normal macOS application locations, and tool
presence is checked without executing the tool.

This discovery does not launch, control, configure or request permissions for
Finder, VS Code, Git, Shortcuts, Docker or any other application. It provides
evidence for the Capability Registry and Self Model so a later, separately
authorised Skill can use an already installed platform tool instead of
reimplementing it.

The Platform never contains the application-use implementation itself. The
separate Integration layer will own any future technical connection to Finder,
VS Code, Git or another application; the Core owns authorisation and a Skill
may coordinate an approved user goal. See `Docs/ARCHITECTURE_DECISIONS.md`.

## Deferred: Capability Gap Awareness

An installed application does not by itself imply that ALL-is-One can use it.
The Platform may report the observable fact that an application or native tool
is present; the Capability Registry and Self Model later compare this evidence
with the known Platform capabilities, Integrations and Skills.

The resulting state must distinguish at least these meanings:

- **supported:** a verified capability exists for the relevant user goal;
- **recognised but unsupported:** the application is present, but no approved
  Integration or Skill currently uses it;
- **unknown:** ALL-is-One has no reliable basis to describe a relationship.

This comparison can create an explainable development proposal — for example,
that a Blender Integration, a CAD Skill or a new Platform capability should be
researched. It must never download code, alter its own configuration, enable a
permission or claim a new capability automatically.

Every later extension follows the normal controlled path:

`gap recognition -> design -> approval -> implementation -> test -> integrity`

The Platform remains a native fact and capability translator in this model. It
does not interpret a user's goal, choose a development project or control the
recognised application.

## Service Monitor boundary

The first macOS Service Monitor observes lifecycle events that macOS can
provide natively and reliably. It begins with the Ollama GUI application's
`NSWorkspace` launch and termination events. It does not poll a localhost port
or process list.

When ALL-is-One later explicitly starts a service, that start action can record
its own lifecycle event. An independently launched command-line
`ollama serve` process is not detected in this version. Detecting arbitrary
background process launches is deferred with the Endpoint Security capability.

## AI Monitor boundary

The AI Monitor is a Platform Monitor, not an AI decision or execution layer.
It may publish locally observable AI-service and model-state changes, such as
Ollama becoming available, stopping, or models appearing and disappearing.
Every observation must become a platform-neutral `PlatformEvent` through the
EventBus.

The first source is Ollama's local model-manifest store, observed through
native `kqueue` filesystem events. Its `ai.models_changed` event identifies
the provider in payload data (`provider: "ollama"`) rather than making the
event contract Ollama-specific. Other providers may later publish the same
event type through their own native or supported event source; do not add a
provider registry before that work is selected.

It must not select a model or provider, send prompts, start inference, inspect
AI content, or make decisions. Those responsibilities belong to the future
Core and a later AI integration layer.

## Future event sources

These are deliberately deferred, but must publish the same `PlatformEvent`:

- process events;
- network events;
- device events;
- hardware events;
- service events;
- AI events;
- custom events.

## Deferred: full-system process monitoring

The current macOS Process Monitor intentionally uses `NSWorkspace` for
user-facing application lifecycle events. It does not observe all background
processes. Full-system process execution, fork and exit monitoring requires
Apple Endpoint Security entitlement and a System Extension; treat this as a
separate future capability, not as part of the current macOS Adapter sprint.

## Deferred: Hardware Controller

ALL-is-One may later offer specialised workstation or gaming capabilities.
Keep this separate from `Hardware Monitor`:

- **Hardware Monitor** publishes read-only hardware state and events.
- **Hardware Controller** performs explicitly requested, authorised hardware
  actions.

Possible future controller capabilities include performance-profile switching,
power-profile changes, and hardware-specific fan or tuning controls where the
platform safely supports them. They must never be implemented as a side effect
of monitoring, automatic Core decisions, or undocumented background actions.

Each controller action requires a separate security and permission design,
explicit user authorisation at action time, an audit trail, and a safe rollback
or failure behaviour. This is outside the current macOS Adapter sprint.

## Deferred: GPU capabilities and control

GPU drivers belong to the operating system and Platform layer, not to a Skill.
A future platform adapter may report GPU identity, memory, supported compute
backends and observable state such as utilisation, temperature or VRAM where
the operating system permits it. On macOS this includes Metal availability;
other adapters may expose CUDA or ROCm availability through their native
platform mechanisms.

A later, platform-independent GPU Skill may choose how an authorised workload
uses available GPU capabilities. It must not take ownership of driver access.
GPU tuning, power changes, fan control and clock management remain part of the
separate deferred Hardware Controller boundary.

## Deferred: Event Pipeline

The current `EventBus` is intentionally a simple, platform-independent
transport. Before event volume or multiple-device support requires it, evolve
the flow into an Event Pipeline:

`Monitor -> Normalizer -> Deduplicator -> Priority -> EventBus -> Core`

The pipeline must be introduced without making the Core depend on any platform
or transport mechanism. Its future responsibilities include:

- coalescing bursts, such as hundreds of file changes from one `git pull`;
- deduplicating equivalent events, such as repeated device-added notices;
- preserving aggregate information, for example the count of affected files;
- assigning delivery priority independently from severity.

`severity` describes impact (`LOW`, `NORMAL`, `HIGH`, `CRITICAL`). A future
`priority` describes delivery urgency, for example `NOW`, and is not the same
thing as severity.

## Deferred: richer event provenance and timing

When the pipeline is introduced, extend the event contract carefully and with
migration support rather than changing it ad hoc. The planned fields are:

- `event_time`: when the operating system reports that the change happened;
- `received_time`: when ALL-is received the event;
- `platform`: the producing platform, such as macOS;
- `component`: the functional source, such as filesystem;
- `origin`: the concrete native mechanism, such as FSEvents or kqueue.

## Deferred: multiple devices

The Core must remain able to accept the same standard event format from more
than one machine or service. Future sources may include macOS, Windows, Linux,
Docker, Home Assistant, Ollama and mobile devices. The Core must treat their
origin as event data, never as a platform-specific dependency.

### Deferred: secure remote mobile access

Future mobile-device access may use a private mesh VPN such as Tailscale as an
optional transport. Tailscale is not a Core dependency and is not part of the
current macOS Platform Adapter. A later multi-device sprint must define device
identity, mutual authentication, explicit user authorisation, encrypted
transport, revocation and an auditable remote-action boundary before exposing
any remote control or data access.

The remote communication layer must be transport-independent. Tailscale is
only one possible implementation alongside local LAN, WireGuard, HTTPS reverse
proxy or an enterprise transport; none of these may become a Core or Platform
architecture dependency.

## Deferred: internationalisation

After the first end-to-end working ALL-is-One, introduce internationalisation
as a dedicated Core service, not as an optional Skill. A future Language
Manager provides the active user interface locale, communication language,
translation resources, and locale-aware date, time and number formatting.

Source-code identifiers, file names, APIs and event contracts remain English.
User-facing UI text, messages and AI communication language are configurable
and are not required to be the same. Skills use the Core service rather than
implementing their own translation or locale policy.

## Future native implementations

Keep external monitoring dependencies out of the long-term architecture.

- macOS: native APIs such as kqueue, FSEvents, Network framework and IOKit;
- Linux: inotify and other Linux-native event sources;
- Windows: ReadDirectoryChangesW and Windows-native event sources.
