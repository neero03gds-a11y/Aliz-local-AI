# PLATFORM 1.10 — Native Fresh Authentication Discovery

macOS-en csak a `LocalAuthentication.framework` jelenléte olvasható ki. A
tény a közös `PlatformAdapter.discover_fresh_authentication_capability()`
interfészen át a Core számára is lekérdezhető.
Nincs rendszerablak-indítás, Touch ID/biometria, jelszó vagy token olvasása.
Ez a Platform-fordító későbbi, külön jóváhagyott natív hitelesítési útjának
előfeltétel-felmérése.
