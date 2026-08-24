# Foundation Knowledge — valódi Core lifecycle és Gateway-integráció

**Állapot:** technikailag integrált, automatizáltan önellenőrzött
**Személyes elfogadás:** nem történt

## Ötös csomag

1. Opcionális, explicit Foundation Knowledge dependency-injektálás a Core-ba.
2. READY-állapothoz kötött readiness- és explicit állításlekérdezés.
3. Provider nélküli helyi válasz a Core nyilvános határán.
4. Payloadmentes Foundation Knowledge domain a Dashboard Gatewayben.
5. Konfigurált és konfigurálatlan állapot regressziós bizonyítása.

A Dashboard továbbra sem kap Knowledge-objektumot vagy végrehajtási handle-t.
A Core konfigurálatlan esetben `not_configured` állapotot közöl, és nem állít
hamis készültséget. A helyi válasz read-only, nem tanul és nem ad authority-t.

## Következő kapu

A következő ötös a teljes Cognition orchestratorba történő explicit routing,
a negatív tudás, a provider-eszkaláció és az auditált válaszeredet egyesítése.
