# Remote Companion — Matrix / Element pilot

**Dátum:** 2026-08-12

**Állapot:** jóváhagyott, kapuzott közeli fejlesztési irány

**Munkaterület:** `COMMUNICATION 14.0`

**Első kiszolgáló:** állandó üzemre személyesen elfogadott Linux-gép

## Cél

Az ALL-is-One/Alíz távoli írásos kommunikációja már a teljes háromgépes,
decentralizált hálózat elkészülte előtt tesztelhető legyen. Nem készítünk
külön iOS- vagy Android-chatalkalmazást: az első kliens a kész Element
alkalmazás, a kommunikációs protokoll pedig Matrix.

```text
Element mobilon vagy desktopon
        ↕ Matrix E2EE
Alíz Remote Companion adapter
        ↓
ALL-is-One Core → Policy → Interaction / Task / Outcome
```

Az Element felület, nem authority és nem igazságforrás. A Matrix adapter nem
hozhat Core-döntést, nem gyárthat ApprovedActiont, és nem hajthat végre
platformműveletet.

## Helye a fejlesztési sorrendben

A Remote Companion nem várja meg a decentralizált frissítési és Trust
hálózatot. A platform Alpha-fejlesztéssel és a gépek közötti kapcsolat
kiépítésével párhuzamos, külön kapuzott tengely.

```text
macOS személyes Alpha ───────────────┐
Windows Alpha-paritás ───────────────┼→ közös gépi Interaction-szerződések
Linux Alpha + resident server ───────┘
                 │
                 ├→ COMMUNICATION 14.0 — Matrix/Element Remote Companion
                 │       14.0-A read-only állapot + üzenet
                 │       14.0-B folytonos beszélgetés + eredmény
                 │       14.0-C párosított, low-risk távoli kérés
                 │       14.0-D kapuzott high-risk távoli jóváhagyás
                 │
                 └→ COMMUNICATION 14.1 — ALL-is-One példánykapcsolat
                              ↓
                       TRUST / DISTRIBUTION
```

A `14.0-A` és `14.0-B` elindulhat, amikor a Linux szerverüzem igazolt. A
`14.0-C` csak eszköz- és munkamenet-azonosság, visszavonás, replay-védelem és
célgépi Policy-kapu után nyílhat meg. A `14.0-D` ugyanezt konkrét,
egyszer használható Core-kihívással és manuálisan választott tulajdonosi
biztonsági profillal egészíti ki. A `14.1` gép–gép protokoll ettől külön
marad.

## Miért Matrix / Element?

- kész iOS-, Android- és desktopkliens; nincs saját App Store-kiadás;
- nyílt protokoll és saját Linux homeserver lehetősége;
- végpontok közötti titkosítás és ellenőrizhető eszközök;
- kliens- és bot/adapter SDK-k;
- később lecserélhető saját kliensre a Core-szerződések módosítása nélkül.

Telegram, WhatsApp, Viber, Signal és iMessage később opcionális
értesítési/kommunikációs adapterként vizsgálható, de nem a kanonikus első
Remote Companion út. Egy szolgáltatói botcsatorna titkosítottsága nem azonos
a Core által ellenőrzött távoli authorityval.

## Kötelező biztonsági határok

1. **Egy általános Matrix-üzenet bemenet, nem automatikus engedély.** Egy
   hitelesített, párosított és megfelelő authorityval rendelkező eszköz
   konkrét Core-kihívásra adott válasza azonban érvényes jóváhagyási
   bizonyíték lehet. Az Interaction-válasz nem gyárt közvetlenül
   ApprovedActiont; a Core ellenőrzi és a Policy alapján dönt róla.
2. **A Core marad a kapu.** Minden intent a meglévő Canonical Intent,
   Operation Contract, Policy, Review és Outcome láncon halad át.
3. **High-risk nincs az első read-only/beszélgetési pilotban.** A későbbi
   `14.0-D` szakaszban egy chatben írt határozott „igen” is elegendő lehet,
   ha az egy még élő, pontos műveletet és következményt megjelenítő,
   egyszer használható Core-kihívásra adott reply; a küldő párosított,
   hitelesített és erre jogosult; a válasz nem játszható újra; valamint a
   tulajdonos biztonsági profilja ezt az adott műveletkörre engedélyezi.
4. **Eszközpárosítás és visszavonás kötelező.** Elveszett telefon vagy
   kompromittált Matrix-eszköz külön visszavonható legyen.
5. **Minimális payload.** Titok, API-kulcs, nyers hitelesítési adat,
   alkotmányos kulcsanyag vagy szükségtelen helyi tartalom nem kerülhet a
   csatornára.
6. **Nincs automatikus memória.** A távoli beszélgetés nem válik kanonikus
   Memoryvé külön, látható kiválasztás és elfogadás nélkül.
7. **Fail closed.** Ismeretlen eszköz, lejárt session, hiányzó kulcs,
   titkosítási hiba vagy kapcsolatvesztés esetén nincs művelet.
8. **A homeserver nem dönt.** A Linux szerver kézbesít és adaptert futtat;
   nem helyettesíti egyik célgép Core-ját vagy Policy-jét.

## Linux belépési kapu

A pilot csak akkor telepíthető a Linux gépre, ha személyesen igazolt:

- stabil hálózati cím vagy név és kontrollált elérési út;
- felügyelt service, automatikus újraindítás és boot utáni helyreállás;
- tartós tárolás, mentés és visszaállítási próba;
- titkok elkülönített, jogosultságvédett tárolása;
- időszinkron, lemezhely- és folyamatmonitor;
- naplórotáció és payloadminimalizált diagnosztika;
- frissítési és rollback eljárás;
- legalább 72 órás stabilitási próba kritikus hiba nélkül.

Az állandó szerverüzem nem jelent automatikusan internetes publikálást vagy
nyílt federációt. Az első pilot zárt otthoni/VPN környezetben maradhat.

## Sprintlétra

### COMMUNICATION 14.0-A — Encrypted Read-only Companion

- saját Matrix homeserver és privát, titkosított szoba;
- Alíz külön, minimális jogosultságú Matrix-identitása;
- ellenőrzött tulajdonosi Element-eszköz;
- read-only Core-állapot és szöveges értesítés;
- adapter-health, kézbesítési állapot, visszavonás és kill switch;
- sem intent, sem jóváhagyás, sem végrehajtás.

### COMMUNICATION 14.0-B — Conversational Companion

- írott kérés és válasz ugyanabban a távoli sessionben;
- kontextusablak csak a Core által engedett, lejáró beszélgetési állapotból;
- forrásjelölés: helyi Core-tény / AI-közreműködés / rendszerhiba;
- státusz-, feladat- és Outcome-megjelenítés;
- hangüzenet csak külön adatút- és megőrzési szerződés után.

### COMMUNICATION 14.0-C — Paired Low-risk Remote Intent

- visszavonható eszközidentitás és session-időkorlát;
- nonce, lejárat, replay-védelem és pontos célgép;
- csak allowlistelt low-risk műveleti kérés;
- Core review és célgépi Policy-döntés;
- látható eredmény vagy bizonytalan állapot; néma háttérfolytatás nincs;
- személyes Mac-, Windows- és Linux-elfogadás külön evidence-rekorddal.

### COMMUNICATION 14.0-D — Paired High-risk Remote Approval

- a Core előbb megjeleníti a pontos műveletet, célgépet, kockázatot és
  következményt egy egyedi `challenge_id` és lejárat mellett;
- a tulajdonos a párosított, ellenőrzött és megfelelő authorityjú Element-
  eszközről közvetlenül erre a kihívásra válaszolhat, például:
  **„Igen, ezt akarom.”**;
- a bizonyíték a válasz tartalmát a Matrix userhez, ellenőrzött eszközhöz,
  roomhoz, reply/event azonosítóhoz, célgéphez, műveleti digesthez,
  nonce-hoz és lejárathoz köti;
- a Core csak egyszer fogyaszthatja el; más művelethez, másik géphez vagy
  lejárat után nem használható;
- `recommended`/`strict` profilban a célgép további friss platform- vagy
  passkey-hitelesítést kérhet;
- `convenient`/`custom` profilban a tulajdonos manuálisan kijelölheti, mely
  high-risk műveletköröknél elegendő a párosított eszköz határozott válasza;
- az enyhébb profil látható „nem javasolt / saját felelősségre” jelzést kap,
  bármikor visszavonható, és a rendszer nem kapcsolhatja be automatikusan;
- Alapokmány-, alapidentitás- és Trust-gyökér változtatása továbbra is a
  saját, verziózott hitelesítési és ledger-folyamatát követi.

### Későbbi kiterjesztés

- egyszer használható jóváhagyási link saját VPN-en;
- passkey/WebAuthn vagy natív Face ID a klienseszközön;
- diktálás, távoli mikrofon és hangválasz;
- több célgép közötti, egyértelmű gépválasztás;
- saját Companion kliens csak akkor, ha az Element már ténylegesen korlátoz.

## Elfogadási minimum

Az első pilot akkor nevezhető tesztelhetőnek, ha:

1. a Linux szerver újraindítás után emberi beavatkozás nélkül helyreáll;
2. csak az ellenőrzött Element-eszköz látja a privát szobát;
3. Alíz read-only állapota forrás- és időjelölten megérkezik;
4. visszavonás után a korábbi eszköz nem kap új állapotot;
5. titkosítási vagy session-hibánál a rendszer megtagad, nem visszaesik
   titkosítatlan módba;
6. az adapter leállítása nem állítja le és nem sérti a Core-t;
7. a felhasználó személyesen elfogadja a kézbesítést, érthetőséget és
   visszavonást az Acceptance Registryben;
8. a `14.0-D` külön negatív tesztje bizonyítja a lejárt, másik művelethez
   tartozó, másik eszközről érkező és újrajátszott „igen” megtagadását.
