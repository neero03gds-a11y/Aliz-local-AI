# Quiet Intelligence — ismert eltérések és nyitott kapuk

## Személyes review előtt nyitott

1. A személyesen elfogadott v22 Full HD fényforma érintetlen kanonikus alap
   maradt. A Mac-prototípus most közvetlenül ezt használja, külön
   állapotreaktív Canvas-részecskeréteggel. A reaktív réteg és a teljes
   kompozíció még `pending_personal_review`; a v26 technikai prototípushoz és a
   Blender masterekhez ez a kör nem nyúlt.
2. A runtime screenshotok automatizált baseline-ok, nem Gábor személyes
   vizuális elfogadása.
3. A 130%, 150% és 200% szövegnagyítás böngészős runtime tesztje elkészült
   1440×900 és 720×560 desktop kompozíción. A korábbi 150/200%-os baseline
   vizuális hibája javítva: az aktív munkatér fedett, a versengő háttérrétegek
   rejtettek, minimum méreten egyoszlopos belső görgetés működik. Képernyőolvasó és valódi operációsrendszer-
   szintű billentyűzetes/ablakkezelési teszt még nincs személyesen elvégezve.
4. A macOS, Windows és Linux vizuális világ közös, de platformonkénti host- és
   többmonitoros futtatás nem történt; platformadapter nem része a csomagnak.
5. A Projects teljes PREVIEW vertikum. A többi kilenc tartomány önálló Quiet
   Reveal belépést és saját munkatérnyitást kapott, de tartalmuk még nem teljes
   vertikum.
6. A magyar–angol copy-audit lefedi a fő jelenetet, navigációt, kommunikációt,
   Projects állapotokat és műveleteket, dátumot és a hat kontextusréteget.
   A PREVIEW tulajdonnevek és terméknevek nyelvfüggetlenek maradnak.
7. A tíz fő funkcióbelépés szemantikája és fókuszstílusa runtime mérhető volt,
   de a beépített böngészős környezet natív Tab-eseményt nem adott át. A teljes
   fizikai billentyűzetes végigjárás személyes desktop hostteszt kapuja.
8. A témamappában a munkakezdéskor már hiányzó kísérleti
   `quiet-intelligence-ai-providers-v1.png` és
   `quiet-intelligence-memory-knowledge-storage-v1.png` fájlokhoz ez a
   munkacsomag nem nyúlt; az aktív referenciák v4, illetve v2.
9. Az öt jobb oldali Quiet Reveal elem teljes interaktív gombja már nem
   tükröződik. A jel külön Canvas-rétegen kap irányt, a magyar és angol szöveg
   normál koordinátarendszerben, befelé nyílva és viewport-korláttal jelenik
   meg. A statikus szerződés megfelelt; a 720×560, nagyított és többmonitoros
   vizuális host-ellenőrzés személyes runtime kapu marad.
10. A Widget PREVIEW-funkcióparitása elkészült a
    `QUIET_WIDGET_SPEC.md` szerint. A Core/Gateway tényleges üzenetküldése és
    eredménye szándékosan nincs bekötve; ez csak a későbbi adapter szerződéses
    helye, ezért integráltság nem állítható.
11. Gábor 2026-08-14-i Safari `file://` képe igazolta, hogy a v13 futás
    közbeni Canvas-pixelolvasása miatt az oldalsó fényrések hiányoztak, és a
    külön CSS-glint hibás állapotjelként jelent meg. A v14 a v22/v26 előre
    kinyert mezőit közvetlen JavaScript-adatként tölti, a külön glintet
    eltávolítja, és az identitás egészének energiájával jelez állapotot. Az
    automatizált in-app Browser a helyi fájl URL-jét biztonsági szabályból nem
    nyitotta meg; a v14 frissített Safari-képe és személyes vizuális döntése
    ezért továbbra is nyitott.
12. Gábor v14 Safari-képe igazolta, hogy a fényrések már megjelentek, de csak
    pontfelhőként, ezért rombuszos/pixelesek és nem az identitás anyagtechnikáját
    követték. A v15 folytonos concept-textúrát, széles udvart, éles magot és
    külön mikrostruktúrát használ; ennek személyes Safari-review-ja nyitott.
13. A v26 markerkompozíció 1920×1080 célméretű, de az egyedi concept-források
    nem önálló Full HD assetek: az oldalmező 29×214, az alsó mezők
    70×30/74×30/72×30 pixeles ROI-k. A v16 ezeket rétegesen és a kijelző DPR-jén
    rendereli, de új képi részletet nem talál ki. Valódi nagyfelbontású
    menümaster külön Windows Blender-kapu; ez a Mac-kör nem módosít Blendert.
14. A v15 vízszintes célmező rögzített százalékos koordinátát használt, ezért
    nem igazodott pontosan a különböző hosszúságú HU/EN feliratokhoz. A v16
    képkockánként a tényleges feliratdoboz aljához és szélességéhez számolja a
    fényrést, lassabb, nyugodt átfolyással. Személyes animációs review nyitott.
15. A v17 Widget-embléma még a v26 `top_widget` képrészletét használta, amely
    szöveget is tartalmazott. V18-ban mindhárom kompakt Widget-megjelenés a
    szöveg nélküli, elfogadott v22 identitásból származik; a felirat külön élő
    HTML. A tíz HU és tíz EN menücím egyedi fényhossza 1280×720 és 720×560
    runtime mérésben teljes lefedést adott. A személyes képi és mozgásreview
    ettől még nyitott.
16. A v18 precíziós audit valódi Widget-húzáskor alaphelyzetre ugrást és
    elmaradó pozíciómentést talált. A v18p3 a húzás kezdő koordinátáját előbb
    rögzíti, ablak-szintű pointereseményt használ, és újratöltés után megőrzi a
    `free` pozíciót. Mért út: `826,144 → 766,188`; újratöltés után változatlan.
17. A Projects alsó `Platform Adapter` elemét a magasabb rétegű kommunikációs
    felület fogta el. A v18p3 nyitott munkatérnél a kommunikációt a munkatér
    mögé rendezi; az elem ezután kattintható, `41%` állapotot mutat. Ez a
    javítás nem rejti el a kommunikációt, csak megszünteti az interakciós
    ütközést.
18. A korábbi angol nézetben több hozzáférhető név, műveleti üzenet és
    ablakkezelési címke magyar maradt. V18p3-ban a teljes szemantikus másolat
    nyelvet vált, beleértve a régiókat, keresőt, intenteket, kommunikációt és
    6/6 kontextust. A korábban létrejött beszélgetési előzmény saját eredeti
    nyelvét szándékosan megőrzi.
19. A koncepcióhű statikus felületek személyes döntése megelőzi az animációt.
    A v18p3 alapértelmezett `data-motion-gate="static"` állapota ezért minden
    nem jóváhagyott mozgást leállít. Ez nem motion-elfogadás; a későbbi
    reakció és hangkapcsolat külön személyes kapu.
20. A v18p3 1280×720 HU/EN runtime és képi auditja megfelelt. A meglévő
    720×560 és 130/150/200% baseline-ok v18 történeti bizonyítékok; a v18p3
    fizikai minimum-host, natív Tab-sorrend, platformonkénti és többmonitoros
    újrafuttatása nyitott.
21. A v18p3 Widget-dokumentáció helyesen nevezte meg a v22 forrásfájlt, de a
    teljes Widget tényleges képi megjelenését egy örökölt `.widget-mark span`
    szabály generikus, háromágú CSS-formára vágta. A v18p4 ezt az aktív
    felülírást célzottan semlegesíti: a fejlécjel, a teljes Widget-jel és a
    visszahozó jel számított háttere közvetlenül a változatlan
    `quiet_fhd_live_v22.png`, `clip-path: none` mellett. A javítást Gábor
    2026-08-14-én személyesen elfogadta. A korábbi generikus jel elutasított
    marad; az elfogadás nem terjed ki a teljes témára.
22. A „Teljes elrejtés” állapotban a `.quiet-world.widget-mode .quiet-widget`
    szabály korábban felülírta a natív `[hidden]` viselkedést, ezért a teljes
    Widget a visszahozó vezérlő mellett is látható maradhatott. A v18p4
    célzott `[hidden]` szabállyal javítja ezt; a mért eredmény teljes Widget
    `display:none`, visszahozó vezérlő `display:grid`. Gábor ezt a javított
    részállapotot 2026-08-14-én személyesen elfogadta.
23. A v18p5 aktív oldal- és alsó menüfényei már nem a v26 kis ROI-jait
    nagyítják. Mind a tíz jel a személyesen elfogadott v22 részecskemezőből
    képzett, irányított elefántcsont–arany–cián fényrést használ, miközben a
    teljes HU/EN cím tényleges doboza határozza meg a hosszt. Ez technikai
    runtime-megfelelés, nem személyes menüfény-elfogadás és nem önálló Full HD
    menüasset.
24. A 720×560 @ 200% v18p5 első képi ellenőrzése még háttérszöveg-, chat- és
    kettős címkeátfedést mutatott, ezért elutasítottuk. A javított minimum-
    desktop nézet egyetlen aktív olvasási síkot tart meg; a háttér-fókusz és a
    kommunikáció nem látszik az aktív menücím alatt. A korábban elrejtett
    kontraszt-, mozgás- és nyelvváltó sáv ismét elérhető. A natív fizikai Tab-
    sorrend és a többplatformos hostkép továbbra is nyitott személyes kapu.
25. Gábor személyes v18p5 review-ja a felületi fénytörést pixelesnek találta.
    A v18p6 eltávolítja az alacsony felbontású köztes textúra kemény
    téglalapjait: 2048 mintás simított v22 irányprofilt, folytonos kerekített
    vonalrétegeket és legalább 2× célrasztert használ. Ez technikailag és képen
    ellenőrzött javítás, de még nem személyesen elfogadott.
26. A v18p5 felülettípushoz kötött rétegsorrendben a magasabb alaprétegű első
    ablak eltakarhatta a később használt felületet. A v18p6 a munkatér,
    kontextus, kereső és Widget között az utolsó pointeres vagy billentyűzetes
    aktiválást hozza előre, bezáráskor pedig a következő látható réteget
    aktiválja. A natív platformhost, többmonitoros viselkedés és személyes
    vizuális ellenőrzés továbbra is nyitott.
27. A v18p7 egyetlen aktív olvasási síkja elutasított interakciós irány:
    eltüntette a nyitott háttérablakokat és a fő Quiet világ rétegeit.
    A v18p8 a tartós fő világ fölé valódi, fedett és legutóbbi aktiválás
    szerinti ablakrétegeket tesz. Ez a v18p8-rész még nem személyesen
    elfogadott.
28. A kereső 720×560 méreten korábban a viewport alá nyúlt. A v18p7 `76vh`
    belső görgetésű keresőt és felső, lokalizált `×` bezárást használ. HU 100%
    és HU/EN 200% alatt az utolsó találat elérhető és a dokumentum nem lóg ki.
    A natív platformhost és személyes képi döntés továbbra is nyitott.

## Tiltott állítások a review előtt

- `personally_accepted`;
- `visual_world_implemented`;
- Core-integrált;
- Alpha-integrált;
- Presentationbe átvett;
- platformon natívan igazolt.

Aktuális állapot: `visual_world_prototype_pending_personal_review`.
