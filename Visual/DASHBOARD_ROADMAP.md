# ALL-is-One Dashboard roadmap

**Állapot:** tervezési javaslat  
**Azonosító:** `DASHBOARD D.x`  
**Kapcsolódó munkaterület:** `INTERACTION 5.x`  
**Elsődleges forrás:** `VIZUALIS_KONCEPCIO.md`

## A jelenlegi fejlesztési szál határa

Ez a vizuális fejlesztési szál kizárólag helyi fájlokon dolgozik.

- Nem végez Git-műveletet.
- Nem készít commitot vagy branchet.
- Nem pushol és nem szinkronizál a GitHubbal.
- A Git- és GitHub-integrációt a külön fejlesztési szál kezeli.
- Az elkészült látványtervek és specifikációk a helyi `Visual` gyűjtőmappába kerülnek.

Ez a munkafolyamat-korlát nem termékfunkció-korlát. A kész ALL-is-One később hitelesített eszközökről, webes felületen és VPN-en keresztül is használható lehet, a szükséges Communication, Trust, Security, Policy és Remote Access határok elkészülése után.

### Párhuzamos felelősségek

```text
Visual Codi / Visual munkafolyamat
  Blender → vizuális világ → modellek → animációk → témák
  → jóváhagyott Presentation export

Core munkafolyamat
  Dashboard Gateway → Scene Model → Interaction Contract
  → állapot-, jóváhagyás- és funkcióbekötés
```

A Visual munkafolyamat készíti a látványt; a központi sprintfában a Dashboard
csak a Core-kezelés és a behuzalozás miatt szerepel. Egyik folyamat sem veszi
át a másik felelősségét. A `Visual/Blender` szerkesztési forrás, ezért csak
jóváhagyott export kerülhet a futó `Presentation` példányba.

## 1. Cél

A Dashboard az ALL-is-One Core-központú, személyre szabható vizuális
munkatere. A közös vizuális világ, Scene Model és UI-szerződés
platformfüggetlen; az alkalmazáshéj, a natív bemenet és szükség esetén a
renderelő backend platformfüggő. Nem hoz önálló döntést, nem hív közvetlenül
operációsrendszer-funkciót, AI-providert, Skillt vagy Integrationt. Minden
valós kérés és művelet a Core publikus interakciós szerződésén keresztül halad.

A 3D jelenet nem adatfal és nem korlátlanul növekvő univerzum. Körülbelül
10–15, stabilan elhelyezett objektummal vizuális identitást, navigációt,
rendszerterületeket és hangulatot ad. A tényleges tartalom lebegő
munkapanelekben, oldalsávban és chat overlayen jelenik meg.

A fejlesztés két egymásra épülő eredményt céloz:

1. **Vizuális Experience Preview:** teljesen interaktív, szimulált adatokkal működő felületi héj.
2. **Core-connected Dashboard:** ugyanaz a felület hiteles Core-állapottal és engedélyezett végrehajtási útvonalakkal.

## 2. Állandó sprintelvek

- Egy sprint egyetlen, jól körülhatárolt felelősséget kap.
- A UI soha nem kerülheti meg a Core-t.
- A szimulált adat vizuálisan és technikailag is megkülönböztethető a hiteles Core-adattól.
- Ismeretlen, nem konfigurált vagy nem implementált állapot nem jelenhet meg egészségesként.
- A platformfüggetlen felületi mag nem tartalmazhat közvetlen macOS-, Windows- vagy Linux-parancsot.
- A platformadapterek ugyanazt a UI-szerződést teljesítik.
- A jóváhagyott látvány termékkövetelmény; technikai optimalizálás nem
  egyszerűsítheti vagy cserélheti le generikus megjelenésre.
- A 3D kompozíció rögzített, verziózott jelenetből származik; indításkor nem
  rendeződhet véletlenszerűen újra.
- A címkék stabil 3D horgonypontokhoz kapcsolódnak.
- Az elsődleges cél ugyanazon scene asset és renderelőmag használata minden
  asztali platformon. OS-specifikus renderer csak bizonyított szükség esetén,
  ugyanazon vizuális megfelelőségi kapuval készülhet.
- Minden animációhoz tartozik csökkentett mozgású változat.
- Minden rámutatásos művelet billentyűzettel és kisegítő technológiával is elérhető.
- A veszélyes műveletekhez következmény-előnézet és a Core által meghatározott jóváhagyás tartozik.
- Egy sprint lezárása bemutatható, tesztelhető felhasználói eredményt ad.

## 3. Javasolt technikai rétegek

```text
Figma UI master + Blender 3D scene master
        ↓
Dashboard UI, Scene Model és animációk
        ↓
platformfüggetlen View Model
        ↓
Dashboard Gateway szerződés
        ├── Preview Simulator
        └── Core Interaction Adapter
                    ↓
                  Core
                    ↓
       ApprovedAction / eredmény
                    ↓
 Integration vagy platform-végrehajtó
```

A UI kizárólag a Dashboard Gatewayt ismeri. A Preview Simulator és a valódi
Core adapter azonos esemény- és parancsszerződést teljesít. A professzionális
gyártási és vizuális megfelelőségi folyamat külön forrása:
`DASHBOARD_PRODUCTION_PIPELINE.md`.

## 4. Mérföldkövek

| Mérföldkő | Sprintek | Eredmény |
| --- | --- | --- |
| M1 — Visual Foundation | D.1–D.3 | Egységes design system és működő vizuális állapotmotor |
| M2 — Experience Preview | D.4–D.7 | Teljes, személyre szabható Dashboard szimulált adatokkal |
| M3 — Operational Surfaces | D.8–D.10 | Chat, monitorok, képességek, Agentek és jóváhagyások |
| M4 — Core Connection | D.11 | Hiteles Core-adatok és Core-on átmenő kérések |
| M5 — Living Interface | D.12–D.13 | Hangvezérelt vizualizáció és natív platformhéjak |
| M6 — Local Preview Release | D.14 | Akadálymentes, tesztelt helyi Dashboard Preview |
| M7 — Remote Experience | D.15 | Hitelesített távoli Dashboard-kliens weben, eszközökön és VPN-en |

## 5. Sprintterv

## DASHBOARD D.1 — Product Contract és információs architektúra

**Cél:** rögzíteni, mit mutathat és mit kérhet a Dashboard.

**Tartalom:**

- fő képernyők, panelek és navigáció;
- Human, Advanced és Diagnostic részletességi szint;
- hiteles, szimulált, ismeretlen és hibás adatok megkülönböztetése;
- UI-szándékok és események platformfüggetlen neve;
- Core-, Skill-, Integration-, Agent- és provider-határok;
- reszponzív nézetek és widgetméretek.

**Kész, ha:**

- minden tervezett felületi elemnek van felelőssége és adatforrása;
- nincs közvetlen platformparancs a UI-szerződésben;
- elkészül az első képernyő- és navigációs térkép.

**Függőség:** meglévő Interaction Contract és vizuális koncepció.

---

## DASHBOARD D.2 — Design system és állapotnyelv

**Cél:** egységes, újrahasználható vizuális komponensrendszer.

**Tartalom:**

- kék–arany–zöld funkcionális színrendszer;
- tipográfia, térközök, panelek és üvegfelületek;
- gombok, mezők, listák, kártyák, menük és dialógusok;
- státuszjelzők: észlelt, elérhető, engedélyezett, aktív, korlátozott, hibás;
- emberi és diagnosztikai információ elkülönítése;
- világosabb, sötétebb és nagy kontrasztú változat;
- akadálymentes fókusz- és billentyűzetállapotok.

**Kész, ha:**

- minden alapkomponens bemutatható katalógusban;
- a státuszok szín nélkül is megkülönböztethetők;
- elkészülnek a design tokenek.

**Függőség:** D.1.

---

## DASHBOARD D.2A — Professzionális vizuális gyártási pipeline

**Cél:** a jóváhagyott látványt szerkeszthető mesterekből, determinisztikusan
és több platformon reprodukálható módon előállítani.

**Tartalom:**

- Figma UI-master a panelekhez, oldalsávhoz, chathez és komponensállapotokhoz;
- Blender scene-master a kamerához, fényekhez, objektumpozíciókhoz,
  horgonypontokhoz és animációkhoz;
- verziózott glTF/GLB export stabil szemantikai objektumazonosítókkal;
- közös Scene Model és Theme Package szerződés;
- Storybook komponens- és állapotkatalógus;
- Playwright vizuális regressziótesztek támogatott platformprofilokra;
- asseteredet, licenc, teljesítménykeret és akadálymentes alternatíva.

**Kész, ha:**

- újraindításkor a kamera, objektumok és címkék alaphelyzete változatlan;
- egy jóváhagyott jelenet egyetlen masterből reprodukálható;
- a Föld téma képi baseline-ja emberi jóváhagyás nélkül nem változhat;
- a platformbackend nem alakíthatja át a témát vagy a Scene Model jelentését.

**Függőség:** D.1–D.2.

---

## DASHBOARD D.3 — Preview Simulator és vizuális állapotmotor

**Cél:** a teljes felület valódi Core nélkül is következetesen demonstrálható legyen.

**Tartalom:**

- platformfüggetlen View Model;
- esemény- és parancsszimulátor;
- készenlét, működés, beszéd, szünet, alvó, korlátozott és hibaállapot;
- szimulált Agent-, provider-, monitor- és jóváhagyási események;
- időzíthető demóforgatókönyvek;
- minden szimulált adat egyértelmű jelölése.

**Kész, ha:**

- az összes fő rendszerállapot külső szolgáltatás nélkül előidézhető;
- a UI nem függ operációsrendszer-specifikus kódtól;
- a szimulátor később adaptercserével kiváltható.

**Függőség:** D.1–D.2A.

---

## DASHBOARD D.4 — Ikon, szójel és Föld-widget átvezetés

**Cél:** elkészíteni az ALL-is-One felismerhető nyitási és összecsukási élményét.

**Tartalom:**

- ikon kattintási fényreakciója;
- `ALL is One` szójel kibomlása;
- a zöld `O` vizuális kapuvá alakulása;
- Föld és aranygyűrű kiemelkedése;
- a végleges Dashboard-Föld újrahasznosítása a widgetben, külön Preview-gömb nélkül;
- `96`, `128` és `160 px` kompakt részletességi szintek;
- widgetté és Dashboarddá tágulás;
- visszazárási animáció;
- rámutatásos és billentyűzetes gyorsmenü;
- Dashboard, tálcára/menüsávba és Energia műveletek;
- csökkentett mozgású átvezetés.

**Kész, ha:**

- az átvezetés mindkét irányban megszakítás nélkül működik;
- a widget minden szimulált állapotot megjelenít;
- kis méretben is felismerhetően ugyanazt a végleges Föld–gyűrű grafikát használja;
- a teljes gyűrű egyik támogatott widgetméretben sem vágódik le;
- a gyorsmenü egér nélkül is használható.

**Függőség:** D.2–D.3.

---

## DASHBOARD D.5 — Moduláris Dashboard-munkatér

**Cél:** létrehozni a személyre szabható panel- és widgetrendszert.

**Tartalom:**

- panelek hozzáadása és eltávolítása;
- mozgatás és átméretezés;
- kompakt, normál és részletes méret;
- rácshoz vagy szabad elrendezéshez illesztés;
- több kijelző és képernyőszél koncepciója;
- elrendezési profilok mentése;
- alaphelyzet visszaállítása;
- ütközés- és túlcsordulás-kezelés.

**Kész, ha:**

- a felhasználó kódmódosítás nélkül átrendezheti a Dashboardot;
- az elrendezés újraindítás után visszaáll;
- hibás vagy régi elrendezési adat biztonságosan javítható.

**Függőség:** D.2–D.3.

---

## DASHBOARD D.6 — Beállítások és személyre szabás

**Cél:** kényelmes, kereshető beállítási központ.

**Tartalom:**

- Megjelenés;
- Dashboard és widgetek;
- Hang és beszéd;
- AI-providerek;
- Agentek és képességek;
- Programok és integrációk;
- Biztonság és adatvédelem;
- Értesítések;
- Rendszer és diagnosztika;
- előnézet, visszavonás és alapérték-visszaállítás;
- beállításimport és -export platformfüggetlen formátumban.

**Kész, ha:**

- minden vizuális opció azonnal előnézhető;
- a kockázatos opciók következménye látható;
- a tulajdonosi beállítások egyértelműen elkülönülnek.

**Függőség:** D.2 és D.5.

---

## DASHBOARD D.7 — Tulajdonosi onboarding és munkamenetfelület

**Cél:** megtervezni és szimulálni a helyi tulajdonosi kapcsolat felhasználói útját.

**Tartalom:**

- első indítási ismertető;
- aktuális OS-principal közérthető megjelenítése;
- explicit tulajdonosi kötés jóváhagyása;
- aktív, korlátozott, zárolt és ismeretlen munkamenet;
- LOW és későbbi erősebb assurance megjelenítése;
- szerepkörök;
- újrahitelesítési felület;
- nincs külön ALL-is-One-jelszó vagy biometrikusadat-tárolás.

**Kész, ha:**

- a felhasználó mindig érti, ki és milyen jogosultsággal használja a rendszert;
- a prototípus nem állít valódi hitelesítést;
- a képernyők megfelelnek a Security 4.7–4.8 határainak.

**Függőség:** D.1–D.3 és D.6.

**Megjegyzés:** M1 és M2 lezárásával elkészül a teljes, személyre szabható Experience Preview alap.

---

## DASHBOARD D.8 — Chat és interakciós felület

**Cél:** egységes írott kommunikációs élmény a Core Interaction Contract számára.

**Tartalom:**

- üzenetek, válaszok és átmeneti munkamenet;
- kérdés, tisztázás, választási lehetőség és eredmény külön állapota;
- aktív provider és modell látható jelzése;
- helyi vagy távoli adatküldés jelzése;
- függőben lévő műveleti javaslat;
- hivatkozás kapcsolódó Agentre, feladatra vagy aktivitásra;
- Human és Diagnostic nézet;
- szimulált streaming megjelenítés, valódi providerhívás nélkül.

**Kész, ha:**

- a teljes kommunikációs állapotgép tesztelhető;
- az AI-generált tartalom forrása mindig látható;
- a chat nem indít közvetlen végrehajtást.

**Függőség:** D.3 és D.5.

---

## DASHBOARD D.9 — Rendszerállapot- és monitorközpont

**Cél:** megjeleníteni a gép és az ALL-is-One hitelesíthető műszaki állapotát.

**Tartalom:**

- CPU, memória, swap, tárhely, hálózat;
- akkumulátor és hőmérséklet, ahol elérhető;
- folyamatok, szolgáltatások és eszközök;
- ALL-is-One Runtime, Storage, Security és Integrity;
- forrás és utolsó frissítés;
- ismert, hiányzó és permission-restricted értékek;
- kompakt monitorwidgetek;
- szimulált idősorok és riasztások.

**Kész, ha:**

- hiányzó adat nem jelenik meg nullaként vagy egészségesként;
- minden értékhez forrás és időpont tartozik;
- a monitorpanelek önálló widgetként használhatók.

**Függőség:** D.3 és D.5.

---

## DASHBOARD D.10 — Képesség-, program-, provider- és Agent-központ

**Cél:** áttekinthetővé tenni, mire képes a rendszer és mi dolgozik éppen.

**Tartalom:**

- Capability Tree és érettségi állapot;
- központi Föld köré rendezett, opcionális orbitális képesség- és Agent-térkép;
- Self Model, Focus és Workbench megjelenítési mód;
- Skills és Integrations külön nézete;
- észlelt kontra kezelhető alkalmazások;
- provider- és modellkatalógus;
- Agent-kártyák, Agent-fa és feladatállapot;
- függőségek és kapcsolati lánc;
- aktivitási idővonal;
- jóváhagyási központ;
- Leállítás, Szünet, Alvó és Újraindítás előnézete.

**Kész, ha:**

- egyetlen felismert program sem tűnik automatikusan vezérelhetőnek;
- az Agentek szerepe, providerhasználata és jogosultsági határa látható;
- a felhasználó érti, miért vár egy művelet jóváhagyásra.

**Függőség:** D.3, D.5, D.7–D.9.

---

## DASHBOARD D.11 — Core Gateway integráció

**Cél:** a Preview Simulator mellett létrehozni a valódi Core-kapcsolatot.

**Tartalom:**

- Dashboard Gateway és Core Interaction Adapter;
- Core-státusz, Self Model és Capability Registry;
- provider- és modellválaszték a Core-ból;
- Interaction Request és Response;
- műveleti javaslat és ApprovedAction-folyamat;
- hiteles eredményvisszacsatolás;
- kapcsolatvesztés és verzióeltérés;
- szimulált és élő mód egyértelmű elválasztása.

**Kész, ha:**

- a UI egyetlen közvetlen Platform-, Security-, Provider- vagy Skill-API-t sem hív;
- minden valós művelet a Core publikus kapuján halad;
- offline vagy hibás Core esetén a felület nem mutat hamis egészséges állapotot;
- a Preview Simulator továbbra is külön használható.

**Függőség:** D.1–D.10 és a stabil Core Interaction Contract.

---

## DASHBOARD D.12 — Hang és audio-reaktív vizualizáció

**Cél:** a beszédet ugyanazon Interaction-szerződés be- és kimeneti adapterévé tenni.

**Tartalom:**

- platformfüggetlen `AudioEnergySource`;
- szimulált amplitúdóforrás;
- tényleges hangenergia normalizálása;
- aranygyűrű amplitúdó-, vastagság- és fényvezérlése;
- beszédkezdés, szünet és beszédvég simítása;
- mikrofon-, kimenet- és hangválasztó;
- adatvédelmi és engedélyállapot;
- hang nélküli és csökkentett mozgású alternatíva.

**Kész, ha:**

- az animáció tényleges hangenergiára reagál, nem előre felvett mozgást játszik;
- a hangadat nem válik közvetlen döntési vagy végrehajtási úttá;
- a platformhang-forrás adapterrel cserélhető.

**Függőség:** D.4, D.6, D.8 és D.11.

**Vizuális Preview-kiegészítés:** a Core Gateway bekötése előtt elkészíthető a
platformfüggetlen Planetary Theme Engine, a professzionális Föld téma és a
szimulált audio-reaktív mozgás. A részletes koncepció:
`PLANETARY_THEME_ENGINE.md`.

---

## DASHBOARD D.13 — Natív platformhéjak, renderbackendek és leválasztható widgetek

**Cél:** a közös Dashboard-magot natív asztali élménybe csomagolni.

**Tartalom:**

- közös platformfüggetlen UI-mag;
- ugyanazon Scene Model és témacsomag elsődleges közös renderelése;
- macOS menüsáv, lebegő widget és ablakéletciklus;
- Windows tálca és lebegő widget adapter;
- Linux tray/desktop adapter későbbi támogatási határral;
- platformfüggő renderbackend csak a közös renderer bizonyított minőségi vagy
  teljesítménykorlátja esetén;
- több kijelző és virtuális asztal;
- indítás, bezárás, minimalizálás és visszaállítás;
- platformonkénti hitelesítés- és engedélykérés;
- pozíció és elrendezés helyreállítása.

**Kész, ha:**

- a közös UI-kód nem tartalmaz közvetlen OS-parancsot;
- platformonként csak a natív héj és adapter különbözik;
- alternatív renderer esetén is azonos a kompozíció, Scene Model, téma,
  funkció és vizuális megfelelőségi teszt;
- a widget és a teljes Dashboard ugyanazt a Core-állapotot mutatja.

**Függőség:** D.4–D.6, D.11–D.12.

**Megjegyzés:** az első kiadási cél továbbra is macOS-first. Windows és Linux a szerződés hordozhatóságát igazolja, de nem blokkolja a macOS Preview-t.

---

## DASHBOARD D.14 — Akadálymentesség, teljesítmény és helyi Preview Release

**Cél:** kiadható minőségű helyi Dashboard Preview.

**Tartalom:**

- teljes billentyűzetes használat;
- képernyőolvasó és fókuszsorrend;
- kontraszt és színtévesztés;
- csökkentett mozgás;
- animációs és renderelési teljesítmény;
- hosszú futás, több kijelző és alvás/ébredés;
- hibák és kapcsolatvesztés;
- vizuális regressziótesztek;
- felhasználói tesztforgatókönyvek;
- telepíthető helyi Preview-csomag és dokumentáció.

**Kész, ha:**

- a fő munkafolyamatok egér nélkül is végrehajthatók;
- az animációk nem terhelik indokolatlanul a gépet;
- a Preview és az élő Core-mód félreérthetetlenül elkülönül;
- elkészül a helyi Dashboard Experience Preview kiadás.

**Függőség:** D.1–D.13.

---

## DASHBOARD D.15 — Hitelesített távoli Dashboard-élmény

**Cél:** ugyanazt a Core-központú felhasználói élményt biztonságosan elérhetővé tenni hitelesített távoli eszközökön.

**Tartalom:**

- reszponzív webes és eszközös Dashboard-kliens;
- VPN-en és későbbi hitelesített távoli csatornán történő kapcsolat;
- eszközregisztráció és eszközbizalmi állapot;
- végpontok közötti titkosított kommunikáció;
- távoli felhasználó- és munkamenet-hitelesítés;
- távoli munkamenet lejárata, zárolása és visszavonása;
- képesség-, adat- és műveletszintű távoli Policy;
- érzékeny információk távoli megjelenítési korlátai;
- távoli jóváhagyás biztosítéki szintje;
- kapcsolatvesztés és újracsatlakozás;
- auditálható kérés–döntés–jóváhagyás–eredmény lánc;
- elveszett vagy kompromittált eszköz azonnali visszavonása;
- a helyi Dashboarddal szinkronizált, de nem önálló döntési felület.

**Kész, ha:**

- a távoli kliens kizárólag a hitelesített Remote Gatewayen és a Core-on keresztül működik;
- nincs közvetlen távoli Platform-, Integration-, Skill- vagy providerhozzáférés;
- az eszköz, a felhasználó, a munkamenet és a kockázati szint minden műveletnél ellenőrizhető;
- kapcsolatvesztéskor nem marad bizonytalan állapotú végrehajtás;
- a tulajdonos egy helyi, megbízható felületről visszavonhatja a távoli eszközt és munkamenetet;
- a távoli felület egyértelműen jelzi, hogy melyik ALL-is-One példányt és eszközt kezeli.

**Függőség:**

- D.1–D.14;
- `COMMUNICATION 14.x`;
- megfelelő `SECURITY`, `POLICY 10.x` és `TRUST 15.x` alapok;
- hitelesített Remote Access és eszközéletciklus;
- Core által meghatározott távoli jóváhagyási szerződés.

**Korlát:** a jelenlegi loopbackes Local Web UI nem tekinthető ennek megvalósításának.

## 6. Ajánlott első fejlesztési csomag

Az első tényleges megvalósítási szakasz:

```text
D.1 Product Contract
  ↓
D.2 Design System
  ↓
D.3 Preview Simulator
  ↓
D.4 Ikon–widget–Dashboard átvezetés
```

Ez a négy sprint már önállóan bemutatható eredményt ad:

- egységes vizuális nyelv;
- platformfüggetlen állapotmodell;
- működő animációk;
- interaktív Föld-widget;
- Core nélküli, biztonságos demonstráció.

## 7. Kiadási kapuk

### Visual Foundation Gate

- D.1–D.4 lezárva;
- design tokenek és állapotgép stabil;
- ikon–widget–Dashboard átvezetés használható.

### Experience Preview Gate

- D.1–D.10 lezárva;
- teljes Dashboard szimulált adatokkal;
- személyre szabás, chat, monitorok és központok működnek;
- nincs valós rendszer-végrehajtás.

### Core-connected Preview Gate

- D.11 lezárva;
- csak a Core gatewayen át érhető el valós adat és művelet;
- a hiteles és szimulált állapot nem keverhető össze.

### Personal macOS Dashboard Gate

- D.12–D.14 lezárva;
- hangreaktív vizualizáció;
- macOS natív menüsáv és widget;
- akadálymentes, stabil helyi Preview Release.

### Authenticated Remote Dashboard Gate

- D.15 lezárva;
- hitelesített és visszavonható távoli eszköz;
- titkosított Remote Gateway;
- webes, eszközös és VPN-es hozzáférés;
- Core-központú távoli Policy és jóváhagyás;
- teljes kérés- és eredményaudit.

## 8. Tudatos kizárások az első Experience Preview-ból

- közvetlen operációsrendszer-parancsok;
- automatikus tulajdonosi vagy rendszergazdai jogosultság;
- valódi távoli hozzáférés;
- automatikus telemetria vagy analitika;
- önálló AI-döntés;
- automatikus Agent-végrehajtás;
- tartós személyes memória;
- nem jóváhagyott alkalmazásvezérlés;
- teljes Mac leállítása, altatása vagy újraindítása;
- Windows- és Linux-kiadási kötelezettség.

Ezek megjelenhetnek szimulált, egyértelműen jelölt felületi állapotként, de nem válhatnak rejtett vagy részlegesen működő képességgé. A valódi távoli hozzáférés a D.15 külön, biztonsági függőségekkel védett sprintje.
