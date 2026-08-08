# Evidence and User Experience Model

**Állapot:** elfogadott architekturális irány, implementáció tervezett

**Dátum:** 2026-08-08

## Alapelv

Az ALL-is-One saját magát tesztelheti, de az önteszt nem jelent
önhitelesítést vagy felhasználói elfogadást.

```text
önálló tesztelés
        ≠
független hitelesítés
        ≠
személyes elfogadás
```

A szimuláció azt igazolja, hogy a vizsgált programlogika a megadott
feltételekkel lefutott. A felhasználói tapasztalat azt igazolja, hogy a
képesség a valós környezetben ténylegesen elérte vagy nem érte el a célját.

## Bizonyítéktípusok

- `declared_evidence`: dokumentált fejlesztői vagy rendszerállítás.
- `self_test_evidence`: az ALL-is-One által engedélyezetten futtatott belső
  teszt eredménye.
- `independent_test_evidence`: CI vagy másik hitelesített példány eredménye.
- `observed_runtime_evidence`: a tényleges futó környezet mért technikai
  állapota.
- `user_experience_evidence`: a tulajdonos vagy felhasználó közvetlen
  tapasztalata.
- `acceptance_decision`: az arra jogosult felhasználó formális elfogadása vagy
  elutasítása.

Minden bizonyíték forrást, időpontot, build- vagy release-revíziót, hatókört és
ahol lehetséges, feloldható teszt- vagy eseményazonosítót kap.

## Felhasználói tapasztalati elsőbbség

Ha a képesség célja felhasználó által érzékelhető eredmény, a sikeres technikai
teszt nem írhatja felül a felhasználó sikertelen valós tapasztalatát.

Ilyen eredmény például:

- hallható hang;
- érthető válasz;
- ténylegesen megnyílt alkalmazás vagy mappa;
- látható értesítés;
- kezelhető Dashboard;
- megfelelő betűméret és elrendezés;
- a kért művelettel egyező eredmény;
- a mindennapi munkát nem akadályozó jóváhagyási folyamat.

Ezekben a kérdésekben kizárólag automatikus teszt alapján nem adható
`personally_accepted` vagy `release_accepted` állapot.

## Technikai bizonyíték elsőbbsége

Objektív technikai tényt mérhető bizonyíték határoz meg, például:

- futó build és manifest hash;
- digitális aláírás érvényessége;
- processzazonosító;
- teszteset eredménye;
- hálózati interfész állapota;
- integritási manifest egyezése.

A felhasználói visszajelzés itt fontos hibajelzés lehet, de nem cseréli le a
mért technikai értéket. A rendszernek mindkét bizonyítékot meg kell őriznie és
érthetően meg kell mutatnia.

## Bizonyítékütközés

```text
technikai vagy szimulációs teszt sikeres
        +
valós felhasználói próba sikertelen
        ↓
evidence_conflict
        ↓
nem személyesen elfogadott
        ↓
diagnosztika és új próba szükséges
```

Ütközéskor egyik bizonyíték sem törölhető és egyik sem írhatja felül csendben a
másikat. A képességet vissza kell tartani a magasabb érettségi szinttől, amíg
az eltérést nem magyarázták meg és nem tesztelték újra.

## Bizonyítási létra

```text
declared
→ self_tested
→ independently_verified
→ personally_accepted
→ release_accepted
```

Az ALL-is-One önállóan legfeljebb `self_tested` állapothoz készíthet
bizonyítékot. Független ellenőrzést csak külön CI vagy másik hiteles példány,
személyes elfogadást csak jogosult felhasználó, release-elfogadást pedig a
teljes kiadási kapu adhat.

## Két külön státusztengely

A képesség technikai készültsége és bizonyítottsága nem vonható össze egyetlen
`verified` státuszba.

Készültségi tengely:

```text
planned
→ implemented
→ integrated
→ operational
```

Külön végállapot lehet az `unsupported`.

Bizonyítottsági és elfogadási tengely:

```text
declared
→ self_tested
→ independently_verified
→ personally_experienced vagy owner_evidence_acknowledged
→ personally_accepted
→ release_accepted
```

Bármely szinten megjelenhet `evidence_conflict`, amely feloldásig blokkolja a
magasabb elfogadást.

## Kötelező tulajdonosi végső elfogadás

Felhasználó által érzékelhető képességnél közvetlen személyes próba szükséges.
Nem közvetlenül érzékelhető technikai funkciónál a rendszernek érthetően be
kell mutatnia a tesztet, buildet, eredményt, korlátot és független ellenőrzést;
a tulajdonos ezt `owner_evidence_acknowledged` döntéssel ismerheti el.

```text
release_accepted
csak akkor lehetséges, ha
personally_accepted vagy owner_evidence_acknowledged
ÉS
explicit tulajdonosi release-döntés létezik
```

Automatikus vagy kizárólag fejlesztői/CI-alapú végleges release-elfogadás
tiltott.

## Önteszt határa

Az ALL-is-One:

- kiválaszthat előre engedélyezett tesztcsomagot;
- izolált tesztkörnyezetben futtathat alacsony kockázatú próbát;
- gyűjthet logot, hash-t és eredményazonosítót;
- észlelhet regressziót és javasolhat diagnosztikát;
- újratesztelhet a vonatkozó Policy szerint.

Nem minősítheti fel önmagát automatikusan, nem hagyhat jóvá saját release-t,
és nem írhatja felül a felhasználó érzékelhető eredményről adott közvetlen
tapasztalatát.

## Kanonikus személyes elfogadási nyilvántartás

A ténylegesen kipróbált és tulajdonos által elfogadott működést az
`ALL-is-One/Knowledge/SystemDevelopment/Acceptance/` őrzi. A rekord platform-,
build-, forrásrevízió-, téma- és konfiguráció-kötött, nyolc külön tapasztalati
dimenziót kezel, és csak hitelesített tulajdonosi döntéssel válhat
kanonikussá. A rekordok hozzáfűző jellegűek; az új próba nem írja át a régit.

A nyilvántartás szándékosan üres alappal indul. Korábbi beszélgetésből vagy
fejlesztői dokumentumból a rendszer nem következtethet visszamenőleg személyes
elfogadásra.
