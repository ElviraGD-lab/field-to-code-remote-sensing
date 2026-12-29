---
title: "7.1 La altura de la vegetación con láser"
---

> **Ruta de la investigación.** Etapa 7 de 8: calendario de la vegetación. Conocemos el historial de fuego de cada lugar desde 1985 y el límite de la zona de estudio: un cuadrado de 10 × 10 km con 209 parches. Ahora hace falta la otra mitad de la respuesta: qué crece en esos parches. Hoy tomamos los mapas ya hechos de la altura de la vegetación de dos vuelos láser, los de 2012 y 2020–21, y comprobamos si se pueden comparar entre sí.

## Dónde estamos

De cada lugar de la zona tenemos anotado cuántas veces ardió y cuándo. Pero nuestra pregunta es qué hace el fuego con la ladera: si el matorral vuelve. Así que de cada lugar hay que saber si tiene matorral.

Un satélite con píxeles de 10–20 m distingue mal un arbusto de la hierba: lo vimos al mirar las curvas de reflectancia. El arbusto tiene otra propiedad que la hierba no tiene: la altura. La altura la mide un láser desde un avión.

La pregunta de la lección: **¿cómo mide un avión la altura de un arbusto, y se pueden poner juntos dos vuelos hechos con nueve años de diferencia?**

## Para qué sirve a la investigación

En el plan de la investigación, el matorral es la vegetación de 0,5 a 5 m de altura. Por debajo de medio metro está lo «bajo»: hierba, suelo desnudo o brotes jóvenes. De 5 m en adelante, los árboles [1].

Para responder en cuántos años vuelve el matorral después de un incendio, miraremos la parte de matorral en parches con distinto número de años desde el fuego. La altura sale de los tres vuelos láser del país: 2012, 2020–21 y 2024–26.

Los tres vuelos se hicieron con tres aparatos distintos. Si un aparato ve un arbusto y otro no, tomaremos la diferencia entre aparatos por crecimiento del matorral. Por eso, lo primero que hacemos con la altura no es leer respuestas, sino comprobar los propios vuelos.

## Qué tendremos al final

- Cuatro hojas del mapa ya hecho de la altura de la vegetación, MDSnV2,5, en la carpeta `data/mdsnv_<date>/`: dos hojas del primer vuelo y dos del segundo.
- `work/veg_height_2012.tif` y `work/veg_height_2021.tif`: la altura de la vegetación en nuestro cuadrado en dos fechas.
- `work/shrub_2012.tif` y `work/shrub_2021.tif`: los rásteres «matorral: sí o no».
- Dos números para cada vuelo: en qué parte del terreno del estudio el vuelo vio algo y qué parte del terreno es matorral.
- Los meses de los tres vuelos, apuntados en el diario.

Qué aprendemos: a leer un producto de vuelo láser y a comprobar si dos vuelos son comparables antes de buscar cambios entre ellos.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el proyecto tienen que estar dos capas de la lección sobre los parches y la zona: `square_10km`, el cuadrado de 10 × 10 km, y `land_10km`, el terreno del estudio, 5670,9 ha.
- El fichero `work/effis_294223_wgs84.geojson`: el contorno de la zona quemada en grados. Lo hicimos al descargar el modelo del relieve.
- Unos 700 MB de espacio en el disco.
- Una calculadora.
- Tiempo: dos horas; de ellas, unos veinte minutos de descarga.

## Investigación

### Cómo mide la altura el láser

Empecemos por lo más sencillo. El avión vuela sobre la ladera y envía hacia abajo destellos cortos de láser. El destello llega a la superficie, se refleja y vuelve. El aparato mide el tiempo del viaje. La velocidad de la luz se conoce, así que del tiempo sale la distancia. La posición del avión en cada instante también se conoce. Así cada destello da un punto con tres coordenadas: x, y y la altura sobre el mar.

Ese aparato se llama lídar (LiDAR, light detection and ranging). Ya lo conocemos: el modelo del relieve MDT02 está hecho con estos mismos puntos.

Ahora lo principal. El destello no es una aguja, sino una mancha de unas decenas de centímetros de ancho. Si hay un arbusto en el camino, una parte de la luz se refleja en las ramas y otra pasa entre ellas y llega al suelo. El aparato anota dos retornos: el primero, del arbusto; el último, del suelo.

Después, un programa reparte todos los puntos en clases: suelo; vegetación baja, media y alta; edificios. La altura de la vegetación en un lugar es una resta: la altura del punto de vegetación menos la altura del suelo que tiene debajo.

### El mapa ya hecho: MDSnV2,5

Para los dos primeros vuelos no hace falta calcular esa resta. El Instituto Geográfico Nacional (IGN) ya lo hizo y publicó el ráster MDSnV2,5 (modelo digital de superficies normalizado de vegetación). En cada celda de 2,5 × 2,5 m está anotada la altura de la vegetación sobre el terreno, en metros [2].

Hay una propiedad de este ráster que conviene entender desde el principio. Si en una celda no cayó ningún punto de vegetación, la celda lleva NoData, «sin dato». No es un cero. Quiere decir: en ese lugar el láser no encontró nada por encima del suelo. Puede haber dos razones:

- allí de verdad solo hay suelo, piedra o hierba baja;
- hay un arbusto, pero ningún destello dio en él, o el programa atribuyó sus puntos al suelo.

Con un solo ráster no se pueden distinguir las dos razones. Recordémoslo: más abajo será lo principal.

### Tres vuelos, tres aparatos

| | Primer vuelo | Segundo vuelo | Tercer vuelo |
|---|---|---|---|
| Puntos por metro cuadrado | 0,5 | 1 (sobre Asturias) | 5 |
| Error de altura, RMSE z | 0,2 m (Asturias) | 0,15 m (Asturias) | no más de 0,1 m (exigencia del vuelo) |
| Mapa ya hecho de la altura de la vegetación, MDSnV2,5 | lo tomamos en esta lección | lo tomamos en esta lección | en el plan, la altura la calculamos nosotros a partir de los puntos [1] |

Los números son de las páginas del proyecto PNOA-LiDAR [3]. Cuándo voló exactamente el avión sobre Asturias lo leeremos nosotros en el paso 4.

Miremos la segunda línea. Medio punto por metro cuadrado es un destello cada dos metros cuadrados. Un tojo de un metro de ancho puede quedar sin tocar en un vuelo así. Con un punto por metro, las probabilidades se doblan. Con cinco, son diez veces más.

De aquí sale la expectativa que apuntamos antes de calcular: **el primer vuelo tiene que ver menos vegetación baja que el segundo, aunque en la ladera no haya cambiado nada.** Cuánto menos, lo dirán los números.

### Qué vamos a calcular

Para cada uno de los dos vuelos, solo en el terreno del estudio (5670,9 ha):

1. En qué parte del terreno el ráster tiene valor, es decir, el láser encontró algo por encima del suelo.
2. Qué parte del terreno es matorral, de 0,5 a 5 m.

Si el primer número es parecido en los dos vuelos, los vuelos se pueden comparar directamente. Si es muy distinto, antes habrá que medir cuánto de esa diferencia viene del aparato. Es un trabajo aparte, y queda por delante.

### Qué nos puede engañar

- **NoData no es cero.** La altura media de las celdas con valor no dice nada de las celdas sin valor. Por eso no calculamos la altura media, sino partes de superficie.
- **Otro sistema de coordenadas.** Las hojas de MDSnV2,5 están en `EPSG:25829`; nuestro proyecto, en `EPSG:32629`. En nuestra zona se separan menos de un metro, y QGIS las superpone solo. No reproyectamos el ráster: su malla de 2,5 m será la malla de todos los cálculos siguientes [1].
- **La época del año.** En verano el helecho y la hierba están más altos que en invierno. Por eso apuntamos los meses de los vuelos antes de leer las alturas.

## Todo el camino de la lección en un relato

Primero, en pocas palabras, qué haremos y en qué orden. El orden es sencillo: descargar, cargarlo todo de una vez, comprobar y, solo después, trabajar.

1. **Descargamos** cuatro ficheros: dos hojas del primer vuelo y dos del segundo. Nuestro cuadrado cae en la unión de las hojas 0026 y 0050; por eso son dos hojas de cada vuelo.
2. **Cargamos** los cuatro ficheros en el proyecto de QGIS, uno a uno, y a cada capa le damos enseguida un nombre corto. Los ficheros tienen nombres largos y parecidos, y es fácil confundirlos. El nombre corto dice lo principal: qué vuelo y qué hoja.
3. **Comprobamos** las cuatro capas: leemos la ficha de cada una. Nos aseguramos de que tienen un mismo sistema de coordenadas, una misma malla y un mismo código para las celdas vacías.
4. **Averiguamos los meses de los vuelos** y los apuntamos en el diario, antes de leer las alturas.
5. **Unimos** las dos hojas del primer vuelo en una capa y después las dos hojas del segundo en otra.
6. **Recortamos** de cada una nuestro cuadrado de 10 × 10 km. Tenemos dos rásteres de altura de la vegetación: 2012 y 2020–21.
7. **Miramos** los dos rásteres en un mismo lugar.
8. **Hacemos** de cada ráster de altura un ráster «matorral: sí o no».
9. **Contamos**, en el terreno del estudio, cuántas celdas tienen valor y cuántas de ellas son matorral.
10. **Comparamos** los dos vuelos y decidimos qué se puede hacer con ellos.

Cómo se llaman las capas en esta lección:

| Nombre corto de la capa | Qué es |
|---|---|
| `h2012_0026` | primer vuelo (2012), hoja 0026 |
| `h2012_0050` | primer vuelo (2012), hoja 0050 |
| `h2021_0026` | segundo vuelo (2020–21), hoja 0026 |
| `h2021_0050` | segundo vuelo (2020–21), hoja 0050 |
| `mdsnv_2012` | las dos hojas del primer vuelo como una sola capa |
| `mdsnv_2021` | las dos hojas del segundo vuelo como una sola capa |
| `veg_height_2012` | altura de la vegetación en nuestro cuadrado, primer vuelo |
| `veg_height_2021` | altura de la vegetación en nuestro cuadrado, segundo vuelo |
| `shrub_2012` | matorral (1) o no matorral (0), primer vuelo |
| `shrub_2021` | matorral (1) o no matorral (0), segundo vuelo |

La letra `h` viene de height, altura. En el nombre del segundo vuelo pone 2021: es más corto. Recordamos que duró de noviembre de 2020 a julio de 2021.

## Cómo se hace

Todas las herramientas están en QGIS, en el panel `Processing Toolbox`. Si no se ve: menú `Processing` → `Toolbox`.

### Paso 1. Descargamos las cuatro hojas

**Qué hacemos y para qué.** Tomamos el mapa de la altura de la vegetación de la fuente original, el Centro de Descargas del CNIG. De allí ya tomamos el modelo del relieve, y el camino es el mismo: subimos a la página el contorno de la zona quemada, elegimos el producto y la página muestra las hojas que toca ese contorno. Solo que ahora los productos son dos: el primer vuelo y el segundo. De cada uno tomamos dos hojas: 0026 y 0050.

**Datos**

- **MDSnV2,5**: ráster de la altura de la vegetación sobre el terreno. Celda de 2,5 × 2,5 m, valores en metros. Lo hizo el IGN con los puntos del vuelo láser PNOA-LiDAR que el programa atribuyó a la vegetación [2].
- **De dónde:** Centro de Descargas del CNIG, dos productos: primera cobertura y segunda cobertura. Las direcciones de las páginas de los productos están en las fuentes [2].
- **Cuándo se descargó en el libro:** el 18 de diciembre de 2026.
- **La hoja** es una hoja del mapa MTN50. El número es el mismo que tenían las hojas del modelo del relieve: `0026` y `0050`.
- **Dónde está en nuestro disco:** `bustantigo/data/mdsnv_<date>/`, donde `<date>` es el día de la descarga, por ejemplo `mdsnv_2026-12-18`.
- **Licencia:** CC BY 4.0. Atribuciones: «MDSNV 2008-2015 CC-BY 4.0 scne.es» para la primera cobertura y «MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es» para la segunda.

Primero, el primer vuelo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | navegador | abrir <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> | la página de búsqueda por mapa; a la izquierda, el panel `Ámbito geográfico` |
| 2 | panel `Ámbito geográfico` | pulsar el icono con el rótulo `Cargar fichero` → `Examinar` → elegir el fichero `bustantigo/work/effis_294223_wgs84.geojson` | el nombre del fichero junto al botón; en el mapa, el contorno de la zona quemada |
| 3 | lista `Producto` | buscar la línea de la altura de la vegetación de la primera cobertura: lleva las palabras `Vegetación`, `MDSnV2,5` y `1ª cobertura`; elegirla | producto elegido |
| 4 | el mismo panel | pulsar `Ver en mapa` | bajo el mapa, la lista de ficheros |
| 5 | lista de ficheros, fila `NDSM-Vegetacion-ETRS89-H29-0026-COB1.tif`, columna `Descarga` | pulsar la flecha `Descargar` | se descarga un fichero de unos 161 MB |
| 6 | lista de ficheros, fila `NDSM-Vegetacion-ETRS89-H29-0050-COB1.tif`, columna `Descarga` | pulsar la flecha `Descargar` | se descarga un fichero de unos 141 MB |

Ahora, el segundo vuelo. El contorno de la zona quemada ya está subido; solo cambiamos el producto:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | lista `Producto` | buscar la línea de la altura de la vegetación de la segunda cobertura: las palabras `Vegetación` y `2ª cobertura`; elegirla | producto elegido |
| 2 | el mismo panel | pulsar `Ver en mapa` | bajo el mapa, una lista nueva de ficheros |
| 3 | lista de ficheros, fila `NDSM-VEGETACION-H29-0026-COB2.tif`, columna `Descarga` | pulsar la flecha `Descargar` | se descarga un fichero de unos 153 MB |
| 4 | lista de ficheros, fila `NDSM-VEGETACION-H29-0050-COB2.tif`, columna `Descarga` | pulsar la flecha `Descargar` | se descarga un fichero de unos 137 MB |

Y ponemos los ficheros en su sitio:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | Finder (Windows: Explorador; Linux: el gestor de archivos) | en la carpeta `bustantigo/data/`, crear la carpeta `mdsnv_<date>`, por ejemplo `mdsnv_2026-12-18` | una carpeta nueva y vacía |
| 2 | Finder | pasar a ella los cuatro ficheros descargados desde la carpeta de descargas | en la carpeta, cuatro ficheros `.tif` |

La página puede mostrar en la lista también hojas vecinas, por ejemplo la 0025 o la 0027. No nos hacen falta: nuestro cuadrado no llega a ellas. Si se han descargado, que se queden en la carpeta: al proyecto cargaremos solo cuatro ficheros, por su nombre.

Cómo se lee el nombre del fichero:

| Parte del nombre | Qué significa |
|---|---|
| `NDSM` | normalized digital surface model: altura sobre el terreno, no sobre el mar |
| `Vegetacion` | solo la vegetación |
| `ETRS89` | sistema de coordenadas (los nombres del segundo vuelo no llevan esta parte) |
| `H29` | huso UTM 29 |
| `0026`, `0050` | número de la hoja |
| `COB1`, `COB2` | primera o segunda cobertura, es decir, primer o segundo vuelo |

**Comprobación.** En la carpeta `data/mdsnv_<date>/` hay cuatro ficheros: dos terminan en `COB1.tif` y dos en `COB2.tif`; cada pareja tiene los números `0026` y `0050`.

**Qué vimos y qué significa.** El mapa de alturas llega por hojas, como el modelo del relieve. La diferencia principal entre los dos ficheros de una misma hoja son tres letras al final del nombre: `COB1` y `COB2`. Es fácil confundirlos. Por eso, en el paso siguiente cada capa recibirá un nombre corto en el que el vuelo va primero.

### Paso 2. Cargamos las cuatro hojas en el proyecto y les damos nombres cortos

**Qué hacemos y para qué.** Cargamos de una vez todo aquello con lo que vamos a trabajar en esta lección. Cargamos fichero a fichero: lo cargamos y enseguida cambiamos el nombre de la capa. Así sabemos con seguridad a qué fichero pertenece cada nombre.

Cambiar el nombre de la capa no toca el fichero. El fichero del disco conserva el nombre del CNIG, y así se puede cotejar con la fuente. El nombre corto vive solo en el proyecto de QGIS.

Primero preparamos el lugar de trabajo: en el proyecto ya hay muchas capas de las lecciones anteriores, y van a estorbar.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | QGIS | abrir el proyecto `bustantigo/project_qgis/bustantigo.qgz` | el proyecto abierto |
| 2 | menú `View` | `Hide All Layers` | el mapa vacío; todas las capas del panel `Layers`, sin marca; las capas siguen en su sitio |
| 3 | panel `Layers` | marcar dos capas: `square_10km` y `land_10km` | en el mapa, el cuadrado y el terreno del estudio |
| 4 | panel `Layers` | botón derecho en `square_10km` → `Zoom to Layer(s)` | el cuadrado a toda pantalla |

Primer fichero: primer vuelo, hoja 0026:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Layer` → `Add Layer` | `Add Raster Layer…` | la ventana `Data Source Manager` en la pestaña `Raster` |
| 2 | `Source Type` | está marcado `File`; dejarlo | |
| 3 | campo `Raster dataset(s)`, botón `…` | abrir la carpeta `bustantigo/data/mdsnv_<date>/` y elegir un solo fichero, `NDSM-Vegetacion-ETRS89-H29-0026-COB1.tif` → `Open` | en el campo, la ruta a ese fichero |
| 4 | ventana | `Add` y después `Close` | en el panel `Layers`, una capa nueva: `NDSM-Vegetacion-ETRS89-H29-0026-COB1` |
| 5 | panel `Layers` | botón derecho en esa capa → `Rename Layer`, escribir `h2012_0026`, `Return` (Windows y Linux: `Enter`) | la capa se llama `h2012_0026` |

Segundo fichero: primer vuelo, hoja 0050:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Layer` → `Add Layer` | `Add Raster Layer…` | la ventana `Data Source Manager` en la pestaña `Raster` |
| 2 | `Source Type` | está marcado `File`; dejarlo | |
| 3 | campo `Raster dataset(s)`, botón `…` | en la misma carpeta, elegir un solo fichero, `NDSM-Vegetacion-ETRS89-H29-0050-COB1.tif` → `Open` | en el campo, la ruta a ese fichero |
| 4 | ventana | `Add` y después `Close` | en el panel `Layers`, una capa nueva: `NDSM-Vegetacion-ETRS89-H29-0050-COB1` |
| 5 | panel `Layers` | botón derecho en esa capa → `Rename Layer`, escribir `h2012_0050`, `Return` | la capa se llama `h2012_0050` |

Tercer fichero: segundo vuelo, hoja 0026:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Layer` → `Add Layer` | `Add Raster Layer…` | la ventana `Data Source Manager` en la pestaña `Raster` |
| 2 | `Source Type` | está marcado `File`; dejarlo | |
| 3 | campo `Raster dataset(s)`, botón `…` | en la misma carpeta, elegir un solo fichero, `NDSM-VEGETACION-H29-0026-COB2.tif` → `Open` | en el campo, la ruta a ese fichero |
| 4 | ventana | `Add` y después `Close` | en el panel `Layers`, una capa nueva: `NDSM-VEGETACION-H29-0026-COB2` |
| 5 | panel `Layers` | botón derecho en esa capa → `Rename Layer`, escribir `h2021_0026`, `Return` | la capa se llama `h2021_0026` |

Cuarto fichero: segundo vuelo, hoja 0050:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Layer` → `Add Layer` | `Add Raster Layer…` | la ventana `Data Source Manager` en la pestaña `Raster` |
| 2 | `Source Type` | está marcado `File`; dejarlo | |
| 3 | campo `Raster dataset(s)`, botón `…` | en la misma carpeta, elegir un solo fichero, `NDSM-VEGETACION-H29-0050-COB2.tif` → `Open` | en el campo, la ruta a ese fichero |
| 4 | ventana | `Add` y después `Close` | en el panel `Layers`, una capa nueva: `NDSM-VEGETACION-H29-0050-COB2` |
| 5 | panel `Layers` | botón derecho en esa capa → `Rename Layer`, escribir `h2021_0050`, `Return` | la capa se llama `h2021_0050` |

El resultado del paso en una tabla; con ella es cómodo cotejar:

| Fichero en `data/mdsnv_<date>/` | Nombre de la capa en el proyecto |
|---|---|
| `NDSM-Vegetacion-ETRS89-H29-0026-COB1.tif` | `h2012_0026` |
| `NDSM-Vegetacion-ETRS89-H29-0050-COB1.tif` | `h2012_0050` |
| `NDSM-VEGETACION-H29-0026-COB2.tif` | `h2021_0026` |
| `NDSM-VEGETACION-H29-0050-COB2.tif` | `h2021_0050` |

Y guardamos el proyecto: menú `Project` → `Save`.

**Comprobación.** Llevamos el ratón a la capa `h2012_0026` en el panel `Layers` y lo dejamos quieto un segundo. Aparece un rótulo con la ruta del fichero: tiene que terminar en `0026-COB1.tif`. Comprobamos igual las otras tres capas: `h2012_0050`, `0050-COB1.tif`; `h2021_0026`, `0026-COB2.tif`; `h2021_0050`, `0050-COB2.tif`.

**Qué vimos y qué significa.** En el mapa hay cuatro imágenes grises con motas blancas. Las hojas 0026 quedan al norte; las 0050, al sur, y nuestro cuadrado cae en las dos. Las hojas de un vuelo quedan exactamente sobre las del otro: la capa de arriba tapa la de abajo. Para ver la de abajo, quitamos la marca de la de arriba.

Lo gris y lo blanco es la altura: cuanto más claro, más alta la vegetación. Los lugares sin color, donde se ve el fondo, son celdas vacías, NoData.

![Figura 1. Cuatro hojas de MDSnV2,5 en el proyecto con los nombres cortos h2012_0026, h2012_0050, h2021_0026, h2021_0050; el contorno azul es la zona quemada de 2026.](../../images/ch07-01-01-four-sheets.jpg)

*Figura 1. Las cuatro hojas en el proyecto. Las hojas 0026, al norte; las 0050, al sur; la zona quemada queda junto a su unión. Captura de pantalla de la autora, QGIS. Datos: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 3. Comprobamos las cuatro hojas: la ficha

**Qué hacemos y para qué.** Antes de calcular nada, leemos qué hay en cada fichero. Necesitamos cuatro cosas:

- **el sistema de coordenadas**: si es el mismo en las cuatro hojas;
- **el tamaño de la celda**: si la malla es la misma;
- **los límites de la hoja**: si de verdad el cuadrado cae en las dos hojas;
- **el código de las celdas vacías**: con qué número está anotado «sin dato».

Si una sola de las cuatro cosas es distinta en los dos vuelos, no se pueden comparar celda a celda, y hay que saberlo ahora y no al final.

Leemos la ficha de la primera capa:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `h2012_0026` → `Properties…` | la ventana `Layer Properties` |
| 2 | ventana, lista de la izquierda | pestaña `Information` | la ficha de la capa |
| 3 | apartado `Coordinate Reference System (CRS)` | leer la línea `Name` | `EPSG:25829 - ETRS89 / UTM zone 29N` |
| 4 | apartado `Information from provider` | leer `Extent` | `673426.2500000000000000,4800011.2500000000000000 : 701033.7500000000000000,4819378.7500000000000000` |
| 5 | el mismo apartado | leer `Width` y `Height` | `11043` y `7747` |
| 6 | el mismo apartado | leer `Data type` | `Float32 - Thirty two bit floating point` |
| 7 | el mismo apartado | leer `Pixel Size` | `2.5,-2.5` |
| 8 | ventana, lista de la izquierda | pestaña `Transparency`; apartado `NoData Value`, línea `Use original source NoData value` | junto a la casilla, el número `-32767` |
| 9 | ventana | `Cancel` | la ventana cerrada, sin cambiar nada |

Hacemos lo mismo con las otras tres capas: `h2012_0050`, `h2021_0026`, `h2021_0050`. Esto es lo que tiene que haber en cada una:

| Capa | Sistema | `Width` × `Height` | `Pixel Size` | `Extent`: oeste, sur : este, norte | NoData |
|---|---|---|---|---|---|
| `h2012_0026` | `EPSG:25829` | 11043 × 7747 | `2.5,-2.5` | 673426.25, 4800011.25 : 701033.75, 4819378.75 | −32767 |
| `h2012_0050` | `EPSG:25829` | 11073 × 7747 | `2.5,-2.5` | 673901.25, 4781501.25 : 701583.75, 4800868.75 | −32767 |
| `h2021_0026` | `EPSG:25829` | 11043 × 7747 | `2.5,-2.5` | 673426.25, 4800011.25 : 701033.75, 4819378.75 | −32767 |
| `h2021_0050` | `EPSG:25829` | 11073 × 7747 | `2.5,-2.5` | 673901.25, 4781501.25 : 701583.75, 4800868.75 | −32767 |

Qué significan estas líneas:

- **`EPSG:25829`**: el sistema `ETRS89 / UTM zone 29N`. Son metros en el mismo huso 29 que nuestro proyecto (`EPSG:32629`). En nuestra zona los dos sistemas se separan menos de un metro, y QGIS superpone las capas en la pantalla él solo.
- **`Width` y `Height`**: cuántas columnas y filas de celdas tiene la hoja.
- **`Pixel Size` `2.5,-2.5`**: celda de 2,5 m por 2,5 m. El signo menos del segundo número solo indica que las filas se cuentan de arriba abajo, de norte a sur.
- **`Extent`**: los bordes de la hoja: primero el oeste y el sur; después de los dos puntos, el este y el norte.
- **`Float32`**: números con decimales: la altura está anotada con fracciones de metro.
- **`-32767`**: con este número están marcadas las celdas sin dato. QGIS lo sabe y no las dibuja.

**Comprobación con cuentas.** Comprobamos que la anchura de la hoja cuadra con sus bordes. Tomamos `h2012_0026`: borde oeste, 673426,25; columnas, 11043; celda, 2,5 m.

673426,25 + 11043 × 2,5 = 673426,25 + 27607,5 = 701033,75.

Es el borde este de `Extent`. Cuadra.

Ahora comprobamos para qué queremos dos hojas. El centro de la zona quemada está en y = 4801954. El cuadrado se aleja del centro 5 km hacia arriba y hacia abajo: de y = 4796954 a y = 4806954. El borde sur de la hoja 0026 está en y = 4800011. Queda por encima del lado inferior del cuadrado. Así que la parte de abajo del cuadrado, de 4796954 a 4800011, no cae en la hoja 0026: está en la hoja 0050.

**Qué vimos y qué significa.** En los dos vuelos coincide todo: el sistema, la malla, los bordes de las hojas y el código de las celdas vacías. La hoja 0026 del primer vuelo cae sobre la hoja 0026 del segundo celda a celda. Es una buena noticia: para comparar los dos vuelos no habrá que recalcular los rásteres a una malla común.

Las hojas 0026 y 0050 se solapan un poco: el borde norte de la hoja 0050 (4800868,75) queda por encima del borde sur de la hoja 0026 (4800011,25). Es el margen habitual en la unión y no nos estorba.

### Paso 4. Cuándo voló el avión

**Qué hacemos y para qué.** Averiguamos en qué meses se hicieron los tres vuelos sobre Asturias y lo apuntamos antes de leer las alturas. Hay dos razones. La primera: de la fecha depende qué incendios «vio» ya el vuelo y cuáles ocurrieron después. La segunda: en verano la hierba y el helecho están más altos que en invierno, y comparar un vuelo de verano con uno de invierno pide cuidado.

Lo apuntamos antes de leer las alturas para que después no se pueda ajustar la fecha al resultado. Así lo hemos hecho con cada regla de esta investigación.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | navegador | abrir <https://pnoa.ign.es/web/portal/pnoa-lidar/primera-cobertura> | la página de la primera cobertura |
| 2 | tabla `Información detallada de lotes` | buscar la fila `AST`, `Asturias` | `Fecha inicio vuelo` — `may-12`; `Fecha fin vuelo` — `oct-12`; `Densidad (p/m2)` — `0,5`; `RMSE z (m)` — `0,2` |
| 3 | navegador | abrir <https://pnoa.ign.es/web/portal/pnoa-lidar/segunda-cobertura> | la página de la segunda cobertura |
| 4 | tabla `Información detallada de lotes` | buscar la fila `AST` | `Fecha inicio vuelo`: noviembre de 2020; `Fecha fin vuelo`: julio de 2021; densidad, 1 punto por m²; `RMSE z`: 0,15 m |
| 5 | navegador | abrir <https://pnoa.ign.es/web/portal/pnoa-lidar/tercera-cobertura> | la página de la tercera cobertura |
| 6 | la tabla de la página | buscar la fila `Principado de Asturias` | `Fecha inicio vuelo` — `may-24`; `Fecha fin vuelo` — `feb-26` |

Las tres páginas se abren también desde la página general del proyecto, <https://pnoa.ign.es/pnoa-lidar/estado-del-proyecto>, con los enlaces `PRIMERA COBERTURA`, `SEGUNDA COBERTURA`, `TERCERA COBERTURA`. Si el enlace de allí no funciona, tomamos la dirección directa de la tabla.

En la tabla de la primera cobertura los meses están escritos en corto: `may-12` es mayo de 2012; `oct-12`, octubre de 2012.

Ahora, el diario:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | Finder | abrir el fichero `bustantigo/log.txt` en un editor de texto | el diario del proyecto |
| 2 | final del fichero | añadir el bloque que está más abajo; en lugar de `<date>`, poner la fecha de hoy | una anotación nueva |
| 3 | editor | guardar el fichero | |

```
## Laser surveys over Asturias: flight months — <date>
- source: pnoa.ign.es, PNOA-LiDAR, pages of the first, second and third coverage
- first coverage: May-October 2012, 0.5 points per m2, RMSE z 0.2 m
- second coverage: November 2020 - July 2021, 1 point per m2, RMSE z 0.15 m
- third coverage: May 2024 - February 2026, 5 points per m2
- the months are written before any vegetation height is read
```

**Qué vimos y qué significa.** El primer vuelo es de la mitad templada de 2012. El segundo pasó por el invierno, de noviembre de 2020 a julio de 2021. En qué mes exacto se volaron nuestras hojas, la página no lo dice. Por eso al segundo vuelo lo llamamos «2020–21» y no sacamos conclusiones que dependan del mes. El tercer vuelo terminó en febrero de 2026, antes del incendio de abril de 2026. Así que los tres vuelos vieron nuestra ladera antes del último fuego.

### Paso 5. Unimos las dos hojas de cada vuelo en una capa

**Qué hacemos y para qué.** Nuestro cuadrado cae en dos hojas. Trabajar con dos trozos es incómodo: habría que lanzar cada herramienta dos veces y después coser los resultados. Por eso unimos las dos hojas de un mismo vuelo en una capa.

Los ficheros no se pegan. La herramienta `Build virtual raster` hace un pequeño fichero de texto, `.vrt`: un índice. En él está anotado dónde están las hojas y cómo se colocan. QGIS lee el índice como un solo ráster sin costuras. Así lo hicimos con las cuatro hojas del modelo del relieve.

Habrá dos índices: uno para el primer vuelo y otro para el segundo. No se pueden mezclar hojas de vuelos distintos en una misma capa: lo que queremos es compararlos.

Primer vuelo: `h2012_0026` y `h2012_0050`.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `virtual`; en el grupo `GDAL` → `Raster miscellaneous`, doble clic en `Build virtual raster` | la ventana `Build Virtual Raster` |
| 2 | `Input layers`, botón `…` a la derecha | en la lista, marcar `h2012_0026` y `h2012_0050`, y solo esas → `OK` | en el campo pone `2 input(s) selected` |
| 3 | `Resolution` | dejar `Average` | las dos hojas tienen celdas de 2,5 m; la media son los mismos 2,5 m |
| 4 | `Place each input file into a separate band` | quitar la marca, si está puesta | las hojas quedan una junto a otra en una sola banda, y no en dos bandas una sobre otra |
| 5 | `Allow projection difference` | sin marca; dejarlo | las dos hojas están en el mismo sistema |
| 6 | `Virtual`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `mdsnv_2012`, tipo `VRT files (*.vrt)` → `Save` | en el campo, la ruta a `work/mdsnv_2012.vrt` |
| 7 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `mdsnv_2012` |

Segundo vuelo: `h2021_0026` y `h2021_0050`.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | doble clic en `Build virtual raster` | la ventana `Build Virtual Raster` |
| 2 | `Input layers`, botón `…` a la derecha | en la lista, marcar `h2021_0026` y `h2021_0050`, y solo esas → `OK` | en el campo pone `2 input(s) selected` |
| 3 | `Resolution` | dejar `Average` | |
| 4 | `Place each input file into a separate band` | quitar la marca, si está puesta | |
| 5 | `Allow projection difference` | sin marca; dejarlo | |
| 6 | `Virtual`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `mdsnv_2021`, tipo `VRT files (*.vrt)` → `Save` | en el campo, la ruta a `work/mdsnv_2021.vrt` |
| 7 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `mdsnv_2021` |

Las cuatro capas de las hojas ya no hacen falta en el mapa. No las quitamos del proyecto; solo las apagamos:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | quitar la marca de `h2012_0026`, `h2012_0050`, `h2021_0026`, `h2021_0050` | las hojas no se dibujan; las capas siguen en el proyecto |

**Comprobación.** Botón derecho en `mdsnv_2012` → `Properties…` → pestaña `Information`: `Width`, `11263`; `Height`, `15151`; `Pixel Size`, `2.5,-2.5`. `Cancel`. En `mdsnv_2021`, los mismos números.

Comprobamos la anchura con cuentas. El borde más al oeste de las dos hojas es 673426,25 (hoja 0026). El más al este, 701583,75 (hoja 0050). Entre ellos hay 701583,75 − 673426,25 = 28157,5 m. Dividimos por la celda: 28157,5 / 2,5 = 11263 columnas. Cuadra.

**Qué vimos y qué significa.** Dos capas; cada una cubre las dos hojas sin costura. El índice pesa unos pocos kilobytes: los datos siguen en los cuatro ficheros de `data/`. Por eso los ficheros de las hojas no se pueden mover ni cambiar de nombre: el índice dejaría de encontrarlos.

![Figura 2. La capa mdsnv_2012: las dos hojas del primer vuelo como una sola capa.](../../images/ch07-01-02-mdsnv-2012.jpg)

*Figura 2. El primer vuelo, dos hojas en una capa. Captura de pantalla de la autora, QGIS. Datos: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

![Figura 3. La capa mdsnv_2021: las dos hojas del segundo vuelo como una sola capa.](../../images/ch07-01-03-mdsnv-2021.jpg)

*Figura 3. El segundo vuelo, dos hojas en una capa. No hay costura entre las hojas. Captura de pantalla de la autora, QGIS. Datos: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 6. Recortamos el cuadrado

**Qué hacemos y para qué.** Las dos hojas juntas son una franja de 28 km de ancho y 38 km de alto. Nos hace falta solo nuestro cuadrado de 10 × 10 km. Lo recortamos con la herramienta `Clip raster by mask layer`: deja del ráster lo que queda dentro de un polígono que hace de máscara. La máscara es la capa `square_10km`.

El resultado lo guardamos en un fichero GeoTIFF de verdad, no en una capa temporal: en estos dos rásteres se apoya toda la investigación de la altura que viene después.

Aquí hay tres parámetros importantes, y esta es la razón:

- **`Source CRS` y `Target CRS` los dejamos vacíos.** Así la herramienta no pasa el ráster a otro sistema: sigue en `EPSG:25829`, con celdas de 2,5 m. La herramienta empieza la malla nueva en el borde del cuadrado, en líneas múltiplos de 2,5 m. Las líneas de las hojas pasan a 1,25 m de ellas, así que cada celda nueva recibe el valor de la celda más cercana de la hoja: los valores se desplazan como mucho media celda. Los dos vuelos se desplazan igual. Esta malla será la de todos nuestros cálculos de altura [1].
- **`Keep resolution of input raster`: marcamos la casilla.** Si no, la herramienta puede recalcular el tamaño de la celda a su manera.
- **NoData no lo tocamos.** Las celdas vacías seguirán vacías, con el mismo código, −32767.

Primer vuelo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `clip raster`; en el grupo `GDAL` → `Raster extraction`, doble clic en `Clip raster by mask layer` | la ventana `Clip Raster by Mask Layer` |
| 2 | `Input layer` | elegir `mdsnv_2012` | |
| 3 | `Mask layer` | elegir `square_10km` | |
| 4 | `Source CRS` | dejarlo vacío | |
| 5 | `Target CRS` | dejarlo vacío | |
| 6 | `Assign a specified NoData value to output bands` | dejar `Not set` | |
| 7 | `Match the extent of the clipped raster to the extent of the mask layer` | está marcado; dejarlo | el ráster tendrá el tamaño del cuadrado |
| 8 | `Keep resolution of input raster` | marcar la casilla | la celda seguirá siendo de 2,5 m |
| 9 | `Clipped (mask)`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `veg_height_2012`, tipo `TIF files (*.tif)` → `Save` | en el campo, la ruta a `work/veg_height_2012.tif` |
| 10 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `veg_height_2012` |

Segundo vuelo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | doble clic en `Clip raster by mask layer` | la ventana `Clip Raster by Mask Layer` |
| 2 | `Input layer` | elegir `mdsnv_2021` | |
| 3 | `Mask layer` | elegir `square_10km` | |
| 4 | `Source CRS` | dejarlo vacío | |
| 5 | `Target CRS` | dejarlo vacío | |
| 6 | `Assign a specified NoData value to output bands` | dejar `Not set` | |
| 7 | `Match the extent of the clipped raster to the extent of the mask layer` | está marcado; dejarlo | |
| 8 | `Keep resolution of input raster` | marcar la casilla | |
| 9 | `Clipped (mask)`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `veg_height_2021`, tipo `TIF files (*.tif)` → `Save` | en el campo, la ruta a `work/veg_height_2021.tif` |
| 10 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `veg_height_2021` |

Apagamos en el mapa los dos índices; ya han hecho su trabajo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | quitar la marca de `mdsnv_2012` y `mdsnv_2021` | en el mapa quedan `veg_height_2012`, `veg_height_2021`, `square_10km`, `land_10km` |
| 2 | menú `Project` | `Save` | proyecto guardado |

**Comprobación.** Botón derecho en `veg_height_2012` → `Properties…` → pestaña `Information`: `Width`, `4001`; `Height`, `4001`; `Pixel Size`, `2.5,-2.5`; sistema, `EPSG:25829`. `Cancel`. En `veg_height_2021`, lo mismo.

De dónde sale 4001: el lado del cuadrado mide 10 000 m; la celda, 2,5 m; 10 000 / 2,5 = 4000. Pero los lados del cuadrado no coinciden con las líneas de la malla y cortan las celdas del borde. La celda cortada se queda entera en el ráster, y por eso en cada lado sale una celda más: 4001.

**Qué vimos y qué significa.** Dos rásteres del mismo tamaño en la misma malla. La celda del primero cae exactamente sobre la celda del segundo. Esa es la condición de una comparación honrada: el mismo lugar, la misma celda, dos fechas.

![Figura 4. La capa veg_height_2012: el cuadrado de 10 × 10 km; valores solo en manchas; alrededor de la zona quemada, vacío.](../../images/ch07-01-04-veg-height-2012.jpg)

*Figura 4. La altura de la vegetación en el cuadrado, primer vuelo. Donde se ve el mapa de fondo no hay valores. Captura de pantalla de la autora, QGIS. Datos: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

![Figura 5. La capa veg_height_2021: el mismo cuadrado; valores casi en todas partes.](../../images/ch07-01-05-veg-height-2021.jpg)

*Figura 5. La altura de la vegetación en el cuadrado, segundo vuelo. El mismo cuadrado, la misma malla, y una imagen muy distinta. Captura de pantalla de la autora, QGIS. Datos: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 7. Miramos con los ojos

**Qué hacemos y para qué.** Antes de contar, miramos los dos vuelos en un mismo lugar. El ojo suele ver lo principal antes que el número, y el número dirá después cuánta razón tenía el ojo.

Miramos en dos puntos. El primero está en la ladera, a un kilómetro al oeste del centro de la zona quemada. El segundo es el propio centro de la zona quemada de 2026, que conocemos de las lecciones anteriores.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | arrastrar `veg_height_2021` por encima de `veg_height_2012`; las dos, por encima de `land_10km` | arriba, el segundo vuelo; debajo, el primero |
| 2 | línea inferior de la ventana de QGIS, campo `Coordinate` | borrar lo que haya, escribir `687410,4802490`, `Return` | el mapa se centra en ese punto |
| 3 | línea inferior, campo `Scale` | escribir `1:5000`, `Return` | se ven las celdas una a una |
| 4 | panel `Layers` | quitar y poner varias veces la marca de `veg_height_2021` | bajo el segundo vuelo se ve el primero; comparamos las imágenes |
| 5 | barra de herramientas | activar `Identify Features` (el icono con la flecha y la letra «i») | |
| 6 | panel `Layers` | clic en `veg_height_2012` para que quede seleccionada; después, clic en el centro del mapa | en el panel `Identify Results`: `Band 1`, `2.075` |
| 7 | panel `Layers` | clic en `veg_height_2021`; después, clic en el centro del mapa | `Band 1` — `3.225` |
| 8 | campo `Coordinate` | escribir `688474,4801954`, `Return` | el punto junto al centro de la zona quemada de 2026 |
| 9 | panel `Layers` | clic en `veg_height_2012`; después, clic en el centro del mapa | `Band 1` — `no data` |
| 10 | panel `Layers` | clic en `veg_height_2021`; después, clic en el centro del mapa | `Band 1` — `no data` |

Si el clic en el centro del mapa ha caído fuera y el número es otro, ponemos `1:1000` en el campo `Scale` y hacemos clic otra vez: a escala grande es más fácil acertar en la celda.

**Qué vimos y qué significa.** Las imágenes son distintas a primera vista. En la capa de 2012 los valores están en manchas sueltas, y entre ellas, vacío. En la capa de 2020–21 hay muchas más manchas, y en algunos sitios se juntan.

En el primer punto la vegetación medía 2,1 m y pasó a 3,2 m: un metro más en nueve años. Para un arbusto o un árbol joven es verosímil.

En el segundo punto, ninguno de los dos vuelos encontró nada por encima del suelo. Qué había allí de verdad —suelo desnudo, hierba o un arbusto bajo en el que no dio el láser— no se puede decir con estos rásteres. Recordemos este punto: muestra que «vacío» es la respuesta más frecuente y la menos clara.

![Figura 6. Las capas veg_height_2021 y veg_height_2012 sobre land_10km: lo verde es el terreno del estudio allí donde el vuelo no tiene valor.](../../images/ch07-01-06-both-on-land.jpg)

*Figura 6. Los dos vuelos sobre el terreno del estudio. Lo verde es el terreno del estudio, que se ve a través de las celdas vacías. Captura de pantalla de la autora, QGIS. Datos: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 8. El ráster «matorral: sí o no»

**Qué hacemos y para qué.** Pasamos la altura a la respuesta a la pregunta «¿es matorral?». La regla del plan de la investigación: matorral es de 0,5 m a menos de 5 m [1].

Escribimos esa regla en la calculadora ráster. Ya sabemos cómo funciona: una comparación da 1 si la condición se cumple y 0 si no. `AND` exige que las dos condiciones se cumplan a la vez.

Comprobamos la regla a mano con tres alturas:

| Altura | ¿No menos de 0,5? | ¿Menos de 5? | Resultado | Qué es |
|---|---|---|---|---|
| 2,075 m | sí, 1 | sí, 1 | 1 | matorral |
| 0,3 m | no, 0 | sí, 1 | 0 | bajo |
| 12 m | sí, 1 | no, 0 | 0 | árbol |

¿Y la celda vacía? No hay nada que comparar, y la calculadora la deja vacía. Es lo que queremos. En el ráster nuevo habrá tres tipos de celdas:

- **1**: el láser encontró vegetación, y es matorral;
- **0**: el láser encontró vegetación, pero mide menos de medio metro o cinco metros o más;
- **vacía**: el láser no encontró nada por encima del suelo.

Primer vuelo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `raster calculator`; en el grupo `Raster analysis`, doble clic en `Raster calculator` | la ventana `Raster calculator` |
| 2 | `Input layers`, botón `…` a la derecha | marcar solo `veg_height_2012` → `OK` | una capa elegida |
| 3 | `Expression` | escribir `("veg_height_2012@1" >= 0.5) AND ("veg_height_2012@1" < 5)` | `@1` es la primera y única banda de la capa |
| 4 | `Calculated`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `shrub_2012`, tipo `TIF files (*.tif)` → `Save` | en el campo, la ruta a `work/shrub_2012.tif` |
| 5 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `shrub_2012` |

Segundo vuelo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | doble clic en `Raster calculator` | la ventana `Raster calculator` |
| 2 | `Input layers`, botón `…` a la derecha | marcar solo `veg_height_2021` → `OK` | una capa elegida |
| 3 | `Expression` | escribir `("veg_height_2021@1" >= 0.5) AND ("veg_height_2021@1" < 5)` | |
| 4 | `Calculated`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `shrub_2021`, tipo `TIF files (*.tif)` → `Save` | en el campo, la ruta a `work/shrub_2021.tif` |
| 5 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `shrub_2021` |

**Comprobación.** Volvemos al primer punto: en el campo `Coordinate` escribimos `687410,4802490`, `Return`. `Identify Features`, seleccionamos la capa `shrub_2012` y hacemos clic en el centro del mapa: `Band 1`, `1`. La altura allí es 2,075 m; es matorral: la regla ha funcionado. En la capa `shrub_2021`, en el mismo sitio: `1` (altura, 3,225 m). En el centro de la zona quemada, `688474,4801954`, en las dos capas: `no data`.

**Qué vimos y qué significa.** Cada ráster tiene ahora dos colores y huecos: lo blanco es matorral; lo negro, vegetación de otra altura; lo transparente, lugares donde el láser no encontró nada. Así la superficie se calcula sumando: tantos unos, tantas celdas de matorral.

Miramos los dos rásteres sobre el terreno del estudio. Encendemos `shrub_2012` y, debajo, `land_10km`; después, en lugar de `shrub_2012`, encendemos `shrub_2021`.

En el primer vuelo, lo blanco y lo negro están casi solo donde no hay terreno del estudio, es decir, donde el mapa forestal muestra bosque. La franja negra a lo largo del borde este de la zona quemada es justo una de esas franjas de bosque. Y todo el terreno abierto, dentro del contorno de la zona quemada de 2026 y alrededor, está casi limpio: a través del ráster se ve la capa verde `land_10km`.

Es fácil leerlo así: «en 2012 no crecía nada en el terreno abierto, y en el bosque crecía bien». Pero encendemos el segundo vuelo, y ese mismo terreno abierto está todo lleno de motas pequeñas, blancas y negras, también dentro del contorno de la zona quemada. Puede haber dos explicaciones. O en nueve años todo el terreno abierto se cubrió de vegetación. O el primer aparato sencillamente no veía la vegetación baja del terreno abierto, y el bosque sí. Con los ojos no se distinguen. Hacen falta números; los calculamos en el paso siguiente.

![Figura 7. La capa shrub_2012 sobre land_10km: lo blanco y lo negro, casi solo fuera del terreno del estudio; dentro del contorno de la zona quemada y alrededor, vacío.](../../images/ch07-01-07-shrub-2012.jpg)

*Figura 7. El matorral según el primer vuelo. Lo blanco es matorral; lo negro, vegetación de otra altura; lo verde, el terreno del estudio sin valores. El terreno abierto está casi vacío. Captura de pantalla de la autora, QGIS. Datos: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

![Figura 8. La capa shrub_2021 sobre land_10km: el terreno abierto lleno de motas pequeñas, blancas y negras, también dentro del contorno de la zona quemada.](../../images/ch07-01-08-shrub-2021.jpg)

*Figura 8. El matorral según el segundo vuelo. El mismo terreno abierto está ahora todo lleno de valores. Captura de pantalla de la autora, QGIS. Datos: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 9. Contamos en el terreno del estudio

**Qué hacemos y para qué.** No nos interesa todo el cuadrado, sino el terreno del estudio: la capa `land_10km`, 5670,9 ha. Es el terreno desarbolado de 400 a 1200 m dentro del cuadrado; lo delimitamos al elegir la zona.

La herramienta `Zonal statistics` calcula números del ráster dentro de cada polígono. Le pedimos dos cosas:

- **`Count`**: cuántas celdas con valor hay dentro del polígono. Las celdas vacías no las cuenta. Así que `Count` son las celdas donde el láser encontró algo por encima del suelo: los unos y los ceros juntos.
- **`Sum`**: la suma de los valores. En un ráster de ceros y unos, la suma es el número de unos, es decir, el número de celdas de matorral.

La herramienta no cambia la capa `land_10km`: hace una copia con dos columnas nuevas. En `land_10km` hay 34 polígonos, así que la copia tendrá 34 filas, cada una con su `Count` y su `Sum`. Sumarlas todas sabe hacerlo el panel `Statistics`.

Primer vuelo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `zonal`; en el grupo `Raster analysis`, doble clic en `Zonal statistics` | la ventana `Zonal statistics` |
| 2 | `Input layer` | elegir `land_10km` | las zonas son el terreno del estudio |
| 3 | `Raster layer` | elegir `shrub_2012` | |
| 4 | `Raster band` | dejar `Band 1` | |
| 5 | `Output column prefix` | borrar `_` y escribir `s12_` | las columnas nuevas se llamarán `s12_count` y `s12_sum` |
| 6 | `Statistics to calculate`, botón `…` | marcar solo `Count` y `Sum`; flecha `<` arriba de la lista | |
| 7 | `Zonal Statistics`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `land_shrub_2012`, tipo `GPKG files (*.gpkg)` → `Save` | en el campo, la ruta a `work/land_shrub_2012.gpkg` |
| 8 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `land_shrub_2012` |
| 9 | menú `View` → `Panels` | `Statistics` | panel `Statistics` |
| 10 | panel `Statistics`, lista de arriba | elegir la capa `land_shrub_2012` | |
| 11 | panel `Statistics`, lista de campos, debajo | elegir `s12_count` | |
| 12 | panel `Statistics`, línea `Sum` | leerlo y apuntarlo | `700004` |
| 13 | panel `Statistics`, lista de campos | elegir `s12_sum` | |
| 14 | panel `Statistics`, línea `Sum` | leerlo y apuntarlo | `555415` |

Segundo vuelo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | doble clic en `Zonal statistics` | la ventana `Zonal statistics` |
| 2 | `Input layer` | elegir `land_10km` | |
| 3 | `Raster layer` | elegir `shrub_2021` | |
| 4 | `Raster band` | dejar `Band 1` | |
| 5 | `Output column prefix` | borrar `_` y escribir `s21_` | columnas nuevas: `s21_count` y `s21_sum` |
| 6 | `Statistics to calculate`, botón `…` | marcar solo `Count` y `Sum`; flecha `<` arriba de la lista | |
| 7 | `Zonal Statistics`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `land_shrub_2021`, tipo `GPKG files (*.gpkg)` → `Save` | en el campo, la ruta a `work/land_shrub_2021.gpkg` |
| 8 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `land_shrub_2021` |
| 9 | panel `Statistics`, lista de arriba | elegir la capa `land_shrub_2021` | |
| 10 | panel `Statistics`, lista de campos | elegir `s21_count` | |
| 11 | panel `Statistics`, línea `Sum` | leerlo y apuntarlo | `5515673` |
| 12 | panel `Statistics`, lista de campos | elegir `s21_sum` | |
| 13 | panel `Statistics`, línea `Sum` | leerlo y apuntarlo | `1213898` |

Tenemos cuatro números:

| | 2012 | 2020–21 |
|---|---|---|
| celdas con valor (`Count`) | 700 004 | 5 515 673 |
| de ellas, matorral (`Sum`) | 555 415 | 1 213 898 |

**Comprobación.** El matorral es una parte de las celdas con valor, así que `Sum` no puede ser mayor que `Count`: 555 415 < 700 004 y 1 213 898 < 5 515 673. Cuadra.

**Qué vimos y qué significa.** Ya en el número de celdas se ve lo principal: el segundo vuelo encontró algo por encima del suelo casi ocho veces más a menudo que el primero. Para decirlo con exactitud, pasamos las celdas a hectáreas y a partes del terreno.

![Figura 9. La capa land_shrub_2012 sobre los rásteres shrub: los 34 polígonos del terreno del estudio, dentro de los cuales se cuentan las celdas.](../../images/ch07-01-09-land-shrub.jpg)

*Figura 9. Las zonas del recuento, los 34 polígonos del terreno del estudio, sobre los rásteres de matorral. Captura de pantalla de la autora, QGIS. Datos: MDSNV 2008-2015 CC-BY 4.0 scne.es; MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

![Figura 10. El panel Statistics: capa land_shrub_2012, campo s12_count, Sum 700004.](../../images/ch07-01-10-statistics.jpg)

*Figura 10. El panel `Statistics`: la suma del campo `s12_count` en los 34 polígonos, 700004 celdas con valor. Captura de pantalla de la autora, QGIS.*

### Paso 10. De celdas a hectáreas y partes

**Qué hacemos y para qué.** El número de celdas no dice nada por sí solo: hay que compararlo con todo el terreno del estudio. Pasamos las celdas a hectáreas y dividimos por 5670,9 ha.

Una celda mide 2,5 × 2,5 = 6,25 m². Una hectárea tiene 10 000 m². Así que hectáreas = celdas × 6,25 / 10 000.

Calculamos con la calculadora:

| N.º | Qué calculamos | Operación | Resultado |
|---|---|---|---|
| 1 | 2012: terreno donde el láser encontró algo, ha | 700 004 × 6,25 / 10 000 | 437,5 |
| 2 | 2012: su parte del terreno del estudio | 437,5 / 5670,9 | 0,077, es decir, 7,7 % |
| 3 | 2012: matorral, ha | 555 415 × 6,25 / 10 000 | 347,1 |
| 4 | 2012: parte de matorral en el terreno del estudio | 347,1 / 5670,9 | 0,061, es decir, 6,1 % |
| 5 | 2020–21: terreno donde el láser encontró algo, ha | 5 515 673 × 6,25 / 10 000 | 3447,3 |
| 6 | 2020–21: su parte del terreno del estudio | 3447,3 / 5670,9 | 0,608, es decir, 60,8 % |
| 7 | 2020–21: matorral, ha | 1 213 898 × 6,25 / 10 000 | 758,7 |
| 8 | 2020–21: parte de matorral en el terreno del estudio | 758,7 / 5670,9 | 0,134, es decir, 13,4 % |

**Comprobación.** La superficie con valor no puede ser mayor que todo el terreno: 437,5 ha y 3447,3 ha son menos que 5670,9 ha. Cuadra.

**Qué vimos y qué significa.** Es el resultado principal de la lección, y lo analizamos en el apartado «Qué ha salido y qué significa». Primero apuntamos lo hecho.

### Paso 11. Lo apuntamos en el diario y guardamos

**Qué hacemos y para qué.** Apuntamos qué datos tomamos, qué hicimos con ellos y qué números salieron. Dentro de un mes, con esta anotación se podrá repetir el cálculo sin tirar de memoria.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | editor de texto | abrir `bustantigo/log.txt` | el diario del proyecto |
| 2 | final del fichero | añadir el bloque que está más abajo; en lugar de `<date>`, las fechas; en lugar de `...`, tus números | una anotación nueva |
| 3 | editor | guardar el fichero | |
| 4 | QGIS, menú `Project` | `Save` | proyecto guardado |

```
## Vegetation height from the first two laser surveys — <date>
- MDSnV2,5 (CNIG, CC BY 4.0): data/mdsnv_<date>/, sheets 0026 and 0050, first coverage (COB1) and second coverage (COB2); EPSG:25829, cell 2.5 m, NoData -32767
- layers in the project: h2012_0026, h2012_0050, h2021_0026, h2021_0050
- Build virtual raster: work/mdsnv_2012.vrt, work/mdsnv_2021.vrt
- Clip raster by mask layer (square_10km, resolution kept): work/veg_height_2012.tif, work/veg_height_2021.tif, ... x ... cells
- shrub = height from 0.5 m to below 5 m: work/shrub_2012.tif, work/shrub_2021.tif
- Zonal statistics on land_10km (5670.9 ha): work/land_shrub_2012.gpkg, work/land_shrub_2021.gpkg
- 2012: cells with a value ..., shrub cells ...; 2020-21: cells with a value ..., shrub cells ...
- share of the land with a value: 2012 ... %, 2020-21 ... %; share of shrub: 2012 ... %, 2020-21 ... %
- conclusion: the two surveys do not see low vegetation alike; they are not compared directly before the limit of detectable change is measured
```

## Qué ha salido y qué significa

| En el terreno del estudio, 5670,9 ha | 2012 | 2020–21 |
|---|---|---|
| Terreno donde el vuelo encontró algo por encima del suelo | 437,5 ha — 7,7 % | 3447,3 ha — 60,8 % |
| Matorral, de 0,5 a 5 m | 347,1 ha — 6,1 % | 758,7 ha — 13,4 % |

Leemos la tabla por orden.

**El primer vuelo casi no ve nuestro terreno.** En el ráster de 2012 solo hay valor en el 7,7 % del terreno del estudio. En el 92,3 % restante, vacío. En el segundo vuelo hay valor en el 60,8 % y vacío en el 39,2 %. La diferencia en la primera línea es de casi ocho veces.

**En el mapa se ve sin contar.** En la figura 7, el terreno abierto del primer vuelo está casi vacío, y los valores están en el bosque. En la figura 8, en el segundo vuelo, el terreno abierto está todo lleno de motas. El 7,7 % frente al 60,8 % es esa misma imagen, pero medida.

**No es crecimiento de la vegetación.** ¿Pudo el terreno cubrirse en nueve años del 8 % al 61 %? Difícilmente. Son laderas que arden con regularidad: según el historial de fuego que reunimos, 4495,1 ha de 5670,9 ha, es decir, el 79 % de este terreno, ardieron al menos una vez desde 1985. Un terreno así no se cubre ocho veces más en nueve años. En cambio, sí cuadra la expectativa que apuntamos al principio de la lección: un aparato con medio punto por metro cuadrado da pocas veces en un arbusto bajo; un aparato con un punto, más veces.

**Por eso «hay el doble de matorral» es una conclusión equivocada.** Los números 6,1 % y 13,4 % no se pueden restar uno de otro. En su diferencia se mezclan dos cosas: lo que creció en la ladera y lo que el primer aparato sencillamente no vio. Cuánto hay de una y cuánto de otra, todavía no lo sabemos.

**Qué significa para la investigación.** La pregunta sigue siendo la misma, y daremos la respuesta. Cambia aquello en lo que se apoya:

- La respuesta sobre la vuelta del matorral la construimos con el segundo y el tercer vuelo y con la comparación de lugares con distinto número de años desde el incendio dentro de un mismo vuelo. Dentro de un mismo vuelo el aparato es uno, y se equivoca igual en todas partes.
- El tercer vuelo, antes de compararlo con el segundo, lo aclaramos hasta la densidad del segundo: así está escrito en el plan [1]. Es la misma idea: solo se puede comparar lo que se midió de la misma manera.
- El primer vuelo entra en la comparación «antes y después» solo tras una comprobación. Es esta: buscamos terreno que no ardió y que no cambió en las ortofotos. Allí los dos vuelos tienen que mostrar lo mismo. La diferencia entre ellos en ese terreno es la diferencia entre aparatos, el límite por debajo del cual no se distingue un cambio. Si el primer vuelo no pasa la comprobación, lo diremos así, con los números.

**Segunda observación.** Incluso en el segundo vuelo, el matorral de más de medio metro está solo en el 13,4 % de un terreno que el mapa forestal llama desarbolado. Puede haber dos razones. O, después de tantos incendios, el matorral mide casi en todas partes menos de medio metro. O el láser de un punto por metro todavía se deja arbustos bajos. Ayudarán a distinguirlas el tercer vuelo, cinco veces más denso, y el cotejo con la ortofoto.

**Límites.** Hemos calculado las partes en todo el terreno del estudio y no por parches quemados: es una comprobación de los vuelos, no la respuesta a la pregunta de la investigación. El mes del segundo vuelo sobre nuestras hojas no se conoce. La precisión de la altura es de 15–20 cm: un arbusto de 40 cm y uno de 60 cm el láser los distingue mal, y el límite de la clase, 0,5 m, pasa justo entre los dos.

## Tres preguntas

1. En una celda del ráster MDSnV2,5 pone NoData. ¿Quiere decir que allí hay suelo desnudo?

   :::{dropdown} Respuesta
   No. Quiere decir que en la celda no cayó ningún punto atribuido a la vegetación. Puede haber suelo o hierba, o puede haber un arbusto en el que no dio ningún destello. Con medio punto por metro cuadrado, lo segundo pasa a menudo.
   :::

2. ¿Por qué calculamos la parte de superficie y no la altura media de la vegetación?

   :::{dropdown} Respuesta
   La media se calcula solo con las celdas que tienen valor. En 2012 son el 7,7 % del terreno, y son sobre todo arbustos altos en los que dio el láser. La media saldría grande, aunque en nueve décimas partes del terreno el vuelo no vio nada. La parte de superficie tiene en cuenta también las celdas vacías.
   :::

3. Hay un 6,1 % de matorral en 2012 y un 13,4 % en 2020–21. ¿Por qué no se puede decir que se dobló?

   :::{dropdown} Respuesta
   Los vuelos se hicieron con aparatos distintos. El segundo ve algo por encima del suelo en el 60,8 % de la superficie; el primero, en el 7,7 %. La mayor parte de la diferencia es lo que el primer vuelo no vio, no lo que creció.
   :::

## Por qué podemos fiarnos

- **Datos de la fuente original.** Las hojas se descargaron de la página del CNIG; el producto y la licencia están nombrados.
- **La ficha se leyó antes del cálculo:** sistema, tamaño de celda y código de las celdas vacías; el borde derecho de la hoja cuadró con las cuentas.
- **La expectativa se apuntó antes que los números:** el primer vuelo tiene que ver menos. Los números la confirmaron.
- **Una sola malla.** Los dos rásteres se recortaron con la misma máscara sin cambiar el tamaño de celda: 4001 × 4001 celdas.
- **La regla del matorral está tomada del plan** y comprobada a mano con tres alturas.
- **Los números cuadran entre sí:** el matorral es menos que el terreno con valor, y el terreno con valor es menos que todo el terreno.
- **Qué no está comprobado.** Cuánto de la diferencia entre vuelos viene del aparato y cuánto de la ladera. Es el trabajo siguiente.

## Dato curioso

El lídar entró en el proyecto PNOA en 2009, y no por la vegetación: los socios del proyecto necesitaban un modelo del relieve más preciso [3]. Para obtener el suelo, de la nube de puntos se quita todo lo que hay encima: arbustos, árboles, casas. La altura de la vegetación está hecha justo con esos puntos «sobrantes». Lo que para el modelo del relieve era un estorbo, para nosotros es la medida principal.

## Trucos de programador

- **Una máscara en lugar de un rectángulo.** `Clip raster by mask layer` corta el ráster por cualquier polígono. La casilla `Keep resolution of input raster` impide que la herramienta recalcule la malla.
- **La suma de un ráster de ceros y unos es una superficie.** El número de unos, multiplicado por la superficie de la celda, da la superficie de la clase. No hace falta ninguna herramienta aparte para la superficie.
- **`Count` en `Zonal statistics` cuenta solo las celdas con valor.** Las celdas vacías no entran. Así, con una sola herramienta sacamos también «cuánto terreno vio el vuelo».

## Términos nuevos

| Término | Qué es |
|---|---|
| lídar (LiDAR) | aparato que mide la distancia por el tiempo que tarda en volver un destello de láser |
| nube de puntos (point cloud) | todos los puntos del vuelo; cada uno, con sus coordenadas y su altura |
| retorno (return) | una vuelta del destello; de un mismo destello puede haber varias: de las ramas y del suelo |
| clase del punto | a qué atribuyó el programa el punto: suelo, vegetación, edificio |
| densidad del vuelo | cuántos puntos hay por metro cuadrado |
| MDSnV2,5 | ráster ya hecho del IGN: altura de la vegetación sobre el terreno, celda de 2,5 m |
| altura sobre el terreno (normalized height) | altura del punto menos altura del suelo que tiene debajo |

## Errores posibles

- **En la ventana `Input layers` hay una lista larga de capas y no está claro cuáles marcar.** En la lista están todos los rásteres del proyecto. Los que hacen falta tienen nombres cortos: `h2012_0026` y `h2012_0050` para el primer vuelo; `h2021_0026` y `h2021_0050` para el segundo. Si no hay esos nombres, el paso 2 no está terminado.
- **La capa tiene otro nombre.** Llevamos el ratón a la capa en el panel `Layers`: en el rótulo está la ruta del fichero. La cotejamos con la tabla del final del paso 2 y cambiamos el nombre: botón derecho → `Rename Layer`.
- **En la lista `Producto` no aparece la línea con `Vegetación`.** La lista es larga. Las líneas de la altura de la vegetación están junto a los modelos de superficies, después de los modelos del terreno. Buscamos la palabra `MDSnV`.
- **Después de `Clip raster by mask layer` el ráster no tiene 4001 celdas, sino otro número.** No está marcada la casilla `Keep resolution of input raster`. Repetimos el paso 6: en la ventana de guardar elegimos el mismo fichero y aceptamos reemplazarlo.
- **El ráster recortado está cortado por abajo o por arriba.** En `Input layer` se ha elegido una sola hoja (`h2012_0026` u otra), y no la capa de dos hojas. Elegimos `mdsnv_2012` o `mdsnv_2021` y repetimos el paso 6.
- **En la calculadora ráster hay un error en la expresión.** El nombre de la capa entre comillas tiene que coincidir con el nombre del panel `Layers` y terminar en `@1`.
- **En `Statistics`, el número `Sum` de `s12_count` es mucho mayor que 700004.** En `Zonal statistics` se ha elegido el ráster de altura y no `shrub_2012`, o se ha calculado otra capa de zonas. Repetimos el paso 9.
- **Los campos `s12_count` y `s12_sum` están vacíos.** El ráster y la capa de zonas no se cruzan: comprobamos que en `Input layer` está `land_10km`.

## Ejercicio

Calcula los mismos dos números para los árboles: ¿qué parte del terreno del estudio mide más de 5 m en 2012 y en 2020–21? La expresión para la calculadora ráster: `"veg_height_2012@1" >= 5`. Compara los dos vuelos. ¿Se diferencian en los árboles tanto como en el matorral? ¿Por qué?

:::{dropdown} Respuesta
En el terreno del estudio hay pocos árboles en las dos fechas: alrededor del 0,5 % en 2012 y alrededor del 0,7 % en 2020–21. La diferencia entre vuelos es mucho menor en los árboles que en el matorral. La razón es el tamaño: en una copa de varios metros de ancho dan muchos destellos incluso con medio punto por metro, y en un arbusto de un metro de ancho, no siempre. Cuanto mayor es el objeto, menos depende el resultado de la densidad del vuelo.
:::

## Lo que ya sabemos hacer

- Explicar cómo mide la altura un láser desde un avión y de dónde sale la altura de la vegetación.
- Leer el producto MDSnV2,5: tamaño de celda, sistema, celdas vacías y qué significan.
- Cargar varios ficheros parecidos de modo que no se puedan confundir: uno a uno, con un nombre corto.
- Encontrar los meses de un vuelo en la fuente original.
- Recortar un ráster con una máscara sin cambiar la malla.
- Calcular la parte de superficie de una clase con un ráster de ceros y unos.
- Comprobar si dos vuelos son comparables antes de buscar cambios entre ellos.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| cuatro hojas de MDSnV2,5 (`…0026-COB1`, `…0050-COB1`, `…0026-COB2`, `…0050-COB2`) | `bustantigo/data/mdsnv_<date>/` |
| `mdsnv_2012.vrt`, `mdsnv_2021.vrt`: índices de las hojas | `bustantigo/work/` |
| `veg_height_2012.tif`, `veg_height_2021.tif`: altura de la vegetación en el cuadrado | `bustantigo/work/` |
| `shrub_2012.tif`, `shrub_2021.tif`: matorral, sí o no | `bustantigo/work/` |
| `land_shrub_2012.gpkg`, `land_shrub_2021.gpkg`: el recuento en el terreno del estudio | `bustantigo/work/` |
| el proyecto con todas las capas | `bustantigo/project_qgis/bustantigo.qgz` |
| los meses de los vuelos y la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

1. Repositorio del proyecto: plan de la investigación, `research/analysis-plan.md`, apartado 8.3 y *Changes* del 27 de diciembre de 2026.
2. CNIG, Centro de Descargas. Modelo Digital de Superficies Vegetación MDSnV2,5: primera cobertura, <https://centrodedescargas.cnig.es/CentroDescargas/modelo-digital-superficies-vegetacion-mdsnv2_5-primera-cobertura> ; segunda cobertura, <https://centrodedescargas.cnig.es/CentroDescargas/modelo-digital-superficies-vegetacion-segunda-cobertura> . Licencia CC BY 4.0. «MDSNV 2008-2015 CC-BY 4.0 scne.es»; «MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es».
3. Instituto Geográfico Nacional. PNOA-LiDAR: estado del proyecto y especificaciones técnicas de las tres coberturas. <https://pnoa.ign.es/pnoa-lidar/estado-del-proyecto> ; <https://pnoa.ign.es/pnoa-lidar/especificaciones-tecnicas> ; <https://pnoa.ign.es/pnoa-lidar/presentacion> — comprobado el 27 de diciembre de 2026.
