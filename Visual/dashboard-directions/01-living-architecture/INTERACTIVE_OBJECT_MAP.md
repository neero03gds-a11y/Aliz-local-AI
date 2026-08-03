# Living Architecture — interactive object map

The building is not decorated with menu labels. Canonical Dashboard functions
inhabit recognizable architectural objects. Selecting an object opens the
existing canonical function window above the room scene; the object never
reimplements or replaces the live component.

The original Dashboard menu remains visible and unchanged. Object interaction
is an additional thematic route, never a replacement navigation hierarchy.

Existing orbital component identities are assigned to these objects through
`LEGACY_COMPONENT_PLACEMENT.md`. Their approved miniature models may appear as
surface-anchored holograms, but orbital navigation and free camera movement do
not carry over.

Every object also has a visible focus state, localized accessible name and an
optional hover/focus keyboard hint. A linear room inventory exposes the same
functions without requiring spatial recognition.

## Atrium — meeting and orientation

| Object | Opens | State expression |
| --- | --- | --- |
| Central light table | Overview | building-wide state model projected on glass |
| Conversation bench | Chat / conversation | restrained cyan listening light |
| Owner coat-of-arms panel | Profile and session | owner/session continuity marker |
| Brass notice rail | Notifications | gold cards for attention, emerald for completed |
| Wall directory | Global function search | searchable room and function index |
| Small Atrium model | Widget | collapses Dashboard to canonical Widget |

## Studio — shared work

| Object | Opens | State expression |
| --- | --- | --- |
| Project drafting table | Projects | layered plans and current milestone |
| Task drawers | Tasks | one labelled drawer per active grouping |
| Approval cabinet | Approvals | sealed gold drawers; explicit user gate |
| Review wall | Recent outputs | pinned verified previews, never live claims |
| Shared work terminal | Active work window | canonical window launched on the desk display |

## Library — memory and knowledge

| Object | Opens | State expression |
| --- | --- | --- |
| Verified shelves | Knowledge | emerald shelf markers and provenance plates |
| Memory archive drawers | Memory | user-controlled retention and revocation |
| Capability catalogue | Capabilities | indexed cards with active/available/blocked text |
| Reading desk | Selected evidence | source chain opened as a canonical inspector |
| Restricted glass cabinet | Sensitive memory | permission boundary; never opened by theme logic |

## Observatory — signals and activity

| Object | Opens | State expression |
| --- | --- | --- |
| Panoramic signal window | Monitors | restrained time-series silhouettes |
| Event telescope | Activity | focuses recent auditable events |
| Alert lens | Notifications | warm marker with explicit severity text |
| Comparison console | Multi-monitor comparison | selected signals on a shared viewing surface |

## Connection Hall — routes and providers

| Object | Opens | State expression |
| --- | --- | --- |
| Route map table | Integrations | visible local/external data paths |
| Provider terminals | AI Providers | one terminal per configured provider; status only |
| Network gate panel | Connection | LAN, Wi-Fi, VPN and remote route details |
| Permission turnstile | Authorization detail | shows policy state; cannot grant access itself |
| Sealed external door | External action | remains closed until canonical approval exists |

## Workshop — personalization and construction

| Object | Opens | State expression |
| --- | --- | --- |
| Material sample wall | Theme selector | theme palette, surface and visual identity |
| Typography drawers | Font and density | labelled scale and spacing samples |
| Light-control board | Colour, contrast, translucency | live visual PREVIEW only |
| Motion mechanism | Motion preferences | default/reduced/static examples |
| Voice instrument rack | Voice and sound | available platform voices and feedback sounds |
| Tool cabinet | General settings | canonical settings categories |

## Garage — devices and mobile systems

| Object | Opens | State expression |
| --- | --- | --- |
| Vehicle bays | Vehicles / mobility endpoints | connected, parked, away or unavailable label |
| Device lockers | Platform devices | one secure locker per registered device |
| Charging wall | Power/battery overview | state plus explicit percentage |
| Automation workbench | Automations | canonical automation list and approval state |
| Wide exterior gate | Remote access | route and permission state before opening |
| Service lift | Platform handoff | visual continuity between desktop and remote control |

## Machine Room — protected system operation

| Object | Opens | State expression |
| --- | --- | --- |
| Core chamber | Core state | read-only verified state; never a direct executor |
| Infrastructure racks | Infrastructure | services and local resource summaries |
| Resource gauges | CPU, memory, storage, network | value, freshness and source text |
| Service breaker cabinet | Services | read/status entry; change requires canonical gate |
| Policy lockbox | Policy and authorization | immutable-looking protected threshold |
| Diagnostic terminal | Diagnostics | auditable read-only detail before any proposal |

## Basement Archive — retention and recovery

| Object | Opens | State expression |
| --- | --- | --- |
| Illuminated basement stair | Basement overview | visible access and retention status |
| Archive shelves | Long-term archive | date, source, retention and owner labels |
| Backup vault | Backups and restore points | verified/recoverable/stale state in text |
| Version drawers | Historical versions | ordered, comparable and reversible entries |
| Audit ledger cabinet | Long-term logs | read-only event and provenance records |
| Quarantine room window | Isolated items | reason, source and release authority; no direct release |
| Recovery table | Restore proposal | prepares a proposal; canonical approval remains required |

The basement never hides ordinary Dashboard functions. Search, the global rail
and linear room inventory expose every archival entry without spatial travel.

## Shared environmental architecture

- Clock: Atrium wall clock; opens clock/timezone/alarm/timer surface.
- Date: community calendar board; opens calendar and events.
- Weather: skylight/environment panel; opens weather and forecast.
- Location: building map plate; opens location profile and privacy controls.
- Connection: illuminated route strip leading toward the Connection Hall.

These remain reachable from the global top context at all times; room objects
are an additional thematic entry, not a replacement.

## Interaction rules

1. Object focus reveals a subtle outline and its function name; layout does not
   shift on hover.
2. Enter/Space opens the same canonical window as pointer selection.
3. The first object in each room is focused after the fixed camera transition.
4. Escape closes the topmost window first, then returns to the room, then to the
   Atrium overview.
5. Objects display unavailable, stale, offline and permission-denied states in
   text and geometry as well as colour.
6. No decorative object looks interactive unless it has a function.
7. No interactive object performs an external action directly.
