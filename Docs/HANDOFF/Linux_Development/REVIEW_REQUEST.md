# Linux_Codi → Mac_Codi review-kérés

## Azonosítás

- dátum: 2026-08-08
- sprint/kapu: L2-B — power/sleep/thermal + device/service/local-AI state
- ág: `codex/linux-power-device-service-ai-monitors`
- commit: a review-kérést tartalmazó ág-HEAD
- kiinduló `main` commit: `7325731`

## Hatókör

- Elkészült a kernel kobject uevent-alapú power/device monitor, a systemd-logind D-Bus sleep/wake monitor, a bounded sysfs thermal monitor, valamint az inotify-alapú Ollama service- és model inventory monitor.
- A monitorok a közös `LinuxAdapter` lifecycle-ba és platformsemleges EventBusba kerültek.
- Érintett fájlok: `ALL-is-One/Platform/Linux/{adapter,uevent_monitor,sleep_monitor,snapshot_monitor,inotify_monitor}.py`, `ALL-is-One/test_linux_adapter.py`, ez a review-kérés.
- Szándékosan nem érintett: `Core/`, Security/Policy, Visual/Presentation, macOS/Windows, Distribution, `integrity_manifest.json`.

## Környezet és ellenőrzések

- Lubuntu/Ubuntu 26.04 LTS, Linux 7.0.0-29-generic x86_64, Python 3.14.4 venv.
- Natív források: `AF_NETLINK/NETLINK_KOBJECT_UEVENT`, systemd `PrepareForSleep` sd-bus jel, libc inotify, read-only thermal sysfs.
- Céltesztek: `56 passed, 4 skipped`, egy meglévő collection warning.
- L2-B nélküli ismert eltérések kizárásával teljes Linux regresszió: `660 passed, 11 skipped, 5 deselected`.
- Szűrés nélküli teljes suite: `660 passed, 11 skipped, 5 failed`; ebből 2 macOS continuous-speech platformguard Linuxon, 3 a szándékosan nem frissített integrity manifest miatti `unknown` státusz. L2-B célteszt nem hibázott.
- Az öt L2-B monitor közös élő próbája: `[True, True, True, True, True]`; fordított leállítás után `[False, False, False, False, False]`.
- `py_compile`, `git diff --check` és boundary audit: megfelelt.

## Biztonság és adatkezelés

- Új jogosultság, sudo vagy credential nem szükséges.
- A megfigyelés read-only; nincs energia-, service-, device- vagy AI-runtime vezérlés.
- Device eseményből csak subsystem és device type kerül továbbításra; nincs device path vagy tartalom.
- Az Ollama inventory csak manifest útvonalnevekből képez modellnevet; a manifest tartalmát nem olvassa.
- Nincs shell/subprocess, process memory, DNS-, csomag-, forgalom-, prompt- vagy inference-megfigyelés.
- Minden worker idempotensen indítható, bounded várakozással felébreszthető és tisztán leállítható; adapter startup-hibánál rollback történik.

## Dokumentált korlátok

- A thermal alrendszerhez nincs egységes, unprivileged kernel-esemény minden driveren, ezért 5 másodperces, `Event.wait`-tel megszakítható sysfs mintavétel fut; csak megváltozott snapshot ad eseményt.
- A service monitor első támogatott scope-ja az Ollama systemd unit; user és system runtime unit könyvtárat is figyel.
- Ha az Ollama manifest-fa még nem létezik, a monitor a legközelebbi létező szülőt figyeli és létrejövéskor natívan követi tovább a fát.
- A gépen jelenleg nincs power-supply sysfs entry és nincs helyi Ollama manifest store; ezek normalizálását céltesztek igazolják, a natív lifecycle élőben igazolt.
- Suspend/hibernate az L0 szerint tiltott, ezért valódi gépalvást ez a csomag nem kezdeményezett; a logind D-Bus előfizetés élőben elindult és leállt.

## Személyes tesztigény

- Nem szükséges; a fejlesztési és lifecycle tesztek távolról lefutottak.
- Opcionális későbbi hardverpróba: USB-eszköz csatlakoztatása vagy Ollama telepítése/modell hozzáadása; csak normalizált állapotesemény várható, automatikus művelet nem.

## Következő kapu

Linux_Codi javaslata:

> Mac-Codi végezze el az L2-B szerződés-, security-, platformparitás- és manifest-review-t. Elfogadás előtt Linux-Codi nem nyitja meg az L3 kaput.
