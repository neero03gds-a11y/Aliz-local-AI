# KNOWLEDGE 21.2-E/F és SKILLS 7.13–7.15

## Foundation Knowledge

A 21.2-E/F két új packja további 12 forrásolt, magyar–angol fogalmat ad.
A review-zott katalógus ezzel 38 fogalom. A 80–150 fogalmas teljes `21.2`
cél továbbra is részleges, ezt a Dashboard és az önkép sem állíthatja késznek.

## Skill-javaslat életciklusa

```text
7.12 Procedural Learning Candidate
        ↓
7.13 digest-kötött, verziózott, inaktív Skill Proposal Package
        ↓
7.14 determinisztikus validációs bizonyíték
        ↓
7.15 owner + Policy + signing evidence alapú aktiválási engedély
        ↓
külön Capability/Skill Registry update és runtime aktiválás
```

### Biztonsági határ

- A Proposal Package nem telepített Skill.
- A validációs szerződés nem futtat önkényes kódot.
- Sikertelen vagy hiányos validáció nem hagyható jóvá.
- Az approval rekord nem módosítja automatikusan a Registryt.
- Runtime aktiválás csak exact proposal digest és külön integráció után lehet.

A következő sprint a `7.16 Skill Outcome & Revision`, majd a valódi registry-
tranzakció és rollback integráció megtervezése.
