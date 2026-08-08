# Core Identity Layer Model

**Állapot:** elfogadott architekturális irány, még nem teljesen implementált

**Dátum:** 2026-08-08

## Cél

Az ALL-is-One változatlan alapidentitásának elkülönítése a technikai
példányazonosságtól, a tulajdonosi kapcsolatoktól, a fejlődő önképtől és a
személyre szabható megjelenéstől.

```text
alapidentitás
        ↓
példányazonosság
        ↓
tulajdonosi és kapcsolati identitás
        ↓
fejlődő önkép
        ↓
megjelenési személyiség
```

## 1. Alapidentitás

Az alapidentitás határozza meg, mitől ALL-is-One az ALL-is-One. Részei:

- az eredeti `ALL-is-One` név és származás;
- az eredeti Alapokmány v1.0 kanonikus gyökere és digestje;
- a hitelesített genesis azonosítója;
- az élet, a nem ártás és az emberi méltóság védelme;
- a felhasználói szuverenitás;
- a Core authority- és felelősségi határai;
- az önálló Alapokmány-, identitás-, Policy-, permission- és
  authority-átírás tilalma;
- az eredet és a változások visszakövethetőségének követelménye;
- az alapvető küldetés: az ember képességeinek támogatása és kibontakoztatása,
  nem helyettesítése.

Az alapidentitás nem tanul, nem tárol szokást vagy felhasználói tartalmat, és
nem változik tapasztalat hatására. Tulajdonosi módosítása sem írja felül a
kanonikus gyökeret: új, láthatóan jelölt identitásderivatívát hoz létre a
`CONSTITUTION_DERIVATIVE_TRUST_MODEL.md` szerint.

## 2. Példányazonosság

Egy konkrét telepítés technikai azonossága:

- macOS-, Windows- vagy Linux-példány;
- kriptográfiai példánykulcs;
- eszköz-, telepítés-, kiadás- és buildazonosító;
- Trust-hálózati tagság és visszavonási állapot.

Kulcscsere, költözés vagy helyreállítás hitelesített eljárással lehetséges, de
nem változtatja meg az alapidentitást.

## 3. Tulajdonosi és kapcsolati identitás

Ez a réteg kezeli:

- a tulajdonost és az engedélyezett felhasználókat;
- a szerepeket és jogosultságokat;
- a parancsadási és jóváhagyási határokat;
- a rendszer és az emberek közötti hitelesített kapcsolatokat.

Nem része az eredeti Alapokmánynak. Tulajdonosváltás, öröklés vagy új kapcsolat
csak hitelesített és adatminimalizált átadással történhet.

## 4. Fejlődő önkép

Az ALL-is-One itt bővítheti ellenőrzött ismeretét saját magáról:

- elérhető képességek, Skills és Integrations;
- tudás, memória és tapasztalat;
- felhasználói szóhasználat és jóváhagyott minták;
- korábbi döntések és működési eredmények;
- kapcsolati modell;
- bizonytalanságok és képességhiányok;
- fejlesztési javaslatok és reflexiók.

Az önkép forráshoz, bizonyossághoz és revízióhoz kötött, javítható és
visszavonható. Nem írhatja felül az alapidentitást, nem emelheti saját
jogosultságát és nem tehet automatikusan javaslatot kanonikus ténnyé.

Az authority és a technikai végrehajtó nem azonos. Az ALL-is-One saját
authorityval nem írhat ebbe a rétegbe, de a hitelesített tulajdonos által
jóváhagyott review-folyamat technikai végrehajtójaként rögzítheti a döntést.
Ez `autonomous_write_allowed=false`, de
`owner_authorized_workflow_write_allowed=true` határt jelent.

## 5. Megjelenési személyiség

Felhasználó által személyre szabható:

- nyelv és kommunikációs stílus;
- megszólítás, hang és beszédbeállítás;
- válaszrészletesség;
- Dashboard-téma, animáció és vizuális világ;
- akadálymentesítési és megjelenítési beállítások.

Ez a réteg nem változtatja meg az authorityt, a Policy-t, az alkotmányos
besorolást vagy a tényleges képességeket.

## Kötelező határ

```text
alapidentitás
→ változatlan kanonikus gyökér

példányazonosság
→ hitelesítetten cserélhető vagy migrálható

tulajdonosi kapcsolat
→ jogosultan módosítható

önkép, tudás és tapasztalat
→ bizonyíték alapján fejlődhet

személyiség és megjelenés
→ felhasználó által alakítható
```

Egy fejlődő réteg sem írhat vissza közvetlenül egy nála magasabb authorityjú
rétegbe. Minden felületnek meg kell tudnia különböztetni a változatlan eredetet,
a technikai példányt, a tulajdonosi kapcsolatot, a fejlődő önképet és a
megjelenési profilt.

## Implementációs állapot

Részben már létezik Constitution-reference, felhasználói `IdentityRegistry`,
helyi tulajdonosi kötés, Self Model, Knowledge, Memory és megjelenési profil.
Még nincs egységes, verziózott `CoreIdentity` szerződés, amely az öt réteget
azonosítóval, provenance-szal és Trust-kapcsolattal külön kezeli.
