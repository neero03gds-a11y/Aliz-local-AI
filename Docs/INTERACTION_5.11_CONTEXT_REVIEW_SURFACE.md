# INTERACTION 5.11 — Context Review Surface

**Állapot:** helyi ellenőrzésre kész; Git-rögzítés előtt
**Dátum:** 2026-07-26

## Cél

A korábbi `CONTEXT 8.2`–`8.4` Core-képességekhez egy szűk, helyi Web UI
áttekintőfelület tartozik. A felhasználó a következő, egyetlen AI-kérés előtt
láthatja, hogy a Core pontosan milyen, már ellenőrzött munkaterületi tényeket
készül az AI-szolgáltatónak átadni.

## Felhasználói folyamat

1. A felhasználó kiválaszt egy elérhető providert és modellt.
2. Megadja a projektmappa teljes útvonalát, majd a `Context Pack
   előkészítése` gombot választja.
3. A Local Web UI csak a Core `prepare_workspace_context_review` útvonalát
   hívja. A Core read-only Workspace Orientationt futtat, majd allowlistelt,
   összesített tényekből készít packot.
4. A felület megmutatja a provider–modell célját, a lejáratot és az egyes
   tények eredetét.
5. A felhasználó eltávolíthatja a packot, vagy az ugyanazon providerhez és
   modellhez küldött következő AI-üzenethez csatolhatja.
6. A review az elküldéskor helyben eltűnik; Core-szinten is egyszer
   használható és rövid idő után lejár.

## Korlátok

- Az előkészítés nem küld adatot providernek.
- Nem jelenhet meg abszolút útvonal, fájlnévjegyzék, fájltartalom, titok vagy
  tartós memória.
- A pack provider- és modellkötött; ezek módosítása a böngészőben azonnal
  elveti az előkészített reviewt.
- Távoli providerhez a meglévő, üzenetenkénti explicit adatküldési jóváhagyás
  továbbra is kötelező. A felirat ilyenkor azt is kimondja, hogy a látható
  Context Pack része a küldésnek.
- A felület nem minősít, nem választ fájlt és nem ad végrehajtási engedélyt.

## Felelősségi határ

```text
Local Web UI
  -> Core.prepare_workspace_context_review
  -> Workspace Orientation (read-only)
  -> VerifiedContextSource allowlist
  -> rövid életű TaskContextReview
  -> következő explicit AI-kérés + Remote Provider Security
```

A Web UI nem szerkeszti a packot. A nyelvi modell csak az explicit, Core által
jóváhagyott és a felhasználó által láthatóan elfogadott kontextust kapja meg;
nem lesz a munkaterület tulajdonosa vagy böngészője.

## Ellenőrzés

- `test_local_web.py`: az új `/api/context/workspace/prepare` végpont és a
  review-adat megjelenítéséhez szükséges HTML-horgok ellenőrzése.
- `test_context_source.py`: csak allowlistelt, összesített Workspace tények
  kerülhetnek a packba.
- `test_user_interaction.py`: a review csak egyszer, a megfelelő
  provider–modell párral kapcsolható az AI-kéréshez.
