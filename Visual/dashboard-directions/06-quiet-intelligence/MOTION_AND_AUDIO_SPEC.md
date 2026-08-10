# Quiet Intelligence — mozgás- és hangreakciós szerződés

## Alapelv

A mozgás nem díszítés, hanem rendszerállapot. Nyugalomban a felület nem
követel figyelmet. Aktivitáskor a fény vezeti a tekintetet, miközben a
védjegyforma sziluettje változatlan marad.

## Védjegyforma

Az alapgeometria minden állapotban azonos. A megengedett változók:

- emisszió intenzitása és színe;
- peremfény futási iránya;
- belső fénytörés eltolása;
- legfeljebb 4,5%-os lokális alakdeformáció beszédnél;
- méret és képernyőpozíció a reszponzív elrendezés szerint.

Nem megengedett:

- más sziluettre morfolás;
- folyamatos öncélú forgás;
- gyors, ismétlődő pulzálás;
- a csúcs, a hosszú sötét ív vagy a cián él eltüntetése;
- külön asset használata az egyes állapotokhoz.

## Állapotgép

```text
idle
  ├── listening
  │     ├── dictating
  │     └── conversation
  ├── processing
  ├── warning
  └── locked

dictating / conversation
  └── processing
         └── speaking
                └── idle vagy listening
```

| Állapot | Mozgás | Fény | Hangkapcsolat |
| --- | --- | --- | --- |
| `idle` | 7,2 másodperces alig látható légzés | elefántcsont, gyenge cián él | nincs |
| `listening` | finom fényébredés | cián a felhasználó felőli élen | bemeneti jelenlét |
| `dictating` | mikrorefrakció | cián–fehér | amplitúdó + 8 frekvenciasáv |
| `processing` | befelé haladó fény | meleg arany | nincs közvetlen hangvezérlés |
| `speaking` | lokális élhullám | elefántcsont–arany | kimeneti hang amplitúdója |
| `warning` | egyetlen lassú figyelemhullám | borostyán | opcionális rövid jelzés |
| `locked` | közel álló forma | arany-vörös él, szürke anyag | nincs |

## Hangfeldolgozás

1. A bemenet zajkaput kap (`0.035` kiinduló érték).
2. Az amplitúdó exponenciálisan simított (`0.82`).
3. Nyolc frekvenciasáv vezérli a helyi mikrorefrakciókat.
4. Attack: 55 ms; release: 240 ms.
5. A forma legnagyobb lokális eltérése az alapméret 4,5%-a.
6. Beszédszünetben a forma folyamatosan, ugrás nélkül tér vissza.
7. A hang nem mozgathatja el a teljes kompozíciót és nem torzíthatja a
   szöveget.

## Munkafelületek

- Megnyitáskor a fény a kiváltó szövegből vagy motívumból indul.
- A részletréteg 460 ms alatt válik olvashatóvá.
- Összecsukáskor a munkafelület 520 ms alatt vékony peremfénnyé rendeződik.
- Több aktív összecsukott felület külön fényrésként marad látható.
- A fényrés nem pulzál állandóan; csak állapotváltozáskor vagy rámutatáskor.

## Widget

- Nyugalomban csak lassú peremfény-légzés.
- Rámutatáskor 180 ms alatt jelennek meg a vezérlők.
- A chat egy sorból lefelé nő; a védjegyforma nem skálázódik vele együtt.
- Oldalra csukáskor a forma fényréssé tömörül, majd csak a visszanyíl marad.
- A beszédpanel és minden lebegő vezérlő együtt csukódik el.

## Desktop mozgásadaptáció

- Nagy desktop nézeten teljes fénytörési út és részletgazdagság használható.
- Közepes és minimum desktop ablakban ritkulnak a párhuzamos fényrétegek.
- Mobil- és tablet-Dashboard nem része ennek a szerződésnek.
- Háttérbe került vagy nem látható felület animációja szünetel.
- `prefers-reduced-motion` esetén nincs geometriai deformáció; kizárólag
  fényerő- és színváltozás marad.

## Teljesítmény

- A hangreakció renderciklusa nem okozhat React állapotfrissítést minden
  képkockán; shader uniform, Web Audio adat vagy elkülönített renderhurok
  használatos.
- Cél: stabil 60 fps a támogatott nagy, közepes és minimum desktop
  kompozícióban.
- Inaktív ablakban és háttérfülön az animáció szünetel.
- Az effekt részletessége eszközprofil alapján csökkenthető, de a sziluett és
  az állapotjelentés nem változhat.
