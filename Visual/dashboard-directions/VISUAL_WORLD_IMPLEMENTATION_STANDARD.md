# Visual World Implementation Standard

## Cél

Az ALL-is-One vizuális világ nem a közös Dashboard Shell átszínezése. Önálló
kompozíció, mozgásrendszer és térélmény, amely ugyanazokat a Core/Gateway
szerződéseket használja, de nem örökli automatikusan a Shell elrendezését.

## Kötelező osztályozás

- `concept`: statikus látvány vagy ötlet;
- `design_package`: specifikáció, token, asset és átadási dokumentáció;
- `skin`: a meglévő Shell szerkezetét megtartó vizuális változat;
- `visual_world_prototype`: önálló layouttal és mozgással futó, még PREVIEW-adatú prototípus;
- `visual_world_implemented`: működő funkciókkal, reszponzív kompozícióval és regressziós bizonyítékkal rendelkező világ;
- `personally_accepted`: Gábor a működő élményt személyesen elfogadta;
- `alpha_integrated`: az elfogadott világ a kanonikus Alpha Presentation része.

Egy specifikáció, render vagy kattintható mockup önmagában nem
`visual_world_implemented`.

## Mit szabad közösen használni?

- Core/Gateway read modellek és intentek;
- Operation Contract, review, approval és outcome;
- lokalizációs kulcsok;
- hozzáférhetőségi és biztonsági követelmények;
- capability- és forráseredet-jelölések.

## Mit nem szabad automatikusan örökölni?

- fejléc, oldalsáv és panelrács;
- ablakkeretek és kártyageometria;
- navigáció és modális elrendezés;
- chat-dokk és Widget kompozíció;
- animációk, kamera, fények és térbeli hierarchia.

Ezeket minden Visual World a saját metaforájából vezeti le. Ha a működő
változat felismerhetően visszatér az alap Dashboard sablonjához, az legfeljebb
`skin`, nem Visual World.

## Kötelező implementációs vertikum

```text
elfogadott referenciakép
→ saját scene/layout
→ saját motion state machine
→ saját navigáció
→ chat és egy valódi funkciófelület
→ desktop kompozíció több asztali ablakméretre macOS, Windows és Linux alatt
→ screenshot-regresszió
→ személyes vizuális és használati elfogadás
→ Core/Alpha integráció
```

## Elfogadási kapuk

1. A világ nem importálhatja kész layoutként a Dashboard Shellt.
2. A belépés, kilépés, fókuszváltás és rendszerállapot-váltás animált.
3. A chat és a funkciók a világ metaforájának részei.
4. Ablakméret-változáskor jóváhagyott kompozícióvá alakul, nem levágódik.
5. A desktop világ macOS, Windows és Linux alatt, teljes képernyőn és támogatott
   asztali ablakméreteken külön elfogadási képpel rendelkezik; tartalma nem
   vágható le.
6. `prefers-reduced-motion`, billentyűzet és nagyított szöveg támogatott.
7. LIVE, PREVIEW, VISION, BLOCKED és UNKNOWN állapot nem mosódhat össze.
8. A referencia és a futó implementáció automatizált képi összevetést kap.
9. Hamis vagy szimulált adat csak jól látható PREVIEW jelöléssel jelenhet meg.
10. A végleges elfogadást kizárólag személyes teszt rögzítheti.

## Mobil és tablet határ

- Nem készül mobil- vagy tablet-Dashboard, és a desktop Visual World nem
  zsugorítható ezekre a kijelzőkre.
- A témák nem kapnak külön mobilváltozatot.
- Később egyetlen, témáktól független iOS távoli vezérlő- és kommunikációs
  kliens készül egyszerű, letisztult ALL-is-One megjelenéssel.
- Az iOS kliens VPN-en kapcsolódik, és írásos, diktálásos, illetve
  beszélgetéses távoli szándékot delegál.
- A párosított mobil eszköz távoli mikrofon-, hangszóró- és kommunikációs
  végpontként is működhet. Így a desktop rendszer akkor is támogat írást,
  diktálást és beszélgetést, ha például a Linux gépen nincs mikrofon vagy
  hangszóró.
- A távoli kliens a közös Interaction, Task, Review, Approval és Outcome
  szerződéseket használja, de nem a Dashboard elrendezését vagy témaassetjeit.
- A távoli kérés nem közvetlen parancs: hitelesített csatornán a Core és Policy
  láncába kerül.
- A VPN önmagában nem ad műveleti jogosultságot; az eszköz, tulajdonos,
  munkamenet és művelet külön ellenőrzendő.
- A kapcsolat QR-kódos párosítással indul. A QR-kód rövid élettartamú, egyszer
  használható párosítási belépő, nem tartós hozzáférési kulcs. Sikeres párosítás
  után a rendszer eszközhöz kötött hitelesítési kulcsot hoz létre; a párosítás
  külön visszavonható.
- Csak párosított és vissza nem vont eszköz delegálhat kommunikációt. Minden
  mobilról érkező munkamenet látható a desktopon, és külön megszakítható.
- Az iOS kliens önálló termékfelület és külön elfogadási kapu.
- Az első megvalósítás iOS-re készülhet; későbbi más mobilplatform ugyanazt a
  témáktól független kliensszerződést, párosítást és biztonsági modellt használja.

## Desktop platformhatár

- Minden Visual World macOS, Windows és Linux desktopon valósul meg.
- A vizuális identitás és a Core/Gateway szerződés platformfüggetlen.
- Az ablakkezelést, hitelesítést, biztonságos tárolást, hálózatot, hangot,
  értesítéseket és rendszeradatokat Platform Adapter kezeli.
- Nem elérhető platformfunkció `UNAVAILABLE` vagy `BLOCKED` állapotot kap; nem
  jelenhet meg működőként.
- Platformonként külön indítási, ablakkezelési, skálázási, hang-, Widget- és
  vizuális regressziós ellenőrzés szükséges.

## Jelenlegi kanonikus állapot

- kész Visual World: `0`;
- működő skinek és Shell-prototípusok: vannak;
- látvány- és designcsomagok: több irányban vannak;
- első önálló prototípus-jelölt: `02-digital-ocean`;
- Core-integrált, személyesen elfogadott világ: nincs.
