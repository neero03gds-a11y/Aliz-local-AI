# ALL-is-One Roadmap and First Release Target

**Dátum:** 2026-07-23  
**Állapot:** tervezési irány; a jelenlegi sprinten kívül nem engedélyez új
implementációt.

## Kiinduló termékcél

Az ALL-is-One a digitális világ bonyolultságát csökkenti. A felhasználó a
célját fogalmazza meg; a rendszer átláthatóan és biztonságosan segít annak
elérésében. Nem az a cél, hogy a felhasználót informatikussá képezze, és nem
az a cél, hogy a rendszer elvegye tőle az irányítást.

A rendszer különböző részletességi szinteken szolgál:

- **egyszerű használat:** közérthető, célközpontú kommunikáció;
- **haladó használat:** látható választások és nagyobb kontroll;
- **fejlesztői/diagnosztikai használat:** ellenőrizhető technikai részletek.

## Első kiadási célok

### ALL-is-One 0.1 — macOS Developer Preview

Ez az első olyan cél, ahol az ALL-is-One már stabilan bevonható a saját
fejlesztési munkába és az ember–rendszer kommunikációba. Nem általános
fogyasztói kiadás és nem többplatformos ígéret.

**Kiadási feltételek:**

1. Telepíthető, dokumentált macOS-indítás és tiszta leállítás.
2. Egyszerű helyi kommunikációs felület: szöveges kérés, állapotjelzés és
   közérthető válasz; fejlesztői módban diagnosztikai részletek.
3. A helyi AI explicit, adatminimalizált használata; provider- és
   modellállapot érthető megjelenítése.
4. Read-only System Orientation és első fejlesztői/workspace-orientált,
   capability-ellenőrzött Skill. Külső vagy író művelet csak külön,
   jóváhagyott határon keresztül jelenhet meg.
5. Stabil local Storage, indítási hibakezelés, alapdiagnosztika és a jelenlegi
   tesztkör automatizált ellenőrzése.
6. A támogatott macOS- és hardverkör egyértelmű dokumentálása.

### ALL-is-One 1.0 — Personal macOS Release

Az első szélesebb körben használható, egy személy saját macOS környezetében
futó kiadás. A cél nem a teljes operációs rendszer helyettesítése, hanem az
első valóban egyszerű és biztonságos digitális partnerélmény.

**További feltételek a 0.1-hez képest:**

1. Egyszerű, nem fejlesztői kommunikációs felület szöveges használathoz;
   hangalapú be- és kimenet csak külön, explicit engedéllyel.
2. Helyi fájl- és Workspace-segítség: olvasási műveletek, keresés és
   magyarázat; minden módosítás előnézettel és szükség szerinti jóváhagyással.
3. A macOS-adapter által biztonságosan elérhető hasznos képességek célzott
   használata: fájlok, értesítések, hang, kamera/videó és más eszközök csak
   külön Skillben, a minimális jogosultság elvével.
4. Első telepítési/onboarding folyamat, helyi tulajdonosi és helyreállítási
   terv állapotának egyértelmű kezelése.
5. Hordozható, ellenőrizhető backup/recovery alap és használható
   hibajelentés/diagnosztika.
6. Kiadási integritás és legalább első System Integrity Guard ellenőrzés a
   kezelt ALL-is-One összetevőkre.

## Platformstratégia

Az első használható kiadást nem szabad Windows- és Linux-adapterhez kötni.
Az első stabil cél macOS-first, mert ezen a platformon készül az adapter és itt
ellenőrizhetők valós hardver- és rendszerképességek.

A többplatformos cél későbbi kiadás. Windows és Linux akkor válik kiadási
követelménnyé, amikor a Platform-szerződés és az első felhasználói Skills már
valós macOS-használatban igazoltak. Minden adapter ugyanazt a
platformfüggetlen Capability- és Event-szerződést teljesíti.

## Skill-rendszerezési elv

Egy Skill elsősorban a deklarált capability- és adatvédelmi határa alapján
azonosítható, nem csak a könyvtárneve alapján. A későbbi forrásstruktúra és
kiadási jegyzék azonban logikusan elkülönítheti:

- **platformfüggetlen Skillek:** például System Orientation, Knowledge,
  Calendar vagy fejlesztési munkafolyamatok;
- **macOS Skillek:** például natív hang-, kamera-, értesítés- vagy
  Finder-integráció;
- **Windows Skillek:** Windows-specifikus képességek;
- **Linux Skillek:** Linux-specifikus képességek;
- **integrációs Skillek:** például HomeKit, GitHub, Mail vagy Remote Access.

Egy platformfüggetlen Skill a Platform adapteren keresztül kérhet környezeti
információt. Egy platform-specifikus Skill csak a saját platformján deklarálja
magát elérhetőnek; ettől a Core szerződése nem változik.

## Következő Sprint: 3.11 — Felhasználóval való kommunikáció

Ez az egyetlen kijelölt következő sprint. Célja, hogy a felhasználó első
alkalommal közvetlenül, közérthetően kommunikálhasson az ALL-is-One-nal, és a
rendszer egyszerű állapotjelzést, illetve érthető választ tudjon adni.

A pontos felületet és határokat a 3.11 specifikációja fogja rögzíteni. A sprint
nem jelent automatikus Skill-választást, AI-vezérelt műveletet, tartós
beszélgetési előzményt vagy rendszervezérlést.

## Későbbi roadmap, fontossági sorrendben

1. Első használható read-only és fejlesztői Skillek: System Orientation után
   Workspace/fejlesztési segítség, explicit capability-határral.
2. Biztonságos cselekvési határ: előnézet, jóváhagyás, majd korlátozott író
   vagy rendszerműveleti Skillek.
3. Tulajdonosi folytonosság és tartósság: onboarding, recovery, backup és
   eszközcsere.
4. Kiadási integritás: System Integrity Guard a kezelt komponensekre.
5. Személyes macOS-képességek: hang, beszéd, kamera/videó, fájlkezelés és más
   eszközök, külön engedély- és Skill-határral.
6. Többplatformos bővítés: Windows és Linux adapterek, majd a rájuk épülő
   platform-specifikus Skillek.
7. Távoli és ökoszisztéma-funkciók: több eszköz, Remote Access, cloud provider,
   Trust Network, Agent és Task Orchestration.

E sorrend nem írja felül az Alkotmányt vagy a már rögzített biztonsági
határokat. Minden új Sprint továbbra is egyetlen, konkrét célra korlátozódik.
