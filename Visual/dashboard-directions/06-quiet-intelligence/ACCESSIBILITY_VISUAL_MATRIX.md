# Hozzáférhetőségi vizuális mátrix

| Követelmény | Prototípus-megoldás | Státusz |
| --- | --- | --- |
| Billentyűzetes navigáció | Natív gombok, logikus DOM-sorrend, `Cmd/Ctrl+K`, `Escape`. | statikusan ellenőrzött |
| Fókuszláthatóság | Egységes 2 px elefántcsont kontúr, high-contrast módban 3 px fehér kontúr; 10/10 fő belépés natív gomb és `tabIndex=0`. | runtime + statikus ellenőrzés kész; fizikai Tab-hostteszt nyitott |
| Fókuszvisszaadás | Workspace és kontextus bezárásakor a kiváltóra. | implementálva |
| Állapot nem csak színnel | Felirat, `aria-label`, vonalminta és fény együtt. | implementálva a prototípus-állapotokra |
| Csökkentett mozgás | OS-preferencia és helyi előnézeti kapcsoló. | implementálva |
| Erős kontraszt | 1440×900 Projects baseline: 70 látható levélszöveg, minimum 7,24:1, 7:1 alatti elem 0. | runtime ellenőrizve |
| 130–150% szöveg | 1440×900 és 720×560; a 150%-os javított nézet fedett, egyetlen olvasási síkot és belső görgetést használ. | runtime és baseline vizuális ellenőrzés kész; személyes review függőben |
| 200% szöveg | A korábbi baseline `failed_visual_layout` volt. A javított nézetben nincs háttérréteg-keveredés; 720×560-on egyoszlopos, 372/1045 px belső görgetés, a három projekt teljesen látszik és a fő művelet aktiválható. | javítás után runtime és baseline vizuális ellenőrzés kész; személyes review függőben |
| Képernyőolvasó | Régiók, címsorok, élő területek és gombnevek. | statikus audit kész; valódi AT-teszt függőben |
| 44×44 célterület | A minimum desktop runtime-mérésben 0 látható, 44 px alatti fő célterület. | runtime ellenőrizve |
| Nyelv | Magyar alap és angol váltó; fő navigáció, Projects adatok/műveletek, dátum és 6 kontextus auditálva. | runtime copy-audit kész |
