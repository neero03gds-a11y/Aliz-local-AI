# D.9 — ALL-is-One Visual Self Model

## Alapelv

A Dashboard nem hagyományos adminfelület és nem egymástól független widgetek
gyűjteménye. Az ALL-is-One aktuális állapotának emberileg értelmezhető vizuális
leképezése:

- mit lát;
- mit tud;
- mit csinál;
- mire vár;
- mit javasol;
- honnan származik az információ;
- mennyire tekinthető hitelesnek.

## Állapoteredet

Minden megjelenített rendszeradat kötelező eredetjelölést kap.

| Állapot | Jelentés |
| --- | --- |
| `LIVE` | Hiteles helyi adat vagy csatlakoztatott adapterből érkező állapot |
| `PREVIEW` | Működő, de szimulált felületi viselkedés vagy adat |
| `VISION` | Tervezett, még nem implementált képesség |
| `UNKNOWN` | Nincs elegendő hiteles információ |
| `RESTRICTED` | A képesség ismert, de szabály vagy engedély korlátozza |
| `ERROR` | Hiteles adatforrás által igazolt hiba |

Ismeretlen vagy nem csatlakoztatott állapot nem jelenhet meg egészségesként.

## Elsődleges rendszerterületek

- Core
- Security
- Workspace
- AI és providerek
- Platform
- Git
- Context
- Approved Actions
- Trust Network
- Memory

Minden területhez tartozik:

- emberi állapotleírás;
- technikai adatforrás;
- bizonyossági szint;
- Core- vagy adapterkapcsolat;
- kapcsolódó kezelőfelület.

## Vizuális viselkedés

A központi Föld-vizualizáció később ugyanebből a Self Modelből épül fel:

- forgás: aktív rendszerfolyamat;
- csomópont: élő komponens vagy hiteles adatforrás;
- kapcsolati vonal: aktív adatútvonal;
- arany jelzés: döntésre vagy jóváhagyásra vár;
- tompított terület: ismeretlen vagy korlátozott;
- lokalizált vörös jelzés: igazolt hiba;
- beszédhullám: audio- vagy beszédállapot.

A Földre kattintva a teljes ALL-is-One Self Model nyílik meg. A körülötte
statikusan elhelyezett Hold a Memory, Knowledge és Storage összefoglaló kapuja,
a feliratozott műholdak pedig a képességcsoportokat jelölik. A részletes
szemantikai és interakciós tervet a `CENTRAL_ORBIT_DASHBOARD_CONCEPT.md`
tartalmazza.

## Gateway-határ

```text
Dashboard UI
    ↓
View Model
    ↓
Dashboard Gateway
    ├── Preview Simulator
    └── Core Interaction Adapter
            ↓
           Core
```

A D.11 előtt a Self Model elsősorban `PREVIEW`, `VISION` és `UNKNOWN`
állapotokat jelenít meg. A `LIVE` jelölés csak ténylegesen rendelkezésre álló
helyi adatnál használható.
# Felületi eredetjelölés

A fő navigáció minden felületnél rövid eredetjelzést mutat:

- `P` / `PREVIEW`: interaktív, de szimulált adatok;
- `V` / `VISION`: tervezett képesség, amely mögött még nincs működő adapter;
- `L` / `LOCAL`: ténylegesen működő, kizárólag helyi felületi beállítás.

Az aktív felület teljes jelentése a fejlécben is megjelenik. A `LOCAL` jelölés
nem jelent Core által hitelesített rendszeradatot vagy `LIVE` Core-kapcsolatot.
`LIVE` csak akkor használható, ha a későbbi Gateway az adat forrását és
frissességét is igazolja.

## Monitorok központ

A Rendszerkép emberi Self Modelje mellett külön műszaki Monitorok felület
mutatja a gép erőforrásait. Minden metrika tartalmaz:

- értéket és mértékegységet;
- adatforrást;
- utolsó frissítési időt;
- eredet- vagy hozzáférési állapotot;
- opcionális leválasztható widget-hozzárendelést.

Hiányzó érzékelő `UNKNOWN`, engedély vagy Policy miatt nem olvasható adat
`RESTRICTED`. Egyik sem jelenhet meg nullaként, zöldként vagy egészségesként.
A jelenlegi CPU-, memória-, tárhely- és hálózati értékek `PREVIEW` adatok.
