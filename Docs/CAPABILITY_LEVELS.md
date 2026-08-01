# ALL-is-One capability maturity levels

**Állapot:** kanonikus tervezési modell
**Dátum:** 2026-08-01

Ez a modell a sprintfa második dimenziója. A sprintazonosító azt mondja meg,
melyik munkaterületen dolgozunk; a Capability Level azt, hogy egy konkrét
képesség milyen érettségi szinten használható. A szintek nem adnak új
jogosultságot, és nem írják felül a Core, Security vagy Policy döntését.

| Szint | Név | Jelentés |
| --- | --- | --- |
| `L0` | Discovery | A rendszer felismeri, hogy a képesség vagy erőforrás létezik. |
| `L1` | Orientation | Korlátos, ellenőrzött tájékoztatást ad róla. |
| `L2` | Read | Jóváhagyott határon belül olvas vagy állapotot kérdez le. |
| `L3` | Approved Action | Látható, policy-ellenőrzött és szükség szerint jóváhagyott műveletet végez. |
| `L4` | Workflow | Több szerződéses lépést feladatként koordinál, megszakítható és ellenőrizhető módon. |
| `L5` | Local Cognition | Helyi, bizonyítékalapú értelmezést, tervet vagy válaszjavaslatot készít; nem kerülheti meg a Core-t. |
| `L6` | Distributed Cognition | Hitelesített példányok és képességcsomagok között koordinál; jelenleg Vision. |

Egy képesség nem ugorhat át szükséges biztonsági vagy szerződéses szintet.
Az érettséget képességenként kell jelölni, nem az egész rendszerre egyszerre.

Példa:

```text
VS Code
  L0 Discovery
  L1 projektorientáció
  L3 jóváhagyott, látható projektmegnyitás
  L4 fejlesztési munkafolyamat
  L5 helyi, bizonyítékalapú kódsegítség
  L6 hitelesített elosztott fejlesztés (Vision)
```

Az aktuális szint kizárólag azt jelenti, amit teszt, dokumentált szerződés és
platformon igazolt viselkedés bizonyít. A tervezett következő szintet külön
`Planned` vagy `Vision` állapottal kell jelölni.
