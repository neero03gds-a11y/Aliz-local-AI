# Biztonsági beállítási alapelvek

## 1. Manuális döntés

Az ALL-is-One semmilyen biztonsági védelmet vagy kivételt nem módosít
automatikusan. A felhasználó/tulajdonos minden módosítást maga állít be,
látható következményekkel.

## 2. Konzervatív első kiadás

Az első kiadás alapértelmezése a biztonságosabb útvonal:

- medium művelet: csak aktív, feloldott, tulajdonoshoz kötött helyi
  munkamenetben használható a munkamenet-szintű kényelem;
- high művelet: külön megerősítés és friss natív OS-hitelesítés;
- hangalapú high-risk megerősítés: kikapcsolva;
- hangminta tárolása: nincs megvalósítva és nincs engedélyezve.

## 3. Saját felelősség és visszavonhatóság

Az opcionális kényelmi módoknál a rendszer jelzi, ha az ajánlott alapértéktől
eltérő beállítás csökkentheti a védelem erejét. A tulajdonosnak később minden
ilyen módot egyértelműen ki- és visszakapcsolhatónak kell látnia.

A 15 percnél hosszabb high-risk vagy friss hitelesítési időablak nem javasolt,
de hitelesített, explicit tulajdonosi `custom` döntéssel választható. A véges
technikai felső korlát 30 nap; a rendszer önállóan soha nem hosszabbíthatja meg.

Távoli, párosított eszköznél ugyanez a tulajdonosi választási elv érvényes.
Az ajánlott profil kérhet a határozott megerősítésen túl friss platform- vagy
passkey-hitelesítést. `convenient` vagy `custom` profilban a tulajdonos saját
felelősségére kijelölheti azokat a high-risk műveletköröket, amelyeknél egy
hitelesített, párosított és megfelelő authorityjú eszközről, a konkrét
Core-kihívásra küldött egyszer használható „igen” elegendő. Egy általános,
kihíváshoz nem kötött üzenet nem használható jóváhagyásként.
