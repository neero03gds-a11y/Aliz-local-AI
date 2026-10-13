# Alíz — halasztott ellenőrzések, 2026-10-08

## 2026-10-13 — az első célzott offline futás eredménye

A felhasználó ebben a körben engedélyezte a célzott offline teszteket, majd
pontosította: most csak a meglévő állapot egyesítése történik, új fejlesztés
vagy javítás nem. A korábbi általános tesztstop erre az egy körre feloldva.

**316 eset: 313 passed, 3 failed, 0 skipped; 6,35 másodperc.**
Az összes `test_aliz_*.py`, továbbá `test_core.py`, `test_integrity.py`,
`test_action_authorization.py`, `test_session_safety.py` és
`test_session_scoped_authorization.py` futott. A `sandbox-exec` profilja
`(version 1) (allow default) (deny network*)`; a hálózattiltást előzetesen
localhost socketpróba igazolta (EPERM). A Guard Dog gyerekfolyamatára is
öröklődik a sandbox. Nincs élő AI/provider vagy audioeszköz-használat.

| Megmaradó hiba | Megfigyelés és későbbi feladat |
|---|---|
| `test_aliz_framework_integration.py::test_guard_blocks_token_consumption_after_tamper_and_latches` | A korlátozás fennmarad, de a teszt a `guard is restricted` szöveget várja, a tényleges hiba `Alíz Guard Dog is restricted; reviewed recovery is required.`. Az elvárt hiba-kontraktust külön kell egyeztetni. |
| `test_aliz_guard_dog.py::test_encrypted_incident_survives_a_new_core_instance` | A perzisztált incidens után a tulajdonosi recoveryt követő újraindítás duplikált StateRecord miatt elbukik a `Core.start` → `RecordStore.add` útvonalon. Ez működési hiba, nem pusztán tesztüzenet-eltérés. |
| `test_aliz_provider_interpretation.py::test_invalid_batch_field_is_rejected_before_any_results_escape[score-huge]` | Extrém nagy egész confidence esetén a `math.isfinite` `OverflowError`-t dob a várt kontrollált `ValueError` helyett. A bemenet elutasításának hibakezelését később javítani kell. |

Ezek ebben a körben szándékosan javítatlanul maradnak. A források egységesítése
nem teszi a buildet hibamentessé vagy release-késszé. A gépi eredmény és a
pontos parancs: [ALIZ_INTEGRATION_VALIDATION_2026-10-13.json](ALIZ_INTEGRATION_VALIDATION_2026-10-13.json).
A régi teljes suite, a Dashboard, natív hang, éles API és a csomagolás nem
futott újra; a lent felsorolt további negatív, párhuzamossági és személyes
ellenőrzések továbbra is nyitottak.

## Átadási állapot és futtatási határ

A négy moduláris lépés kódja és bekötése helyben elkészült. A felhasználó
kérésére az utolsó lépésekhez nem futott pytest, projektimport, app, Core,
Guard Dog worker, mikrofon, TTS vagy AI API-hívás. Az AST-elemzés és a
`git diff --check` nem működési elfogadás.

A korábbi teljes futás: 1148 passed, 14 failed, 12 skipped;
`/tmp/aliz-framework-final-pytest.log`. Ez az 1–4. lépés előtti állapotot
jellemzi, nem érvényes a most átadott kódra. A 14 korábbi hiba: Linux L4B
1 eset, Linux L5 12 eset, Windows file disposition 1 eset.

## Következő tesztkör sorrendje

| Kör | Mit kell igazolni? | Előkészített fájlok / további teendő |
|---|---|---|
| 0. Láthatóság és hálózattiltás | Offline futás alatt semmilyen AI provider nem hívható. A tesztkör és eredmény legyen látható a felhasználónak. | Az új tesztek fixture-szintű sockettiltása és a tiltott provider stubok ellenőrzése. Ez nem globális OS-szintű hálózattiltás. A teljes régi suite és a subprocesszek külső kapcsolatainak tiltását külön biztosítani kell futtatás előtt. |
| 1. Import és Core-kompatibilitás | Facade-importok, MRO, CoreState/CoreTelemetry régi importjai, lifecycle start/stop/hiba, szolgáltatásfüggőségek. A döntési és jogosultsági kapuk változatlanul érvényesülnek. | `test_core.py`, `test_aliz_domain_scaffold.py`, `test_action_authorization.py`, `test_session_safety.py`, `test_session_scoped_authorization.py`; további facade regressziók szükség szerint. |
| 2. Strukturált értelmezés | Hibás JSON, ismeretlen mezők, duplicate key, méretkorlát, Unicode/spans, idegen/stale source/prompt/request/provider/model, mind a hat szakasz, nincs kanonikus vagy végrehajtási jogosultság. | `test_aliz_provider_interpretation.py`, `test_aliz_interpretation_bridge.py`; nincs valódi API. |
| 3. Közös kommunikáció | Írás és végleges transcript azonos turnút; partial nem értelmeződik; végleges átadás egyszeri; revision/expiry/close és korlátozás; memória owner/project scope; delivery megszakítás. | `test_aliz_communication.py`; hang nélkül, fixture transcript és delivery report. |
| 4. Guard Dog | Külön worker startup/stop/timeout; sérült/hiányzó/symlink fájl; elhalt worker/heartbeat; rögzült incidens; magas hitelesítésű owner-feloldás változatlan pinekkel; új Core-ban titkosított incidens-visszatöltés. | `test_aliz_guard_dog.py`: 7 függvény, 9 paraméterezett eset. Külön ellenőrzendő: terhelés alatti lock/stop-verseny, tárolási hiba, cleanup-hiba, offline FAILED/STOPPED recovery és több Core-példány. |
| 5. Jelentésmegőrzés | Hiányzó/új állítás; referens, szám, idő, tagadás, bizonyosság, forrás, feltétel, intent, művelet/jóváhagyás eltérése; terv- és szöveghash-kötés; hamis egyező parseradat nem engedhet át átírt szöveget. | `test_aliz_meaning_preservation.py`, most csak megírva. Ugyanez vizsgálja a fallbackot, a párbeszédváltozást, a régi reply kapu megkerülésének tiltását és a szöveg/beszéd azonos kiválasztott válaszát. |
| 6. Határok és regresszió | Tartalmi méretkorlátok, rossz típusok, duplikált fact ID, Unicode/idézetek/újsorok veszteségmentessége; stop/close törlés; tudás, tanulás, checkpoint és identitás változatlan scope. | Bővítendő negatív esetek; `test_aliz_language_framework.py`, `test_aliz_workspace.py`, `test_aliz_encrypted_checkpoints.py`, `test_aliz_framework_integration.py`, `test_aliz_framework_regressions.py`, kognitív/tudás/Core-integrációs tesztek. |
| 7. Csomagolás és integritás | Az új csomagok importálhatók a terjesztésből, a helyi mentés visszaállítható, az integritás-manifest eltérései áttekintettek. | Wheel/import smoke és mentésből külön könyvtáras ellenőrzés később. A trust anchor/baseline most nem lett automatikusan újraelfogadva. |
| 8. Dashboard és natív hang | Látható turn-, kapu-, fallback-, Guard Dog- és tesztállapot; írott/ASR/TTS folyamat, megszakítás; API-kérésenként megtekinthető küldött tartalom és válasz. | A dashboard még nincs az új gatewayre és kontrollált generálásra teljesen átállítva. A korábbi sessionStorage-hozzájárulás és voice automatikus send út auditálandó az első éles próba előtt. A dashboard/APEX munkát a felhasználó későbbre halasztotta. |
| 9. Éles API/hang | Csak látható, külön jóváhagyott kérésenkénti működés, nem háttérteszt. | Ehhez nincs most futtatási engedély. A jelen dokumentum nem engedélyez külső hívást. |

## Még nem teszteredménnyel pótolható képességek

- A MeaningDiff most explicit jelentésadatokat hasonlít össze. Szabad szöveg
  teljes visszaértelmezéséhez még felülvizsgált parser/verifier implementáció
  és validálás kell; az egyező provider-JSON nem szemantikai bizonyíték.
- A determinisztikus fallback veszteségmentes strukturált tartalom, nem kész,
  természetes magyar mondatgenerátor. Ennek nyelvi megvalósítása külön feladat.
- A Core most kompatibilis facade-okkal szétválasztott forrásstruktúra;
  a régi szolgáltatásimplementációk további költöztetése nem történt meg teljesen.
- A Guard Dog nem OS-jogosultsági sandbox és nem minden végrehajtást látó
  független OS-monitor; a tartós reteszhez működő titkosított tár kell.
- Külső tudás licence és tartalma még nincs importálva. Saját háló nincs
  betanítva/aktiválva. Hermes/OpenClaw nincs bekapcsolva.
- A teljes 749 követelménycsalád elfogadását a követelmény–modul–hiány térkép
  alapján külön kell felülvizsgálni. Nem állítjuk, hogy már csak adatbetöltés maradt.

## Folytatási szabály

Egyszerre egy tesztkör, a felhasználó által követhető eredménnyel; az éles
API/hangpróba elkülönítve, látható engedélyezéssel. Most megállás és helyi mentés.
Nincs automatikus teljes suite, háttérben induló agent vagy további fejlesztés.
