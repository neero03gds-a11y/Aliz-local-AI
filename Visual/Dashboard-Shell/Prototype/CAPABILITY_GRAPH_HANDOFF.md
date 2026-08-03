# Dashboard-Codi handoff — Képesség-, tudás- és memóriaháló

**Forrás:** `Docs/COGNITION_20.30_CAPABILITY_KNOWLEDGE_GRAPH.md`

**Státusz:** vizuális PREVIEW készíthető; Core-, Memory- vagy Cognition-huzalozás még tilos.

## Feladat

A `Memória és tudás` funkcióablak kapjon három külön fület: `Képességek`, `Tudás` és `Memória`. Az első PREVIEW a képességhálót mutassa. A tudás- és memóriafül ugyanazt a vizuális nyelvet használhatja, de külön node-típusokkal és egyértelmű adatvédelmi jelöléssel.

## Kötelező PREVIEW-elemek

- központi `ALL-is-One` csomópont;
- típus- és állapotszűrő, keresőmező;
- nagyítás, kicsinyítés és középre rendezés;
- kattintható node és oldalsó részletpanel;
- node típusa, állapota, Capability Levelje, platformja, eredete, kockázata, függőségei és hiányzó kapui;
- vizuális legenda az állapotszínekhez és kapcsolatvonalakhoz;
- `PREVIEW — nem élő rendszeradat` jelölés minden fixture-alapú nézeten.

## Mintajelenet

A fixture mutassa be a `Kereskedés` csomópontot úgy, hogy a `Kereskedő agent`, `Piaci adat integráció`, `Pénzügyi high-risk Policy`, `Tulajdonosi jóváhagyás` és `Elfogadási bizonyíték` külön node. Legalább egy kapu legyen hiányzó, ezért a kereskedési képesség nem jelenhet meg aktívként.

## Interakciós szabályok

- node-kattintás csak részletet nyit;
- nincs Telepítés, Aktiválás vagy Végrehajtás gomb;
- animált hálóbővülés csak demonstrációs fixture-váltáskor történhet;
- reduced-motion profilban nincs hálóbővülési animáció;
- a gráf billentyűzettel bejárható, a kapcsolatlista szövegesen is olvasható;
- mobilon alapértelmezett a lista/részgráf nézet;
- a nézet magyar és angol lokalizációs kulcsokat használjon.

## Fájl- és munkahatár

- kizárólag `Visual/Dashboard-Shell/Prototype` módosítható;
- `Presentation`, `Alpha`, `Core`, `Memory` és `Visual/Blender` nem módosítható;
- a PREVIEW-fixture nem nevezhető kanonikus rendszerállapotnak;
- automatikus Presentation-szinkron tilos.

## Ellenőrzés és átadás

Átadás előtt szükséges lint, production build, renderelési teszt, desktop/tablet/mobil vizuális ellenőrzés, billentyűzetes node-bejárás, reduced-motion próba, HU/EN lokalizációs próba, valamint a módosított és PREVIEW-only fájlok felsorolása a handoffban.
