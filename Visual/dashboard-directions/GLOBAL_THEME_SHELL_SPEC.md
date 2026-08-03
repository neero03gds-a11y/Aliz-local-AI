# ALL-is-One Dashboard — közös témakeret
Ez a szerződés minden Dashboard-témára érvényes. A témák eltérő vizuális
világot és navigációs metaforát használhatnak, de az alapinformációk,
elérhetőség és működési jelentés azonos marad.

## Állandó, hasznos információk

Minden teljes Dashboard-nézetben jelenjen meg, a téma stílusához igazítva:

- ALL-is-One név és aktuális nézet/téma;
- pontos idő;
- dátum és nap;
- hely;
- aktuális hőmérséklet és rövid időjárási állapot;
- helyi, LAN- és Wi-Fi-kapcsolat állapota;
- tulajdonos neve és munkamenetállapota;
- Widget-váltás;
- platformhoz igazított ablakkezelés.

Ezek nem kötelezően egy hagyományos, keretezett fejlécben jelennek meg. A téma
határozza meg, hogy fényként, térbeli jelként, vonalként, rétegként vagy más
eredeti formában illeszkednek a kompozícióba.

## Információból munkafelület

Minden állandó információ egyben belépési pont a hozzá tartozó funkcióhoz:

| Információ | Kattintásra megnyíló felület |
| --- | --- |
| Óra | óra, időzóna, ébresztés, időzítő és időbeállítások |
| Dátum | naptár, események, emlékeztetők és idővonal |
| Hely | helyadat, helyi környezet és adatkezelési engedélyek |
| Hőmérséklet/időjárás | jelenlegi időjárás, előrejelzés és riasztások |
| Kapcsolat | LAN, Wi-Fi, VPN, távoli elérés és adatút |
| Tulajdonos | profil, identitás, bizalom, munkamenet és eszközfolytonosság |
| Téma/nézet | nézetválasztó és vizuális személyre szabás |
| Widget | Dashboard visszacsukása kompakt Widget-nézetbe |
| Állapotjelzés | kapcsolódó rendszer- vagy figyelmeztetési részletek |

A megnyíló felület lebegő vagy témába ágyazott munkafelület. Nem navigálja el a
felhasználót a fő vizuális világból.

## Interakciós visszajelzés

- Kurzor közelében az információ a téma saját módján jelzi, hogy interaktív.
- A jelzés lehet fényvillanás, fénytörés, hullám, energiaáram, konstellációs
  pont, térbeli ajtófény vagy más, az adott témához illő reakció.
- A jelzés nem takarhatja el az információt és nem változtathatja meg váratlanul
  az elrendezést.
- Billentyűzettel ugyanaz a funkció fókuszálható és elérhető.
- A rövid felirat vagy súgó csak fókusz/kurzor esetén jelenik meg.

## Ablakok és tiszta vizuális világ

- Minden részletes munkafelület visszacsukható.
- A becsukott, de aktív ablakot a képernyő szélén a téma nyelvén megjelenő
  visszafogott jel mutatja.
- Kurzor vagy fókusz hatására a jel megnevezi az ablakot; kattintásra ugyanonnan
  nyílik vissza.
- Több aktív ablak szabadon rendezhető, méretezhető és külön visszacsukható.
- A lebegő ablakok takarhatják a vizuális világot, de bezárásuk után annak tiszta
  alapállapota teljesen visszaáll.
- Az állapotjelentés közös: cián = aktív/adat, arany = figyelmet vár, smaragd =
  kész/igazolt, vörös = hiba/veszély.

## Adat- és jogosultsági szabály

- Az idő, dátum, hely, időjárás és kapcsolat adatait a Platform Adapter adja.
- A Dashboard csak megjeleníti az adatot és felhasználói szándékot küld.
- Helyadat, hálózati részletek vagy külső szolgáltatás használata látható
  adatúttal és szükség esetén engedélykéréssel történik.
- Rendszermódosítást továbbra is kizárólag a Core dönthet el és hajthat végre.

## Reszponzív szabály

A közös információk jelentése minden platformon azonos, de elrendezésük a
látható tartományhoz igazodik. Kisebb felületen a másodlagos részletek egyetlen
interaktív állapotjelbe sűríthetők; az óra, kapcsolat, tulajdonos és kommunikáció
elérhetősége nem veszhet el.
