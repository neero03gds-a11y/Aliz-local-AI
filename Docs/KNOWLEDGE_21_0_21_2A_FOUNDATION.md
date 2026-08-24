# KNOWLEDGE 21.0–21.2-A — Foundation Knowledge Alpha-alap

## Réteghatár

Foundation Knowledge verziózott, publikálható és read-only rendszerismeret.
Nem Alapokmány, Policy, alapidentitás, személyes Memory, owner-beállítás,
providerkimenet vagy végrehajtási utasítás.

```text
Constitution / Identity Kernel  → authority és eredet
Policy / Security              → döntési és végrehajtási korlát
Foundation Knowledge           → forrásolt alapfogalmak
Personal Knowledge / Memory    → tulajdonoshoz kötött, külön életciklus
Provider output                → nem megbízható javaslat
```

Foundation Knowledge soha nem:

- ad jogosultságot vagy jóváhagyást;
- módosít Policy-t vagy identitást;
- kanonizál személyes emléket;
- indít műveletet;
- minősíti saját magát személyesen elfogadottnak.

## 21.1 — séma

A `Core.foundation_knowledge` validátora megköveteli:

- stabil azonosító, domain, fogalom és episztemikus státusz;
- magyar és angol állítás;
- pontos forráshivatkozás;
- `0..1` bizonyosság;
- legalább egy ismert korlát;
- opcionális ellenpéldák;
- explicit, üres authority-target lista.

A diagnosztika nem adja vissza az állítások szövegét.

## 21.2-A — első fogalomtér

Az első Alpha-pack két terület nyolc fogalmát tartalmazza:

- Self & System: Core governance, provider szerep, capability truth,
  `unknown` állapot;
- Epistemics: tény/következtetés, provider-kimenet, konfliktusmegőrzés,
  személyes acceptance.

Ez még nem a teljes 80–150 fogalmas `21.2` katalógus. A további domainek
külön review-csomagokban bővülnek.

## Biztonsági eredmény

A pack betöltése és lekérdezése nem ad írási vagy végrehajtási képességet.
Az adat csak későbbi `21.3` Birth State loaderen keresztül kapcsolható a
Core-hoz, külön release-integritási ellenőrzéssel.
