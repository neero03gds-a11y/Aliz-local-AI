# CORE 3.13 — Intent Decision Coordinator

## Cél

Egy Core-hívás egységbe rendezi a Canonical Intent feldolgozásának eddigi
lépéseit: feloldás, előzetes Policy-gate, Contract-tervezet és útvonalmentes
Review. A visszaadott `IntentDecisionPreparation` a teljes, ellenőrizhető
előkészítési nyomot tartja együtt.

## Határ

Az előkészítés nem hívja a `propose_operation()` metódust, ezért nem készül
`CoreDecision`, nincs jóváhagyás, nem fogy el ApprovedAction és nem indul
Integration. A tényleges döntés továbbra is későbbi, explicit Core-lépés.
