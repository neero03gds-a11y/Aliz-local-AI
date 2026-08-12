# Platform- és Developer Alpha-paritás

**Mérési időpont:** 2026-08-12

**Referencia:** a jelenlegi, kanonikus macOS Developer Alpha állapota = 100%

**Jelleg:** mérnöki készültségi becslés; nem tesztsikerarány és nem
személyes elfogadási státusz

## Összesített állapot

| Platform | Képességparitás a jelenlegi Machez képest | Telepíthető, személyesen használható Alpha |
| --- | ---: | ---: |
| macOS | 100% referencia | 100% referencia, további személyes finomításokkal |
| Windows | 65–70% | 45–50% |
| Linux | 50–55% | 30–35% |

A tartomány azért indokolt, mert a közös Core- és szerződésréteg teljesen
megosztott, miközben a natív végrehajtás, telepítés és személyes bizonyíték
platformonként külön készül. Egy automatizált teszt sikere nem helyettesíti a
natív vagy személyes elfogadást.

## Területi összevetés

| Terület | macOS | Windows | Linux |
| --- | ---: | ---: | ---: |
| Közös Core, Policy és műveleti szerződések | 100% | 100% | 100% |
| Discovery és rendszerfigyelés | 100% | ~90% | ~85% |
| Principal és munkamenet-biztonság | 100% | ~65% | ~70% |
| Alkalmazás- és fájlkezelés | 100% | ~70% | ~30% |
| Hang, AI és credential-integráció | 100% | ~20% | ~15% |
| Dashboard, resident runtime és telepítő | 100% | ~30% | ~15% |

## Windows

Kanonikusan integrált:

- W1 — Dashboard Contract Validation;
- W2 — Explorer-, dokumentum- és alkalmazásműveletek;
- W3 — fájl-, szövegfájl- és mappalétrehozás, fájlmásolás;
- W4 — mozgatás és helyreállítható UTF-8 szövegszerkesztés.

A W4 technikai kapu elfogadott és a `main` része. Az élő, ékezetes fájlnévvel
végzett személyes Windows-próba külön `personally_accepted` bizonyíték marad;
az integráció önmagában nem állítja ezt késznek.

Következő sorrend: W5 Recycle Bin/restore → W6 fresh authentication → W7
voice/AI/credential → W8 Developer Alpha distribution → W9–W10 személyes és
cross-platform elfogadás.

## Linux

Kanonikusan integrált:

- L0 — fejlesztői környezet;
- L1 — adapter és Discovery;
- L2-A/B — process, network, power, device, service és local-AI monitorok;
- L3 — principal és session safety;
- L4-A — fájlkezelő, dokumentum és Discovery-igazolt alkalmazás megnyitása.

Az L4-A technikai és élő Lubuntu-próbája elfogadott. Ez még nem teljes Linux
Alpha személyes elfogadás.

Következő sorrend: L4-B ablak/vágólap/értesítés → L5 fájlműveleti paritás →
L6 voice/AI/credential → L7 Dashboard Gateway → L8 distribution → L9–L10
személyes Alpha és cross-platform paritás.

## Százalékfrissítési szabály

A becslés csak dokumentált átvétel után változhat. Kötelezően külön kezeljük:

1. `implemented` — a platformos kód és célteszt elkészült;
2. `integrated` — a közös `main` része és hordozható regressziója megfelel;
3. `operational` — natív platformon igazolt;
4. `personally_accepted` — Gábor a felhasználói eredményt személyesen
   elfogadta;
5. `release_accepted` — a teljes Alpha kiadási kapu megfelelt.
