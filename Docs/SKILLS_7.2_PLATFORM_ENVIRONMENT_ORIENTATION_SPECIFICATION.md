# SKILLS 7.2 — Platform & Development Environment Orientation

**Állapot:** elkészült és ellenőrzött  
**Dátum:** 2026-07-23  
**Előfeltétel:** `PLATFORM 1.4`, `CORE 3.6`

## Cél

Közérthető, platformfüggetlen, read-only képet ad arról, hogy az aktuális
Platform Discovery szerint milyen helyi alkalmazások és fejlesztői eszközök
állnak rendelkezésre.

## Bemenet és igazságforrás

A Skill nem importál platformadaptert és nem vizsgálja közvetlenül a
fájlrendszert. Kizárólag a Core Self Modeljének Capability Registryből származó
állításait olvassa.

## Kimenet

- platform-azonosítás;
- telepített alkalmazások száma és ellenőrizhető, adatminimalizált leltára;
- szerepkörrel jelzett helyi eszközök, például `version_control`, `editor` vagy
  `search`;
- közérthető összefoglaló, amely egyértelműen kimondja a read-only határt.

## Kizárások

- alkalmazásindítás, Finder-, VS Code-, Git- vagy Shortcuts-vezérlés;
- fájl- vagy munkaterületolvasás;
- AI-provider hívása;
- automatikus eszközválasztás;
- macOS-specifikus logika a Core-ban vagy a Skillben.

## Többplatformos szerződés

A Skill nem alkalmazásnevekre épül. A macOS, Windows vagy Linux adapter a
saját módján tölti fel az `application_catalog` és `tool_catalog` platformos
megfigyelését; a Skill kizárólag az ezekből képzett platformfüggetlen
Capability Registryt értelmezi.

## Készrejelentési feltételek

1. A Skill csak Self Model-adatot olvas.
2. A kimenetben egyetlen alkalmazáshely vagy fájltartalom sem szükséges.
3. A Capability Registryből érkező eszközszerepek jelennek meg, nem
   hardcode-olt macOS alkalmazásnevek.
4. A tesztek igazolják, hogy nincs döntési napló, írás vagy külső művelet.

## Ellenőrzés

- Élő macOS-futtatásban a Skill a platformot, a 208 alkalmazásból álló
  leltár méretét, valamint a Docker, Git, Ollama, Python, ripgrep, Shortcuts
  és VS Code rendelkezésre állását közérthetően jelezte.
- A normál nézet nem sorolja fel a technikai rendszeralkalmazásokat; a teljes,
  adatminimalizált alkalmazásleltár csak diagnosztikai kimenetben érhető el.
- A futás alatt nem indult vagy vezérlődött külső alkalmazás, és nem történt
  AI- vagy hálózati kérés.
- Teljes projekt-tesztkör: **98 teszt sikeres**.
