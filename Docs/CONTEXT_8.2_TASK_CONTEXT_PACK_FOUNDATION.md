# CONTEXT 8.2 — Task Context Pack Foundation

**Állapot:** helyi implementáció, ellenőrzésre kész

## Cél

Az ALL-is-One később ne teljes munkaterületet, memóriát vagy Alkotmányt adjon
át egy nyelvi providernek, hanem egy adott feladathoz kiválasztott, rövid és
eredetjelölt ténycsomagot. Ez a sprint csak ennek a Core-adatmodelljét építi
meg.

## Amit a Task Context Pack tud

- minden tényhez kötelező kulcs, érték, forrás, scope és érzékenységi jelölés;
- a scope lehet `system`, `session` vagy `workspace`;
- a csomag legfeljebb 12 tényt és összesen 2000 érték-karaktert tarthat;
- a diagnosztika csak számokat, címkéket és metaadatot mutat, az értékeket nem;
- a `sensitive` tény Core-on belül azonosítható, de provider-szöveggé már nem
  alakítható.

## Tudatos kizárások

- nincs automatikus Workspace-beolvasás;
- nincs fájltartalom, abszolút útvonal, titok, hitelesítőadat vagy teljes
  memória átadása;
- nincs perzisztens provider-memória;
- nincs automatikus Web UI- vagy AI-kérésbe befűzés;
- nincs modellre bízott tényválasztás vagy jogosultsági döntés.

## Kapcsolat a későbbi természetes nyelvi használattal

A nyelvi modell később a felhasználói mondat értelmezésében segíthet. Ha a
Core ehhez projekt- vagy rendszerinformációt ad, azt csak explicit célból,
ezen a Task Context Pack határon keresztül teheti. A modell ettől továbbra sem
kap fájlrendszer-hozzáférést, jelöltválasztási vagy műveleti jogot.

## Következő külön döntés

Mielőtt bármely Task Context Pack providerhez kerülne, külön meg kell
határozni:

1. ki és milyen UI-n választja ki a tényeket;
2. local és remote adatúton mely érzékenységi szintek átadhatók;
3. hogyan jelenik meg az egyértelmű felhasználói jóváhagyás;
4. hogyan kerül a pack az adott AI-kérés diagnosztikájába és auditjába.
