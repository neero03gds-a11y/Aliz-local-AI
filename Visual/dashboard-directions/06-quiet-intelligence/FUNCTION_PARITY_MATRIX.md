# Funkcióparitási mátrix

| Tartomány | Saját Quiet Reveal belépés | Működő PREVIEW felület | Core-bekötés |
| --- | --- | --- | --- |
| Aktuális fókusz | igen | vizuális belépési felület | tiltott |
| Feladatok és projektek | igen | **teljes vertikális prototípus** | tiltott |
| Memória és tudás | igen | vizuális belépési felület | tiltott |
| Rendszerállapot | igen | vizuális belépési felület | tiltott |
| Jóváhagyások | igen | vizuális belépési felület, nincs jóváhagyás | tiltott |
| AI-szolgáltatók | igen | vizuális belépési felület | tiltott |
| Képességek és kapcsolatok | igen | vizuális belépési felület | tiltott |
| Tulajdonos és folytonosság | igen | vizuális belépési felület | tiltott |
| Értesítések és aktivitás | igen | vizuális belépési felület | tiltott |
| Megjelenés | igen | kontraszt és mozgás előnézet | tiltott |
| Kommunikáció | világba integrált | írásos helyi PREVIEW + módállapotok | tiltott |
| Widget | személyesen elfogadott v22 alapból származó, szöveg nélküli embléma + külön élő felirat | írás/diktálás/beszélgetés, visszagörgethető előzmény, PREVIEW üzenetút és eredmény, `idle/working/speaking/paused/sleep`, valódi mozgatás, újratöltés után tartós pozíció, dokkolás, oldalra csukás, teljes elrejtés és visszahozás, mindig látható mód, gyorsmenü, szüneteltetés, alvó mód, bezárás, Dashboard-visszanyitás | tiltott; későbbi adapterkapu |
| Környezeti adatok | fejlécbe integrált | PREVIEW kontextusrétegek | tiltott |
| Ablakkezelési szándékok | keret nélküli fejlécfény | minimalizálás, teljes méret és bezárás PREVIEW-dialoggal; platformművelet nélkül | tiltott |

## v18p4 ellenőrzési megjegyzés

- Mind a tíz tartomány a saját munkaterét nyitotta meg.
- A három projekt `68/24/41` értéke, intentjei és a visszacsukás/visszanyitás
  runtime-ban megfelelt.
- HU/EN látható és hozzáférhető másolat, 6/6 kontextus, keresés, kommunikáció
  és Widget-műveletek megfeleltek.
- A teljes Widget-jel generikus CSS-kivágása megszűnt; mindhárom
  Widget-megjelenés közvetlenül a változatlan v22 sziluettet használja. A
  teljes elrejtésben csak a hozzáférhető visszahozó vezérlő marad látható.
  Gábor ezt a Widget-identitás- és teljes-elrejtés részállapotot személyesen
  elfogadta 2026-08-14-én.
- A motion rendszer a személyes statikus review-ig `static` kapun áll.
- A fenti paritás kizárólag helyi PREVIEW; Core/Gateway/Alpha/Presentation vagy
  platformadapter integrációt nem állít.

## v18p5 menüfény- és minimum-desktop megjegyzés

- A tíz HU/EN belépés a v22 elfogadott mezőből képzett, saját címhosszra mért
  irányított fényrést használ; a v26 markermező nem aktív navigációs forrás.
- 1280×720 és 720×560, 100/130/150/200% mérési mátrixban minden vizsgált cím
  viewporton belül és a saját fénycélján belül maradt.
- 720×560, 150/200%-os nagyításban a fő Quiet világ tartósan jelen van; a
  felül lévő ablak fedett, a kontraszt-, mozgás- és nyelvváltó sáv elérhető.
- Ez `NEW_PENDING_REVIEW`: nem változtatja meg a v18p4 Widget személyes
  elfogadását, és nem jelenti a teljes téma elfogadását vagy integráltságát.

## v18p6 felületi fény- és ablakréteg-megjegyzés

- A munkatér, kontextus, kereső és Widget az utolsó pointeres vagy
  billentyűzetes aktiválás szerint kerül előre; bezáráskor a következő látható
  felület aktiválódik.
- A felületi fénytörés a v22 mező 2048 mintás, simított, folytonos profilját
  használja legalább 2× célraszteren; a v18p5 pixeles téglalapréteg elutasított.
- 1280×720, 1920×1080 és 720×560 @ 100/200% runtime-ban a rétegsorrend és a
  dokumentum viewporton belüli mérete megfelelt.
- Ez `NEW_PENDING_REVIEW`; a v18p4 Widget személyes elfogadása változatlan,
  Core/Gateway/Alpha/Presentation/platformadapter bekötés nincs.

## v18p8 tartós világ és ablakréteg megjegyzés

- Több nyitott PREVIEW felületnél a fő Quiet világ folyamatosan látszik;
  a munkatér, kontextus és kereső valódi, egymás fölé rendeződő ablakréteg.
- A kereső, kontextus és munkatér közötti oda-vissza váltás, fókuszátadás és
  bezárási sorrend az utoljára aktivált, látható felületet hozza előre.
- A kereső 720×560, 100/200% alatt belsőleg görgethető; minden találat és a
  felső bezárás elérhető.
- A HU/EN váltás a nyitott felületeket megőrzi és a kontextuscímet
  újralokalizálja.
- Ez `NEW_PENDING_REVIEW`; a v22/v18p4 személyesen elfogadott részeket nem
  módosítja, és nem állít integrációt.
