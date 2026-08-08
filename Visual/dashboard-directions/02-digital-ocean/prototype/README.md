# Digital Ocean önálló prototípus

Ez a prototípus kizárólag a Digital Ocean témamappában él. Nem importál és
nem módosít fájlt a `Presentation/Dashboard` könyvtárban.

Indítás:

```bash
python3 -m http.server 4174 --directory prototype
```

Megnyitás: `http://localhost:4174/`

Az előnézet helyi, szimulált adatokat használ. A későbbi Core/Gateway bekötés
a `CORE_UI_STATE_CONTRACT.md` szerződés alapján történik.
