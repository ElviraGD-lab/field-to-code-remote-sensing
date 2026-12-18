---
title: "2.1 El ráster y el modelo del relieve"
---

> **Ruta de la investigación.** Etapa 2 de 8: el relieve. El lugar y la pregunta están descritos. Hoy conocemos el ráster con el modelo del relieve y descargamos sus hojas. Todas las imágenes que vienen después también son rásteres, y el relieve hace falta para comparar laderas iguales.

## Dónde estamos

Hasta ahora solo hemos trabajado con perímetros: la zona quemada del 6 de abril de 2026, de 700,18 ha, los límites de los concejos, las teselas del mapa forestal, los perímetros de los incendios anteriores de EFFIS. Un perímetro dice dónde está cada cosa, pero no dice nada del propio terreno: a qué altitud está, cuánta pendiente tiene y hacia dónde mira. Y sin eso la investigación no puede seguir. En el plan que escribimos y registramos antes de los cálculos, los sitios de la ladera solo se comparan dentro de las mismas clases de orientación y de pendiente, y la altitud y la iluminación de la ladera se anotan en cada punto de la muestra. Todos esos números se calculan a partir de las altitudes del terreno. Las altitudes no llegan como un perímetro, sino como una malla de números: un ráster. La pregunta de la lección: ¿qué es un ráster y qué modelo del relieve necesita nuestra ladera?

## Qué tendremos al final

- Cuatro hojas del modelo del relieve MDT02 en la carpeta `data/mdt02_<date>/`, abiertas en el proyecto bajo la zona quemada.
- Entender el ráster como una malla de mediciones: celda, valor, origen de la malla, paso, sistema de coordenadas, NoData.
- Saber elegir un modelo del relieve según la tarea y encontrar en el catálogo del CNIG todas las hojas necesarias a partir de nuestro propio perímetro.

## Investigación

**Para qué lo necesita el proyecto.** Una ladera orientada al sol se ve más clara en la imagen que la misma ladera en sombra. Una ladera empinada pierde suelo más deprisa que una suave. Y la gente no quema en cualquier sitio, sino en ciertas laderas. Por eso, todo lo que vamos a comparar (lo quemado y lo no quemado, lo que ardió una vez y lo que ardió muchas) lo comparamos sobre un relieve parecido. Para eso, en cada punto necesitamos tres números: la altitud, la pendiente y la orientación, es decir, hacia dónde mira la ladera. La pendiente y la orientación se calculan a partir de las altitudes. Así que hoy necesitamos las altitudes del terreno de toda la ladera.

**Qué se sabe.** Un ráster es una malla de cuadraditos iguales, las celdas, y en cada celda hay un número que describe su trocito de terreno [GI]. Para que un SIG coloque la malla en su sitio, junto con los números se guardan las coordenadas de la esquina superior izquierda y el tamaño de la celda [GI]. Si en las celdas está la altitud sobre el nivel del mar, a ese ráster se le llama modelo del relieve.

En España, los modelos del relieve los hace el Instituto Geográfico Nacional a partir del escaneo láser aerotransportado del PNOA-LiDAR. El láser se refleja en todo lo que encuentra (copas, tejados, suelo), y después los puntos se separan en clases. Con los puntos de la clase «suelo» se construye el modelo del terreno desnudo, el MDT (modelo digital del terreno). Con el suelo junto con la vegetación y las construcciones, el modelo de superficies, el MDS (modelo digital de superficies) [2]. El país ya se ha escaneado con láser tres veces: la primera cobertura, en 2008–2015; la segunda, en 2015–2021; la tercera, en 2022–2025 [2].

![Corte de una ladera: pulsos láser, matorral y árboles. El modelo de superficies (MDS) va por encima de todo lo que hay sobre el suelo; el modelo del terreno (MDT), por el propio suelo, por los puntos de la clase «suelo». No está a escala.](../../images/ch02-01-dtm-dsm.svg)

**Qué opciones hay.**

1. **MDT02, segunda cobertura.** Modelo del terreno con un paso de malla de 2 m, a partir del escaneo láser de 2015–2021 [1].
2. **MDT50 cm, tercera cobertura.** Modelo del terreno con un paso de 0,5 m, a partir del escaneo de 2022–2025 [2]. Para nuestra ladera, a 8 de diciembre de 2026, el catálogo no tiene ni un fichero [3].
3. **MDT05, primera cobertura.** Paso de 5 m, escaneo de 2008–2015 [2].
4. **Copernicus DEM GLO-30.** Un modelo abierto de todo el mundo con un paso de 30 m, a partir de imágenes de radar tomadas desde el espacio. Pero es un modelo de superficies: incluye los árboles y las construcciones [4].

El CNIG tiene también un mapa de pendientes ya hecho, el MDP02 [2]. No hay un mapa de orientaciones ya hecho, y queremos calcular la pendiente y la orientación de la misma manera y entender cómo se calculan. Por eso cogemos las altitudes.

**Nuestra elección y por qué.** El MDT02 de la segunda cobertura. Necesitamos la pendiente del suelo: por él corre el agua y sobre él cae la luz. Por tanto, un modelo del terreno, no de superficies, y el Copernicus DEM queda descartado. El paso de 2 m da de sobra para nuestras medidas: una parcela de la muestra de 30 × 30 m son 225 celdas de 2 m, y un píxel de Landsat de 30 m, lo mismo. Un paso de 0,5 m daría 16 veces más datos sin ninguna ventaja para las clases de pendiente, y para nuestra ladera todavía no existe. La primera cobertura es más grosera y más antigua. Este modelo lo nombramos en el plan de la investigación antes de los cálculos [5]; hoy hemos comprobado que la elección sigue siendo la correcta: para nuestra ladera no ha salido nada más reciente.

Cada hoja del MDT02 tiene dos variantes: en la proyección UTM de su huso, con la malla en metros, y en coordenadas geográficas WGS84, con la malla en grados [1]. La pendiente es la diferencia de altitud dividida entre la distancia. En metros, esa división tiene sentido; metros divididos entre grados, no. Cogemos la variante UTM, huso 29, donde está nuestra ladera.

**Cómo encontrar las hojas.** El CNIG distribuye el modelo por trozos, por hojas del mapa MTN25 [1]. El catálogo sabe buscar una hoja por su número, por municipio, por un punto y por un fichero con un perímetro [3]. Nuestra zona quemada ha caído en la esquina donde se juntan cuatro hojas: la búsqueda por punto encontraría una de ellas, y la búsqueda por municipio, además, todas las hojas sobrantes de los dos concejos. Por eso preguntaremos al catálogo con nuestro propio perímetro: el catálogo devolverá todas las hojas que toca la zona quemada, y solo esas. Este método funciona con cualquier zona.

![Las cuatro hojas del MDT02 y la zona quemada de 2026 en sus coordenadas reales: la zona quemada está en la junta de las hojas 0026-3, 0026-4, 0050-1 y 0050-2; las hojas vecinas se solapan un poco. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; perímetro © European Union, EFFIS](../../images/ch02-01-sheets-burn.svg)

**Qué nos puede engañar y cómo nos daremos cuenta.**

- **El modelo equivocado.** Un modelo de superficies en lugar de un modelo del terreno daría la pendiente de las copas. Comprobación: en el nombre del fichero pone `MDT02`.
- **La variante equivocada.** Una malla en grados. Comprobación: en el nombre del fichero pone `ETRS89-HU29`.
- **No están todas las hojas.** Entonces parte de la zona quemada se quedaría sin altitudes. Comprobación: en QGIS, la zona quemada está entera sobre las hojas.
- **El fichero no se ha descargado entero.** Comprobación: el tamaño del fichero en bytes coincide con el del catálogo.
- **El límite de los datos.** El láser sobrevoló nuestra ladera en 2020. Bajo el matorral denso llegan menos pulsos láser al suelo, y allí el terreno del modelo es menos fiable. La forma de la ladera apenas cambia en unos años, así que, para la pendiente y la orientación, el modelo de 2020 sirve también después de los incendios de 2022–2026. Es una suposición, y la diremos en las conclusiones.

## Cómo se hace

### Paso 1. El ráster en papel: un trocito de nuestra ladera

**Para qué.** Antes de abrir los ficheros, miramos qué hay dentro. Cogemos un trocito real del modelo MDT02 del centro de la zona quemada, de 4 por 4 celdas, y lo leemos a mano.

**Data**

- Hoja 0026-4 del MDT02, segunda cobertura, datos de 2020 [1].
- Sistema de coordenadas: ETRS89 / UTM zone 29N, coordenadas en metros. Paso de malla: 2 m.
- Esquina superior izquierda del trocito: x = 688471, y = 4801957.
- Valores: altitudes del terreno en metros sobre el nivel del mar, redondeadas al centímetro.

| | columna 1 | columna 2 | columna 3 | columna 4 |
|---|---|---|---|---|
| fila 1 | 844,19 | 844,98 | 845,54 | 846,21 |
| fila 2 | 843,44 | 844,32 | 845,01 | 845,61 |
| fila 3 | 842,90 | 843,70 | 844,43 | 845,17 |
| fila 4 | 842,30 | 843,20 | 843,84 | 844,63 |

![La misma tabla como malla: el origen de la malla es la esquina superior izquierda (x0, y0), el paso es de 2 m, las columnas van hacia el este y las filas hacia el sur; el punto azul es el centro de la celda de la fila 2, columna 1. Cuanto más alto el terreno, más clara la celda. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es](../../images/ch02-01-raster-grid.svg)

Leemos la tabla pieza a pieza.

- **Celda**: un cuadrado de 2 × 2 m sobre el terreno. Un solo número describe todo el cuadrado: es la altitud del terreno calculada a partir de los puntos láser de la clase «suelo» que lo rodean [1].
- **Valor**: la altitud en metros. En la tabla hay centímetros, pero no es la precisión de la medición, sino la forma en que se guardan los números en el fichero.
- **Origen de la malla**: la esquina superior izquierda. Las filas van hacia abajo, es decir, hacia el sur; las columnas, hacia la derecha, hacia el este. Por eso el centro de la celda de la fila `r` y la columna `c` es:

  ```
  x = 688471 + 2 * (c - 1) + 1
  y = 4801957 - 2 * (r - 1) - 1
  ```

  Aquí `2` es el paso de malla en metros, y `+ 1` y `- 1`, medio paso: de la esquina de la celda a su centro. Por ejemplo, fila 2, columna 1: x = 688471 + 0 + 1 = 688472, y = 4801957 − 2 − 1 = 4801954. La altitud allí es 843,44 m.
- **Sistema de coordenadas**: en qué están escritas esas x e y. Sin él, los números 688471 y 4801957 no significan nada. Con él, son metros en el huso 29 de la proyección UTM, el mismo huso que el de nuestro proyecto.
- **NoData**: un número especial que se pone en una celda donde no hay medición. En el MDT02 es −32767. En nuestras cuatro hojas no hay celdas así: todas tienen altitud.

Ahora miramos la tabla con ojos de topógrafo. Hacia la derecha, hacia el este, la altitud sube entre 0,6 y 0,9 m de celda en celda. Hacia arriba, hacia el norte, entre 0,4 y 0,8 m. El terreno sube hacia el noreste; por tanto, aquí la ladera mira al suroeste. Cuánta pendiente tiene lo calcularemos con estos mismos números cuando lleguemos a la pendiente y la orientación.

**Comprobación.** Calculamos nosotros el centro de la celda de la fila 4, columna 4, y buscamos su altitud en la tabla. La respuesta está en el primer ejercicio, al final de la lección.

Un fichero de modelo del relieve es una tabla igual, solo que grande. La hoja 0026-4 tiene 4875 filas y 6937 columnas: casi 34 millones de altitudes. En el fichero las acompaña una ficha: el origen de la malla, el paso, el sistema de coordenadas y el código NoData. La ficha la leeremos cuando juntemos las hojas en una sola capa de trabajo.

### Paso 2. Preparamos el perímetro para la búsqueda

**Para qué.** El catálogo del CNIG solo acepta un perímetro para buscar en coordenadas geográficas WGS 84 (`EPSG:4326`) y solo en estos formatos: Shapefile en un ZIP, KML, GPX o GeoJSON [3]. Nuestra zona quemada está en GeoPackage y en metros UTM. Guardamos una copia en el formato necesario.

GeoJSON es un formato de texto sencillo para perímetros: las coordenadas están escritas como números en el propio fichero. Para intercambiar datos con sitios web es el más cómodo.

**Data**

- Capa `effis_294223`: la zona quemada del 6 de abril de 2026, `work/effis_294223.gpkg`, sistema `EPSG:32629`.

1. En el panel `Layers`, botón derecho en la capa `effis_294223` → `Export` → `Save Features As…`
2. `Format`: elegimos en la lista `GeoJSON`.
3. `File name`: pulsamos `…`, elegimos la carpeta `bustantigo/work/`, escribimos el nombre `effis_294223_wgs84` y pulsamos `Save`. La extensión `.geojson` la añade QGIS solo.
4. `CRS`: pulsamos el icono de selección del sistema a la derecha del campo y buscamos `EPSG:4326 - WGS 84`. Pulsamos `OK` en la ventana de selección del sistema.
5. Los demás campos no los tocamos. La casilla `Add saved file to map` de la parte inferior de la ventana está marcada: la dejamos así. `OK`.

![Ventana Save Vector Layer as: formato GeoJSON, fichero work/effis_294223_wgs84.geojson, sistema EPSG:4326 - WGS 84](../../images/ch02-01-save-geojson.jpg)

**Comprobación.** En el panel `Layers` ha aparecido la capa `effis_294223_wgs84`, y encaja exactamente sobre la zona quemada. Botón derecho en ella → `Properties…` → pestaña `Information`: en el apartado `Coordinate Reference System (CRS)`, `EPSG:4326 - WGS 84`; en la línea `Feature count`, `1`. Cerramos la ventana. En el proyecto esta capa ya no hace falta: botón derecho → `Remove Layer…`. El fichero se queda en `work/`.

### Paso 3. Preguntamos al catálogo del CNIG con nuestro perímetro

**Para qué.** Encontrar todas las hojas del MDT02 que toca la zona quemada.

**Data**

- Centro de Descargas del CNIG, búsqueda en el mapa: <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> [3].
- Fichero para la búsqueda: `work/effis_294223_wgs84.geojson`.

1. Abrimos la dirección en el navegador. A la izquierda está el panel `Ámbito geográfico`: un campo de búsqueda y, debajo, una fila de iconos.
2. Pasamos el ratón por los iconos uno a uno: cada uno muestra una ayuda. Pulsamos el icono cuya ayuda dice `Cargar fichero`. En el panel aparece el bloque `Carga un fichero`.
3. Pulsamos `Examinar` y elegimos el fichero `bustantigo/work/effis_294223_wgs84.geojson`. Su nombre aparece junto al botón.
4. Más abajo, en la lista `Producto`, elegimos `MDT02 - 2ª cobertura`. La lista es larga; los modelos del relieve están hacia la mitad, después de las líneas `LiDAR`.
5. Pulsamos `Ver en mapa`.

![Web del Centro de Descargas: bloque Carga un fichero con el fichero effis_294223_wgs84.geojson cargado y el producto MDT02 - 2ª cobertura elegido](../../images/ch02-01-cnig-upload.jpg)

La web muestra una lista: `MDT02 - 2ª cobertura : 8 ficheros`.

| Nombre | Fecha | MB |
|---|---|---|
| `MDT02-ETRS89-HU29-0026-3-COB2.TIF` | 2020 | 141.01 |
| `MDT02-ETRS89-HU29-0026-4-COB2.TIF` | 2020 | 140.31 |
| `MDT02-ETRS89-HU29-0050-1-COB2.TIF` | 2020 | 139.12 |
| `MDT02-ETRS89-HU29-0050-2-COB2.TIF` | 2020 | 133.71 |
| `MDT02-WGS84-0026-3-COB2.TIF` | 2020 | 154.83 |
| `MDT02-WGS84-0026-4-COB2.TIF` | 2020 | 153.69 |
| `MDT02-WGS84-0050-1-COB2.TIF` | 2020 | 152.77 |
| `MDT02-WGS84-0050-2-COB2.TIF` | 2020 | 147.24 |

![Respuesta del catálogo: ocho ficheros del MDT02, cuatro hojas en dos variantes, ETRS89-HU29 y WGS84, todas con fecha 2020](../../images/ch02-01-cnig-results.jpg)

Leemos el nombre del fichero por partes: `MDT02`, modelo del terreno con paso de 2 m; `ETRS89-HU29`, la variante en proyección UTM, huso 29, o `WGS84`, la variante en grados; `0026-3`, el número de la hoja: la hoja 26 del mapa MTN50 (cuatro veces mayor que una hoja del MTN25) y su cuarto, que es una hoja del MTN25; `COB2`, segunda cobertura. Los cuartos se cuentan como las líneas de un texto: 1, noroeste; 2, noreste; 3, suroeste; 4, sureste. Nuestra zona quemada ha caído donde los cuartos del sur de la hoja 26 se juntan con los cuartos del norte de la hoja 50. La columna `Fecha` es el año de los datos de la hoja: 2020.

**Comprobación.** En la lista hay ocho ficheros: cuatro hojas, cada una con dos variantes.

### Paso 4. Descargamos las cuatro hojas en metros

**Para qué.** Coger, de los ocho ficheros, las cuatro variantes `ETRS89-HU29` y ponerlas en el proyecto de forma que dentro de un año se sepa qué son y cuándo se descargaron.

**Data**

- Licencia: condiciones de la Orden FOM/2807/2015, compatibles con CC BY 4.0. En los mapas y tablas hechos con estos datos ponemos: «Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es» [1].

1. En la línea `MDT02-ETRS89-HU29-0026-3-COB2.TIF`, columna `Descarga`, pulsamos la flecha hacia abajo (ayuda: `Descargar`). El navegador empieza a descargar un fichero de unos 141 MB en la carpeta de descargas.
2. En la línea `MDT02-ETRS89-HU29-0026-4-COB2.TIF`, columna `Descarga`, pulsamos la flecha `Descargar`.
3. En la línea `MDT02-ETRS89-HU29-0050-1-COB2.TIF`, columna `Descarga`, pulsamos la flecha `Descargar`.
4. En la línea `MDT02-ETRS89-HU29-0050-2-COB2.TIF`, columna `Descarga`, pulsamos la flecha `Descargar`.
5. Esperamos a que el navegador descargue los cuatro ficheros. Si el navegador pregunta dónde guardar el fichero, elegimos directamente la carpeta del punto siguiente.
6. Dentro de `bustantigo/data/` creamos la carpeta `mdt02_<date>` con la fecha de hoy, por ejemplo `mdt02_2026-12-08`. La fecha en el nombre sirve para saber con qué versión del producto hemos trabajado.
7. Movemos los cuatro ficheros de la carpeta de descargas a `bustantigo/data/mdt02_<date>/`: en macOS, los arrastramos en Finder desde `Downloads`. Windows: en el Explorador de archivos seleccionamos los ficheros en `Downloads`, `Ctrl+X`, abrimos la carpeta nueva, `Ctrl+V`. Linux: igual, en el gestor de archivos.

Los botones de la cesta (`Añadir a la cesta`) no hacen falta: la cesta descarga los ficheros con un programa aparte en Java, cómodo para cien hojas, no para cuatro.

En la lista del catálogo la extensión está en mayúsculas, `.TIF`. En nuestro disco, los ficheros han llegado con `.tif`. Las mayúsculas de la extensión no cambian nada: es el mismo formato.

**Comprobación.** En la carpeta `data/mdt02_<date>/` hay cuatro ficheros, todos con `ETRS89-HU29` en el nombre.

### Paso 5. Comprobamos que los ficheros están enteros

**Para qué.** Una descarga interrumpida a menudo parece un fichero normal, solo que más corto. Comparamos el tamaño de cada fichero con el del catálogo.

**Data**

- Tamaños del catálogo del CNIG (paso 3).
- El catálogo cuenta el megabyte como 1 048 576 bytes. Por eso `MB = bytes / 1048576`.

1. Averiguamos el tamaño exacto del fichero en bytes. macOS: seleccionamos el fichero en Finder → menú `File` → `Get Info` (`Cmd+I`); en la línea `Size`, en bytes. Windows: botón derecho en el fichero → `Properties`; en la línea `Size`, el número entre paréntesis, en bytes. Linux: botón derecho → `Properties`.
2. Dividimos entre 1 048 576 y lo comparamos con el catálogo.

| Hoja | Bytes | Bytes / 1 048 576 | En el catálogo, MB |
|---|---|---|---|
| 0026-3 | 147 858 865 | 141,01 | 141.01 |
| 0026-4 | 147 125 178 | 140,31 | 140.31 |
| 0050-1 | 145 873 278 | 139,12 | 139.12 |
| 0050-2 | 140 209 396 | 133,71 | 133.71 |

**Comprobación.** Los cuatro números coinciden con el catálogo. Para la hoja 0026-3, el Finder del Mac pone al lado `147.9 MB`: cuenta el megabyte como un millón de bytes. Es el mismo número de bytes, solo que en otra unidad.

### Paso 6. Abrimos las hojas en QGIS

**Para qué.** Ver que las hojas han caído en su sitio y cubren toda la zona quemada, y leer la altitud de una celda ya en el programa.

**Data**

- Los cuatro ficheros `data/mdt02_<date>/MDT02-ETRS89-HU29-*-COB2.tif`.

1. Menú `Layer` → `Add Layer` → `Add Raster Layer…` Con teclas: macOS, `Cmd+Shift+R`; Windows y Linux, `Ctrl+Shift+R`. Se abre la ventana `Data Source Manager` en la pestaña `Raster`.
2. `Source Type`: está marcado `File`. Lo dejamos.
3. En el campo `Raster dataset(s)` pulsamos `…`, abrimos la carpeta `bustantigo/data/mdt02_<date>/` y seleccionamos los cuatro ficheros: macOS, `Cmd+A`; Windows y Linux, `Ctrl+A`. Pulsamos `Open`.
4. Pulsamos `Add` y después `Close`.

En el panel `Layers` han aparecido cuatro capas con los nombres de los ficheros, por ejemplo `MDT02-ETRS89-HU29-0026-4-COB2`. Cada una está dibujada en tonos de gris: cuanto más alto el terreno, más claro. Arrastramos la capa `effis_294223` al principio del panel `Layers` para que el perímetro de la zona quemada se vea encima de las hojas.

Las hojas salen con tonos distintos, y las juntas entre ellas se notan. No es un error de los datos: QGIS estira la escala de grises de cada hoja según las altitudes de esa misma hoja. El color es solo la forma de mostrar. Los datos son los números de las celdas.

Ahora leemos un número. Activamos la herramienta `Identify Features`: el botón con la flecha y la letra «i» de la barra superior. En la parte inferior del panel `Identify Results`, en la lista `Mode`, elegimos `Top Down`: así el panel muestra todas las capas que hay bajo el clic, de arriba abajo. Llevamos el mapa a un punto de la mitad oriental de la zona quemada: abajo en la ventana, en el campo `Coordinate`, borramos lo que haya, escribimos `688790,4801894` y pulsamos Enter. Al lado, en el campo `Scale`, escribimos `1:2000` y otra vez Enter. La escala importa: a esta escala la celda de 2 × 2 m es más grande que un punto de la pantalla, y QGIS lee el número de la propia malla. Si el mapa se muestra en pequeño, QGIS toma el número de una copia reducida de la hoja que guarda para dibujar deprisa, y la altitud sale algo distinta. Hacemos clic justo en el centro del mapa. En el panel aparecen dos bloques: `effis_294223`, con los campos de la zona quemada, y el bloque de la hoja, por ejemplo `MDT02-ETRS89-HU29-0026-4-COB2`. Desplegamos el bloque de la hoja: la línea `Band 1` es la altitud del terreno en la celda, en metros. Más abajo, en el apartado `(Derived)`, están las coordenadas del clic y el número de columna y fila de la celda (`Column`, `Row`). QGIS los cuenta desde cero, no desde uno como nosotros en la tabla en papel.

A nosotros el clic nos ha caído en el punto x = 688790, y = 4801894: altitud 988,55 m, columna 815, fila 4115 de la hoja 0026-4. Lo comprobamos con la misma regla que en papel: el número de la celda es la distancia desde la esquina de la hoja dividida entre el paso. La esquina superior izquierda de la hoja 0026-4 es x = 687159, y = 4810125. Columna: (688790 − 687159) / 2 = 815,5, la celda 815; fila: (4810125 − 4801894) / 2 = 4115,5, la celda 4115. El medio indica que el punto está en el centro de la celda. La regla es la misma que en papel.

![QGIS: cuatro hojas del MDT02 bajo el perímetro de la zona quemada; cada hoja está coloreada según sus propias altitudes, por eso en las uniones se ven franjas. Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; perímetro © European Union, EFFIS](../../images/ch02-01-qgis-sheets.jpg)

**Comprobación.**

- La zona quemada está entera sobre las hojas: dentro del perímetro no hay ningún hueco vacío.
- En el nombre de cada capa pone `ETRS89-HU29`.
- `Identify Results` muestra la altitud en metros y el número de columna y fila, como en nuestra tabla en papel.

Si haces clic junto a la junta de dos hojas, la altitud la muestran las dos: las hojas se solapan un poco. Cómo juntarlas en una sola capa sin costuras lo veremos cuando leamos la ficha del ráster.

### Paso 7. Lo anotamos

**Para qué.** Dentro de un mes no recordaremos qué producto, qué hojas y qué versión hay en la carpeta. El diario sí lo recordará.

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Raster and terrain model — <today's date>
- MDT02 2nd coverage (CNIG): ground model, 2 m grid, LiDAR data 2020, ETRS89 / UTM zone 29N, heights in metres above sea level
- search by outline: work/effis_294223_wgs84.geojson (EPSG:4326) -> 8 files = 4 sheets x 2 variants
- downloaded to data/mdt02_<date>/: 0026-3, 0026-4, 0050-1, 0050-2 (variant ETRS89-HU29)
- bytes: 147858865 | 147125178 | 145873278 | 140209396 = 141.01 | 140.31 | 139.12 | 133.71 MB in the CNIG list
- MDT50 cm 3rd coverage for the burn: 0 files on <today's date>
- licence: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es
```

Guardamos el proyecto: `Project` → `Save` (`Cmd+S`; Windows y Linux, `Ctrl+S`).

## Qué ha salido y qué significa

Por primera vez tenemos un ráster en el proyecto, y son las altitudes del terreno de nuestra ladera con un paso de 2 m, a partir del escaneo láser de 2020. Sabemos qué contiene: una malla de celdas, cada una con una altitud en metros, y la malla está anclada al terreno por su esquina superior izquierda, su paso y su sistema de coordenadas. La zona quemada está en la junta de cuatro hojas, y tenemos las cuatro en el disco, enteras.

Para la investigación, esta es la base del relieve. Con estas altitudes calcularemos la pendiente y la orientación, las repartiremos en las clases del plan y anotaremos la altitud, la pendiente, la orientación y la iluminación en cada punto de la muestra. Ya el trocito de 4 por 4 celdas ha mostrado que, en el centro de la zona quemada, la ladera mira al suroeste.

El resultado tiene un límite, y lo tenemos presente: el modelo muestra el terreno de 2020, y bajo el matorral denso es menos fiable.

## Tres preguntas

1. ¿Por qué, para la pendiente de la ladera, necesitamos un modelo del terreno y no un modelo de superficies como el Copernicus DEM?

   :::{dropdown} Respuesta
   En un modelo de superficies está el límite superior de todo lo que hay sobre el suelo: en un bosque, las copas; en un pueblo, los tejados. La pendiente calculada con él es la del dosel, y depende de la altura de los árboles. Necesitamos la ladera por la que corre el agua y sobre la que cae la luz: el suelo, es decir, un MDT.
   :::

2. ¿Por qué cogemos la variante `ETRS89-HU29` y no `WGS84`, si las altitudes son las mismas?

   :::{dropdown} Respuesta
   La pendiente es la diferencia de altitud dividida entre la distancia horizontal. En `ETRS89-HU29`, tanto la altitud como la distancia están en metros, y la división da la inclinación correcta. En `WGS84`, la distancia entre celdas está en grados, y metros divididos entre grados no tienen sentido.
   :::

3. ¿Por qué hemos buscado las hojas con el perímetro de la zona quemada y no con un solo punto de su centro?

   :::{dropdown} Respuesta
   La zona quemada está en la junta de cuatro hojas. Un punto siempre cae en una sola hoja, y las otras tres no las habríamos encontrado: parte de la zona quemada se habría quedado sin altitudes. El perímetro toca las cuatro hojas, y el catálogo devuelve las cuatro.
   :::

## Por qué podemos fiarnos

- **Los datos.** El modelo del relieve es un producto oficial del Instituto Geográfico Nacional, hecho con escaneo láser y con licencia abierta. En `data/` está lo que hemos descargado, sin cambios.
- **La elección de las hojas.** Las hojas no las hemos adivinado: las hemos encontrado preguntando al catálogo con nuestro propio perímetro. El catálogo ha devuelto cuatro hojas, y en QGIS la zona quemada está entera sobre ellas.
- **La integridad.** El tamaño de cada fichero en bytes coincide con el del catálogo hasta las centésimas de megabyte.
- **Qué no está comprobado.** Con estos datos no se puede saber con qué precisión se ajusta el modelo al terreno bajo el matorral de nuestra ladera: para eso hacen falta puntos medidos sobre el terreno.

## Dato curioso

El láser sobrevoló nuestra ladera en 2020: después de los incendios de 2017 y antes de los de 2022–2023. La nube de puntos de ese escaneo no guarda solo el suelo: los puntos reflejados en los matorrales están guardados en clases de vegetación aparte [2]. Es decir, con el mismo escaneo se puede saber qué altura tenía el matorral de la ladera en 2020. Esta posibilidad la usaremos cuando comprobemos nuestro etiquetado de las parcelas en las fotografías aéreas: tomaremos el mapa ya hecho de altura de la vegetación, elaborado con esos puntos.

## Trucos de programador

- **Pregunta al catálogo con tu propio perímetro.** Si tu zona está en la junta de varias hojas, la búsqueda por punto solo encontrará una. Un fichero con el perímetro las encontrará todas, y ni una de más.
- **Hay megabytes de varias clases.** El catálogo del CNIG y QGIS cuentan el megabyte como 1 048 576 bytes; el Finder del Mac, como un millón de bytes. Compara los ficheros por el número de bytes: ese es uno solo.
- **La fecha, en el nombre de la carpeta.** Los productos se actualizan. La carpeta `mdt02_2026-12-08` dirá dentro de un año con qué versión trabajamos.
- **La huella del fichero.** Anota la suma de comprobación de la hoja: terminal de macOS, `shasum -a 256 MDT02-ETRS89-HU29-0026-4-COB2.tif`; Windows, PowerShell, `Get-FileHash MDT02-ETRS89-HU29-0026-4-COB2.tif`; Linux, `sha256sum MDT02-ETRS89-HU29-0026-4-COB2.tif`. Una hoja del MDT02 no cambia cada día como la base de EFFIS, así que el mismo fichero tendrá la misma suma.
- **El color de un ráster no es un dato.** La escala de grises se estira para cada capa por separado. No se pueden comparar capas por el color; comparamos números.

## Términos nuevos

| Término | Qué es |
|---|---|
| Raster, ráster | una malla de celdas iguales, con un número en cada una |
| Cell, celda (pixel, píxel) | un cuadrado de la malla; un solo valor para todo el cuadrado |
| Cell size, paso de malla | el tamaño de la celda sobre el terreno; en el MDT02, 2 m |
| Origin, origen de la malla | las coordenadas de la esquina superior izquierda del ráster |
| NoData | un valor especial para una celda sin medición; en el MDT02, −32767 |
| DEM, modelo del relieve | un ráster de altitudes |
| MDT, DTM | modelo del terreno desnudo: sin árboles ni construcciones |
| MDS, DSM | modelo de la superficie superior: copas, tejados |
| LiDAR | escaneo láser: el instrumento mide el tiempo que tarda la luz en ir hasta un objeto y volver |
| PNOA-LiDAR | el escaneo láser aerotransportado oficial de España |
| Cobertura | una pasada completa del láser sobre todo el país |
| MTN25, MTN50 | hojas del mapa topográfico de España; el MDT02 está cortado por hojas del MTN25 |
| COG, Cloud Optimized GeoTIFF | un GeoTIFF organizado para que un programa pueda leerlo por trozos |
| GeoJSON | formato de texto para perímetros; cómodo para intercambiar con sitios web |
| Band 1 | la primera (aquí, la única) capa de números del ráster |
| Identify Features | herramienta de QGIS: muestra los valores del objeto o de la celda que hay bajo el clic |

## Errores posibles

**El catálogo no acepta el fichero o, después de `Ver en mapa`, no hay resultados.** El fichero no está en `EPSG:4326` o no está en uno de estos formatos: ZIP con Shapefile, KML, GPX, GeoJSON. Vuelve a guardar el perímetro como en el paso 2.

**La búsqueda por coordenadas en la página del producto (`Ámbito` → `Coordenadas`) se queda dando vueltas sin fin.** A nosotros nos pasó el 8 de diciembre de 2026. Busca con `Cargar fichero` en la página de búsqueda en el mapa.

**Se ha descargado la variante `WGS84`.** La malla está en grados, y la pendiente calculada con ella no tendrá sentido. Hace falta la variante `ETRS89-HU29`.

**El tamaño del fichero es menor que el del catálogo, o QGIS dice que no puede leer el fichero.** La descarga se ha cortado o todavía no ha terminado. Espera a que termine o vuelve a descargar el fichero.

**Las hojas tienen tonos de gris distintos y en las juntas se ven franjas.** No es un error: cada capa está coloreada según sus propias altitudes. Los números de las celdas no cambian por eso.

**`Identify Results` solo muestra los campos de la zona quemada.** En la lista `Mode` pone `Current Layer`, y en el panel `Layers` está seleccionada la capa de la zona quemada. Elige `Top Down` o selecciona una hoja y vuelve a hacer clic.

**La altitud de `Identify Results` no es la nuestra (988,55 m).** El mapa se muestra en pequeño, y QGIS ha leído el número de una copia reducida de la hoja. Mira el campo `Scale`: debe poner `1:2000`.

## Pruébalo con tus datos

En España: guarda tu perímetro en GeoJSON en `EPSG:4326`, cárgalo con `Cargar fichero` y elige `MDT02 - 2ª cobertura`. Coge la variante de tu huso UTM: en el oeste de Asturias, el 29; en el este, el 30. Compara el tamaño de cada fichero con el catálogo.

Fuera de España, el modelo del relieve lo da el servicio cartográfico nacional. Si no lo hay, existe el modelo mundial abierto Copernicus DEM, con un paso de 30 m [4]. Pero recuerda: es un modelo de superficies, y en un bosque mide las copas de los árboles, no el suelo.

## Tres ejercicios

1. Con la tabla del paso 1, busca las coordenadas del centro de la celda de la fila 4, columna 4, y su altitud.

   :::{dropdown} Respuesta
   X = 688471 + 2 · (4 − 1) + 1 = 688478; y = 4801957 − 2 · (4 − 1) − 1 = 4801950. Altitud: 844,63 m.
   :::

2. (Sobre los husos UTM.) Oviedo está a 5,85° de longitud oeste. ¿Qué variante de las hojas del MDT02 cogerías para trabajar alrededor de Oviedo? Usa la fórmula del número de huso: `zone = floor((lon + 180) / 6) + 1`.

   :::{dropdown} Respuesta
   `floor((-5.85 + 180) / 6) + 1 = floor(29.025) + 1 = 30`. Huso 30; por tanto, la variante `ETRS89-HU30`.
   :::

3. (Sobre la huella del fichero, como con la base de EFFIS.) Calcula la suma de comprobación de la hoja `MDT02-ETRS89-HU29-0026-4-COB2.tif` y compárala con la nuestra.

   :::{dropdown} Respuesta
   La nuestra empieza por `01500d2cea70674d`. Si la tuya es la misma, tienes el mismo fichero, byte a byte. Si es distinta, el CNIG ha publicado una versión nueva de la hoja: compara el tamaño con el catálogo y anota tu suma en `log.txt`.
   :::

## Lo que ya sabemos hacer

- Leer un ráster como una malla de mediciones (celda, valor, origen, paso, sistema de coordenadas, NoData) y encontrar el centro de cualquier celda.
- Elegir un modelo del relieve según la tarea: terreno o superficie, paso de malla, cobertura, variante en metros.
- Buscar datos en el catálogo del CNIG con nuestro propio perímetro y coger todas las hojas necesarias, ni una de más.
- Comprobar por el número de bytes que un fichero se ha descargado entero.
- Abrir un ráster en QGIS y leer el valor de una celda.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `effis_294223_wgs84.geojson`: el perímetro de la zona quemada en `EPSG:4326`, para buscar en catálogos | `bustantigo/work/` |
| las cuatro hojas `MDT02-ETRS89-HU29-0026-3-COB2.tif`, `…-0026-4-…`, `…-0050-1-…`, `…-0050-2-…` | `bustantigo/data/mdt02_<date>/` |
| el proyecto con las cuatro hojas bajo la zona quemada | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [GI]: QGIS Documentation. A Gentle Introduction to GIS, 6. Raster Data (6.1 Overview, 6.3 Georeferencing, 6.5 Spatial Resolution). <https://docs.qgis.org/latest/en/docs/gentle_gis_introduction/raster_data.html> — consultado el 8 de diciembre de 2026.

1. CNIG. Centro de Descargas. MDT02 – 2ª cobertura: descripción, sistema de coordenadas, unidad de distribución, licencia y leyenda. <https://centrodedescargas.cnig.es/CentroDescargas/modelo-digital-terreno-mdt02-segunda-cobertura> — consultado el 8 de diciembre de 2026.
2. CNIG. Centro de Descargas. Modelos Digitales de Elevaciones: nubes de puntos LiDAR de las tres coberturas, modelos del terreno y de superficies, productos derivados. <https://centrodedescargas.cnig.es/CentroDescargas/modelos-digitales-elevaciones> — consultado el 8 de diciembre de 2026.
3. CNIG. Centro de Descargas. Buscar en mapa, `Cargar fichero`: formatos y sistema de coordenadas del fichero de búsqueda; búsqueda con el perímetro de la zona quemada: MDT02, 8 ficheros; MDT50 cm, 0 ficheros. <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> — consultado el 8 de diciembre de 2026.
4. Copernicus Data Space Ecosystem. Copernicus DEM — Global and European Digital Elevation Model. <https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM> — consultado el 8 de diciembre de 2026.
5. Plan de la investigación del proyecto, registrado antes de los cálculos: clases de orientación y de pendiente con el modelo del relieve MDT02. https://doi.org/10.17605/OSF.IO/7MDUA — registrado el 7 de diciembre de 2026.
