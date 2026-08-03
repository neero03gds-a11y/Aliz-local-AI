# macOS Full Use Readiness

## Cél

A Dashboard éles Core-bekötése előtt az ALL-is-One rendelkezzen egy
ellenőrizhető, natív és policy-vezérelt macOS-használati alappal. A "teljes
használat" nem korlátlan shell-hozzáférést jelent, hanem minden támogatott
művelethez explicit Capabilityt, Operation Contractot, Integrationt, kockázati
szintet, felhasználói visszajelzést és tesztbizonyítékot.

## Készültségi területek

| Terület | Elvárt lefedettség | Jelenlegi helyzet |
| --- | --- | --- |
| Alkalmazások | felismerés, megnyitás, aktiválás, bezárási javaslat | megnyitási alap részleges |
| Finder és fájlok | keresés, megmutatás, megnyitás, létrehozás, módosítás, mozgatás, Kukába helyezés és visszaállítás | read/open, új üres vagy szöveges fájl/mappa létrehozás, mozgatás/átnevezés, helyreállítható szövegmódosítás és biztonságos eltávolítás alap kész; általános dokumentum- és bináris szerkesztés hiányzik |
| Ablakkezelés | aktív ablak, előtérbe hozás, méret, pozíció, Space/fullscreen | tervezett |
| Vágólap | olvasás/írás külön Policy szerint | tervezett |
| Értesítések | helyi megjelenítés és korlátos olvasás | tervezett |
| Shortcuts | katalógus és jóváhagyott futtatás | alap elkészült |
| Hangkimenet | hanglista, előnézet, helyi felolvasás | alap elkészült |
| Hangbemenet | engedélykérés, egyszeri átirat, később munkamenet | alap részleges |
| Rendszerállapot | processz, hálózat, energia, tárhely, engedélyek | részleges monitorok |
| Naptár és natív appok | read/create/modify szerződésenként | tervezett |
| Automatizálás | többlépéses, megszakítható, auditált workflow | későbbi Tasks/Automation |

## Kötelező kapuk

Minden új macOS-művelethez szükséges:

1. Platform Discovery-bizonyíték.
2. Stabil, platformfüggetlen Capability-név.
3. Core-owned Operation Contract.
4. Natív macOS Integration.
5. Low/medium/high Policy-besorolás.
6. Az aktuális tulajdonosi és munkamenet-hitelesítés alkalmazása.
7. Látható végrehajtás vagy egyértelmű visszajelzés.
8. Egység-, integrációs és személyes elfogadási teszt.
9. Visszaállítási vagy biztonságos hibakezelési út.

## Fájleltávolítási alapszabály

A hétköznapi „törlés” kanonikus jelentése alapértelmezésben **Kukába
helyezés**. Ez visszaállítható művelet, és nem azonos a végleges törléssel.

- `macos.files.trash`: Core Contract, medium Policy és natív Finder Integration elkészült;
- `macos.files.restore_from_trash`: a helyreállítási pár szerződése és natív útja elkészült;
- `macos.trash.empty`: későbbi, külön high-risk művelet;
- `macos.files.delete_permanently`: későbbi, opcionális high-risk művelet.

A végleges törlés manuálisan választható beállítás lehet, de nem lehet a kiadási
alapérték. A felületnek „nem javasolt” figyelmeztetést kell mutatnia, és a
művelet külön megerősítést, valamint friss hitelesítést igényel. A beállítás
nem ad önmagában végrehajtási jogot. Tömeges eltávolítás később külön
összegzést és jóváhagyási szabályt kap.

A jelenlegi Foundation kizárólag pontos, abszolút útvonalra és egyszer
felhasználható ApprovedActionre működik. A visszaállítás forrása csak az
aktuális felhasználó Kukáján belül lehet, a cél nem létezhet, a célmappának
léteznie kell, és a művelet nem használható átnevezésre. A személyes
elfogadási teszt és a felhasználói kiválasztófelület még hátravan.

## Biztonságos létrehozási alap

A `macos.files.create_file` kizárólag új, üres fájlt, a
`macos.files.create_folder` kizárólag új mappát készíthet. Mindkettő medium
Policy alá tartozik, egyszer használható ApprovedActiont igényel, és csak az
aktuális felhasználó saját könyvtárfáján belül működhet. Meglévő cél
felülírása, hiányzó szülőmappa automatikus létrehozása, symlinken keresztüli
kiszökés és kezdeti fájltartalom írása nem megengedett. A fájl `0600`, a mappa
`0700` alapjogosultsággal készül.

## Biztonságos mozgatási alap

A `macos.files.move` meglévő fájlt vagy mappát mozgathat, és az új cél nevével
át is nevezheti. A forrásnak és a célnak egyaránt a felhasználó saját home
fáján belül kell maradnia. A cél nem létezhet; a natív `mv -n` út és az
utóellenőrzés együtt akadályozza a felülírást. A home gyökere nem mozgatható,
mappa nem helyezhető önmagába, más platformon pedig az Integration nem
végrehajtható. A művelet medium Policyt és egyszer használható ApprovedActiont
igényel.

## Új szövegfájl adatvédelmi útja

A `macos.files.create_text_file` új UTF-8 szövegfájlt hozhat létre, meglévő
cél felülírása nélkül. A szöveg nem kerülhet az Operation Requestbe, a Core
döntési naplójába, az ApprovedActionbe vagy az execution auditba. A Core
legfeljebb 1 MiB-os szöveget öt percig, helyben és memóriában tart; a
szerződés csak egy véletlen payload-azonosítót, SHA-256 digestet és bájtméretet
kap. A payload az engedélyezett identitáshoz és pontos célhoz kötött, egyszer
használható, lejár, és az Integration írás előtt újra ellenőrzi a digestet és
a méretet. Sikertelen írásnál a részlegesen létrejött cél eltávolításra kerül.

## Meglévő szövegfájl helyreállítható módosítása

A `macos.files.replace_text` medium kockázatú művelet csak meglévő,
nem-symlink reguláris fájlt fogad el a felhasználó home fáján belül. A
javaslat rögzíti az eredeti fájl hashét és méretét, de sem a régi, sem az új
szöveget nem teszi a döntésbe vagy az auditba. Ha a fájl a felülvizsgálat után
megváltozik, a végrehajtás leáll és új javaslatot kér.

Sikeres végrehajtás előtt az eredeti tartalom pontos másolata a helyi,
elkülönített recovery-területre kerül. Az új UTF-8 tartalom azonos könyvtárban
létrehozott ideiglenes fájlból, atomi cserével lép a helyére. Ez nem általános
felülírási jog: egyszer használható ApprovedAction, rövid életű payload,
méretkorlát és pontos célkötés védi.

## Ellenőrzött fájlmásolás

A `macos.files.copy_file` egy meglévő, nem-symlink reguláris fájlt másolhat
egy még nem létező célra a felhasználó home fáján belül. A művelet bináris
tartalmat is kezel, de nem másol mappát, nem követ symlinket és nem ír felül
meglévő célt. A Core-javaslat a forrás SHA-256 hashét és méretét rögzíti; ha
a forrás a felülvizsgálat után megváltozik, új javaslat szükséges. A natív
írás kizárólagos cél-létrehozást és sikertelen másolásnál takarítást használ.

## Dashboard-bekötési kapu

A Dashboard nem kap saját macOS-döntési vagy végrehajtási logikát. Akkor
kezdhető meg a funkcionális bekötés, amikor a szükséges műveletek Core-
szerződései stabilak, a `macos.full_use` potenciális képesség hiánylistája
elfogadott, és az adott Dashboard-funkcióhoz tartozó natív út tesztelt.

```text
Dashboard
    ↓
Core Gateway
    ↓
Operation Contract + Policy + Approval
    ↓
macOS Integration
    ↓
natív, látható eredmény
```

## Következő végrehajtási sorrend

A részletes, kockázati szintekkel és kiadási kapukkal ellátott megvalósítási
létra: [`MACOS_FULL_CONTROL_SPRINT_PLAN.md`](MACOS_FULL_CONTROL_SPRINT_PLAN.md).
Az első aktív csomag az alkalmazás- és ablakéletciklus (`M1`); a szélesebb
Accessibility- és képernyővezérlés csak az M1–M4 csomagok stabil lezárása után
következhet.
