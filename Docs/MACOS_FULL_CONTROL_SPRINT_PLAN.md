# macOS Full Control — végrehajtható sprintterv

**Állapot:** elfogadott fejlesztési irány

**Kiindulás:** `MACOS_FULL_USE_READINESS.md`

**Cél:** Developer Alpha alatt a Mac hétköznapi, látható és visszavonható
kezelése, korlátlan shell- vagy akadálymentesítési jogosultság átadása nélkül.

## Egységes Mac-műveleti felület

Az `macos_control_surface.v1` olvasási modell a Core integrációs katalógusából
és az aktuális Platform Discovery képességállapotából készül. A Dashboard Alpha
tokenvédett `/api/dashboard/macos/control-surface` végpontja így egy helyen
mutatja:

- mely macOS-műveleteket deklarálja ténylegesen a Core;
- melyik natív platformképesség áll jelenleg rendelkezésre;
- mely művelet érhető már el a kétlépcsős Dashboard Action Review útvonalon;
- mely művelet marad egyelőre csak Core-oldali technikai alap;
- hogy minden művelethez külön személyes elfogadás szükséges.

A katalógus nem végrehajtó felület, nem ad jogosultságot, és nem állítja a
technikai létezésről, hogy az már személyesen elfogadott működés. Ez az M1–M4
bekötési és tesztelési munkájának kanonikus kiindulópontja.

## Alapelv

A „teljes Mac-vezérlés” nem egyetlen általános engedély. Minden funkció ugyanazt
a platformfüggetlen láncot használja:

```text
felhasználói szándék
→ Canonical Intent
→ Operation Contract
→ Policy és tulajdonosi munkamenet
→ szükség esetén látható jóváhagyás
→ macOS Integration
→ ellenőrzött eredmény és visszajelzés
```

Az OS feloldott, tulajdonosi munkamenete a low és a beállítás szerint a medium
műveleteket kényelmesen engedheti. High-risk műveletnél legalább egy pontos,
határozott megerősítés marad. A biztonsági profil állítható, de a gyári alapérték
nem lehet végleges törlés vagy korlátlan automatizálás.

## M1 — Alkalmazás- és ablakéletciklus

1. `PLATFORM 1.13` — aktív alkalmazás és aktív ablak read-only discovery.
2. `INTEGRATIONS 13.14` — ismert alkalmazás aktiválása és előtérbe hozása.
3. `INTEGRATIONS 13.15` — normál alkalmazásbezárási kérés; force quit nincs.
4. `INTEGRATIONS 13.16` — ablak mozgatása, méretezése, minimalizálása,
   fullscreenje és visszaállítása pontos célablakra.
5. Dashboard/Widget review és személyes macOS elfogadási teszt.

Az első read-only rész (`PLATFORM 1.13`) elkészült: a natív
NSWorkspace/CoreGraphics adapter csak a frontmost alkalmazás azonosítóját és
a legelső látható ablak tartalommentes geometriáját adhatja át. Ablakcím,
dokumentumnév, képernyőkép vagy billentyűleütés nem része ennek a sprintnek.
A Swift typecheck, 11 célzott Python-teszt és a személyes natív macOS-próba
sikeres volt.

A vezérlés előtti második kapu (`PLATFORM 1.14`) szintén elkészült. Ez csak
az ApplicationServices Accessibility keretrendszer és a jelenlegi folyamat
OS-bizalmi állapotát olvassa; engedélykérő ablakot nem indíthat. A személyes
Mac-próba `trusted` állapotot adott, ezért a következő sprintben már pontos
ablakcélhoz kötött műveletek készülhetnek.

Az első végrehajtási rész (`PLATFORM 1.15`) helyben elkészült: egy friss,
tartalommentes ablak-snapshotból a Core pontos minimalizálási vagy
visszaállítási műveletet készít. Az engedély egyszer használható, a natív
Accessibility adapter pedig PID- és geometriaeltérésnél fail-closed módon
megtagadja az elavult cél végrehajtását. A 35 tesztes együttes regresszió és a
Swift typecheck sikeres; személyes, látható ablakműveleti próba következik.

A következő kiterjesztés (`PLATFORM 1.16`) helyben elkészült: ugyanazon exact
snapshot-szerződés támogatja az ablak mozgatását és méretezését egy pozitív,
korlátozott célgeometriára, valamint a fullscreen be- és kikapcsolását. Más
művelet nem vihet célgeometriát, és az adapter továbbra sem fogad el tetszőleges
parancsot vagy Accessibility attribútumot. Swift typecheck, 38 együttes teszt
és repository-path ellenőrzés sikeres; személyes látható próba következik.

Az alkalmazás-életciklus záró M1-rész (`PLATFORM 1.17`) helyben elkészült.
Normál bezárást kizárólag a felfedezett PID és bundle identifier együttesére
lehet kérni. A művelet `medium`, egyszer használható engedélyhez kötött, és
csak az AppKit szabályos `terminate()` útját használja; force quit nincs. A
mentetlen dokumentumok kezelését az érintett alkalmazás saját natív ablaka
végzi. Külön Swift typecheck, 41 együttes teszt és repository-path ellenőrzés
sikeres; személyes látható próba következik.

Az M1 Dashboard Action Review bekötése elkészült. A tokenvédett felület az
aktuális, tartalommentes foreground snapshotból készíti elő a minimalizálás,
visszaállítás, célgeometria, fullscreen és normál alkalmazásbezárás pontos
javaslatát. A javaslat még nem végrehajtás: aktív tulajdonosi munkamenet és
egyszer használható Core-jóváhagyás szükséges. Az automatizált regresszió
igazolja a teljes javaslat–jóváhagyás–végrehajtás láncot; a személyes, látható
macOS elfogadási próba továbbra is külön kapu.

Kockázat: discovery `low`; aktiválás és ablakgeometria `low`; bezárás `medium`.
Mentetlen dokumentumnál mindig az alkalmazás saját natív párbeszédablaka dönt.

## M2 — Vágólap és értesítések

1. `PLATFORM 1.18` — vágólap-típus és változási állapot, tartalom nélkül;
   promptmentes helyiértesítés-readiness ugyanebben a Platform-csomagban.
2. `INTEGRATIONS 13.17` — explicit vágólapolvasás rövid életű, nem auditált
   payloaddal.
3. `INTEGRATIONS 13.18` — vágólapírás típus- és méretkorláttal.
4. `INTEGRATIONS 13.19` — helyi értesítés küldése.
5. Értesítési előzmény csak szűk natív API-val és megfelelő engedéllyel;
   ellenkező esetben `unsupported`.

Kockázat: metaadat és értesítés `low`; vágólap tartalom `medium`, érzékeny
tartalomnál külön Policy.

A `PLATFORM 1.18` helyben elkészült. A vágólap-discovery csak normalizált
`text/url/file_url/image/rich_text/other` kategóriát, változásszámot és
tartalom-jelenlétet ad; natív típust vagy payloadot nem. A személyes Mac-próba
`image + other` kategóriát adott `reads_content=false` mellett. Az értesítési
readiness azt is bizonyította, hogy a UserNotifications élő engedélye valódi
ALL-is-One alkalmazás-bundle identitást igényel: a fejlesztői helper ezért
`host_app_bundle_available=false`, `can_deliver=false` állapotot ad, nem omlik
össze és nem kér engedélyt. Két Swift typecheck, 33 célteszt és repository-path
ellenőrzés sikeres.

Az `INTEGRATIONS 13.17` helyben elkészült egyszerű szövegre. A Core a
read-only metaadatból származó pontos change counthoz és legfeljebb 65 536
bájtos kerethez köti az egyszer használható medium engedélyt. A natív adapter
olvasás előtt és után ellenőrzi a change countot; eltérés, nem szöveges típus,
túlméret vagy bájtszám-eltérés esetén fail-closed. A szöveg csak a hívónak
visszaadott átmeneti eredmény, az ActionExecutionResult és a Core audit nem
tartalmazza. Swift typecheck és 25 célteszt sikeres; valódi személyes
vágólappayloadot a fejlesztési próba nem olvasott ki.

Az `INTEGRATIONS 13.18` helyben elkészült egyszerű UTF-8 szövegre. A Core az
egyszer használható, öt percig élő payloadot az engedélyezett identitáshoz és
a jóváhagyáskor látott vágólap-change counthoz köti. Az ApprovedAction és az
audit csak payloadazonosítót, SHA-256 bizonyítékot és bájtszámot tartalmaz; a
szöveg stdin-en, parancssori argumentum és naplózás nélkül jut a natív
adapterhez. A 65 536 bájtos plafon, a hash, a bájtszám és az exact change count
eltérése fail-closed. Swift typecheck és 26 együttes célteszt sikeres; valódi
személyes vágólapírás szándékosan nem futott.

Az M2 vágólap Dashboard/Voice review-útvonala elkészült. Az olvasás friss,
tartalommentes vágólap-metaadathoz kötött; az írás legfeljebb 65 536 bájtos,
hash-azonosított, rövid életű payloadot használ. A tényleges szöveg nem kerül
a Core döntési vagy végrehajtási auditjába. Mindkét művelet külön előkészítést,
aktív helyi munkamenetet és egyszer használható jóváhagyást igényel.

## M3 — Finder és dokumentumok teljes hétköznapi útja

1. A kész létrehozás, másolás, mozgatás, szövegszerkesztés, Kukába helyezés és
   visszaállítás személyes elfogadási tesztje.
2. Mappamásolás no-clobber és symlink-határral.
3. Dokumentumtípusonkénti Integration-katalógus; nincs általános bináris
   „szerkesztés”.
4. Fájl-/mappaválasztó és egyértelmű ütközésfeloldási review.
5. `macos.trash.empty` és végleges törlés csak külön, opcionális high-risk
   profilban, összegzéssel és friss megerősítéssel.

Alapértelmezett törlés mindig a Kuka. Felülírás helyett verzió, másolat vagy
felhasználói döntés szükséges.

Az `INTEGRATIONS 13.20` helyben elkészült a felülírásmentes mappamásolás
technikai alapjaként. A review a teljes forrásfa determinisztikus SHA-256
manifestjéhez, elemszámához és összbájtszámához köti az egyszer használható
medium műveletet, de a belső útvonal-listát nem másolja a Core-rekordba.
Symlink, socket, eszköz- és más speciális fájl tiltott; a cél nem létezhet és
nem lehet a forrásfán belül. A másolás után a forrás és a cél bizonyítéka is
újraellenőrződik, eltérésnél a kizárólag e művelet által létrehozott félkész
célfa visszagörgetődik. Személyes fájlművelet nem történt.

Az `INTEGRATIONS 13.21` helyben elkészült a dokumentumtípusonkénti, read-only
képességkatalógussal. A Core fájtnév alapján külön kezeli a plain/structured
text, forráskód, PDF, kép, Office, Apple productivity és archívum családokat.
Szövegnél is csak a már létező, korlátozott és helyreállítható UTF-8
szövegcserét állítja; dokumentumszemantikát vagy dedikált alkalmazásadaptert
nem. Bináris és ismeretlen formátumnál csak az alapértelmezett alkalmazással
való megnyitási szerződést jelzi, tartalomkezeléshez hiányzó adaptert nevez
meg. A lekérdezés nem végrehajtható és csak READY Core-ból érhető el.

Az `INTERACTION 5.45` helyben elkészült a felülírásmentes fájlütközés-review
Core-szerződéseként. Az owner-bound, tízperces és egyszer feloldható nézet csak
megszakítást vagy egy Platform által szabadnak jelölt exact alternatív célt
enged. Felülírás nem szerepel a választások között; foglalt vagy ismeretlen
cél nem választható. A sikeres célkiválasztás sem ApprovedAction, ezért önállóan
nem indít fájlműveletet.

Az `INTEGRATIONS 13.22` helyben elkészült az explicit natív macOS
fájl-/mappaválasztó. A Core csak a választás típusát, az egyszeres/többszörös
módot és a legfeljebb húszas eredménykorlátot engedélyezi. A felhasználó által
kiválasztott, létező exact útvonalak átmeneti Integration-eredményként térnek
vissza, nem kerülnek az ApprovedActionbe vagy az ActionExecution auditba.
Megszakítás normál, sikeres életciklus-eredmény; a kiválasztás nem indít
megnyitást vagy fájlmódosítást. Swift typecheck és céltesztek sikeresek; élő
rendszerablak-próba nem történt.

Az M3 visszaállítható eltávolítás Dashboard/Voice review-útvonala elkészült.
Az alapértelmezett eltávolítás kizárólag `macos.files.trash`; végleges törlési
művelet továbbra sincs ezen a felületen. A visszaállítás csak a jelenlegi
felhasználó Kukájában lévő exact forrásra, létező szülővel rendelkező üres
célra és névváltoztatás nélkül készíthető elő. Mindkét művelet aktív helyi
munkamenetet és egyszer használható Core-jóváhagyást igényel; személyes fájlt
az automatizált teszt nem mozgatott.

Az M3 hétköznapi fájllétrehozási és rendezési review-útvonala elkészült.
Üres fájl, UTF-8 szövegfájl és mappa kizárólag nem létező exact célra
hozható létre. Fájl- és mappamásolás, valamint áthelyezés csak pontos forrásból,
felülírás nélkül készíthető elő. A szöveges tartalom rövid életű Core-payload,
nem kerül a döntési vagy végrehajtási auditba. Minden művelet külön javaslatot,
aktív tulajdonosi munkamenetet és egyszer használható jóváhagyást igényel.

Az ellenőrzött UTF-8 szövegfájl-módosítás is elérte ugyanezt a review-láncot.
A Core a jóváhagyáskor rögzíti az eredeti fájl hashét és méretét; időközi
változásnál a végrehajtás leáll. Sikeres módosítás előtt pontos, csak a jelenlegi
felhasználó számára olvasható helyreállítási másolat készül. Az új szöveg nem
kerül az auditba, és általános bináris dokumentumszerkesztés továbbra sincs.

A natív fájl-/mappaválasztó szintén elérhető a review-láncon. A kérés csak a
kiválasztás típusát és eredménykorlátját rögzíti; a felhasználó által választott
exact útvonal kizárólag az aktuális Interaction-válaszban jelenik meg. Nem kerül
a Core auditjába, és a kiválasztás önmagában nem nyit meg, nem másol és nem
módosít semmit.

### M3 technikai konszolidáció — 2026-09-02

A `macos_control_surface.v1` külön `file_management` készültségi blokkban
ellenőrzi a tíz kötelező hétköznapi fájlművelet teljességét. A blokk csak akkor
ad `technical_chain_ready=true` értéket, ha minden művelet deklarált, a
`filesystem` Platform-képesség elérhető és mindegyikhez létezik Dashboard
Action Review út. Hiányzó művelet vagy elérhetetlen fájlrendszer esetén
fail-closed eredményt ad.

A konszolidált technikai regresszió `45 passed`. Ez nem személyes elfogadás:
az egyetlen teljes, valódi macOS próbát a `USER_TESTS.md` `UT-036` rekordja
tartja nyilván. A teszt jelenleg blokkolt a futó Alízhoz kapcsolt minimális
funkcionális kezelőfelület hiánya miatt. A végleges törlés szándékosan nem
része a hétköznapi fájlkezelési készletnek.

## M4 — Naptár és natív produktivitási alkalmazások

1. `PLATFORM 1.19` — Calendar/Reminders/Contacts/Mail képesség- és
   engedély-discovery.
2. `INTEGRATIONS 13.23` — naptár read-only lekérdezés explicit időtartományra.
3. `INTEGRATIONS 13.24` — esemény létrehozási javaslat, majd natív mentés.
4. `INTEGRATIONS 13.25` — módosítás és törlés verzió-/azonosító-kötéssel.
5. Reminders, Contacts és Mail külön alcsomag; e-mail küldés nem örökli
   automatikusan a naptár jóváhagyását.

Kockázat: saját naptár olvasása és írása `medium`; törlés és külső címzettnek
küldés `high` vagy külön Policy szerint.

Az első lépés helyben elkészült. A `PLATFORM 1.19` kizárólag az EventKit és
Contacts aktuális jogosultsági állapotát, valamint a Calendar, Reminders,
Contacts és Mail alkalmazások elérhetőségét jelenti. Nem hoz létre adatstore-t,
nem olvas eseményt, emlékeztetőt, kontaktot vagy levelet, és nem indít
engedélykérő rendszerablakot. A Mail ebben a körben csak telepített alkalmazásként
jelenik meg; levelezési adat-hozzáférést nem állít.

Az `INTEGRATIONS 13.23` helyi technikai alapja is elkészült. Egy olvasás csak
előre rögzített, időzónás intervallumra (legfeljebb 31 nap), legfeljebb 100
eredményre és már engedélyezett natív Calendar-állapotra kérhető. A natív helper
ismét ellenőrzi a jogosultságot, nem indít consent promptot, és változás esetén
fail-closed. Az események csak átmeneti Skill-eredményként térnek vissza; címük,
naptárnevük és azonosítójuk nem kerül az ApprovedAction vagy execution audit
rekordjába. Élő személyes naptárolvasás nem történt.

Az `INTEGRATIONS 13.24` eseménylétrehozási alapja elkészült. A cím, időpont,
egész napos jelölés, jegyzet, helyszín és opcionális exact naptárazonosító egy
ötperces, tulajdonoshoz kötött és egyszer fogyasztható Core-payloadban marad;
az ApprovedAction csak annak hashét és méretét tartalmazza. A művelet medium,
külön jóváhagyást kér, legfeljebb hétnapos eseményt fogad, nem kezel résztvevőt
vagy ismétlődést, és a natív mentés előtt ismét ellenőrzi a már meglévő Calendar
jogosultságot. `write_only` hozzáférés létrehozáshoz elfogadható, olvasáshoz nem.
Élő eseménylétrehozás nem történt.

Az M4 naptár Dashboard/Voice review-útvonala elkészült. A kliens csak pontos,
időzónás olvasási intervallumot vagy validált eseményjavaslatot adhat át. A
Core a Platform Discovery aktuális Calendar-jogosultságához köti a műveletet;
új rendszerengedélyt ez az útvonal nem kér. Az események és az új esemény
tartalma csak átmeneti eredmény/payload, az auditban kizárólag a művelet és a
bizonyíték szerepel. Személyes naptáradatot az automatizált teszt nem használ.

Az `INTEGRATIONS 13.25` verzióhoz kötött eseményéletciklus technikai alapja
elkészült. Az olvasási eredmény az exact eseményazonosító mellett a natív
`lastModifiedDate` bizonyítékot is átmenetileg visszaadja. Módosításkor az új
eseménytartalom tulajdonoshoz, eseményhez és olvasott verzióhoz kötött,
egyszer fogyasztható Core-payload marad; az audit nem tartalmazza. A natív
adapter közvetlenül a mentés vagy törlés előtt újraellenőrzi a Calendar
jogosultságát, az eseményazonosítót és a verziót. A módosítás `medium`, a
törlés `high` kockázatú, ezért utóbbi pontos visszakérdezést és rövid életű
friss hitelesítési bizonyítékot igényel. Automatizált célteszt nem módosított
valós naptárat; a személyes Dashboard-próba `UT-017` néven halasztott.

## M5 — Képernyő, bevitel és alkalmazás-specifikus vezérlés

1. Képernyő- és Accessibility-engedélyek read-only discoveryje.
2. Előtérben lévő, felhasználó által kiválasztott alkalmazás korlátos felületi
   struktúrájának olvasása; nincs állandó teljes képernyőnapló.
3. UI-műveletek szemantikus, allowlistes célokra; koordináta-kattintás csak
   látható, egyszeri fallbackként.
4. Alkalmazásadapter-sablon: Discovery → Capability → Contract → Policy →
   Integration → acceptance evidence.
5. Első referenciaadapter a személyes teszt alapján kiválasztott alkalmazáshoz.

Az első M5 alap helyben elkészült `PLATFORM 1.21 — macOS Screen Observation
Readiness` néven. A natív CoreGraphics helper kizárólag a már meglévő
Képernyőfelvétel-jogosultságot ellenőrzi a promptmentes
`CGPreflightScreenCaptureAccess` hívással. Nem használja az engedélykérő API-t,
nem készít képet, nem olvas pixelt, ablakcímet vagy alkalmazástartalmat, és nem
indít folyamatos megfigyelést. A korábban elkészült `PLATFORM 1.14`
Accessibility-readiness és ez a külön Screen Recording-readiness együtt csak
előfeltétel; egyik sem ad UI-vezérlési vagy képernyőolvasási jogosultságot.

A Dashboard a `screen_observation` capability `authorized`,
`permission_required` vagy `native_status_probe_unavailable` állapotát
olvashatja. Nem állíthatja, hogy képernyőt lát, amíg külön, korlátos
`INTEGRATIONS` szerződés és személyes elfogadás nem készül.

Ez a csomag igényli a legtöbb jogosultságot, ezért csak M1–M4 stabilitása után
aktiválható. A rendszer mindig jelzi, ha Accessibility vagy Screen Recording
engedély aktív.

## M6 — Workflow és folyamatos használat

1. Többlépéses Task/Automation csak az előző csomagok kanonikus műveleteiből.
2. Lépésenkénti állapot, megszakítás, folytatás és rollback-jelentés.
3. Munkamenet-szintű engedély csak pontos workflow-ra, időkorláttal; nem
   rendszerszintű általános jog.
4. Hang-, Widget- és Dashboard-csatorna ugyanazt a Canonical Intentet használja.
5. Developer Alpha személyes napi használati teszt és capability evidence.

## Kiadási kapu

Egy macOS-funkció csak akkor jelenhet meg élőként a Dashboard képességhálóján,
ha van Platform-bizonyítéka, stabil Capabilityje és Operation Contractja,
Policy-besorolása, natív Integrationje, automatizált pozitív és negatív tesztje,
személyes macOS elfogadási bizonyítéka és biztonságos hibakezelési útja.

Enélkül a gráf állapota `planned`, `discovered` vagy `blocked`; a vizuális node
nem ad végrehajtási jogosultságot.
