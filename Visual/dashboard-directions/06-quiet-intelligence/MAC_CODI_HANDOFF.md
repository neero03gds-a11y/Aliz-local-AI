# Quiet Intelligence — Mac-Codi átadás

## Állapot

A Quiet Intelligence vizuális koncepciója, fő asztali munkafelületei,
állapotnyelve, Widgetje, tablet- és mobiliránya elkészült. A következő fázis a
működő Dashboardba építés és az animáció.

## Vizuális forrásigazság

Elsődleges specifikáció:

- `QUIET_INTELLIGENCE_THEME_SPEC.md`
- `quiet-intelligence.tokens.json`
- `MOTION_AND_AUDIO_SPEC.md`

Közös témaszerződés:

- `../GLOBAL_THEME_SHELL_SPEC.md`

Jóváhagyott fő referenciák:

- `quiet-intelligence-dashboard-static-v2.png`
- `quiet-intelligence-system-status-v1.png`
- `quiet-intelligence-tasks-projects-v1.png`
- `quiet-intelligence-approvals-v1.png`
- `quiet-intelligence-memory-knowledge-storage-v2.png`
- `quiet-intelligence-ai-providers-v4.png`
- `quiet-intelligence-capabilities-integrations-platform-monitors-v1.png`
- `quiet-intelligence-owner-continuity-v1.png`
- `quiet-intelligence-appearance-audio-personalization-v1.png`
- `quiet-intelligence-notifications-activity-v1.png`
- `quiet-intelligence-communication-state-board-v1.png`
- `quiet-intelligence-widget-states-v1.png`
- `quiet-intelligence-tablet-v1.png`
- `quiet-intelligence-mobile-v1.png`

A korábbi `v1`–`v3` képek kísérletek. Azonos felületből mindig a fent megjelölt
legutóbbi jóváhagyott változat az irányadó.

## Megbonthatatlan védjegyszabály

Az eredeti hajtott-fényforma a téma védjegye. Minden nézetben pontosan ugyanaz
a sziluett és anyagkarakter marad:

- hosszú, sötét vízszintes ív;
- magas, aszimmetrikus elefántcsont–arany csúcs;
- lefelé futó finom cián él;
- sötét, finoman mintázott, térbeli anyag.

Nem készülhet felületenként új változat. Csak a méret, elhelyezés, fényerő és
az állapot által vezérelt finom alakreakció változhat.

## Kötelező állapotok

1. `idle` — szinte álló forma, lassú peremfény-légzés.
2. `listening` — cián él ébred a felhasználó felőli oldalon.
3. `dictating` — finom cián mikrorefrakciók a hangból.
4. `processing` — meleg arany fény halad befelé a rétegeken.
5. `speaking` — az arany-elefántcsont él a hang ritmusára deformálódik.
6. `warning` — borostyán figyelemjelzés.
7. `locked` — szürke-fekete anyag, arany-vörös él.

Az állapotváltás nem cserél assetet és nem változtatja meg a védjegy alapvető
sziluettjét.

## Megvalósítási szerkezet

Javasolt komponensek:

```text
QuietIntelligenceTheme
├── QuietHeader
├── TrademarkLightForm
├── WorkspaceSurface
├── FoldedLightEntity
├── SelectedDetailLayer
├── EdgeWorkspaceSignal
├── CommunicationDock
├── QuietWidget
└── ResponsiveQuietLayout
```

A tartalom és a Core-szerződések ne kerüljenek a témakomponensekbe. A téma
csak a meglévő Dashboard-adatokat és műveleteket jelenítse meg.

## Reszponzív szabály

- Desktop: legfeljebb két elsődleges információs réteg, szabad nagy vizuális
  térrel.
- Tablet: egy fő vizuális fókusz, legfeljebb három másodlagos elem és alsó
  részletlap.
- Mobil: egyetlen munkafelület, függőleges navigáció és alulról nyíló
  részletlap.
- Az írás–diktálás–beszélgetés vezérlés minden méreten elérhető.
- Aktív összecsukott munkaterületet vékony peremfény jelez.

## Widget

- Saját Quiet Intelligence Widget, nem a Föld–gyűrű grafika.
- Nincs külön állapotjelző doboz: a védjegyforma fénye és mozgása jelez.
- A chat egy sorból lefelé bővül.
- A vezérlők csak rámutatásra vagy fókuszra jelennek meg.
- Oldalra csukva csak fényrés és visszanyíl marad.
- A hárompontos menü nem lóghat ki a képernyőről.

## Interakciós alapelv

- Nincs hagyományos oldalsáv, kártyarács vagy állandó gombsor.
- A funkció helyét fényvillanás, fénytörés vagy kiszűrődő fény jelzi.
- A kattintható szöveg finom témaszínű aurát kap.
- A munkafelületek összecsukhatók; az aktív ablakok oldalsó fényréssel
  jeleznek.
- A fejléc hasznos adatai kattinthatók: óra, dátum, hely, időjárás, hálózat,
  tulajdonos és Widget.

## Megvalósítási sorrend

1. Theme tokenek és reszponzív töréspontok.
2. Védjegyforma reprodukálása és állapotvezérelt shader/animáció.
3. Fejléc és kommunikációs sáv.
4. Általános munkafelület- és részletréteg-komponensek.
5. Asztali felületek bekötése a meglévő funkciókhoz.
6. Widget és oldalra csukás.
7. Tablet- és mobil-elrendezés.
8. Hangreakció bekötése.
9. Csökkentett mozgás, kontraszt és akadálymentesség.
10. Képi regressziós ellenőrzés a jóváhagyott referenciákhoz.

## Átadási korlát

Az első implementáció nem írhatja felül a jelenlegi működő Dashboardot. A
Quiet Intelligence külön választható témaként készüljön el, és csak vizuális
jóváhagyás után válhat alapértelmezetté.
