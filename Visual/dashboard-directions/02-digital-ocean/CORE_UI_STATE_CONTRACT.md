# Digital Ocean — Core–Dashboard állapotszerződés

## Cél

A téma nem talál ki rendszerállapotot. A Core által közölt, forrással és
életciklussal rendelkező állapotot fordítja le áramlásra, mélységre, fényre és
színre.

## Minimális állapotobjektum

```ts
type DigitalOceanViewState = {
  mode: "idle" | "listening" | "dictating" | "processing" |
        "speaking" | "warning" | "locked";
  source: "LIVE" | "PREVIEW" | "VISION" | "UNKNOWN";
  focusDomain?: string;
  route?: { from: string; to: string; status: "active" | "waiting" | "blocked" };
  confidence?: number;
  severity?: "info" | "success" | "attention" | "danger";
  audio?: { inputLevel: number; outputLevel: number; bands: number[] };
  timestamp: string;
};
```

## Megjelenítési leképezés

- `mode` választja ki az alapmozgást.
- `source` kötelezően látható a részletnézetben; `PREVIEW`, `VISION` és
  `UNKNOWN` nem álcázható élő állapotnak.
- `focusDomain` jelöli a kiemelt szigetet.
- `route` csak valódi vagy egyértelműen előnézeti adatáramot rajzolhat.
- `confidence` a fény tisztaságát, nem a mélységet módosítja.
- `severity` kizárólag lokális színjelzés; nem festheti át az egész világot.
- `audio` kizárólag diktálásnál, beszélgetésnél és beszédnél használható.

## Szándékok

A Dashboard csak szemantikus szándékot küldhet:

```ts
type DashboardIntent = {
  type: "open-domain" | "submit-text" | "start-dictation" |
        "start-conversation" | "pause-conversation" |
        "stop-conversation" | "request-action" | "respond-approval";
  target?: string;
  payload?: unknown;
  origin: "desktop-dashboard" | "desktop-widget" | "remote-companion";
};
```

Operációs rendszerparancsot a téma nem hajt végre. A szándék a Gateway–Core–
Policy útvonalon halad, és a válasz határozza meg a következő vizuális
állapotot.

## Hibabiztonság

- Hiányzó vagy ismeretlen állapot: `UNKNOWN`, közel álló, tompított víz.
- Elveszett kapcsolat: az adatáram megszakad, de nincs hamis vörös riasztás.
- Elutasított művelet: lokális arany-vörös záróhullám és olvasható indok.
- Lejárt állapot nem maradhat aktív animációban.
