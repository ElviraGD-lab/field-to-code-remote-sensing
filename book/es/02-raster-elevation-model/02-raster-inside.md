---
title: "2.2 El ráster por dentro"
---

> **Ruta de la investigación.** Etapa 2 de 8: el relieve. Las hojas del modelo del relieve están descargadas. Hoy leemos la ficha del ráster, unimos las hojas en una sola capa y recortamos una ventana. Estos tres recursos los repetiremos con cada imagen.

## Dónde estamos

En el disco tenemos cuatro hojas del modelo del relieve MDT02: las altitudes del terreno de nuestra ladera con un paso de 2 m, a partir del escaneo láser de 2020. En el proyecto están bajo la zona quemada, cada una con su tono de gris y con escalones en las juntas. Así no se puede seguir trabajando con ellas. La pendiente y la orientación de una celda se calculan con sus vecinas, y en las celdas del borde de una hoja parte de las vecinas está en otro fichero. Las estadísticas del relieve bajo la zona quemada también hay que sacarlas de una sola capa, y la zona quemada está sobre cuatro. Necesitamos una sola superficie continua de altitudes, justo para nuestra ladera. La pregunta de la lección: ¿qué hay dentro de un fichero de modelo del relieve y cómo se hace, con cuatro hojas, una sola capa de trabajo?

## Qué tendremos al final

- `work/mdt02_bustantigo.vrt`: un ráster virtual: las cuatro hojas como una sola superficie, sin costuras.
- `work/dem_2m_window.tif`: una ventana de trabajo del relieve de 5 × 6 km alrededor de la zona quemada, de 2500 × 3000 celdas.
- Saber leer la ficha de un ráster y comprobarla con aritmética, juntar hojas con un ráster virtual y recortar una ventana justo por la malla.

## Investigación

**Para qué lo necesita el proyecto.** Con el relieve calcularemos la pendiente y la orientación, y después las repartiremos en las clases del plan de la investigación, bajo la zona quemada y a su alrededor. Para eso hace falta una sola superficie en la que cada celda tenga vecinas, y un solo marco dentro del cual esté toda la zona quemada con sus alrededores.

**Qué se sabe.** Para que un SIG coloque la malla sobre el terreno, junto con los números el fichero guarda una ficha: las coordenadas de la esquina superior izquierda y el tamaño de la celda [GI]. En la biblioteca abierta GDAL, con la que funcionan las herramientas ráster de QGIS, el origen de la malla es la esquina superior izquierda de la celda superior izquierda, y el tamaño de la celda en vertical se escribe con signo menos: las filas van hacia abajo [1]. Para juntar hojas, GDAL tiene el ráster virtual: un pequeño fichero de texto en formato XML que describe un ráster formado a partir de otros ficheros [2].

**Qué opciones hay.**

1. **Trabajar con las hojas por separado.** No hay que hacer nada, pero a las celdas del borde de cada hoja les faltarán vecinas. La pendiente en los bordes de las hojas saldrá mal, y las estadísticas bajo la zona quemada habrá que juntarlas a partir de cuatro trozos.
2. **Juntar las hojas en un fichero grande nuevo.** Saldrá una sola superficie, pero es una copia de los mismos números. Las cuatro hojas juntas son 13 823 × 9683 celdas de 4 bytes: más de medio gigabyte sin comprimir.
3. **Un ráster virtual.** Un índice de texto: qué hojas hay y dónde están. QGIS y las herramientas lo leen como un solo ráster, y las altitudes se quedan en las hojas.

**Nuestra elección y por qué.** Juntamos las hojas con un ráster virtual: una sola superficie sin copia de los datos. Y de él recortamos una ventana de trabajo, esta vez como un fichero de verdad. La ventana hace falta por dos razones. Las cuatro hojas juntas son casi 28 por 19 km, y lo que necesitamos es la ladera con la zona quemada. Y el fichero de la ventana no depende de dónde estén las hojas.

La ventana la cogemos con un margen de alrededor de un kilómetro en torno a la zona quemada. El margen hace falta, primero, para que el borde de la ventana, donde las celdas no tienen vecinas, quede lejos de la zona quemada. Segundo, alrededor de la zona quemada hay laderas que no ardieron en 2026, y con ellas vamos a comparar. Un kilómetro es una elección, no el resultado de un cálculo: basta con mucho margen tanto para las vecinas (una celda son 2 m) como para la franja de ladera no quemada de alrededor. El área de estudio completa la definiremos más adelante, con la regla del plan; si necesita hojas nuevas, las cogeremos del mismo modo.

**Qué nos puede engañar y cómo nos daremos cuenta.**

- **Las hojas no coinciden en las juntas.** Las hojas vecinas se solapan un poco. Si en la franja común las altitudes son distintas, en la junta aparecerá un escalón. Comprobación: la altitud de un punto de la franja según las dos hojas.
- **El índice pierde las hojas.** El ráster virtual recuerda la ruta de cada hoja. Si cambias el nombre de la carpeta `data/mdt02_<date>/` o la mueves, no las encontrará. Comprobación: no tocamos las carpetas de datos; la ventana de trabajo la guardamos como un fichero de verdad.
- **La ventana corta celdas.** Si el borde de la ventana cae en mitad de una celda, el programa ampliará la ventana hasta el límite de celda más cercano, y en lugar de 2500 columnas saldrán 2501. Comprobación: elegimos los bordes de la ventana sobre límites de celda y miramos el tamaño de la ventana en la ficha.
- **Dos sistemas de coordenadas.** Las hojas están en ETRS89 / UTM zone 29N, y nuestro proyecto, en WGS 84 / UTM zone 29N. Es la misma proyección UTM, huso 29, sobre dos bases distintas. ETRS89 coincidía con WGS 84 en 1989 y desde entonces se mueve con la placa euroasiática, unos 2,5 cm al año [3]. Hoy los separa del orden de un metro, menos que una de nuestras celdas, y QGIS superpone las capas solo. Lo descargado no lo reproyectamos: cada recálculo de la malla desplaza y suaviza las altitudes.

## Cómo se hace

### Paso 1. Leemos la ficha de una hoja

**Para qué.** Antes de juntar las hojas, miramos qué dice de la malla el propio fichero, y lo comprobamos con aritmética.

**Data**

- Capa `MDT02-ETRS89-HU29-0026-4-COB2`: la hoja 0026-4 de `data/mdt02_<date>/`.

1. En el panel `Layers`, botón derecho en la capa `MDT02-ETRS89-HU29-0026-4-COB2` → `Properties…` → pestaña `Information`.

Leemos el apartado `Information from provider`:

| Línea | Valor | Qué es |
|---|---|---|
| `Extent` | 687159…, 4800375… : 701033…, 4810125… | las esquinas de la hoja: x e y de la esquina inferior izquierda, y después de la superior derecha |
| `Width`, `Height` | 6937, 4875 | columnas y filas de la malla |
| `Data type` | `Float32 - Thirty two bit floating point` | número decimal, 4 bytes por celda |
| `Data layout` | `Cloud Optimized GeoTIFF (COG)` | organización del fichero |
| `Compression` | `DEFLATE` | compresión sin pérdidas |
| `Origin` | 687159…, 4810125… | origen de la malla: la esquina superior izquierda |
| `Pixel Size` | `2,-2` | 2 m hacia la derecha, 2 m hacia abajo: las filas van de arriba abajo |

Las colas como `687159.0000030335` son la forma en que se guarda el número en el fichero: tres milésimas de milímetro, sin efecto en el trabajo. Más abajo, en el apartado `Coordinate Reference System (CRS)`, pone `EPSG:3041 - ETRS89 / UTM zone 29N (N-E)`. Es la misma proyección que el `EPSG:25829`, el habitual en España; en el registro EPSG tienen distinto orden de ejes: primero el norte y después el este. Las hojas han caído exactamente en su sitio en el proyecto; por tanto, QGIS las ha leído bien.

En el apartado `More information` está la línea `AREA_OR_POINT=Point`. Significa que la altitud de la celda es la altitud del punto del centro de la celda, no la media de su superficie [1]. Ahí mismo están los tamaños de las copias reducidas de la malla, 3468 × 2437 y menores: son las que dibuja QGIS cuando miramos la hoja de lejos.

Si en el apartado `Band 1` hay líneas `STATISTICS_…`, las ha calculado un programa que ya abrió la hoja y las ha guardado a su lado, en el fichero `MDT02-ETRS89-HU29-0026-4-COB2.tif.aux.xml` (línea `Sidecar file`). Son el punto más bajo y el más alto de la hoja y otros resúmenes; las altitudes no cambian.

El código NoData QGIS lo muestra en la pestaña `Transparency`: en el apartado `NoData Value`, junto a la casilla `Use original source NoData value`, pone −32767.

![La ficha de la hoja 0026-4 en un esquema: el origen de la malla es la esquina superior izquierda (687159, 4810125), 6937 columnas y 4875 filas de 2 m, y la esquina inferior derecha (701033, 4800375). Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es](../../images/ch02-02-passport.svg)

**Comprobación con aritmética.** Un ingeniero no se fía de los números hasta que cuadran entre sí.

```
x right  = 687159 + 6937 * 2 = 701033
y bottom = 4810125 - 4875 * 2 = 4800375
```

Los dos números coinciden con `Extent`. El origen, el paso y el número de celdas describen la malla sin contradicciones.

### Paso 2. Comprobamos la junta de dos hojas

**Para qué.** Asegurarnos de que los escalones de las juntas son el coloreado y no altitudes distintas. Las hojas 0026-3 y 0026-4 se solapan. El borde izquierdo de la hoja 0026-4 lo acabamos de leer en su ficha: x = 687159. El borde derecho de la hoja 0026-3 lo leemos igual: botón derecho en la capa de esa hoja → `Properties…` → pestaña `Information`, línea `Extent`, el segundo número x: 687521. La anchura de la franja común: 687521 − 687159 = 362 m.

**Data**

- Un punto de la franja común: x = 687340, y = 4802000. Está en las dos hojas.

1. En la parte inferior de la ventana de QGIS, en el campo `Coordinate`, borramos lo que hay escrito, escribimos `687340,4802000` y pulsamos Enter. El mapa se centra en ese punto. Al lado, en el campo `Scale`, escribimos `1:2000` y otra vez Enter.
2. Activamos la herramienta `Identify Features`. En la parte inferior del panel `Identify Results`, en la lista `Mode`, tiene que poner `Top Down`.
3. Hacemos clic justo en el centro del mapa. Al mover el cursor vigilamos el campo `Coordinate`: tiene que poner alrededor de `687340, 4802000`.

**Comprobación.** En el panel `Identify Results` hay dos bloques de hojas: `MDT02-ETRS89-HU29-0026-3-COB2` y `MDT02-ETRS89-HU29-0026-4-COB2`. En los dos, `Band 1` es igual. A nosotros nos sale 571,73 m. Si tu clic ha caído en la celda de al lado, el número será un poco distinto, pero en las dos hojas coincidirá. Las hojas están cortadas del mismo modelo del relieve, y la costura solo está en el coloreado.

Aquí la escala importa. Recordemos las copias reducidas de la malla que vimos en la pestaña `Information`. Si el mapa se muestra en pequeño, `Identify Features` lee el número de ellas, y cada hoja tiene sus propias copias. Entonces las dos hojas darán altitudes distintas, aunque las mallas coincidan. A escala `1:2000` la celda es más grande que un punto de la pantalla, y QGIS lee el número de la propia malla.

### Paso 3. Juntamos las hojas con un ráster virtual

**Para qué.** Tener una sola superficie de altitudes sin copiar los datos.

**Data**

- Las cuatro capas de las hojas: `MDT02-ETRS89-HU29-0026-3-COB2`, `MDT02-ETRS89-HU29-0026-4-COB2`, `MDT02-ETRS89-HU29-0050-1-COB2`, `MDT02-ETRS89-HU29-0050-2-COB2`.

1. Menú `Processing` → `Toolbox`. Con teclas: macOS, `Cmd+Alt+T`; Windows y Linux, `Ctrl+Alt+T`.
2. En el campo de búsqueda de la parte superior del panel `Processing Toolbox` escribimos `virtual`. En el grupo `GDAL` → `Raster miscellaneous` abrimos con doble clic `Build virtual raster` [4]. Se abre la ventana `Raster Miscellaneous - Build Virtual Raster`.
3. `Input layers`: pulsamos `…` a la derecha del campo. En la lista de capas marcamos las cuatro capas `MDT02-ETRS89-HU29-…-COB2`, y solo esas. Pulsamos `OK`. En el campo pone ahora `4 input(s) selected`.
4. `Resolution`: dejamos `Average`. Todas las hojas tienen la misma celda, de 2 m, así que el tamaño medio de celda son los mismos 2 m.
5. `Place each input file into a separate band`: sin marcar. Si se marca, no sale una superficie, sino cuatro capas de números una encima de otra.
6. `Allow projection difference`: sin marcar. Todas las hojas están en el mismo sistema de coordenadas.
7. `Virtual`: pulsamos `…` a la derecha del campo → `Save to File…` → carpeta `bustantigo/work/`, nombre `mdt02_bustantigo.vrt` → `Save`.
8. La casilla `Open output file after running algorithm` está marcada. La dejamos.
9. `Run` y después `Close`.

Si se bajan los parámetros con la barra de desplazamiento, en el apartado `GDAL/OGR console call` se ve la orden `gdalbuildvrt -overwrite -resolution average …`. Es lo que QGIS ejecuta de verdad: las herramientas del grupo `GDAL` son ventanas a los programas de la biblioteca GDAL.

![Ventana Build Virtual Raster: Input layers, 4 input(s) selected; Resolution, Average; sin marcar separate band ni projection difference; Virtual, work/mdt02_bustantigo.vrt](../../images/ch02-02-build-virtual-raster.jpg)

En el panel `Layers` ha aparecido la capa `mdt02_bustantigo`. Está coloreada con una sola escala de grises para las cuatro hojas, y ya no hay escalones en las juntas. Desmarcamos las cuatro capas de las hojas para que no estorben: las capas se quedan en el proyecto, solo que no se dibujan.

![El ráster virtual es un índice: las cuatro hojas están en data/, el fichero .vrt de work/ solo guarda sus rutas y su posición, y QGIS lo lee como una sola capa sin costuras](../../images/ch02-02-vrt.svg)

**Comprobación.** Botón derecho en la capa `mdt02_bustantigo` → `Properties…` → pestaña `Information`. `Width`, `13823`; `Height`, `9683`. En la línea `Extent` de la misma ventana están los bordes de todo el ráster: 673663…, 4790759… : 701309…, 4810125…. Son el borde más occidental y el más oriental, el más meridional y el más septentrional de las cuatro hojas. Lo comprobamos con aritmética:

```
Width  = (701309 - 673663) / 2 = 13823
Height = (4810125 - 4790759) / 2 = 9683
```

Cuadra. El fichero `work/mdt02_bustantigo.vrt` pesa unos 3 KB. Lo abrimos con cualquier editor de texto: dentro hay cuatro líneas `<SourceFilename>` con las rutas de las hojas.

### Paso 4. Recortamos la ventana de trabajo por la malla

**Para qué.** Tener un fichero de relieve de verdad justo para nuestra ladera: la zona quemada y alrededor de un kilómetro a su alrededor.

**Data**

- Ráster: `mdt02_bustantigo` (`work/mdt02_bustantigo.vrt`).
- Rectángulo alrededor de la zona quemada (de la ficha de la capa `effis_294223`): x de 687016,5 a 689900,9; y de 4799920,3 a 4803890,9.
- Límites de celda: el origen de la malla es 687159, 4810125, y el paso, 2 m. Por tanto, los límites de celda van por metros impares: …, 685997, 685999, 686001, …
- Ventana: x de 685999 a 690999, y de 4798899 a 4804899. Es el rectángulo de la zona quemada ampliado alrededor de un kilómetro por cada lado, con los bordes sobre límites de celda: 5000 m = 2500 celdas, 6000 m = 3000 celdas.

1. En el campo de búsqueda de `Processing Toolbox` escribimos `clip raster`. En el grupo `GDAL` → `Raster extraction` abrimos con doble clic `Clip raster by extent` [5]. Se abre la ventana `Raster Extraction - Clip Raster by Extent`.
2. `Input layer`: elegimos en la lista `mdt02_bustantigo [EPSG:3041]`.
3. `Clipping extent`: hacemos clic en el campo, borramos lo que hay escrito y escribimos exactamente `685999,690999,4798899,4804899 [EPSG:32629]`. El orden de los números: x izquierda, x derecha, y abajo, y arriba. Entre corchetes, el sistema en el que están escritos los números: el sistema de nuestro proyecto.
4. `Override the projection for the output file`: sin marcar.
5. `Assign a specified NoData value to output bands`: dejamos `Not set`.
6. `Clipped (extent)`: pulsamos `…` → `Save to File…` → carpeta `bustantigo/work/`, nombre `dem_2m_window.tif` → `Save`.
7. La casilla `Open output file after running algorithm` está marcada. La dejamos.
8. `Run` y después `Close`.

![La ventana de trabajo: la zona quemada de 2026, el rectángulo que la rodea y la ventana de 5 × 6 km con un margen de entre 1008 y 1098 m por cada lado; los bordes de la ventana van por límites de celda, por metros impares. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; perímetro © European Union, EFFIS](../../images/ch02-02-window.svg)

**Comprobación.** Botón derecho en la capa `dem_2m_window` → `Properties…` → pestaña `Information`:

- `Width`, `2500`; `Height`, `3000`. Exactamente lo que hemos pedido: los bordes de la ventana han caído sobre límites de celda.
- `Extent`: de 685999 a 690999 en x y de 4798899 a 4804899 en y (con las mismas colas microscópicas que las hojas).
- En el apartado `Coordinate Reference System (CRS)`, `EPSG:3041`: la ventana ha conservado el sistema de las hojas.
- En el apartado `More information` pone `AREA_OR_POINT=Area`, y no `Point` como en las hojas. El ráster virtual no guarda esta línea, y el fichero nuevo ha recibido la de por defecto. La malla no se ha movido por ello (las esquinas son las que hemos indicado) y los números son los mismos: altitudes de puntos en el centro de las celdas. Lo anotamos: aquí la línea de la ficha de la ventana no es exacta.
- `Size`: 28.63 MB. Lo comprobamos: 2500 × 3000 celdas × 4 bytes = 30 000 000 bytes; QGIS, igual que el catálogo del CNIG, cuenta el megabyte como 1 048 576 bytes, y eso son 28,61 MB. El resto es la ficha. La ventana no está comprimida, y es normal en un fichero de trabajo.

En el mapa, el perímetro de la zona quemada está entero dentro de la ventana, con una franja de ladera alrededor.

![QGIS: la ventana de trabajo del relieve dem_2m_window bajo el perímetro de la zona quemada de 2026, con una sola escala de grises y sin costuras; las hojas y el ráster virtual están ocultos. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; perímetro © European Union, EFFIS](../../images/ch02-02-window-map.jpg)

### Paso 5. Lo anotamos

Desmarcamos la capa `mdt02_bustantigo`: a partir de ahora trabajamos con la ventana. Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Raster inside — <today's date>
- passport of sheet 0026-4: 6937 x 4875 cells, pixel 2 m, Float32, NoData -32767, EPSG:3041 (ETRS89 / UTM 29N, N-E), AREA_OR_POINT=Point
- check: 687159 + 6937 * 2 = 701033; 4810125 - 4875 * 2 = 4800375
- overlap 0026-3 / 0026-4 at 687340, 4802000: same height on both sheets
- work/mdt02_bustantigo.vrt: 13823 x 9683 cells, x 673663-701309, y 4790759-4810125
- work/dem_2m_window.tif: 2500 x 3000 cells, x 685999-690999, y 4798899-4804899 (burn + about 1 km)
```

Guardamos el proyecto: `Project` → `Save` (`Cmd+S`; Windows y Linux, `Ctrl+S`).

## Qué ha salido y qué significa

Hemos mirado dentro de un ráster. El fichero es una tabla de números y su ficha: el origen de la malla, el paso, el número de filas y columnas, el tipo de número, el código NoData y el sistema de coordenadas. La ficha cuadra consigo misma, y las hojas vecinas cuadran entre sí. Con las cuatro hojas hemos hecho una sola superficie de altitudes sin copiar los datos y hemos recortado de ella una ventana de trabajo de 5 × 6 km: toda la zona quemada y alrededor de un kilómetro de ladera a su alrededor, justo por la malla.

Para la investigación, es la base del relieve ya preparada. Con la ventana calcularemos la pendiente y la orientación: cada celda de la zona quemada tiene ahora vecinas por todos los lados.

El límite del resultado: la ventana abarca la zona quemada con sus alrededores, pero no toda la futura área de estudio. Esa la definiremos más adelante, y si hace falta ampliaremos la ventana del mismo modo.

## Tres preguntas

1. ¿Por qué juntamos las hojas con un ráster virtual y no guardamos un solo fichero grande?

   :::{dropdown} Respuesta
   El ráster virtual es un índice: da una sola superficie sin copiar los datos, pesa kilobytes y las herramientas lo leen como un solo ráster. Un fichero grande repetiría las mismas altitudes otra vez: más de medio gigabyte sin comprimir.
   :::

2. ¿Para qué hacemos coincidir los bordes de la ventana con los límites de celda?

   :::{dropdown} Respuesta
   Una celda no se puede cortar por la mitad. Si el borde de la ventana cae dentro de una celda, el programa amplía la ventana hasta su límite, y el tamaño de la ventana no sale como lo habíamos pensado. Con los bordes sobre límites de celda, la ventana tiene exactamente 2500 × 3000 celdas, y cada celda de la ventana es la misma celda de la hoja, sin recalcular.
   :::

3. ¿Por qué no hemos pasado el relieve al sistema del proyecto, `EPSG:32629`?

   :::{dropdown} Respuesta
   Los dos sistemas son UTM, huso 29, en metros; la diferencia entre las bases ETRS89 y WGS 84 es hoy del orden de un metro, menos que una celda, y QGIS superpone las capas solo. En cambio, reproyectar recalcularía la malla: cada altitud saldría de las vecinas, y el relieve se desplazaría y se suavizaría un poco.
   :::

## Por qué podemos fiarnos

- **La ficha está comprobada con aritmética.** El origen, el paso y el número de celdas dan las mismas esquinas que figuran en `Extent`: en la hoja, en el ráster virtual y en la ventana.
- **Las juntas están comprobadas.** En un punto de la franja común, las dos hojas dan la misma altitud, y en el ráster virtual no hay escalones en ninguna costura: la costura solo estaba en el coloreado.
- **La ventana está comprobada.** Su tamaño, sus esquinas y su peso coinciden con el cálculo en papel: 2500 × 3000 celdas, 30 000 000 bytes de números. El margen alrededor de la zona quemada también se calcula con las fichas: a la izquierda, 687016,5 − 685999 = 1017,5 m; a la derecha, 690999 − 689900,9 = 1098,1 m; el más estrecho, arriba: 4804899 − 4803890,9 = 1008,1 m.
- **Qué no está comprobado.** Con estos datos no se puede saber hasta qué punto es correcto el propio modelo bajo el matorral; ese límite lo dijimos al elegir el modelo.

## Dato curioso

En la ficha de la hoja está la línea `AREA_OR_POINT=Point`. Es una pequeña pero honesta confesión del productor: el número de la celda es la altitud de un solo punto, el centro de la celda, y no la altitud media del cuadrado de 2 × 2 m [1]. El modelo se ha construido con puntos láser del suelo, y en cada nodo de la malla la altitud se ha calculado con los puntos de alrededor. Por eso, cuando leemos en el modelo la altitud de una parcela de 30 × 30 m, no cogemos «la altitud de la parcela», sino las altitudes de 225 puntos dentro de ella, y somos nosotros quienes decidimos cómo reducirlas a un solo número.

## Trucos de programador

- **Un ráster virtual es un índice, no una copia.** Pesa kilobytes y se lee como un solo ráster. Pero recuerda las rutas: no cambies el nombre de las carpetas de datos ni las muevas.
- **Los bordes de la ventana, por los límites de celda.** Mira el origen de la malla en la ficha: si es impar y el paso es de 2 m, los límites de celda van por metros impares. Así la ventana saldrá exactamente como la has pensado.
- **El orden en `Clipping extent`:** x izquierda, x derecha, y abajo, y arriba, y el sistema entre corchetes.
- **`GDAL/OGR console call` es la orden real.** Se puede copiar y ejecutar en un terminal sin QGIS: así el mismo paso se repite en un servidor o en un script.
- **Oculta, no borres.** Desmarcar una capa en el panel `Layers` la oculta, pero la deja en el proyecto.

## Términos nuevos

| Término | Qué es |
|---|---|
| Extent | las esquinas del ráster: la inferior izquierda y la superior derecha |
| Width, Height | el número de columnas y filas de la malla |
| Origin | el origen de la malla: la esquina superior izquierda |
| Pixel Size | el tamaño de la celda en x y en y; el signo menos en y significa que las filas van de arriba abajo |
| Float32 | número decimal, 4 bytes por celda |
| AREA_OR_POINT | anotación de la ficha: el número de la celda es la media de su superficie (`Area`) o el punto del centro (`Point`) |
| Sidecar file, `.aux.xml` | fichero junto al ráster donde los programas guardan las estadísticas calculadas; los datos no cambian |
| GDAL | biblioteca abierta para leer y procesar rásteres; con ella funcionan las herramientas ráster de QGIS |
| Virtual ráster, VRT | un índice de texto de varios rásteres que se lee como un solo ráster |
| Build virtual ráster | la herramienta que construye ese índice |
| Clip raster by extent | la herramienta que recorta un rectángulo de un ráster |
| Clipping extent | el rectángulo del recorte: x izquierda, x derecha, y abajo, y arriba, y el sistema |
| `EPSG:3041` | ETRS89 / UTM zone 29N con el orden de ejes «norte, este»; la misma proyección que `EPSG:25829` |

## Errores posibles

**La capa `mdt02_bustantigo` ha desaparecido o se dibuja vacía después de mover la carpeta.** El ráster virtual no ha encontrado las hojas en las rutas antiguas. Devuelve la carpeta a su sitio o vuelve a construir el ráster virtual.

**El ráster virtual tiene 4 capas de números (`Band 1` … `Band 4`).** Estaba marcada la casilla `Place each input file into a separate band`. Vuelve a construirlo sin ella.

**La ventana tiene `Width` 2501 o `Height` 3001.** Un borde de la ventana ha caído en mitad de una celda, y el programa ha ampliado la ventana. Revisa los números de `Clipping extent`: los bordes tienen que ser impares, como 685999.

**La ventana no está donde la zona quemada, o está vacía.** Está mal el orden de los números de `Clipping extent`: primero las dos x, después las dos y.

**Después de reiniciar QGIS no está la capa de la ventana.** El resultado se guardó en un fichero temporal: en `Clipped (extent)` no se eligió `Save to File…`. Vuelve a recortar guardando en `work/`.

**En `Identify Results`, en la junta solo aparece una hoja.** En `Mode` pone `Current Layer`. Elige `Top Down`.

**En la junta, las dos hojas dan altitudes distintas.** El mapa se muestra en pequeño, y QGIS ha leído los números de las copias reducidas de las hojas. Pon `1:2000` en el campo `Scale` y vuelve a hacer clic.

## Pruébalo con tus datos

Abre la ficha de tu hoja y compruébala con aritmética: el origen más el número de celdas por el paso tiene que dar la esquina opuesta. Busca un punto en la franja de solape de dos de tus hojas y compara las altitudes. Construye un ráster virtual y recorta una ventana alrededor de tu zona con los bordes sobre límites de celda.

## Tres ejercicios

1. Comprueba la ficha de la hoja 0050-2: origen de la malla, 687415, 4800869; `Width`, 6947; `Height`, 4875. ¿Cuáles son los bordes derecho e inferior de la hoja?

   :::{dropdown} Respuesta
   X derecha = 687415 + 6947 · 2 = 701309; y abajo = 4800869 − 4875 · 2 = 4791119. 701309 es el borde derecho del ráster virtual: la hoja 0050-2 es la que está más al este. Su borde inferior, 4791119, queda por encima del borde inferior del ráster, 4790759: ese lo da la hoja 0050-1, que baja 360 m más.
   :::

2. (Sobre las superficies en hectáreas.) ¿Qué superficie tiene la ventana de trabajo y cuántas veces es mayor que la zona quemada de 700,18 ha?

   :::{dropdown} Respuesta
   5000 m × 6000 m = 30 000 000 m² = 3000 ha. 3000 / 700,18 ≈ 4,3 veces.
   :::

3. (Sobre el ráster en papel.) En la tabla de altitudes del centro de la zona quemada, el centro de la celda de la fila 2, columna 1, es x = 688472, y = 4801954, con una altitud de 843,44 m. ¿En qué columna y fila de la ventana `dem_2m_window` está esta celda, contando desde cero, como QGIS?

   :::{dropdown} Respuesta
   El origen de la ventana es 685999, 4804899. Columna: (688472 − 685999) / 2 = 1236,5: la celda número 1236 (el medio significa que el punto está en el centro de la celda). Fila: (4804899 − 4801954) / 2 = 1472,5: la celda 1472. Lleva el mapa ahí con el campo `Coordinate`, pon la escala `1:2000` y haz clic con `Identify Features` en el centro del mapa: en `(Derived)` aparecerán `Column` 1236 y `Row` 1472, y `Band 1`, 843,44.
   :::

## Lo que ya sabemos hacer

- Leer la ficha de un ráster: origen, paso, número de filas y columnas, tipo de número, NoData, sistema de coordenadas.
- Comprobar la ficha con aritmética y comparar hojas vecinas en la franja de solape.
- Juntar hojas con un ráster virtual sin copiar los datos.
- Recortar una ventana de un ráster justo por los límites de celda.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `mdt02_bustantigo.vrt`: el ráster virtual de las cuatro hojas, 13 823 × 9683 celdas | `bustantigo/work/` |
| `dem_2m_window.tif`: el relieve de 2 m, ventana de 2500 × 3000 celdas alrededor de la zona quemada | `bustantigo/work/` |
| el proyecto con la ventana del relieve | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [GI]: QGIS Documentation. A Gentle Introduction to GIS, 6. Raster Data (6.3 Georeferencing). <https://docs.qgis.org/latest/en/docs/gentle_gis_introduction/raster_data.html> — consultado el 8 de diciembre de 2026.

1. GDAL. Raster Data Model: geotransform (origen de la malla, tamaño de la celda), `AREA_OR_POINT`. <https://gdal.org/en/stable/user/raster_data_model.html> — consultado el 8 de diciembre de 2026.
2. GDAL. VRT — GDAL Virtual Format. <https://gdal.org/en/stable/drivers/raster/vrt.html> — consultado el 8 de diciembre de 2026.
3. Ordnance Survey. A guide to coordinate systems in Great Britain: European Terrestrial Reference System 1989 (ETRS89). <https://docs.os.uk/more-than-maps/a-guide-to-coordinate-systems-in-great-britain/modern-gnss-coordinate-systems/european-terrestrial-reference-system-1989-etrs89> — consultado el 8 de diciembre de 2026.
4. QGIS Documentation. Processing algorithms, GDAL: Raster miscellaneous → Build virtual raster. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/gdal/rastermiscellaneous.html> — consultado el 8 de diciembre de 2026.
5. QGIS Documentation. Processing algorithms, GDAL: Raster extraction → Clip raster by extent. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/gdal/rasterextraction.html> — consultado el 8 de diciembre de 2026.
