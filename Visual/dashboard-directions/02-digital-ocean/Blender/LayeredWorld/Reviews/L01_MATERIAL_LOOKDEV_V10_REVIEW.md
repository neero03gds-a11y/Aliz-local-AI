# Digital Ocean — L01 anyagpróba v10

Status: `material_direction_improved_pending_personal_review`

Date: `2026-08-13`

## Megőrzött alap

- A v8 nyolcszigetes teraszgeometria és kamera változatlan.
- A v9 script, master és render történeti bizonyítékként változatlan.
- A v10 külön scriptből, külön masterbe és külön renderbe készült.

## V9 → v10 korrekció

- A teraszvonal vastagsága körülbelül harmadára csökkent.
- Minden negyedik szint kap erősebb kontúrt; a többi visszafogott.
- A felszíni pontok lényegesen kisebbek és ritkábbak.
- A funkciószigetek sötétebb teal, a Core mélyebb borostyán anyagot kapott.
- Az összfény és a helyi Core-fények intenzitása csökkent.
- A szakadék kontúrjai vékonyabbak és sötétebbek.

## Összehasonlítási döntés

Az értékelés a rögzített kamerás `koncepció | v10` képből történt.

### Javult

- A v9 fehér neonmakett-hatása megszűnt.
- A teraszok újra a sziget geometriájának részeként olvashatók.
- A Core és a hét domain színhierarchiája nyugodtabb és közelebb került a
  referencia sötét karakteréhez.
- A mikrocsomópontok már nem dominálják a kompozíciót.

### P0 nyitott eltérések

- A szigetek belső, réteges fénytérfogata még hiányzik; az anyag továbbra is
  inkább sötét palást, mint óceánból kinövő fénystruktúra.
- Nincs folytonos sötét vízközeg, ezért a szigetek tárgyakként ülnek egy síkon.
- Nincsenek organikus, elágazó adatáramlatok és parti fényreakciók.
- A Core nem rendelkezik még szabálytalan, több mélységben elhelyezett
  borostyán–pezsgő hotspotokkal.
- A szakadék alsó világa köd és víz nélkül túl fekete, a mélység nem olvasható.

### P1 nyitott eltérések

- A domain-szigetek közötti karakterkülönbséget a fény- és mikrostruktúra még
  nem követi eléggé.
- A koncepció távolsági kontraszthierarchiája csak a víz és atmoszféra
  rétegeivel reprodukálható.

## Következő kapu

A következő érdemi vizuális lépés nem újabb kontúrfényesítés, hanem külön,
kapcsolható vízréteg a v10 fölött:

1. közel fekete, mély teal vízfelület nagyon gyenge Fresnellel;
2. finom, lokalizált felszíni mikrostruktúra;
3. a szigetek körül sűrűsödő, kifelé elhaló parti fény;
4. csak ez után elágazó adatáramlatok és vízesés.

## Bizonyítékok

- `Scripts/build_l01_material_lookdev_v10.py`
- `Masters/digital-ocean-layered-l01-material-lookdev-v10.blend`
- `Renders/digital-ocean-layered-l01-material-lookdev-v10.png`
- `Renders/digital-ocean-layered-l01-material-lookdev-v10-composition-proof.png`
- `Renders/digital-ocean-dashboard-overview-vs-l01-material-lookdev-v10.png`

Személyes elfogadást nem állít. Git-, Core-, Alpha-, Presentation- vagy más
témamódosítás nem történt.
