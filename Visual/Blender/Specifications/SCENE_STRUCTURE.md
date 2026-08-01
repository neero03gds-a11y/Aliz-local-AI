# Orbitális jelenetstruktúra

## Referencia

- Kompozíció: `References/approved-orbital-composition.png`
- Referenciafelbontás: 2878 × 1794
- Képarány: 1.6042:1
- A referencia kompozíciós cél, nem közvetlen textúra.

## Blender kollekciók

```text
AIO_ORBITAL_ROOT
├── 00_REFERENCE
├── 10_CAMERAS
├── 20_LIGHTS
├── 30_CORE
│   ├── EARTH
│   ├── SECURITY_RING
│   └── STORAGE_MOON
├── 40_COMPONENTS
│   ├── AGENTS
│   ├── AI_PROVIDERS
│   ├── SKILLS
│   ├── PLATFORM
│   ├── DEVICES
│   ├── AUTOMATION
│   └── CONNECTIONS
├── 50_SHUTTLES
│   ├── DISCOVERY
│   └── ATLANTIS
├── 60_DATA_PATHS
├── 70_UI_ANCHORS
└── 90_EXPORT
```

## Szabályok

- A `AIO_ROOT` a világ origóján áll: `(0, 0, 0)`.
- A Föld középpontja azonos a világ origójával.
- A Föld sugara a térbeli arányrendszer `1,0` egysége.
- A Hold középpontja `3,65` földsugárnyi vizuális távolságra kerül.
- A Hold vizuális átmérője a Föld átmérőjének körülbelül `26%`-a.
- A biztonsági gyűrű fősugara `1,34` földsugár.
- Minden importált modell saját normalizáló parent Emptyt kap.
- A mesh eredeti geometriája nem szolgál alkalmazásállapotként.
- Minden komponens alaptranszformja explicit és verziózott.
- A kamera, fények és komponensek nem kaphatnak betöltéskori random értéket.
- A jelenetben egyetlen `AIO_COMPONENT_ISS` példány lehet.
- A címkék helyét `ANCHOR_LABEL_*` Empty objektumok adják.
- A webes UI a horgony 3D koordinátáját vetíti képernyőre; a szöveg nem
  része a GLB geometriának.

## Kamera és skálázás

- A master kamera a referencia teljes kompozícióját mutatja.
- A böngészős renderer a kamera képarányát tartja, letterbox/crop szabályát
  külön Responsive Config határozza meg.
- Objektumpozíció nem módosulhat viewport-resize eseményre.
- Csak a kamera framing és az UI-elrendezés reagálhat ablakméretre.
