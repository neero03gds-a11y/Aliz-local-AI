# SECURITY 4.11 — Voice Authority Foundation

A külön Voice Authority Registry a tulajdonos által később menthető irányítói
szerepek helyét készíti elő: vendég, korlátozott kezelő, meghatalmazott
irányító, tulajdonos. A Foundation nem tárol hangfelvételt, hangmintát,
voiceprintet vagy biometrikus eredményt; csak későbbi, platformoldali profilra
mutató átlátszatlan referencia helye létezik.

Ismeretlen vagy csak felismert (nem ellenőrzött) hang beszélgethet, de nem ad
rendszerutasítást. Az első kiadás ajánlott profiljában high-risk műveletnél a
hitelesített tulajdonosi hang mellett friss platformhitelesítés szükséges.
Később a manuálisan választott `convenient` vagy `custom` profil elfogadhatja
a párosított, hitelesített és megfelelő authorityjú eszközön futó aktív
hangmunkamenet konkrét Core-kihívására adott határozott megerősítést is. Ez
mindig művelethez kötött, lejáró és egyszer használható; általános hangos
felhatalmazás nem jön létre.
