# ALL-is-One fejlesztési önkép

Ez a mappa az ALL-is-One saját fejlesztési állapotának kanonikus,
géppel olvasható tudásterülete. Nem beszélgetési memória, nem szabad
szöveges napló, és a futó rendszer nem írhatja át automatikusan.

## Mit tudhat innen a rendszer?

- melyik képesség tervezett;
- melyik képesség implementált;
- melyik van bekötve a közös működési láncba;
- melyik rendelkezik ellenőrzési vagy személyes elfogadási bizonyítékkal;
- melyik nem támogatott;
- milyen források alapján tehet ezekről állítást.

## Kanonikus fájlok

- `capability_maturity.json`: a képességek aktuális érettségi állapota;
- `Acceptance/acceptance_registry.json`: az egyetlen kanonikus személyes
  elfogadási döntésforrás;
- `sources.json`: az önképhez felhasználható ellenőrzött források;
- ez a dokumentum: a frissítési és biztonsági szabály.

## Frissítési szabály

Az érettség két külön tengely. A `readiness` csak a megvalósítás állapotát
mutatja (`planned → implemented → integrated → operational`), az
`evidence_status` pedig külön jelzi a bizonyítottságot és elfogadást. Egyik
sem emelhető, ha az `evidence` mezőben nincs megfelelő bizonyíték.

A rendszer futás közben csak olvashatja ezt a tudást. Fejlesztési állapotot
csak ellenőrzött fejlesztési átvétel, teszt, commit és friss integritási
manifest után szabad módosítani.

## Fontos különbség

A Platform által felismert adottság nem azonos a használható képességgel.
Például egy mikrofon vagy beszédhang felismerése csak platformtény. A
hangbeszélgetés csak akkor lehet `operational`, ha a teljes útvonal működik;
`personally_accepted` csak külön, kanonikus tulajdonosi rekord alapján lehet.

## Tapasztalati önvizsgálat

A fejlesztési önkép mellett külön tapasztalati reflexiós folyamat élhet.
Ez nem személyiség-színjáték és nem szabad önátírás. A rendszer a saját
működési eredményeiből kizárólag ilyen kérdéseket vizsgálhat:

- sikerült-e a kért művelet;
- ugyanaz lett-e az eredmény, amit előre jelzett;
- kellett-e a felhasználónak javítania vagy megismételnie a kérést;
- volt-e félreérthető, blokkolt vagy hibás lépés;
- milyen fejlesztési vagy tanulási javaslat következik a bizonyítékból.

A részletes szabályokat az `experience_reflection_policy.json` tartalmazza.

## Moduláris felelősségi határ

Az önkép külön kezeli a rendszer felelősségi rétegeit:

- a **Core** őrzi az identitást, szabályt, állapotot, engedélyezést és a
  műveleti szerződést;
- a **Skill** egyetlen, körülhatárolt felhasználói képességet valósít meg;
- az **Integration** a Skill platform- vagy alkalmazáskapcsolatát biztosítja;
- az **Agent** később több Skillből álló, hosszabb célfolyamatot koordinálhat.

Az Agent nem kap közvetlen platformhatalmat. Minden általa javasolt művelet a
Core közös Intent–Operation Contract–Policy–Approval–Outcome láncán halad át.
Egyszerű, egyetlen lépéses művelethez nem szükséges Agent.
Tapasztalatból közvetlenül nem lehet technikai készültséget vagy elfogadási
szintet emelni,
Alkotmányt vagy alapidentitást átírni, Policyt módosítani vagy jogosultságot
adni. A rendszer azonban tehet bizonyítékalapú Policy-, jogosultság-, tudás- és
képességfejlesztési javaslatot, amelyről a jogosult felhasználó dönt.

Az ALL-is-One saját kezdeményezésre nem írhatja át az alapidentitását. Önképét
a külön review-zott tudással, tapasztalattal és kapcsolati ismerettel
bővítheti; a jogosult felhasználó pedig a lent rögzített hitelesített,
verziózott folyamatban az alapidentitás új változatát is létrehozhatja.

## Alapítási eredetbizonyíték

Az Alkotmány és az alapidentitás nem hétköznapi módosítható rekord. Egy
kiadott ALL-is-One példányban csak egyszeri, jogosult alapítói hitelesítéssel
jöhetnek létre. A keletkezést aláírt hash-bizonyítékkal és a tervezett
blokkláncos/hitelesített változásnaplóban kell dokumentálni. A teljes
eredetbizonyíték előtt az alapítás nem tekinthető aktiválhatónak; aktiválás
után az ALL-is-One önálló átírása tiltott.

Ez jelenleg kötelezően tervezett kiadási kapu, nem kész blokklánc-képesség. A
mostani fejlesztői forrásokat egy későbbi hitelesített genesis/migrációs
eljárásnak kell majd kanonikus alapítási bizonyítékkal ellátnia.

Az aktiválás utáni változtathatatlanság a kanonikus gyökérre és az ALL-is-One
önálló átírására egyaránt vonatkozik. A jogosult felhasználó sem írja át az
eredeti Alapokmányt vagy alapidentitást: új, hitelesített és láthatóan jelölt
derivatívát hozhat létre, miközben az eredeti gyökér változatlanul megmarad.

Minden új derivatívához friss felhasználói hitelesítés, explicit jóváhagyás,
szerző és indoklás, az előző változat megőrzése és hash-kapcsolata, az új
változat aláírt hash-e, valamint blokkláncos/hitelesített változásbejegyzés
szükséges. Az ALL-is-One javasolhat változtatást, de nem aktiválhatja azt a
felhasználó helyett.
