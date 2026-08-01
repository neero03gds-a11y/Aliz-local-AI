# macOS Full Use Readiness

## Cél

A Dashboard éles Core-bekötése előtt az ALL-is-One rendelkezzen egy
ellenőrizhető, natív és policy-vezérelt macOS-használati alappal. A "teljes
használat" nem korlátlan shell-hozzáférést jelent, hanem minden támogatott
művelethez explicit Capabilityt, Operation Contractot, Integrationt, kockázati
szintet, felhasználói visszajelzést és tesztbizonyítékot.

## Készültségi területek

| Terület | Elvárt lefedettség | Jelenlegi helyzet |
| --- | --- | --- |
| Alkalmazások | felismerés, megnyitás, aktiválás, bezárási javaslat | megnyitási alap részleges |
| Finder és fájlok | keresés, megmutatás, megnyitás, létrehozás, módosítás, mozgatás, Kukába helyezés és visszaállítás | read/open alap kész; írás és biztonságos eltávolítás hiányzik |
| Ablakkezelés | aktív ablak, előtérbe hozás, méret, pozíció, Space/fullscreen | tervezett |
| Vágólap | olvasás/írás külön Policy szerint | tervezett |
| Értesítések | helyi megjelenítés és korlátos olvasás | tervezett |
| Shortcuts | katalógus és jóváhagyott futtatás | alap elkészült |
| Hangkimenet | hanglista, előnézet, helyi felolvasás | alap elkészült |
| Hangbemenet | engedélykérés, egyszeri átirat, később munkamenet | alap részleges |
| Rendszerállapot | processz, hálózat, energia, tárhely, engedélyek | részleges monitorok |
| Naptár és natív appok | read/create/modify szerződésenként | tervezett |
| Automatizálás | többlépéses, megszakítható, auditált workflow | későbbi Tasks/Automation |

## Kötelező kapuk

Minden új macOS-művelethez szükséges:

1. Platform Discovery-bizonyíték.
2. Stabil, platformfüggetlen Capability-név.
3. Core-owned Operation Contract.
4. Natív macOS Integration.
5. Low/medium/high Policy-besorolás.
6. Az aktuális tulajdonosi és munkamenet-hitelesítés alkalmazása.
7. Látható végrehajtás vagy egyértelmű visszajelzés.
8. Egység-, integrációs és személyes elfogadási teszt.
9. Visszaállítási vagy biztonságos hibakezelési út.

## Fájleltávolítási alapszabály

A hétköznapi „törlés” kanonikus jelentése alapértelmezésben **Kukába
helyezés**. Ez visszaállítható művelet, és nem azonos a végleges törléssel.

- `macos.files.trash`: Core Contract, medium Policy és natív Finder Integration elkészült;
- `macos.files.restore_from_trash`: a helyreállítási pár szerződése és natív útja elkészült;
- `macos.trash.empty`: későbbi, külön high-risk művelet;
- `macos.files.delete_permanently`: későbbi, opcionális high-risk művelet.

A végleges törlés manuálisan választható beállítás lehet, de nem lehet a kiadási
alapérték. A felületnek „nem javasolt” figyelmeztetést kell mutatnia, és a
művelet külön megerősítést, valamint friss hitelesítést igényel. A beállítás
nem ad önmagában végrehajtási jogot. Tömeges eltávolítás később külön
összegzést és jóváhagyási szabályt kap.

A jelenlegi Foundation kizárólag pontos, abszolút útvonalra és egyszer
felhasználható ApprovedActionre működik. A visszaállítás forrása csak az
aktuális felhasználó Kukáján belül lehet, a cél nem létezhet, a célmappának
léteznie kell, és a művelet nem használható átnevezésre. A személyes
elfogadási teszt és a felhasználói kiválasztófelület még hátravan.

## Dashboard-bekötési kapu

A Dashboard nem kap saját macOS-döntési vagy végrehajtási logikát. Akkor
kezdhető meg a funkcionális bekötés, amikor a szükséges műveletek Core-
szerződései stabilak, a `macos.full_use` potenciális képesség hiánylistája
elfogadott, és az adott Dashboard-funkcióhoz tartozó natív út tesztelt.

```text
Dashboard
    ↓
Core Gateway
    ↓
Operation Contract + Policy + Approval
    ↓
macOS Integration
    ↓
natív, látható eredmény
```
