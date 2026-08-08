# Digital Ocean — mozgás- és hangreakciós szerződés

## Alapelv

A vízmozgás rendszerállapot, nem háttérdekoráció. A kompozíció, a feliratok és
a munkafelületek helye hang hatására nem mozdulhat el. Csak a helyi áramlat,
rétegvonal, fénytörés és hullám reagálhat.

## Állapotgép

```text
idle
  ├── listening
  │     ├── dictating
  │     └── conversation
  ├── processing
  ├── warning
  └── locked

dictating / conversation → processing → speaking → idle vagy listening
```

| Állapot | Áramlás | Fény és szín | Hangkapcsolat |
| --- | --- | --- | --- |
| `idle` | 16 s-os, alig látható köráram | mély cián, halk elefántcsont mag | nincs |
| `listening` | egy befelé tartó hullám | fókuszált cián | bemeneti jelenlét |
| `dictating` | apró koncentrikus fodrok | cián–fehér fénytörés | amplitúdó + 8 sáv |
| `processing` | adatáram a kiváltó szigettől a Core felé | ciánból meleg elefántcsontba | nincs közvetlen hangvezérlés |
| `speaking` | kifelé futó, simított hullámok | elefántcsont–cián kausztika | kimeneti amplitúdó + 8 sáv |
| `warning` | egyetlen lokális zavar | visszafogott arany | opcionális jelzőhang |
| `locked` | minden normál áramlat megáll | arany-vörös perem, sötét mag | nincs |

## Hangfeldolgozás

1. Zajkapu kiinduló értéke `0.035`.
2. Exponenciális simítás `0.84`.
3. Attack `60 ms`, release `260 ms`.
4. Nyolc frekvenciasáv vezérli a lokális fodrokat és fénytörést.
5. A legnagyobb helyi geometriai eltérés az alapméret `3,8%`-a.
6. A fénykausztika legnagyobb erősítése `1,42×`.
7. Beszédszünetben a víz ugrás nélkül tér vissza.
8. Hangadat nem kerül React state-be képkockánként; shader uniform vagy külön
   renderhurok használatos.

## Interakciók

- Rámutatáskor egyetlen, `880 ms`-os hullám fut ki az érintett szigeten.
- A sziget legfeljebb `1,8%`-kal emelkedik ki; nem ugrik és nem lebeg.
- Kattintáskor a kamera lassan stabilizál, majd a részletfelület `480 ms`
  alatt válik olvashatóvá.
- Bezáráskor a részletfelület `540 ms` alatt visszaolvad a rétegekbe.
- Az összecsukott munkafelület vékony oldalsó áramlatrésként marad meg.
- Az áramlatrés csak eseménynél és rámutatáskor erősödik fel.

## Widget

- Nyugalomban csak a belső mag és egy nagyon lassú köráram látható.
- A vezérlők rámutatásra vagy billentyűzetes fókuszra `180 ms` alatt jelennek
  meg.
- Beszédnél csak a Widget vízrétege és fénytörése reagál; a mérete nem.
- A kommunikációs sáv lefelé bővül, a motívum nem skálázódik vele.
- Oldalra csukáskor a motívum egy mozgó cián áramlatréssé rendeződik.

## Teljesítmény és akadálymentesség

- Asztali cél: stabil 60 fps.
- Nem látható vagy háttérbe került jelenet animációja szünetel.
- A részletesség csökkenthető, de az állapotjelentés és a színkód nem.
- `prefers-reduced-motion` esetén nincs geometriai fodrozódás: szín-, fény- és
  opacitásváltozás marad.
- A villódzás tiltott; gyors fényváltozás nem lehet ismétlődő.
