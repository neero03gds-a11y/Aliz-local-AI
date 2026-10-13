# Alíz kiegészített váza — 2026. október 5.

> **Történeti dokumentum:** ez a 2026-10-05-i első váz leírása. A későbbi
> identitás/governance, kommunikáció, Guard Dog és MeaningDiff kódját az
> [aktuális implementáció](ALIZ_FRAMEWORK_IMPLEMENTATION_2026-10-08.md)
> tartalmazza; a 2026-10-13-i ellenőrzés: 313 passed / 3 failed.
> Az alábbi régi hiányok és teszteredmények nem a jelenlegi teljes csomag státuszai.

Állapot: bekötött modulváz a meglévő repóban, a `codex/aliz-domain-scaffold` ágon.
Ez az első szerkezeti mérföldkő; a teljes dokumentumcsomag megvalósítása és a
teljes értelmező, írásos/hangos kommunikáció még további fejlesztés.

## Döntés és források

A meglévő repót egészítjük ki. Identity, Alkotmány, Policy, Risk, Authorization,
Approval, Operation Contract és ApprovedAction marad a döntési és végrehajtási
jogosultság alapja. A Core fokozatosan vékonyítható; ebben a lépésben a meglévő
Core facade és nyilvános belépési pontjai megmaradtak.

A [teljes dokumentumjegyzék](ALIZ_DOCUMENT_COVERAGE_2026-10-05.txt) 66 fájlt,
65 egyedi tartalmat követ. Ez dokumentumszintű tervezési nyilvántartás, nem
követelményszintű készültségi igazolás. A források az `Alíz/` mappában vannak.
Ellentmondáskor a közvetlen felhasználói rendelkezés, majd témánként a
legfrissebb tartalmi dátum dönt; fájlmódosítási idő és sablonmetaadat nem.

| Forrás | Következmény ebben a lépésben |
| --- | --- |
| D65, új fejlesztési irány, 2026-09-18, 3–11. fejezet | Meglévő foundation megtartása; külön Language, Cognition, Knowledge, Memory és Learning határok |
| D01/D64, biztonsági architektúra, 2026-09-14 | Nincs új döntési/végrehajtási jogosultság; az új kód integritásvizsgálat alá kerül |
| D13–D21, 00. alapok | Rendszeridentitás, személyes identitás, képesség és jogosultság külön marad |
| D22–D58, 01. nyelvi anyagok; D11 hangkommunikáció | Szöveg, forrás, forduló, idő, modalitás megőrzése; hiányzó értelmezés és bizonytalanság jelölése |
| D02/D06–D08, alaptudás/tanítás | Forráshoz kötött jelöltek; nincs automatikus kanonizálás |
| D59–D61, curriculum/neurális/nyelvi architektúra | Saját neurális szerep előkészítve, aktiválás és tanítás nélkül |
| D03 és D65 külső runtime részei | Csak letiltott interfészhely; Hermes/OpenClaw későbbi szakasz |

A felhasználói sorrend: Alíz saját alapjai és kommunikációja felhős és/vagy saját
hálóval → ellenőrzött feladatvégrehajtás → külső runtime. A saját háló aktiválási
és tanítási feltételeit e váz áttekintése után egyeztetjük. A többi dokumentum
érvényes követelménye is a teljes cél része marad; ez a táblázat csak a mostani
kódlépés közvetlen forrásait kapcsolja össze.

## Megvalósított könyvtárstruktúra

```text
ALL-is-One/
├── Aliz/domain_composition.py       # Core által indított/leállított összetétel
├── Language/
│   ├── contracts.py                # input, jelentésállapot, választerv, MeaningDiff
│   └── domain.py                   # átmeneti burkolók és számlálók
├── Cognition/domain.py             # helyi facade a meglévő kognitív alap felett
├── Knowledge/
│   ├── Language/contracts.py       # nyelv → lexéma → szójelentés hivatkozás
│   ├── Concepts/contracts.py       # fogalom, verzió és kapcsolatjelölt
│   └── domain.py                   # jelöltképzés, tartós írás nélkül
├── Memory/{contracts,domain}.py     # memóriatípusok, jelölt és életciklus
├── Learning/{contracts,domain}.py   # forrásolt, felülvizsgálandó tanulási jelölt
├── Neural/{contracts,runtime}.py    # magyar nyelvi szerep; DISABLED
└── Capabilities/ExternalRuntime/
    ├── contracts.py                # nem végrehajtható szerződésváz
    └── disabled.py                 # üres képességlista; végrehajtás elutasítva
```

A csomagok bekerültek a Python csomagolási leírásba. A meglévő alapok maradnak.
A D65 részletes Morphology/Syntax/Semantics/Dialogue/Generation és Memory
Retrieval/Consolidation/Forgetting felbontása további megvalósítási cél;
a fenti váz ezek teljes megépítését nem jelenti.

## Tényleges bekötések

1. A `Core.start()` indítja az `AlizDomainComposition` életciklusát; a meglévő
   Cognition service ugyanaz marad. Indítási hiba és leállás leállítja a domaineket.
2. A `Core.handle_user_interaction()` az eredeti szöveget, kérésazonosítót,
   időt, forrást, kommunikációs módot és beszélgetésazonosítót Language burkolóba
   teszi. A meglévő kezelő egyszer fut le; a válasz szövege változatlan marad.
   Az új Language diagnosztika nem tartalmazza az üzenet szövegét.
3. Az OpenAI út továbbra is `main.py` → `AIProviderService` →
   `Core.interact_ai()` → meglévő provider. A felhős adattovábbítás jóváhagyása,
   adatbesorolása és a session korlátozásai ezen az úton megmaradtak.
4. A `Core.respond_with_local_cognition()` a meglévő helyi kognitív alapot
   használja, provider- vagy eszkalációs paraméter nélkül. A régi
   `respond_with_cognition()` külön út, nem része az új nyelvi bekötésnek.
5. Knowledge, Memory és Learning indulnak/leállnak, állapotuk lekérdezhető.
   Jelöltképző API-juk előkészített, de a beszélgetés még nem tölti őket
   automatikusan. Nincs náluk Core-, RecordStore- vagy Storage-hozzáférés.
   A meglévő jóváhagyott tanulási írási út külön marad.
6. A régi `InteractionSessionService` változatlan; nem kapott új burkolást vagy
   felhős támogatást. A váz a felületfüggetlen `handle_user_interaction()`
   belépési pontot fedi le. A kettő nem azonos kommunikációs út.
7. Leállás törli az átmeneti beszélgetési előzményeket és hivatkozásokat.
   Ha egy már indított providerkérés ezután fejeződik be, a válasz megmarad,
   de nincs domain-újranyitás; a burkolás `not_prepared` állapotú.

## A váz állapotai és korlátai

| Terület | Mostani állapot | Amit nem igazol |
| --- | --- | --- |
| Strukturált jelentés | `not_interpreted`, nem végrehajtható | Saját szemantikai megértés |
| Beszélt bemenet | Diktálás/hangos mód jelölhető; ASR-finalitás ismeretlen | Átirat helyessége, beszélő hitelesítése |
| Választerv | Változatlan szöveg átadása | TTS-lejátszás vagy meghallgatás |
| MeaningDiff | `not_evaluated` | Szemantikai azonosság |
| Tudás/memória/tanulás | Átmeneti, nem kanonikus jelölt | Tartós memória, tanulás vagy elfogadott tudás |
| Neural | `disabled`, elsődleges nyelv `hu`, tervezett többnyelvűség | Futó/betanított saját háló, bizonyított Mac-kapacitás |
| Külső runtime | Letiltott végrehajtás | Hermes/OpenClaw kapcsolat |

Ez nem a teljes CoreIdentity, Constitution Integrity Guard, Guard Dog,
01.Z Language System vagy 01.X kompetenciamérés. A neurális gondolkodás
determinisztikusságát sem bizonyítja; a szigorú döntési és jogosultsági határok
megőrzése ettől külön feladat.

## Integritás és ellenőrzés

Az új Python domainek az `IntegrityService` kezelt köreihez tartoznak.
A valódi integritási manifestet nem írtuk újra: az új és módosított forrás
továbbra is eltérés a régi baseline-hoz képest. Az elfogadott baseline
frissítése a későbbi ellenőrzött kiadási folyamat része. Három korábbi
Core-teszt saját fixture-t kapott a változó fejlesztői checkout helyett.

Helyi Mac-ellenőrzések, 2026-10-05:

- Új váztesztek: **11 sikeres**; szöveg/időmegőrzés, felhős jóváhagyás,
  egyszeri providerhívás, helyi cognition, életciklus/indítási hiba,
  leállás utáni válasz, jelöltkorlátok és letiltott runtime-ok.
- Teljes csomag: **1023 sikeres, 14 hibás, 12 kihagyott**. Ugyanaz a 14
  teszt hibázik a módosítás előtti `bcf2a818` kódon is:
  `test_linux_l4b.py` (1), `test_linux_l5.py` (12),
  `test_windows_file_disposition.py` (1). A Linux/Windows-specifikus
  platform- és fájlrendszerfeltételek ezen a Macen nem teljesültek.
- Külön integritásteszt igazolja az új domainek ismeretlen, majd módosított
  fájljainak észlelését. A csomagolási konfiguráció tesztjei sikerültek.
- Wheel-build nem készült; a helyi környezetből a build/setuptools/wheel hiányzik.
- A providerpróbák tesztadapterrel történtek. Éles OpenAI-hívás,
  mikrofon/hangszóró-próba és sajátmodell-terhelésmérés nem történt.

## Következő egyeztetés

A saját háló szerepét, méretét, magyar tanítóadatait, adatforrásait, tanítási
módját és mérhető elfogadási feltételeit rögzítjük. Aktiválása előtt szükséges
a strukturált nyelvi adatok, korrekciók, tanítópéldák és kompetenciatesztek
működő lánca. Az OpenAI-kapcsolat addig a meglévő kommunikációs úton használható.
A további lépésekhez a teljes dokumentumjegyzékből követelmény → kód → teszt →
elfogadás hozzárendelés készül. Hermes/OpenClaw bekötése később következik.
