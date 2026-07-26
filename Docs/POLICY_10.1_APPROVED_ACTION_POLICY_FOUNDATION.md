# POLICY 10.1 — Approved Action Policy Foundation

**Állapot:** helyi implementáció, ellenőrzésre kész

## Cél

Az Operation Contract által már meghatározott művelettípusokhoz a Core egyetlen,
magyarázható policy-besorolást rendel. A policy nem Integration, nem felhasználói
felület és nem végrehajtó: csak azt mondja meg, hogy egy később regisztrált
művelet milyen alapfeltételeket igényelne.

## Első policy-létra

| Szint | Műveletfajta | Policy-elv | Jelenlegi végrehajtás |
| --- | --- | --- | --- |
| `low` | `reveal`, `open` | helyi, látható művelet; a policy szintjén nem kér új jóváhagyást | a meglévő egyszer használható ApprovedAction-lánc változatlanul érvényes |
| `medium` | `create`, `modify` | aktív helyi ALL-is-One munkamenet és explicit jóváhagyás szükséges | nincs ilyen regisztrált művelet vagy Integration |
| `high` | `delete` | aktív helyi munkamenet, explicit jóváhagyás, owner szerep és `HIGH` assurance szükséges | nincs ilyen regisztrált művelet vagy Integration |

## Határok

- Az alacsony szintű policy **nem** ad közvetlen végrehajtási jogot. A jelenlegi
  Finder- és VS Code-műveletek továbbra is pontos Core-javaslatból és egyszer
  használható ApprovedActionből jutnak az Integrationhöz.
- A közepes és magas szint csak előre rögzített szabály. Nem nyit shellt, nem
  ír fájlt, nem töröl, nem módosít jogosultságot és nem kezel hitelesítőadatot.
- Ismeretlen vagy még nem regisztrált Operation Kind nem kap hallgatólagos
  policy-jogot. Ahhoz előbb új Operation Contract, kockázati vizsgálat, teszt
  és jóváhagyott fejlesztési sprint kell.
- A policy nem helyettesíti a platform-hitelesítést: a `HIGH` assurance jövőbeli
  platformnatív megerősítési határ, nem jelszó- vagy biometrikusadat-tárolás.

## Ellenőrzés

- célzott `OperationPolicyEvaluator` tesztek: low / medium / high / ismeretlen
  műveletfajta;
- meglévő macOS Action Review teszt: javaslat, ApprovedAction és látható Finder
  végrehajtás változatlanul sikeres;
- Python fordításellenőrzés a módosított Core-modulokra.

## Következő, külön munka

Egy későbbi Integration vagy Skill csak akkor kaphat létrehozó, módosító vagy
törlő műveletet, ha a pontos Operation Contract, a célalak, a felhasználói
felület, a visszavonhatóság, az audit és a platform-hitelesítési követelmény
együtt elkészült.
