# Linux_Codi → Mac_Codi review-kérés

## Lezárási döntés

**Mac-Codi döntés:** `accepted` és kanonikusan integrált.

**Közös main merge:** `d2c7a8fa`.

**Következő megnyitható kapu:** L4-B, friss `main` alapból.

## Azonosítás

- dátum: 2026-08-13
- sprint/kapu: L4-B — Linux window orientation, clipboard és notifications
- ág: `codex/linux-window-clipboard-notifications`
- megőrzött első L4-B commit: `466b6a0`
- hardening commit: a review-kérést tartalmazó új ág-HEAD
- kiinduló kanonikus `main`: `3631e51`
- worktree: `/home/szabog/ALL-is-One_Project-L4B`

## Elkészült hatókör

- X11/EWMH foreground- és frontmost-window snapshot: PID, processnév,
  ablakazonosító, geometria, provenance és friss timestamp; ablakcímet vagy
  tartalmat nem olvas.
- `linux.window.minimize`: kizárólag friss, exact foreground evidence ismételt
  natív ellenőrzése után küld X11 minimize-kérést.
- Clipboard capability és selection-owner metadata content-read nélkül;
  `linux.clipboard.write_text` explicit, egyszer használható UTF-8 payloadként,
  65 536 bájtos korláttal.
- Notification capability és `linux.notification.deliver` egyszer használható
  title/body payloadként, 16 384 bájtos korláttal, közvetlen `libnotify`
  adapterhívással.
- Közös Core payload/replay protection, Operation Contract és Integration
  Catalog minimális Linux-bővítése; külön Linux döntési lánc nem készült.
- Éjszakai L4-B.2–L4-B.4 hardening: a natív végrehajtás újraellenőrzi az evidence
  hiteles forrását, tartalommentességét és frissességét; permission/readiness
  hibák fail-closed outcome-ot adnak.
- A produkciós clipboard helper kizárólag a fix, valós `/usr/bin/xclip`; PATH-ból
  injektált vagy más helyen lévő executable nem válik képességgé.

## Módosított fájlok

- `ALL-is-One/Core/core.py`
- `ALL-is-One/Core/integration_catalog.py`
- `ALL-is-One/Core/operation_contract.py`
- `ALL-is-One/Platform/Linux/adapter.py`
- `ALL-is-One/Platform/Linux/{foreground,clipboard,notification}_discovery.py`
- `ALL-is-One/Skills/linux_{window_management,clipboard,notification}.py`
- `ALL-is-One/Integrations/linux/{window_management,clipboard_write,notification}_integration.py`
- `ALL-is-One/test_linux_l4b.py`
- `ALL-is-One/test_intent_platform_parity.py`
- `ALL-is-One/test_integration_catalog.py`
- `Docs/HANDOFF/Linux_Development/{CURRENT_TASK,REVIEW_REQUEST}.md`

## Biztonsági audit

- Minden művelet a közös `intent → operation contract → review → approval →
  consume once → integration → payloadmentes outcome` láncon halad.
- A Skill nem hajt végre natív műveletet; az Integration kizárólag elfogyasztható
  `ApprovedAction` értéket fogad.
- Ablakművelet előtt a platform, evidence age, PID, window ID és geometria
  újraellenőrzése kötelező. A frissen újraolvasott snapshot age/source/
  content-free/onscreen állapota is kötelező. Stale, missing vagy mismatched
  evidence elutasított.
- A close-request nincs implementálva; process kill nem része az adapternek.
- Clipboard-contentet a discovery nem olvas. Az írandó szöveg csak stdin-en,
  rögzített `/usr/bin/xclip -selection clipboard -in` argumentumokkal jut a
  natív eszközhöz; nincs shell vagy pipeline.
- Értesítés közvetlen, rögzített `libnotify` hívás; nincs shell, tetszőleges
  argumentum, interaktív gomb, parancs vagy linkindítás.
- Clipboard- és notification-payload nem kerül decisionbe, review-ba, auditba,
  snapshotba vagy outcome-ba; csak hash, byte count és payload ID látható.
- Nincs history, háttérfigyelés, automatikus clipboard-olvasás, credential- vagy
  titokkezelés.

## Tesztek

- Céltesztek: `14 passed` (`test_linux_l4b.py`, intent-platform parity és
  integration catalog).
- Teljes Linux regresszió: `731 passed, 11 skipped, 5 failed`. A két
  `test_continuous_speech_capture.py` hiba meglévő macOS platformguard Linuxon;
  a három `test_core.py` hiba az integritási baseline szándékos `unknown`
  állapota a review előtti módosított források mellett. L4-B teszt nem hibázott.
- `git diff --check`, tiltott útvonal-, shell- és process-kill audit: megfelelt.

## Élő Lubuntu-próba

- LXQt/X11, `DISPLAY=:0`, user D-Bus `/run/user/1000/bus`.
- Saját, ideiglenes, fájlt nem nyitó X11 tesztablak; `_NET_WM_PID` a próba Python
  PID-jére állítva, majd a végén az ablak megsemmisítve.
- Foreground evidence: `linux.X11.EWMH._NET_ACTIVE_WINDOW`, content-read `false`,
  exact PID/window ID és geometria.
- Window minimize: `consumable → success`.
- Ártalmatlan UTF-8 clipboard-szöveg: `consumable → success`.
- Ártalmatlan helyi értesítés: `consumable → success`.
- Felhasználói fájl, beállítás és csomaglista nem módosult.
- A 2026-08-13-i éjszakai hardening során a feladat előírása szerint új személyes
  vagy látható desktop-próba nem történt; csak automatizált tesztek futottak.

## Platformeltérések és ismert korlátok

- Window orientation és clipboard-write Wayland vagy unknown session alatt
  truthful unavailable/unsupported; nincs screenshot, screen scraping vagy
  protokollkerülő út.
- Az X11 clipboard íráshoz a már telepített `/usr/bin/xclip` szükséges; hiánya
  truthful unavailable, automatikus csomagtelepítés nincs.
- Értesítéshez desktop D-Bus és `libnotify` szükséges; hiányuk truthful
  unavailable.
- Restore/focus nem készült el, mert minimize után nem biztosítható ugyanazon
  foreground-evidence friss, exact újrakötése.
- Close-request nem készült el megfelelő meglévő közös window contract nélkül;
  process kill használata tilos.
- Az outcome a natív kérés elfogadását igazolja, nem képernyőpixeleket vagy
  felhasználói tartalmat figyel.

## Jogosultság, adat és személyes teszt

- Új jogosultság, sudo, PAM, jelszó vagy credential: nem szükséges.
- Tárolt: platform/capability állapot, provenance, timestamp, ablakazonosító,
  PID/geometria, payload hash/byte count/ID és payloadmentes outcome.
- Kifejezetten nem tárolt: ablakcím, képernyőtartalom, clipboard-szöveg,
  értesítés title/body, parancssor, credential és személyes fájlútvonal.
- Személyes tesztigény: **függőben, nem elfogadott**. Mac-Codi technikai review
  után javasolt külön USER_TESTS rekord: Gábor egy ártalmatlan tesztablakon
  ellenőrizze a minimize látható eredményét, ideiglenes nem érzékeny szöveggel a
  clipboard-cserét, valamint egy helyi értesítés vizuális megjelenését. A teszt
  ne olvasson vissza vagy naplózzon clipboard-tartalmat.

## Megállási pont

> Mac-Codi végezze el az L4-B contract-, payload/replay-, security-,
> platformparitás- és integrity-review-t. Linux-Codi az elfogadásig nem kezdi el
> az L5 fájlműveleti csomagot, és nem merge-el mainbe.
