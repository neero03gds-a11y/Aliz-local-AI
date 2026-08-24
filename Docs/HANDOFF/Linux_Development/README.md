# Linux Development — átadási és integrációs rend

## Cél

Ez a mappa a Linux_Codi és a Mac_Codi közötti, Gitben követhető Linux-
fejlesztési átadás kanonikus dokumentációs helye. A forráskód nem ebben a
mappában cserél gazdát: Linux_Codi külön Git-ágon dolgozik, Mac_Codi pedig
ellenőrzi és integrálja az elfogadott változást.

## Aktuális gép

- host: `192.168.0.41`
- SSH-felhasználó: `szabog`
- operációs rendszer: Ubuntu 26.04 LTS, x86_64
- projekt: `/home/szabog/ALL-is-One_Project`
- kiinduló commit: `5c16f8dc43f6ea7104c1695d5fb5322c27fb0dc8`
- SSH: működik a külön Mac→Linux fejlesztői kulccsal
- rendszercsomagok: a bootstrap még nincs befejezve
- alvás/hibernálás: még nincs véglegesen beállítva

## Szerepek

- **Linux_Codi:** kizárólag Linux-specifikus adapter-, Integration-, Skill-,
  runtime- és Distribution-munka, helyi Linux-teszttel.
- **Mac_Codi:** közös szerződés- és hordozhatósági review, átvételi döntés,
  kanonikus `main`-integráció.
- **Felhasználó:** fejlesztési irány, személyes Linux-próba és jelentős
  rendszermódosítás jóváhagyása.

## Kötelező ágszabály

```text
main
  └── csak Mac_Codi által átvett, tesztelt közös forrás

codex/linux-<workstream>
  └── Linux_Codi elkülönített munkaterülete
```

Linux_Codi nem pushol közvetlenül `main`-re. Nem dolgozik Windows- vagy
macOS-ágból, és nem másol teljes projektmappát másik gép fölé.

## Kötelező átadási ciklus

1. Friss, tiszta `main` ellenőrzése.
2. Új `codex/linux-…` ág létrehozása.
3. Pontosan egy előre kijelölt, öt lépésből álló csomag implementálása.
4. Célzott Linux-tesztek, hordozható szerződéstesztek és `git diff --check`.
5. Kis, beszédes commit; közvetlen `main` push tilos.
6. A [REVIEW_REQUEST.md](REVIEW_REQUEST.md) teljes kitöltése.
7. Megállás Mac_Codi átvételére. A következő ötös csomag csak a review,
   a Git-rögzítés és a kanonikus `main`-integráció után nyitható meg.
8. Elfogadás után az eredmény az [ACCEPTANCE_LOG.md](ACCEPTANCE_LOG.md)
   fájlba kerül.

## Változatlan rendszerhatárok

- A Platform csak natív tényt és képességet fordít.
- A Platform nem értelmez célt, nem dönt, és nem hajt végre felhasználói
  műveletet.
- A Skill felhasználói célt képez le közös műveleti szerződésre.
- Az Integration csak Core által kiadott, egyszer használható engedéllyel
  hajthat végre műveletet.
- Shell-parancs vagy általános terminál nem válhat felhasználói végrehajtási
  kerülőúttá.
- Jelszó, token, SSH-kulcs, providerkulcs és személyes útvonal nem kerülhet
  Gitbe, fixture-be vagy naplóba.
- `integrity_manifest.json` csak Mac_Codi végső átvétele után regenerálható.

## Tiltott párhuzamos területek

Linux_Codi nem módosíthatja:

- `Visual/`, `Presentation/` vagy Blender-források;
- `Platform/macOS/` és `Platform/Windows/`;
- Core-döntési, Security- vagy Policy-szabályok új jelentése;
- Windows/macOS Distribution-csomagok;
- a kanonikus integritási manifestet átvétel előtt.

Az aktuális feladat és teljes felzárkóztatási létra:
[CURRENT_TASK.md](CURRENT_TASK.md). A gép előkészítése:
[ENVIRONMENT_BOOTSTRAP.md](ENVIRONMENT_BOOTSTRAP.md).
