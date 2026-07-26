# ALL-is-One Architecture Decisions

**Állapot:** élő döntési nyilvántartás  
**Dátum:** 2026-07-23

Ez a dokumentum a már meghozott, több későbbi sprintet befolyásoló
architekturális döntéseket őrzi. Nem helyettesíti az Alkotmányt, a
specifikációkat vagy az implementációs terveket.

## ADR-001 — Platform: kizárólag fordító és közvetítő

A Platform réteg az operációs rendszer natív tényeit, képességeit és
eseményeit fordítja egységes ALL-is-One szerződésre.

- felismer, figyel és strukturált adatot ad;
- nem értelmez felhasználói célt;
- nem készít felhasználói jelentést;
- nem hoz szabály-, kockázat- vagy jóváhagyási döntést;
- nem használ és nem vezérel külső alkalmazást vagy programot.

Az `PLATFORM 1.4` alkalmazás- és eszközleltára ezért a Platform része: csak
azt állítja, mi érhető el a rendszeren. Egy Finder-, VS Code- vagy Git-művelet
nem kerülhet a `Platform/` mappába.

## ADR-002 — Alkalmazások használata: Skill és Integration együttműködése

A telepített alkalmazás vagy eszköz tényleges használata külön Integration
rétegben valósul meg. Egy későbbi, magasabb szintű Skill a felhasználói célt
kezeli, az Integration pedig a kiválasztott alkalmazás technikai kapcsolatát.

```text
Platform → ellenőrizhető tények
Core → értékelés, jóváhagyás és audit
Use Skill → jóváhagyott felhasználói cél koordinálása
Integration → Finder / VS Code / Git / Shortcuts / más eszköz technikai használata
```

Egyetlen alkalmazásművelet, például `reveal_path`, nem önálló Skill. Az ilyen
alacsony szintű művelet az Integration felelőssége.

## ADR-003 — A Core az irányítási és döntési központ, nem közvetlen végrehajtó

A Core minden külső vagy író műveletet értékel: alkalmazza a Capability,
Policy, Risk, Identity és Approval határokat. Engedélyezhet vagy elutasíthat,
és auditálható végrehajtási kontextust adhat.

A Core azonban nem nyit meg Findert, nem indít VS Code-ot és nem ír fájlt
közvetlenül. A jóváhagyott technikai végrehajtást a megfelelő Skill és
Integration végzi, majd az eredmény visszakerül a Core-hoz.

## ADR-004 — A Skill funkcionális képesség, nem minden nézet vagy parancs

Új Skill csak akkor indokolt, ha önálló, tartós felhasználói képességet ad.
Nem hozunk létre külön Skillt minden jelentéshez, alkalmazásparancshoz vagy
adatnézethez.

Például a Workspace Orientation és Platform Environment Orientation tényeket
szolgáltat; egy későbbi fejlesztői állapotnézet ezekből készíthet összetett
jelentést, de ettől még nem feltétlenül új Skill.

## ADR-005 — Többplatformos Use Skill család

A későbbi rendszerben a platformhasználat magas szintű, platform-specifikus
Skill családokban jelenhet meg:

```text
macOS Use Skill    → macOS Integrations
Windows Use Skill  → Windows Integrations
Linux Use Skill    → Linux Integrations
```

A Git, VS Code és más hordozható eszközök integrációja megosztható lehet;
Finder, Explorer és Linux fájlkezelők saját Integration-adaptert kapnak. Ez
Vision, nem megnyitott implementációs munka.

## ADR-006 — Képesség-érettségi modell

Egy képességet nem csak „kész/nincs kész” állapotban tartunk nyilván, hanem
ezen egymásra épülő szinteken:

1. **Felismeri** — a Platform vagy Discovery ellenőrizhető tényt szolgáltat.
2. **Értelmezi** — a Core hiteles állapotba rendezi, a Skill felhasználói
   jelentést készíthet belőle.
3. **Javasolja** — a rendszer nem végrehajtható műveleti javaslatot ad.
4. **Jóváhagyással végrehajtja** — a Core által ellenőrzött és a felhasználó
   által szükség szerint jóváhagyott művelet Integrationen keresztül lefut.
5. **Visszaigazol és auditál** — az eredmény, az eltérés és a bizonyíték
   visszakerül a Core ellenőrizhető állapotába.

Példa: Finder jelenleg az első szinten van; a macOS Discovery felismerheti a
jelenlétét. A Finder megnyitása vagy fájl megmutatása csak a negyedik szint
része lehet.

## ADR-007 — A javaslat és a végrehajtható engedély különálló

Egy `CoreDecision` által adott `ActionProposal` még nem végrehajtható parancs.
Egy Integration csak a konkrét döntéshez, az abban engedélyezett identitáshoz,
a capability-hez és rövid időablakhoz kötött `ApprovedAction` felhasználásával
kezdhet technikai műveletet.

- a Core állítja ki és egyszer érvényesíti az engedélyt;
- a Skill a felhasználói célt koordinálja, de nem gyárthat engedélyt;
- az Integration végzi majd a technikai műveletet, de nem kerülheti meg az
  engedélyt;
- az engedély kiadása önmagában sem indít műveletet;
- az explicit végrehajtási jóváhagyás akkor is szükséges, ha a javaslat
  kockázata alacsony.

## ADR-008 — Megosztott tudás, elkülönített felelősség, egységes irányítás

Az ALL-is-One nem próbálja minden komponens, alkalmazás vagy AI-képesség
feladatát újraimplementálni. A megfelelő résztvevő a feladatához szükséges,
Core által ellenőrzött információt kapja meg, és a saját szűk szerepében
dolgozik.

```text
Core → hiteles tények és koordináció
Skill / Integration → célhoz kötött technikai munka
AI Provider → nyelvi értelmezés vagy strukturált javaslat
Core → helyi ellenőrzés, policy, jóváhagyás és audit
```

- a megosztott információ minimális, forrásjelölt és feladatkötött;
- az átadás nem jelent általános rendszer- vagy végrehajtási jogot;
- egy komponens eredménye nem válik automatikusan kanonikus ténnyé;
- a Core a helyi igazságforrás, a döntési és jóváhagyási határ;
- külső vagy helyi AI-modellek produktív, cserélhető szolgáltatók lehetnek,
  de nem válnak az ALL-is-One identitásává vagy authorityjává.

Ennek rövid megfogalmazása: **megosztott tudás, elkülönített felelősség,
egységes irányítás**.
