# INTEGRATIONS 13.6-A — macOS Speech Input Permission Gate

**Állapot:** helyi implementáció és célzott teszt kész; személyes macOS-engedélyteszt és Git-rögzítés előtt
**Dátum:** 2026-07-27

## Cél

A későbbi push-to-talk előtt az ALL-is-One kizárólag egy külön, magas
láthatóságú és Core által jóváhagyott műveletben kérhesse a macOS mikrofon- és
Speech Recognition-rendszerengedélyt.

## Lánc

```text
PLATFORM 1.9: permission_not_determined
        ↓
MacOSSpeechInputPermissionSkill
        ↓
Core medium-policy javaslat + aktív tulajdonosi munkamenet
        ↓
egyszer használható ApprovedAction
        ↓
macOS rendszerengedély párbeszédablakai
```

Technikailag a jóváhagyott kérés egy rövid életű, helyi
`ALL-is-One Speech Permission.app` segédalkalmazásból indul. A bundle két
macOS által kötelező használati leírást tartalmaz (`NSMicrophoneUsageDescription`
és `NSSpeechRecognitionUsageDescription`), ezért a macOS a saját, látható
engedélyező felületét jelenítheti meg. A segédalkalmazás a rendszer ideiglenes
mappájában készül; nem a projekt része és nem tárol hangot. Az indítás a
macOS Launch Servicesen keresztül történik, hogy a rendszer a bundle saját
azonosságát és használati leírásait alkalmazza.

## Kizárások

- nincs mikrofonindítás vagy hangrögzítés;
- nincs beszédfelismerési kérés;
- nincs háttérhallgatás;
- nincs automatikus engedélykérés;
- nem kerüli meg a macOS saját engedélykérő felületét.

## Határ a jogosultsági modellben

Az engedélykérés `local`, medium kockázatú művelet: csak a macOS saját
párbeszédablakát indíthatja el, és továbbra is külön Core-javaslatot,
jóváhagyást és aktív helyi tulajdonosi munkamenetet igényel. Nem minősül
személyesadat-kezelésnek, mert ebben a lépésben sem hangrögzítés, sem
hangadat, sem transzkripció nem kerül a rendszerbe.

A későbbi mikrofonhasználat és beszédfelismerés önálló, szigorúbb műveleti
szerződést és Policy-besorolást kap; ezt az engedélykérés nem örökli át.

## Következő lépés

Személyes teszt után, csak jóváhagyott állapotban készülhet el az
`INTEGRATIONS 13.6-B — Push-to-talk Transcription`.
