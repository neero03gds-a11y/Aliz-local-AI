# CORE 3.8 — Approved Action Authorization Boundary

**Állapot:** elkészült
**Cél:** a Core által javasolt, későbbi külső műveletekhez rövid életű,
egyszer használható és visszakövethető jóváhagyási szerződés biztosítása.

## Miért ez következik most?

A Skill Runtime jelenleg kizárólag read-only Skillt támogat. Ez tudatos
korlát: a macOS Use Skill vagy bármely Integration nem nyithat meg Findert,
nem indíthat VS Code-ot és nem módosíthat fájlt pusztán azért, mert egy Skill
ezt kérte.

Az alkalmazások tényleges használata előtt a Core-nak ki kell adnia egy
szűk, konkrét művelethez kötött felhatalmazást.

```text
Felhasználói cél
        ↓
EvaluationRequest
        ↓
Core döntés (Capability / Identity / Policy / Risk)
        ↓
Kifejezett felhasználói jóváhagyás
        ↓
ApprovedAction — rövid életű, egyszer használható
        ↓
Későbbi macOS Integration
```

## Hatókör

- `ExplicitActionApproval`: egy konkrét Core döntéshez kapcsolt,
  felhasználói jóváhagyási bizonyíték;
- `ApprovedAction`: döntés-, kérés-, capability- és időkorlátos,
  egyszer használható engedély;
- a jóváhagyó identitás egyezésének ellenőrzése a korábbi Core
  authorizációval;
- egyszeri felhasználás és lejárat kezelése;
- az engedélyek Core leállításakor törlődnek.

## Kizárások

- nincs Finder-, VS Code-, Git-, Shortcuts- vagy egyéb alkalmazásvezérlés;
- nincs fájlírás, alkalmazásindítás, subprocess vagy hálózati művelet;
- nincs biometrikus vagy platformnatív hitelesítés;
- nincs tartós approval-, audit- vagy végrehajtási napló;
- nincs automatikus jóváhagyás, újrapróbálkozás vagy javítás.

## Architektúra

A Core továbbra sem közvetlen végrehajtó. A későbbi Integration csak akkor
kezdhet egyetlen technikai próbálkozást, ha a Core által kiadott
`ApprovedAction`-t előbb fogyasztásra érvényesíti. Az Integration feladata
lesz majd a művelet eredményének visszaadása; annak tartós auditálása külön
munka.

Minden végrehajtás explicit jóváhagyást kér még akkor is, ha az eredeti
Core-döntés kockázati szintje önmagában nem igényelt további jóváhagyást. A
„javasolható” és a „végrehajtható” két eltérő állapot.

## Készrejelentési feltételek

1. Nem javasolt vagy elutasított döntésből nem adható ki engedély.
2. Az approval csak a hozzá tartozó döntést és az abban engedélyezett
   identitást használhatja.
3. Az engedély egyszer használható és lejár.
4. A Core leállítása minden ideiglenes engedélyt töröl.
5. A tesztek igazolják a sikeres, eltérő jóváhagyó, eltérő döntés,
   lejárt és ismételt felhasználási eseteket.

## Megvalósítási eredmény

A `Core/action_authorization.py` a futási memóriában tartja a Core által
kiadott engedélyeket. Az `ApprovedActionService` nem rendelkezik sem
Platform-, sem Skill-, sem Integration-függőséggel. A `Core` kizárólag a saját
döntési naplójában szereplő, `proposed` vagy `approval_required` állapotú
döntéshez bocsát ki engedélyt.

Az aktuális tesztkör 104 tesztje sikeres. A helyi integritási baseline a
megvalósítás után tudatosan frissült, így az új Core-komponens nem ismeretlen
fájlként, hanem a helyi baseline részeként ellenőrizhető.
