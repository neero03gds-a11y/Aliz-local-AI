# CORE 3.10 — Canonical Intent Foundation

## Cél

Az ALL-is-One a hétköznapi szöveg, későbbi hangátirat vagy kijelölt AI-provider
válaszát ne közvetlen parancsként kezelje. A Core azt egy szűk, egységes
`CanonicalIntent` objektummá normalizálja, amely a kívánt eredményt írja le,
de önmagában semmit nem tehet.

```text
szöveg / hangátirat
        ↓
determinista értelmezés vagy provider-jelölt
        ↓
CanonicalIntent (Core)
        ↓
Platform-tényekkel célfeloldás
        ↓
Operation Contract → Policy → ApprovedAction → Integration
```

## Jelenlegi szótár

- `reveal_local_resource`
- `open_local_resource_in_vscode`
- `open_verified_application`
- `unknown`

A szótár szándékot, nem végrehajtási technikát ír le. A `target_label` csak
felhasználóbarát név; abszolút és elválasztót tartalmazó útvonal nem fogadható
el benne.

## Forrás és adatkezelés

Az objektum jelöli, hogy a jelölt provider-fordításból, determinisztikus
Interaction-értelmezésből vagy hangátiratból érkezett. Provider esetén a
provider és modell azonosítója is része a technikai eredetjelölésnek.

Nem tárolja a nyers felhasználói mondatot, hanganyagot, teljes átiratot,
provider-választ, helyi útvonalat, credentialt vagy tartós auditbejegyzést.
Az Intent Foundation jelenleg ephemerális; a későbbi Tasks/Memory munka csak
külön megőrzési és törlési szabállyal teheti tartóssá.

## Biztonsági határ

A `CanonicalIntent` nem:

- Platform-lelet vagy validált cél;
- `OperationRequest` vagy Operation Contract;
- Capability-, kockázati- vagy Policy-döntés;
- jóváhagyás vagy `ApprovedAction`;
- Integration-hívás, shell parancs vagy alkalmazásvezérlés.

Ezzel a nyelvi modell (helyi vagy távoli) kizárólag javaslatadó marad. A Core
csak a saját, deklarált szótárát fogadja el, majd a további döntési láncban
ellenőrzi a tényleges helyi állapotot.

## Nem része ennek a sprintnek

- Local Web UI vagy Dashboard bekötés;
- általános nyelvi parancsvégrehajtás;
- automatikus szóhasználat-tanulás;
- tartós memória vagy beszélgetési napló;
- új Platform-, Skill- vagy Integration-végrehajtás.
