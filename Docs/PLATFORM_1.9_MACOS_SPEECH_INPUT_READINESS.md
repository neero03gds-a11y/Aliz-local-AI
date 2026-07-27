# PLATFORM 1.9 — macOS Speech Input Readiness

**Állapot:** helyi implementáció és célzott teszt kész; Git-rögzítés előtt
**Dátum:** 2026-07-27

## Cél

A Platform fordítóként hiteles, csak olvasható tényeket szolgáltat arról, hogy
a macOS képes-e majd egy későbbi, kifejezetten felhasználó által indított
hangbevitelre.

## Szolgáltatott tények

- a Speech.framework és az AVFoundation jelenléte;
- a mikrofon rendszerengedélyének állapota;
- a Speech Recognition rendszerengedélyének állapota;
- a macOS által támogatott felismerési locale-ok;
- a magyar `hu_HU` locale elérhetősége;
- a következő állapotok egyike: natív keretrendszer hiányzik, engedély még
  nem eldöntött, elutasított, vagy explicit integrációra kész.

## Biztonsági határ

Az olvasás a macOS `authorizationStatus` lekérdezéseire épül. Nem indít
mikrofont, nem kezd hangrögzítést, nem kér engedélyt, nem küld hangot
hálózatra, és nem hoz létre háttérhallgatót.

## Következő függő lépés

Az `INTEGRATIONS 13.6 — Push-to-talk` kizárólag akkor kezdhető meg, ha a
Platform tényei szerint a hangbevitel explicit integrációra kész, vagy a
felhasználó külön, látható rendszerengedélyezési folyamatban engedélyezi azt.
