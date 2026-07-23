# SECURITY 4.5 — Remote Provider Security Foundation

**Állapot:** implemented
**Dátum:** 2026-07-23
**Előfeltétel:** `SECURITY 4.1`–`4.4`, `INTERACTION 5.2`, Core Provider Contract

## Cél

Az ALL-is-One első távoli AI-providerének biztonsági előfeltételei. A sprint
nem küld adatot hálózatra és nem valósít meg OpenAI API-adaptert. Egy
platformfüggetlen szerződést ad, amely kimondja: távoli kérés kizárólag
konfigurált providerprofil, platformos titoktárban jelenlévő hitelesítő adat,
modell-szabályzat és a pontos kéréshez kötött kifejezett jóváhagyás mellett
lehetséges.

## Alapelv

> A provider cserélhető képességszolgáltató. Az ALL-is-One identitása,
> memóriája, szabályai és döntései a Core-ban maradnak.

## Hatókör

1. Nem titkos `RemoteProviderProfile`: providerazonosító, endpoint,
   opcionális szervezet- és projektreferencia, valamint explicit modellpolicy.
2. `RemoteProviderSecurityService`: konfiguráció, hitelesítő adat jelenléte,
   megengedett adattípusok és egyszeri jóváhagyás determinisztikus értékelése.
3. A macOS Keychain platformadaptere a távoli provider titkához. A Core csak
   a titok meglétét kérdezheti; a titok értékét nem látja és nem naplózza.
4. Tartalommentes `Remote Request Summary` diagnosztika: cél, modell, útvonal,
   küldött adatkategóriák, jóváhagyási állapot és indoklás.
5. Alapértelmezett küldhető adatkategóriák: explicit felhasználói üzenet és
   ellenőrzött Session Context. Memory, helyi fájl és projektmunkaterület
   explicit jövőbeli szabályzat nélkül tiltott.

## Kizárások

- valós OpenAI API-kérés, API-kulcs vagy felhasználói regisztráció;
- kulcs felvétele CLI-n vagy JSON-konfigurációban;
- automatikus remote fallback, modellválasztás vagy küldési jóváhagyás;
- Memory, fájl, workspace, napló vagy személyes konfiguráció távoli küldése;
- AI-alapú döntés, Skill-végrehajtás, távoli vezérlés vagy beszélgetési
  előzmény perzisztálása.

## Készrejelentés

1. A remote kérés csak explicit providerprofil és modellpolicy mellett
   értékelhető.
2. A hiányzó hitelesítő adat, hiányzó vagy nem egyező jóváhagyás és tiltott
   adatkategória külön, magyarázható státuszt ad.
3. A macOS adapter a Keychaint használja; a titok nem kerül Core-állapotba,
   EngineConfigba, diagnosztikába, logba vagy Gitbe.
4. A diagnosztikai összefoglaló a tényleges tartalom nélkül mutatja, mit
   küldene ki a rendszer.
5. Célzott és teljes tesztkör igazolja a határokat.

## Következő függőség

Az `AI 6.1 — OpenAI Provider Adapter` a fenti engedélyezési döntés nélkül nem
indíthat hálózati kérést. A provider csak a saját platformadapterén keresztül
olvashatja a saját titkát, és ugyanazt a `VerifiedSessionContext` szerződést
kapja, mint a helyi provider.

## Megvalósítási eredmény

- A platformfüggetlen `RemoteProviderSecurityService` explicit providerprofilt,
  modellpolicyt, titok-jelenlétet, adattípusokat és egy kéréshez kötött
  jóváhagyást ellenőriz. Nem fér hozzá a hitelesítő adat értékéhez, és nem
  tartalmaz hálózati kódot.
- Az `Remote Request Summary` diagnosztika kizárólag cél-, modell-, útvonal-
  és adatkategória-metaadatot mutat; a felhasználói üzenet és a Session Context
  tényleges tartalmát nem.
- A `MacOSRemoteProviderCredentialStore` a meglévő natív Keychain-helper
  külön szolgáltatásnevével tárol távoli provider titkot. A valós Keychain
  round-trip ideiglenes, nem személyes értékkel sikeres volt, majd a
  tesztbejegyzés törlődött.
- A Core csak a Security szolgáltatás döntését kéri; nem jut hozzá titokhoz,
  és a remote engedélyezési értékelés nem hoz létre döntési-, memória- vagy
  tárolórekordot.
