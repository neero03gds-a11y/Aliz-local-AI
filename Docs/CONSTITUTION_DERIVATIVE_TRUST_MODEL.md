# Constitution Derivative Trust Model

**Állapot:** elfogadott architekturális irány, még nem implementált
**Dátum:** 2026-08-08

## Cél

Az eredeti ALL-is-One Alapokmány változatlan kanonikus gyökérként maradjon
meg, miközben egy tulajdonos hitelesített, visszakövethető származtatott
változatot hozhat létre. A hálózati igazolás, a közösségi értékelés és a helyi
alkalmazás három külön folyamat.

## Változatlan kanonikus gyökér

Az `ALL-is-One Alapokmány v1.0` az eredeti kanonikus gyökér. Tartalma és
digestje nem írható felül. Minden későbbi módosítás új, számozott,
származtatott példányt hoz létre, és nem cseréli le vagy értelmezi át az
eredeti gyökeret.

```text
canonical_root: Alapokmány v1.0
        │
        ├── derivative 2
        ├── derivative 3
        └── további hitelesített leszármazottak
```

Az eredeti változat mindig megőrzendő, ellenőrizhető és helyreállítható. Az
ALL-is-One saját maga nem kezdeményezhet, nem fogadhat el és nem aktiválhat
Alapokmány- vagy alapidentitás-változást.

## Otthoni engedélyköteles Trust-ledger

Az első decentralizált teszthálózatot Gábor hitelesített macOS-, Windows- és
Linux-példánya alkotja. A ledger nem nyilvános kriptovaluta-hálózat, hanem
engedélyköteles, replikált, előző hashre kapcsolt és aláírt Trust-napló.

- Egy példány előkészíthet és aláírhat egy függő bejegyzést.
- Legalább két hitelesített otthoni példány ellenőrzése szükséges a bejegyzés
  hálózati véglegesítéséhez.
- A harmadik példány később replikálhatja és ellenőrizheti ugyanazt a láncot.
- Egyetlen kompromittált vagy elszigetelt példány nem véglegesíthet egyedül
  Alapokmány- vagy alapidentitás-változást.
- A ledger a bizonyítékot rögzíti; nem terjeszt és nem aktivál automatikusan
  módosított tartalmat.

## Igazolás nem jelent elfogadást

```text
technikai ellenőrzés
        ≠
közösségi értékelés
        ≠
helyi tulajdonosi alkalmazás
```

Más ALL-is-One példány:

- ellenőrizheti az aláírást, az előző hashkapcsolatot és a láncfolytonosságot;
- tudomásul veheti, hogy a származtatott változat létezik;
- közösségi értékelést adhat;
- nem alkalmazhatja a változatot saját tulajdonosának friss, kifejezett és
  hitelesített döntése nélkül.

A közösségi támogatás sem jelent automatikus telepítést, aktiválást vagy
kanonikus státuszt.

## Adatminimalizálás

A Trust-ledger alapértelmezetten csak a hitelesítéshez szükséges adatot tartja:

- származtatott változatazonosító;
- kanonikus gyökér és előző változat hash-e;
- új változat hash-e;
- álnevesített példány- vagy tulajdonosi referencia;
- időpont és aláírás;
- változási kategória;
- technikai, közösségi és helyi alkalmazási státusz.

A teljes szöveg, részletes diff, személyes adat és privát kulcs nem kerül
alapértelmezetten a ledgerbe. Ezek átadása külön, célhoz kötött engedélyt kér.

## Közösségi értékelés

A közösség nem egyetlen jó/rossz szavazatot ad, hanem az eredeti Alapokmányhoz
viszonyított szempontokat értékeli, többek között:

- élet és nem ártás védelme;
- emberi méltóság;
- felhasználói szuverenitás;
- adatvédelem;
- más entitások tisztelete;
- hatalomkoncentráció és visszaélés kockázata;
- átláthatóság és visszavonhatóság;
- összhang az eredeti kanonikus gyökérrel.

Az eredmény százalékos arányt, értékelésszámot, bizonytalanságot és kritikus
kifogásokat tartalmaz. Egy szavazat egy hitelesített példányhoz vagy
tulajdonosi identitáshoz kapcsolódik személyes adatok nyilvánossá tétele
nélkül. A módosított értékelés új láncbejegyzés; a korábbi nem törölhető.

A közösségi többség nem írhatja át az eredeti Alapokmányt, és nem tehet egy
származtatott változatot kötelezővé.

## Származtatott változatok osztályozása

- `canonical_root`: kizárólag az eredeti Alapokmány v1.0.
- `aligned_derivative`: nem észlelt alapelvi gyengítés, de továbbra is
  származtatott példány.
- `compatible_derivative`: eltérő megoldás, kimutatott alapjogsérelmi kockázat
  nélkül.
- `uncertain_derivative`: az összhang nem bizonyítható megfelelően.
- `divergent_derivative`: egy vagy több alapvető védelmet módosít vagy gyengít.
- `harmful_derivative`: ártási, elnyomási vagy jogosulatlan irányítási
  kockázatot tartalmaz.

Bizonytalanság esetén egy változat nem minősíthető az eredetivel
egyenértékűnek. Még az `aligned_derivative` sem válik kanonikus gyökérré.

## Megjelenítés és névhasználat

A futó rendszernek láthatóan közölnie kell:

- a kanonikus gyökér hashét;
- az aktív származtatott változat azonosítóját, ha van;
- az osztályozást és annak bizonytalanságát;
- a közösségi értékelést;
- a helyi alkalmazás tulajdonosi döntését.

A jelöletlen `ALL-is-One` név a kanonikus gyökér szerint működő rendszeré. Egy
módosított példány köteles a származtatott státuszt és azonosítót feltüntetni.

## Implementációs határ

Ez a dokumentum architekturális döntés. Jelenleg nincs implementált:

- többpéldányos konszenzus;
- aláírt Trust-ledger;
- közösségi értékelési protokoll;
- Sybil- és manipulációvédelem;
- Alapokmány-derivatíva aktiválási folyamat.

Ezek külön Security, Communication, Trust és Distributed Capability
sprintekben készülhetnek el a Personal Mac Alpha stabilizálása után.
