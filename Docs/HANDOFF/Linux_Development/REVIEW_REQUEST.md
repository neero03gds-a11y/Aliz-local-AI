# Linux-Codi → Mac-Codi L6 review-kérés

## Azonosítás

- dátum: 2026-08-14
- sprint: L6.1–L6.5 — Linux local-AI és voice capability foundation
- ág: `codex/linux-ai-voice-capability-foundation`
- hiteles kanonikus alap: `05fbb531e3835821593c8049f3ff65f7c71ef387`
- commit: a review-kérést tartalmazó ág-HEAD
- main merge és integrity-manifest regenerálás: nem történt
- L7: nem indult el

## Megvalósított hatókör

### L6.1 — Helyi AI-runtime readiness

- Ollama: fix `127.0.0.1:11434` loopback endpoint és telepített executable.
- llama.cpp: fix `127.0.0.1:8080` loopback endpoint és `llama-server` executable.
- A socket-próba csak kapcsolat-readiness; HTTP kérés, prompt, inference,
  modell-leltár, letöltés vagy runtime-indítás nincs.
- A Core közös Capability Registry az endpoint-only Ollamát is elérhetőként
  normalizálja; régi platformsnapshotnál a `command_available` fallback marad.

### L6.2 — TTS-hangok

- Legfeljebb 2000 bejegyzést vizsgáló, maximum 200 elemű
  eSpeak/eSpeak-NG voice-metaadat leltár.
- Voice-fájlonként descriptoron maximum 16 KiB olvasás; futás közbeni
  növekedés és symlink kizárva.
- Stabil azonosító: `engine_id:relative_voice_id`; nyelv, név és engine kerül a
  snapshotba.
- Az opcionális, teljesen telepített Local Neural Voice csak név/locale/engine/
  model stabil identitással kerül be; mintaszöveg és fájltartalom nem.

### L6.3 — Mikrofon és felismerő readiness

- `/proc/asound/pcm` bounded metaadatból csak capture device ID készül.
- `/dev/snd` hozzáférhetőség ellenőrzése eszközmegnyitás nélkül.
- Ismert helyi felismerők: Vosk, Whisper és whisper.cpp executable readiness.
- Permission állapot: `granted`, `denied` vagy `not_available`; Linuxon saját
  permission prompt nem indul.
- Capture, audio read, continuous listening és speaker identity nincs.

### L6.4 — Közös snapshot és Interaction-kapcsolat

- Új platformfüggetlen, beágyazott mapping/lista szintig immutable snapshotok:
  `LocalAICapabilitySnapshot`, `SpeechCapabilitySnapshot` és evidence típusok.
- Provenance, UTC `observed_at` és freshness minden snapshotban jelen van.
- Későbbi egyszeri diktálás route: `voice_capture_port`.
- Későbbi TTS route: `approved_speech_output_operation`.
- Mindkettő `execution_enabled: false`; natív Integration ebben a sprintben nincs.
- Secret Service/`secret-tool` csak readiness. Credential-olvasás, -írás,
  -migráció, kulcskérés vagy provider-hívás nincs.

## Módosított fájlok

- `ALL-is-One/Core/capability_registry.py`
- `ALL-is-One/Platform/communication_capability.py`
- `ALL-is-One/Platform/Linux/ai_voice_discovery.py`
- `ALL-is-One/Platform/Linux/discovery.py`
- `ALL-is-One/Platform/Linux/adapter.py`
- `ALL-is-One/test_linux_l6.py`
- `ALL-is-One/test_linux_adapter.py`
- `Docs/HANDOFF/Linux_Development/CURRENT_TASK.md`
- `Docs/HANDOFF/Linux_Development/REVIEW_REQUEST.md`

macOS/Windows natív fájl, Visual/Blender/Presentation, Distribution,
`Docs/USER_TESTS.md` és `integrity_manifest.json` nem módosult.

## Teszteredmények

- releváns local-AI/speech/capability célkapu: `68 passed`
- minden `test_linux*.py`: `89 passed`
- teljes Python-regresszió: `800 passed, 11 skipped, 3 failed`
- a három ismert, scope-on kívüli eltérés: `test_core.py` integrity
  `baseline_match` helyett `unknown`, mert ezen az ágon a kanonikus manifest
  regenerálása tiltott. L6 teszt nem hibázott.
- `py_compile`, `git diff --check`, shell/subprocess és tiltott-terület audit:
  a végső checkpointnál ellenőrizve.

Kiemelt negatív tesztek:

- nem-loopback AI endpoint elutasítása;
- hiányzó runtime/voice/mikrofon/recognizer truthful unavailable;
- prompt/inference/download/capture/audio-read/credential-read minden snapshotban
  hamis;
- symlinkelt voice-metaadat kizárása;
- non-Linux platformguard;
- Capability Registry endpoint-only Ollama normalizálás;
- a jövőbeli diktálás/TTS csak közös Interaction-route, nem Linux döntési lánc.

## Élő Lubuntu-próba

- Ollama: command unavailable, endpoint unreachable.
- llama.cpp: command unavailable, endpoint unreachable.
- TTS: 198 bounded, tartalommentes voice-metaadat; speech output discovered.
- Mikrofon: 1 capture device ID, hozzáférés `granted`; recognizer nincs, ezért
  speech input `discovered_only`, capture nem indult.
- Secret Service readiness: unavailable; credential nem került olvasásra.
- Prompt, inference, modell-letöltés, hangfelvétel és permission prompt: nem
  történt.

## Korlátok és későbbi igény

- Endpoint probe csak a két rögzített loopback port TCP-readinessét bizonyítja,
  nem runtime-verziót vagy modellkészletet.
- eSpeak metaadat-katalógus maximum 200 hang; hangminőség és tényleges lejátszás
  nincs tesztelve.
- Mikrofon permission tény fájlrendszer-hozzáférés; audio stack működését nem
  bizonyítja.
- Recognizer hiányában diktálás truthful unavailable; csomagtelepítés nem történt.
- Redundáns L5 emergency recovery link és UT-018 halasztás változatlan.
- Személyes hangteszt nem történt. Ha később szükséges, a kanonikus USER_TESTS
  rekordot Mac-Codi kezeli.

## Kért review és megállás

- Kért review: promptmentesség, bounded metadata, loopback-only endpoint,
  platformsemleges snapshot, Capability Registry paritás, Interaction-route és
  credential/audio adatminimalizálás.
- Új OS-jogosultság, sudo, credential vagy telepítés nem kellett.
- Linux-Codi az ág commitja és push-a után megáll; main merge és L7 nincs.
