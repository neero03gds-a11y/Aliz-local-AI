# INTEGRATIONS 13.6-B — macOS egyszeri hangátírási alap

**Állapot:** In Progress — helyi, célzott tesztekkel ellenőrizve; személyes
macOS teszt és Git-rögzítés előtt.

## Cél

Egy felhasználó által láthatóan indított, rövid macOS beszédfelismerési
kísérlet legyen elérhető a már meglévő Core döntési láncon keresztül. Ez nem
folyamatos figyelés és nem a Dashboard kezelőfelülete.

## Lánc

```text
Dashboard / későbbi Interaction
  -> Core Operation Contract: macos.speech.transcribe_once
  -> medium Policy + explicit, egyszer használható ApprovedAction
  -> macOS Speech Transcription Integration
  -> átmeneti átirat vissza a hívó felülethez
```

Az Integration csak macOS-en, `hu_HU` locale-lal és csak a már
`ready_for_explicit_integration` állapotú Platform-képesség után próbálkozhat.

## Adat- és biztonsági határ

- A felvétel legfeljebb egy rövid, 12 másodperces natív próbálkozás.
- Hangfájl nem keletkezik.
- Az átirat nem kerül a Core Action Execution auditba és nincs tartós tárolása.
- Az audit csak az actiont, paramétereit, idejét és a tartalommentes technikai
  kimenetet tartja nyilván.
- A háttérhallgatás, automatikus újrapróbálkozás, providerhez küldés és
  képernyő-/vágólap-tartalom hozzáférése nincs ebben a munkában.

## Következő függőség

A személyes teszthez a későbbi Dashboard push-to-talk felülete hívja majd ezt
a Skill–Core–Integration láncot. A Dashboard feladata kizárólag a látható
indítás, az átirat szerkeszthető üzenetmezőbe helyezése és a külön üzenetküldés
marad; nem kap közvetlen mikrofon- vagy Core-kerülő jogosultságot.
