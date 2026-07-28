# ALL-is-One Earth Theme Design System

## Cél

A teljes Dashboard, a widgetek, a rendszerkép és az `ALL is One` wordmark
egyetlen professzionális vizuális rendszerből épüljön fel. A szín-, fény- és
anyagnyelv forrása a központi Föld–aranygyűrű mestervizuál.

Ez nem egyszerű palettacsere. A központi grafika határozza meg:

- a vizuális hierarchiát;
- a felületek mélységét és áttetszőségét;
- a keretek és fények intenzitását;
- az állapotok szemantikus színeit;
- a navigáció, panelek, gombok és címkék karakterét;
- az ALL-is-One márkajel megjelenését.

## Márkanév és wordmark

- A termék technikai és szöveges neve: `ALL-is-One`.
- Az elsődleges vizuális wordmark: `ALL is One`.
- A három szó színe a kialakított identitást követi:
  - `ALL`: cián–elektromos kék;
  - `is`: sárga–pezsgőarany;
  - `One`: élő, tiszta zöld.

### Wordmark anyagkezelése

- finom belső fényátmenet, nem lapos kitöltés;
- vékony, világos perem a Föld atmoszférájának mintájára;
- visszafogott, színezett aura;
- sötét háttéren nagy kontraszt;
- nincs túlzott króm-, 3D- vagy játéklogóhatás;
- a három szó közös tipográfiát és optikai magasságot használ;
- a ragyogás nem ronthatja a betűk élességét.

A wordmark kis méretben egyszerűsödik: a belső textúra eltűnhet, de a
cián–arany–zöld jelentés és az olvashatóság megmarad. A technikai feliratokban,
naplókban és elérési utakban nem használunk színes wordmarkot.

## Föld-alappaletta

| Token | Szerep | Irányadó szín |
| --- | --- | --- |
| `space-950` | legmélyebb háttér | `#02080D` |
| `space-900` | alkalmazáshéj | `#03121B` |
| `ocean-850` | panelek mély tónusa | `#062333` |
| `cyan-500` | rendszerkapcsolat | `#20D7FF` |
| `cyan-300` | atmoszféra és aktív perem | `#82ECFF` |
| `earth-green-500` | megbízható, egészséges | `#34E66F` |
| `earth-green-300` | kiemelt zöld fény | `#82F59E` |
| `orbit-gold-500` | fókusz és döntés | `#FFB52D` |
| `orbit-gold-300` | ragyogó arany perem | `#FFE08A` |
| `moon-500` | memória és tudás | `#8E9AA3` |
| `moon-300` | ezüst holdfény | `#C8D0D5` |
| `text-100` | elsődleges szöveg | `#E5F7FF` |
| `text-400` | másodlagos szöveg | `#88A8B7` |
| `danger-500` | igazolt hiba | `#FF5364` |

A hexértékek implementációs kiindulópontok. A végleges megjelenésnél a
kontrasztot a valós kijelzőn és a központi grafikával együtt kell ellenőrizni.

## Színszerepek

- **Cián:** szerkezet, navigáció, adatkapcsolat, aktív technikai elem.
- **Arany:** aktuális fókusz, intelligencia, döntés, jóváhagyás és fontos figyelem.
- **Zöld:** bizalom, hitelesítés, sikeres és egészséges működés.
- **Holdszürke:** memória, tudás, archívum, háttértár és semleges megőrzés.
- **Fehér/kékesfehér:** tartalom és olvashatóság.
- **Vörös:** kizárólag valódi hiba, veszély vagy megszakadt kritikus út.

Az arany nem lehet minden kijelölt elem általános színe. Az alapnavigáció
cián; az arany a jelentős fókuszt és a Core figyelmét tartja fenn.

## Felületi anyagok

### Alkalmazáshéj

- mély űrkék–fekete háttér;
- finom, nagy léptékű cián és zöld fényköd;
- minimális csillag- vagy hálótextúra;
- a háttér soha nem versenyezhet a Földdel.

### Panelek

- kékes-fekete, áttetsző üvegfelület;
- enyhe belső kék mélység;
- egyetlen vékony cián-szürke kontúr;
- aktív panelnél kontrollált arany vagy cián perem;
- nincs minden panel körül azonos erős neonfény.

### Kártyák és widgetek

- kompaktabb üvegmélység;
- egyértelmű cím, állapot, adatforrás és időpont;
- a színjelzés mellett ikon és szöveg;
- leválasztva is ugyanazt a témaszerződést használják.

## Komponensszabályok

### Navigáció

- alapikon és aktív útvonal: cián;
- kiválasztott, Core-fókuszú elem: finom arany kiemelés;
- egészséges vagy hitelesített jelzés: zöld;
- háttér: sötét üveg, visszafogott kontúrral.

### Gombok

- elsődleges művelet: arany fókusz, világos szöveg;
- rendszer- vagy navigációs művelet: cián;
- biztonságosan jóváhagyott művelet: zöld;
- veszélyes művelet: vörös, megerősítéssel;
- semleges művelet: holdszürke/kékesszürke.

### Beviteli mezők és chat

- mély óceánkék felület;
- cián fókuszkeret;
- arany csak kiemelt javaslatnál vagy Core-figyelemnél;
- provider, Agent és eredetjelzés mindig olvasható;
- a felhasználó és a rendszer üzenete eltérő mélységet, nem harsány színt kap.

### Monitorok

- cián grafikonvonal az alapadatokhoz;
- zöld az egészséges tartományhoz;
- arany figyelmeztetéshez vagy küszöbközeli értékhez;
- vörös csak igazolt kritikus állapothoz;
- a háttértár és memória nézeteiben holdszürke másodlagos tónus használható.

## Fényhierarchia

1. A Föld és intelligenciagyűrű a legfényesebb vizuális elem.
2. Az aktív Core-fókusz vagy jóváhagyás a második szint.
3. A kiválasztott panel és adatút a harmadik szint.
4. A normál panelek, címkék és pályák visszafogottak.
5. A dekoratív háttér mindig a legalacsonyabb fényerejű.

Egyszerre legfeljebb egy domináns arany fókusz és egy domináns cián adatút
lehet jelen. Ez akadályozza meg a „minden neon, ezért semmi sem fontos”
hatást.

## Hold és műholdak beillesztése

- A Hold grafitszürke és ezüst, finom cián peremmel.
- Arany tudáscsomópontjai ritkábbak a Föld hálózatánál.
- A műholdak sötét technológiai testet és cián kontúrt kapnak.
- Aktív műholdon arany részlet vagy zöld állapotpont jelenhet meg.
- A címkék ugyanazt a tipográfiát és állapotrendszert használják, mint a panelek.

## Tipográfia

- rendszerközeli, modern groteszk betűcsalád;
- normál szövegnél nagy olvashatóság és visszafogott betűköz;
- címeknél tiszta hierarchia, nem dekoratív sci-fi betű;
- technikai címkénél mérsékelt nagybetű és betűköz;
- a wordmark egyedi fénykezelést kaphat, de nem térhet el idegen betűcsaládba.

## Hozzáférhetőség

- minden szöveg és kezelőelem legalább WCAG AA kontrasztot céloz;
- a szín mellett forma, ikon és szöveg is közölje az állapotot;
- legyen nagy kontrasztú és színtévesztés-biztos Föld változat;
- csökkentett ragyogás és csökkentett mozgás külön beállítható;
- kis wordmarknál és címkénél a ragyogás automatikusan csökken.

## Professzionális megvalósítási sorrend

1. szemantikus szín- és felülettokenek rögzítése;
2. alkalmazáshéj, navigáció és wordmark;
3. panelek, kártyák, gombok és mezők;
4. chat, monitorok és állapotjelzések;
5. Hold, műholdak és orbitális rendszerkép;
6. widget- és kompakt változatok;
7. kontraszt-, fényerő- és több kijelzős vizuális ellenőrzés.

