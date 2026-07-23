# AI 6.1 — OpenAI Provider Adapter

**Állapot:** elkészült és élőben ellenőrzött
**Dátum:** 2026-07-23
**Előfeltétel:** `SECURITY 4.5`, Core Provider Contract, `INTERACTION 5.2`

## Cél

Az első távoli, cserélhető AI-provider adapter előkészítése az OpenAI
Responses API-hoz. Az adapter a meglévő `AIProvider` szerződést valósítja meg;
a Core nem ismeri a GPT-modellneveket, a HTTP-hívást és az API-kulcsot.

## Határ

```text
Core
  ↓ explicit provider + explicit model
Remote Provider Security
  ↓ permitted RemoteTransmissionDecision
OpenAI Provider Adapter
  ↓ Keychain credential + HTTPS Responses request
OpenAI Responses API
```

Az adapter kizárólag akkor kérheti ki a saját Keychain-hitelesítő adatát, ha a
`SECURITY 4.5` engedélyezési döntése `permitted`. A titok sem Core-állapotba,
sem EngineConfigba, sem diagnosztikába vagy Gitbe nem kerülhet.

## Első verzió hatóköre

1. Explicit `provider_id="openai"` és explicit modellnév; nincs alapértelmezett
   modell, automatikus választás vagy fallback.
   Az első helyileg engedélyezett tesztmodellek: `gpt-5.6-sol`,
   `gpt-5.6-terra` és `gpt-5.6-luna`. A kérés mindig ezek egyikét nevezi meg
   kifejezetten; az ALL-is-One nem választ helyettük.
2. HTTPS `POST /v1/responses`, Bearer hitelesítéssel.
3. Egyetlen, szöveges `input`, amely csak a külön jóváhagyott felhasználói
   üzenetet tartalmazza. A távoli, többfordulós Session és a
   `VerifiedSessionContext` továbbítása nem része ennek az első adapternek.
4. `store: false`, nincs `previous_response_id`, nincs eszköz, fájl, kép,
   webkeresés, funkcióhívás vagy háttérfeldolgozás.
5. Válaszszöveg, szolgáltatói request-azonosító és strukturált hibaállapot
   visszaadása a meglévő `AIProviderResponse` szerződésen át.
6. A kliens a Core request-azonosítóját `X-Client-Request-Id` fejlécként
   továbbíthatja, hogy a diagnosztika tartalommentesen összekapcsolható legyen.

## Providerprofil

Az OpenAI-profil nem titkos részei:

- `provider_id`: `openai`;
- endpoint: `https://api.openai.com/v1`;
- opcionális szervezet- és projektreferencia;
- explicit megengedett modelllista.

Az API-modellek és az elérhetőség fiók-, projekt- és időfüggőek, ezért a
fejlesztés nem rögzít modellnevet mint állandó rendszerigazságot. A tulajdonos
választ modellt az első élő konfiguráció során.

## Kötelező biztonsági viselkedés

- Hiányzó profil, titok, jóváhagyás vagy tiltott adatkategória esetén **nincs
  hálózati hívás**.
- A diagnosztika csak a `Remote Request Summary` adatait mutatja: cél,
  modell, `route: remote`, adatkategóriák, jóváhagyás és eredmény.
- Az AI-válasz eredete továbbra is `AI_GENERATED`; a provider nem ALL-is-One
  és nem döntéshozó.
- A HTTP- vagy API-hiba `ProviderErrorCode`-dá alakul; a titok és a kérés
  tartalma nem kerül hibaüzenetbe.
- A CLI felhős kérése csak az explicit `--approve-remote` kapcsolóval indulhat;
  ennek hiányában a Core `remote_transmission_denied` választ ad még a
  hálózati hívás előtt. Az élő tesztnek minden alkalommal egyértelműen jeleznie
  kell, hogy adat távozik a készülékről az OpenAI felé.

## Kizárások

- API-kulcs létrehozása, felhasználói regisztráció vagy személyes konfiguráció;
- automatikus modellválasztás, modellek listázása vagy költségoptimalizálás;
- tool calling, agent, fájl- vagy képfeltöltés, webkeresés, hang vagy streaming;
- Memory, Knowledge, State, workspace vagy napló automatikus távoli küldése;
- tartós beszélgetési előzmény vagy távoli végrehajtás.

## Kötelező tesztek

1. A Security döntés elutasítása esetén a HTTP-transzport nem hívódik meg.
2. Az engedélyezett kérés Bearer fejléccel, `store: false`-szal és kizárólag
   szöveges inputtal készül.
3. A válaszból csak szöveg és biztonságos, tartalommentes metaadat kerül ki.
4. Időtúllépés, hálózati hiba, 401/403, 429 és érvénytelen válasz strukturált
   providerhibát eredményez.
5. A teljes tesztkör nem használ valódi API-kulcsot vagy hálózati OpenAI-kérést.

## Megvalósítás és élő ellenőrzés

A tulajdonos helyben, a macOS Keychainben tárolja a saját OpenAI API-kulcsát
az `main.py configure-openai` rejtett beviteli parancsával. A kulcsot nem
osztja meg a fejlesztővel vagy a beszélgetéssel. Az adapter helyi egységtesztje
ellenőrzi a Responses API-kérés alakját, a `store: false` értéket, a titok
nélküli hibakezelést és azt, hogy jóváhagyás nélkül a Core nem hív providert.

Az első élő, tudatos teszt sikeresen lefutott a `gpt-5.6-luna` modellel. Csak
a felhasználó által megadott rövid üzenet hagyta el a gépet, `provider:
openai`, `route: remote` és `--approve-remote` jelöléssel. A teszt nem küldött
fájlt, memóriát, State-et, Knowledge-et, projektmappát vagy beszélgetési
előzményt.

## Hivatalos API-alap

Az OpenAI hivatalos dokumentációja szerint a Responses API közvetlen
modellkérésekhez használható, Bearer hitelesítést alkalmaz, és támogatja az
opcionális szervezet- illetve projektfejléceket. A standard `Responses` tárolási
viselkedés miatt az adapternek explicit `store: false` értéket kell küldenie.
Források: OpenAI API Overview és Responses API referencia.
