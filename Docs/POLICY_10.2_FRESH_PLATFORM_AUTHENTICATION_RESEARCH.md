# POLICY 10.2 — Fresh Platform Authentication Research

## Döntés

Az ALL-is-One nem kér, nem továbbít és nem tárol saját jelszót, Touch ID / Face
ID mintát, biometrikus eredményt vagy operációs rendszeres hitelesítő tokent.
Egy későbbi natív Platform-adapter kizárólag egy rövid életű, átlátszatlan
„friss rendszerhitelesítés megtörtént” bizonyítékot adhat át.

## Követelmény

- explicit, látható, magas kockázatú művelethez kötött kérés;
- platform- és tulajdonosi kontextushoz kapcsolt átlátszatlan azonosító;
- legfeljebb 15 perces élettartam;
- nem újrahasznosítható általános bejelentkezésként;
- a Platform gyűjti, a Core csak időbeli érvényességet értelmez.

Ez kutatási és szerződéses alap; natív macOS/Windows begyűjtés még nincs.
