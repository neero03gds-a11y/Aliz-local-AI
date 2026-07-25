# Windows Development — átvételi napló

## 2026-07-25 — PLATFORM 1.6-A Windows Local Principal Adapter

**Átadott commit:** `0a22a49 feat(platform): add Windows local principal adapter`

**Mac_Codi döntése:** elfogadva.

A Windows token átlátszatlan SID-je a közös `LocalPlatformPrincipal` szerződésre fordul. A megvalósítás nem kezel nevet, jelszót vagy biometrikus adatot, és nem módosít Core-, Storage- vagy végrehajtási állapotot.

**Következő megnyitható lépés:** `PLATFORM 1.6-B — Windows Session Safety Signal` a `codex/windows-platform-1.6-b` ágon.

## 2026-07-25 — PLATFORM 1.6-B Windows Session Safety Signal

**Átadott forráscommit:** `1b570e3 feat(platform): add Windows session safety signal`

**Mac_Codi döntése:** elfogadva, a közös `main`-be integrálva.

A `WindowsSessionMonitor` a natív `WM_WTSSESSION_CHANGE` üzenetből kizárólag
a `session.locked` és `session.unlocked` platformsemleges eseményt fordítja.
Nem kérdez le és nem kezel felhasználói hitelesítőadatot, nem zárolja vagy
oldja fel a Windowst, és nem ír semmilyen tartós állapotot.

**Átvételi pontosítás:** a natív `start()` / `stop()` ellenőrzés csak Windows
rendszeren futhat. Az átvétel során ezt a tesztet feltételes Windows-tesztté
tettük; a platformfüggetlen eseménytérkép ellenőrzése Macen is sikeres volt.

**Következő nyitható Windows-lépés:** `PLATFORM 1.6-C — Windows Principal
Adapter Integration`, kizárólag friss `main` alapból és új review-kéréssel.
Ez még nem owner-binding: csak a meglévő, átlátszatlan Windows SID-principal
kerül a közös Platform Adapter szerződésre.
