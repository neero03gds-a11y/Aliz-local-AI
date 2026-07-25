# Windows Development — átvételi napló

## 2026-07-25 — PLATFORM 1.6-A Windows Local Principal Adapter

**Átadott commit:** `0a22a49 feat(platform): add Windows local principal adapter`

**Mac_Codi döntése:** elfogadva.

A Windows token átlátszatlan SID-je a közös `LocalPlatformPrincipal` szerződésre fordul. A megvalósítás nem kezel nevet, jelszót vagy biometrikus adatot, és nem módosít Core-, Storage- vagy végrehajtási állapotot.

**Következő megnyitható lépés:** `PLATFORM 1.6-B — Windows Session Safety Signal` a `codex/windows-platform-1.6-b` ágon.
