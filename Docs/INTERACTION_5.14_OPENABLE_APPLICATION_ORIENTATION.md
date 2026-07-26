# INTERACTION 5.14 — Openable Application Orientation

## Cél

Az ALL-is-One válaszoljon a természetes kérdésre, például:

> Milyen alkalmazásokat tudsz megnyitni?

## Működés

```text
Kérdés
→ determinisztikus Core Query Routing
→ Core.describe_known_applications()
→ Platform Discoveryből származó alkalmazásnevek
→ emberi, helyi válasz
```

## Határok

- Nincs AI-kérés, provider-adatküldés vagy memóriahasználat.
- A válasz csak alkalmazásneveket tartalmaz, útvonalat nem.
- A lista nem indít el alkalmazást és nem ad ApprovedActiont.
- A megnyitáshoz továbbra is külön, explicit kérés kell, amely az
  `INTERACTION 5.13` Core-javaslat és jóváhagyási láncán fut.

## Ellenőrzés

`test_user_interaction.py` ellenőrzi, hogy a lista Core-owned útvonalon,
AI-hívás nélkül érkezik, és csak a felismert alkalmazásneveket közli.
