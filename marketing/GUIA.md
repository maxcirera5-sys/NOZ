# NOZ · Guia de l'equip de màrqueting

Tot l'equip llegeix això abans de fer res.

## La idea
La gent veu una tira al nas i pregunta. NOZ respon amb humor sec i cares reals. La tira és l'única cosa de color.

## Look
- Foto real en blanc i negre; l'únic color és el verd `#C6FF00` de la tira. Es fa amb `estudi/prepara_fotos.py`.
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
```
A `<treball>` hi ha d'haver també `logo_lima.png`, `logo_negre.png` i les fonts Titillium Web (`@fontsource/titillium-web`). El connector de Drive no baixa fitxers de més de 10 MB.
