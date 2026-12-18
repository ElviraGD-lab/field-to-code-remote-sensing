---
title: "2.3 Pendiente y orientación"
---

> **Ruta de la investigación.** Etapa 2 de 8: el relieve. El modelo del relieve está en una sola capa. Hoy obtenemos de las alturas la pendiente y la orientación. Con ellas compararemos sitios quemados y no quemados en laderas iguales.

## Dónde estamos

Tenemos la ventana de trabajo del relieve `work/dem_2m_window.tif`: 2500 × 3000 celdas de 2 m, toda la zona quemada y alrededor de un kilómetro de ladera a su alrededor. En cada celda está la altitud del terreno. Pero el plan de la investigación no pregunta por la altitud. Los sitios quemados y los no quemados los compararemos dentro de laderas iguales: igual de empinadas y orientadas hacia el mismo lado. El fuego, el agua, el sol y el matorral se comportan de otra manera en una ladera empinada orientada al sur que en una suave orientada al norte. La pregunta de la lección: ¿cómo se saca, a partir de las altitudes, la pendiente de la ladera y el lado hacia el que mira?

## Qué tendremos al final

- `work/slope_2m_window.tif`: la capa de pendiente: en cada celda, la inclinación de la ladera en grados. En el resto del libro la llamamos «la capa de pendiente».
- `work/aspect_2m_window.tif`: la capa de orientación: en cada celda, la dirección hacia la que mira la ladera, en grados desde el norte. En el resto del libro, «la capa de orientación».
- `work/hillshade_2m_window.tif`: el sombreado del relieve: una imagen de la ladera iluminada desde el noroeste. En el resto del libro, «el sombreado».
- Saber calcular a mano la pendiente y la orientación con nueve celdas, obtenerlas con una herramienta y comprobar lo uno con lo otro.

## Preparación

Abrimos el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el panel `Layers` tienen que estar visibles (marcadas) dos capas: `effis_294223` arriba y `dem_2m_window` debajo. Las cuatro hojas del MDT02 y el ráster virtual `mdt02_bustantigo` siguen ocultos, sin marcar.

## Investigación

**Para qué lo necesita el proyecto.** En el plan de la investigación, escrito antes de los cálculos, hay clases de ladera [5]. Orientación: norte (de 315° a 45°), este (45°–135°), sur (135°–225°), oeste (225°–315°) y una clase aparte, «llano», donde la pendiente es menor de 5°. Pendiente: menos de 15°, de 15° a 30°, más de 30°. Compararemos lo quemado con lo no quemado dentro de estas clases, porque el fuego no lo pone el azar: la gente quema ciertas laderas. Más adelante, con la pendiente y la orientación calcularemos también la iluminación de la ladera en el momento de cada imagen de satélite. Todo eso se apoya en las dos capas que haremos hoy.

**Qué se sabe.** Un topógrafo calcula la pendiente entre dos puntos: el desnivel dividido entre la distancia reducida. En una malla de altitudes, cada celda tiene ocho vecinas, y la pendiente se calcula con una ventana de 3 × 3. El método más extendido es la fórmula de Horn (Horn, 1981) [4]: toma la diferencia de altitudes entre las columnas este y oeste de la ventana y entre las filas norte y sur, y las celdas del medio pesan el doble que las de los extremos. La biblioteca GDAL calcula con Horn si no se le pide otra cosa [2]. La orientación, GDAL la escribe como un acimut: 0°, norte; 90°, este; 180°, sur; 270°, oeste [1]. Es la dirección pendiente abajo: hacia donde rodaría una pelota.

**Qué opciones hay.**

1. **La diferencia entre dos celdas vecinas.** Lo más sencillo: la altitud de la vecina del este menos la de la vecina del oeste. Pero así solo entran en el cálculo dos o cuatro altitudes, y una sola altitud imprecisa estropea enseguida la pendiente.
2. **La fórmula de Horn: ocho vecinas con pesos.** Cada diferencia se toma a la vez con tres filas o tres columnas, y el error casual de una altitud lo amortiguan las vecinas. La documentación de GDAL la considera mejor para un relieve irregular [1].
3. **La fórmula de Zevenbergen–Thorne.** También una ventana de 3 × 3, pero de otra manera; según la documentación de GDAL, encaja mejor con un relieve suave [1].

**Nuestra elección y por qué.** Tenemos una ladera de montaña escaneada con un paso de 2 m: tiene escalones, caminos y zonas pedregosas. Es un relieve irregular, así que cogemos la fórmula de Horn. Calculamos con las herramientas del grupo `GDAL` de QGIS (`Slope`, `Aspect`, `Hillshade`): sus reglas están escritas en la documentación, y la misma orden se puede repetir sin QGIS. Pero antes calcularemos una celda a mano, para que la herramienta no sea una caja negra y para tener con qué comprobarla.

**Qué nos puede engañar y cómo nos daremos cuenta.**

- **Las unidades.** La pendiente son metros en vertical por metros en horizontal. Si las altitudes están en metros y la malla en grados (como en el sistema `EPSG:4326`), la pendiente no tendrá sentido. Nosotros tenemos las altitudes y la malla en metros, así que la relación de unidades es 1. Comprobación: el cálculo a mano.
- **El borde de la ventana.** A las celdas del borde de la ventana les falta parte de las vecinas. GDAL deja en el borde un marco de una celda de ancho sin valor [1]. La zona quemada está a un kilómetro del borde, así que el marco no nos estorba. Comprobación: lo veremos en el mapa.
- **Un ángulo en un círculo.** 359° y 1° son casi la misma dirección, el norte. Pero en tonos de gris, 359 es blanco y 1 es negro. Por eso las laderas orientadas al norte saldrán moteadas en la capa de orientación. Y la media de 359° y 1° es 180°: el sur. Por eso la orientación se reparte en clases y no se promedia. Comprobación: miraremos las laderas orientadas al norte.
- **El llano.** Si el terreno es completamente llano, la ladera no tiene dirección. GDAL pone allí −9999: «sin valor» [1]. Nuestra clase «llano» se define de otra forma: con una pendiente menor de 5°.
- **El sombreado es una imagen, no una medición.** Su «sol» está donde le conviene al ojo, no donde estaba el sol de verdad el día de la imagen.

## Cómo se hace

### Paso 1. La pendiente y la orientación de una celda en papel

**Para qué.** Entender qué calcula la herramienta y tener números con los que comprobarla después.

**Data**

- La tabla de altitudes del centro de la zona quemada con la que empezamos a conocer el ráster: hoja 0026-4, paso de 2 m, altitudes redondeadas al centímetro.
- La celda que calculamos: fila 2, columna 2 de esa tabla. Su centro es x = 688474, y = 4801954, con una altitud de 844,32 m.
- Sus ocho vecinas: las filas 1–3 y las columnas 1–3 de la tabla:

| | oeste | | este |
|---|---|---|---|
| **norte** | 844,19 | 844,98 | 845,54 |
| | 843,44 | 844,32 | 845,01 |
| **sur** | 842,90 | 843,70 | 844,43 |

**1. Cuánto sube el terreno hacia el este.** Sumamos la columna este, contando dos veces la celda del medio, y restamos la columna oeste sumada del mismo modo:

```
east = 845.54 + 2 * 845.01 + 844.43 = 3379.99
west = 844.19 + 2 * 843.44 + 842.90 = 3373.97
east - west = 6.02 m
```

Para obtener la subida por metro, dividimos la diferencia entre 16. ¿Por qué entre 16? En cada suma hay «cuatro altitudes» (1 + 2 + 1), y entre las columnas este y oeste hay 4 m: dos pasos de 2 m. Por tanto, por cada metro hacia el este el terreno sube 6,02 / (4 · 4) = 0,376 m.

**2. Cuánto sube el terreno hacia el norte.** Lo mismo con las filas norte y sur:

```
north = 844.19 + 2 * 844.98 + 845.54 = 3379.69
south = 842.90 + 2 * 843.70 + 844.43 = 3374.73
north - south = 4.96 m
```

Por cada metro hacia el norte, el terreno sube 4,96 / 16 = 0,310 m.

![Nueve celdas alrededor de una: a la izquierda, la diferencia entre las columnas este y oeste; a la derecha, entre las filas norte y sur; las celdas del medio pesan el doble que las de los extremos, y la celda central no entra en el cálculo. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es](../../images/ch02-03-nine-cells.svg)

**3. La pendiente.** La subida más empinada no va exactamente hacia el este ni exactamente hacia el norte, sino entre los dos. Su inclinación la da el teorema de Pitágoras:

```
rise per metre = sqrt(0.37625^2 + 0.310^2) = 0.4875
slope = arctan(0.4875) = 26.0 degrees
```

Es la pendiente que conoce cualquier topógrafo: 0,4875 es el desnivel por metro de distancia reducida, y 26,0°, el ángulo de inclinación.

**4. La orientación.** La subida va hacia el este y hacia el norte, es decir, hacia el noreste. Su acimut es arctan(0,376 / 0,310) = 50,5° desde el norte, en el sentido de las agujas del reloj. La ladera mira hacia el lado contrario, hacia donde baja: 50,5° + 180° = 230,5°, suroeste.

![A la izquierda, la pendiente: un desnivel de 0,4875 m por 1 m de distancia reducida, ángulo de 26,0°; a la derecha, la orientación en planta: la subida hacia el acimut 50,5°, la bajada y la orientación, 230,5°, suroeste; el acimut se cuenta desde el norte en el sentido de las agujas del reloj. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es](../../images/ch02-03-slope-aspect.svg)

**Comprobación.** Recordemos lo que notamos la primera vez que miramos esta tabla: la altitud sube hacia el este y hacia el norte, y la ladera mira al suroeste. El cálculo dice lo mismo, solo que con un número.

### Paso 2. La capa de pendiente

**Para qué.** Calcular lo mismo para los 7,5 millones de celdas de la ventana. Las herramientas `Slope`, `Aspect` y `Hillshade` están descritas en la documentación de QGIS [3].

**Data**

- Ráster: `dem_2m_window` (`work/dem_2m_window.tif`).

1. Menú `Processing` → `Toolbox`. Con teclas: macOS, `Cmd+Alt+T`; Windows y Linux, `Ctrl+Alt+T`.
2. En el campo de búsqueda de la parte superior del panel `Processing Toolbox` escribimos `slope`. Aparecen dos herramientas `Slope`: en el grupo `GDAL` → `Raster analysis` y en el grupo `Raster terrain analysis`. Necesitamos la primera. Abrimos con doble clic `GDAL` → `Raster analysis` → `Slope`. Se abre la ventana `Raster Analysis - Slope`.
3. `Input layer`: elegimos `dem_2m_window`.
4. `Band number`: dejamos `Band 1 (Gray)`.
5. `Ratio of vertical units to horizontal`: dejamos `1.0`. Las altitudes están en metros, y la malla, en metros.
6. `Express slope as percent instead of degrees`: sin marcar. Necesitamos grados.
7. `Compute edges`: sin marcar. En el borde de la ventana es mejor un «sin valor» honesto que una pendiente adivinada.
8. `Use ZevenbergenThorne formula instead of the Horn's one`: sin marcar. Calculamos con Horn.
9. `Slope`: pulsamos `…` a la derecha del campo → `Save to File…` → carpeta `bustantigo/work/`, nombre `slope_2m_window.tif` → `Save`.
10. La casilla `Open output file after running algorithm` está marcada. La dejamos.
11. `Run` y después `Close`.

En macOS, QGIS puede guardar el fichero con el nombre `slope_2m_window.tiff.tif`. Es una particularidad del guardado de QGIS en macOS. El fichero está bien, y la capa del panel `Layers` se llama `slope_2m_window`, como la nuestra. En el libro escribimos los nombres de los ficheros con un solo `.tif`.

![Ventana Raster Analysis - Slope: Input layer, dem_2m_window [EPSG:3041]; Ratio of vertical units to horizontal, 1.0; sin marcar percent, edges ni ZevenbergenThorne; Slope, un fichero en work/ (en macOS, con el nombre slope_2m_window.tiff.tif)](../../images/ch02-03-slope-dialog.jpg)

Si bajamos por los parámetros, en el apartado `GDAL/OGR console call` se ve la orden `gdaldem slope …`. El programa de GDAL que calcula el relieve se llama `gdaldem`.

En el panel `Layers` ha aparecido la capa `slope_2m_window`. Es gris: cuanto más clara, más empinada. Lo oscuro son los sitios llanos, las cumbres y el fondo de los valles; lo claro, las laderas empinadas de los valles.

**Comprobación.** Nos acercamos a cualquier borde de la ventana: a lo largo del borde hay un marco de una celda de ancho sin valor. Son precisamente las celdas a las que les faltaron vecinas.

### Paso 3. La capa de orientación

**Para qué.** Tener la dirección de la ladera en cada celda.

**Data**

- Ráster: `dem_2m_window`.

1. En el campo de búsqueda de `Processing Toolbox` escribimos `aspect`. Abrimos con doble clic `GDAL` → `Raster analysis` → `Aspect`. Se abre la ventana `Raster Analysis - Aspect`.
2. `Input layer`: `dem_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Return trigonometric angle instead of azimuth`: sin marcar. Necesitamos el acimut: 0°, norte, en el sentido de las agujas del reloj.
4. `Return 0 for flat instead of -9999`: sin marcar. El cero es el norte, y un sitio llano no se puede confundir con una ladera orientada al norte.
5. `Compute edges`: sin marcar. `Use ZevenbergenThorne formula instead of the Horn's one`: sin marcar.
6. `Aspect`: `…` → `Save to File…` → `bustantigo/work/`, nombre `aspect_2m_window.tif` → `Save`.
7. `Open output file after running algorithm`: marcada. `Run` y después `Close`.

Ha aparecido la capa `aspect_2m_window`. Miramos las laderas orientadas al norte: están moteadas, en blanco y negro. No es un error: 359° se dibuja en blanco, y 1°, en negro, aunque las dos direcciones son el norte.

### Paso 4. Comprobamos las herramientas con nuestro cálculo

**Para qué.** Asegurarnos de que las herramientas calculan lo mismo que nosotros en papel.

**Data**

- Punto: el centro de nuestra celda, x = 688474, y = 4801954.

1. En la parte inferior de la ventana de QGIS, en el campo `Coordinate`, borramos lo que hay escrito, escribimos `688474,4801954` y pulsamos Enter. Al lado, en el campo `Scale`, escribimos `1:2000` y otra vez Enter. La escala hace falta para que QGIS lea los números de la propia malla y no de su copia reducida.
2. Activamos la herramienta `Identify Features`. En la parte inferior del panel `Identify Results`, en la lista `Mode`, tiene que poner `Top Down`.
3. Hacemos clic justo en el centro del mapa.

**Comprobación.** En el panel `Identify Results` desplegamos los bloques de las capas y leemos la línea `Band 1`:

| Capa | `Band 1` | En papel |
|---|---|---|
| `dem_2m_window` | 844.318… | 844,32 m |
| `slope_2m_window` | 25.998… | 26,0° |
| `aspect_2m_window` | 230.438… | 230,5° |

En la pendiente, la herramienta y el papel coinciden hasta las centésimas de grado; en la orientación, hasta las décimas. La pequeña diferencia en la orientación viene de que calculamos con altitudes redondeadas al centímetro.

### Paso 5. El sombreado del relieve

**Para qué.** Ver la ladera con los ojos: dónde están las cumbres, dónde los valles, en qué laderas está la zona quemada.

**Data**

- Ráster: `dem_2m_window`.

1. En el campo de búsqueda de `Processing Toolbox` escribimos `hillshade`. Abrimos con doble clic `GDAL` → `Raster analysis` → `Hillshade`. Se abre la ventana `Raster Analysis - Hillshade`.
2. `Input layer`: `dem_2m_window`. `Band number`: `Band 1 (Gray)`.
3. `Z factor (vertical exaggeration)`: `1.0`; no exageramos el relieve.
4. `Scale (ratio of vertical units to horizontal)`: `1.0`.
5. `Azimuth of the light`: `315.0`, la luz desde el noroeste. `Altitude of the light`: `45.0`, el sol a 45° sobre el horizonte.
6. `Compute edges`, `Use ZevenbergenThorne formula instead of the Horn's one`, `Combined shading`, `Multidirectional shading`: sin marcar.
7. `Hillshade`: `…` → `Save to File…` → `bustantigo/work/`, nombre `hillshade_2m_window.tif` → `Save`.
8. `Open output file after running algorithm`: marcada. `Run` y después `Close`.

¿Qué calcula el sombreado? Hasta qué punto la luz cae de frente sobre la ladera. Es el coseno del ángulo entre el rayo y la perpendicular a la ladera: la iluminación de la ladera, cos(i). Un rayo que cae de frente sobre la ladera da 1; una ladera que da la espalda a la luz, 0 o menos. GDAL lo pasa a números enteros de 1 a 255: 1 + 254 · cos(i), y todo lo que está en su propia sombra recibe 1 [2]. El cero se reserva para «sin valor».

![Una cumbre en corte: la luz desde el noroeste a 45° de altura; la ladera oeste, clara; la este, oscura; sombreado = 1 + 254 · cos(i)](../../images/ch02-03-hillshade.svg)

**Comprobación con un número.** Calculamos a mano el sombreado de nuestra celda. Pendiente de 26,0°, orientación de 230,4°, luz desde el acimut 315° a 45° de altura:

```
cos(i) = sin(45) * cos(26.0) + cos(45) * sin(26.0) * cos(315 - 230.4)
       = 0.7071 * 0.8988 + 0.7071 * 0.4384 * 0.0941
       = 0.6355 + 0.0292 = 0.6647
hillshade = 1 + 254 * 0.6647 = 169.8, rounded to 170
```

Hacemos clic con `Identify Features` en el mismo punto, a escala `1:2000`: la capa `hillshade_2m_window` tiene `170` en `Band 1`.

**Leemos el sombreado.** Desmarcamos las capas `slope_2m_window`, `aspect_2m_window` y `dem_2m_window`: solo se ven el sombreado y el perímetro de la zona quemada. Arrastramos `effis_294223` al principio del panel `Layers`, si no está ahí. Hacemos clic con el botón derecho en `effis_294223` → `Zoom to Layer(s)`.

Ahora la ladera se lee como una maqueta. La zona quemada está sobre una cuerda que va de sur a norte y baja hacia el norte. Por el oeste y por el este la rodean dos valles que van hacia el norte. La ladera oeste de la cuerda es clara: mira hacia la luz. La este es oscura: le da la espalda a la luz. El fuego pasó por las dos laderas de la cuerda, no por un solo lado. Esa es precisamente la razón por la que comparamos lo quemado con lo no quemado dentro de las clases de orientación: en esta ladera hay, unos junto a otros, sitios iluminados de formas muy distintas.

![QGIS: el sombreado del relieve bajo el perímetro de la zona quemada de 2026: una cuerda de sur a norte, con valles al oeste y al este. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; perímetro © European Union, EFFIS](../../images/ch02-03-hillshade-burn.jpg)

### Paso 6. Lo anotamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Slope and aspect — <today's date>
- by hand, 9 cells around 688474, 4801954 (Horn): east-west 6.02 m, north-south 4.96 m -> 0.376 and 0.310 m per m
- slope 26.0 deg, aspect 230.5 deg (south-west)
- GDAL Slope (Horn, degrees): work/slope_2m_window.tif; at 688474, 4801954: 26.00
- GDAL Aspect (azimuth from north, flat = -9999): work/aspect_2m_window.tif; at 688474, 4801954: 230.44
- GDAL Hillshade (light 315 deg, 45 deg high): work/hillshade_2m_window.tif; at 688474, 4801954: 170 = 1 + 254 * 0.665
- all three layers: 1-cell border without data at the edge of the window
```

Guardamos el proyecto: `Project` → `Save` (`Cmd+S`; Windows y Linux, `Ctrl+S`).

## Qué ha salido y qué significa

A partir de las altitudes hemos obtenido dos magnitudes nuevas de la ladera. La pendiente: cuánto inclina la ladera. La orientación: hacia dónde mira, es decir, hacia dónde baja. Las dos se calculan con una ventana de 3 × 3: la diferencia de altitudes hacia el este y hacia el norte con pesos 1–2–1. Hemos calculado una celda a mano, y la herramienta ha dado el mismo número. El sombreado ha mostrado la ladera entera: la zona quemada está sobre una cuerda alargada de sur a norte y baja por sus dos laderas, la oeste y la este.

Para la investigación, son las capas listas para las clases del plan. Repartir la zona quemada en esas clases es el siguiente paso.

El límite del resultado: la pendiente se refiere a una celda de 2 × 2 m. Un muro de piedra o el borde de un camino dan en su celda una pendiente muy fuerte, aunque la ladera en conjunto sea suave. La pendiente siempre depende del paso de la malla con la que se ha calculado.

## Tres preguntas

1. ¿Por qué la pendiente se calcula con ocho vecinas y no con la diferencia entre dos celdas vecinas?

   :::{dropdown} Respuesta
   En la diferencia de dos celdas solo entran dos altitudes, y el error de una de ellas pasa entero a la pendiente. Con Horn, cada diferencia se toma con tres filas o tres columnas, y el error de una altitud lo amortiguan las demás.
   :::

2. ¿Por qué la orientación no se puede promediar como la altitud?

   :::{dropdown} Respuesta
   Es un ángulo en un círculo. 359° y 1° son casi la misma dirección, y su media, 180°, es la opuesta. Por eso la orientación se reparte en clases.
   :::

3. ¿Por qué el sombreado no se usa como dato para el análisis?

   :::{dropdown} Respuesta
   Su sol es convencional: al noroeste, a 45° sobre el horizonte. El sol de verdad el día de la imagen está en otro sitio. El sombreado es para el ojo; la iluminación de las imágenes se calcula con el sol de verdad.
   :::

## Por qué podemos fiarnos

- **Dos caminos independientes han dado el mismo número.** El papel, con la fórmula de la documentación, y la herramienta coinciden: pendiente de 26,0° frente a 25,998°, orientación de 230,5° frente a 230,44°.
- **El sombreado está comprobado con la fórmula.** El cálculo a mano de la iluminación ha dado 170, igual que la capa.
- **La dirección coincide con la vista.** Ya antes de los cálculos, en la tabla de altitudes se veía que la ladera mira al suroeste. El cálculo ha dado suroeste.
- **Qué no está comprobado.** Con estos datos no se puede saber con qué precisión reproduce el modelo del relieve el terreno bajo el matorral denso; es un límite del modelo, y hablamos de él al elegirlo.

## Dato curioso

En la fórmula de Horn no está la altitud de la propia celda. La pendiente de una celda se calcula solo con sus ocho vecinas, y su propia altitud no entra en el cálculo [2]. Si en una celda el modelo se ha equivocado medio metro, su propia pendiente no cambia por eso: cambian las pendientes de sus vecinas. Y la fórmula del sombreado es la misma con la que el plan de la investigación calcula la iluminación de la ladera en el momento de cada imagen de satélite. La única diferencia es el sol: el del sombreado es convencional, al noroeste, y para cada imagen cogeremos el de verdad: su acimut y su altura el día y la hora de la toma.

## Trucos de programador

- **Pesos 1–2–1.** La fórmula de Horn son dos diferencias ponderadas. Recuerda el dibujo de la ventana de 3 × 3, y la fórmula vendrá sola.
- **La relación de unidades es 1 solo si todo está en metros.** Antes de calcular la pendiente, mira en la ficha del ráster en qué está la malla y en qué las altitudes.
- **Los ángulos no se promedian.** La media de 350° y 10° es 180°. La orientación se reparte en clases o se calcula con seno y coseno.
- **`-9999` en la orientación no es un número.** Es «sin dirección». No hay que tomarlo por una ladera.
- **Comprobación a escala `1:2000`.** `Identify Features` lee la malla con la resolución con la que se muestra el mapa en pantalla.

## Términos nuevos

| Término | Qué es |
|---|---|
| Pendiente, slope | la inclinación de la ladera: el ángulo entre la ladera y la horizontal, en grados |
| Orientación, aspect | hacia dónde mira la ladera: el acimut de la dirección pendiente abajo, desde el norte en el sentido de las agujas del reloj |
| Acimut | el ángulo desde la dirección norte en el sentido de las agujas del reloj: 0°, norte; 90°, este; 180°, sur; 270°, oeste |
| Fórmula de Horn | la pendiente con las ocho vecinas de la celda y pesos 1–2–1 (Horn, 1981) |
| Zevenbergen–Thorne | otra fórmula con una ventana de 3 × 3, para relieves suaves |
| Sombreado, hillshade | una imagen del relieve iluminado por un sol convencional |
| Iluminación de la ladera, cos(i) | la proporción de luz directa que recibe una superficie inclinada; 1: el rayo es perpendicular a la ladera |
| `gdaldem` | el programa de la biblioteca GDAL que calcula la pendiente, la orientación y el sombreado |

## Errores posibles

**En la ventana de la herramienta están los campos `Elevation layer` y `Z factor`, no `Input layer`.** Está abierta la herramienta del grupo `Raster terrain analysis`. Ciérrala y abre `GDAL` → `Raster analysis` → `Slope`.

**La pendiente en nuestro punto es 48.77, no 26.** Estaba marcada la casilla `Express slope as percent instead of degrees`: es la pendiente en porcentaje (0,4875 · 100). Vuelve a calcularla sin ella.

**La pendiente sale casi en todas partes cerca de 90° o cerca de 0°.** Se ha cambiado `Ratio of vertical units to horizontal`. Vuelve a poner `1.0`.

**Los números de `Identify Results` no son como los de la tabla.** El mapa está a escala pequeña, o el clic ha caído en otra celda. Pon `1:2000` en el campo `Scale`, vuelve a escribir el punto en el campo `Coordinate` y haz clic en el centro del mapa.

**Las laderas orientadas al norte salen en blanco y negro, moteadas, en la capa de orientación.** No es un error: 359° y 1° son los dos el norte, pero se dibujan en blanco y en negro.

**Después de reiniciar QGIS no está la capa nueva.** El resultado se guardó en un fichero temporal. Vuelve a calcularla y elige `Save to File…`.

## Pruébalo con tus datos

Elige una celda de tu ladera, anota las altitudes de sus ocho vecinas y calcula la pendiente y la orientación con la fórmula de Horn. Compáralas con la herramienta a escala `1:2000`. Mira el sombreado y busca en qué laderas está tu zona.

## Tres ejercicios

1. Calcula a mano la pendiente y la orientación de la celda vecina: fila 3, columna 3 de la tabla (centro x = 688476, y = 4801952). Sus vecinas:

   | | | |
   |---|---|---|
   | 844,32 | 845,01 | 845,61 |
   | 843,70 | 844,43 | 845,17 |
   | 843,20 | 843,84 | 844,63 |

   :::{dropdown} Respuesta
   Este − oeste = (845,61 + 2 · 845,17 + 844,63) − (844,32 + 2 · 843,70 + 843,20) = 5,66 m → 0,354 m por metro. Norte − sur = (844,32 + 2 · 845,01 + 845,61) − (843,20 + 2 · 843,84 + 844,63) = 4,44 m → 0,278 m por metro. Pendiente: arctan(√(0,354² + 0,278²)) = arctan(0,450) = 24,2°. Subida hacia el acimut arctan(0,354 / 0,278) = 51,9°, orientación de 231,9°. La herramienta da en este punto 24,23° y 231,93°.
   :::

2. ¿Cuál sería la pendiente de nuestra primera celda en porcentaje?

   :::{dropdown} Respuesta
   0,4875 · 100 ≈ 48,75 %. La herramienta, con la casilla de porcentaje, da 48,77.
   :::

3. ¿En qué clase de orientación del plan de la investigación cae nuestra celda, con una orientación de 230,4°?

   :::{dropdown} Respuesta
   En la clase «oeste», de 225° a 315°. Con palabras la llamamos orientada al suroeste, pero las clases del plan son cuatro sectores de 90°, y 230,4° está en el sector oeste, junto a su mismo límite.
   :::

## Lo que ya sabemos hacer

- Calcular a mano la pendiente y la orientación de una celda con la fórmula de Horn.
- Obtener las capas de pendiente, orientación y sombreado con las herramientas de GDAL en QGIS.
- Comprobar una herramienta con un cálculo a mano.
- Leer un sombreado: ver las cumbres, los valles y las laderas sobre las que está una zona.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `slope_2m_window.tif`: la capa de pendiente, en grados | `bustantigo/work/` |
| `aspect_2m_window.tif`: la capa de orientación, en grados desde el norte; −9999, llano | `bustantigo/work/` |
| `hillshade_2m_window.tif`: el sombreado, con luz desde el noroeste | `bustantigo/work/` |
| el proyecto con las capas del relieve | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo: QGIS Documentation. QGIS Training Manual, 7.3 Lesson: Terrain Analysis. <https://docs.qgis.org/latest/en/docs/training_manual/rasters/terrain_analysis.html> — consultado el 9 de diciembre de 2026.

1. GDAL. gdaldem: Tools to analyze and visualize DEMs (slope, aspect, hillshade; fórmulas de Horn y Zevenbergen–Thorne; marco sin valor en el borde; −9999 para los sitios llanos). <https://gdal.org/en/stable/programs/gdaldem.html> — consultado el 9 de diciembre de 2026.
2. GDAL. Código fuente `apps/gdaldem_lib.cpp`: fórmula de Horn por defecto, sombreado 1 + 254 · cos(i). <https://github.com/OSGeo/gdal/blob/master/apps/gdaldem_lib.cpp> — consultado el 9 de diciembre de 2026.
3. QGIS Documentation. Processing algorithms, GDAL: Raster analysis → Aspect, Hillshade, Slope. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/gdal/rasteranalysis.html> — consultado el 9 de diciembre de 2026.
4. Horn, B. K. P. (1981). Hill shading and the reflectance map. *Proceedings of the IEEE* 69(1): 14–47. https://doi.org/10.1109/PROC.1981.11918
5. Plan de la investigación, versión 2.1: clases de orientación y de pendiente; iluminación de la ladera cos(i). Repositorio del proyecto, `research/analysis-plan.md`. https://doi.org/10.17605/OSF.IO/7MDUA
