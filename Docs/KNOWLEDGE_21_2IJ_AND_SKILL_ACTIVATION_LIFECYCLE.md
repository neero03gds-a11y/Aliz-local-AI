# KNOWLEDGE 21.2-I/J és tartós Skill activation lifecycle

**Állapot:** technikailag implementált, automatizáltan önellenőrzött
**Személyes elfogadás:** nem történt

## Eredmény

- A Foundation Knowledge katalógus 12 új, magyar–angol fogalommal 62 elemre bővült.
- A Skill Registry JSON-állapota revision-kötötten, atomikusan és `0600` móddal menthető.
- A runtime csak előre regisztrált, exact digesthez és Skill-identitáshoz kötött factoryt fogad el.
- Aktiváláskor a runtime összeállítása megelőzi a tartós commitot, ezért hibás factory nem módosítja a Registryt.
- Rollback csak az exact bizonyított jelenlegi állapotból, az exact előző állapotba történhet.

## Biztonsági határ

Nincs dinamikus import, letöltés, automatikus jogosultságadás vagy önálló aktiválás.
A tárolás önmagában nem authority-forrás. Az owner-, Policy-, validációs és aláírási
bizonyítékokat a korábbi review-lánc adja; a lifecycle csak ennek eredményét fogyasztja.

## Következő kapu

A 21.2 katalógust legalább 80 fogalomig kell bővíteni, majd a teljes release-packot
integritási bizonyítékhoz és a Birth State-hez kell kötni. A Dashboardon végzett
személyes aktiválási és rollback-próba `UT-030` alatt halasztott.
