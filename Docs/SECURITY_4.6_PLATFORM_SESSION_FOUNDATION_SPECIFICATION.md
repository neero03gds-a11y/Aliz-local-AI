# SECURITY 4.6 — Platform Session Safety Foundation

**Állapot:** elkészült és személyes macOS-teszttel ellenőrzött — 2026-07-25
**Cél:** az ALL-is-One saját, nem személyes munkamenet-korlátozását a
platform tényleges zárolási/alvási állapotához igazítani.

## Vezérelv

Az ALL-is-One nem épít második jelszó- vagy biometrikus rendszert. A macOS
marad a képernyőzár, Touch ID és jelszó gazdája. Az ALL-is-One kizárólag azt
a nem titkos, platform által szolgáltatott tényt használhatja, hogy a helyi
munkamenet aktív, zárolt, alvó vagy ismeretlen állapotú.

```text
macOS Session Signal
        ↓
Platform Event
        ↓
Core Session Safety
        ↓
Interaction / Action határ
```

## Hatókör

### 1. PLATFORM 1.6 — macOS Session State Signal

A Platform egy read-only, platformsemleges eseményszerződésen közölje a
macOS-munkamenet állapotának biztonság szempontjából lényeges változásait:

- `session.locked`;
- `session.unlocked`;
- a meglévő `hardware.system_will_sleep`;
- a meglévő `hardware.system_did_wake`.

A Platform csak az eseményt fordítja. Nem értelmezi, ki a tulajdonos, nem kér
jelszót, nem mutat UI-t és nem módosít rendszerbeállítást.

### 2. SECURITY 4.6 — Local Session Safety Service

Platformfüggetlen, nem perzisztens állapotgép:

- `active` — a platform szerint használható, a Core az adott futásban kapott
  felhasználói interakciót;
- `restricted` — zárolás, alvás vagy későbbi inaktivitási határ miatt az
  ALL-is-One nem kezdeményezhet új műveletet és nem jeleníthet meg érzékeny
  eredményt;
- `unknown` — még nincs ellenőrizhető platformjelzés; nem állítható, hogy a
  munkamenet biztonságosan aktív.

A Security Service csak saját korlátozást ad ki. Nem állítja, hogy egy adott
ember személyazonosságát bizonyította.

Az első, helyi fejlesztői felületen a felhasználó ezt az ALL-is-One saját
**szüneteltetése** és **folytatása** gombjával is vezérelheti. Ez puha
korlátozás: nem zárolja fel és nem zárolja le a macOS-t, nem kér hitelesítési
adatot, és csak az ALL-is-One adott futásának állapotát módosítja.

### 3. Core és Interaction határ

- A Core a Platform eseményeit továbbra is fogadja és a Session Safety állapotát
  frissíti.
- A Self Modelben láthatóvá válik a Session Safety állapota és forrása.
- A későbbi Action/Interaction út kizárólag a Security által `active` állapotú
  munkamenetben kérhet végrehajtási jóváhagyást.
- `restricted` állapotban a Core AI Interaction határa nem küldhet AI-kérést
  provider felé; az olvasható rendszerállapot ettől még megmarad.
- A felhasználó explicit üzenete vagy gombnyomása továbbra is kérés, nem maga a
  személyazonosítás.

## Kockázati irány (nem teljes Policy Engine)

| Művelet | Várt kezelés az aktív, feloldott platformon |
| --- | --- |
| Low: olvasás, megmutatás, megnyitás | egyértelmű felhasználói kérés után használható |
| Medium: létrehozás, írás, átnevezés | látható megerősítés szükséges |
| High: törlés, jogosultság, kulcs, távoli érzékeny adat | külön, későbbi Policy által előírt erősítés |

Ez nem vezet be automatikus, korlátlan engedélyt. A platform feloldott
állapota nem helyettesíti a Core ActionProposal és a látható felhasználói
szándék határát.

## Kizárások

- nincs jelszó-, Touch ID- vagy biometrikus adat olvasása, tárolása vagy
  továbbítása;
- nincs saját ALL-is-One belépési képernyő;
- nincs felhasználói lokáció vagy telefonkövetés;
- nincs alkalmazásindítás, fájlírás vagy törlés;
- nincs Identity-onboarding vagy tartós személyes konfiguráció;
- nincs Protected Workspace / backup / visszaállítási mechanizmus.

## Kötelező ellenőrzés

1. A macOS platformjel fordítása tesztelt, nem igényel széles rendszerjogot.
2. A Security állapotgép teszteli a lock, unlock, sleep és wake átmeneteket.
3. A Core Self Model csak ténylegesen megfigyelt állapotot jeleníthet meg.
4. A korlátozott vagy ismeretlen állapotban a későbbi Action-határ nem adhat
   ki végrehajtható engedélyt.
5. Minden teszt fake platformjellel futtatható; az élő macOS próba külön,
   személyes tesztként történik.
