---
title: "Prólogo. Cuando arde el monte"
---

## Qué pasó el 6 de abril de 2026

La noche del 6 de abril de 2026, a la 01:30, empezó a arder una ladera junto a la aldea de Bustantigo. Es una parroquia de montaña del municipio (concejo, como se llama en Asturias) de Allande, en el occidente de Asturias. En Asturias, una parroquia es una parte del municipio: unas cuantas aldeas alrededor de una iglesia.

No fue el único incendio. El servicio europeo EFFIS cartografía las zonas quemadas de toda Europa a partir de imágenes de satélite. En Asturias registró 31 incendios que empezaron ese día[^1].

Nos quedamos con el mayor de ellos: **700 hectáreas**. Es la mayor zona quemada de Asturias en 2026[^1].

No ardió bosque. Según EFFIS, el 98,9 % de la superficie quemada es terreno abierto sin árboles: matorral y hierba. El bosque de frondosas es el 1,1 %[^1].

Y no es la primera vez que este lugar arde. En abril de 2017, EFFIS registró aquí una zona quemada de 758 hectáreas. Cubre el 44 % de lo que ardió en 2026[^1].

**Casi la mitad de esta ladera ha ardido dos veces en nueve años.**

## Por qué Asturias arde en primavera

En Asturias, los grandes incendios no llegan en verano, como en el sur de España, sino al final del invierno y en primavera.

Entre 1984 y 2024 hubo en Asturias 73 grandes incendios, de más de 500 hectáreas cada uno. Cuarenta de ellos fueron en febrero, marzo y abril. Es el 54,8 %[^2].

2026 fue igual. De enero a octubre, EFFIS registró en Asturias 442 zonas quemadas, y 387 de ellas en febrero, marzo y abril[^1]. Calculamos la proporción: 387 / 442 × 100 ≈ 88 %.

Y lo que arde no es sobre todo bosque. De toda la superficie quemada en Asturias entre 2011 y 2024, el 81,7 % es terreno sin árboles[^2].

**El incendio típico de Asturias es esto: final del invierno o primavera, matorral y ladera de montaña.**

## Para qué saber cuánto ardió

La superficie quemada y el perímetro no sirven solo para un informe. De ellos dependen decisiones:

1. **La ley.** La ley española de montes prohíbe cambiar el uso de un terreno forestal quemado durante al menos 30 años[^3]. Para aplicarla hay que saber por dónde pasa el perímetro.
2. **Los planes.** El plan de Asturias contra los incendios forestales para 2026–2030 se basa en la superficie quemada de los incendios pasados[^2].

**Un error en la superficie no se queda en el papel: pasa a las decisiones.**

## Un incendio, dos cifras y ninguna incertidumbre

¿Cuánto ardió en Bustantigo? Hay dos fuentes abiertas:

- EFFIS da **700 ha**[^1];
- el catálogo abierto de grandes incendios de España edu.forestry.es da **681 ha**. Su perímetro está dibujado sobre una imagen del satélite Sentinel-2 del 8 de abril, y el autor avisa de que los perímetros pueden desviarse cientos de metros[^4].

La diferencia entre las dos cifras es pequeña: 700 − 681 = 19 ha. En porcentaje: 19 / 700 × 100 ≈ 2,7 %.

El problema es otro. Ninguna de las dos cifras lleva incertidumbre. No sabemos si 700 significa «entre 690 y 710» o «entre 600 y 800». Un topógrafo no entrega una medida sin su estimación de precisión. La superficie quemada es una medida igual que esa.

**La respuesta correcta a «¿cuánto ardió?» es un número, su incertidumbre y una explicación de cómo se han obtenido.**

## Por qué en la montaña es más difícil medir

El satélite no ve el fuego. Mide la luz que refleja el suelo. Una ladera quemada refleja la luz de forma distinta a una ladera viva, y por esa diferencia se encuentra la zona quemada.

Pero en la montaña, la cantidad de luz depende además de la propia ladera: de hacia dónde mira y de lo alto que esté el sol.

El satélite Sentinel-2 pasa sobre Asturias por la mañana, hacia las 11:20 en tiempo universal. La tabla muestra la fracción de luz directa que recibe el terreno en ese momento. El 1 significa que los rayos caen perpendiculares sobre la superficie. El 0, que pasan rasantes sobre ella[^5].

| Fecha | Altura del sol | Terreno llano | Ladera norte de 25° | Ladera sur de 25° |
|---|---|---|---|---|
| 20 de febrero | 32° | 0,54 | 0,16 | 0,81 |
| 3 de abril | 49° | 0,75 | 0,43 | 0,93 |
| 21 de junio | 66° | 0,91 | 0,69 | 0,96 |

Qué vemos aquí:

1. **La ladera sur** recibe casi la misma luz todo el año: entre 0,81 y 0,96.
2. **La ladera norte** recibe en junio unas cuatro veces más luz que en febrero: 0,69 / 0,16 ≈ 4,3.

Para un incendio de primavera, esto importa. La imagen de «antes del incendio» se toma con el sol bajo, y cada imagen de «después», con el sol cada vez más alto. La ladera norte recibe más luz de una imagen a la siguiente, aunque en ella no haya cambiado nada.

Las imágenes de Sentinel-2 nos llegan ya procesadas, y ese procesado corrige la iluminación de las laderas con un modelo del relieve. Pero el informe de calidad de estos datos dice que, en las laderas en sombra, la corrección topográfica a veces se pasa[^6].

**Así que no podemos fiarnos sin más de los números de las laderas. Hay que comprobar tanto la propia luz como la corrección topográfica.**

## Qué se sabe ya

Todo esto ya se ha estudiado por partes:

1. **Cómo se encuentra la zona quemada.** Se comparan imágenes de antes y de después del incendio. Los propios autores del método recomiendan usar imágenes de la misma estación[^7].
2. **La huella se debilita con el tiempo.** En Portugal lo calcularon con los incendios de 1984–2022: el índice con el que se encuentra la zona quemada pierde 0,0009 por cada día que pasa entre el incendio y la imagen. A los 110 días, la pérdida supera 0,1[^8].
3. **La estación y el relieve distorsionan el resultado.** Se demostró en Alaska[^9]. En Grecia se demostró que la distinta iluminación de las laderas también interfiere[^10].

En los trabajos que hemos encontrado y leído no hay una medida así para los incendios de primavera en el matorral de montaña de Asturias.

## Qué vamos a hacer

Vamos a responder a tres preguntas:

1. **Cuánto ardió en Bustantigo.** La respuesta es un número con su incertidumbre.
2. **Cómo cambia la huella del incendio en las imágenes en los meses siguientes.** Y qué parte de ese cambio es el simple cambio de estación, con el sol más alto y la vegetación más verde, y qué parte es la recuperación de la propia zona quemada. Lo comprobaremos en el incendio de Bustantigo y en otros seis grandes incendios de esa misma primavera.
3. **Qué les hace la corrección topográfica a nuestros números.**

Trabajamos con imágenes abiertas de Sentinel-2 y con programas gratuitos: Copernicus Browser, SNAP, QGIS y Google Earth Engine.

Nos comprobamos a nosotros mismos con cuatro reglas:

1. **Los criterios, antes del cálculo.** Las preguntas, los métodos y las señales por las que sabremos que nos hemos equivocado se escriben y se publican antes de obtener el resultado.
2. **El mapa de la zona quemada se comprueba con puntos aleatorios.** Las reglas de la comprobación también se escriben de antemano.
3. **Vamos al lugar del incendio.**
4. **Cada número lo calculamos de dos maneras.**

Lo que no afirmamos:

- nada sobre cuánto dañó el incendio el suelo y las plantas: para eso harían falta mediciones sobre el terreno justo después del incendio, y no las hay;
- nada sobre las causas de los incendios;
- nada sobre los incendios en general: siete incendios de una misma primavera siguen siendo siete incendios.

Cualquier respuesta será un resultado. También la respuesta «la luz apenas influye» y la respuesta «no se pueden separar».

Todo esto se puede repetir con cualquier incendio: las imágenes de Sentinel-2 son abiertas y gratuitas en cualquier punto de la Tierra. Donde haya que poner datos propios, lo indicaremos.

**No necesitamos un mapa bonito de la zona quemada, sino un número en el que se pueda confiar y saber hasta qué punto se puede confiar en él.**

## Notas y fuentes

[^1]: EFFIS, sistema europeo de información sobre incendios forestales, servicio de datos de zonas quemadas (burnt areas API), registros de Asturias, descarga del 19/11/2026: zona quemada 294223, Allande, inicio el 6/04/2026 a la 01:30, 700 ha, 98,9 % de otra vegetación natural y 1,1 % de bosque de frondosas; zona quemada 10242, Allande, abril de 2017, 758 ha; número de zonas quemadas por fecha de inicio. <https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/>
[^2]: Principado de Asturias, *Estrategia de prevención y lucha contra los incendios forestales en Asturias (EPLIFA) 2026–2030*: 40 de los 73 grandes incendios de 1984–2024, en febrero, marzo y abril (54,8 %); el 81,7 % de la superficie quemada en 2011–2024, sin cubierta arbórea. <https://www.asturias.es/documents/d/guest/eplifa_2026-2030-con-anejos_03062026> (consultado el 29/11/2026)
[^3]: Ley 43/2003, de 21 de noviembre, de Montes, artículo 50. <https://www.boe.es/buscar/act.php?id=BOE-A-2003-21339#a50>
[^4]: edu.forestry.es, «Grandes Incendios Forestales 2026 en España»: Allande, inicio el 06/04/2026, 681 ha, perímetro sobre una imagen de Sentinel-2 del 08/04/2026; aviso de errores de cientos de metros en los perímetros. <https://edu.forestry.es/p/gif2026.html> (consultado el 29/11/2026)
[^5]: Cálculo propio para 43,36° de latitud norte, 6,67° de longitud oeste, 11:20 en tiempo universal. Posición del sol con las fórmulas de la NOAA; fracción de luz directa: coseno del ángulo entre el rayo y la perpendicular a la ladera. Altura del sol del 3 de abril cotejada con la ficha de la imagen: 49,3°.
[^6]: ESA, *Sentinel-2 L2A Data Quality Report*, apartado «Terrain over-correction on shaded areas». <https://sentinel.esa.int/documents/247904/685211/Sentinel-2-L2A-Data-Quality-Report> (consultado el 29/11/2026)
[^7]: Key, C. H., Benson, N. C. (2006). *Landscape Assessment (LA)*. USDA Forest Service, RMRS-GTR-164-CD.
[^8]: Jahanianfard, D., Parente, J., Gonzalez-Pelayo, O., Benali, A. (2025). Multidecadal satellite-derived Portuguese Burn Severity Atlas (1984–2022). *Earth System Science Data* 17, 4957–4984. <https://doi.org/10.5194/essd-17-4957-2025> (consultado el 29/11/2026)
[^9]: Verbyla, D. L., Kasischke, E. S., Hoy, E. E. (2008). Seasonal and topographic effects on estimating fire severity from Landsat TM/ETM+ data. *International Journal of Wildland Fire* 17, 527–534. <https://doi.org/10.1071/WF08038>
[^10]: Veraverbeke, S., Verstraeten, W. W., Lhermitte, S., Goossens, R. (2010). Illumination effects on the differenced Normalized Burn Ratio's optimality for assessing fire severity. *International Journal of Applied Earth Observation and Geoinformation* 12, 60–70. <https://doi.org/10.1016/j.jag.2009.10.004>
