# KNOWLEDGE 21.2-G/H és SKILLS 7.16 Registry/Rollback

## Foundation Knowledge

A G/H pack további 12 magyar–angol fogalommal 50 elemre bővíti a review-zott
katalógust. A teljes `21.2` követelmény továbbra is részleges (`50/80–150`).

## SKILLS 7.16

Egy aktív Skill outcome-jából csak digest-kötött revision proposal készülhet:

- `patch` explicit változáskulcsokkal;
- `rollback` változtatási payload nélkül;
- `retire` külön review-ra;
- `no_change` dokumentált eredményként.

Egyik sem alkalmazódik automatikusan.

## Registry-tranzakció

Az engedélyezett proposal Registrybe emelése:

- exact proposal ID és SHA-256 digest;
- `APPROVE` döntés;
- optimista expected-revision kapu;
- egyszer használható authorization ID;
- immutable előtte/utána állapot.

## Rollback proof

A rollback az exact tranzakció előtti bejegyzést vagy annak bizonyított hiányát
állítja vissza. Ha a jelenlegi digest időközben megváltozott, a művelet
fail-closed; idegen bejegyzést nem töröl és nem ír felül.

A jelenlegi csomag még nem perzisztálja a Registryt és nem tölti be a Skillt a
runtime-ba. Ezek külön integrációs sprintben, atomikus storage- és runtime-
kapukkal készülnek.
