# SECURITY 4.14 — Állítható biztonsági beállítások alapja

`SecuritySettings` a későbbi Dashboard beállítási felületének kicsi,
platformfüggetlen adatmodellje. A Core már képes a tulajdonos által
kifejezetten megerősített beállítást a meglévő titkosított helyi tárolóba
menteni, és következő indításkor visszaállítani. Dashboard-felület még nincs.

## Egyszerű kezelési modell

Később három ajánlott profil jelenhet meg:

- `recommended` — első kiadási alapérték, 120 másodperces high-risk
  megerősítés és friss hitelesítés;
- `convenient` — tulajdonos által választott, hosszabb, de láthatóan kevésbé
  szigorú időablak;
- `strict` — rövidebb időablak és a medium munkamenet-kényelem kikapcsolása.

Akinek erre szüksége van, `custom` módban külön állíthatja a két időablakot.
A javasolt biztonsági tartomány legfeljebb 15 perc. A tulajdonos ezt saját
felelősségére túllépheti; a Core erős figyelmeztetést ad. A jelenlegi véges,
technikai felső korlát 30 nap, így végtelen vagy rejtett felhatalmazás továbbra
sem hozható létre.

## Tulajdonosi felelősség

A konfiguráció minden esetben kézi tulajdonosi döntés. A rendszer nem módosít
értéket automatikusan, és a későbbi UI-n jeleznie kell, ha egy választás eltér
a javasolt biztonsági alapértéktől.

`SecuritySettingsReviewService` elkészíti a jelölt változtatás
következménylistáját. A Core ezt és a mentést is csak high-assurance,
megbízható eszközről érkező tulajdonosi kontextusban engedi. A mentéshez
további, explicit tulajdonosi megerősítés kell; automatikus vagy háttérben
végzett változtatás nincs.

A `SecuritySettingsStorageService` pontosan egy, tulajdonoshoz kötött
`StateRecord`-ot ment a már meglévő titkosított helyi Store-ba. Nem tárol
jelszót, biometrikus adatot vagy beszédmintát. Az időablak módosulásakor a
függő high-risk kérdések és a friss hitelesítési kihívások érvénytelenek, így
egy korábbi rövid ablak nem maradhat véletlenül használható.

A jelenlegi 30 mp–30 nap technikai tartományon belül a 15 percnél hosszabb
érték nem ajánlott;
a későbbi beállítási felületnél a tulajdonos által választott profilokkal és
figyelmeztetésekkel együtt felülvizsgálható. A rendszer soha nem emeli meg
önállóan.
