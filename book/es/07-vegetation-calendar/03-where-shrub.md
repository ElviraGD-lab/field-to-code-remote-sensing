---
title: "7.3 Dónde hay matorral"
---

> **Ruta de la investigación.** Etapa 7 de 8: calendario de la vegetación. En una sola hoja de la nube de puntos pusimos a punto el método con el que los puntos del tercer vuelo láser se convierten en la clase de una celda. En esta lección lo aplicamos a toda la zona del estudio, llevamos los tres vuelos a una misma escala de clases y medimos cuánto difieren el segundo y el tercer vuelo allí donde no ha habido incendios.

## Dónde estamos

En la lección anterior recorrimos todo el camino en un solo kilómetro cuadrado. Diezmamos una hoja de la nube de puntos hasta dejar un punto por metro cuadrado, calculamos la altura de los puntos sobre el terreno, repartimos los puntos entre las celdas de una malla de 2,5 m y obtuvimos la clase de cada celda. El método está descrito paso a paso y comprobado. Ahora hay que aplicarlo a todas las hojas en las que hay terreno del estudio. Esas hojas son ciento dos.

La pregunta de hoy: **¿dónde hay matorral, árboles y vegetación baja en el terreno del estudio en las tres fechas de vuelo, y cuánto difieren el segundo y el tercer vuelo allí donde no ha habido incendios?**

## Para qué sirve a la investigación

Sobre la vuelta del matorral juzgaremos por la diferencia entre fechas: qué proporción de la superficie ocupaba antes y cuál ocupa ahora. Sin embargo, entre dos vuelos también aparece una diferencia allí donde no hubo incendio. Los vuelos se hicieron con instrumentos distintos. Entre uno y otro pasaron tres años y medio, y en ese tiempo el matorral creció. Además, la gente siega y desbroza la vegetación.

Por eso, en el plan de la investigación está escrito el orden de los pasos [1]. Primero hay que medir cuánto difieren los vuelos en el terreno no quemado y apuntar ese número como **límite de cambio detectable**. Solo después se pueden examinar los cambios en las áreas quemadas. Un cambio menor que ese límite no se puede distinguir de la diferencia entre los propios vuelos. En esta lección obtenemos ese número. El terreno quemado no lo examinamos hoy: llegaremos a él cuando respondamos a las preguntas de la investigación.

## Qué tendremos al final

- Todas las hojas del tercer vuelo en las que hay terreno del estudio, en la carpeta `data/lidar3_<date>/`: 102 hojas.
- Tres carpetas con hojas de trabajo: `work/lidar3_thin/` (diezmadas), `work/lidar3_crs/` (con el sistema de coordenadas escrito) y `work/lidar3_hag/` (con la altura sobre el terreno).
- `work/hag_2024.vpc`: una nube de puntos virtual que reúne todas las hojas.
- `work/n_veg_all.tif`, `work/n_h05_all.tif` y `work/n_h5_all.tif`: tres rasters del número de puntos para toda la zona.
- `work/class_2012.tif`, `work/class_2021.tif` y `work/class_2024.tif`: la clase de cada celda en las tres fechas, con una misma escala.
- `work/unburnt_land_10km.gpkg`: el terreno del estudio que no ha ardido desde 1985.
- Las proporciones de las clases en el terreno no quemado en las tres fechas y el límite de cambio detectable, apuntados en el diario.

Lo que aprendemos a hacer: ejecutar una herramienta sobre un centenar de ficheros mediante procesamiento por lotes, reunir un centenar de hojas en una sola capa, calcular las proporciones de las clases dentro de un polígono y evaluar hasta qué punto es fiable la comparación de dos vuelos.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el proyecto deben estar las capas `veg_height_2012`, `veg_height_2021`, `land_10km`, `burnt_land_10km`, `square_10km` y `effis_294223`, y la conexión `IGN PNOA historico`, creada cuando conectamos la ortofoto PNOA de 2023.
- Unos 9 GB de espacio libre en el disco: las hojas ocupan 5,6 GB, y los ficheros de trabajo, unos 3 GB más.
- Una calculadora.
- Tiempo. El trabajo manual lleva alrededor de hora y media. Otras tres o cuatro horas el ordenador calcula por su cuenta: son tres ejecuciones por lotes, de las que la más larga es la primera. Mientras tanto se puede hacer otra cosa.

## Investigación

### El procesamiento por lotes

En la lección anterior, una hoja necesitó tres ejecuciones de herramientas: el diezmado, la escritura del sistema de coordenadas y el cálculo de la altura sobre el terreno. Ahora las hojas son 102, es decir, serían trescientas seis ejecuciones. Hacerlas una a una lleva mucho tiempo, y con tantas repeticiones las erratas son casi inevitables.

Cada herramienta de QGIS tiene un modo de procesamiento por lotes, `Run as Batch Process…`. En este modo, la ventana de la herramienta se convierte en una tabla. Cada fila de la tabla describe una ejecución, y cada columna, un parámetro. La tabla se rellena una sola vez: ciento dos ficheros de entrada, los mismos valores de los parámetros y ciento dos nombres para los resultados. Después, QGIS ejecuta las filas una tras otra sin que tengamos que intervenir.

En el procesamiento por lotes importa el orden de trabajo. Primero, el método se comprueba con un solo fichero, entendiendo cada parámetro; eso lo hicimos en la lección anterior. El procesamiento por lotes solo repite lo ya comprobado. Si se ejecuta por lotes una operación sin comprobar, un error en un parámetro se repetirá en los ciento dos resultados.

### Por qué el diezmado no se reproduce exactamente

QGIS ejecuta el diezmado en varios hilos, es decir, en varias partes del programa que trabajan a la vez; hay tantas como núcleos tiene el procesador. Los hilos leen la hoja por partes y pasan los puntos a una secuencia común en el orden en que han tenido tiempo de procesarlos. Ese orden cambia un poco de una ejecución a otra, y con él cambia también qué punto resulta ser «uno de cada cinco».

Hay una segunda razón. Si la hoja está cargada en el proyecto, QGIS no lee el fichero original, sino una copia en formato COPC, el fichero `.copc.laz`, creada al cargarla. En esa copia, los puntos no están ordenados según la línea de vuelo, sino por bloques espaciales.

De ello se deduce que el vuelo diezmado sale un poco distinto en cada ejecución. Igual de distinto saldría un vuelo real con una densidad de un punto por metro cuadrado si el avión volviera a pasar sobre la ladera. Por eso, al repetir la lección, las proporciones de las clases pueden diferir de las nuestras en décimas de punto. Para la investigación no tiene importancia: comparamos proporciones de matorral sobre superficies grandes, y las diferencias en celdas sueltas no influyen en ellas.

### Una misma escala para las tres fechas

En la lección anterior, la clase de una celda se determinaba por el número de contadores de puntos con un valor mayor que cero:

| Clase | Qué significa | Altura del punto de vegetación más alto |
|---|---|---|
| 0 | sin puntos de vegetación | — (nada por encima de 15 cm) |
| 1 | vegetación baja | por debajo de 0,5 m |
| 2 | matorral | de 0,5 m a 5 m |
| 3 | árboles | 5 m o más |

Del primer y el segundo vuelo no tenemos nubes de puntos. Tenemos rasters de altura ya hechos, `veg_height_2012` y `veg_height_2021`, en los que está escrita la altura del punto de vegetación más alto de cada celda. Con un raster así, la clase se calcula con una sola expresión. Llamemos `h` a la altura:

```
1 + (h >= 0.5) + (h >= 5)
```

Cada comparación entre paréntesis da 1 si es verdadera y 0 si es falsa. Comprobemos la expresión con tres valores de altura.

| Altura `h` | `h >= 0.5` | `h >= 5` | 1 + suma | Clase |
|---|---|---|---|---|
| 0,3 m | 0 | 0 | 1 | vegetación baja |
| 2,075 m | 1 | 0 | 2 | matorral |
| 12 m | 1 | 1 | 3 | árboles |

Queda la clase 0. En los rasters de altura, una celda sin puntos de vegetación no tiene valor. En el raster de clases tampoco lo tendrá, porque la calculadora de rasters no calcula un resultado donde no hay datos de partida. Una celda sin valor en 2012 y 2021 y la clase 0 en 2024 significan lo mismo: el láser no ha detectado nada por encima de 15 cm sobre el terreno.

### El terreno no quemado como medida de comparación

El terreno del estudio son 5670,9 ha de terreno abierto, no cubierto de bosque, en el cuadrado de 10 × 10 km. De ellas, 4495,1 ha han ardido al menos una vez desde 1985. La superficie restante, 5670,9 − 4495,1 = 1175,8 ha, no ha ardido nunca. Nos sirve como medida para comparar dos vuelos.

En el terreno no quemado calculamos la proporción de matorral según el segundo vuelo (2020–2021) y según el tercero (2024, después del diezmado). La diferencia entre esas proporciones es precisamente el límite de cambio detectable. En ella entran a la vez tres componentes, y no podemos separarlas:

- la diferencia de instrumentos y de estación del vuelo que el diezmado no ha eliminado;
- el crecimiento real del matorral en tres años y medio;
- la actividad humana: desbroces, siegas, apertura de caminos.

El plan de la investigación habla de terreno no quemado «sin cambios en la ortofoto» [1]. Revisar las 1175,8 ha en las fotografías aéreas no es posible. Por eso calculamos el límite con todo el terreno no quemado, y su parcela más grande la examinamos en las ortofotos de 2020 y 2024 y apuntamos qué ha cambiado en ella.

### Qué nos puede engañar

- **El terreno no quemado no tiene por qué estar intacto.** El matorral se elimina también sin fuego, con maquinaria. Lo veremos en la ortofoto.
- **El terreno no quemado es distinto del quemado.** No ha ardido por algo: tiene otras laderas y otro uso. En esta lección solo sirve como medida para comparar dos vuelos, no como muestra de cómo sería el terreno sin incendios. La comparación con las áreas quemadas, teniendo en cuenta la orientación y la pendiente, la haremos cuando respondamos a las preguntas de la investigación.
- **El atributo «no ha ardido» se refiere a nuestro calendario del fuego.** El calendario empieza en 1985 y no contiene los incendios pequeños.
- **El primer vuelo.** Con los rasters de altura ya hechos establecimos que casi no detecta la vegetación baja. Hoy lo expresaremos con un número para el terreno no quemado.
- **Las clases de los puntos están asignadas automáticamente** (clasificación NPC01). Esta limitación de la lección anterior se mantiene.

## Todo el camino de la lección en un relato

1. **Descargamos** las demás hojas del tercer vuelo. En la lección anterior eran trece, según el perímetro del área quemada; ahora hacen falta todas las hojas en las que hay terreno del estudio.
2. **Cargamos** en el proyecto dos ortofotos, de 2020 y de 2024, y comprobamos que las capas necesarias están en su sitio.
3. **Diezmamos** todas las hojas por lotes.
4. **Escribimos el sistema de coordenadas** por lotes.
5. **Calculamos la altura sobre el terreno** por lotes.
6. **Reunimos** todas las hojas en una nube de puntos virtual.
7. **Contamos los puntos de las celdas** y obtenemos tres rasters del número de puntos.
8. **Calculamos la clase** de las celdas del tercer vuelo.
9. **Calculamos las clases** del primer y el segundo vuelo con la misma escala.
10. **Separamos el terreno no quemado.**
11. **Calculamos las proporciones de las clases** en él para las tres fechas.
12. **Obtenemos el límite de cambio detectable.**
13. **Examinamos** la parcela no quemada más grande en las ortofotos de 2020 y 2024.
14. **Apuntamos** el resultado en el diario.

El orden de los primeros pasos es distinto del de la lección anterior: allí primero escribimos el sistema de coordenadas y después diezmamos la hoja. Ahora empezamos por el diezmado. El fichero diezmado es cinco veces más pequeño que el original, así que los dos pasos siguientes se ejecutan más deprisa y ocupan menos espacio. El orden no influye en el resultado: escribir el sistema de coordenadas solo cambia la descripción del fichero y no toca los puntos.

Nombres de las capas en esta lección:

| Nombre corto de la capa | Qué es |
|---|---|
| `ortho_2020` | ortofoto PNOA de 2020, servicio WMS |
| `ortho_2024` | ortofoto de 2024, tomada en el vuelo del láser, servicio WMS |
| `hag_2024` | nube de puntos virtual de todas las hojas del tercer vuelo: diezmadas y con la altura sobre el terreno |
| `n_veg_all`, `n_h05_all`, `n_h5_all` | tres rasters del número de puntos para toda la zona |
| `class_2012`, `class_2021`, `class_2024` | la clase de la celda en las tres fechas |
| `unburnt_land_10km` | el terreno no quemado del estudio, un solo objeto |
| `unburnt_parts` | el mismo, cada parcela por separado |
| `unburnt_class_2012`, `unburnt_class_2021`, `unburnt_class_2024` | tablas: cuántas celdas de cada clase hay en el terreno no quemado |

La capa `veg_class_2024` de la lección anterior, que contiene una sola hoja, se queda en el proyecto. La capa nueva para toda la zona se llama `class_2024`.

## Cómo se hace

Todas las herramientas están en el panel `Processing Toolbox`. Se mantiene la regla de la lección anterior: la nube de puntos se guarda con la extensión `.laz`, no `.copc.laz`.

### Paso 1. Descargamos las demás hojas

**Qué hacemos y para qué.** En la lección anterior, la web del CNIG mostró trece hojas, es decir, solo las que toca el perímetro del área quemada. La zona del estudio es todo el cuadrado de 10 × 10 km, así que ahora subimos a la web el perímetro del cuadrado.

**Datos**

- **Nube de puntos PNOA-LiDAR, tercera cobertura.** Puntos del vuelo láser con clases, densidad de 5 puntos por metro cuadrado, clasificación NPC01.
- **De dónde:** Centro de Descargas del CNIG, búsqueda por mapa; producto `LiDAR - 3ª Cobertura (2022-2025)`.
- **Cuánto:** 102 hojas de 1 × 1 km, en total unos 5,6 GB. La lista de hojas, con el tamaño y la suma de control de cada una, está en el registro de datos de la investigación [2].
- **Dónde lo tenemos:** `bustantigo/data/lidar3_<date>/`.
- **Licencia:** CC BY 4.0; cita: `LiDAR-PNOA-cob3 2022-2025 CC-BY 4.0 scne.es`.

La web acepta el perímetro en coordenadas geográficas, en grados. Lo obtenemos de la capa `square_10km`:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | clic derecho en la capa `square_10km` → `Export` → `Save Features As…` | la ventana para guardar |
| 2 | `Format` | elegir `GeoJSON` | |
| 3 | `File name`, botón `…` | carpeta `bustantigo/work/`, nombre `square_10km_wgs84` → `Save` | la ruta a `work/square_10km_wgs84.geojson` |
| 4 | `CRS` | elegir `EPSG:4326 - WGS 84` | grados |
| 5 | `Add saved file to map` | desmarcar la casilla | el fichero no hace falta en el proyecto |
| 6 | ventana | `OK` | el fichero, en la carpeta `work/` |

Después trabajamos en la web. Los pasos son los mismos que al descargar las hojas en la lección anterior:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | navegador | abrir <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> | la página de búsqueda por mapa |
| 2 | panel `Ámbito geográfico` | icono `Cargar fichero` → `Examinar` → fichero `bustantigo/work/square_10km_wgs84.geojson` | en el mapa, el cuadrado |
| 3 | lista `Producto` | en el grupo `Modelos Digitales de Elevaciones`, elegir `LiDAR - 3ª Cobertura (2022-2025)` | el producto, elegido |
| 4 | el mismo panel | `Ver en mapa` | la página `LiDAR - 3ª Cobertura (2022-2025): 121 ficheros` |
| 5 | debajo de la lista de ficheros | pulsar `Descargar todos los ficheros con Open Web Start` y seguir las instrucciones del CNIG; el enlace, más abajo | los ficheros, en la carpeta de descargas |
| 6 | Finder | mover los ficheros a `bustantigo/data/lidar3_<date>/`, junto a las trece hojas anteriores | todas las hojas en una sola carpeta |

Descargar más de cien ficheros uno a uno es incómodo. El botón de debajo de la lista pasa la lista entera a un pequeño programa que se ejecuta en nuestro ordenador y hace la descarga solo. Para ello hacen falta una cuenta en la web y tener instalado el programa Open Web Start: sin cuenta, el CNIG no permite descargar más de veinte ficheros [4]. La configuración está descrita con detalle, con ilustraciones, en el manual del CNIG, así que no la repetimos aquí: `ManualDescargaAutomatica_ES.pdf` [4]. A nosotros la descarga nos llevó unas dos horas.

El cuadrado toca 121 hojas. Hay terreno del estudio en 102 de ellas; las diecinueve restantes están ocupadas por bosque o quedan en el borde del cuadrado, donde no hay terreno nuestro. También se pueden descargar las 121 hojas: las sobrantes no influyen en el resultado y solo alargan el cálculo. Las trece hojas de la lección anterior están entre las ciento dos; no hace falta tener dos ficheros iguales en la carpeta.

**Comprobación.** En Finder abrimos la carpeta `data/lidar3_<date>/` y seleccionamos todos los ficheros `.LAZ`: son 102, con un volumen total de unos 5,6 GB. Junto a la hoja `PNOA_2024_AST_688-4802_H29_NPC01.LAZ` está su copia `PNOA_2024_AST_688-4802_H29_NPC01.copc.laz`, que QGIS creó en la lección anterior. No es una hoja. La movemos a la carpeta `bustantigo/archive/`. En la carpeta de datos deben quedar solo los 102 ficheros `.LAZ`: así, en el tercer paso se podrá seleccionar todo el contenido de la carpeta. QGIS creará de nuevo la copia cuando la necesite.

**Qué vimos y qué significa.** El tamaño de las hojas varía: la más pequeña ocupa 29 MB, y la más grande, más de 100 MB. En las hojas con bosque vuelven más impulsos reflejados, así que tienen más puntos.

### Paso 2. Abrimos el proyecto y cargamos dos ortofotos

**Qué hacemos y para qué.** Todo lo que hará falta en la lección lo preparamos de antemano. Los rasters y los polígonos ya están en el proyecto. Faltan dos ortofotos, que harán falta en el paso trece: una está próxima en el tiempo al segundo vuelo láser, y la otra, al tercero.

**Datos**

- **PNOA 2020.** Ortofoto de 2020, servicio WMS «PNOA histórico» del IGN, capa `PNOA2020` [3]. El segundo vuelo láser se hizo de noviembre de 2020 a julio de 2021.
- **Ortofoto del vuelo láser de 2024.** El mismo servicio, capa `OrtoExpeditaLIDAR2024` [3]. A juzgar por el nombre, es una ortofoto expedita, tomada con cámara en el mismo vuelo en el que se hizo el escaneo láser de la tercera cobertura.
- **Licencia:** CC BY 4.0, cita «PNOA CC-BY 4.0 scne.es».

Preparamos el proyecto:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | QGIS | abrir `bustantigo/project_qgis/bustantigo.qgz` | el proyecto, abierto |
| 2 | menú `View` | `Hide All Layers` | el mapa, vacío |
| 3 | panel `Layers` | buscar las capas `veg_height_2012`, `veg_height_2021`, `land_10km`, `burnt_land_10km`, `square_10km` y `effis_294223` | las seis, en su sitio |
| 4 | panel `Layers` | marcar `square_10km` y `effis_294223`; clic derecho en la capa `square_10km` → `Zoom to Layer(s)` | el cuadrado y el perímetro del área quemada |

Cargamos las ortofotos:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Layer` | `Add Layer` → `Add WMS/WMTS Layer…` | la ventana `Data Source Manager | WMS/WMTS` |
| 2 | lista de conexiones | elegir `IGN PNOA historico` → `Connect` | la tabla de capas se ha rellenado |
| 3 | cuadro de búsqueda encima de la tabla | escribir `PNOA2020`; hacer clic en la fila en la que la columna `Name` dice `PNOA2020` | la fila, seleccionada |
| 4 | abajo en la ventana | `Image Encoding`: `JPEG`; sistema de coordenadas, el del proyecto → `Add` | en el panel `Layers`, una capa nueva |
| 5 | cuadro de búsqueda | borrar, escribir `OrtoExpeditaLIDAR2024`; clic en la fila con ese `Name` → `Add` → `Close` | una segunda capa nueva |
| 6 | panel `Layers` | clic derecho en la capa de 2020 → `Rename Layer` → `ortho_2020`; lo mismo con la capa de 2024 → `ortho_2024` | dos capas con nombres cortos |
| 7 | panel `Layers` | arrastrar las dos capas al final de la lista; desmarcar las dos | las imágenes, debajo de todas las capas y, de momento, ocultas |

**Comprobación.** Marcamos la capa `ortho_2024`, escribimos `688474,4801954` en el campo `Coordinate`, pulsamos `Return` y fijamos la escala `1:5000`. En la pantalla aparece la ladera junto al centro del área quemada, fotografiada antes del incendio. Después de comprobarlo, la desmarcamos.

**Qué vimos y qué significa.** El servicio WMS envía la imagen a la escala de la pantalla, como ocurrió con la ortofoto PNOA de 2023. No hace falta descargar las ortofotos: vamos a examinarlas, no a medir sobre ellas.

### Paso 3. Diezmamos todas las hojas por lotes

**Qué hacemos y para qué.** Usamos la misma herramienta, `Thin (by skipping points)`, con el mismo valor, `5`, pero en todas las hojas a la vez. Los ficheros de entrada los tomamos directamente de la carpeta, sin cargarlos en el proyecto.

Primero creamos tres carpetas para los resultados. En Finder, dentro de la carpeta `bustantigo/work/`, creamos las carpetas `lidar3_thin`, `lidar3_crs` y `lidar3_hag`.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `thin`; doble clic en `Thin (by skipping points)` | la ventana de la herramienta |
| 2 | ventana, abajo a la izquierda | pulsar `Run as Batch Process…` | la ventana `Batch Processing - Thin (by skipping points)`: una tabla con los nombres de los parámetros en la primera fila de columnas |
| 3 | columna `Input layer`, botón `Autofill…` debajo del nombre de la columna | `Select Files…` → abrir la carpeta `bustantigo/data/lidar3_<date>/` | la ventana para elegir ficheros |
| 4 | ventana para elegir ficheros | seleccionar todos los ficheros: clic en el primero y, con la tecla `Shift`, clic en el último → `Open` | en la tabla, 102 filas, cada una con la ruta a una hoja |
| 5 | columna `Number of points to skip`, primera fila | borrar `1` y escribir `5` | |
| 6 | la misma columna, botón `Autofill…` debajo del nombre | `Fill Down` | `5` en todas las filas |
| 7 | columna `Thinned (by decimation)`, primera fila, botón `…` | `Select File/Folder…` → carpeta `bustantigo/work/lidar3_thin/`, nombre `thin_`, tipo de fichero con la extensión `.laz` → `Save` | la ventana `Autofill settings` |
| 8 | ventana `Autofill settings`, lista `Autofill mode` | elegir `Fill with numbers` → `OK` | en la columna, los nombres `thin_1.laz`, `thin_2.laz`, … `thin_102.laz` |
| 9 | abajo en la ventana, `Load layers on completion` | desmarcar la casilla | los resultados no se cargan en el proyecto |
| 10 | ventana | `Run` | QGIS ejecuta las filas una tras otra; abajo, una barra de progreso |
| 11 | ventana, cuando la barra ha llegado al final | `Close` | |

En esta tabla hay tres acciones que necesitan explicación.

La orden `Fill Down` copia el valor de la primera fila en todas las demás. Así se fijan los parámetros que son iguales para todas las hojas.

El modo `Fill with numbers` da a los ficheros de resultado números según el orden de las filas. El nombre de la hoja no se conserva en el nombre del resultado, pero tampoco nos hace falta: después, todas las hojas se reúnen en una sola nube de puntos virtual. El modo `Fill with parameter values`, que pone el nombre del fichero de entrada, en las nubes de puntos pone la ruta completa del fichero, y el nombre del resultado sale inservible. Por eso usamos números.

La casilla `Load layers on completion` hay que desmarcarla obligatoriamente. Si no, QGIS cargará en el proyecto 102 capas y empezará a crear para cada una una copia de visualización, lo que llevará mucho tiempo.

Mientras se ejecuta el lote, QGIS crea en la carpeta de datos, junto a las hojas, sus copias `.copc.laz`. No es un error ni un resultado del cálculo: así prepara el programa las hojas para leerlas. Cuando termine el paso, las copias se pueden mover al archivo.

Sobre el tiempo de ejecución. A nosotros cada hoja nos llevó alrededor de minuto y medio, y todas las hojas, unas dos horas y media. Es el paso más largo de la lección: las hojas son grandes, y QGIS prepara primero cada una para leerla. Si una de las filas termina con un error, QGIS pasa a la fila siguiente y, al final, informa de qué fila no se ha ejecutado.

**Comprobación.** En Finder, en la carpeta `work/lidar3_thin/`, hay 102 ficheros, de `thin_1.laz` a `thin_102.laz`. Su volumen total es de unos 1,1 GB, es decir, cinco veces menos que los 5,6 GB de partida.

**Qué vimos y qué significa.** Las ciento dos ejecuciones se han hecho en dos horas y media sin que tuviéramos que intervenir. La tabla del lote se puede guardar en un fichero con el icono `Save` de encima de la tabla y abrir en otra ocasión con el icono `Open`. La tabla guardada sirve como registro de qué se ejecutó exactamente.

### Paso 4. Escribimos el sistema de coordenadas por lotes

**Qué hacemos y para qué.** En parte de las hojas del CNIG el sistema de coordenadas está escrito en el fichero, y en otras no; en la hoja de la lección anterior no estaba. Escribimos `EPSG:25829` en todas las hojas: a las que ya lo tienen no les perjudica.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `assign projection`; bajo el encabezado de las nubes de puntos, doble clic en `Assign projection` | una ventana con el campo `Desired CRS` |
| 2 | ventana, abajo a la izquierda | `Run as Batch Process…` | la tabla |
| 3 | columna `Input layer`, botón `Autofill…` debajo del nombre de la columna | `Select Files…` → carpeta `bustantigo/work/lidar3_thin/` → seleccionar los 102 ficheros → `Open` | 102 filas |
| 4 | columna `Desired CRS`, primera fila, icono para elegir el sistema | en la búsqueda, `25829`; elegir `ETRS89 / UTM zone 29N`, `EPSG:25829` → `OK` | en la primera fila, `EPSG:25829` |
| 5 | la misma columna, botón `Autofill…` | `Fill Down` | el sistema, en todas las filas |
| 6 | columna `Output layer`, primera fila, botón `…` | `Select File/Folder…` → carpeta `bustantigo/work/lidar3_crs/`, nombre `crs_`, tipo `.laz` → `Save` → `Fill with numbers` → `OK` | `crs_1.laz` … `crs_102.laz` |
| 7 | `Load layers on completion` | desmarcar la casilla | |
| 8 | ventana | `Run`, esperar a que termine, `Close` | |

Este paso se ejecuta más deprisa que el tercero, porque los ficheros son cinco veces más pequeños.

**Comprobación.** En la carpeta `work/lidar3_crs/` hay 102 ficheros. Comprobamos uno de ellos con la herramienta `Point cloud information`: en el campo `Input layer`, con el botón `…` → `Select File…`, elegimos `work/lidar3_crs/crs_1.laz` y pulsamos `Run`. En el panel `Results Viewer`, en la línea `crs`, pone `ETRS89 / UTM zone 29N (EPSG:25829)`.

**Qué vimos y qué significa.** Un mismo número en las carpetas `lidar3_thin` y `lidar3_crs` puede corresponder a hojas distintas, porque la ventana para elegir ficheros ordena los nombres a su manera: `thin_1`, `thin_10`, `thin_100`, etcétera. No es un error. Lo único que importa es que cada hoja haya pasado por el paso exactamente una vez y que siga habiendo 102 ficheros.

### Paso 5. Calculamos la altura sobre el terreno por lotes

**Qué hacemos y para qué.** Es la tercera y última ejecución por lotes: la herramienta `Height above ground (using triangulation)` para cada hoja. Sustituye la altura de cada punto sobre el nivel del mar por su altura sobre la superficie del terreno, construida con los puntos de la clase «suelo».

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `height above ground`; doble clic en `Height above ground (using triangulation)` | la ventana de la herramienta |
| 2 | ventana, abajo a la izquierda | `Run as Batch Process…` | la tabla |
| 3 | columna `Input layer`, botón `Autofill…` debajo del nombre de la columna | `Select Files…` → carpeta `bustantigo/work/lidar3_crs/` → seleccionar los 102 ficheros → `Open` | 102 filas |
| 4 | columna `Replace Z values with height above ground` | en la primera fila pone `Yes`; botón `Autofill…` → `Fill Down` | `Yes` en todas las filas |
| 5 | columna `Number of ground neighbors for terrain construction` | en la primera fila, `10`; `Autofill…` → `Fill Down` | `10` en todas las filas |
| 6 | columna `Height above ground`, primera fila, botón `…` | `Select File/Folder…` → carpeta `bustantigo/work/lidar3_hag/`, nombre `hag_`, tipo `.laz` → `Save` → `Fill with numbers` → `OK` | `hag_1.laz` … `hag_102.laz` |
| 7 | `Load layers on completion` | desmarcar la casilla | |
| 8 | ventana | `Run`, esperar a que termine, `Close` | |

El tiempo de ejecución es más o menos el mismo que en el cuarto paso, o algo mayor.

La altura se calcula para cada hoja por separado. En el borde de una hoja, la superficie del terreno se construye solo con los puntos de esa hoja, sin los de la vecina. Apuntamos esta limitación: en una franja de unos metros de ancho a lo largo de los límites de las hojas, la altura está determinada con menos fiabilidad.

**Comprobación.** En la carpeta `work/lidar3_hag/` hay 102 ficheros, con un volumen total de unos 1,5 GB.

**Qué vimos y qué significa.** Con tres ejecuciones por lotes, las 102 hojas han recorrido el mismo camino que, en la lección anterior, una sola hoja recorrió en tres pasos.

### Paso 6. Reunimos las hojas en una nube de puntos virtual

**Qué hacemos y para qué.** Reunimos los 102 ficheros en una sola capa, una nube de puntos virtual (virtual point cloud, VPC). Es un fichero pequeño en el que se enumeran las hojas y sus límites. En la lección anterior contenía una sola hoja; con ciento dos hojas, su finalidad se hace evidente: la herramienta siguiente recibe toda la zona como una sola capa.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `virtual point cloud`; doble clic en `Build virtual point cloud (VPC)` | la ventana de la herramienta |
| 2 | `Input layers`, botón `…` | en la ventana para elegir capas, pulsar `Add File(s)…` → carpeta `bustantigo/work/lidar3_hag/` → seleccionar los 102 ficheros → `Open` → `OK` | `102 inputs selected` |
| 3 | cuatro casillas: `Calculate boundary polygons`, `Calculate statistics`, `Build overview point cloud`, `Convert individual files to COPC format` | no marcar ninguna | |
| 4 | `Virtual point cloud`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `hag_2024`, tipo `VPC files (*.vpc)` → `Save` | la ruta a `work/hag_2024.vpc` |
| 5 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva, `hag_2024` |

En la ventana para elegir capas pueden estar marcadas nubes de puntos de la lección anterior. Esas marcas hay que quitarlas: en la lista solo deben estar marcados los 102 ficheros de la carpeta `lidar3_hag`.

**Comprobación.** Clic derecho en la capa `hag_2024` → `Zoom to Layer(s)`: la capa cubre todo el cuadrado `square_10km` y sobresale un poco de sus límites.

**Qué vimos y qué significa.** El fichero `hag_2024.vpc` ocupa decenas de kilobytes, porque solo contiene la lista de hojas y sus límites. Los puntos siguen en los ficheros de la carpeta `lidar3_hag`.

### Paso 7. Contamos los puntos de las celdas

**Qué hacemos y para qué.** Construimos los mismos tres rasters del número de puntos que en la lección anterior, pero para toda la zona. La herramienta divide el trabajo en cuadrados de un kilómetro y los procesa en paralelo; para eso necesita la nube de puntos virtual.

El origen de la malla lo fijamos en el punto de coordenadas `683000`, `4796000`. Está al suroeste de todas nuestras hojas, y sus dos coordenadas se dividen exactamente tanto entre 1000 como entre 2,5. Por eso, los cuadrados de cálculo coincidirán con las hojas, y las líneas de la malla, con las de los rasters `veg_height_2012` y `veg_height_2021`.

En las tres ejecuciones son iguales los parámetros siguientes:

| Parámetro | Valor |
|---|---|
| `Input layer` | `hag_2024` |
| `Resolution of the density raster` | `2.5` |
| `Tile size for parallel runs` | `1000` |
| `X origin of a tile for parallel runs` | `683000` |
| `Y origin of a tile for parallel runs` | `4796000` |

Cambian la condición de selección de los puntos y el nombre del resultado:

| Raster | Condición en `Filter expression` |
|---|---|
| `n_veg_all` | `Classification >= 3 AND Classification <= 5` |
| `n_h05_all` | `Classification >= 3 AND Classification <= 5 AND Z >= 0.5` |
| `n_h5_all` | `Classification >= 3 AND Classification <= 5 AND Z >= 5` |

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `density`; doble clic en `Point cloud density` | la ventana de la herramienta |
| 2 | los cinco parámetros de la primera tabla | rellenarlos; si parte de los parámetros no se ve, desplegar `Advanced Parameters` | |
| 3 | `Filter expression` | escribir la condición para `n_veg_all` | |
| 4 | `Density`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `n_veg_all`, tipo `TIF files (*.tif)` → `Save` | |
| 5 | ventana | `Run`; no cerrar la ventana | en el panel `Layers`, la capa `n_veg_all` |
| 6 | la misma ventana, pestaña `Parameters` | en `Filter expression`, añadir al final ` AND Z >= 0.5`; en `Density`, cambiar el nombre por `n_h05_all` → `Run` | la capa `n_h05_all` |
| 7 | la misma ventana | en `Filter expression`, cambiar `0.5` por `5`; nombre, `n_h5_all` → `Run` y después `Close` | la capa `n_h5_all` |

Cada ejecución lleva unos minutos.

**Comprobación de la malla.** Clic derecho en la capa `n_veg_all` → `Properties…` → `Information`. El valor de `Pixel Size` es `2.5,-2.5`; `Width`, `4400`, y `Height`, `4400`. En la línea `Extent`, los cuatro números son kilómetros enteros: `683000, 4796000 : 694000, 4807000`. Lo recalculamos: (694000 − 683000) / 2,5 = 4400 celdas de ancho y (4807000 − 4796000) / 2,5 = 4400 celdas de alto.

**Comprobación en las celdas.** Comprobamos las mismas dos celdas que en la lección anterior. Herramienta `Identify Features`, modo `Top Down`:

| Lugar | `n_veg_all` | `n_h05_all` | `n_h5_all` |
|---|---|---|---|
| `688668.75,4801603.75` | 3 | 1 | 0 |
| `688474,4801954`, centro del área quemada | 2 | 0 | 0 |

En la lección anterior, estas celdas tenían los valores `4`, `1`, `0` y `2`, `0`, `0`. Los números pueden diferir en una o dos unidades, porque el diezmado ha dejado otros puntos. En nuestro caso, en la primera celda ha salido `3`, `1`, `0`: un punto de vegetación menos, y la misma clase, matorral.

**Qué vimos y qué significa.** Los rasters se ven casi negros, como en la lección anterior, así que los valores los leemos con la herramienta `Identify Features`, y no los estimamos por la imagen. Fuera de las hojas, las celdas no tienen valor.

### Paso 8. Calculamos la clase de las celdas del tercer vuelo

**Qué hacemos y para qué.** Aplicamos la misma expresión que en la lección anterior: la clase de la celda es igual al número de contadores con un valor mayor que cero.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `raster calculator`; en el grupo `Raster analysis`, doble clic en `Raster calculator` | la ventana `Raster calculator` |
| 2 | `Input layers`, botón `…` | marcar `n_veg_all`, `n_h05_all` y `n_h5_all` → `OK` | `3 inputs selected` |
| 3 | `Expression` | escribir `("n_veg_all@1" > 0) + ("n_h05_all@1" > 0) + ("n_h5_all@1" > 0)` | |
| 4 | `Calculated`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `class_2024`, tipo `TIF files (*.tif)` → `Save` | |
| 5 | ventana | `Run` y después `Close` | la capa `class_2024` |

Damos a la capa los mismos colores que en la lección anterior: clic derecho en la capa `class_2024` → `Properties…` → `Symbology` → `Render type`: `Paletted/Unique values` → `Classify`; colores: `0`, gris; `1`, amarillo claro; `2`, naranja; `3`, verde oscuro → `OK`.

**Comprobación.** Comparamos el resultado con la hoja de la lección anterior. Marcamos las capas `class_2024` y `veg_class_2024`, nos acercamos al centro del área quemada y desmarcamos y volvemos a marcar varias veces la capa de arriba. El dibujo coincide; difieren celdas sueltas.

Después comparamos los números. La herramienta `Raster layer unique values report` para la capa `veg_class_2024` la ejecutamos en la lección anterior. Al lado están los valores de la misma hoja en el raster nuevo:

| Clase | Lección anterior, hoja 688-4802 | Hoy, la misma hoja |
|---|---|---|
| 0 | 40 085 | 39 997 |
| 1 | 100 657 | 100 753 |
| 2 | 19 240 | 19 234 |
| 3 | 18 | 16 |

**Qué vimos y qué significa.** El matorral ocupa 19 240 celdas de la hoja en la lección anterior y 19 234 celdas hoy; en los dos casos es el 12,0 % de la hoja. Los números son próximos, pero no iguales. Es consecuencia de que el diezmado no se reproduce exactamente: la diferencia es de décimas de punto.

El mapa de toda la zona se lee igual que el de una hoja, pero ahora se ve el conjunto: manchas verde oscuro de bosque en los bordes del cuadrado, franjas naranjas de matorral, zonas amarillas de vegetación baja y zonas grises donde el láser no ha detectado nada por encima de 15 cm.

### Paso 9. Calculamos las clases del primer y el segundo vuelo

**Qué hacemos y para qué.** Los rasters de altura ya hechos del primer y el segundo vuelo los llevamos a la misma escala de clases, para que se puedan comparar las tres fechas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Raster calculator` | abrirla, como en el paso 8 | |
| 2 | `Input layers`, botón `…` | marcar solo `veg_height_2021` → `OK` | `1 inputs selected` |
| 3 | `Expression` | escribir `1 + ("veg_height_2021@1" >= 0.5) + ("veg_height_2021@1" >= 5)` | |
| 4 | `Calculated`, botón `…` | `Save to File…` → `bustantigo/work/`, nombre `class_2021`, tipo `TIF files (*.tif)` → `Save` | |
| 5 | ventana | `Run`; no cerrar la ventana | la capa `class_2021` |
| 6 | la misma ventana, pestaña `Parameters` | en `Input layers`, cambiar la capa por `veg_height_2012`; en la expresión, cambiar las dos veces `2021` por `2012`; nombre del fichero, `class_2012` → `Run` y después `Close` | la capa `class_2012` |

Damos a las dos capas los mismos colores que a la capa `class_2024`: `1`, amarillo claro; `2`, naranja; `3`, verde oscuro. Lo más sencillo es copiar el estilo: clic derecho en la capa `class_2024` → `Styles` → `Copy Style`; clic derecho en la capa `class_2021` → `Styles` → `Paste Style`; lo mismo con la capa `class_2012`.

**Comprobación.** Tomamos el punto que comprobamos con los rasters de altura ya hechos: `687410,4802490`. Su altura era de 2,075 m en 2012 y de 3,225 m en 2020–2021. La herramienta `Identify Features` muestra en la capa `class_2012` el valor `2`, y en la capa `class_2021`, el valor `2`. Junto al centro del área quemada, en el punto `688474,4801954`, las dos capas no tienen valor (`no data`), igual que los rasters de altura.

**Qué vimos y qué significa.** Hemos obtenido tres capas para tres fechas, con una misma escala y los mismos colores. Las activamos una tras otra. La capa `class_2012` está casi vacía en el terreno abierto; esto concuerda con lo que establecimos con los rasters de altura ya hechos. Las capas `class_2021` y `class_2024` se parecen en el dibujo. Compararlas por la imagen es prematuro: primero hay que obtener una medida de comparación.

### Paso 10. Separamos el terreno no quemado

**Qué hacemos y para qué.** Al terreno del estudio le restamos todo lo que ha ardido al menos una vez y unimos lo que queda en un solo objeto.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `difference`; en el grupo `Vector overlay`, doble clic en `Difference` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `land_10km` | de qué restamos |
| 3 | `Overlay layer` | elegir `burnt_land_10km` | qué restamos |
| 4 | `Difference` | dejar `[Create temporary layer]` | una capa intermedia |
| 5 | ventana | `Run` y después `Close` | la capa temporal `Difference` |
| 6 | cuadro de búsqueda | escribir `dissolve`; en el grupo `Vector geometry`, doble clic en `Dissolve` | la ventana de la herramienta |
| 7 | `Input layer` | elegir `Difference` | |
| 8 | `Dissolve field(s)` | dejarlo vacío | todo se funde en un solo objeto |
| 9 | `Dissolved`, botón `…` | `Save to File…` → `bustantigo/work/`, nombre `unburnt_land_10km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 10 | ventana | `Run` y después `Close` | la capa `unburnt_land_10km` |
| 11 | panel `Layers` | clic derecho en la capa temporal `Difference` → `Rename Layer` → `difference_tmp`; desmarcarla | la capa temporal, oculta y con nombre |

Unir todo en un solo objeto hace falta para el paso siguiente: el recuento de celdas da una fila de la tabla por cada objeto. Con un solo objeto sale una sola fila, y no hay que sumar valores.

**Comprobación.** Herramienta `Identify Features`, clic en cualquier parte de la capa `unburnt_land_10km`. En el panel `Identify Results`, en el apartado `(Derived)`, la línea `Area (Cartesian)` muestra unos `11 758 000 m²`, es decir, 1175,8 ha. El resultado coincide con la resta de superficies: 5670,9 − 4495,1 = 1175,8.

**Qué vimos y qué significa.** El terreno no quemado no es una sola parcela, sino cientos de parcelas de distinto tamaño, desde grandes hasta franjas estrechas a lo largo de los límites de los incendios. La parcela más grande está en el oeste del cuadrado. Volveremos a ella en el paso trece.

### Paso 11. Calculamos las proporciones de las clases en el terreno no quemado

**Qué hacemos y para qué.** La herramienta `Zonal histogram` cuenta cuántas celdas con cada valor del raster hay dentro de un polígono. La ejecutamos tres veces, una para cada fecha.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `zonal histogram`; en el grupo `Raster analysis`, doble clic en `Zonal histogram` | la ventana de la herramienta |
| 2 | `Raster layer` | elegir `class_2024` | |
| 3 | `Band number` | dejar `Band 1` | |
| 4 | `Vector layer containing zones` | elegir `unburnt_land_10km` | |
| 5 | `Output column prefix` | dejar `HISTO_` | |
| 6 | `Output zones`, botón `…` | `Save to File…` → `bustantigo/work/`, nombre `unburnt_class_2024`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 7 | ventana | `Run`; no cerrar la ventana | la capa `unburnt_class_2024` |
| 8 | la misma ventana, pestaña `Parameters` | `Raster layer` → `class_2021`; nombre del fichero → `unburnt_class_2021` → `Run` | la capa `unburnt_class_2021` |
| 9 | la misma ventana | `Raster layer` → `class_2012`; nombre del fichero → `unburnt_class_2012` → `Run` y después `Close` | la capa `unburnt_class_2012` |
| 10 | panel `Layers` | clic derecho en la capa `unburnt_class_2024` → `Open Attribute Table`; lo mismo con las otras dos | tres tablas de una fila |

En la tabla de atributos, las columnas `HISTO_0`, `HISTO_1`, `HISTO_2` y `HISTO_3` contienen el número de celdas de cada clase, y la columna `HISTO_NODATA`, el número de celdas sin valor. En las tablas de 2012 y 2021 no está la columna `HISTO_0`: las celdas sin puntos de vegetación no tienen valor en esos rasters y están contadas en la columna `HISTO_NODATA`.

Apuntamos los valores:

| Clase | 2012 | 2020–21 | 2024 |
|---|---|---|---|
| sin puntos de vegetación | 1 694 771 | 731 848 | 449 746 |
| 1, vegetación baja | 16 102 | 769 215 | 894 404 |
| 2, matorral | 152 820 | 355 132 | 477 039 |
| 3, árboles | 17 773 | 25 271 | 60 277 |
| total de celdas | 1 881 466 | 1 881 466 | 1 881 466 |

**Comprobación.** La suma de cada columna es igual en las tres fechas: 1 881 466 celdas. La superficie correspondiente es 1 881 466 × 6,25 m² = 1175,9 ha. Coincide con la superficie del terreno no quemado, 1175,8 ha, salvo por las celdas del borde.

Pasamos el número de celdas a proporciones: el número de celdas de cada clase se divide entre 1 881 466.

| Clase | 2012 | 2020–21 | 2024 |
|---|---|---|---|
| sin puntos de vegetación | 90,1 % | 38,9 % | 23,9 % |
| vegetación baja | 0,9 % | 40,9 % | 47,5 % |
| matorral | 8,1 % | 18,9 % | 25,4 % |
| árboles | 0,9 % | 1,3 % | 3,2 % |

**Qué vimos y qué significa.** Tenemos las proporciones de las tres fechas con una misma escala. Su análisis es el contenido del paso siguiente.

### Paso 12. Obtenemos el límite de cambio detectable

**Qué hacemos y para qué.** A la proporción de matorral según el tercer vuelo le restamos la proporción de matorral según el segundo, en el terreno donde no ha habido incendios.

| | 2020–21 | 2024 | Diferencia |
|---|---|---|---|
| matorral en el terreno no quemado | 18,9 % | 25,4 % | +6,5 p. p. |

La abreviatura «p. p.» significa puntos porcentuales: así se llama la diferencia entre dos proporciones expresadas en tanto por ciento.

**El límite de cambio detectable de la proporción de matorral entre el segundo y el tercer vuelo es de 6,5 puntos porcentuales.** El tercer vuelo, incluso diezmado hasta un punto por metro cuadrado, detecta matorral en una proporción mayor del terreno no quemado que el segundo. La diferencia es grande.

Volvamos a la primera fila de la tabla de proporciones. Las celdas sin puntos de vegetación son el 38,9 % según el segundo vuelo y el 23,9 % según el tercero. Por tanto, el tercer vuelo sigue detectando vegetación donde el segundo no detecta nada. El diezmado ha igualado la densidad de puntos, pero no ha igualado los vuelos en sí. Qué parte de estos 6,5 p. p. se debe al instrumento y a la estación, qué parte al crecimiento del matorral en tres años y medio y qué parte a la actividad humana, no se puede establecer con nuestros datos.

De aquí sale una regla: un cambio de la proporción de matorral entre el segundo y el tercer vuelo que no supere 6,5 p. p. no lo consideramos un cambio.

Ahora, el primer vuelo. En el mismo terreno no quemado detectó matorral en el 8,1 % de las celdas, y el segundo, en el 18,9 %. La diferencia es de 10,8 p. p. Es mayor que entre el segundo y el tercer vuelo, y la causa se ve en la primera fila de la tabla: según el primer vuelo, el 90,1 % del terreno no quemado no tiene puntos de vegetación. La decisión tomada con los rasters de altura ya hechos se confirma con un número: el primer vuelo no se puede comparar directamente con los posteriores.

El resultado lo apuntamos en el fichero `bustantigo/log.txt` enseguida, antes de examinar nada en las áreas quemadas. El texto de la anotación está en el paso catorce.

### Paso 13. Examinamos una parcela no quemada en la ortofoto

**Qué hacemos y para qué.** Ya tenemos el número. Ahora hay que entender a qué corresponde sobre el terreno. Tomamos la parcela no quemada más grande y comparamos en ella dos ortofotos y dos rasters de clases. La parcela la elegimos con una regla, la más grande por superficie, para que la elección no dependa de lo que nos haya llamado la atención en el mapa.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `multipart to singleparts`; doble clic en `Multipart to singleparts` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `unburnt_land_10km` | |
| 3 | `Single parts`, botón `…` | `Save to File…` → `bustantigo/work/`, nombre `unburnt_parts`, tipo `GPKG files (*.gpkg)` → `Save` → `Run` → `Close` | la capa `unburnt_parts`: cada parcela es un objeto aparte |
| 4 | panel `Layers` | hacer clic en `unburnt_parts` para que sea la capa activa | |
| 5 | menú `Edit` → `Select` | `Select Features by Expression…` | la ventana de la expresión |
| 6 | cuadro de la expresión | escribir `$area = maximum($area)` → `Select Features` → `Close` | un objeto seleccionado, en amarillo |
| 7 | menú `View` | `Zoom to Selection` | la parcela no quemada más grande, a toda pantalla |
| 8 | panel `Layers` | clic derecho en la capa `unburnt_parts` → `Properties…` → `Symbology` → clic en `Simple Fill` → `Fill style`: `No Brush`; `Stroke color`, rojo; `Stroke width`, `0.6` → `OK` | de las parcelas solo queda el contorno |

![Figura 1. Las parcelas no quemadas sobre la ortofoto: manchas rojas por todo el cuadrado; la parcela más grande, en el oeste, seleccionada en amarillo; en el centro, el perímetro azul del área quemada de 2026.](../../images/ch07-03-01-unburnt-land.jpg)

*Figura 1. El terreno no quemado del estudio: la capa `unburnt_parts` antes de cambiar su estilo, con la parcela más grande seleccionada en amarillo. El perímetro azul es el área quemada de 2026. Captura de pantalla de la autora, QGIS. Ortofoto PNOA CC-BY 4.0 scne.es.*

Determinamos la superficie de la parcela seleccionada: herramienta `Identify Features`, clic en la parcela → apartado `(Derived)` → la línea `Area (Cartesian)` muestra unos `2 744 000 m²`. Son 274,4 ha, casi la cuarta parte de todo el terreno no quemado.

Después, bajo el contorno de la parcela, activamos las capas en este orden:

| N.º | Qué activar | En qué fijarse |
|---|---|---|
| 1 | `ortho_2020`, después `ortho_2024`, varias veces de una a otra | qué ha cambiado sobre el terreno en cuatro años |
| 2 | `ortho_2020` y, encima, `class_2021`; para `class_2021`, en el panel `Layer Styling` (tecla `F7`), poner `Opacity` al `50 %` | si el naranja coincide con las manchas oscuras de matorral de la imagen |
| 3 | `ortho_2024` y, encima, `class_2024`, también al `50 %` | lo mismo para el tercer vuelo |

Nos acercamos al punto `685450,4800650` y fijamos la escala `1:5000`.

**Qué vimos y qué significa.** La parcela no quemada más grande es una loma con aerogeneradores: aquí hay caminos abiertos, plataformas para los aerogeneradores y una subestación. En las dos ortofotos se ven hierba baja y manchas oscuras dispersas de matorral a lo largo de los arroyos.

En el borde sur, ya en otra parcela no quemada vecina, cerca del punto `685450,4800650`, apareció entre 2020 y 2024 un rectángulo claro de límites rectos, de unos 280 × 280 m. En la ortofoto de 2020, en ese sitio hay verde oscuro; en la de 2024, una superficie clara y segada. Aquí no hubo incendio: la vegetación se eliminó con maquinaria.

Los rasters de clases reflejan este cambio. Dentro del rectángulo, la capa `class_2021` tiene bastantes más celdas amarillas y naranjas que la capa `class_2024`, en la que casi todas las celdas son grises, es decir, el láser no ha detectado nada por encima de 15 cm.

Esto confirma la advertencia escrita en el plan: el terreno no quemado no se queda sin cambios. Desbroces así entran en nuestro límite y reducen en él la proporción de matorral.

En la ortofoto de 2024, las sombras son largas y apuntan al este; por tanto, la imagen se tomó por la tarde. Las sombras de los aerogeneradores llegan al centenar de metros. A los vuelos láser las sombras no les afectan, porque el láser es él mismo la fuente de la radiación. Pero en la ortofoto es fácil tomar una sombra por matorral oscuro.

### Paso 14. Lo apuntamos en el diario y guardamos el proyecto

**Qué hacemos y para qué.** El resultado de la lección lo apuntamos en el diario del proyecto antes de examinar las clases en las áreas quemadas. La anotación deja constancia de con qué herramientas y con qué parámetros se han obtenido los rasters y qué valor del límite se ha obtenido.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | editor de texto | abrir `bustantigo/log.txt` | el diario del proyecto |
| 2 | final del fichero | añadir el bloque de abajo, con nuestras fechas y números en lugar de `<date>` y `...` | una anotación nueva |
| 3 | editor | guardar el fichero | |
| 4 | QGIS, menú `Project` | `Save` | el proyecto, guardado |

```
## Vegetation classes at three laser dates and the limit of detectable change — <date>
- third coverage: 102 sheets with study land, data/lidar3_<date>/ (list in research/data-register.md)
- batch, files read from the folder: Thin (by skipping points), every 5th point: work/lidar3_thin/thin_1..102.laz; Assign projection EPSG:25829: work/lidar3_crs/crs_1..102.laz; Height above ground (using triangulation), Z replaced: work/lidar3_hag/hag_1..102.laz
- Build virtual point cloud: work/hag_2024.vpc
- Point cloud density, 2.5 m, tile 1000 m, origin 683000 / 4796000, classes 3-5: work/n_veg_all.tif; with Z >= 0.5: work/n_h05_all.tif; with Z >= 5: work/n_h5_all.tif
- class 2024 = (n_veg > 0) + (n_h05 > 0) + (n_h5 > 0): work/class_2024.tif; class 2012, 2021 = 1 + (h >= 0.5) + (h >= 5): work/class_2012.tif, work/class_2021.tif
- unburnt land = land_10km minus burnt_land_10km, dissolved: work/unburnt_land_10km.gpkg, 1175.8 ha
- Zonal histogram on unburnt land, cells (none / low / shrub / trees): 2012 ...; 2020-21 ...; 2024 ...
- shrub share on unburnt land: 2012 ... %, 2020-21 ... %, 2024 ... %
- limit of detectable change of the shrub share, second against thinned third coverage: ... percentage points
- seen on orthophotos 2020 and 2024: the largest unburnt piece (274.4 ha) is a ridge with wind turbines, short grass on both dates; on the neighbouring unburnt piece, near 685450, 4800650, vegetation was cleared by machine between the two dates
- written before any class on burnt land is read
```

## Qué ha salido y qué significa

Proporciones de las clases en el terreno no quemado del estudio, de 1175,8 ha, según los tres vuelos y con una misma escala:

| Clase | 2012 | 2020–21 | 2024, diezmado |
|---|---|---|---|
| sin puntos de vegetación | 90,1 % | 38,9 % | 23,9 % |
| vegetación baja, por debajo de 0,5 m | 0,9 % | 40,9 % | 47,5 % |
| matorral, 0,5–5 m | 8,1 % | 18,9 % | 25,4 % |
| árboles, desde 5 m | 0,9 % | 1,3 % | 3,2 % |

**El límite de cambio detectable de la proporción de matorral entre el segundo y el tercer vuelo es de 6,5 puntos porcentuales.** Allí donde no ha habido incendios, el tercer vuelo muestra 6,5 p. p. más de matorral que el segundo. Una diferencia menor en un área quemada no podremos distinguirla de la diferencia entre los propios vuelos.

**El diezmado no ha igualado los vuelos.** Esperábamos que, con la misma densidad, un punto por metro cuadrado, los dos vuelos dieran una imagen parecida. No ha sido así: el tercer vuelo detecta vegetación en el 76,1 % del terreno no quemado, y el segundo, en el 61,1 %. Las causas de la diferencia no las hemos separado: en ella entran el instrumento, la estación, el crecimiento de la vegetación y la actividad humana.

**El primer vuelo no sirve para la comparación.** Entre el primer y el segundo vuelo, la proporción de matorral en el mismo terreno no quemado difiere en 10,8 p. p., y nueve décimas de ese terreno no tienen puntos de vegetación según el primer vuelo.

**El terreno no quemado cambia también sin incendios.** Junto a la parcela no quemada más grande, la vegetación se eliminó con maquinaria entre 2020 y 2024.

**Qué aporta esto a la investigación.** Tenemos mapas de clases de tres fechas para toda la zona y un número que indica hasta qué punto podemos fiarnos de la comparación entre fechas. En el plan de la investigación, para la conclusión «el matorral ha vuelto» se fija una tolerancia de 10 p. p. El límite de 6,5 p. p. es menor que la tolerancia, pero comparable en magnitud. Por tanto, una comparación «antes y después» entre el segundo y el tercer vuelo solo mostrará con fiabilidad los cambios grandes. La comparación entre parches quemados y no quemados dentro de un mismo vuelo no depende de este límite: en ella intervienen un solo instrumento y un solo vuelo. En esa comparación se basará la respuesta principal de la investigación.

**Limitaciones.**

- El límite se ha medido con todo el terreno no quemado en conjunto. En él entran a la vez la diferencia de instrumentos, el crecimiento de la vegetación en tres años y medio y los desbroces. Estas componentes no las podemos separar.
- El terreno no quemado se diferencia del quemado por sus laderas y por su uso. El límite caracteriza la comparabilidad de dos vuelos y no es una muestra del estado del terreno sin incendios para cada ladera. Esa muestra, teniendo en cuenta la orientación y la pendiente, se determina al responder a las preguntas de la investigación.
- El diezmado no se reproduce exactamente, celda a celda: los resultados de dos ejecuciones difieren en décimas de punto. Es bastante menos que el límite.
- La altura sobre el terreno se ha calculado para cada hoja por separado, así que en los límites de las hojas está determinada con menos fiabilidad.
- Las clases de los puntos del tercer vuelo son provisionales (NPC01).
- En la ortofoto se ha examinado una sola parcela no quemada de muchas.
- El día de vuelo del tercer vuelo solo está establecido con exactitud para una hoja: el 22 de julio de 2024. Sobre toda la zona, el vuelo duró más de un día. Los días de vuelo de cada hoja se apuntan en el registro de datos antes de calcular, para las respuestas, el número de años desde el incendio.

## Tres preguntas

1. ¿Por qué el límite se mide en el terreno no quemado y no en todo el terreno del estudio?

   :::{dropdown} Respuesta
   En un área quemada, la diferencia entre fechas es precisamente lo que queremos averiguar. Si midiéramos ahí la diferencia entre vuelos, no se podría separar del efecto del incendio. El terreno no quemado responde a otra pregunta: qué «cambio» mostrarán dos vuelos allí donde no hubo incendio.
   :::

2. La proporción de matorral en uno de los parches quemados ha cambiado entre 2021 y 2024 en una magnitud menor que el límite. ¿Qué conclusión sacamos?

   :::{dropdown} Respuesta
   Que no se ha detectado ningún cambio. No afirmamos que el matorral no haya cambiado; afirmamos que los dos vuelos no permiten distinguir ese cambio de su propia diferencia.
   :::

3. ¿Por qué en el procesamiento por lotes está desmarcada la casilla `Load layers on completion`?

   :::{dropdown} Respuesta
   Los resultados nos hacen falta como ficheros para el paso siguiente, no como capas en el mapa. Si se cargaran en el proyecto 102 nubes de puntos, QGIS empezaría a crear para cada una una copia de visualización, y el trabajo se pararía durante mucho tiempo.
   :::

## Por qué podemos fiarnos

- **El método se comprobó en una sola hoja** antes del procesamiento por lotes: se hizo en la lección anterior.
- **El procesamiento por lotes se ha comprobado contando ficheros:** 102 ficheros a la entrada y 102 ficheros después de cada paso.
- **La malla se ha comprobado con las propiedades del raster:** los límites de los rasters son kilómetros enteros, la celda mide 2,5 m y las líneas de la malla coinciden con las de los rasters de los dos primeros vuelos.
- **Una hoja se ha cotejado con la lección anterior:** la diferencia es de décimas de punto, y su causa se conoce.
- **La superficie del terreno no quemado se ha obtenido de dos maneras,** restando superficies y contando celdas, y los resultados coinciden.
- **El límite está apuntado antes de las respuestas:** en esta lección no hemos examinado el terreno quemado.
- **La parcela para el examen se eligió con una regla,** la más grande por superficie, antes de examinarla.
- **Qué no se ha comprobado.** Cómo de correctas son las clases de los puntos NPC01; qué ha cambiado en las demás parcelas no quemadas; los días de vuelo del tercer vuelo para todas las hojas.

## Dato curioso

En la ortofoto de 2024, los aerogeneradores proyectan sombras de más de cien metros. Por la sombra se puede estimar la hora de la toma sin recurrir a los metadatos. La sombra apunta al este, así que el Sol estaba al oeste y la imagen se tomó por la tarde. La sombra es varias veces más larga que la torre, así que el Sol estaba bajo sobre el horizonte.

## Trucos de programador

- **Primero un fichero, después cien.** El procesamiento por lotes repite una operación ya comprobada. Un error en un parámetro que no se ha visto en un fichero se repetirá ciento dos veces en el lote.
- **La tabla del lote sirve como registro.** El fichero guardado de la tabla muestra qué se ejecutó exactamente, también al cabo de un mes, cuando se han olvidado los detalles.
- **La ejecución en paralelo no garantiza el orden.** Un programa que trabaja en varios hilos es más rápido, pero el orden de sus resultados puede cambiar de una ejecución a otra. Todo lo que depende del orden hay que comprobarlo con una segunda ejecución.
- **Los resultados intermedios se guardan en carpetas aparte.** Los cien ficheros de cada paso están en su propia carpeta, y un paso que ya no hace falta se puede mover entero al archivo.
- **Un objeto da una fila.** Antes de contar por zonas, los polígonos se unen, y no hay que sumar cientos de filas.

## Términos nuevos

| Término | Significado |
|---|---|
| procesamiento por lotes (batch processing) | la ejecución de una herramienta sobre muchos ficheros según una tabla rellenada de antemano |
| `Fill Down` | orden que copia el valor de la primera fila de la tabla del lote en todas las demás filas |
| hilo (thread) | una de las partes de un programa que se ejecutan a la vez |
| nube de puntos virtual (virtual point cloud, VPC) | un fichero con la lista de las hojas de una nube de puntos y sus límites; permite trabajar con las hojas como con una sola capa |
| límite de cambio detectable | la diferencia entre dos vuelos allí donde no se esperan cambios; una diferencia menor no se puede distinguir de la diferencia entre los vuelos |
| punto porcentual (p. p.) | la diferencia entre dos proporciones expresadas en tanto por ciento: 15 % − 12 % = 3 p. p. |
| `Zonal histogram` | herramienta que cuenta el número de celdas de cada valor de un raster dentro de un polígono |
| terreno no quemado | el terreno del estudio en el que, según nuestro calendario del fuego, no ha habido incendios desde 1985 |

## Errores posibles

- **En la tabla del lote hay más de 102 filas.** En la carpeta de las hojas se han quedado copias `.copc.laz`, y han entrado en la selección. Hay que hacer clic a la izquierda en la fila sobrante y pulsar el icono `Remove row(s)` de encima de la tabla. Si el lote ya se ha ejecutado, hay que quitar el resultado sobrante de la carpeta `lidar3_thin`: en ella debe haber 102 ficheros.
- **En la tabla se han quedado filas vacías.** Hay que seleccionarlas y borrarlas con el icono `Remove row(s)`.
- **Los nombres de los resultados son rutas largas con barras.** En la ventana `Autofill settings` está elegido el modo `Fill with parameter values`. Hay que repetir la elección del nombre con el modo `Fill with numbers`.
- **El lote tarda muchísimo, y en el panel `Layers` aparecen decenas de capas.** No se ha desmarcado la casilla `Load layers on completion`. Hay que esperar a que termine, después reunir las capas en un grupo y ocultarlo; los ficheros de resultado sirven.
- **Una de las filas del lote ha terminado con un error.** Al final, QGIS informa del número de la fila. Hay que ejecutar la herramienta de la manera normal para ese único fichero y darle el mismo nombre de resultado.
- **Los límites del raster del número de puntos no coinciden con kilómetros enteros.** En el campo `Input layer` no está elegida la capa `hag_2024`, o no están rellenos los campos `X origin` e `Y origin`.
- **En la tabla de `Zonal histogram` hay más columnas de las esperadas.** El raster de clases se ha calculado con otra expresión. Hay que revisar la expresión del paso ocho o del nueve.
- **La superficie del terreno no quemado difiere de 1175,8 ha.** En el paso diez están intercambiadas `Input layer` y `Overlay layer`.

## Ejercicio

En el paso trece se seleccionó la parcela no quemada más grande. Calculamos las proporciones de las clases de 2020–2021 y de 2024 solo para ella: en la ventana `Zonal histogram`, en el campo `Vector layer containing zones`, elegimos `unburnt_parts` y marcamos la casilla `Selected features only`; el resultado lo dejamos como capa temporal. ¿Ha aumentado o disminuido el matorral en esta parcela, y concuerda eso con lo que vimos en la ortofoto?

:::{dropdown} Respuesta
En la parcela más grande, de 274,4 ha (439 008 celdas), el matorral ocupaba el 5,7 % en 2020–2021 (24 939 celdas) y el 8,9 % en 2024 (39 044 celdas). Su proporción ha aumentado 3,2 p. p., es decir, menos que en todo el terreno no quemado. Esto concuerda con la ortofoto: en la loma de los aerogeneradores, con caminos y hierba baja, hay poco matorral en las dos fechas. El desbroce que vimos está en la parcela vecina y no entra en este recuento.
:::

## Lo que ya sabemos hacer

- Ejecutar una herramienta por lotes sobre un centenar de ficheros y comprobar que se han procesado todos.
- Reunir un centenar de hojas de una nube de puntos en una sola capa.
- Llevar tres vuelos a una misma escala de clases.
- Calcular las proporciones de las clases dentro de un polígono.
- Medir el límite de cambio detectable y apuntarlo antes de obtener las respuestas.
- Contrastar el número obtenido con ortofotos de dos fechas.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| 102 hojas de la nube de puntos del tercer vuelo | `bustantigo/data/lidar3_<date>/` |
| `square_10km_wgs84.geojson`: el perímetro del cuadrado en grados | `bustantigo/work/` |
| `thin_1…102.laz`, `crs_1…102.laz`, `hag_1…102.laz`: hojas de trabajo | `bustantigo/work/lidar3_thin/`, `lidar3_crs/`, `lidar3_hag/` |
| `hag_2024.vpc`: la nube de puntos virtual | `bustantigo/work/` |
| `n_veg_all.tif`, `n_h05_all.tif`, `n_h5_all.tif`: rasters del número de puntos | `bustantigo/work/` |
| `class_2012.tif`, `class_2021.tif`, `class_2024.tif`: las clases en tres fechas | `bustantigo/work/` |
| `unburnt_land_10km.gpkg`, `unburnt_parts.gpkg`: el terreno no quemado | `bustantigo/work/` |
| `unburnt_class_2012.gpkg`, `unburnt_class_2021.gpkg`, `unburnt_class_2024.gpkg`: recuento de celdas | `bustantigo/work/` |
| el proyecto con todas las capas | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

Una vez comprobado el resultado, las carpetas `lidar3_thin` y `lidar3_crs` se pueden mover al archivo: a partir de aquí solo hacen falta las hojas de la carpeta `lidar3_hag`.

## Fuentes

1. Repositorio del proyecto: plan de la investigación, `research/analysis-plan.md`, apartado 8.3 y tabla de comprobaciones (comparabilidad de los vuelos láser).
2. Repositorio del proyecto: registro de datos, `research/data-register.md`, apartado del tercer vuelo láser: 102 hojas, tamaños y sumas de control.
3. Instituto Geográfico Nacional. Servicio WMS «PNOA histórico», capas `PNOA2020` y `OrtoExpeditaLIDAR2024`: <https://www.ign.es/wms/pnoa-historico> — comprobado sobre la zona del estudio el 28 de diciembre de 2026.
4. Centro Nacional de Información Geográfica. Centro de Descargas: manual de descarga automática, <https://centrodedescargas.cnig.es/CentroDescargas/txtInfoDesc/ManualDescargaAutomatica_ES.pdf> ; preguntas frecuentes (el registro es necesario a partir del vigésimo primer fichero), <https://centrodedescargas.cnig.es/CentroDescargas/faqs> — consultado el 28 de diciembre de 2026.
