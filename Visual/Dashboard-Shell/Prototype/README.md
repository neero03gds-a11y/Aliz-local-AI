# Prototype

Ez a Dashboard Shell kanonikus vizuális fejlesztési kódjának helye.

A futtatható Alpha-példány az `ALL-is-One/Presentation/Dashboard` mappában
található, ahol a Visual állapoton felül Core-, provider-, widget- és
runtime-integráció is működik. Emiatt a két példány nem tehető azonossá nyers,
automatikus könyvtárszinkronnal.

Átadás előtt kötelező a projekt gyökeréből futtatni:

```bash
zsh Visual/Dashboard-Shell/check-presentation-sync.sh
```

Az ellenőrzés csak olvas, felsorolja a szimulált változásokat, és blokkolja az
átadást, ha Presentation-tulajdonú integrációs fájl eltér. Ilyenkor az érintett
vizuális változást kézzel, funkciónként kell összeolvasztani, majd külön
ellenőrizni. A Presentation régi `SYNC_DASHBOARD_FROM_VISUAL.sh --apply`
parancsa önmagában nem biztonságos átadási út.
