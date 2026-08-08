# Acceptance Registry

Ez a könyvtár annak kanonikus, géppel olvasható nyilvántartása, amit a
jogosult tulajdonos valós környezetben ténylegesen kipróbált és elfogadott,
feltételesen elfogadott, elutasított vagy újratesztelésre visszatartott.

Az automatikus teszt és a fejlesztői állítás nem személyes elfogadás. A rendszer
készíthet tervezetet és csatolhat technikai bizonyítékot, de `canonical`
rekordot csak hitelesített tulajdonosi döntés tehet a nyilvántartásba.

## Szabályok

- Egy rekord egy képesség, platform, build, forrásrevízió és konfiguráció
  meghatározott kombinációjára vonatkozik.
- A rekordok hozzáfűző jellegűek: korábbi rekordot nem írunk át.
- Újratesztelés új rekordot hoz létre, amely `supersedes` mezővel hivatkozik a
  korábbira.
- A rövid tapasztalati összefoglaló nem lehet teljes beszélgetés, hangfelvétel,
  titok vagy szükségtelen személyes adat.
- Új build, platformadapter, téma, biztonsági beállítás vagy érintett szerződés
  `retest_required` állapotot válthat ki.
- A nyilvántartás nem helyettesíti a technikai teszteket: a két bizonyítékot
  együtt, de külön authorityval kell megőrizni.

Az `acceptance_registry.json` explicit módon felsorolja a kanonikus
rekordokat. A `records/` könyvtár kezdetben szándékosan üres: korábbi személyes
elfogadást nem állítunk elő visszamenőleg a felhasználó felülvizsgálata nélkül.
