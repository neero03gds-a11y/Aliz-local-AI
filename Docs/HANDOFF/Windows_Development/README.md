# Windows Development — átadási és integrációs rend

## Cél

Ez a mappa a Windows_Codi és a Mac_Codi közötti, GitHubon követhető fejlesztési átadás dokumentációs helye. A mappa **nem** kódátadási hely: a forráskód mindig dedikált Git-ágon érkezik.

## Szerepek

- **Windows_Codi:** Windows-specifikus adapter- és Skill-munka, helyi Windows teszt, dokumentált átadási kérés.
- **Mac_Codi:** integrációs felelős; szerződés- és hordozhatósági review, Mac-oldali ellenőrzés, átvételi döntés, végleges `main`-integráció.
- **Felhasználó:** fejlesztési irány, sprintindítás, személyes platformteszt és termékhasználhatósági döntés.

## Ágszabály

```text
main
  └── csak Mac_Codi által átvett, tesztelt, végleges közös forrás

codex/windows-<workstream>
  └── Windows_Codi munkaterülete; ide kerülhetnek köztes, WIP commitok is
```

Windows_Codi nem pushol közvetlenül `main`-re. Mac_Codi sem írja át a Windows ágat: review-t és átvételi döntést ad, majd az elfogadott változást integrálja a `main`-be.

## Kötelező átadási ciklus

1. Windows_Codi a kijelölt `codex/windows-…` ágat a friss `main`-ből indítja.
2. Pontosan egy előre kijelölt, öt lépésből álló csomagot készít el; közben
   kisebb, leírható commitokat pusholhat a saját ágára.
3. A batch végén kitölti a `REVIEW_REQUEST.md` fájlt: commit, érintett fájlok, tesztek, ismert korlátok és személyes tesztigény.
4. Mac_Codi a **Windows-ágról** ellenőriz, nem dokumentum-másolatból.
5. Az átvételi döntés bekerül az `ACCEPTANCE_LOG.md`-be.
6. Csak elfogadás után kerül a változás `main`-re; ezután mindkét oldal a friss `main`-ről indul tovább.
7. A következő ötös csomag a review, a Git-rögzítés és a kanonikus
   `main`-integráció előtt nem nyitható meg.

## Változatlan biztonsági szabályok

- Platform csak natív tényt és képességet fordít; nem dönt és nem hajt végre.
- A Core dönt és ellenőriz; a Skill célt képez le; az Integration kizárólag Core által kiadott, egyszer használható engedély alapján hajthat végre.
- A baseline manifestet csak a végleges, Macen is átvett forrásból generáljuk újra, majd mindkét platformon ellenőrizzük.
- Személyes, látható Windows-művelet kizárólag a felhasználó explicit kérésére és a megfelelő Action Review után történhet.

## Aktuális ág és feladat

Az aktuális kijelölt munkaterület: `W7 — PLATFORM / VOICE-W`. Az új ág csak a
friss kanonikus `main` alapján nyitható meg.

Részletes, jelenleg engedélyezett feladat: [CURRENT_TASK.md](CURRENT_TASK.md). Az átadáskor használandó sablon: [REVIEW_REQUEST.md](REVIEW_REQUEST.md).
