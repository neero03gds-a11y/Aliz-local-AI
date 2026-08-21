# Digital Ocean asset- és licencmanifest

## Saját projektforrások

- Blender-master, jelenetépítő script, draft render és GLB-export: helyi
  Digital Ocean fejlesztési források.
- Dashboard- és Widget-referenciaképek: vizuális koncepció- és elfogadási
  referenciák; kiadási eredetük/licencük a release előtt külön igazolandó.
- `prototype/app.js`, `styles.css`, `index.html`: helyi prototípusforrás.
- `Blender/References/digital-ocean-v1-textured-target-v1.png`: személyesen
  elfogadott, UI-mentes vizuális célreferencia; SHA-256:
  `5af5d9e65060453298d69eabe9b5f377fccf61936c6002037a13fa8aaee16966`.
- `Blender/LayeredWorld/SourceTextures/v14/concept-layers/`: a fenti
  célreferencia változatlan RGB-pixeljeiből, kizárólag származtatott
  alfa-maszkokkal készített helyi technikai rétegbontás. Nem tartalmaz
  generált helyettesítő textúrát, és nem minősül kiadási assetnek vagy
  személyesen elfogadott Blender-megvalósításnak.

## Harmadik fél

- Three.js és a mellékelt `GLTFLoader` / `BufferGeometryUtils`: MIT licenc,
  a forrásfájlok licencfejlécével együtt vendorizálva.

## Release-kapu

A csomag jelenleg fejlesztési prototípus. Kiadás előtt kötelező:

1. minden referencia- és textúraasset eredetének igazolása;
2. a Three.js pontos verziójának és MIT licencszövegének rögzítése;
3. a duplikált draft/master exportok kiadási csomagból való kizárása;
4. a jóváhagyott GLB és képek SHA-256 manifestjének elkészítése.
