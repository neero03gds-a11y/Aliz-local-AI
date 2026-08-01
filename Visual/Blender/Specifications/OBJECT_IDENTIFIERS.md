# Stabil objektumazonosítók

Az azonosítók API-szerződések. Átnevezésük csak manifest-verzióváltással
engedélyezett.

| Blender / glTF név | Szerep | UI horgony |
|---|---|---|
| `AIO_ROOT` | teljes orbitális világ | – |
| `AIO_CAMERA_MAIN` | jóváhagyott kamera | – |
| `AIO_EARTH` | központi mag / teljes rendszer | `ANCHOR_LABEL_EARTH` |
| `AIO_SECURITY_RING` | biztonság és policy | `ANCHOR_LABEL_SECURITY` |
| `AIO_STORAGE_MOON` | tárhely, memória, tudás | `ANCHOR_LABEL_STORAGE` |
| `AIO_COMPONENT_AGENTS` | ügynökök | `ANCHOR_LABEL_AGENTS` |
| `AIO_COMPONENT_AI_PROVIDERS` | MI-szolgáltatók | `ANCHOR_LABEL_AI_PROVIDERS` |
| `AIO_COMPONENT_SKILLS_ISS` | képességek; az egyetlen ISS | `ANCHOR_LABEL_SKILLS` |
| `AIO_COMPONENT_PLATFORM` | rendszerkörnyezet | `ANCHOR_LABEL_PLATFORM` |
| `AIO_COMPONENT_DEVICES` | eszközök | `ANCHOR_LABEL_DEVICES` |
| `AIO_COMPONENT_AUTOMATION` | automatizálás | `ANCHOR_LABEL_AUTOMATION` |
| `AIO_COMPONENT_CONNECTIONS` | kapcsolatok | `ANCHOR_LABEL_CONNECTIONS` |
| `AIO_SHUTTLE_DISCOVERY` | bejövő adatfolyam | `ANCHOR_LABEL_DISCOVERY` |
| `AIO_SHUTTLE_ATLANTIS` | kimenő adatfolyam | `ANCHOR_LABEL_ATLANTIS` |

## Normalizáló parentek

Minden importált GLB ilyen hierarchiát kap:

```text
AIO_COMPONENT_*
└── MODEL_OFFSET_*
    └── eredeti importált mesh-hierarchia
```

Az alkalmazás kizárólag az `AIO_COMPONENT_*` parentet animálja. Az origó,
skála- és tengelykorrekció a `MODEL_OFFSET_*` objektumban marad, így egy
asset újraimportálása nem változtatja meg a komponens helyét.
