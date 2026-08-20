# COGNITION 20.33–20.37 — figyelem, csatornák és modellezés

## 20.33 — Attention / Salience

Determinista prioritás a relevancia, sürgősség, újdonság, célkapcsolat,
kockázat és bizonyosság alapján. Legfeljebb 64 jelöltből legfeljebb 8 elem
választható ki. A rangsor nem tartalmaz payloadot és nem indít műveletet.

## 20.34 — Cognitive Channels

Nyolc egymástól elkülönített referencia-csatorna: working, episodic,
semantic, relationship, self, procedural, social és system state. A snapshot
legfeljebb 64 forráshivatkozást tart, tartalmat nem másol és nem kanonizál.

## 20.35 — World Model

Entitások és kapcsolatok bounded snapshotja. Minden elem `sourced`, `derived`,
`conflicted` vagy `unknown`. Az ismeretlen állapot elsőrendű; a nem ismeretlen
állapot bizonyíték nélkül érvénytelen. A kapcsolat csak létező entitásokra
mutathat.

## 20.36 — Causal Reasoning

Az `observed_relationship → correlated → hypothesis → supported → confirmed`
életciklus explicit. A rendszer nem emelhet fel automatikusan egy státuszt.
Megerősített okság legalább két bizonyítékot és külön
verification-reference-t igényel. A `contradicted` állapot megőrizhető.

## 20.37 — Prediction / Simulation

Egy scenario legfeljebb 16 feltételezést és 8 lehetséges kimenetet tartalmaz.
A kimeneteket a komponens nem találja ki: kizárólag a már átadott
alternatívákat rendezi determinisztikusan. A bizonytalanság explicit, a
scenario nem tény, döntés, jóváhagyás vagy végrehajtási terv.

## Közös biztonsági határ

E komponensek kognitív köztes állapotok. Nem férnek hozzá Alapokmányhoz,
Policy-íráshoz, jogosultsághoz, jóváhagyáshoz, kanonikus Memoryhoz vagy
Action Executionhöz. A későbbi Dashboard csak payloadminimalizált
diagnosztikát és közérthető magyarázatot kaphat.
