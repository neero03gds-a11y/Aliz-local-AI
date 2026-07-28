# POLICY 10.3 — Intent-to-Operation Policy Gate

## Cél

A feloldott szándék még nem művelet. Ez a gate csak azt mondja ki, hogy egy
egyetlen, aktuális Platform-célhoz kötött szándék egyáltalán továbbadható-e a
későbbi Operation Contract Bridge-nek.

## Jelenlegi szabályok

- helyi erőforrás megmutatása → `reveal`, `low`;
- VS Code-os helyi projektmegnyitás → `open`, `low`;
- Discovery-igazolt alkalmazás megnyitása → `open`, `low`.

Többértelmű, nem talált vagy ismeretlen szándék nem juthat át.

## Határ

Az `eligible_for_contract` nem jóváhagyás, nem `ApprovedAction`, nem
`OperationRequest`, nem Integration-hívás. A következő Core sprintnek még
regisztrált szerződést és pontos paraméteralakot kell választania.
