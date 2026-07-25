# Windows_Codi aktuális feladata

## Aktív: PLATFORM 1.6-C — Windows Principal Adapter Integration

**Kötelező kiindulópont:** a friss közös `main`, commit: `e245f36` vagy annál
újabb. Windows_Codi ebből nyisson új ágat:

```text
codex/windows-platform-1.6-c
```

## Cél

A már létező, csak olvasó `WindowsLocalPrincipalProvider` kerüljön a
`WindowsAdapter` egyértelmű, platformfüggetlen határára. A későbbi Core vagy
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

## Kötelező megvalósítás

1. A közös `PlatformAdapter` szerződésben legyen biztonságos, nem absztrakt
   `read_local_principal()` belépési pont. Nem támogatott platformon a
   meglévő capability-szerződéshez illő, egyértelmű `NotImplementedError`
   eredmény elfogadható.
2. `WindowsAdapter` komponálja a meglévő `WindowsLocalPrincipalProvider`-t,
   és azon keresztül szolgáltassa a `LocalPlatformPrincipal` tényt.
3. A Windows adapter csak fordít: ne kössön tulajdonost, ne nyisson Storage-t,
   ne hozzon létre `AuthenticationContext`-et és ne hozzon Security-döntést.
4. Készüljön hordozható unit teszt arra, hogy az adapter a közös szerződésen
   át adja tovább a provider strukturált eredményét, és nem fedi fel azt
   diagnosztikai/UI kimenetben.
5. Windows élő teszt: a provider/adapter a bejelentkezett Windows-fiók
   átlátszatlan SID-jét olvassa, de a tesztlog csak azt igazolja, hogy a
   strukturált principal létrejött. A tényleges SID nem kerül dokumentumba,
   Gitbe vagy képernyőképbe.

## Kifejezett kizárások

- nincs jelszó, PIN, Windows Hello vagy biometrikus adat;
- nincs owner-binding, Storage-írás vagy bindingcsere;
- nincs `AuthenticationContext`, assurance vagy Policy-módosítás;
- nincs Core-, `main.py`-, Interaction-, Skill- vagy Integration-módosítás;
- nincs képernyőzár-vezérlés, shell, PowerShell, fájlművelet vagy alkalmazásindítás.

Az explicit Windows owner-binding és az ebből származó `LOW` assurance csak
egy későbbi, külön Security/Core általánosítási munka lehet. Ez a sprint
**kizárólag Platform-adapter integráció**.

## Átvételi csomag

1. Kód és tesztek a `codex/windows-platform-1.6-c` ágon.
2. Frissített `Docs/HANDOFF/Windows_Development/REVIEW_REQUEST.md`:
   kiinduló commit, érintett fájlok, teszteredmények, ismert korlátok.
3. Windows_Codi nem merge-el és nem pushol közvetlenül `main`-re.
4. Mac_Codi szerződés- és hordozhatósági review után integrálja az elfogadott
   változatot.

## Várakozási pont

Windows_Codi az átadási kérés után megáll. A baseline manifestet nem szabad
frissíteni: azt továbbra is kizárólag végleges, Macen átvett közös forrásból
generáljuk, majd mindkét platformon ellenőrizzük.

## Következő tervezett lépések

1. **PLATFORM 1.6-C** — Windows Principal Adapter Integration. *(aktív)*
2. **SECURITY / CORE általánosítás** — a platformok által szolgáltatott
   principal biztonságos, platformfüggetlen bootstrap-bekötése. *(külön
   tervezendő; nem része ennek a feladatnak)*
3. **INTERACTION 5.5-W** — közös Action Review felület Windows-szerződéses
   validálása.
4. **SKILLS 7.4-C** — személyes Windows Explorer / dokumentum / felismert
   alkalmazás teszt.
