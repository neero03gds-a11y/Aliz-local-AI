# Connected Device és Apple Assistant Bridge terv

**Dátum:** 2026-08-13
**Állapot:** `⏳ Planned`
**Prioritás:** a Developer Alpha és a háromgépes helyi hálózat után; az
architekturális szerződések addig előkészíthetők
**Tervezett sprintek:** `PLATFORM 1.20`, `INTEGRATIONS 13.26–13.29`,
`SKILLS 7.11`, később `AUTOMATION 12.1`

## Cél

Az ALL-is-One/Alíz a Macet elsődleges helyi vezérlőközpontként használja, de
ugyanaz a Core-szerződés később Windows-, Linux- és más felhasználói
környezetben is működhessen. Az első valós eszközcsaládok:

- Apple-rendszerfunkciók, Shortcuts és ahol hivatalosan elérhető, Siri;
- LG webOS TV helyi hálózaton;
- ONVIF/RTSP-képes IP kamerák helyi hálózaton.

Az integráció nem UI-kattintgatásra épül, ha létezik stabil natív, hivatalos
vagy helyi hálózati interfész.

## Közös működési lánc

```text
Discovery evidence
        ↓
Device/service identity
        ↓
Dynamic capability profile
        ↓
Intent → Operation Contract
        ↓
Core → Policy → Review/Approval
        ↓
Exact adapter operation
        ↓
Outcome → audit metadata → Event Bus
```

Felelősségi határok:

- a Platform és a discovery adapter csak tényt, elérhetőséget és eredetet
  jelent;
- a Device Capability Registry az adott példány ténylegesen igazolt
  funkcióit tartja nyilván;
- a Skill a felhasználói célt fogalmazza meg;
- az Integration az exact technikai műveletet hajtja végre;
- a Core, Policy és Security dönt az engedélyezhetőségről;
- az Event Bus eseménye önmagában nem engedélyez automatizálást.

## Siri: agent vagy integráció?

### Döntés

Siri **nem az első belső ALL-is-One agent**, hanem
`Apple Assistant Bridge`: opcionális hangos belépési pont és delegált
Apple-végrehajtási út.

**Nyelvi korlát:** az Apple jelenlegi hivatalos Siri-elérhetőségi listáján a
magyar nem támogatott Siri-nyelv. Emiatt Siri nem lehet az ALL-is-One elsődleges
magyar kommunikációs felülete. A használható átmeneti minta:

```text
angol Siri-indítómondat
        ↓
ALL-is-One App Intent / App Shortcut
        ↓
Alíz saját magyar diktálási vagy folyamatos beszélgetési munkamenete
        ↓
magyar válasz Berta vagy más kiválasztott rendszerhang segítségével
```

Siri tehát opcionálisan elindíthatja Alízt, de a magyar felismerést,
értelmezést és választ nem Sirire építjük. Ha az Apple később hivatalosan
bevezeti a magyar Siri-támogatást, az adapter capability-discovery alapján
feloldhatja a közvetlen magyar belépési utat.

Ennek oka nem elvi bizalmatlanság, hanem technikai felelősséghatár. Az Apple
App Intents modellben az alkalmazás a saját, strukturált műveleteit teszi
elérhetővé Siri, Shortcuts és más rendszerfelületek számára. Ez jó híd az
ALL-is-One felé, de nem ad általános, Core által vezérelhető agent-életciklust,
saját ALL-is-One Task-állapotot, tartós memóriát vagy tervezési authorityt.

```text
Felhasználó → Siri/App Intent → ALL-is-One Core → Policy → művelet

ALL-is-One Core → natív macOS API / App Intent / Shortcut /
                  alkalmazásadapter → eredmény
```

A Core mindig a legközvetlenebb, dokumentált és bizonyítható utat választja:

1. natív macOS API vagy meglévő Platform/Integration;
2. App Intent vagy App Shortcut;
3. jóváhagyott Shortcut;
4. alkalmazás-specifikus Automation/AppleScript, ha külön adapter igazolja;
5. Siri csak ott, ahol az Apple hivatalosan támogatott belépési vagy
   végrehajtási utat biztosít.

Nem készül Siri-felületet kattintgató vagy beszédet szimuláló kerülőút.

### Az első valódi agent

Az első belső Agent Runtime szereplő továbbra is alacsony kockázatú
`System Assistant` lehet az Operational Baseline Consolidation lezárása után.
Ez az agent:

- saját, Core által felügyelt feladat-életciklussal rendelkezik;
- csak deklarált capabilityt használ;
- nem örököl Siri-, provider- vagy platform-authorityt;
- nem kerülheti meg a Contract → Policy → Approval → Integration láncot.

Siri ettől korábban is bevezethető, mert bridge-ként az Alpha használhatóságát
javíthatja anélkül, hogy Agent Runtime-nak neveznénk.

## Tervezett sprintlétra

### `PLATFORM 1.20 — Local Device Discovery Evidence`

- csak a helyi hálózaton észlelhető eszköz- és protokolltények;
- stabil, adatminimalizált device candidate azonosító;
- elérhetőség, forrás, időpont és lejárat;
- nincs párosítás, hitelesítőadat, stream, tartalom vagy művelet.

### `INTEGRATIONS 13.26 — Connected Device Integration Foundation`

- adapterkatalógus eszköz- és szolgáltatástípusokra;
- dinamikus, eszközpéldányonkénti capability profile;
- pairing és secret-reference szerződés;
- exact művelet- és outcome-séma;
- eltűnt, megváltozott vagy nem igazolt eszköznél fail-closed működés.

### `INTEGRATIONS 13.27 — Apple Assistant Bridge`

- szűk App Intent/App Shortcut felület az ALL-is-One saját műveleteihez;
- Siri-ből érkező kérés új intent, nem előzetes engedély;
- meglévő `INTEGRATIONS 13.2–13.3` Shortcuts-alap újrafelhasználása;
- alkalmazás-, média- és rendszerfunkció csak az exact adapter képessége
  szerint;
- HomeKit külön, későbbi opcionális capability, nem implicit jog.

### `INTEGRATIONS 13.28 — LG webOS LAN Adapter`

- kompatibilis TV felfedezése és explicit párosítása;
- modell-, firmware- és webOS-verzió szerinti capability-felderítés;
- állapot, hangerő, némítás, bemenet, alkalmazás és média csak akkor jelenik
  meg, ha az adott TV igazolta;
- bekapcsolás csak külön igazolt Wake-on-LAN/TV On With Mobile képességnél;
- a konkrét helyi vezérlési protokoll implementáció előtt hivatalos vagy
  eszközön személyesen bizonyított kutatási kaput igényel.

### `INTEGRATIONS 13.29 — Local Camera Adapter`

- ONVIF Profile T az elsődleges modern interoperabilitási cél;
- régebbi Profile S csak explicit legacy állapotban és szigorúbb biztonsági
  jelzéssel;
- RTSP csak stream-setup/transport réteg, nem helyettesíti az eszközazonosságot,
  pairinget vagy capability-felderítést;
- első capabilityk: állapot, snapshot, élőkép és stream indítása;
- esemény, mozgás, PTZ, kétirányú hang és vision későbbi, külön capability;
- a stream és a képkocka nem kerül Core-auditba vagy felhőbe alapértelmezetten.

### `SKILLS 7.11 — Connected Device Use`

Platformfüggetlen felhasználói célok:

- „Indítsd el a YouTube-ot a tévén.”
- „Mutasd az első kamera élőképét.”
- „Némítsd le a nappali tévét.”

A Skill nem ismeri a webOS-, ONVIF- vagy Apple-technikai részleteket; az
exact adaptert és műveletet a Core által ellenőrzött capability profile
választja ki.

### `AUTOMATION 12.1 — Device Event Automation Foundation` — később

```text
camera/device event
        ↓
verified Event Bus fact
        ↓
explicit automation rule
        ↓
Core + Policy + szükséges approval
        ↓
notification or action
```

Nem indul az első read-only/device-control pilot részeként.

## Biztonsági és adatvédelmi alapok

- párosítás nélkül nincs író vagy vezérlő művelet;
- a párosítás eszközhöz kötött, visszavonható és auditált;
- jelszó, token, TV-kulcs vagy kamerahitelesítő az OS védett
  titoktárolójában marad; a Core csak átlátszatlan secret reference-t lát;
- Dashboard, audit és Self Model nem kap nyers IP-címet vagy hitelesítőadatot,
  ha a feladathoz nincs rá szükség;
- kameraélőkép, snapshot, hang és felismert személy különösen érzékeny adat;
- felhős vision csak külön, látható adatküldési review-val használható;
- az élőkép megtekintése nem ad felvételi, arcfelismerési vagy automatizálási
  jogosultságot;
- minden capability eszközpéldány- és verziófüggő, nem gyártónév alapján
  feltételezett.

## Kutatási kapuk

1. Az Apple Alpha `.app` App Intents/Shortcuts támogatása és a pontos macOS-
   verzióhatár igazolása.
2. A telepített Siri nyelvének capability-discoveryje; a magyar Siri hiánya
   miatt az angol indítás → magyar Alíz-munkamenet személyes tesztje.
3. A kiválasztott LG TV konkrét modelljén elérhető helyi párosítási és
   vezérlési interfész személyes bizonyítása.
4. A két kamera exact modelljének ONVIF-konformitási, profil- és RTSP-
   képességvizsgálata.
5. Credential storage, hálózati izoláció és visszavonás threat model.
6. Platformonkénti adapterparitás: a közös Skill ugyanaz, az elérhető
   technikai végrehajtás eltérhet.

## Elfogadási kapu

Egy eszközfunkció csak akkor nevezhető használhatónak, ha:

1. discovery-evidence és exact eszközazonosság rendelkezésre áll;
2. a capability az adott eszközön igazolt;
3. a Contract, Policy, Review és Outcome út tesztelt;
4. a titok nem került logba, auditba vagy Dashboard payloadba;
5. visszavonás és eltűnt eszköz esetén fail-closed;
6. a tulajdonos valós eszközön személyesen elfogadta az eredményt az
   Acceptance Registryben.

## Hivatkozási alapok

- Apple App Intents: <https://developer.apple.com/documentation/appintents>
- Apple AppIntent protocol:
  <https://developer.apple.com/documentation/appintents/appintent>
- ONVIF Profile T: <https://www.onvif.org/profiles/profile-t/>
- ONVIF Profile S kivezetési tájékoztató:
  <https://www.onvif.org/profiles/profile-s/profile-s-deprecation-qna/>
- RTSP 2.0, RFC 7826: <https://datatracker.ietf.org/doc/html/rfc7826>

Az LG webOS exact vezérlési interfésze szándékosan nincs kész tényként
rögzítve: azt a kiválasztott TV modelljén és hivatalos/gyártói forrásból kell
igazolni az implementáció előtt.
