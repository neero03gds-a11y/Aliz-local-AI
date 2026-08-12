# Linux_Codi → Mac_Codi review-kérés

## Lezárási döntés

**Mac-Codi döntés:** `accepted` és kanonikusan integrált.

**Közös main merge:** `d2c7a8fa`.

**Következő megnyitható kapu:** L4-B, friss `main` alapból.

## Azonosítás

- dátum: 2026-08-09
- sprint/kapu: L4-A — alapvető látható Linux-kezelés
- ág: `codex/linux-basic-visible-actions`
- commit: a review-kérést tartalmazó ág-HEAD
- kiinduló kanonikus `main`: `cf542ca`

## Elkészült hatókör

- `linux.file_manager.reveal`: kizárólag létező abszolút mappa megnyitása az alapértelmezett fájlkezelőben.
- `linux.document.open`: kizárólag létező, nem végrehajtható dokumentum megnyitása az alapértelmezett handlerrel.
- `linux.application.open`: kizárólag a Platform Discovery katalógusában közvetlen executable-ként igazolt alkalmazás indítása.
- Közös Core operation contract és Integration Catalog bejegyzések; nincs Linux-specifikus döntési vagy engedélyezési lánc.
- Módosított fájlok: `ALL-is-One/Core/{operation_contract,integration_catalog}.py`, `ALL-is-One/Platform/Linux/discovery.py`, `ALL-is-One/Skills/linux_use.py`, `ALL-is-One/Integrations/linux/{__init__,use_integration}.py`, `ALL-is-One/test_{linux_use,linux_adapter,intent_platform_parity,integration_catalog}.py`, `CURRENT_TASK.md`, ez a review-kérés.

## Biztonsági szerződés

- Minden útvonal: `OperationRequest → Core decision → explicit approval → consume once → Integration → ActionExecutionResult`.
- A Skill nem hajt végre műveletet; az Integration csak már elfogyasztható `ApprovedAction` értéket fogad.
- Az Integration újraellenőrzi a platformot, capability-t, abszolút útvonalat, létezést és céltípust.
- Nincs automatikus jóváhagyás, shell, szabad parancs, argumentumátadás vagy parancssor-feldolgozás.
- Dokumentumként tiltott minden executable bitet viselő fájl és a script/bináris suffixek.
- A Discovery a `.desktop` `Exec` sorából kizárólag az első közvetlen executable tokent oldja fel. `sh`, `bash`, `dash`, `zsh`, `env`, hibás vagy nem elérhető launcher esetén `launch_path=null`.
- Az indítás fix argumentumlistával és `shell=False` történik. A dokumentum/mappa fix `/usr/bin/gio open` útvonalat használ; az alkalmazás közvetlen executable-ként indul argumentum nélkül.
- Credential, fájltartalom, dokumentumszöveg és shell-output nem kerül olvasásra vagy tárolásra.

## Tesztek

- Célkapu, Linux/macOS/Windows contract-paritással: `74 passed`.
- Teljes Linux regresszió: `693 passed, 11 skipped, 5 failed`, egy meglévő collection warning.
- Az öt hatókörön kívüli eltérés: két macOS continuous-speech platformguard Linuxon és három, a fejlesztési ág módosított forrásai miatt szándékosan még `unknown` integrity baseline teszt.
- L4-A célteszt nem hibázott.
- `py_compile`, `git diff --check`, forbidden-path és shell-pattern audit: megfelelt.

## Élő Lubuntu-próba

- Desktop környezet: LXQt/X11, `DISPLAY=:0`, user D-Bus `/run/user/1000/bus`.
- Mappa: `/home/szabog/ALL-is-One_Project` megnyitása.
- Dokumentum: projekt `README.md` megnyitása alapértelmezett handlerrel.
- Alkalmazás: Discovery által `/usr/bin/featherpad` értékre feloldott FeatherPad indítása.
- Mindhárom útvonal a Core review/approval/consume láncon ment át, eredményük: `consumable → success`.
- A sikertelen első próba csak importútvonal-hiba volt, natív műveletet nem indított; helyes `PYTHONPATH` mellett a próba megfelelt.

## Ismert korlátok

- A fájlkezelőben történő "reveal" ebben a kapuban a mappa látható megnyitását jelenti, nem egy mappán belüli fájl kijelölését.
- Az első L4-A alkalmazásindítás nem ad át `.desktop` argumentumot vagy field code-ot; csak közvetlenül feloldható executable indítható.
- Flatpak/Snap/DBus-aktivált, közvetlen executable-re nem oldható alkalmazások ebben a kapuban `launch_path=null` állapotúak és nem indíthatók.
- A natív indító aszinkron elfogadása igazolt; az alkalmazás későbbi UI-életciklusa nem része ennek az outcome-nak.

## Jogosultság és személyes teszt

- Új jogosultság, sudo vagy credential: nem szükséges.
- Személyes teszt: nem szükséges; a három látható művelet élő LXQt-sessionben lefutott. Opcionálisan ellenőrizhető, hogy a fájlkezelő, README és FeatherPad ablak megjelent.

## Megállási pont

> Mac-Codi végezze el az L4-A contract-, policy-, security-, platformparitás- és integrity-review-t. Linux-Codi az elfogadásig nem kezdi el az L4-B ablak/vágólap/értesítés csomagot.
