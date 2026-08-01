# Animációs szabályok

## Alapelv

Minden animáció determinisztikus alapállapotból indul. Az alkalmazás nem
adhat véletlen kezdőpozíciót, orientációt vagy fázist egyetlen objektumnak
sem.

## Közös állapotok

| Állapot | Föld | Gyűrű | Külső komponensek |
|---|---|---|---|
| `idle` | áll | áll, halvány | áll |
| `working` | lassan forog | ellenirányban, lassan forog | engedélyezett orsómozgás |
| `speaking` | lassan forog | hangvezérelt deformáció/fény | állapotfény |
| `locked` | áll vagy minimális pulzus | arany-vörös | áll |
| `warning` | lassított mozgás | borostyán pulzus | figyelmeztető jel |
| `error` | áll | vörös jelzés | áll |

## Alaptranszform

- Minden dinamikus objektumhoz `base_position`, `base_rotation` és
  `base_scale` tartozik a jelenetmanifestben.
- Az animáció delta-transzformot alkalmaz az alapállapotra.
- Animáció végén az objektum meghatározott idő alatt visszatér az
  alaptranszformjára.
- Oldalsáv, ablakméret és UI-panel nem módosíthat 3D transzformot.

## Atlantis

- stabil origó és javított orr–farok tengely;
- külön, névvel ellátott animációs sáv;
- csak Core-esemény mozdíthatja el az alaphelyzetből;
- minden esemény után determinisztikusan visszatér az alaphelyzetbe;
- induláskor nem örökölhet előző session- vagy random pozíciót.

## Discovery

A Discovery azonos szerződést követ, saját alaptranszformmal és bejövő
adatfolyam-szereppel.
