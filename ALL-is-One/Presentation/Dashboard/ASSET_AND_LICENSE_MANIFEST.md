# Dashboard Shell asset- és licencmanifest

**Hatókör:** `Visual/Dashboard-Shell/Prototype`

**Fontos:** az `ismeretlen` eredetű asset nem tekinthető kiadásra jóváhagyottnak. A Developer Alpha csomag előtt Visual-Codi vagy a tulajdonos igazolja az eredetet és a felhasználási jogot.

## Saját ALL-is-One vizuális elemek

| Asset | Szerep | SHA-256 | Eredet/licenc |
| --- | --- | --- | --- |
| `public/all-is-one-icon.png` | alkalmazásikon és vizuális referencia | `aaf2846a7dc3bb25a919ddc9681ac29e582c6f455ef188958e5bf4411d7f2ad5` | projektasset; jogállás tulajdonosi megerősítést igényel |
| `public/all-is-one-icon-texture.png` | ikon textúramásolata | `aaf2846a7dc3bb25a919ddc9681ac29e582c6f455ef188958e5bf4411d7f2ad5` | az ikon bájtszinten azonos másolata |
| `public/earth/all-is-one-world-360.png` | ALL-is-One Föld-felület | `08a8c496d182da41ff0f99b89ba5b605a9c1cef6eb066896d9052ad212d6218b` | projektasset; eredet igazolandó |
| `public/ring/all-is-one-orbit-v1.png` | biztonsági gyűrű | `cc24f4c9e1d22f08e4f4e14c4719f640bc659d466299b8174af4d0a9c45fb93e` | projektasset; eredet igazolandó |
| `public/ring/all-is-one-orbit-chroma-v1.png` | gyűrű chroma változat | `432bfc7472043962ea66309ab56973fefa9b5dbbba61c23650a8f0911af1b7e1` | projektasset; eredet igazolandó |
| `public/ring/all-is-one-ring-seamless-v5.png` | varratmentes gyűrűtextúra | `9d2fcc995b6f7aac3002e12d60467ac8141f8114a9b2c3cf7f898e55edd5173a` | projektasset; eredet igazolandó |

Az `all-is-one-ring-strip-*` fájlok munkaközi textúraváltozatok. Kiadás előtt meg kell jelölni az egyetlen kanonikus változatot, a többit pedig fejlesztési forrásként kell kezelni.

## Föld-textúrák

| Asset | SHA-256 | Eredet/licenc |
| --- | --- | --- |
| `earth-atmos-2048.jpg` | `2faa400d1eade3bc44caf6750d1b772bd9bbb6d87362c02bc7c3304e78fa0a9d` | ismeretlen; igazolandó |
| `earth-clouds-1024.png` | `7d3b82ef6b3feb506fc06f02a744aed3d864e23e7417075005f4082a7ff935a4` | ismeretlen; igazolandó |
| `earth-normal-2048.jpg` | `3fc43e9639c34e8223c4a871e3bdf5b2d52ee79f7e89ce3f28cba45d4cac031a` | ismeretlen; igazolandó |
| `earth-specular-2048.jpg` | `2df48906732d7a458b2d0a7cdec51a829262307c6bdee4cfdf079a4dd7c71c69` | ismeretlen; igazolandó |

## Orbitális modellek

| Csoport | Fájlok | Eredet/licenc |
| --- | --- | --- |
| Hold | `moon.glb`, `moon-surface.jpg`, `moon-surface-aio-360-v1.png` | ismeretlen; Visual-Codi manifest szükséges |
| Műholdak | `iss.glb`, `interstellar.glb`, `simple-low-poly.glb` | ismeretlen; Visual-Codi manifest szükséges |
| Űrrepülők | `inbound-discovery.glb`, `outbound-atlantis.glb` | ismeretlen; Visual-Codi manifest szükséges |

Ezek az assetek a Dashboard statikus Föld–gyűrű widgetjéhez nem szükségesek. Az orbitális Scene Slot végleges bekötése előtt külön elfogadás kell.

## UI-assetek

- `favicon.svg`, `file.svg`, `globe.svg`, `window.svg`: starter/segéd assetek; a kiadásból eltávolítandók, ha nincs rájuk futó hivatkozás.
- A Shell ikonográfiája jelenleg Unicode-jeleket használ; külön külső ikoncsomag nincs beépítve.
- Külső webfont nincs betöltve; a felület rendszerbetűket használ.

## Futási függőségek

| Csomag | Verzió | Licenc |
| --- | --- | --- |
| React | `19.2.6` | MIT |
| React DOM | `19.2.6` | MIT |
| Next | `16.2.6` | MIT |
| Three.js | `0.180.0` | MIT |
| vinext | `0.0.50` | a csomag saját licencfájlja szerint ellenőrizendő |

Az összes transitív függőség végleges SBOM- és licencellenőrzése a Developer Alpha kiadási folyamat feladata.

## Kiadást blokkoló assettételek

1. az alkalmazásikon tulajdonosi/alkotói eredetének rögzítése;
2. a Föld-textúrák forrásának és licencének igazolása;
3. a Hold-, műhold- és űrrepülő-modellek Visual-Codi manifestje;
4. a kanonikus gyűrűtextúra kijelölése;
5. a nem használt starter assetek eltávolítási döntése;
6. teljes függőségi SBOM előállítása a kiadási buildből.
