# SECURITY 4.13 — Opcionális, hangalapú high-risk megerősítés

## Cél

A tulajdonos választhat kényelmi módot: egy mentett, ellenőrzötten felismert
hangprofil esetén high kockázatú kérésnél a rendszer beszélt megerősítést is
elfogadhat, például: **„Igen, ezt akarom.”**

## Manuális tulajdonosi beállítás

Minden biztonsági kivétel — így ez a hangalapú high-risk mód is — kizárólag
manuálisan, a tulajdonos egyértelmű döntésével kapcsolható be. A rendszer nem
enyhíthet automatikusan biztonsági szintet használati szokás, gyakoriság vagy
feltételezett kényelem alapján. A beállítás következménye a tulajdonos saját
felelőssége; a rendszer ezt láthatóan jelzi.

Az első kiadás konzervatív alapértéke:

```text
platform_fresh_authentication
```

Vagyis high kockázatnál a friss natív OS-hitelesítés az alapértelmezés, és a
hangalapú kivétel ki van kapcsolva.

## Kötelező figyelmeztetés

A beállítás felülete minden bekapcsoláskor egyértelműen jelzi:

> Kényelmi mód. Magas biztonsági művelethez a friss macOS/Windows
> hitelesítés ajánlott; a hangalapú megerősítés nem javasolt alapértelmezés.

## Hatókör

- Alapértelmezésben kikapcsolt.
- Csak a tulajdonos által külön kiválasztott, `VERIFIED` hangprofilokra érvényes.
- Csak egy aktív, rövid hangmunkamenetben használható.
- A rendszer mindig konkrét műveletre kérdez vissza; nincs globális vagy tartós
  hangos felhatalmazás.
- Szünet, leállítás, lejárat, felhasználóváltás, több beszélő vagy bizonytalan
  felismerés után a mód nem használható.

## Adatvédelem és későbbi bekötés

A jelenlegi Core csak átlátszatlan hangprofil-referenciát ismerhet. Nem tárol
hangfelvételt, hangmintát vagy biometrikus adatot. A hangminta később, külön
biztonsági képességként kerülhet be: manuális felvétellel, egyértelmű céllal,
törlési lehetőséggel és tulajdonosi beállítással. A tényleges felismerő
adapter, a profil felvétele/törlése és a Dashboard-beállítási felület későbbi,
külön jóváhagyott munka.

A `VoiceDirectiveGate` jelenleg csak a későbbi Interaction számára ad
alkalmassági jelzést; nem indít felvételt, és nem hajt végre high-risk
műveletet.
