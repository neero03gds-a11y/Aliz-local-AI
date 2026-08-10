# Shared theme Widget contract

**Scope:** every ALL-is-One Dashboard theme.

Collapsing the Dashboard uses the existing canonical, working Dashboard Widget.
Themes do not replace its layout or behavior. They provide only the
state-reactive core visual shown inside the Widget's central button.

## Theme-specific requirements

- Each theme has its own core artwork or code-rendered visual.
- Shape, material, light, motion and compact information layout express the
  active theme's metaphor.
- The Widget remains recognizably ALL-is-One and uses the shared state meanings:
  cyan = active/data, gold = attention, emerald = verified, red = danger.
- Switching theme also switches only the core visual after confirmation.
- Missing theme artwork falls back to a clearly marked neutral fallback, never
  to another theme's image.

## Canonical Widget functions — unchanged

- reopen the full Dashboard;
- close the Widget;
- show owner/session and local/remote connection state;
- show current time and attention count;
- open compact chat or voice input;
- expose urgent approval or safety state;
- preserve the active theme identity.

Dragging, hiding, docking, reopening, the quick menu, chat, dictation,
conversation mode, provider routing and layout persistence remain owned by the
working Dashboard Widget. Theme packages must not duplicate or replace them.

## Required visual states

- `idle` — restrained/static, low energy, still clearly visible;
- `working` — active data flow or theme-native processing motion;
- `speaking` — rhythmic voice response without aggressive flashing.

Future safety states such as attention, offline or blocked may be added only
when the canonical Widget contract exposes them.

## Platform profiles

- macOS, Windows és Linux desktop a teljes lebegő Widgetet használja.
- Nem készül mobil- vagy tablet-Widget.
- A későbbi, témáktól független iOS távoli kliens nem a desktop Widget
  összecsukott változata.
- Reduced-motion uses a static hero visual.
- High-contrast mode replaces glow-only meaning with borders, shapes and labels.

## Asset and acceptance rules

- Every theme folder stores its own Widget-visual source and state baselines.
- Theme Widget filenames must include the theme slug.
- Artwork may not claim live system activity when driven by fixture data.
- The Dashboard and Widget must be visually reviewed together before integration.
