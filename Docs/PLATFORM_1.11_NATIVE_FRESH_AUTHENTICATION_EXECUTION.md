# PLATFORM 1.11 — Native Fresh Authentication Execution

**Dátum:** 2026-08-03
**Állapot:** implementáció, automata ellenőrzés és sikeres személyes macOS-validáció kész

## Cél

Egy már megerősített, magas kockázatú Core-döntéshez a macOS saját, látható
hitelesítési felületét lehessen használni anélkül, hogy az ALL-is-One jelszót,
biometrikus adatot vagy rendszerhitelesítő tokent kezelne.

## Lánc

```text
high-risk Core decision
        ↓
látható műveleti visszakérdezés
        ↓
exact, lejáró Core challenge
        ↓
macOS LocalAuthentication rendszerablak
        ↓
siker / megszakítás
        ↓
rövid életű opaque evidence
        ↓
SECURITY 4.9–4.14 ellenőrzés és egyszeri felhasználás
```

## Határok

- csak `READY` Core és pontosan a Core-ban függő challenge használható;
- a macOS `deviceOwnerAuthentication` policy végzi a tényleges azonosítást;
- a rendszer választhat Touch ID-t, Apple Watchot vagy felhasználói jelszót;
- az ALL-is-One kizárólag siker/nem siker választ kap;
- nincs jelszó-, biometria-, domain-state- vagy tokenolvasás;
- az evidence legfeljebb 15 percig, alapból 120 másodpercig él;
- az evidence az alanyhoz, platformhoz, művelethez és challenge-hez kötött;
- idegen, lejárt vagy eltérő evidence elutasított.

## Apple API-alap

- `LAContext.evaluatePolicy(_:localizedReason:reply:)`;
- `LAPolicy.deviceOwnerAuthentication`;
- rövid, magyar, konkrét `localizedReason`;
- a rendszer saját cancel/fallback viselkedése.

## Ellenőrzés

- Python adapter- és Core-lánc: 19 célteszt sikeres;
- Swift helper: `swiftc -typecheck` sikeres;
- Python fordításellenőrzés sikeres;
- automata tesztben nem jelent meg hitelesítési ablak;
- élő macOS rendszerhitelesítés: sikeres, 2026-08-03;
- evidence-kötések: platform, alany, művelet és challenge igazolt;
- tényleges evidence-élettartam: 116 másodperc;
- a megszakítási ág külön következő személyes validáció.
