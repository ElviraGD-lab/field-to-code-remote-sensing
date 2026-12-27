---
title: "2.4 El relieve bajo la zona quemada"
---

> **Ruta de la investigación.** Etapa 2 de 8: el relieve. Tenemos la pendiente y la orientación. Hoy calculamos qué terreno hay bajo la zona quemada y bajo los incendios anteriores. Es la primera tabla de la investigación sobre la propia ladera.

## Dónde estamos

Tenemos la capa de pendiente y la capa de orientación de toda la ventana de trabajo. Y antes, cuando buscamos los incendios anteriores de esta ladera, dividimos la zona quemada de 2026 en trozos según el último incendio anterior: lo que ardió en 2022–2023, lo que ardió en 2017 y lo que, según la base de EFFIS, no ha ardido desde 2016. Es un primer vistazo con los perímetros groseros de EFFIS, no las clases de la propia investigación. Pero ya plantea una pregunta importante: si los trozos con historias distintas están sobre terrenos distintos, cualquier diferencia de vegetación entre ellos se puede atribuir al fuego por error. La pregunta de la lección: ¿qué terreno hay bajo la zona quemada y bajo cada clase de último incendio?

## Qué tendremos al final

- `work/slope_class_2m_window.tif`: las clases de pendiente: 1, menos de 15°; 2, de 15° a 30°; 3, más de 30°. En el resto del libro, «las clases de pendiente».
- `work/aspect4_2m_window.tif`: un ráster intermedio: los cuatro lados de la ladera, sin la clase «llano». Solo hace falta para el paso siguiente.
- `work/aspect_class_2m_window.tif`: las clases de orientación: 1, norte; 2, este; 3, sur; 4, oeste; 5, llano. En el resto del libro, «las clases de orientación».
- `work/effis_294223_last_fire_terrain.gpkg`: los trozos de la zona quemada según el último incendio, cada uno con cuántas celdas de cada clase de relieve tiene debajo. En el resto del libro, «el relieve por clases de último incendio».
- Una tabla del relieve bajo la zona quemada y bajo cada clase de último incendio.

## Preparación

Abrimos el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el panel `Layers`, marcamos la capa `effis_294223_last_fire`: la vamos a necesitar como perímetros. Las capas `slope_2m_window` y `aspect_2m_window` tienen que estar en el proyecto; da igual si se ven o no.

## Investigación

**Para qué lo necesita el proyecto.** Las clases de ladera las anotó el plan de la investigación antes de todos los cálculos [4]. Orientación: norte (de 315° a 45°), este (45°–135°), sur (135°–225°), oeste (225°–315°) y «llano», donde la pendiente es menor de 5°. Pendiente: menos de 15°, de 15° a 30°, más de 30°. Dentro de estas clases compararemos lo quemado con lo no quemado. Hoy miramos por primera vez cuánto hay de cada clase bajo la zona quemada y si se reparte igual entre los trozos con historias de incendios distintas.

**Qué se sabe.** La orientación no se puede promediar: es un ángulo en un círculo, y la media de 350° y 10° es 180°, el sur. Por eso el relieve bajo un perímetro no se describe con una media, sino con las proporciones de las clases: cuántas celdas de cada clase han caído bajo el perímetro. Una celda es un cuadrado de 2 × 2 m, es decir, 4 m², y el número de celdas da directamente la superficie. En QGIS hay dos herramientas para esto: `Reclassify by table` pasa los números del ráster a clases con una tabla, y `Zonal histogram` cuenta cuántas celdas de cada valor hay bajo cada perímetro [1].

**Qué opciones hay.**

1. **La media en el perímetro.** Una sola herramienta, y cada trozo tiene su pendiente media y su orientación media. Pero la orientación media no se puede calcular, y la pendiente media esconde lo principal: la mitad del trozo puede ser suave, y la otra mitad, un cortado.
2. **Convertir el ráster en polígonos e intersecarlos con los perímetros.** Saldría un mapa exacto de las clases, pero son millones de polígonos pequeños, y intersecarlos lleva mucho tiempo.
3. **Clases del ráster y recuento de celdas bajo los perímetros.** Primero pasamos la pendiente y la orientación a las clases del plan, y después contamos las celdas de cada clase bajo cada trozo de la zona quemada.

**Nuestra elección y por qué.** El tercer camino: responde exactamente a la pregunta del plan (cuánto hay de cada clase) y trabaja directamente con la malla, sin conversiones de más. Las clases de pendiente y de orientación las hacemos con la herramienta `Reclassify by table`; la clase «llano», con la calculadora ráster de GDAL; el recuento, con `Zonal histogram`.

**Qué nos puede engañar y cómo nos daremos cuenta.**

- **Un valor justo en el límite.** ¿Dónde va una pendiente de exactamente 15°, en la primera clase o en la segunda? Cogemos una sola regla para todas las tablas: el límite inferior entra en la clase, y el superior, no. 15° ya es la segunda clase. Comprobación: la regla se elige en la ventana de la herramienta, la misma para las dos tablas.
- **El norte, a los dos lados del cero.** La clase norte va de 315° a 360° y de 0° a 45°. En la tabla son dos filas con el mismo código. Comprobación: la tabla de orientación tiene cinco filas, no cuatro.
- **El «llano» lo decide la pendiente, no la orientación.** Un sitio suave tiene orientación, pero para el plan no importa: una ladera de menos de 5° es de la clase «llano», mire hacia donde mire. Comprobación: un paso aparte con la calculadora.
- **Terreno totalmente llano.** Donde la pendiente es exactamente 0°, la celda no tiene dirección y GDAL pone en la orientación «sin datos» (−9999). La calculadora, si una entrada es «sin datos», da «sin datos» y no la clase 5. Comprobación: las sumas de celdas por pendiente y por orientación bajo la zona quemada deben coincidir; a nosotros nos coinciden, no hay celdas así.
- **El código «sin datos».** Si «sin datos» coincide con el código de una clase, la clase desaparece. Las clases van de 1 a 5; «sin datos» es 0.
- **Una celda en el borde del perímetro.** Una celda entra entera en el recuento o no entra. Por eso la superficie por celdas es cercana a la del perímetro, pero no tiene por qué coincidir hasta las centésimas. Comprobación: compararemos la suma de las celdas bajo la zona quemada con la superficie del perímetro.
- **Los perímetros groseros de EFFIS.** Los trozos por último incendio están hechos con los perímetros de EFFIS. Es un primer vistazo, no las clases de la investigación: la verdadera historia de incendios de la ladera la tomaremos más adelante de un conjunto ya hecho con imágenes Landsat, y la comprobaremos. Comprobación: así lo escribimos en las conclusiones.

![Las clases del plan de la investigación: pendiente, códigos 1, 2 y 3 (menos de 15°, 15–30°, más de 30°); orientación, norte 1, este 2, sur 3, oeste 4, «llano» 5 con una pendiente de menos de 5°; el norte ocupa 315°–360° y 0°–45°; 0, sin datos](../../images/ch02-04-class-key.svg)

## Cómo se hace

### Paso 1. Las clases de pendiente

**Para qué.** Pasar la pendiente en grados a las tres clases del plan.

**Data**

- Ráster: `slope_2m_window` (la capa de pendiente).
- Tabla de clases:

| Minimum | Maximum | Value |
|---|---|---|
| 0 | 15 | 1 |
| 15 | 30 | 2 |
| 30 | 90 | 3 |

La pendiente nunca es mayor de 90°, así que el límite superior de la última clase es 90.

1. Menú `Processing` → `Toolbox`. Con teclas: macOS, `Cmd+Alt+T`; Windows y Linux, `Ctrl+Alt+T`.
2. En el campo de búsqueda de la parte superior del panel `Processing Toolbox` escribimos `reclassify`. En el grupo `Raster analysis` abrimos con doble clic `Reclassify by table`.
3. `Raster layer`: `slope_2m_window`. `Band number`: `Band 1 (Gray)`.
4. `Reclassification table`: pulsamos `…` a la derecha del campo. En la misma ventana se abre el panel `Reclassification table`, con las columnas `Minimum`, `Maximum` y `Value`. Pulsamos tres veces `Add Row`. Con doble clic en cada casilla escribimos los números de la tabla de arriba. Pulsamos `OK`: el panel se cierra, y en el campo pone `Fixed table (3x3)`.
5. Si no se ven los campos de debajo, desplegamos `Advanced Parameters` en la parte superior de la ventana.
6. `Output NoData value`: `0`. El cero no lo usa ninguna clase.
7. `Range boundaries`: `min <= value < max`: el límite inferior entra en la clase, y el superior, no.
8. Casilla `Use NoData when no range matches value`: la marcamos. Si un número no cae en ninguna clase, que sea «sin datos» y no el valor antiguo.
9. `Output data type`: `Byte`, números enteros de 0 a 255. Para códigos de 1 a 5 basta, y el fichero es cuatro veces más pequeño.
10. `Reclassified raster`: `…` → `Save to File…` → carpeta `bustantigo/work/`, nombre `slope_class_2m_window.tif` → `Save`.
11. `Run` y después `Close`.

En el panel `Layers` ha aparecido la capa `slope_class_2m_window`: tres tonos de gris en lugar de una escala continua.

### Paso 2. Los cuatro lados de la ladera

**Para qué.** Pasar la orientación a cuatro lados: norte, este, sur, oeste.

**Data**

- Ráster: `aspect_2m_window` (la capa de orientación).
- Tabla de clases: cinco filas, porque el norte está a los dos lados del cero:

| Minimum | Maximum | Value |
|---|---|---|
| 0 | 45 | 1 |
| 45 | 135 | 2 |
| 135 | 225 | 3 |
| 225 | 315 | 4 |
| 315 | 361 | 1 |

¿Por qué 361? La orientación puede ser exactamente de 360°, que también es el norte. Con la regla «el límite superior no entra» y un límite de 360, esa celda no caería en ninguna clase.

1. En `Processing Toolbox` volvemos a abrir `Raster analysis` → `Reclassify by table`.
2. `Raster layer`: `aspect_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Reclassification table`: `…` → cinco veces `Add Row` → escribimos la tabla de arriba → `OK`. En el campo pone `Fixed table (5x3)`.

![Panel Reclassification table: cinco filas: 0–45 → 1, 45–135 → 2, 135–225 → 3, 225–315 → 4, 315–361 → 1](../../images/ch02-04-fixed-table.jpg)

4. `Output NoData value`: `0`. `Range boundaries`: `min <= value < max`. Casilla `Use NoData when no range matches value`, marcada. `Output data type`: `Byte`.
5. `Reclassified raster`: `…` → `Save to File…` → `bustantigo/work/`, nombre `aspect4_2m_window.tif` → `Save`.
6. `Run` y después `Close`.

Ha aparecido la capa `aspect4_2m_window`. Es un ráster intermedio: todavía no tiene la clase «llano».

### Paso 3. La clase «llano»

**Para qué.** Donde la pendiente es menor de 5°, poner el código 5 en lugar del lado de la ladera.

**Data**

- Ráster A: `aspect4_2m_window`, los cuatro lados.
- Ráster B: `slope_2m_window`, la pendiente en grados.
- Fórmula: `A*(B>=5)+5*(B<5)`.

Cómo se lee la fórmula. `(B>=5)` vale 1 donde la pendiente es de 5° o más, y 0 donde es menor. `(B<5)`, al revés. Resultado: en una ladera queda el lado `A`, y en un sitio llano, 5. Así se escriben las condiciones en `Raster calculator` [2]: es la sintaxis del programa `gdal_calc` [3].

1. En el campo de búsqueda de `Processing Toolbox` escribimos `raster calculator`. Abrimos con doble clic `GDAL` → `Raster miscellaneous` → `Raster calculator`.
2. `Input layer A`: `aspect4_2m_window`. `Number of raster band for A`: `Band 1 (Gray)`.
3. `Input layer B`: `slope_2m_window`. `Number of raster band for B`: `Band 1 (Gray)`.
4. Los campos de las capas C, D, E y F los dejamos vacíos.
5. `Calculation in gdalnumeric syntax using +-/* or any numpy array functions (i.e. logical_and())`: borramos lo que hay escrito (`A*2`) y escribimos exactamente `A*(B>=5)+5*(B<5)`.
6. `Set output NoData value`: `0`.
7. `Output raster type`: `Byte`.
8. `Calculated`: `…` → `Save to File…` → `bustantigo/work/`, nombre `aspect_class_2m_window.tif` → `Save`.
9. `Run` y después `Close`.

![Ventana Raster Calculator: fórmula A*(B>=5)+5*(B<5); Set output NoData value, 0; Output ráster type, Byte; salida, aspect_class_2m_window en work/](../../images/ch02-04-raster-calculator.jpg)

Ha aparecido la capa `aspect_class_2m_window`: las clases de orientación. Bajo la zona quemada se ve lo que leímos en el sombreado: una cuerda de sur a norte y laderas orientadas al oeste y al este.

![QGIS: las clases de orientación en tonos de gris bajo el perímetro de la zona quemada de 2026. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; perímetro © European Union, EFFIS](../../images/ch02-04-aspect-classes.jpg)

**Comprobación.** Volvemos a nuestra celda, aquella con la que calculamos a mano la pendiente y la orientación: pendiente de 26,0°, orientación de 230,4°. En el campo `Coordinate` escribimos `688474,4801954`, Enter; en el campo `Scale`, `1:2000`, Enter. `Identify Features` → clic en el centro del mapa. `slope_class_2m_window` tiene `2` en `Band 1` (de 15° a 30°), y `aspect_class_2m_window`, `4` (oeste, de 225° a 315°). Así tiene que ser.

### Paso 4. Contamos las celdas bajo los trozos de la zona quemada

**Para qué.** Saber cuántas celdas de cada clase hay bajo cada trozo de la zona quemada.

**Data**

- Perímetros: `effis_294223_last_fire`, la zona quemada de 2026 dividida según el último incendio. Cinco trozos; en el campo `layer` está la clase: `last_2022_2023`, `last_2017` o `no_fire_since_2016`.
- Rásteres: `slope_class_2m_window` y `aspect_class_2m_window`.

`Zonal histogram` añade a cada perímetro campos, uno por cada código del ráster. En el campo está cuántas celdas con ese código han caído bajo el perímetro. Se cuentan las celdas cuyo centro está dentro del perímetro.

![Recuento de celdas bajo un perímetro: una celda entra en el recuento si su centro está dentro del perímetro; Zonal histogram añade un campo por código (slope_1, slope_2, slope_3); superficie = número de celdas × 4 m²](../../images/ch02-04-zonal-count.svg)

**Primer recuento: las clases de pendiente.**

1. En el campo de búsqueda de `Processing Toolbox` escribimos `zonal histogram`. En el grupo `Raster analysis` abrimos con doble clic `Zonal histogram`.
2. `Raster layer`: `slope_class_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Vector layer containing zones`: `effis_294223_last_fire`.
4. `Output column prefix`: borramos `HISTO_` y escribimos `slope_`. Los campos se llamarán `slope_1`, `slope_2`, `slope_3`.
5. `Output zones`: dejamos `[Create temporary layer]`: es un resultado intermedio.
6. `Run` y después `Close`.

Ha aparecido la capa temporal `Output zones`.

**Segundo recuento: las clases de orientación, sobre la misma capa.**

1. Volvemos a abrir `Raster analysis` → `Zonal histogram`.
2. `Raster layer`: `aspect_class_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Vector layer containing zones`: `Output zones`, la capa del primer recuento.
4. `Output column prefix`: `aspect_`.
5. `Output zones`: `…` → `Save to File…` → `bustantigo/work/`, nombre `effis_294223_last_fire_terrain.gpkg` → `Save`.
6. `Run` y después `Close`.

Ha aparecido la capa `effis_294223_last_fire_terrain`. La capa temporal `Output zones` ya no hace falta: botón derecho en ella → `Remove Layer…` → `OK`.

### Paso 5. Leemos la tabla y sumamos por clases

**Para qué.** Tener la respuesta a la pregunta de la lección.

1. Botón derecho en la capa `effis_294223_last_fire_terrain` → `Open Attribute Table`.
2. Miramos las columnas `layer`, `slope_1`, `slope_2`, `slope_3`, `aspect_1` … `aspect_5`.

A nosotros nos salen cinco filas (el orden de las filas puede ser otro en tu caso):

| `layer` | `slope_1` | `slope_2` | `slope_3` | `aspect_1` | `aspect_2` | `aspect_3` | `aspect_4` | `aspect_5` |
|---|---|---|---|---|---|---|---|---|
| last_2017 | 1732 | 34595 | 56348 | 12291 | 55282 | 25084 | 7 | 11 |
| last_2017 | 90262 | 394357 | 223059 | 168740 | 88444 | 91810 | 349676 | 9008 |
| last_2022_2023 | 0 | 3384 | 6488 | 0 | 0 | 166 | 9706 | 0 |
| last_2022_2023 | 1614 | 35048 | 33078 | 51094 | 150 | 0 | 18496 | 0 |
| no_fire_since_2016 | 38339 | 306938 | 525318 | 213150 | 221287 | 203253 | 229259 | 3646 |

Las clases de 2017 y de 2022–2023 tienen dos trozos cada una: sumamos sus filas. Por ejemplo, en 2017, en la clase de pendiente 1: 1732 + 90262 = 91994 celdas. La superficie son las celdas × 4 m²: 91994 × 4 = 367976 m², es decir, 36,80 ha.

Después dividimos cada número entre la suma de su fila —con la calculadora o en una tabla de Excel— y obtenemos las proporciones. Esto es lo que nos ha salido:

**Pendiente, proporción de celdas:**

| Clase de último incendio | Superficie, ha | menos de 15° | 15°–30° | más de 30° |
|---|---|---|---|---|
| 2022–2023 | 31,84 | 2,0 % | 48,3 % | 49,7 % |
| 2017 | 320,14 | 11,5 % | 53,6 % | 34,9 % |
| sin incendios de EFFIS desde 2016 | 348,24 | 4,4 % | 35,3 % | 60,3 % |
| toda la zona quemada | 700,22 | 7,5 % | 44,2 % | 48,2 % |

**Orientación, proporción de celdas:**

| Clase de último incendio | norte | este | sur | oeste | llano |
|---|---|---|---|---|---|
| 2022–2023 | 64,2 % | 0,2 % | 0,2 % | 35,4 % | 0,0 % |
| 2017 | 22,6 % | 18,0 % | 14,6 % | 43,7 % | 1,1 % |
| sin incendios de EFFIS desde 2016 | 24,5 % | 25,4 % | 23,3 % | 26,3 % | 0,4 % |
| toda la zona quemada | 25,4 % | 20,9 % | 18,3 % | 34,7 % | 0,7 % |

![El relieve bajo la zona quemada de 2026 según su último incendio anterior: proporciones de las clases de pendiente y de orientación para 2017, 2022–2023, «sin incendios de EFFIS desde 2016» y toda la zona quemada. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; perímetro © European Union, EFFIS](../../images/ch02-04-terrain-by-class.svg)

**Comprobación.** Sumamos todas las celdas de un mismo relieve, por ejemplo `slope_1` + `slope_2` + `slope_3` de las cinco filas. A nosotros nos salen 1750560 celdas × 4 m² = 7002240 m² = 700,22 ha. En la misma tabla, en el campo `area_utm_ha`, están las superficies de los trozos según sus perímetros; su suma es 700,23 ha. La diferencia de una centésima de hectárea son las celdas del borde del perímetro, que entran en el recuento enteras o no entran.

### Paso 6. Lo anotamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Terrain under the burn — <today's date>
- classes from the research plan; rule min <= value < max; no data = 0; Byte
- work/slope_class_2m_window.tif: 1 = below 15, 2 = 15-30, 3 = above 30 deg
- work/aspect_class_2m_window.tif: 1 N, 2 E, 3 S, 4 W, 5 flat (slope below 5 deg); GDAL calc A*(B>=5)+5*(B<5)
- check at 688474, 4801954: slope class 2, aspect class 4
- Zonal histogram on effis_294223_last_fire -> work/effis_294223_last_fire_terrain.gpkg
- whole burn: 1750560 cells = 700.22 ha (outlines 700.23 ha); slope 7.5 / 44.2 / 48.2 %; aspect N 25.4, E 20.9, S 18.3, W 34.7, flat 0.7 %
- no EFFIS fire since 2016: slope above 30 deg 60.3 %, aspects about equal; 2017: west 43.7 %; 2022-2023: north 64.2 %
```

Guardamos el proyecto: `Project` → `Save` (`Cmd+S`; Windows y Linux, `Ctrl+S`).

## Qué ha salido y qué significa

Hemos pasado la pendiente y la orientación a las clases del plan de la investigación y hemos contado cuánto hay de cada clase bajo la zona quemada y bajo cada clase de último incendio. La zona quemada de 2026 es una ladera empinada: casi la mitad de su superficie tiene más de 30°, y menos de una décima parte tiene menos de 15°. Terreno llano casi no hay: un 0,7 %. Lo más frecuente es que las laderas de la zona quemada miren al oeste.

Lo principal: los trozos con historias distintas están sobre terrenos distintos. La parte en la que EFFIS no ha visto incendios desde 2016 es la más empinada (el 60 % tiene más de 30°) y mira hacia todos los lados más o menos por igual. La parte que ardió en 2017 es más suave y mira más a menudo al oeste. El pequeño trozo de 2022–2023 mira sobre todo al norte. Si después la vegetación de estos trozos resulta distinta, parte de la diferencia puede venir del relieve y no del fuego. Por eso el plan de la investigación compara lo quemado con lo no quemado dentro de una misma clase de ladera.

El límite del resultado: los trozos están hechos con los perímetros de EFFIS; es un primer vistazo, no las clases de la investigación. Los números describen esos perímetros. La historia de incendios de la ladera la tomaremos más adelante de un conjunto ya hecho con imágenes Landsat, y entonces calcularemos el relieve con las clases de verdad.

## Tres preguntas

1. ¿Por qué no hemos calculado la orientación media de cada trozo de la zona quemada?

   :::{dropdown} Respuesta
   La orientación es un ángulo en un círculo. La media de 350° y 10° es 180°, el sur, aunque las dos direcciones son del norte. Por eso calculamos las proporciones de las clases.
   :::

2. ¿Por qué la clase «llano» se define con la pendiente y no con la orientación?

   :::{dropdown} Respuesta
   Un sitio suave tiene orientación, pero casi no influye en el sol, el agua y el fuego. El plan de la investigación separa estos sitios por una pendiente menor de 5°, miren hacia donde miren.
   :::

3. ¿Por qué es importante para la investigación la diferencia de relieve entre las clases de último incendio?

   :::{dropdown} Respuesta
   Si los trozos con historias distintas están sobre laderas distintas, la diferencia de vegetación la puede dar el relieve y no el fuego. Por eso comparamos dentro de una misma clase de ladera.
   :::

## Por qué podemos fiarnos

- **Las clases están escritas de antemano.** Los límites de las clases vienen del plan de la investigación, registrado antes de los cálculos. No los hemos ajustado a los números.
- **La celda está comprobada.** Nuestra celda, con una pendiente de 26,0° y una orientación de 230,4°, ha caído en la clase de pendiente 2 y en la clase de orientación 4: justo donde la ponen los límites del plan.
- **La superficie cuadra.** Las celdas bajo la zona quemada dan 700,22 ha, y los perímetros, 700,23 ha.
- **Las filas cuadran.** En cada fila, la suma de los campos `slope_` es igual a la suma de los campos `aspect_`: son las mismas celdas repartidas de dos maneras. Lo comprobamos en cualquier fila.
- **Qué no está comprobado.** Con estos datos no se puede saber hasta qué punto dividen bien los perímetros de EFFIS la zona quemada según el último incendio; eso lo mostrará la historia de incendios desde 1985.

## Dato curioso

Al mirar estas tablas, es fácil tener ganas de mover los límites de las clases. Casi la mitad de la zona quemada tiene más de 30°: ¿y si ponemos el límite en 35° para que las clases queden más igualadas? Precisamente por eso las clases están escritas en el plan antes de los cálculos y registradas: unos límites ajustados a los datos pueden crear una diferencia que no existe o esconder la que sí existe. Los científicos lo llaman grados de libertad del investigador: las decisiones tomadas después de ver los números permiten «encontrar» casi cualquier diferencia [5].

## Trucos de programador

- **Una sola regla de límites para todas las tablas.** `min <= value < max`: el límite inferior entra, y el superior, no.
- **Las magnitudes circulares, en dos filas.** El norte, de 315° a 45°, se escribe en dos filas con el mismo código.
- **«Sin datos», fuera de los códigos.** Si las clases van de 1 a 5, «sin datos» es 0.
- **`Byte` para las clases.** Los códigos enteros de 0 a 255 ocupan un byte en lugar de cuatro.
- **El prefijo de los campos.** En `Zonal histogram`, pon tu propio prefijo: `slope_`, `aspect_`. Si no, después del segundo recuento no se sabrá qué significa cada campo.
- **Las celdas son superficie.** Número de celdas × superficie de la celda = superficie de la clase.

## Términos nuevos

| Término | Qué es |
|---|---|
| Reclasificación | sustitución de los números de un ráster por códigos de clase según una tabla de límites |
| Clase, código de clase | un grupo de valores y su número: por ejemplo, pendiente de 15° a 30°, código 2 |
| `Reclassify by table` | herramienta de QGIS: clases de un ráster según una tabla `Minimum` — `Maximum` — `Value` |
| Regla de límites, `Range boundaries` | qué límite de la clase entra en la clase y cuál no |
| Calculadora ráster, `Raster calculator` | herramienta de GDAL: un ráster nuevo a partir de una fórmula con otros rásteres |
| `Byte` | tipo de número de un ráster: enteros de 0 a 255, un byte por celda |
| `Zonal histogram` | herramienta de QGIS: el número de celdas de cada valor del ráster bajo cada perímetro |
| Grados de libertad del investigador | elegir el método o los límites cuando ya se ven los resultados |

## Errores posibles

**Los campos se llaman `HISTO_1`, `HISTO_2`…** No se ha puesto el prefijo. Vuelve a calcular con el prefijo `slope_` o `aspect_`.

**En las clases de orientación del norte hay manchas de «sin datos».** En la última fila de la tabla el límite es 360, no 361: una orientación de exactamente 360° no ha caído en ninguna clase.

**La calculadora dice que hay un error en la fórmula.** La fórmula hay que escribirla exactamente, con las letras latinas `A` y `B` y los signos `>=` y `<`: `A*(B>=5)+5*(B<5)`.

**Las sumas por filas no dan 700 ha.** Se ha cogido otra capa de perímetros para el recuento. Hace falta `effis_294223_last_fire`, y para el primer y el segundo recuento, el mismo conjunto de trozos.

## Pruébalo con tus datos

Pasa la pendiente y la orientación de tu zona a clases y calcula `Zonal histogram` bajo tus perímetros. Compara la superficie por celdas con la superficie de los perímetros. Mira si el terreno es igual bajo las partes de la zona que vas a comparar.

## Tres ejercicios

1. ¿Cuántas hectáreas de la zona quemada tienen más de 30°?

   :::{dropdown} Respuesta
   `slope_3` de todas las filas: 56348 + 223059 + 6488 + 33078 + 525318 = 844291 celdas × 4 m² = 3377164 m² = 337,72 ha.
   :::

2. ¿Qué clase de último incendio tiene más laderas orientadas al norte, en proporción y en superficie?

   :::{dropdown} Respuesta
   En proporción, 2022–2023 (64,2 %). En superficie, «sin incendios de EFFIS desde 2016»: 213150 celdas = 85,26 ha, frente a 20,44 ha de 2022–2023 y 72,41 ha de 2017. La proporción y la superficie responden a preguntas distintas.
   :::

3. ¿En qué clase de orientación cae una celda con una pendiente de 4,9° y una orientación de 180°?

   :::{dropdown} Respuesta
   En la clase 5, «llano». La pendiente es menor de 5°, y el lado de la ladera ya no importa.
   :::

## Lo que ya sabemos hacer

- Pasar un ráster a clases con una tabla de límites.
- Tratar una magnitud circular: el norte en dos filas, sin promediar ángulos.
- Construir un ráster nuevo con una fórmula a partir de dos rásteres.
- Contar las celdas de cada clase bajo unos perímetros y pasarlas a superficies y proporciones.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `slope_class_2m_window.tif`: las clases de pendiente 1–3 | `bustantigo/work/` |
| `aspect4_2m_window.tif`: intermedio, los cuatro lados | `bustantigo/work/` |
| `aspect_class_2m_window.tif`: las clases de orientación 1–5 | `bustantigo/work/` |
| `effis_294223_last_fire_terrain.gpkg`: el relieve por clases de último incendio | `bustantigo/work/` |
| el proyecto | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo: QGIS Documentation. QGIS Training Manual, 7.3 Lesson: Terrain Analysis (7.3.10 Reclassifying the Raster). <https://docs.qgis.org/latest/en/docs/training_manual/rasters/terrain_analysis.html> — consultado el 9 de diciembre de 2026.

1. QGIS Documentation. Processing algorithms, QGIS: Raster analysis → Reclassify by table, Zonal histogram. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/rasteranalysis.html> — consultado el 9 de diciembre de 2026.
2. QGIS Documentation. Processing algorithms, GDAL: Raster miscellaneous → Raster calculator. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/gdal/rastermiscellaneous.html> — consultado el 9 de diciembre de 2026.
3. GDAL. gdal_calc: command line ráster calculator with numpy syntax. <https://gdal.org/en/stable/programs/gdal_calc.html> — consultado el 9 de diciembre de 2026.
4. Plan de la investigación, versión 3.0: clases de orientación y de pendiente. Repositorio del proyecto, `research/analysis-plan.md`. https://doi.org/10.17605/OSF.IO/7MDUA
5. Simmons, J. P., Nelson, L. D., Simonsohn, U. (2011). False-positive psychology: undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychological Science* 22(11): 1359–1366.
