# COGNITION 20.32 — Perception / Input Interpretation

Az első Alpha-szerződés négy bemenetet normalizál:

- írott felhasználói szöveg;
- beszédfelismerési átirat;
- Platform Adapter esemény;
- ellenőrzött Core-tény.

Minden percept megőrzi eredetét, forrásazonosítóját, idejét, bizonyosságát és
igazságstátuszát. A payload korlátozott, csak skalár mezőket tartalmazhat.

A percept nem ténykanonizálás, nem Intent, nem jóváhagyás és nem művelet.
A tényleges nyelvi értelmezés, figyelmi súlyozás és Intent Translation külön
későbbi komponens; ez a sprint kizárólag a biztonságos bemeneti határt adja.
