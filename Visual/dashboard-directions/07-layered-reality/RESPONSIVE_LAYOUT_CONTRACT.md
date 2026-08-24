# Layered Reality — reszponzív elrendezési szerződés

**Állapot:** kanonikus prototípus-szerződés<br>
**Érvényes nézet:** `Prototype/checkpoints/01-background/`

## Elfogadott alapállapot — 2026-08-24

Ez a nézet a további Dashboard-munka kötelező vizuális alapja. Új elem csak
erre rétegezhető; elfogadott geometria nem kalibrálható újra mellékhatásként.

Különösen rögzített a nagy chat harmadik energiaállapota:

- a kis chat eltűnik, amikor a nagy chat megnyílik;
- a megvilágított rácscella a képernyő bal alsó sarkához kötött fix
  rácshorgonyból számolódik (`220 px` balról, `50 px` alulról);
- a rácscella és a felfelé nyíló fénykürtő nem lóghat a nagy chatablak mögé;
- a cella és a nagy chat bal széle között látható szabad tér marad;
- a chat vagy a képernyő későbbi méretváltozása nem választhat másik
  rácscellát.

A rácsháló cellamérete fix: a vízszintes rácsköz `50 px`, a haránt rácsköz
`62 px`. A háló a dashboard bal alsó sarkához rögzül; átméretezéskor csak a
látható kivágás és a jobb oldali kiterjedés változik, a rács nem skálázódik és
nem vándorol. A ködös maszkolás továbbra is az alsó képernyőharmadra korlátozza
a hangsúlyos rácsterületet. Az elfogadott állapot módosítása új, közvetlen
vizuális jóváhagyást igényel.

Új fénycella kiválasztásakor a cella pulzálás nélkül, egyszeri lágy cián
átmenettel világosodik fel. Csak a cella megérkezése után indul a fénykürtő,
amely alulról felfelé épül fel. Eltűnéskor a sorrend megfordul: a kürtő felülről
lefelé visszahúzódik, majd a cella halványul el. Az animáció nem ismétlődik, ha
az újraszámítás ugyanazt a cellát választja, és a csökkentett mozgást kérő
rendszerbeállítás kikapcsolja.

A mindenkori világító cella képernyőn mért mértani középpontjából függőleges
Y-tengely vetül felfelé. A tengely és a rendelkezésre álló munkatér függőleges
középvonala által kijelölt pontot egy kis arany-sárga, ködös aurájú jelölő
mutatja. Nagy chatnél ugyanez a szabály a bal oldalon megmaradó keskeny
munkasáv cellaközepéből indul; a jelölő Y-helye a főmenü alsó széle és a
fénycella közepe között megmaradó szabad függőleges sáv felezőpontja.

A cellaközépből a jelölőpontig `1 px` vastag arany-sárga lézersugár vezet,
finom ciánkék aurával. A sugár a cellából indulva alulról felfelé rajzolódik
ki, és csak a cél elérésekor gyújtja meg a `3 px` méretű arany pontot. Az alsó
vége a cella mértani közepén túl, a legmélyebb képernyő felőli széltől `5 px`
belső margóig nyúlik, így az aura nem lóghat túl a cellán.
A stabil sugáron `2,8 s` periódusú, lágy arany-cián futófény halad a cellától
a pont felé. Ez nem változtatja a sugár vagy a pont alapfényét; csak egy finom
energiaimpulzust vezet végig rajta.
A lézer célba érkezése után a `3 px`-es arany pont külön, `2,6 s` periódusú
lágy fény- és méretpulzálást kap. A sugár alapfénye ettől stabil marad.

A pont körül két koncentrikus részecskegömb helyezkedik el. A `40 px` sugarú
belső gömb arany-sárga, a `68 px` sugarú külső gömb ciánkék. Mindkettőn negyvennyolc
pentagon helyezkedik el a gömbfelület térbeli érintősíkjain. Mindegyik pentagon
mind az öt élét nyolc pont rajzolja ki, így gömbhéjanként `1920` darab `1 px`-es
részecske látható. A pentagonok felületi kiterjedése összeérő, közös élű
gömbhéjhatást képez. A két héj nagyon lassan, eltérő irányban forog, csökkentett
mozgás beállításnál pedig statikus marad.
Az egyes pentagonpontok eltérő fázisú, lágy pulzálást és `3–4 px` közötti aurát
kapnak. A központi pontból `1 px` vastag fénynyalábok futnak a gömbhéjak
felületi pontjainak pontosan húsz százalékához. A kiválasztás `1,8 s`-onként
pszeudovéletlenül vált, a régi kapcsolatok kifakulnak, az újak felerősödnek.
A központi pont, az aktív fénynyalábok és kizárólag az általuk elért felületi
pontok közös, `2,6 s` periódusú főpulzust követnek. A nyaláb nélküli
pentagonpontok stabil fényűek, nem pulzálnak és nem kapják meg a `3–4 px`-es
aktív aurát.
Mindkét gömbhéjon külön, ár-apály jellegű radiális hullám fut végig. A külső
héj kitérése legfeljebb `3,2 px`, a belsőé `2,2 px`. A hullám terjedési iránya
`6,4 s`-os szakaszokban pszeudovéletlenül változik, a régi és az új irány között
folyamatos simított átmenettel; a két gömb ellentétes forgása ettől változatlan.
A teljes megjelenési lánc sorrendje kötött: a cella felvillan, a fénykürtő alulról
felépül, a függőleges lézer eléri a célpontot, megjelenik a központi arany pont,
majd annak első `2,6 s`-os pulzuskezdetéből `0,9 s` alatt kibomlik a két gömbhéj.
Eltűnéskor ugyanez szigorúan fordítva fut: a gömb `0,7 s` alatt visszahúzódik a
pontba, majd sorban eltűnik a pont, a lézer, a kürtő és végül a cellafény.
A visszatérési lánc az új középső ablak fölötti átmeneti rétegen fut, ezért az
ablak nem takarhatja el. Eltűnés közben a lézer futófénye leáll. A központi pont
és a gömb helykoordinátái nem interpolálódnak: új cellánál eltűnnek, majd az új
helyen születnek meg, így sem felvillanó köztes állapot, sem vándorlás nem lehet.
Az állapotsáv nyitása vagy zárása, illetve a kompakt és a nagy chat közötti
váltás nem indulhat el a visszatérési lánccal párhuzamosan. A jelenlegi
elrendezés `2,92 s`-ig rögzített marad; előbb teljesen visszatér a gömb, a pont,
a lézer, a kürtő és a cellafény, majd történik meg az elrendezésváltás. Az új
helyen ezután külön megszületési lánc indul.

## Alapelv

A Dashboard elemei nem különálló képernyő-koordinátákat használnak. A helyük a
képernyő széleihez és egymáshoz kötött horgonyokból következik. Emiatt a teljes
szélesség- és magasságtartomány folytonos; a referenciafelbontások csak
ellenőrzési pontok.

## Kötelező geometriai szabályok

1. A kompakt chat és a jobb oldali Állapot-sáv alsó éle mindig ugyanazon a
   `--layout-bottom` alapvonalon áll.
2. A jobb oldali almenü-kazetták az Állapot-sáv `top`, `right`, `bottom` és
   `width` horgonyát öröklik.
3. A központi munkatér bal széle a főmenü állapotából, jobb széle az
   Állapot-sávból és a látható kazettapakli szélességéből következik.
4. Nyitott Állapot-sávnál a munkatér nem nyúlhat a kazettapakli alá.
5. Összecsukott Állapot-sávnál a munkatér a kazettapaklival együtt jobbra
   tágulhat.
6. A kompakt chat a főmenü alatt kezdődik, és a közös alsó alapvonalig nő.
7. A nagy chat és az almenüablakok ugyanazt a központi munkatér-horgonyt
   használják.
8. `899 px` szélesség alatt a főmenü és az Állapot-sáv első megjelenéskor
   összecsukódik; kézzel továbbra is kinyitható.
9. `720 px` szélesség alatt a háttér-kazettapakli elrejtődik, hogy a chat és a
   központi munkatér ne fedje egymást.
10. Nagy chat nélkül a fénycella függőleges célpontja a képernyő alsó
    harmadában lévő, mindig látható rácssáv közepe.
    Vízszintes célpontja a két oldali felület között megmaradó rácsrész közepe.
    A rendszer mindig az ehhez legközelebbi teljes rácscellát választja.

## Képernyőosztályok

| Osztály | Szélesség | Alapértelmezett viselkedés |
| --- | ---: | --- |
| Tágas | `1440 px` vagy több | teljes főmenü, teljes kazettapakli és Állapot-sáv |
| Referencia | `1051–1439 px` | az elfogadott MacBook-elrendezés változatlan geometriája |
| Kompakt | `900–1050 px` | kisebb margók, keskenyebb oldalelemek és kazettalépés |
| Keskeny | `721–899 px` | induláskor csukott két oldalsáv, teljes központi munkatér |
| Minimum | `480–720 px` | csukott oldalsávok, rejtett háttér-kazettapakli |

## Magassági osztályok

| Osztály | Magasság | Elrendezés |
| --- | ---: | --- |
| Normál | `700 px` vagy több | referencia főmenü- és chatmagasság |
| Alacsony | `580–699 px` | rövidebb főmenü, feljebb kezdődő chat és Állapot-sáv |
| Minimum | `480–579 px` | minimális biztonságos margók és 150 px-es chatmagasság |

## Referencia-viewportok

A következő viewportokat minden elfogadott geometriai módosítás után ellenőrizni
kell:

- `1512 × 900` — 14 hüvelykes MacBook-osztály;
- `1728 × 1000` — 16 hüvelykes MacBook-osztály;
- `1920 × 1080` — Full HD külső kijelző;
- `2560 × 1440` — 2K külső kijelző;
- `3840 × 2160` — 4K külső kijelző;
- `1024 × 700` — kompakt/minimális asztali nézet.

## Elfogadási invariánsok

- nyitott Állapot-sávnál a chat–Állapot alsó eltérés: `0 px`;
- csukott Állapot-sávnál a kazetta teljes teste a rács síkját követő, kanonikus
  `18 px`-es függőleges eltolást kap;
- egyik fő felület sem lóghat ki a viewportból;
- a nyitott központi ablak szélessége és magassága pozitív;
- a központi ablak nem fedheti a nyitott Állapot-sávot;
- az öt látható főmenüpont és a két nyíl nem vágható le;
- a görgethető tartalom saját felületén belül marad;
- a jelenlegi referenciaosztály vizuális arányai nem változhatnak külön
  elfogadás nélkül.

Az elrendezési horgonyok statikus regressziós ellenőrzése:

```bash
node --test Prototype/tests/responsive-layout-contract.test.mjs
```
