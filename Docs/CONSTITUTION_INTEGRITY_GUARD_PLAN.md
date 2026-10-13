# Constitution Integrity Guard — biztonsági terv

## Implementációs helyzet — 2026-10-13

A Macen már létezik explicit ConstitutionTrustBinding/ConstitutionGuard,
valamint külön `Security/GuardDog` worker és `Core/CoreKernel/aliz_authority.py`
bekötés. Az owner hitelesítése, változatlan pinek és külön recovery szükséges
feloldáshoz. Titkosított tár esetén az incidens megőrizhető; ez nem teljes
append-only incidensnapló vagy OS-sandbox. Konfiguráció nélkül nincs
automatikusan létrehozott bizalmi gyökér.

A célzott teszt a perzisztált incidens utáni recovery/újraindításnál duplikált
rekordhibát talált; javítás külön körben. A forrásintegritási manifest
frissítése nem Guard Dog-feloldás és nem az alkotmányi trust anchor átírása.
[Hibák és ellenőrzési határ](ALIZ_DEFERRED_TESTS_2026-10-08.md).
A lenti karantén-/visszaállítási/aláírási követelmények tervek, nem mind
kész képességek. A digitális owner-/publisher-aláírást a hash-kötés nem pótolja.

## Cél

Az ALL-is-One csak ismert, verziózott és tulajdonos által engedélyezett
alkotmánnyal indulhasson és működhessen. Jogosulatlan vagy ismeretlen változás
nem kerülhet a rendszer identitásába.

## Kötelező reakció

```text
eltérés észlelése
→ Core fail-closed
→ írás, végrehajtás és hálózati frissítés letiltása
→ érintett változat karanténja
→ utolsó hiteles verzió felajánlása
→ tulajdonosi értesítés és friss hitelesítés
```

Automatikus rendszertörlés nem megengedett. A törlés támadó által kiváltható
adatvesztési és szolgáltatásmegtagadási út lenne. Teljes eltávolítást kizárólag
a tulajdonos kezdeményezhet külön, erős hitelesítéssel.

## Tervezett sprintek

1. `SECURITY 4.15` — verziózott Constitution digest és owner-signature contract.
2. `SECURITY 4.16` — induláskori fail-closed Constitution verification.
3. `SECURITY 4.17` — futás közbeni változásjelzés és restricted/recovery mód.
4. `RECOVERY 17.1` — utolsó hiteles, offline visszaállítási csomag.
5. `TRUST 15.1` — kiadói és példányazonosság a frissítési hálózat előtt.

## Hálózati kapu

Egy letöltött verzió vagy Capability-csomag sem módosíthatja közvetlenül az
alkotmányt. Hash, aláírás, kompatibilitás, alkotmányos megfelelőség,
tesztbizonyíték, helyi Policy és tulajdonosi jóváhagyás szükséges az izolált
próba előtt is.
