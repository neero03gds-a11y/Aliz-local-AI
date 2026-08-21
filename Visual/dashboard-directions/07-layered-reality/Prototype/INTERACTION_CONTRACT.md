# Layered Reality – Interaction Contract v1

**Állapot:** helyi, vizuális prototípus-szerződés.
**Határ:** nem Core-, Gateway-, platform- vagy Provider-szerződés. Nem ír elő
végrehajtási jogosultságot és nem állít élő rendszeradatot.

## 1. Cél

Az ALL-is-One kezelőfelülete nyugodt, folyamatos munkatér. Nem magyarázza a
felhasználónak a nyilvánvaló vezérlőket, nem tölti ki állandó kártyákkal a
képernyőt, és nem tesz egyetlen nézetbe minden rendszeradatot.

```text
bal oldali mélységi navigáció
        →
jobb oldali, végtelen kazetta-körforgás
        →
középre megnyíló sík munkalap
        →
alul folyamatosan elérhető kommunikáció
```

## 2. Fix felületi zónák

| Zóna | Rendeltetés | Nem lehet benne |
| --- | --- | --- |
| Bal oldal | fő rendszerterületek, mélységi idővonal | kártyás adminmenü |
| Közép | aktuális munka, megnyitott lapok | állandó promóciós vagy súgószöveg |
| Jobb oldal | rövid állapot, tulajdonos, biztonság, személyre szabás | teljes munkalap vagy részletes adatlista |
| Jobb sáv mögött | az aktív főterület kazettalapjai | hagyományos véges görgetőlista |
| Alul | kommunikáció | ráfedés a kazettákra vagy az aktív munkalapra |

## 3. Állapotmodell

```text
DashboardState
├── selectedAreaId: fő rendszerterület azonosítója
├── cassetteOrder: az adott terület ciklikus lapsorrendje
├── openWindows: megnyitott munkalapok, stabil lapazonosítóval
├── activeWindowId: előtérben lévő munkalap
├── windowLayout: pozíció, méret, csempézési állapot
├── communicationMode: írás | diktálás | beszélgetés
└── railState: összevont, rövid állapotadatok
```

Minden munkalapnak stabil azonosítója van. A lapsorrend forgatása nem törölheti
sem a megnyitott lapot, sem annak ideiglenes helyi állapotát.

## 4. Bal oldali mélységi navigáció

- Egyetlen függőleges vonal, pontok, ikonok és hozzájuk rögzített feliratok.
- Nincs külső kártyakeret, blokkos háttér vagy önálló „menüdoboz”.
- Az aktív területet az arany pont és az arany ikonjelölés mutatja.
- A teljes területlista folyamatosan görgethető; a vonal és a pontok nem
  szakadhatnak meg görgetéskor.
- Területválasztáskor csak a kazettakör tartalma cserélődik. A középen már
  megnyitott munkalapok megmaradnak.

## 5. Kazetta-körforgás

- A kazetták az Inspector mögött helyezkednek el.
- A jobb oldali sávból kizárólag keskeny, lépcsőzetesen eltolt bal élük látszik.
- A név betűi álló oszlopban jelennek meg: a betűk önmagukban vízszintesen
  olvashatók, nem 90 fokkal elforgatott szövegként.
- A körforgás végtelen: előre léptetésnél az első lap a sor végére kerül;
  visszaléptetésnél az utolsó kerül előre.
- Beviteli módok: egérgörgő, billentyűzetes bal/jobb vagy fel/le irány, illetve
  a látható kazettafül kiválasztása.
- A kazetta nem részletes tartalom-előnézet; csak tájékozódási és megnyitási
  felület.

## 6. Munkalap-kezelő

- Kazettára kattintás a hozzá tartozó munkalapot síkban, középre nyitja.
- A munkalap fókuszba hozható, bezárható, húzható, átméretezhető és kétoldali
  csempére rendezhető.
- Több munkalap esetén a megnyitási alaphelyzet lépcsőzetes, de az aktív lap
  előtérbe kerül.
- A fókusznézet az adott lapot a középső munkazónára korlátozza; nem fedheti le
  a bal navigációt, a jobb Inspectort vagy a kommunikációs sávot.
- Bezáráskor a billentyűzetes fókusz a korábban aktív lapra, vagy annak
  hiányában a megnyitó kazettára tér vissza.

## 7. Kommunikációs sáv

- Az alsó sáv a bal és jobb oldali rail közötti középső területhez tartozik.
- Nincs vizuális oktatószöveg, állandó placeholder vagy nagyméretű cím.
- Csak módikonok, beviteli mező és küldésvezérlő jelenik meg; a képernyőolvasó
  számára külön, láthatatlan címkékkel.
- Az előzmények felfelé nőnek a kijelölt biztonságos munkazónán belül.
- A sáv növekedése soha nem fedhet kazettát, Inspectort vagy megnyitott
  munkalapot; szükség esetén a középső munkalap munkaterülete zsugorodik.

## 8. Inspector

Az Inspector mindig rövid, olvasható állapotot mutat:

- rendszer: CPU, memória, tárhely;
- kapcsolat és energia;
- aktuális tulajdonosi munkamenet;
- biztonsági összegzés;
- személyre szabás gyorskapui.

Részletes adatok külön munkalapon nyílnak. Az Inspector nem válhat teljes
beállítási vagy adminisztrációs oldallá.

## 9. Kötelező használhatósági és hozzáférhetőségi szabályok

- Minden vizuális állapot billentyűzetről elérhető.
- Minden ikon kap hozzáférhető nevet.
- A fókusz mindig látható, a fókuszsorrend követi a valós munkasorrendet.
- A mozgás `prefers-reduced-motion` esetén azonnali vagy erősen rövidített.
- A feliratok nem fedhetik egymást és nem vághatók le 130%-os szövegméretnél.
- Az animációk csak `transform` és `opacity` értékeket módosítanak.

## 10. Elfogadási kapuk

| Kapu | Bizonyíték |
| --- | --- |
| Üres állapot | csendes közép, nem jelenik meg oktatószöveg |
| Navigáció | minden főterület görgetéssel elérhető, nincs levágott elem |
| Kazetta | végtelen előre/hátra körforgás, nincs lista vége |
| Kazetta → lap | kattintásra a megfelelő sík munkalap nyílik középre |
| Több ablak | fókusz, áthelyezés, átméretezés, csempézés működik |
| Kommunikáció | nem takar ki lapot vagy kazettát, és felfelé nő |
| Hozzáférhetőség | billentyűzet, fókusz, csökkentett mozgás ellenőrizve |

## 11. Következő implementációs sorrend

1. A jelenlegi statikus prototípus geometriájának egyezése a szerződéssel.
2. A kazettakör és a munkalap-állapot elkülönítése stabil azonosítókkal.
3. A chat-előzmény biztonságos, felfelé növő munkazónája.
4. A billentyűzetes és reduced-motion viselkedés.
5. Csak ezután a valódi Dashboard Shell- és Gateway-szerződések bekötése.
