# SECURITY 4.8 — Local Platform Authentication Context

**Állapot:** Implemented locally; személyes macOS-ellenőrzés sikeres, Git-átvétel előtt

## Cél

Az egyszer explicit beállított ALL-is-One helyi tulajdonost a jelenlegi,
bejelentkezett macOS-felhasználóhoz kapcsolni külön ALL-is-One-jelszó,
jelszóbekérés vagy biometrikus adattárolás nélkül.

Ez nem azt állítja, hogy az ALL-is-One maga hitelesítette a személyt. A
macOS már létrehozott bejelentkezett munkamenetét használja fel szűk,
alacsony kockázatú, helyben és láthatóan végrehajtott műveletekhez.

## Bizonyíték és határ

1. A Platform/macOS adapter a jelenlegi folyamat macOS Directory Services
   `GeneratedUID` értékét olvassa ki. Ez stabil, átlátszatlan azonosító; a
   Core nem kap és nem tárol macOS-fióknevet.
2. A felhasználó a `configure-macos-owner-binding` paranccsal egyszer,
   kifejezetten összeköti ezt az átlátszatlan értéket a meglévő ALL-is-One
   tulajdonosi azonosítóval.
3. A kapcsolat egy külön, titkosított Storage rekord. Nem írja felül a
   `SECURITY 4.7` tulajdonosi rekordot.
4. Futáskor a Core csak akkor kap `AuthenticationContext` értéket, ha a
   jelenlegi macOS principal megegyezik az explicit kapcsolattal, és az
   ALL-is-One saját munkamenete nincs `restricted` állapotban.
5. Az eredmény mindig csak `LOW` assurance. Jelentős, érzékeny vagy
   tulajdonos-kizárólagos művelethez a már meglévő Authorization határ továbbra
   is `HIGH` assurance-t vár; azt ez a sprint nem kerüli meg.

## Felhasználói parancsok

```text
./.venv/bin/python main.py configure-macos-owner-binding
./.venv/bin/python main.py macos-owner-session-status
```

Az első parancs nem kér és nem kezel macOS-jelszót, Touch ID-t vagy Face ID-t.
Csak az ALL-is-One tulajdonosi rekordjához ment egy átlátszatlan, titkosított
macOS-azonosítót. A második parancs csak az egyezés állapotát és annak okát
jelzi; nem fedi fel az azonosítót.

## Állapotok

| Állapot | Jelentés |
| --- | --- |
| `active` | A jelenlegi macOS principal megegyezik a helyi tulajdonosi kapcsolattal; LOW assurance használható. |
| `restricted` | Az ALL-is-One helyi munkamenete szünetel/zárolási jel miatt korlátozott. |
| `unbound` | A helyi tulajdonos még nincs ehhez a Machez explicit kapcsolva. |
| `principal_mismatch` | A jelenlegi macOS principal nem a kapcsolt tulajdonos. |
| `platform_unavailable` | A natív macOS azonosító nem olvasható. |
| `owner_unconfigured` / `invalid` | A korábbi Security alap hiányzik vagy hibás. |

## Kizárások

- nincs jelszó- vagy biometrikusadat-kezelés;
- nincs macOS-fióknév továbbítása AI-nak;
- nincs háttérben futó művelet;
- nincs automatikus binding vagy binding-csere;
- nincs `HIGH` assurance és nincs műveleti felület ebben a sprintben.

A későbbi `INTERACTION 5.5` a már létező Action Review felületen ezt az
alacsony kockázatú, tulajdonoshoz kötött kontextust használhatja a látható
macOS Use műveletekhez. Erős, kockázatarányos platformos megerősítés külön
Policy/Platform munka marad.
