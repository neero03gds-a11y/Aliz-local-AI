# SECURITY 4.12 — High-risk megerősítési időablak

`HighRiskConfirmationService` egy memóriabeli, döntéshez kötött, alapból két
perces kérési ablakot kezel. Nem tárol választ tartósan, és nem tárol személyes
hitelesítési adatot.

A `FreshPlatformAuthenticationEvidence` csak átlátszatlan platform-, alany- és
eseményazonosítót, valamint kiadás/lejárat időpontját tartalmazhat. A high
műveleti kapu kizárólag olyan bizonyítékot fogad el, amely:

- ugyanahhoz az ALL-is-One tulajdonoshoz tartozik;
- legfeljebb kétperces;
- még nem járt le;
- még nem volt felhasználva.

Az elfogadott bizonyíték egyetlen high-risk authorizációhoz fogy el.
