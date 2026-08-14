# Linux_Codi → Mac_Codi review-kérés

## Lezárási döntés

**Mac-Codi döntés:** `accepted` és kanonikusan integrált.

**Közös main merge:** `d2c7a8fa`.

**Következő megnyitható kapu:** L4-B, friss `main` alapból.

## Azonosítás

- dátum: 2026-08-14
- sprint: L5.1–L5.5 — Safe File Operations Parity
- ág: `codex/linux-safe-file-operations`
- kiinduló, megőrzött L4-B checkpoint: `45570d1`
- commit: a review-kérést tartalmazó helyi ág-HEAD
- push/merge/manifest-regenerálás: nem történt

## Elkészült hatókör

- `linux.files.create_file`, `create_text_file`, `create_folder`: csak hiányzó,
  exact célra, a konfigurált home alatt, exkluzív létrehozással.
- `linux.files.copy`: reguláris fájl vagy bounded mappafa SHA-256 manifesttel,
  no-clobber módon; legfeljebb 1024 elem és 256 MiB.
- `linux.files.move`: ugyanaz az exact manifest, hiányzó cél és azonos mount;
  nincs copy+delete emuláció.
- `linux.files.replace_text`: UTF-8 eredeti hash/bytes, egyszer használható Core
  payload, exkluzív recovery copy és atomikus `os.replace`.
- `linux.files.trash`: freedesktop Trash files/info, egyedi cél és ALL-is-One
  disposal evidence. `restore_from_trash` csak e saját evidence alapján.
- Common Operation Contract és Integration Catalog minimális Linux-bővítése.

## Biztonsági határok

- Minden útvonal: intent → common contract → review → explicit approval →
  consume once → Linux integration → payloadmentes outcome.
- A Skill nem végez natív mutációt. Nincs shell, subprocess, általános D-Bus,
  automatikus jóváhagyás vagy végleges törlés.
- Home root maga nem lehet forrás; home-escape, symlink és special file tiltott.
- Copy/move a végrehajtás előtt újraszámolja a teljes bounded manifestet.
- Minden cél no-clobber. Cross-mount move/trash truthful unsupported.
- Szövegpayload és fájltartalom nincs decisionben, review-ban, auditban vagy
  outcome-ban; csak hash, méret, manifest és egyszer használható payload ID.
- Recovery és disposal evidence 0700/0600 határon, kizárólag az ALL-is-One saját
  könyvtárában készül. Restore más Trash elemre nem használható.

## Módosított fájlok

- `ALL-is-One/Core/operation_contract.py`
- `ALL-is-One/Core/integration_catalog.py`
- `ALL-is-One/Skills/linux_file_operations.py`
- `ALL-is-One/Integrations/linux/file_operations_integration.py`
- `ALL-is-One/test_linux_l5.py`
- `Docs/HANDOFF/Linux_Development/{CURRENT_TASK,REVIEW_REQUEST}.md`
- `Docs/USER_TESTS.md` — kizárólag függőben lévő UT-013 javaslat

## Ellenőrzések

- célkapu: `22 passed`
- teljes Linux regresszió: `738 passed, 11 skipped, 5 failed`
- a két continuous-speech hiba meglévő macOS platformguard Linuxon; a három
  Core-hiba a módosított review-ágon szabályos `unknown` integrity baseline.
- L5 teszt nem hibázott; manifest nem lett regenerálva.
- `py_compile`, `git diff --check`, forbidden-path, shell/subprocess/permanent-
  delete audit: megfelelt.

## Ismert korlátok

- Copy/move legfeljebb 1024 elemet és 256 MiB-ot kezel ebben a kapuban.
- Cross-mount move/trash nincs; nincs rejtett másolás+törlés fallback.
- Trash/restore a helyi home freedesktop Trash területére korlátozott.
- POSIX ACL/xattr megőrzés ebben a kapuban nem állított paritási követelmény; a
  tartalom és könyvtárszerkezet bizonyított, új célok privát jogosultságúak.
- Személyes acceptance nem történt.

## Engedély és személyes teszt

- Fejlesztéshez új OS-jogosultság, sudo vagy credential nem kellett.
- **Személyes teszt függőben:** UT-013 szerint kizárólag ideiglenes home alatti
  könyvtárral, nem érzékeny tartalommal; create/copy/move/edit/trash/restore és
  recovery bizonyítása, majd a tesztadat kézi eltávolítása külön jóváhagyással.
- A jelen review nem minősíti a személyes tesztet elfogadottnak.

## Megállási pont

> Mac-Codi végezze el az L5 contract-, path-, race-, recovery-, disposal-,
> replay-, platformparitás- és integrity-review-t. Linux-Codi nem pushol, nem
> merge-el, nem indít személyes tesztet és nem kezdi el az L6-ot.
