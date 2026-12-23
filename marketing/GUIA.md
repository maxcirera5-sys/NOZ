# NOZ · Guia de l'equip de màrqueting

Tot l'equip llegeix això abans de fer res.

## La idea
La gent veu una tira al nas i pregunta. NOZ respon amb humor sec i cares reals. La tira és l'única cosa de color.

## Look
- **Cartell**: persona real retallada, trama de punts, vora blanca, fons pla i cinta inclinada amb el text. La tira sempre neta i en color. `estudi/trama.py` + `estudi/tanda2.mjs`.
- **Objecte 3D**: la tira convertida en una altra cosa (halter, pista, medalla) sobre verd o gris. `estudi/escenes3d.py`.
- Una foto en blanc i negre amb un titular a sobre no és prou: cada peça ha de tenir una idea que es vegi sense llegir. (La persona va trobar poc creativa la tanda 1.)
- Colors: `#C6FF00`, `#FFFFFF`, `#E5E5E5`, `#0B0B0B`. Una peça tota verda de cada quatre o cinc, per donar ritme a la graella.
- Titulars: Titillium Black inclinada, en majúscules, màxim 7 paraules. Text petit: Inter, una sola frase.
- Mai retocar la cara de ningú ni generar persones, testimonis o resultats amb IA. La IA serveix per a fons, producte i animació.
- Escriure sempre NOZ, mai NGZ.

## Veu
Castellà, de tu, frases curtes. Humor de vestidor. Parlem d'entrenar, no de salut.

## Què es pot dir
| Sí | No |
| --- | --- |
| Tira. Pega. Entrena. | Més oxigen, millor oxigenació |
| Tiras nasales para tu entrenamiento | Millora el rendiment, menys fatiga, percentatges |
| 30 tiras, 23,90 €, envío gratis en España | Roncs, apnea, congestió, son |
| Com es posa i com se sent qui la porta | Grau mèdic, hipoal·lergènic, marcatge CE |

- En anuncis, enquadrar la bossa perquè només se'n llegeixi el logo i «Tiras nasales».
- Res de reaccions, ressenyes o proves que no hagin passat.
- Anuncis de pagament: sense marques d'altri visibles (samarretes, vambes, escuts) i sense fotos de fotògrafs de cursa si no hi ha permís.
- Tota persona que surti ha d'haver dit que sí per escrit, també per a anuncis.
- Abans d'anunciar un preu o una subscripció, comprovar-ho a la botiga.

## Formats
| Ús | Mida |
| --- | --- |
| Feed i carrusel | 1080×1350 JPG |
| Stories, Reels i anuncis verticals | 1080×1920; res important al 14 % de dalt ni al 20 % de baix |
| Anuncis de feed | 1080×1350 JPG |
| Web | 2400×1000 i 1080×1500 JPG |

## On es desa
- Originals: Drive, carpeta NOZ › Marketing (i l'arrel del Drive).
- Peces acabades: Drive, NOZ › Marketing › `NOZ_Contingut_AAAA-MM`.
- Aquest repositori és públic: hi van guies, textos i codi. **Les peces amb cares, només al Drive.**

## Com es produeix
```
python marketing/estudi/prepara_fotos.py <originals> <treball>/img
node   marketing/estudi/peces.mjs   <treball> <sortida> [filtre]
python marketing/estudi/videos.py   <treball> <clips>  <sortida>/reels
python marketing/estudi/trama.py <retall.png> <renders>/p_<foto>.png <x0> <y0> <x1> <y1> 13 <treball>/tires.json
python marketing/estudi/escenes3d.py <treball> <renders> <escena> 1080 1350 72      # Python 3.11, bpy 4.2.0
node   marketing/estudi/tanda2.mjs <treball> <renders> <sortida> [filtre]
python marketing/estudi/reel3d.py  <treball> <renders> <sortida> <reel.mp4>
```
Els retalls surten de `@imgly/background-removal-node` (local, sense pujar cares enlloc). `tires.json` té el contorn de la tira de cada foto, marcat a mà.

A `<treball>` hi ha d'haver també `logo_lima.png`, `logo_negre.png` i les fonts Titillium Web (`@fontsource/titillium-web`). El connector de Drive no baixa fitxers de més de 10 MB.
