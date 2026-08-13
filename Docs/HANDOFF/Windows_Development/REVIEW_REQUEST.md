# Windows fejlesztés — Review Request

## Aktív review — W6 / Principal, Session & Fresh Authentication

### Azonosítás

- Ág: `codex/windows-principal-session-fresh-auth`
- Base: W5 checkpoint `d22d714`
- Worktree: `C:\Users\User\allisone_windows_adapter`
- Push, merge, baseline és integrity-manifest generálás nem történt.

### Elkészült hatókör

- a meglévő token-SID principal szerződés ellenőrzése: opaque SID, accountnév
  és credential nélkül;
- a legutóbbi content-free Windows lock/unlock session-boundary replaye a
  későn feliratkozó közös Core felé;
- promptmentes Windows WebAuthn platform-authenticator readiness discovery;
- Windows fresh-auth adapter contract kizárólag credentialmentes natív
  yes/no verifierhez;
- rövid életű evidence a közös Core challenge-, operation-, subject-, expiry-
  és egyszeri fogyasztási szerződésével;
- unavailable, denied, stale, mismatched, consumed és platformguard outcome
  tesztek; payload, jelszó, PIN és biometrikus adat nélkül.

### Érintett fájlok

- `ALL-is-One/Platform/Windows/adapter.py`
- `ALL-is-One/Platform/Windows/fresh_authentication.py`
- `ALL-is-One/Platform/Windows/fresh_authentication_discovery.py`
- `ALL-is-One/test_windows_fresh_authentication.py`
- `Docs/HANDOFF/Windows_Development/CURRENT_TASK.md`
- `Docs/HANDOFF/Windows_Development/REVIEW_REQUEST.md`

### Tesztek és kapuk

- W6 security célcsomag: `25 passed`;
- Windows/security regresszió: a végső kapuban rögzítve;
- élő, promptmentes readiness probe: `ready`;
- `py_compile`, UTF-8/BOM, repository path-policy, `git diff --check` és
  null-delimited status kapu: sikeres;
- nincs Visual, Blender, Dashboard, macOS/Linux native, Distribution,
  baseline vagy integrity-manifest diff.

### Unicode / magyar ékezetek

- subject, operation, challenge és purpose mezők magyar ékezetes tesztadatai
  változatlanul mennek át a közös szerződésen;
- technikai fájlnevek ASCII-k; minden forrás és Markdown UTF-8, Python BOM
  nélkül;
- credential, username vagy biometrikus adat nem kerül fixture-be vagy auditba.

### Ismert korlátok

- a gép WebAuthn platform-verifiere `ready`, de a repositoryban még nincs
  review-zott, credentialmentes Windows Hello consent bridge. A production
  adapter ezért truthful `unavailable` hibával áll meg, és nem esik vissza
  Credential UI-ra, jelszóra vagy PIN-kezelésre;
- a natív yes/no verifier contract injektált adapterrel automatizáltan tesztelt;
  valódi Windows Hello promptot nem nyitottunk meg;
- a session replay csak a legutóbbi content-free boundaryt tartja memóriában.

### Engedély- és személyes tesztigény

- Automatizált ellenőrzéshez nincs további engedélyigény.
- Későbbi személyes teszthez előbb külön review-zott Windows Hello consent
  bridge szükséges; utána egy pontos magas kockázatú művelethez kötött prompt,
  deny/success, expiry és replay outcome ellenőrzendő.
- Személyes acceptance nem történt és nincs elfogadottnak minősítve.

### Átvételi kapu

- [x] W6.1–W6.5 helyi implementáció és automatizált checkpoint;
- [x] helyi második commit;
- [ ] Mac-Codi technikai review;
- [ ] kanonikus integráció;
- [ ] későbbi személyes Windows acceptance.

W7 nem indult el.
