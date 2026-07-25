# SKILLS 7.3 — macOS Use Skill Foundation

**Állapot:** megvalósítva — tesztelt, nem személyes alap

## Cél

Az ALL-is-One legyen képes a felhasználó egyértelmű, hitelesített kérésére
macOS-alkalmazást megnyitni, fájlt vagy mappát megmutatni a Finderben, illetve
dokumentumot a kért alkalmazással vagy az alapértelmezett alkalmazással
megnyitni.

Ez az első jóváhagyott külső műveleti képesség. Nem fájlkezelő és nem
automatizálási rendszer.

## Felelősségi határok

```text
Interaction
    ↓ felhasználói kérés
Core
    ↓ értékelés, capability, azonosítás, policy és audit-kontekstus
macOS Use Skill
    ↓ cél szerinti műveleti javaslat
Approved Action Authorization Boundary
    ↓ egyszeri, konkrét, célparaméterhez kötött végrehajtási felhatalmazás
macOS Integration
    ↓ natív alkalmazás- vagy dokumentummegművelet
Core
    ↓ eredmény és ellenőrizhető visszajelzés
```

- A **Platform** csak a macOS natív képességeit, alkalmazásazonosítóit és
  megfigyeléseit fordítja a közös szerződésre.
- A **Core** értékel és engedélyezett műveletet ad ki, de nem vezérel Findert,
  VS Code-ot vagy más alkalmazást.
- A **macOS Use Skill** a felhasználó célját támogatott, magas szintű
  műveletté képezi.
- Az **Integration** kizárólag a konkrét, Core által kiadott műveletet hajtja
  végre.
- Minden engedély tartalmazza a pontos célparamétert (például abszolút
  `target_path` vagy `application_path`); más célra nem használható fel.

## Közvetlen kérés mint jóváhagyás

Hitelesen azonosított felhasználó közvetlen, egyértelmű bevitele — írásban,
hangon vagy későbbi más Interaction felületen — a művelet kifejezett
jóváhagyásának számít, ha a végrehajtás pontosan megfelel a kérésnek.

Példa:

```text
„Nyisd meg az ALL-is-One projektet VS Code-ban.”
```

Ez kizárólag a megnevezett projekt és a megnevezett alkalmazás megnyitására
jogosít. Nem jelent fájlmódosítási, terminálindítási, hálózati vagy más
következtetett jogosultságot.

Külön megerősítés csak kétértelmű kérés, nem megfelelő azonosítás, a kért
határon túli művelet, vagy jelentős és vissza nem vonható következmény esetén
szükséges.

## Első támogatott műveletek

1. **Alkalmazás megnyitása**
   - például VS Code vagy Finder;
   - kizárólag ismert, Platform Discovery által azonosított alkalmazással.
2. **Fájl vagy mappa megmutatása a Finderben**
   - nincs tartalmi módosítás;
   - nincs fájlkiválasztáson túli mellékhatás.
3. **Dokumentum vagy projekt megnyitása**
   - explicit megnevezett alkalmazásban, vagy a rendszer alapértelmezett
     alkalmazásával;
   - a megnyitás eredménye visszajelezhető.

## Kizárások

- fájl létrehozása, írása, átnevezése, törlése vagy áthelyezése;
- alkalmazás telepítése, eltávolítása vagy beállításainak módosítása;
- terminálparancs, Git-művelet vagy tetszőleges subprocess indítása;
- távoli hálózati művelet, üzenetküldés vagy adatmegosztás;
- alkalmazásállapot tartós figyelése vagy automatikus újrapróbálkozás;
- AI által önállóan kitalált végrehajtási cél.

Az Integration technikai megvalósításához használt, rögzített
`/usr/bin/open` hívás nem általános subprocess-funkció: az Integration nem
fogad el felhasználói parancsot, futtatható állományt vagy tetszőleges
kapcsolót. Kizárólag a három felsorolt, már Core által engedélyezett műveletet
képezi le látható macOS alkalmazás- vagy Finder-megnyitásra.

## Jelenlegi megvalósítási határ

- A Core az `ApprovedAction` mellett a pontos, megváltoztathatatlan cél-
  paramétereket is kiadja, majd csak az azzal egyező Integration-eredményt
  fogadja vissza az ideiglenes végrehajtási auditnaplóba.
- A `MacOSUseIntegration` csak már elfogyasztott, egyszer használható
  felhatalmazást hajt végre; a tesztekben injektált helyettesítő fogja fel a
  macOS-hívást, ezért nem nyit meg valódi alkalmazást.
- Nincs még felhasználói onboarding, tartós identitás vagy éles CLI-parancs
  ehhez a képességhez. Emiatt ez az alap nem indít el alkalmazást a jelenlegi
  telepítésben; a későbbi Interaction-rétegnek hitelesen kell átadnia a
  felhasználói azonosítást és a közvetlen kérést.

## Készrejelentési feltételek

1. A támogatott művelethez egyértelmű kérés, azonosított cél és Core-döntés
   tartozik.
2. A végrehajtó Integration kizárólag a hozzá tartozó, érvényes és egyszer
   felhasználható `ApprovedAction` alapján működik.
3. A Skill nem ér el közvetlenül Platform-, Security- vagy alkalmazás-API-t.
4. A művelet eredménye sikeres, sikertelen vagy nem végrehajtható állapotként
   visszakerül a Core-hoz.
5. Tesztek igazolják a megengedett, eltérő célú, lejárt, ismételt vagy nem
   jóváhagyott végrehajtási eseteket.

## Függőségek

- `CORE 3.8` — Approved Action Authorization Boundary;
- `PLATFORM 1.4` — Application & Tool Discovery;
- A Windows-paritás a közös szerződések későbbi ellenőrzéséhez szükséges, de
  nem blokkolja a macOS-specifikus alapot.
