# Dashboard-Codi — jelenlegi állapot és következő lépések

**Frissítve:** 2026-08-01
**Kanonikus munkaterület:** `/Users/szabogabor/ALL-is-One_Project/Visual/Dashboard-Shell/Prototype`

## Munkahatár

- A Dashboard fejlesztési forrása kizárólag a fenti Prototype mappa.
- A `Presentation` mappa közvetlenül nem módosítható.
- A Blender-, Core-, Policy-, provider- és platformlogika nem része ennek a munkának.
- Minden adat és interakció PREVIEW, valódi rendszerhatás nélkül.
- A Mac-Codi a számára szükséges átadási anyagot már átvette.

## Elkészült állapot

### Dashboard Shell

- statikus Dashboard-nézet;
- üres orbitális Scene Slot;
- állandó fejléc és görgethető oldalsáv;
- felhasználói menü a személyes és rendszerbeállításokhoz;
- statikus/orbitális nézetváltó;
- parancspaletta;
- értesítési központ;
- jóváhagyási Review modal;
- kommunikációs dock és helyi PREVIEW-chat;
- desktop, laptop, tablet és mobil profilok.

### Window Manager

- ablaknyitás és egyedi felületenkénti példány;
- fókusz és z-index;
- mozgatás;
- nyolcirányú átméretezés;
- maximalizálás és visszaállítás;
- bal/jobb és negyedképernyős dokkolás;
- snap-előnézet;
- minimalizálás és Ablakpolc;
- Ablakpolc-helyi menü;
- elrendezés helyi mentése;
- hibás mentés fallback;
- elrendezés alaphelyzetbe állítása;
- mobilon teljes képernyős funkcióablak.

### Funkcióablakok

- Rendszeráttekintés;
- Biztonsági központ;
- Jóváhagyási központ;
- Beszélgetés;
- Feladatközpont;
- Memória, tudás és tárhely;
- AI-szolgáltatók;
- Képességek;
- Integrációk és programok;
- Platform és eszközök;
- Monitorok;
- Aktivitás;
- Tulajdonos és munkamenet;
- Beállítások.

Minden funkcióablak interaktív helyi PREVIEW-állapotot használ.

### Widget

- önálló Dashboard-modul;
- Föld–gyűrű WebGL-vizuál;
- mozgatható;
- képernyőszélre rejthető és visszahozható;
- dokkolható;
- bezárható;
- gyorsmenü;
- állapotjelzés;
- kompakt chat;
- írás, diktálás és beszélgetés PREVIEW-mód;
- Dashboard megnyitása;
- helyi pozíciómentés.

### Vizuális állapot

- sötét, áttetsző technológiai felület;
- cián Föld- és hálózati elemek;
- arany biztonsági gyűrű és jóváhagyási jelzések;
- zöld elérhetőségi és aktív állapotok;
- az `ALL-is-One` szójel egy sorban jelenik meg;
- szójel: kék `ALL`, arany `-is-`, zöld `One`, az eredeti ikon szerint;
- a statikus üdvözlőkártyán Föld–gyűrű modell látható;
- az orbitális nézetben nincs ideiglenes háttérkép és nincs tájolási menü.

### Ellenőrzött profilok

- desktop: `1440 × 960`;
- laptop: `1280 × 800` CSS-profil;
- tablet: `820 × 1180`;
- mobil: `390 × 844`;
- mobil Feladatközpont teljes képernyős állapota;
- ellenőrzött profilokon nincs vízszintes dokumentumtúlcsordulás.

### Ellenőrzési állapot

- ESLint: hibamentes;
- vinext produkciós build: sikeres;
- Node renderelési/szerződés tesztek: 2/2 sikeres;
- böngészőkonzol: az ellenőrzéskor nem volt hiba;
- WebGL Föld–gyűrű betöltése ellenőrizve;
- parancspaletta megnyitása ellenőrizve;
- mobil oldalsáv és mobil ablak ellenőrizve.

## Fontos dokumentumok

- `MAC_CODI_DASHBOARD_HANDOFF.md` — Mac-Codi átadási csomag;
- `ASSET_AND_LICENSE_MANIFEST.md` — asset-, hash- és licencállapot;
- `app/dashboard-contract.ts` — Dashboard Intent Contract;
- `tests/rendered-html.test.mjs` — jelenlegi automata ellenőrzések.

## Ismert hiányok

1. Az új funkcióablakok teljes `en-US` lokalizációja nincs kész.
2. A funkcióablakok több magyar szövege még közvetlenül a komponensben található.
3. A modalok kezdőfókuszt kapnak, de teljes fókuszcsapda és fókusz-visszaadás még szükséges.
4. A parancspaletta teljes nyílbillentyűs listanavigációja hátravan.
5. A Window Manager teljes automatizált interakcióteszt-mátrixa nincs kész.
6. A végleges screenshot-baseline-ok nincsenek repóba rögzítve.
7. Storybook nincs készre konfigurálva.
8. A Three.js-t tartalmazó klienscsomag 500 kB fölötti buildfigyelmeztetést ad.
9. Az orbitális Scene Slotba nincs Blender-export bekötve — ez szándékos munkahatár.
10. Több vizuális asset eredete vagy licence még igazolandó a manifest szerint.

## Tervezett következő lépések

### 1. Lokalizációs lezárás

- minden felhasználói szöveg kiemelése a funkcióablakokból;
- egységes üzenetkulcsok kialakítása;
- teljes `hu-HU` katalógus;
- teljes `en-US` fallback;
- nyitott ablakcímek frissítése nyelvváltáskor;
- hosszú angol feliratok desktop-, tablet- és mobiltesztje.

### 2. Akadálymentességi lezárás

- fókuszcsapda a jóváhagyási és reset modalban;
- fókusz visszaadása a modalt megnyitó vezérlőnek;
- parancspaletta nyílbillentyűs navigációja;
- Ablakpolc és ablakvezérlők billentyűzetes ellenőrzése;
- képernyőolvasó-nevek és állapotok teljes auditja;
- nagy kontraszt és csökkentett mozgás ellenőrzése.

### 3. Automata tesztmátrix

- ablaknyitás és egyedi példány;
- z-index és fókusz;
- mozgatás viewport-határon belül;
- minimum- és maximumméret;
- dokkolás és visszaállítás;
- minimalizálás és Ablakpolc;
- layoutmentés és hibás séma fallback;
- mobil teljes képernyős ablak;
- widget mozgatás, elrejtés és visszahozás;
- modal prioritás;
- locale-váltás;
- reduced motion.

### 4. Vizuális baseline-ok

- desktop statikus és orbitális nézet;
- laptop nézet;
- tablet nézet;
- mobil statikus nézet;
- mobil funkcióablak;
- widget és kompakt chat;
- értesítési központ;
- parancspaletta;
- jóváhagyási modal;
- csökkentett mozgás és nagy kontraszt.

### 5. Assetlezárás

- alkalmazásikon eredetének rögzítése;
- Föld-textúrák licence;
- kanonikus gyűrűtextúra kijelölése;
- Visual-Codi modell- és licencmanifestjének átvétele;
- nem használt starter assetek eltávolítási döntése;
- kiadási SBOM.

### 6. Felhasználói átvétel

- jóváhagyási képernyők bemutatása Gábornak;
- utolsó vizuális javítások;
- kifejezett felhasználói jóváhagyás;
- csak ezután: `DASHBOARD ÁTADÁSRA KÉSZ`.

## Nem következő feladat

Az alábbiak külön Mac-Codi/Alpha batchhez tartoznak, ezért Dashboard-Codi nem kezdi el:

- Core- és Engine-import;
- valódi Dashboard Gateway;
- providerhívások;
- chat-, diktálás- és hanghuzalozás;
- platformvezérlés;
- Policy- vagy jóváhagyási döntés;
- Presentation-szinkron;
- macOS alkalmazáscsomag.
