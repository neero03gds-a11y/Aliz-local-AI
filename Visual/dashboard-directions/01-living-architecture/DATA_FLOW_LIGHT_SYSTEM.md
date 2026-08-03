# Living Architecture — architectural data-flow light system

Living Architecture does not use shuttles or vehicles to represent data flow.
Data moves as restrained running light physically integrated into the building.

## Physical carriers

- thin illuminated joints between floor slabs;
- recessed wall-edge light channels;
- glass-covered route strips;
- stair and handrail light lines between levels;
- narrow ceiling service tracks in technical rooms;
- object-edge routes between a terminal and its room exit.

The route is part of the architecture, never a floating sci-fi line.

## Flow sequence

1. The source object receives a short cyan edge highlight.
2. A narrow light segment moves along the registered architectural route.
3. Junctions light only as the segment passes through them.
4. The destination receives one restrained arrival pulse.
5. The route fades back to its unlit material state.

Direction communicates source and destination. Reverse flow uses the same
physical route in the opposite direction.

## State treatment

| Meaning | Light treatment | Required non-motion signal |
| --- | --- | --- |
| Local data | cyan running segment | source and destination names |
| Verified result | emerald arrival marker | check geometry and verified label |
| Approval required | gold segment stops at threshold | diamond gate and approval text |
| Blocked/error | coral segment stops before destination | broken route and reason |
| Offline | no running light | dark broken route and offline label |
| PREVIEW | restrained cyan sample | persistent PREVIEW source plate |

## Movement limits

- Only a short segment moves; the entire route never flashes.
- No strobing, chasing rainbow colours or decorative continuous loops.
- Multiple concurrent routes are capped and visually separated.
- Ambient building light must not imitate the start-to-arrival sequence.

Reduced-motion mode shows a static highlighted route, a direction marker,
named source/destination and a static arrival state.

## Integration boundary

The theme receives a canonical route/state snapshot. It does not infer data
transfer, monitor traffic or claim that a transfer is active. Missing route data
renders unavailable rather than generating decorative flow.
