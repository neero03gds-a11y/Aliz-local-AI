# Windows_Codi aktuális feladata

## Állapot: PLATFORM 1.6-C átvéve

## Átvett eredmény

A már létező, csak olvasó `WindowsLocalPrincipalProvider` a
`WindowsAdapter` egyértelmű, platformfüggetlen határán érhető el. A későbbi Core vagy
Security réteg így nem Windows-token API-t, hanem kizárólag a közös
`LocalPlatformPrincipal` értéket ismerheti.

```text
Windows token SID
        ↓
WindowsLocalPrincipalProvider
        ↓
WindowsAdapter.read_local_principal()
        ↓
LocalPlatformPrincipal
```

## Kifejezett kizárások

- nincs jelszó, PIN, Windows Hello vagy biometrikus adat;
- nincs owner-binding, Storage-írás vagy bindingcsere;
- nincs `AuthenticationContext`, assurance vagy Policy-módosítás;
- nincs Core-, `main.py`-, Interaction-, Skill- vagy Integration-módosítás;
- nincs képernyőzár-vezérlés, shell, PowerShell, fájlművelet vagy alkalmazásindítás.

Az explicit Windows owner-binding és az ebből származó `LOW` assurance csak
egy későbbi, külön Security/Core általánosítási munka lehet. Ez a sprint
**kizárólag Platform-adapter integráció**.

## Következő feladat megnyitásáig

Nincs aktív Windows implementációs feladat. Windows_Codi a friss közös
`main`-ből induljon, és csak új, írásban kijelölt feladatot kezdjen el. A
baseline manifestet továbbra is kizárólag végleges, Macen átvett közös
forrásból generáljuk újra, majd mindkét platformon ellenőrizzük.

## Következő tervezett lépések

1. **PLATFORM 1.6-C** — Windows Principal Adapter Integration. *(átvéve)*
2. **SECURITY / CORE általánosítás** — a platformok által szolgáltatott
   principal biztonságos, platformfüggetlen bootstrap-bekötése. *(külön
   tervezendő; nem része ennek a feladatnak)*
3. **INTERACTION 5.5-W** — közös Action Review felület Windows-szerződéses
   validálása.
4. **SKILLS 7.4-C** — személyes Windows Explorer / dokumentum / felismert
   alkalmazás teszt.
