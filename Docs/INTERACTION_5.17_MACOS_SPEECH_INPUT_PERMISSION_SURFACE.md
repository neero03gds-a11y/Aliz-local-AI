# INTERACTION 5.17 — macOS Speech Input Permission Surface

**Állapot:** helyi implementáció és célzott teszt kész; személyes teszt előtt

A Local Web UI megmutatja a mikrofon és a Speech Recognition macOS állapotát,
majd csak a `permission_not_determined` esetben ajánlja fel a kétlépcsős
engedélykérést.

```text
állapot megtekintése
        ↓
engedélykérés áttekintése
        ↓
egyszeri jóváhagyás
        ↓
macOS saját rendszerpárbeszédablaka
```

Az oldal nem tartalmaz natív macOS felvétel- vagy transzkripciós műveletet.
Ezek a következő, csak a személyes engedélyteszt után nyitható `13.6-B`
feladatba tartoznak, külön Core műveleti szerződéssel és jóváhagyással.

A felhasználó helyi böngésző-preferenciában választhat **írásos** vagy
**hangkommunikációs** alapértelmezést. A hang mód már elmenthető, de a
push-to-talk megvalósulásáig nem indít hangbevitelt; a rendszer ilyenkor is
egyértelműen jelzi, hogy az üzenetmező használható.

## Helyi munkamenet indítása

Az új fejlesztői előnézet kezdetben `unknown` munkamenet-állapotban indulhat,
amíg nem érkezik macOS-zárolási esemény. A felületen a felhasználó ekkor
láthatóan választhatja a **Munkamenet aktiválása** gombot. A
**Rendszerengedély áttekintése** megnyomása is ilyen egyértelmű, helyi
felhasználói kezdeményezés, ezért `unknown` állapotban aktiválhatja a
munkamenetet. Ez nem helyettesít macOS bejelentkezést és nem ad új
rendszerjogosultságot. Zárolt vagy kézzel szüneteltetett munkamenetet nem
aktiválhat automatikusan.
