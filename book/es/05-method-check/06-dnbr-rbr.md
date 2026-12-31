---
title: "5.6 La diferencia entre antes y después: dNBR y RBR"
---

> **Ruta de la investigación.** Etapa 5 de 8: comprobación del método. La clave de corrección está lista: los 225 cuadros tienen sus etiquetas finales, apuntadas antes de cualquier índice. El NBR de antes y de después del incendio está calculado en cada píxel. Hoy convertimos las dos imágenes en un solo mapa de cambio y medimos lo principal: cuánto «se mueve» la ladera por sí sola, sin fuego. Sin ese número no se puede decir con honestidad dónde está el fuego y dónde, simplemente, la primavera.

## Dónde estamos

En el producto del par hay dos bandas: `NBR_pre` (3 de abril de 2026) y `NBR_post` (10 de abril). En el píxel quemado, NBR cayó de +0,33 a −0,44. En la ladera no quemada casi no cambió: +0,39 → +0,43.

La máscara de nubes la hemos comprobado: en nuestra ventana no hay nubes, ni sus sombras, ni agua en ninguna de las dos fechas. Por eso NBR está calculado en los 75 000 píxeles.

Pero dos imágenes todavía no son un mapa de la zona quemada. El mapa tiene que responder a una sola pregunta: **¿ha cambiado este píxel entre el 3 y el 10 de abril, y ha cambiado más de lo que cambia el terreno por sí solo?**

## Para qué sirve a la investigación

Nuestra investigación pregunta qué hacen los incendios recurrentes con la ladera: si vuelve el matorral, si se queda el pasto, si crece el suelo desnudo. Para responder hay que saber de cada sitio **cuántas veces y cuándo ardió**. La historia de incendios desde 1985 nos la dará un conjunto ya hecho, construido por científicos con imágenes Landsat, pero no podemos fiarnos de él a ciegas: primero aprenderemos nosotros mismos a encontrar la zona quemada en las imágenes y sabremos cuánto nos podemos equivocar al hacerlo. Entonces podremos comprobar también un mapa ajeno.

La dificultad principal es una: el terreno cambia también sin fuego. En primavera reverdece, en verano se seca, alguien siega un prado, por la ladera pasa una sombra. Si no sabemos cuánto cambia NBR por sí solo, el mapa empezará a meter en «zona quemada» cambios corrientes o a pasar por alto zonas quemadas débiles. Por eso hoy medimos el número principal de toda la comprobación: **el tamaño del ruido**, cuánto cambia NBR en terreno que seguro que no ardió. Con él compararemos después cualquier cambio en la ladera, tanto en las imágenes como en las mediciones láser de la vegetación: un cambio menor que el ruido todavía no es un cambio.

## Qué tendremos al final

- Dos mapas de cambio en formato GeoTIFF: `work/dnbr.tif` y `work/rbr.tif`.
- La capa `work/calib_areas.gpkg`, con dos zonas de calibración: el terreno no quemado y el núcleo de la zona quemada, las dos sin los 225 cuadros de la muestra.
- Una tabla: la media y la dispersión de dNBR y RBR en el terreno no quemado y en el núcleo de la zona quemada.
- Una anotación en el diario del proyecto.

Lo que aprendemos a hacer: calcular en QGIS un mapa nuevo con una fórmula a partir de dos rásteres, y medir los valores de un ráster dentro de unos polígonos.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el proyecto están las capas `strat_inside`, `strat_outside` y `ref_units`.
- El producto del par, guardado con las bandas NBR: en la carpeta `bustantigo/work/work/s2_pair_20m_window.data/` están los ficheros `NBR_pre.img`, `NBR_pre.hdr`, `NBR_post.img` y `NBR_post.hdr`.
- En esta lección no hace falta SNAP. Si está abierto, se puede cerrar.
- Una calculadora.
- Tiempo: alrededor de una hora.

## Investigación

### La primera idea: restar sin más

El fuego hace caer NBR. Es decir, la zona quemada está donde NBR después del incendio es mucho menor que antes. Restamos al «antes» el «después»:

```
dNBR = NBR_pre - NBR_post
```

La d viene de *difference*, diferencia. El orden de la resta está elegido para que la zona quemada salga positiva: en nuestro píxel quemado, 0,3301 − (−0,4350) = **+0,7651**. En la ladera no quemada: 0,3893 − 0,4255 = **−0,0362**, casi cero.

Este es el método de Key y Benson del que hablamos al calcular NBR: la diferencia de NBR antes y después del incendio muestra dónde ardió y con qué fuerza [1].

### Qué tiene de malo la diferencia simple

Imaginemos dos matas. La primera, densa y verde, con NBR 0,6 antes del incendio. La segunda, rala, con el suelo a la vista entre las ramas, con NBR 0,1 antes del incendio. Las dos ardieron por completo, y después del incendio la primera tiene NBR −0,2 y la segunda, −0,3.

- La densa: dNBR = 0,6 − (−0,2) = 0,8.
- La rala: dNBR = 0,1 − (−0,3) = 0,4.

Las dos ardieron igual: todo lo que había. Y el dNBR de la rala es la mitad. La razón es sencilla: la mata rala tiene menos verde, y no tiene de dónde «caer». La diferencia simple mide **cuánto** se ha perdido, no **qué proporción** de lo que había.

Para nuestra investigación esto importa. Un incendio repetido llega donde el matorral todavía no ha tenido tiempo de rebrotar después del anterior: la vegetación allí es rala, y el NBR antes del incendio, bajo. La diferencia simple puede quedarse corta con esas zonas quemadas, o incluso pasarlas por alto. Y los incendios repetidos son lo principal que estudiamos.

### La diferencia relativa: RBR

En 2014, Parks, Dillon y Miller propusieron dividir la diferencia entre lo que había antes del incendio [2]:

```
RBR = dNBR / (NBR_pre + 1.001)
```

RBR es *relativized burn ratio*, índice relativo de quema. Lo comprobamos con las mismas dos matas:

- La densa: 0,8 / (0,6 + 1,001) = 0,8 / 1,601 = 0,50.
- La rala: 0,4 / (0,1 + 1,001) = 0,4 / 1,101 = 0,36.

En dNBR, la mata rala se quedaba en la mitad (0,8 frente a 0,4). En RBR, la diferencia es ya menor que una vez y media (0,50 frente a 0,36). La vegetación rala que ha ardido entera ha dejado de «perderse».

**¿Para qué se suma 1,001?** NBR va de −1 a +1. Si dividiéramos solo entre el NBR de antes del incendio, con NBR cerca de cero estaríamos dividiendo casi entre cero, y los números se dispararían al infinito. Sumar 1,001 hace que el denominador sea siempre mayor que cero: incluso con el NBR más pequeño posible, −1, vale 0,001. Los autores escriben que las sumas mayores coincidían peor con las observaciones de campo, y que no probaron sumas menores para que la fórmula no fallara con ningún dato [2, apartado 2.2]. En nuestro caso, el NBR más pequeño antes del incendio es −0,3381; lo vimos en la ventana `Statistics`. Es decir, nuestro denominador no baja de 0,66.

¿Funciona en la práctica? Los autores compararon dNBR, RBR y otro índice relativo en 18 incendios con descripciones de campo. RBR coincidió de media con el campo mejor que los demás, pero no en todos los incendios: en 13 de 18 [2, apartados 3.1 y 3.3].

### Nuestra elección: los dos mapas, y deciden las etiquetas

Así está escrito en el plan de la investigación [3]: construimos **los dos** mapas, dNBR y RBR, y después cotejamos cada uno con las 225 etiquetas. Nos quedamos con el que tenga más exactitud en la clase «quemado». Si la diferencia es menor que un error estándar, nos quedamos con RBR, porque está pensado precisamente para sitios con vegetación rala antes del incendio, que es donde se dan los incendios repetidos. No elegimos el índice «a ojo»: lo elegirán la comprobación y una regla escrita de antemano.

### El ruido: cuánto cambia el terreno sin fuego

Incluso en una ladera donde no hubo fuego, dNBR no será exactamente cero. Ya lo vimos en los números cuando comprobamos el mapa de clases: los píxeles de vegetación del 10 de abril son de media más claros en el infrarrojo cercano que el 3 de abril (`B8A` 0,2637 → 0,2902), y el NBR del píxel no quemado subió de 0,39 a 0,43. Las hojas vivas se han puesto en una semana algo más verdes. Es la primavera, no el fuego. Hay otras causas: la luz entraba un poco distinta, el aire era un poco distinto, en algún sitio han segado un prado.

Todo eso junto lo llamamos **ruido**: un cambio que no tiene que ver con el incendio. Para saber dónde acaba el ruido y empieza la zona quemada, hay que medir el ruido con un número. Para eso hace falta terreno del que estemos seguros de que no ardió, y muchos píxeles en él.

Key y Benson dan un ejemplo: el terreno no quemado suele dar un dNBR de más o menos −0,100 a +0,099 [1, tabla LA-2, p. LA-39]. Pero advierten enseguida: los límites son flexibles y dependen del par de imágenes; hay desplazamientos de hasta 0,1. Por eso no tomamos números ajenos, sino que medimos los nuestros, en nuestro par.

### Dónde medir: las zonas de calibración

Ya tenemos capas adecuadas. Cuando preparamos la muestra para la comprobación, dividimos el área de comprobación en tres estratos:

- `strat_outside`, «fuera»: todo lo que está a más de 60 m del perímetro de la zona quemada de EFFIS. Según el perímetro de EFFIS, este terreno no ardió.
- `strat_inside`, «dentro»: todo lo que está a más de 60 m hacia dentro del perímetro. Es el núcleo de la zona quemada.
- `strat_edge`, un borde de 120 m de ancho donde el límite es impreciso. Ese no lo usamos.

Pero en esas capas están también los 225 cuadros de nuestra muestra. Esos no se pueden usar. ¿Por qué?

Imaginemos un examen. Los 225 cuadros etiquetados son las respuestas con las que comprobaremos el mapa. Si ajustáramos el límite de «quemado» con esos mismos cuadros, el mapa pasaría bien la comprobación solo porque está hecho a su medida. La comprobación se comprobaría a sí misma. Por eso el plan de la investigación exige: el ruido y el umbral, solo con las zonas de calibración, es decir, con «fuera» y «dentro» **sin** los 225 cuadros; y las etiquetas de los cuadros no se abren [3].

Cada cuadro es exactamente un píxel de 20 × 20 m. Para recortarlos de las capas nos ayudará una herramienta conocida, `Difference`. De la capa `ref_units` solo necesitamos la forma de los cuadros. Su tabla con las etiquetas no la abrimos en esta lección.

### Cómo medir: la media y la dispersión

Para cada zona calcularemos cinco números:

- **número de píxeles** (`Count`): cuántos valores han entrado en el cálculo;
- **media** (`Mean`): dónde están de media los valores;
- **desviación típica** (`St dev`): cuánto se dispersan los valores alrededor de la media. Pequeña: todos los píxeles están cerca de la media; grande: se separan mucho. Para el ruido, ese es precisamente su «tamaño»;
- **mínimo** y **máximo** (`Minimum`, `Maximum`): los valores más extremos.

Para zonas que son polígonos, lo más sencillo es hacerlo en QGIS: la herramienta `Zonal statistics` calcula los valores de un ráster dentro de cada polígono.

### Por qué en esta lección QGIS y no SNAP

NBR lo calculamos en SNAP, y SNAP lo guardó en la carpeta `.data` como ficheros ráster corrientes: `NBR_pre.img`, con sus metadatos de texto `NBR_pre.hdr`, donde están el tamaño, la malla y el sistema de coordenadas. QGIS abre esos ficheros directamente. A partir de aquí necesitamos tres cosas: aritmética entre dos rásteres ya hechos, trabajo con polígonos y guardar el resultado en GeoTIFF, y los resultados de la investigación los guardamos precisamente en GeoTIFF [3]. Todo eso QGIS lo hace solo, sin pasar de un programa a otro.

### Qué nos puede engañar

- **El orden de la resta al revés.** `NBR_post - NBR_pre` dará la zona quemada en negativo. Lo comprobamos en el píxel quemado: dNBR tiene que estar cerca de +0,77.
- **Otra calculadora.** En QGIS hay dos herramientas con el nombre `Raster calculator`. La que necesitamos es la del grupo `Raster analysis`.
- **Cuadros de la muestra en las zonas de calibración.** Comprobamos el número de píxeles: tiene que ser menor que en las capas de partida, exactamente en el número de cuadros del estrato.
- **Un perímetro de EFFIS impreciso.** El perímetro está dibujado con imágenes de otro satélite. Si en algún sitio ha trazado el límite con poca precisión, en «fuera» entrarán píxeles quemados, y en «dentro», no quemados. Se ve en los valores extremos, y hablaremos de ellos.

## Cómo se hace

Cada fila de la tabla es una acción. Vamos de arriba abajo y comprobamos la columna «Qué debe salir».

### Paso 1. Abrimos NBR en QGIS

**Para qué.** La fórmula necesita los dos rásteres de NBR como capas del proyecto.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | QGIS | abrir el proyecto `bustantigo/project_qgis/bustantigo.qgz` | las capas del proyecto en el panel `Layers` |
| 2 | Finder (en Windows, el Explorador de archivos; en Linux, el gestor de archivos) | abrir la carpeta `bustantigo/work/work/s2_pair_20m_window.data/` | una larga lista de ficheros `.img` y `.hdr` |
| 3 | Finder | buscar el fichero `NBR_pre.img` y arrastrarlo con el ratón al panel `Layers` de QGIS | en el panel `Layers`, una capa nueva, `NBR_pre`; en el mapa, una imagen gris de la ventana |
| 4 | Finder | arrastrar igual `NBR_post.img` | una capa nueva, `NBR_post`; en el sitio de la zona quemada, una mancha oscura |
| 5 | panel `Layers` | comprobar los nombres de las capas | exactamente `NBR_pre` y `NBR_post`. Estos nombres entrarán en la fórmula |

Los ficheros `.hdr` no hace falta arrastrarlos: QGIS lee solo los metadatos que están junto al `.img`.

### Paso 2. El mapa dNBR

**Para qué.** La diferencia de NBR antes y después en cada uno de los 75 000 píxeles.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Processing` | `Toolbox` | a la derecha, el panel `Processing Toolbox` |
| 2 | `Processing Toolbox`, cuadro de búsqueda | escribir `raster calculator` | en la lista, varias herramientas |
| 3 | lista | en el grupo `Raster analysis`, doble clic en `Raster calculator` | la ventana `Raster calculator`. La herramienta con el mismo nombre del grupo `GDAL` es otra; esa no la usamos |
| 4 | `Input layers`, botón `…` a la derecha | marcar `NBR_pre` y `NBR_post` y pulsar `OK` | en el campo se ve que hay dos capas elegidas |
| 5 | campo `Expression` | borrar todo lo que haya y escribir `"NBR_pre@1" - "NBR_post@1"` | |
| 6 | `Output extent`, `Output cell size`, `Output CRS` | dejarlos vacíos | QGIS tomará la extensión, el tamaño del píxel y el sistema de coordenadas de las capas NBR |
| 7 | `Calculated`, botón `…` a la derecha | `Save to File…` | la ventana para guardar |
| 8 | ventana para guardar | carpeta `bustantigo/work/`, nombre `dnbr`, tipo de fichero GeoTIFF (`.tif`) → `Save` | en el campo `Calculated`, la ruta a `dnbr.tif` |
| 9 | ventana | `Run` | abajo en la ventana, un mensaje de que ha terminado |
| 10 | ventana | `Close` | en el panel `Layers`, una capa nueva, `dnbr`; en el mapa, la zona quemada clara y alrededor, gris |

Qué significa `"NBR_pre@1"`: el nombre de la capa entre comillas, y `@1`, su primera banda. Nuestros rásteres tienen una sola banda.

![Figura 1. La ventana Raster calculator: Input layers — 2 input(s) selected; Expression "NBR_pre@1" - "NBR_post@1"; Output extent, Output cell size y Output CRS vacíos; en el campo Calculated, la ruta al fichero dnbr en la carpeta bustantigo/work](../../images/ch05-06-dnbr-calculator.jpg)

*Figura 1. El cálculo del mapa dNBR. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

### Paso 3. El mapa RBR

**Para qué.** La diferencia relativa: el segundo mapa que vamos a comprobar.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `raster calculator` | |
| 2 | lista | en el grupo `Raster analysis`, doble clic en `Raster calculator` | la ventana `Raster calculator` |
| 3 | `Input layers`, botón `…` | marcar `NBR_pre` y `NBR_post`, `OK` | dos capas elegidas |
| 4 | campo `Expression` | borrarlo todo y escribir `("NBR_pre@1" - "NBR_post@1") / ("NBR_pre@1" + 1.001)` | |
| 5 | `Output extent`, `Output cell size`, `Output CRS` | dejarlos vacíos | |
| 6 | `Calculated` → `…` → `Save to File…` | carpeta `bustantigo/work/`, nombre `rbr`, tipo de fichero GeoTIFF (`.tif`) → `Save` | la ruta a `rbr.tif` |
| 7 | ventana | `Run` y después `Close` | una capa nueva, `rbr` |

En la fórmula de RBR no se pueden olvidar los paréntesis. Sin ellos, QGIS primero dividirá y después restará, y saldrá un número muy distinto.

![Figura 2. La ventana Raster calculator: Expression ("NBR_pre@1" - "NBR_post@1") / ("NBR_pre@1" + 1.001)](../../images/ch05-06-rbr-calculator.jpg)

*Figura 2. El cálculo del mapa RBR: los dos pares de paréntesis están en su sitio. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

### Paso 4. Lo comprobamos en el píxel quemado

**Para qué.** Asegurarnos de que el programa ha calculado lo mismo que nosotros a mano.

Primero, la calculadora, con los números de NBR que ya conocemos:

- dNBR = 0,3301 − (−0,4350) = 0,7651;
- RBR = 0,7651 / (0,3301 + 1,001) = 0,7651 / 1,3311 = 0,5748.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | barra de abajo de la ventana de QGIS, campo `Coordinate` | hacer clic en el campo, borrar, escribir `688550,4802050` y pulsar `Return` (en Windows y Linux, `Enter`) | el mapa se ha movido: ese punto está ahora en el centro del mapa |
| 2 | barra de abajo, campo `Scale` | borrar, escribir `1:500`, `Return` | los píxeles del mapa se ven como cuadrados grandes |
| 3 | panel `Layers` | clic en el nombre de la capa `dnbr` | la capa, seleccionada |
| 4 | barra de herramientas de arriba | activar `Identify Features` (el botón con una flecha y la letra «i») | |
| 5 | mapa | hacer clic justo en el centro del mapa | a la derecha, el panel `Identify Results` |
| 6 | `Identify Results` | desplegar el apartado `(Derived)` y mirar las coordenadas del clic | `X` cerca de `688550`, `Y` cerca de `4802050`, con una diferencia de no más de 10 m. Si es mayor, hacer clic más cerca del centro |
| 7 | `Identify Results` | leer el valor de la banda (línea `Band 1`) | cerca de `0.7652` |
| 8 | panel `Layers` | clic en el nombre de la capa `rbr` | |
| 9 | mapa | hacer clic en el mismo sitio | en `Identify Results`, un valor cerca de `0.5748` |

La última cifra puede variar en una unidad: la calculadora ha trabajado con NBR redondeados, y el programa, con los completos.

### Paso 5. Miramos los dos mapas

**Para qué.** Antes de medir con números, ver cómo es el cambio.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | desmarcar todas las capas menos `dnbr` | en el mapa, solo `dnbr` |
| 2 | panel `Layers` | botón derecho en `dnbr` → `Zoom to Layer(s)` | se ve toda la ventana de 5 × 6 km |
| 3 | mapa | mirar | la zona quemada, una gran mancha clara; la ladera no quemada, un gris uniforme; dentro de la zona quemada hay islotes grises |
| 4 | panel `Layers` | marcar `rbr` (está por encima de `dnbr`) y desmarcar `dnbr` | la misma forma de la zona quemada, solo que con tonos algo distintos |

Los dos mapas muestran la misma mancha. Dónde exactamente trazar el límite de «quemado» todavía no lo decidimos: para eso primero hace falta el número del ruido.

![Figura 3. El mapa dNBR en QGIS: la zona quemada es una gran mancha clara, la ladera sin quemar de alrededor es gris y dentro de la zona quemada hay islotes grises](../../images/ch05-06-dnbr-map.jpg)

*Figura 3. El mapa dNBR. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

![Figura 4. El mapa RBR en QGIS: la misma forma de la zona quemada, con tonos algo distintos](../../images/ch05-06-rbr-map.jpg)

*Figura 4. El mapa RBR. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

### Paso 6. Las zonas de calibración

**Para qué.** Obtener el terreno no quemado y el núcleo de la zona quemada sin los 225 cuadros de la muestra.

La zona «fuera»:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `Difference`; en el grupo `Vector overlay`, doble clic en `Difference` | la ventana `Difference` |
| 2 | `Input layer` | `strat_outside` | |
| 3 | `Overlay layer` | `ref_units` | |
| 4 | `Difference` | dejar `[Create temporary layer]` | |
| 5 | ventana | `Run` y después `Close` | una capa nueva, `Difference` |
| 6 | panel `Layers` | botón derecho en `Difference` → `Rename Layer`, escribir `calib_outside`, `Return` | la capa `calib_outside` |

La zona «dentro»:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Difference` | la ventana `Difference` |
| 2 | `Input layer` | `strat_inside` | |
| 3 | `Overlay layer` | `ref_units` | |
| 4 | `Difference` | dejar `[Create temporary layer]` | |
| 5 | ventana | `Run` y después `Close` | una capa nueva, `Difference` |
| 6 | panel `Layers` | botón derecho en `Difference` → `Rename Layer`, escribir `calib_inside`, `Return` | la capa `calib_inside` |

**Comprobación a ojo.** Activamos solo `calib_outside` y acercamos cualquier sitio: en el anillo se ven pequeños agujeros cuadrados de 20 × 20 m. Son los cuadros de la muestra recortados.

![Figura 5. La ventana Difference: Input layer strat_outside, Overlay layer ref_units, Difference — [Create temporary layer]](../../images/ch05-06-difference.jpg)

*Figura 5. Del anillo de terreno sin quemar recortamos los cuadros de la muestra. Captura de pantalla de la autora, QGIS.*

### Paso 7. Las dos zonas en un solo fichero

**Para qué.** Una tabla de dos filas es más cómoda que dos tablas. Y el fichero nos hará falta cuando elijamos el umbral.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `merge`; en el grupo `Vector general`, doble clic en `Merge vector layers` | la ventana `Merge vector layers` |
| 2 | `Input layers`, botón `…` | marcar solo `calib_outside` y `calib_inside`, `OK` | dos capas elegidas |
| 3 | `Destination CRS` | dejarlo vacío | |
| 4 | casilla `Add source layer information (layer name and path)` | tiene que estar marcada | a la tabla se añadirá una columna con el nombre de la capa de origen |
| 5 | `Merged` → `…` → `Save to File…` | carpeta `bustantigo/work/`, nombre `calib_areas`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 6 | ventana | `Run` y después `Close` | una capa nueva, `calib_areas` |
| 7 | panel `Layers` | botón derecho en `calib_outside` → `Remove Layer…`; lo mismo con `calib_inside` | las capas temporales se han quitado; las dos zonas están en el fichero `calib_areas.gpkg` |

![Figura 6. La ventana Merge Vector Layers: Input layers — 2 input(s) selected; Destination CRS vacío; la casilla Add source layer information (layer name and path) marcada; Merged — calib_areas.gpkg en la carpeta bustantigo/work](../../images/ch05-06-merge.jpg)

*Figura 6. Las dos zonas en un solo fichero. Captura de pantalla de la autora, QGIS.*

### Paso 8. Calculamos dNBR y RBR dentro de las zonas

**Para qué.** Obtener la media y la dispersión de cada mapa en el terreno no quemado y en el núcleo de la zona quemada.

La herramienta `Zonal statistics` no cambia la capa de zonas, sino que hace una copia con columnas nuevas. Por eso calculamos en dos pasadas: la primera, dNBR sobre las zonas; la segunda, RBR sobre la copia que ha salido de la primera pasada. Así todos los números quedan en una sola tabla.

Primero, dNBR:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `zonal`; en el grupo `Raster analysis`, doble clic en `Zonal statistics` | la ventana `Zonal statistics` |
| 2 | `Input layer` | `calib_areas` | |
| 3 | `Raster layer` | `dnbr` | |
| 4 | `Raster band` | `Band 1` | |
| 5 | `Output column prefix` | borrar lo que haya (`_`) y escribir `dnbr_` | |
| 6 | `Statistics to calculate`, botón `…` a la derecha | marcar solo `Count`, `Mean`, `St dev`, `Minimum` y `Maximum`; desmarcar `Sum` y los demás; volver a la ventana con la flecha `<` de arriba de la lista | en el campo: `Count,Mean,St dev,Minimum,Maximum` |
| 7 | `Outputs` → `Zonal Statistics` | dejar `[Create temporary layer]` | |
| 8 | ventana | `Run` y después `Close` | en `Layers`, una capa temporal nueva, `Zonal Statistics` |

Ahora, RBR, sobre esa capa temporal:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Zonal statistics` | la ventana `Zonal statistics` |
| 2 | `Input layer` | `Zonal Statistics`, la capa temporal de la primera pasada, **no** `calib_areas` | |
| 3 | `Raster layer` | `rbr` | |
| 4 | `Raster band` | `Band 1` | |
| 5 | `Output column prefix` | borrar y escribir `rbr_` | |
| 6 | `Statistics to calculate`, botón `…` | marcar solo `Count`, `Mean`, `St dev`, `Minimum` y `Maximum`; flecha `<` | en el campo, los mismos cinco puntos |
| 7 | `Outputs` → `Zonal Statistics` → botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `calib_stats`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 8 | ventana | `Run` y después `Close` | en `Layers`, una capa nueva, `calib_stats` |
| 9 | panel `Layers` | botón derecho en la capa temporal `Zonal Statistics` → `Remove Layer…` | la capa temporal se ha quitado; todos los números están en `calib_stats` |

### Paso 9. Leemos la tabla

**Para qué.** Leer los números principales de la lección: cuánto «tiene de ruido» cada mapa en el terreno no quemado y cuánto cambia en el núcleo de la zona quemada. Cuanto más lejos están esas dos nubes de números una de otra, con más seguridad se puede trazar un límite entre ellas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `calib_stats` → `Open Attribute Table` | una tabla de dos filas |
| 2 | tabla | desplazarse hasta el final a la derecha | las últimas columnas: `layer`, `path` y después `dnbr_count`, `dnbr_mean`, `dnbr_stdev`, `dnbr_min`, `dnbr_max`, `rbr_count`, `rbr_mean`, `rbr_stdev`, `rbr_min`, `rbr_max` |
| 3 | columna `layer` | mirar qué fila es cuál | `calib_outside`, el terreno no quemado; `calib_inside`, el núcleo de la zona quemada |
| 4 | tabla | apuntar los diez números de cada fila, con cuatro decimales | |
| 5 | tabla | cerrarla | |
| 6 | menú `Project` | `Save` | el proyecto, guardado con las capas `dnbr`, `rbr`, `calib_areas` y `calib_stats` |

**Comprobación.** `dnbr_count` y `rbr_count` son iguales en cada fila: los dos mapas se han calculado con los mismos píxeles.

### Paso 10. Lo apuntamos en el diario

**Para qué.** Apuntar el ruido y el núcleo de la zona quemada antes de elegir el umbral. Así se ve que después el umbral se elige con estos números y no se ajusta a las etiquetas.

Abrimos `bustantigo/log.txt` y añadimos al final la fecha y nuestros números en lugar de `...`:

```
## Change maps dNBR and RBR — <date>
- dNBR = NBR_pre - NBR_post; RBR = dNBR / (NBR_pre + 1.001); QGIS Raster calculator
- files: work/dnbr.tif, work/rbr.tif (GeoTIFF, 250 x 300 pixels, 20 m)
- check, burn pixel 688550, 4802050: dNBR ..., RBR ... (calculator 0.7651, 0.5748)
- calibration areas (analysis plan, 8.1): strat_outside and strat_inside without the 225 sample units (ref_units, shape only; labels not opened); work/calib_areas.gpkg
- unburnt land (calib_outside), ... pixels: dNBR mean ..., st dev ..., min ..., max ...; RBR mean ..., st dev ..., min ..., max ...
- burn core (calib_inside), ... pixels: dNBR mean ..., st dev ..., min ..., max ...; RBR mean ..., st dev ..., min ..., max ...
```

## Qué ha salido y qué significa

A nosotros nos ha salido así:

| | Terreno no quemado (`calib_outside`) | Núcleo de la zona quemada (`calib_inside`) |
|---|---|---|
| Píxeles | 34 299 | 15 145 |
| dNBR, media | −0,0526 | 0,6243 |
| dNBR, desviación típica | 0,0656 | 0,2100 |
| dNBR, mínimo y máximo | −0,3891 … 0,3112 | −0,0736 … 0,9431 |
| RBR, media | −0,0429 | 0,4486 |
| RBR, desviación típica | 0,0545 | 0,1414 |
| RBR, mínimo y máximo | −0,3514 … 0,2319 | −0,0930 … 0,6461 |

Veámoslo fila a fila.

**El terreno no quemado, de media, ha reverdecido un poco.** La media de dNBR es −0,05: es decir, el NBR del 10 de abril es de media algo más alto que el del 3 de abril. Es el mismo verde de primavera que vimos al calcular la media de `B8A` de la vegetación (0,2637 → 0,2902). Ahora está medido con un número en todo el terreno no quemado. La media está dentro del ejemplo de Key y Benson para el terreno no quemado (de −0,100 a +0,099) [1, p. LA-39].

**El ruido, en torno a 0,07.** La desviación típica de dNBR en el terreno no quemado es 0,0656. Ese es el «tamaño» del cambio sin fuego en nuestro par de imágenes.

**La zona quemada cambia mucho más que el ruido.** La media de dNBR en el núcleo de la zona quemada es 0,62. De la media del terreno no quemado la separan 0,6243 − (−0,0526) = 0,6769: más de diez «tamaños del ruido» (0,6769 / 0,0656 = 10,3). Con RBR, parecido: (0,4486 + 0,0429) / 0,0545 = 9,0. En nuestras laderas, el fuego cambia NBR tanto que no se puede confundir con la primavera. Es decir, con las imágenes de antes y después la zona quemada se ve con seguridad. Cómo de exacto saldrá el mapa de la zona quemada lo sabremos cuando lo cotejemos con las 225 etiquetas, hechas antes de cualquier índice.

**Pero los valores extremos recuerdan que hay que ser prudentes.** En el terreno no quemado hay píxeles con dNBR de hasta +0,31, y en el núcleo de la zona quemada, de hasta −0,07. Es decir, en «fuera» hay sitios que cambiaron mucho, y «dentro», sitios que no cambiaron nada. Dentro de la zona quemada son islotes de ladera no quemada: los vimos en el mapa `dnbr` como manchas grises. Qué cambió fuera todavía no lo sabemos: quizá una imprecisión del perímetro de EFFIS, quizá otro cambio en el terreno. Por eso el límite de «quemado» no se puede trazar sin más «entre el mínimo y el máximo». Para encontrarlo hay que ver cómo se reparten todos los valores, no solo los extremos. Ese es el paso siguiente.

**¿dNBR o RBR?** En RBR todos los números son menores, porque la diferencia se divide entre un número de 0,66 a 1,8: el NBR de antes del incendio va en nuestro caso de −0,34 a 0,80, más 1,001. Los dos mapas separan bien la zona quemada del ruido. Con cuál nos quedamos lo decidirán las etiquetas, con una regla escrita de antemano.

Límites. El ruido lo hemos medido en un solo par de imágenes separadas una semana. En un par separado un año, el ruido será otro: en un año la ladera cambia más que en una semana. Por eso, para cualquier otro par de fechas —tanto de imágenes como de mediciones láser—, el ruido se mide de nuevo, con sus datos.

## Tres preguntas

1. ¿Por qué dNBR se calcula como «antes menos después» y no como «después menos antes»?

   :::{dropdown} Respuesta
   Para que la zona quemada salga positiva. El fuego hace caer NBR, así que el «antes» es mayor que el «después», y la diferencia sale mayor que cero. Así está en Key y Benson [1] y en nuestro plan de la investigación [3].
   :::

2. ¿Para qué se suma 1,001 en el denominador de RBR, en lugar de dejar solo el NBR de antes del incendio?

   :::{dropdown} Respuesta
   NBR puede estar cerca de cero e incluso llegar a −1. Dividir casi entre cero daría números enormes. Sumando 1,001, el denominador es siempre mayor que cero.
   :::

3. ¿Por qué no se puede medir el ruido con todos los píxeles de «fuera», junto con los cuadros de la muestra?

   :::{dropdown} Respuesta
   Los 225 cuadros son la comprobación del mapa. Si el ruido y el umbral se ajustaran con ellos, el mapa estaría hecho a la medida de la comprobación, y la comprobación dejaría de ser honesta.
   :::

## Por qué podemos fiarnos

- **Las fórmulas salen del plan de la investigación** [3]; dNBR, del método de Key y Benson [1]; RBR, de Parks y sus coautores [2].
- **Comprobado con la calculadora:** en el píxel quemado, QGIS ha dado los mismos dNBR y RBR que nosotros a mano.
- **Zonas de calibración sin la muestra:** los cuadros están recortados y las etiquetas no se han abierto. El orden está escrito en el plan de la investigación desde antes de calcular los índices.
- **Las cuentas cuadran:** el número de píxeles de dNBR y de RBR es igual en cada zona.
- **Qué no se ha comprobado.** Si de verdad todo el terreno de «fuera» no ardió. Los valores extremos dicen que hay píxeles que cambiaron mucho. Los miraremos cuando construyamos el reparto de los valores.

## Dato curioso

RBR no fue el primer índice de este tipo. Antes estaba RdNBR: la diferencia dividida entre la raíz del valor absoluto del NBR de antes del incendio. También ayudaba con la vegetación rala, pero fallaba cuando el NBR de antes estaba cerca de cero: los números se disparaban al infinito, y con cero la fórmula ni siquiera se podía calcular. RBR lo resolvió con una simple suma de 1,001 [2]. Una pequeña solución de ingeniería, y la fórmula funciona con cualquier dato.

## Trucos de programador

- **QGIS lee directamente los rásteres de SNAP.** En la carpeta `.data`, cada banda es un fichero `.img` aparte con sus metadatos `.hdr`. Se arrastra el `.img` a QGIS y se trabaja, sin exportar nada.
- **`Zonal statistics` no toca la capa de zonas**, sino que hace una copia con columnas nuevas. Si se da esa copia como entrada de una segunda pasada con otro prefijo (`rbr_`), aparecen al lado más columnas, y todo queda en una sola tabla.
- **El prefijo de las columnas** evita confusiones: con `dnbr_mean` y `rbr_mean` se ve enseguida a qué mapa pertenece cada número.

## Términos nuevos

| Término | Qué es |
|---|---|
| dNBR (differenced NBR) | la diferencia de NBR antes y después del incendio: `NBR_pre − NBR_post`; la zona quemada sale positiva |
| RBR (relativized burn ratio) | la diferencia relativa: `dNBR / (NBR_pre + 1.001)`; tiene en cuenta cuánta vegetación había antes del incendio |
| ruido | el cambio de los valores que no tiene que ver con el incendio: la primavera, la luz, el aire, los trabajos en el terreno |
| zona de calibración | el terreno con el que se ajustan el ruido y el umbral; aquí, «fuera» y «dentro» sin los cuadros de la muestra |
| desviación típica (St dev) | el número que indica cuánto se dispersan los valores alrededor de la media |
| `Zonal statistics` | herramienta de QGIS: los números de un ráster dentro de cada polígono de una capa |

## Errores posibles

- **En `Raster calculator` sale un error en la expresión.** El nombre de la capa no está escrito como en el panel `Layers`, o faltan las comillas. Tiene que ser exactamente `"NBR_pre@1"`, con comillas dobles.
- **En el píxel quemado, dNBR sale cerca de −0,77.** El orden de la resta está al revés. Borra la capa y el fichero y calcula de nuevo con `"NBR_pre@1" - "NBR_post@1"`.
- **RBR en el píxel quemado no es 0,57.** Faltan los paréntesis. Revisa la expresión: `("NBR_pre@1" - "NBR_post@1") / ("NBR_pre@1" + 1.001)`.
- **Se ha abierto otra `Raster calculator`, con los campos `Input layer A`, `Input layer B`.** Es la herramienta del grupo `GDAL`. Ciérrala y abre la del grupo `Raster analysis`.
- **`dnbr_count` es igual al número de píxeles de toda la capa `strat_outside`, sin restar los cuadros.** En `Difference`, en `Overlay layer` no está elegida `ref_units`. Repite el paso 6.
- **En la tabla, las columnas se llaman `_count`, `_mean`.** No se ha cambiado el prefijo `_` por `dnbr_` o `rbr_`. Lo más sencillo es quitar `calib_stats` del proyecto y hacer de nuevo el paso 8.

## Ejercicio

Para tu par de imágenes, calcula dNBR y RBR. Elige terreno no quemado bien lejos de la zona quemada y el núcleo de la zona quemada, sin tocar los puntos con los que van a comprobar el mapa. Mide la media y la desviación típica de los dos mapas en las dos zonas.

:::{dropdown} Respuesta
La señal de que ha salido bien es que en el píxel quemado dNBR y RBR coinciden con la calculadora; que en el terreno no quemado la media de dNBR está cerca de cero, y que la media del núcleo de la zona quemada está separada de la del terreno no quemado por muchas desviaciones típicas del ruido. Si solo la separan una o dos, en tu par el fuego es difícil de distinguir del ruido, y hay que apuntarlo.
:::

## Lo que ya sabemos hacer

- Calcular en QGIS un mapa nuevo con una fórmula a partir de dos rasters.
- Explicar por qué la diferencia relativa RBR es mejor que el dNBR simple para la vegetación rala.
- Medir el ruido, el cambio sin fuego, en terreno donde seguro que no hubo fuego.
- Mantener la muestra de comprobación aparte de los datos con los que se construye el mapa.

## Qué hemos guardado

- `bustantigo/work/dnbr.tif` y `bustantigo/work/rbr.tif`: los dos mapas de cambio;
- `bustantigo/work/calib_areas.gpkg`: las dos zonas de calibración;
- `bustantigo/work/calib_stats.gpkg`: las mismas zonas con los números de dNBR y RBR;
- el proyecto `bustantigo.qgz`, con las capas `NBR_pre`, `NBR_post`, `dnbr`, `rbr`, `calib_areas` y `calib_stats`;
- `bustantigo/log.txt`: la anotación sobre los mapas de cambio y el ruido.

## Fuentes

1. Key C.H., Benson N.C. 2006. Landscape Assessment (LA). In: Lutes D.C. et al. FIREMON: Fire Effects Monitoring and Inventory System. Gen. Tech. Rep. RMRS-GTR-164-CD. Fort Collins, CO: USDA Forest Service, Rocky Mountain Research Station. LA 1–55. <https://research.fs.usda.gov/treesearch/24066> — tabla LA-2 de la p. LA-39, consultada el 23 de diciembre de 2026.
2. Parks S.A., Dillon G.K., Miller C. 2014. A new metric for quantifying burn severity: the relativized burn ratio. *Remote Sensing* 6(3): 1827–1844. https://doi.org/10.3390/rs6031827 (acceso abierto) — consultado el 23 de diciembre de 2026.
3. Repositorio del proyecto: plan de la investigación, `research/analysis-plan.md`, apartados 8.1 y 11.
