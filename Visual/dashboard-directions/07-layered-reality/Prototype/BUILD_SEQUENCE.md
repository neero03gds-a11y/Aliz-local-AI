# Layered Reality — lépésenkénti építési sorrend

## Kötelező munkaszabály

Egy iteráció csak egy vizuális vagy interakciós problémát oldhat meg. A következő
iteráció csak akkor kezdhető el, ha az előző állapot képernyőképen ellenőrzött.
Nem kerülhet be egyszerre új elrendezés, új animáció és új működési logika.

## 1. Statikus desktop-geometria

- sötét, enyhén rácsozott középső tér;
- keret nélküli, egyetlen függőleges vonalból épülő bal navigáció;
- rögzített jobb oldali Inspector;
- középső munkaterület üresen marad;
- a kommunikációs sáv saját, alsó biztonságos zónát kap;
- nincsenek kazettalapok, nincs interakció és nincs segítő szöveg.

**Elfogadási kérdés:** az üres munkatér nyugodt, arányos, és semmi nem lóghat
egymásra.

## 2. Jobb oldali kazetták — csak álló helyzet

- az Inspector mögül kizárólag lépcsőzetes, keskeny lapszélek látszanak;
- a felirat betűi egymás alatt, vízszintesen olvashatók;
- a lapok nem fedik a chatet, a bal navigációt vagy a középső munkateret;
- még nincs görgetés, megnyitás vagy animáció.

## 3. Bal oldali főmenü

- a teljes menü függőlegesen görgethető;
- az aktív pont arany, minden más cián;
- kattintásra csak a hozzá tartozó kazettacsoport cserélődik;
- nincs kártyás menüdoboz és nincs vágott szöveg.

## 4. Kazetta-körforgás

- egérgörgő és billentyűzet végtelen, ciklikus lapváltást ad;
- mindig az első, kiemelt fül a következő megnyitható lap;
- a forgatás nem módosít meglévő középső ablakot.

## 5. Középre nyíló sík munkalap

- kazettára kattintáskor a megfelelő lap síkban, középen jelenik meg;
- bezárás, fókusz, mozgatás, átméretezés, bal/jobb csempézés;
- több ablak egymás fölött, stabil fókuszsorrenddel;
- egyetlen ablak sem fedheti a két oldalsávot vagy a chat biztonsági zónáját.

## 6. Kommunikáció

- csak a három módikon, a szövegmező, a küldés és az összecsukás látható;
- nincsenek felesleges címek, instrukciók vagy placeholder-szöveg;
- az előzmény felfelé nő a középső munkazónán belül;
- az írás, diktálás és beszélgetés funkcionális bekötése külön, későbbi lépés.

## 7. Finomítás és működés

- fókusz, billentyűzet, reduced-motion, 130%-os betűméret;
- csak ekkor animáció: `transform` és `opacity`;
- csak személyes vizuális elfogadás után Dashboard Shell/Core Gateway-bekötés.

## Jelenlegi állapot

`1. Statikus desktop-geometria` — következő végrehajtási lépés.
