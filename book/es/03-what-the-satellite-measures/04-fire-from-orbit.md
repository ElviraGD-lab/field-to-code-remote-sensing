---
title: "3.4 Fuego desde la órbita: los puntos VIIRS"
---

> **Ruta de la investigación.** Etapa 3 de 8: qué mide el satélite. Sabemos qué mide el satélite y cómo. Hoy miramos el fuego desde la órbita: los puntos de fuego activo. Dan la hora del incendio y una comprobación independiente para el futuro calendario del fuego.

## Dónde estamos

Todo lo que hemos tomado hasta ahora de los satélites es luz solar reflejada. Con ella se ve la zona quemada: una ladera quemada refleja poco en el `NIR` y más en el `SWIR`, y sigue así durante semanas y años. Pero sabemos también otra cosa: todo cuerpo emite por sí mismo, y cuanto más caliente está, más corta es la longitud de onda en la que más emite. El fuego de un incendio forestal, a 600–1000 K, emite con más fuerza en 2,9–4,8 µm: lo calculamos con la ley de Wien. Es decir, mientras la ladera arde, emite ella misma en el `TIR`, y un satélite con la banda adecuada puede notarlo.

Sobre la hora de nuestro incendio, de momento tenemos una sola línea: el registro de EFFIS, con inicio el 6 de abril de 2026 a la 01:30 y final el 7 de abril a las 04:04. De dónde salen esas horas, el registro no lo dice, y el propio sistema EFFIS advierte de que sus fechas pueden no coincidir con el inicio y el final reales del incendio. La pregunta de hoy: ¿cuándo hubo fuego en nuestra ladera, y cómo lo sabemos?

## Qué tendremos al final

- Los puntos de fuego activo del sensor VIIRS en toda España desde 2012: `data/firms_<date>/` y una sola capa de trabajo, `work/viirs_spain.gpkg`. En adelante, en el libro, «los puntos VIIRS».
- `work/viirs_near_294223.gpkg`: los puntos VIIRS junto a nuestra zona quemada en todos los años. En adelante, en el libro, «los puntos junto a la zona quemada».
- `work/viirs_294223.gpkg`: los puntos del incendio de 2026, repartidos por pasadas de los satélites. En adelante, en el libro, «los puntos del incendio de 2026».
- Una tabla de pasadas: a qué horas vieron los satélites fuego en la ladera.
- Una tabla de años: en qué años vieron los satélites fuego junto a nuestra zona quemada, y la comparación con los incendios que conocemos por EFFIS.

## Preparación

- El proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el panel `Layers` dejamos marcada la capa `effis_294223`. Las demás capas las desmarcamos: hoy solo estorbarían para ver los puntos.
- Una dirección de correo electrónico: a ella llegarán los enlaces a los ficheros.
- Una calculadora.

## Investigación

**Para qué lo necesita el proyecto.** Por dos razones.

La primera, las horas del incendio. El mapa de la zona quemada lo construiremos con dos imágenes: antes del incendio y después. La imagen anterior tiene que estar tomada cuando la ladera todavía no ardía. La posterior, cuando el fuego ya se había apagado y el humo se había disipado. Y entre una y otra no puede haber otro fuego en la ladera; si no, los dos incendios se fundirán en uno en el mapa. Para elegir las imágenes sin ir a ojo, hay que saber a qué horas hubo fuego en la ladera.

La segunda, la historia de la ladera. En la especificación técnica está escrito que la historia de incendios la construiremos nosotros mismos con imágenes Landsat, y que las bases ya hechas —EFFIS y los puntos de fuego VIIRS— las usaremos para comprobar si se nos ha escapado algún incendio. Hoy miramos por primera vez qué sabe esta segunda fuente de nuestra ladera.

**Qué se sabe: la zona quemada y el fuego son dos medidas distintas.**

- La zona quemada es una superficie que ha cambiado. El satélite la ve por la luz reflejada, de día, mientras no vuelva a cubrirse de vegetación.
- El fuego activo es lo que emite la propia llama. El satélite solo lo ve en los minutos en que pasa por encima del fuego, pero lo ve de día y de noche: al fuego no le hace falta el Sol.

**Qué se sabe: el sensor VIIRS.** VIIRS va a bordo de los satélites estadounidenses Suomi NPP, NOAA-20 y NOAA-21 [VI]. Para buscar fuego tiene dos bandas con un píxel de 375 m bajo el satélite [1]:

- I4: `TIR`, 3,55–3,93 µm;
- I5: `TIR`, 10,5–12,4 µm.

Para qué dos bandas nos lo dirá la ley de Wien; lo comprobaremos con la calculadora en el primer paso. Un píxel con fuego está mucho más «caliente» que sus vecinos en la banda I4, y en la banda I5, casi igual que ellos. El programa de la NASA compara cada píxel con sus vecinos en las dos bandas y así encuentra los píxeles con fuego [1]. Antes se descartan las nubes: bajo una nube no se busca fuego [1].

Cada satélite cruza el ecuador hacia las 13:30 de día y hacia la 01:30 de noche, hora local [VI]. La franja que VIIRS capta en una pasada tiene unos 3000 km de ancho [1], así que un mismo lugar entra también en las pasadas vecinas. Hacia el borde de la franja el píxel crece: de 375 m bajo el satélite a casi 800 m [1].

El resultado lo distribuye el servicio NASA FIRMS, en forma de puntos. Un punto es el centro de un píxel en el que se ha encontrado fuego [VI]. No el lugar del fuego, sino el centro del píxel.

![Un punto VIIRS es el centro del píxel; el fuego puede estar en cualquier parte del píxel](../../images/ch03-04-pixel-and-point.svg)

**Qué opciones hay.**

1. **Fiarnos del registro de EFFIS.** Dos números, inicio y final. Pero no sabemos cómo se han obtenido, y el propio EFFIS pide no fiarse de ellos.
2. **Los comunicados de los servicios de emergencia y la prensa.** Hablan de días, no de horas, y son un relato, no una medida.
3. **Los puntos de fuego activo.** Esto sí es una medida: cada punto lleva la hora de la pasada del satélite con precisión de minutos. Hay dos sensores: MODIS, con un píxel de 1 km, desde 2000, y VIIRS, con un píxel de 375 m, desde 2012 [2].

**Nuestra elección y por qué.** Los puntos VIIRS. El píxel de VIIRS es casi tres veces más pequeño que el de MODIS, y detecta mejor los fuegos pequeños, sobre todo de noche [VI]; y nuestra pregunta trata precisamente de quemas de pastos, que pueden ser pequeñas. Tomamos dos satélites: Suomi NPP, porque su serie es la más larga, desde el 20 de enero de 2012, y NOAA-20, desde el 1 de abril de 2018 [2]. El tercero, NOAA-21, funciona desde 2023 [2]; no lo tomamos, y ese es un límite del resultado de hoy: lo nombraremos en las conclusiones.

Pedimos de una vez toda España y todos los años. Para las horas del incendio de 2026 bastaría una semana. Pero el mismo fichero nos hará falta cuando comprobemos la historia de incendios en los dos concejos, y así no tendremos que pedirlo otra vez.

**Qué nos puede engañar (y cómo nos daremos cuenta).**

- **El punto no es el lugar del fuego.** El fuego está en algún sitio del píxel, y el punto, en su centro. Si arde junto al mismo borde de la zona quemada, el centro del píxel puede caer fuera del perímetro. Por eso buscamos puntos no solo dentro del perímetro, sino también cerca de él, hasta 375 m. Es una elección, no una ley: en los ejercicios comprobaremos si la respuesta cambia con 1000 m.
- **Que no haya punto no significa que no hubiera fuego.** El satélite mira unos minutos al día. Bajo una nube no se busca fuego. Un fuego débil, de día, cuesta distinguirlo del suelo calentado por el sol. Y en el fichero solo se apuntan los hallazgos: cuando el satélite pasó y no vio nada, no hay fila. Por eso decimos «los satélites vieron fuego a tales horas», y no «el fuego solo estuvo a estas horas».
- **La hora del fichero es UTC** [VI], el tiempo universal, no la hora española. Comprobación: pasamos cada pasada a hora local.
- **Distancias en grados.** Los puntos llegan en grados, y 375 son metros. Comprobación: antes de seleccionar, pasamos los puntos al sistema del proyecto, en metros.
- **El propio servicio avisa.** En la ficha de los datos, FIRMS escribe que los datos se dan «tal cual» y que toda la responsabilidad de su uso es del usuario [3]. Para nosotros, los puntos son testigos de hora y lugar que contrastamos con perímetros e imágenes, no un mapa del incendio.

## Cómo se hace

### Paso 1. En papel: por qué hay dos bandas

**Para qué.** Antes de pedir los datos, entender por qué el fuego se busca justo en estas dos bandas. Así será más fácil leer los campos del fichero.

**Data**

- Ley de Wien: la longitud de onda en la que un cuerpo emite con más fuerza ≈ 2898 / T µm; T es la temperatura en kelvin. Y, al revés, T ≈ 2898 / longitud de onda.
- Banda I4: 3,55–3,93 µm. Banda I5: 10,5–12,4 µm [1].

1. ¿Un cuerpo a qué temperatura emite con más fuerza en los extremos de la banda I4? Con la calculadora: 2898 / 3,93 = 737 K y 2898 / 3,55 = 816 K.
2. Recordamos el suelo de la ladera: a 15 °C, es decir, 288 K, emite con más fuerza hacia 2898 / 288 = 10,06 µm.

**Comprobación.** 737–816 K es el centro del intervalo de un incendio forestal, 600–1000 K. La banda I4 está colocada donde el fuego emite con más fuerza. Y la banda I5 está junto a los 10 µm, donde emite con más fuerza el suelo normal. Por eso el fuego se delata en I4 y casi no cambia I5: si un píxel está igual de «caliente» en las dos bandas, es simplemente suelo templado; si solo en I4, algo arde en él.

### Paso 2. Pedimos los puntos a FIRMS

**Para qué.** Tener nuestra propia copia de las medidas. Los puntos de más de siete días FIRMS no los da como fichero ya hecho: escribimos una solicitud, el servicio prepara un archivo y nos manda un correo con el enlace [2].

**Data**

- NASA FIRMS, Archive Download: <https://firms.modaps.eosdis.nasa.gov/download/> [2].
- Fuentes: `VIIRS S-NPP 375m` (desde el 20 de enero de 2012) y `VIIRS NOAA-20 375m` (desde el 1 de abril de 2018) [2].
- Condiciones: la NASA distribuye estos datos de forma abierta y libre; al usarlos, citamos la fuente, NASA FIRMS [3]. En los pies de figura escribimos solo «Datos: NASA FIRMS»; la fórmula completa que pide el servicio es: «We acknowledge the use of data and/or imagery from NASA's Fire Information for Resource Management System (FIRMS) (https://earthdata.nasa.gov/firms), part of NASA's Land, Atmosphere Near real-time Capability for Earth observations (LANCE) (https://earthdata.nasa.gov/lance) and NASA's Earth Science Data and Information System (ESDIS).»

1. Abrimos la página y entramos como ella propone: con una cuenta de Earthdata o con el código que el servicio envía al correo [2].
2. Creamos una solicitud: zona, toda España; fuente, `VIIRS S-NPP 375m`; fechas, de la primera disponible a la última; formato, shapefile.
3. Creamos una segunda solicitud igual para la fuente `VIIRS NOAA-20 375m`.
4. Esperamos los correos. El enlace no llega enseguida, sino cuando el servicio ha procesado la solicitud. Con cada enlace descargamos un archivo; son dos: `DL_FIRE_SV-C2_<number>.zip` y `DL_FIRE_J1V-C2_<number>.zip`. `SV` en el nombre es Suomi NPP; `J1V`, NOAA-20; `<number>`, el número de nuestra solicitud [3].
5. Dentro de la carpeta `bustantigo/data/` creamos la carpeta `firms_<date>` con la fecha de descarga, por ejemplo `firms_2026-11-06`. Movemos ahí los dos archivos y los descomprimimos en el mismo sitio: en macOS, doble clic en el archivo en Finder. Windows: botón derecho en el archivo → `Extract All…`. Linux: botón derecho → `Extract Here`.

**Comprobación.** En la carpeta `data/firms_<date>/` hay dos carpetas: `DL_FIRE_SV-C2_<number>` y `DL_FIRE_J1V-C2_<number>`. En cada una, un fichero `Readme.txt` y dos capas en formato shapefile, `fire_archive_…` y `fire_nrt_…`, cada una con los ficheros `.shp`, `.shx`, `.dbf`, `.prj` y `.cpg`.

Por qué hay dos capas. `fire_nrt` son datos recientes, near real-time: se hacen en las horas siguientes a la pasada. `fire_archive` son las mismas medidas procesadas de nuevo, ya sin prisa; al cabo de unos meses sustituyen a las recientes [2, 3]. Abril de 2026 hace tiempo que está en el archivo, así que trabajamos solo con las capas `fire_archive_…`.

`Readme.txt` es la ficha de los datos. Tiene una sola línea con una dirección: `https://firms.modaps.eosdis.nasa.gov/download/Readme.txt`. Desde diciembre de 2026 esa página ya no existe, pero su versión del 30 de mayo de 2024 está guardada en Web Archive: <https://web.archive.org/web/20240530124249/https://firms.modaps.eosdis.nasa.gov/download/Readme.txt>. Es anterior a nuestros ficheros: todavía dice que no hay datos de archivo de NOAA-20, y ahora sí los hay: los hemos descargado. Abrimos esa copia en el navegador y leemos cómo se llaman los ficheros, en qué se diferencia `fire_nrt` de `fire_archive`, en qué sistema de coordenadas están los puntos (WGS 84, grados) y la advertencia del servicio: los datos se dan «tal cual» [3].

### Paso 3. Abrimos los puntos y leemos la tabla

**Para qué.** Ver qué hay apuntado de cada punto antes de seleccionar nada.

1. Abrimos el proyecto `bustantigo.qgz`.
2. Menú `Layer` → `Add Layer` → `Add Vector Layer…`
3. En el campo `Source` pulsamos `…`, abrimos la carpeta `data/firms_<date>/DL_FIRE_SV-C2_<number>/` y elegimos el fichero `fire_archive_SV-C2_<number>.shp`. Pulsamos `Add`.
4. No cerramos la ventana. En el campo `Source` volvemos a pulsar `…`, abrimos la carpeta `data/firms_<date>/DL_FIRE_J1V-C2_<number>/` y elegimos el fichero `fire_archive_J1V-C2_<number>.shp`. Pulsamos `Add` y después `Close`.
5. Botón derecho en la capa `fire_archive_SV-C2_<number>` → `Show Feature Count`. Botón derecho en la capa `fire_archive_J1V-C2_<number>` → `Show Feature Count`.

El mapa se ha llenado de puntos: son todos los píxeles en los que los dos satélites encontraron fuego en España en catorce años. A nosotros, la capa de Suomi NPP nos da 236 881 puntos, del 20 de enero de 2012 al 30 de junio de 2026; la de NOAA-20, 152 341, del 1 de abril de 2018 al 31 de julio de 2026. A ti te saldrán más puntos: el archivo crece.

Ahora, la tabla. Botón derecho en la capa `fire_archive_SV-C2_<number>` → `Open Attribute Table`. Una fila, un punto. Estos son los campos que necesitamos y cómo se leen [VI]:

| Campo | Qué contiene |
|---|---|
| `LATITUDE`, `LONGITUDE` | centro del píxel con fuego, en grados |
| `ACQ_DATE` | fecha de la pasada |
| `ACQ_TIME` | hora de la pasada en UTC, con cuatro cifras: `0129` es la 01:29 |
| `SATELLITE` | satélite: `SNPP`, Suomi NPP; `N20`, NOAA-20 |
| `SCAN`, `TRACK` | tamaño real del píxel, de través y a lo largo de la trayectoria, en kilómetros |
| `BRIGHTNESS` | temperatura de brillo del píxel en la banda I4, en kelvin |
| `BRIGHT_T31` | temperatura de brillo del mismo píxel en la banda I5, en kelvin |
| `FRP` | potencia que emite el fuego en el píxel, en megavatios (MW) |
| `CONFIDENCE` | confianza: `l`, baja; `n`, normal; `h`, alta |
| `DAYNIGHT` | `D`, pasada diurna; `N`, nocturna |
| `TYPE` | qué fuente de calor es: `0`, lo más probable es que arda vegetación |

**La temperatura de brillo** es la radiación convertida en grados: qué temperatura tendría que tener una superficie para emitir tanto como ha medido la banda. No es la temperatura de la llama, sino la de todo el píxel: en un cuadrado de 375 × 375 m el fuego puede ocupar unos pocos metros, y el resto es suelo normal. Los nombres `BRIGHTNESS` y `BRIGHT_T31` de nuestro fichero no dicen de qué banda se trata; que son I4 e I5 lo hemos sabido por la descripción de los campos de la NASA [VI], y lo veremos en los propios números cuando lleguemos a los puntos de nuestro incendio.

Miramos los tipos de los campos: cerramos la tabla, botón derecho en la capa `fire_archive_SV-C2_<number>` → `Properties…` → pestaña `Fields`. En la columna `Type`, `ACQ_DATE` tiene `Date`: una fecha de verdad, no un texto, como pasaba en la base de EFFIS. Con una fecha de verdad QGIS sabe calcular: sacar de ella el año o el mes. En cambio, `ACQ_TIME` tiene `String`: la hora está escrita como texto. Cerramos la ventana.

**Comprobación.** Las dos capas tienen el contador activado; a nosotros nos da `[236881]` y `[152341]`. En la tabla están los campos `ACQ_DATE`, `ACQ_TIME` y `SATELLITE`. El sistema de coordenadas de las capas es `EPSG:4326`: botón derecho en la capa → `Properties…` → pestaña `Information`.

### Paso 4. Una sola capa, en metros

**Para qué.** Necesitamos la distancia de los puntos al perímetro de la zona quemada en metros, y los puntos están en grados. Hasta ahora esa diferencia no nos molestaba: QGIS superponía las capas él solo en el mapa. Pero la herramienta con la que vamos a seleccionar los puntos por distancia mide en las unidades de la capa de puntos. En una capa en grados, el número 375 significaría 375 grados: más que toda la Tierra. Por eso primero reunimos los dos satélites en una sola capa y, a la vez, la pasamos al sistema del proyecto.

**Data**

- Las capas `fire_archive_SV-C2_<number>` y `fire_archive_J1V-C2_<number>`, las dos en `EPSG:4326`.

1. Menú `Processing` → `Toolbox`. Con teclas: macOS, `Cmd+Alt+T`; Windows y Linux, `Ctrl+Alt+T`.
2. En el campo de búsqueda, arriba en el panel `Processing Toolbox`, escribimos `merge`. En el grupo `Vector general` abrimos con doble clic `Merge vector layers`.
3. `Input layers`: pulsamos `…`, marcamos las capas `fire_archive_SV-C2_<number>` y `fire_archive_J1V-C2_<number>`, y solo esas. `OK`.
4. `Destination CRS`: pulsamos el icono de selección del sistema, a la derecha del campo, y buscamos `EPSG:32629 - WGS 84 / UTM zone 29N`. Cuando montamos las clases del último incendio, este campo no lo tocamos: todas las capas estaban ya en metros. Hoy es el que hace el trabajo principal.
5. `Merged`: pulsamos `…` → `Save to File…`, carpeta `bustantigo/work/`, nombre `viirs_spain.gpkg` → `Save`.
6. `Run`. Son casi cuatrocientos mil puntos, así que el cálculo tarda más de lo habitual: uno o dos minutos. Cuando abajo en la ventana aparezca el mensaje de que ha terminado, `Close`.

En el proyecto ha aparecido la capa `viirs_spain`. Las dos capas de origen ya no hacen falta: botón derecho en `fire_archive_SV-C2_<number>` → `Remove Layer…`; lo mismo con `fire_archive_J1V-C2_<number>`. Los ficheros se quedan en `data/`, intactos.

**Comprobación.** Botón derecho en la capa `viirs_spain` → `Show Feature Count`. A nosotros nos da `[389222]`: 236 881 + 152 341 = 389 222, no se ha perdido ni un punto. A ti, la suma de tus dos contadores. Botón derecho en la capa → `Properties…` → pestaña `Information`: en el apartado `Coordinate Reference System (CRS)`, `EPSG:32629`. Al final de la tabla de la capa han aparecido dos campos nuevos: `layer`, el nombre de la capa de la que viene el punto, y `path`, la ruta de su fichero. Los ha añadido la propia herramienta, igual que la otra vez.

### Paso 5. Los puntos junto a nuestra zona quemada

**Para qué.** De los cuatrocientos mil puntos, quedarnos con los que pueden tener que ver con nuestra ladera: dentro del perímetro de la zona quemada y a no más de 375 m de él.

Ya sabemos seleccionar objetos por su posición: así buscamos las zonas quemadas de EFFIS que cortan nuestro perímetro. Hoy la condición es otra: no «corta», sino «está a no más de tal distancia». Para eso hay una herramienta vecina, `Select within distance` [4].

**Data**

- La capa `viirs_spain`, `EPSG:32629`; el perímetro `effis_294223`, `EPSG:32629`.
- Distancia: 375 m, el tamaño del píxel de VIIRS bajo el satélite.

1. En el campo de búsqueda de `Processing Toolbox` escribimos `within distance`. En el grupo `Vector selection` abrimos con doble clic `Select within distance`.
2. `Select features from`: `viirs_spain`, la capa de la que seleccionamos.
3. `By comparing to the features from`: `effis_294223`, desde dónde medimos la distancia.
4. `Where the features are within`: `375`. A la derecha del número están las unidades; tiene que poner `meters`.
5. `Modify current selection by`: `creating new selection`.
6. `Run` y después `Close`.

![Ventana Select within distance: seleccionamos de la capa viirs_spain los puntos a no más de 375 metros del perímetro effis_294223](../../images/ch03-04-select-within-distance.jpg)

En el mapa, junto a la zona quemada, los puntos se han vuelto amarillos: están seleccionados. Los guardamos como capa aparte, igual que en su día guardamos un solo perímetro de toda la base de EFFIS.

7. Botón derecho en la capa `viirs_spain` → `Export` → `Save Selected Features As…`
8. `Format`: `GeoPackage`.
9. `File name`: pulsamos `…`, elegimos la carpeta `bustantigo/work/` y el nombre `viirs_near_294223`.
10. `Layer name`: `viirs_near_294223`.
11. `CRS`: `EPSG:32629 - WGS 84 / UTM zone 29N`.
12. Comprobamos que está marcada la casilla `Save only selected features`. `OK`.
13. Quitamos la selección: menú `Edit` → `Select` → `Deselect Features from All Layers`.
14. Desmarcamos la capa `viirs_spain` en el panel `Layers`: sigue en el proyecto, pero ya no se dibuja, y el mapa vuelve a moverse con rapidez.
15. Botón derecho en la capa `viirs_near_294223` → `Zoom to Layer(s)`.

![Puntos VIIRS junto a la zona quemada de 2026 en todos los años: dentro del perímetro y hasta 375 m de él. Datos: NASA FIRMS; perímetro © European Union, EFFIS](../../images/ch03-04-points-near-burn.jpg)

**Comprobación.** Botón derecho en la capa `viirs_near_294223` → `Show Feature Count`. A nosotros nos da `[151]`. Todos los puntos están sobre la zona quemada o justo en su borde.

Y aquí llega la primera sorpresa. Abrimos la tabla de la capa `viirs_near_294223` y hacemos clic en el encabezado de la columna `ACQ_DATE` para que las filas se ordenen por fecha. Buscábamos un incendio, el de abril de 2026. Y las primeras filas son de marzo de 2012. Los satélites vieron fuego en este sitio más de una vez. Vamos por orden: primero los años, después nuestro incendio.

### Paso 6. En qué años vieron aquí fuego los satélites

**Para qué.** Repartir los 151 puntos por años y compararlos con los incendios que ya conocemos por los perímetros de EFFIS.

En la tabla no hay año, hay fecha. Sacamos de la fecha un campo con el año, con la calculadora de campos, como hicimos con los campos de superficie.

1. La tabla de la capa `viirs_near_294223` está abierta. Activamos la edición: menú `Layer` → `Toggle Editing`.
2. En la barra de la tabla pulsamos `Open Field Calculator` (el icono del ábaco).
3. Está marcado `Create a new field`. `Output field name`: `year`. `Output field type`: `Integer (32 bit)`, número entero. En el cuadro de la expresión escribimos:

```
year("ACQ_DATE")
```

`year(...)` saca de la fecha solo el año. Funciona porque `ACQ_DATE` es una fecha de verdad. La línea `Preview`, abajo en la ventana, muestra el año de la primera fila de la tabla. Pulsamos `OK`.

4. Guardamos: menú `Layer` → `Toggle Editing` → `Save`. Cerramos la tabla.
5. Botón derecho en la capa `viirs_near_294223` → `Properties…` → pestaña `Symbology`.
6. En la lista de la parte superior de la ventana, en lugar de `Single Symbol`, elegimos `Categorized`.
7. `Value`: `year`.
8. Pulsamos `Classify` y después `OK`.

En el panel `Layers`, bajo la capa `viirs_near_294223`, ha aparecido la leyenda: seis años, cada uno con su color y su número de puntos entre corchetes (el contador lo activamos en el paso anterior).

![Puntos junto a la zona quemada, coloreados por años; en el panel Layers, el número de puntos de cada año. Datos: NASA FIRMS; perímetro © European Union, EFFIS](../../images/ch03-04-years-map.jpg)

**Comprobación.** A nosotros nos ha salido así. Los días los hemos leído en la tabla ordenada por `ACQ_DATE`.

| `year` | Días con puntos | Puntos | Qué sabemos por EFFIS |
|---|---|---|---|
| 2012 | 29 y 30 de marzo | 36 | nada: nuestra copia de la base de EFFIS empieza en 2016 |
| 2014 | 20 de marzo | 7 | nada: lo mismo |
| 2017 | 21–24 de abril; 23 de mayo | 52 y 1 | zona quemada del 20 de abril de 2017, 758 ha |
| 2021 | 24 de marzo | 3 | en la base no hay ninguna zona quemada de ese año que toque nuestro perímetro |
| 2023 | 31 de marzo | 3 | zona quemada del 29 de marzo de 2023, 1178 ha, que rozó nuestra ladera por el borde |
| 2026 | 6 y 7 de abril | 49 | nuestro incendio |
| suma | | 151 | |

Sumamos: 36 + 7 + 53 + 3 + 3 + 49 = 151. Qué significa esta tabla para la historia de la ladera lo veremos en las conclusiones. Ahora, nuestro incendio.

### Paso 7. Los puntos del incendio de 2026

**Para qué.** Separar los puntos de nuestro incendio y leer qué hay apuntado de él.

1. En el panel `Layers` seleccionamos la capa `viirs_near_294223`. Menú `Edit` → `Select` → `Select Features by Expression…`
2. En el cuadro de la izquierda escribimos:

```
"year" = 2026
```

El año, sin comillas: el campo `year` es un número.

3. Pulsamos `Select Features` y después `Close`.
4. Botón derecho en la capa `viirs_near_294223` → `Export` → `Save Selected Features As…`
5. `Format`: `GeoPackage`. `File name`: `…` → carpeta `bustantigo/work/`, nombre `viirs_294223`. `Layer name`: `viirs_294223`. `CRS`: `EPSG:32629 - WGS 84 / UTM zone 29N`. La casilla `Save only selected features` está marcada. `OK`.
6. Menú `Edit` → `Select` → `Deselect Features from All Layers`.
7. Desmarcamos la capa `viirs_near_294223` para ver solo los puntos de 2026.

**Comprobación.** Botón derecho en la capa `viirs_294223` → `Show Feature Count`: a nosotros nos da `[49]`.

Ahora leemos. Botón derecho en la capa `viirs_294223` → `Open Attribute Table`.

**Las fechas.** Hacemos clic en el encabezado `ACQ_DATE`. En la columna solo hay dos días: el 6 y el 7 de abril. No hemos indicado ni mes ni día, solo el año y el lugar. Es decir, en todo 2026, en lo que de él hay en nuestros ficheros, los satélites vieron fuego junto a la zona quemada solo en esas dos jornadas. No hubo otro fuego cerca: ni en los días anteriores a nuestro incendio ni después.

**Las dos bandas.** Hacemos clic dos veces en el encabezado `FRP` para que el punto más potente quede arriba. Tiene `FRP` 81,4 MW, `BRIGHTNESS` 367,0 K y `BRIGHT_T31` 307,95 K. Volvemos al primer paso: en la banda I4 el píxel está 59 kelvin más «caliente» que en la banda I5. El suelo normal daría números parecidos en las dos bandas. Ahora buscamos el punto más temprano, `ACQ_DATE` 6 de abril, `ACQ_TIME` `0129`: `BRIGHTNESS` 297,76 K, `BRIGHT_T31` 283,61 K, `FRP` 0,59 MW. La diferencia es de solo 14 kelvin, y la potencia, más de cien veces menor. Es el principio de todo: ya hay fuego, pero todavía es pequeño.

**Dentro o fuera.** ¿Cuántos puntos están sobre la propia zona quemada y cuántos al lado? Lo comprobamos con una selección por posición.

1. En el campo de búsqueda de `Processing Toolbox` escribimos `location`. En el grupo `Vector selection` abrimos con doble clic `Select by location`.
2. `Select features from`: `viirs_294223`.
3. `Where the features (geometric predicate)`: está marcado `intersect`. Lo dejamos.
4. `By comparing to the features from`: `effis_294223`.
5. `Modify current selection by`: `creating new selection`.
6. `Run` y después `Close`.
7. En la tabla de la capa `viirs_294223`, abajo a la izquierda, elegimos `Show Selected Features` en lugar de `Show All Features`.

**Comprobación.** Hay 44 puntos seleccionados de 49: el número de seleccionados se ve en el título de la ventana de la tabla. Cinco puntos están fuera del perímetro, pero junto a él. Es lo esperable si el punto es el centro del píxel y el fuego está cerca de su borde. Entre esos cinco está el primer punto de todos, el de la 01:29: está junto al borde de la que luego sería la zona quemada. Volvemos a poner `Show All Features` en la tabla y quitamos la selección: `Edit` → `Select` → `Deselect Features from All Layers`.

### Paso 8. Repartimos los puntos por pasadas

**Para qué.** 49 puntos no son 49 observaciones. El satélite pasa, mira la ladera una vez y apunta todos los píxeles con fuego que ha visto en ese minuto. Una pasada, una mirada. Necesitamos saber cuántas miradas hubo y a qué horas.

Una pasada es el día, la hora y el satélite juntos. Los unimos en un solo campo.

1. En la tabla de la capa `viirs_294223` activamos la edición: menú `Layer` → `Toggle Editing`.
2. `Open Field Calculator`. Está marcado `Create a new field`. `Output field name`: `pass_utc`. `Output field type`: `Text (string)`, texto, no número. Los demás campos no los tocamos. En el cuadro de la expresión escribimos exactamente:

```
format_date("ACQ_DATE", 'MM-dd') || ' ' || "ACQ_TIME" || ' ' || "SATELLITE"
```

Leemos la expresión por partes. `format_date("ACQ_DATE", 'MM-dd')` escribe la fecha como texto: mes, guion, día. El signo `||` une trozos de texto en uno. `' '` es un espacio entre comillas simples, para que los trozos no queden pegados. La línea `Preview` muestra el resultado, por ejemplo `04-06 0129 N20`: 6 de abril, 01:29 UTC, satélite NOAA-20. Pulsamos `OK`.

3. Guardamos: menú `Layer` → `Toggle Editing` → `Save`. Cerramos la tabla.
4. Botón derecho en la capa `viirs_294223` → `Properties…` → pestaña `Symbology` → en lugar de `Single Symbol` elegimos `Categorized` → `Value`: `pass_utc` → `Classify` → `OK`.

![Puntos del incendio de 2026, coloreados por pasadas; en el panel Layers, el número de puntos de cada pasada. Datos: NASA FIRMS; perímetro © European Union, EFFIS](../../images/ch03-04-passes-map.jpg)

**Comprobación.** En la leyenda de la capa `viirs_294223` hay nueve pasadas; el orden de la leyenda es cronológico, porque el texto empieza por la fecha. Pasamos la hora a hora local. En España, el horario de verano de 2026 empezó el 29 de marzo [5], y desde ese día los relojes de la Península van dos horas por delante de UTC [6]: hora local = UTC + 2 horas.

| `pass_utc` | Hora local | Puntos |
|---|---|---|
| `04-06 0129 N20` | 6 de abril, 03:29 | 1 |
| `04-06 0250 SNPP` | 6 de abril, 04:50 | 2 |
| `04-06 0310 N20` | 6 de abril, 05:10 | 2 |
| `04-06 1234 SNPP` | 6 de abril, 14:34 | 1 |
| `04-06 1254 N20` | 6 de abril, 14:54 | 4 |
| `04-06 1414 SNPP` | 6 de abril, 16:14 | 3 |
| `04-06 1435 N20` | 6 de abril, 16:35 | 2 |
| `04-07 0231 SNPP` | 7 de abril, 04:31 | 28 |
| `04-07 0251 N20` | 7 de abril, 04:51 | 6 |

Sumamos: 1 + 2 + 2 + 1 + 4 + 3 + 2 + 28 + 6 = 49.

![Pasadas en las que VIIRS vio fuego en la ladera el 6 y el 7 de abril de 2026: la altura de cada barra es el número de puntos. Datos: NASA FIRMS](../../images/ch03-04-passes.svg)

Miramos las horas con más atención: en ellas se ve el propio orden de los vuelos.

- Un mismo satélite vuelve al cabo de unos 100 minutos: NOAA-20, a la 01:29 y a las 03:10; Suomi NPP, a las 12:34 y a las 14:14. Es una vuelta a la Tierra: el satélite da 14 al día [7], y 24 horas / 14 son unos 103 minutos. La franja de 3000 km de ancho capta nuestra ladera también en la vuelta contigua.
- NOAA-20 pasa 20 minutos después que Suomi NPP: 02:50 y 03:10, 12:34 y 12:54, 14:14 y 14:35, 02:31 y 02:51. Los dos satélites vuelan por la misma órbita, uno detrás de otro [VI].

De aquí sale una salvedad importante. Las nueve pasadas no son nueve miradas repartidas a lo largo del día, sino tres «ventanas»: la noche del 5 al 6 de abril, el día 6 de abril y la noche del 6 al 7 de abril. Entre una ventana y otra hay de nueve a doce horas en las que ninguno de los dos satélites miró la ladera.

### Paso 9. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Fire from orbit: VIIRS points — <today's date>
- NASA FIRMS archive, VIIRS 375 m, Spain -> data/firms_<date>/ (Suomi NPP from 2012-01-20: 236881 points; NOAA-20 from 2018-04-01: 152341 points)
- merged, EPSG:32629: work/viirs_spain.gpkg (389222)
- within 375 m of effis_294223, all years: work/viirs_near_294223.gpkg (151), field year
- years: 2012 (36), 2014 (7), 2017 (53), 2021 (3), 2023 (3), 2026 (49)
- 2026: work/viirs_294223.gpkg, 49 points (44 inside the outline, 5 within 375 m), field pass_utc
- fire seen in 9 passes: first 2026-04-06 01:29 UTC (03:29 local), last 2026-04-07 02:51 UTC (04:51 local)
- no other fire points near the burn in 2026 (files end 2026-06-30 and 2026-07-31)
- EFFIS record: FIREDATE 2026-04-06 01:30:00; first VIIRS pass with fire 01:29 UTC (observation, not confirmed)
- not used: NOAA-21; fire points are detections only, passes without fire are not in the files
```

En lugar de `<date>` y `<today's date>` ponemos nuestras fechas, y en lugar de los números, los nuestros, si son distintos. Guardamos `log.txt`. Guardamos el proyecto: `Project` → `Save` (macOS, `Cmd+S`; Windows y Linux, `Ctrl+S`).

## Qué ha salido y qué significa

**Las horas del incendio.** Los dos satélites vieron fuego en nuestra ladera en nueve pasadas: la primera, el 6 de abril a la 01:29 UTC, es decir, a las 03:29 hora local; la última, el 7 de abril a las 02:51 UTC, a las 04:51 hora local. No son el principio ni el final del incendio. Son la primera y la última vez que el fuego entró en la mirada de un satélite. A las 03:29 ya ardía, pero todavía era pequeño: un punto, 0,6 MW. Cuándo empezó, los puntos no lo dicen: en el fichero no hay filas de las pasadas en las que el satélite no encontró nada. Después de las 04:51 del 7 de abril la ladera pudo seguir con rescoldos mucho tiempo: un rescoldo débil el satélite no lo ve.

**La marcha del fuego.** El 6 de abril, 15 puntos en siete pasadas; la noche del 6 al 7 de abril, 34 puntos en dos. El fuego más fuerte por potencia, el 6 de abril de día, a las 16:14 hora local: 81,4 MW en un solo píxel. El más extenso, la noche del 6 al 7: 28 píxeles con fuego en una sola pasada. Pero comparar el día y la noche por el número de puntos hay que hacerlo con cuidado. De noche el suelo está frío y el fuego destaca más sobre él, así que de noche VIIRS encuentra también fuegos débiles que de día se le escaparían [1]. Una parte de la diferencia es que el fuego se extendió por la ladera; otra, que el sensor ve mejor de noche. Con estos datos no se pueden separar.

**No hubo otro fuego cerca.** En todo 2026, en nuestros ficheros no hay junto a la zona quemada ni un punto fuera de esas dos jornadas. Esto nos servirá cuando elijamos las imágenes anterior y posterior: entre ellas no puede haber otro incendio en la ladera.

**La historia de la ladera: dos fuentes, una al lado de otra.** Ponemos la tabla de años junto a la lista de incendios de EFFIS que entraron en nuestra zona quemada. La comparación va en los dos sentidos.

- **Las dos fuentes lo vieron:** abril de 2017, marzo de 2023 y nuestro incendio. Para el incendio de 2017, EFFIS pone el 20 de abril, y los primeros puntos junto a nuestra zona quemada son del 21 de abril: el gran incendio llegó a nuestra ladera al segundo día.
- **EFFIS lo vio y no hay puntos:** la zona quemada del 15 de octubre de 2017 (46 ha) y la del 2 de enero de 2022 (29 ha). Las dos entran en nuestra zona quemada, y en esos días no hay ni un punto VIIRS junto al perímetro. Aquí está la primera trampa, en nuestra propia ladera: que no haya punto no significa que no hubiera fuego. Por qué no lo vieron los satélites —nubes, humo, una quema corta entre dos pasadas— no se puede saber con estos datos.
- **Hay puntos y EFFIS no tiene nada:** 29–30 de marzo de 2012 (36 puntos), 20 de marzo de 2014 (7), 24 de marzo de 2021 (3) y un punto el 23 de mayo de 2017. Sobre 2012 y 2014 nuestra copia de EFFIS tiene que callar por fuerza: empieza en 2016. Pero 2021 sí está en ella, y ese año no hay ninguna zona quemada que toque nuestro perímetro.

Qué se deduce de todo esto. No en vano llamamos con tanta cautela a la clase «sin incendios de EFFIS desde 2016»: según los puntos VIIRS, en esta ladera hubo fuego en marzo de 2012 y en marzo de 2014. Pero esto tampoco es todavía la historia de incendios. Un punto dice «aquí, dentro del píxel, en este minuto había fuego», y nada sobre cuánto se quemó. Los tres puntos de 2021 pueden ser una pequeña quema de pastos junto al borde de la zona quemada. Y hasta 2018 volaba solo uno de los dos satélites, con la mitad de miradas al día. Por eso el plan sigue igual: la historia de incendios la construimos nosotros, con un único método, con imágenes Landsat. Hoy hemos comprobado que, para validarla, hacen falta las dos fuentes ya hechas: cada una vio lo que la otra no vio.

**Una observación sobre el registro de EFFIS.** En el registro de EFFIS, el inicio de nuestro incendio es el 6 de abril a la 01:30. Nuestra primera pasada con fuego es a la 01:29 UTC. La coincidencia al minuto hace pensar que es la hora de la primera detección del fuego desde un satélite, en UTC; EFFIS escribe que desde 2016 usa los puntos de fuego activo VIIRS [8]. Pero el servicio de EFFIS, si le pedimos el registro directamente, da la hora con su huso horario: `2026-04-06T01:30:00+02:00`, es decir, la 01:30 en hora de verano de España [9]. Así firma todas las fechas: los incendios de febrero del mismo año llevan `+01:00`. Según la firma del servicio, el incendio empezó dos horas antes de la primera pasada con fuego; según la coincidencia de los minutos, es esa misma pasada. Cómo obtiene EFFIS la hora de inicio, no lo hemos encontrado en su descripción. Por eso la hora del registro de EFFIS no la tomamos en ningún sitio como un hecho: la hora del fuego sale de los puntos VIIRS, y de EFFIS, solo la fecha.

**Límites del resultado.**

- 49 puntos son 49 píxeles con fuego, no 49 focos ni una superficie. La superficie solo la da el mapa de la zona quemada.
- Hemos tomado dos satélites de tres. NOAA-21 vuela por la misma órbita; sus pasadas pudieron captar el fuego en otros minutos, pero dentro de las mismas tres «ventanas».
- En los ficheros solo hay hallazgos. De las horas en que los satélites pasaron y no vieron nada no sabemos nada.
- 375 m es una elección nuestra. Para el incendio de 2026 la respuesta no depende de ella; lo comprobarás en el primer ejercicio. Para años anteriores sí depende: cuanto más ancha es la franja alrededor de la zona quemada, más incendios ajenos entran en ella.

## Tres preguntas

1. ¿Por qué la zona quemada se ve en la imagen una semana después del incendio y, en cambio, una semana después ya no hay puntos de fuego?

   :::{dropdown} Respuesta
   La zona quemada es una superficie que ha cambiado: refleja la luz del sol de otra manera hasta que vuelve a cubrirse de vegetación. El punto de fuego es lo que emite la propia llama: solo existe mientras arde, y solo en el minuto en que pasa el satélite.
   :::

2. ¿Por qué hemos buscado puntos también fuera del perímetro de la zona quemada, hasta 375 m de él?

   :::{dropdown} Respuesta
   El punto es el centro del píxel, y el fuego puede estar en cualquier parte del píxel. Si arde junto al borde de la zona quemada, el centro del píxel puede quedar fuera del perímetro. A nosotros nos ha pasado con cinco puntos de 49, y entre ellos está el primero de todos.
   :::

3. La zona quemada del 15 de octubre de 2017, que conoce EFFIS, no tiene ni un punto VIIRS. ¿Significa eso que EFFIS se equivocó?

   :::{dropdown} Respuesta
   No. El satélite solo ve el fuego en el minuto de la pasada, solo sin nubes y solo si es lo bastante fuerte. El incendio pudo pasar entre dos pasadas o bajo las nubes y el humo. La zona quemada queda durante semanas, y EFFIS la dibujó con imágenes. Que no haya punto no demuestra nada; lo único que demuestra algo es que lo haya.
   :::

## Por qué podemos fiarnos

- **La hora sale de la propia medida.** `ACQ_TIME` es la hora de la pasada del satélite [VI], no lo que alguien ha contado.
- **Los dos satélites coinciden.** Suomi NPP y NOAA-20 son dos sensores distintos. Los dos vieron fuego en las mismas jornadas, y ninguno lo vio junto a la zona quemada ningún otro día de 2026.
- **El lugar cuadra con una fuente independiente.** El perímetro de EFFIS está dibujado con luz reflejada; los puntos se han encontrado por lo que emite el fuego. 44 puntos de 49 están dentro del perímetro, y los otros cinco, al lado.
- **La física cuadra.** En los píxeles con fuego, la temperatura de brillo en la banda I4 es mayor que en I5, como tiene que ser según la ley de Wien; en el punto más potente, 59 K más.
- **Las cuentas cuadran.** 236 881 + 152 341 = 389 222; 36 + 7 + 53 + 3 + 3 + 49 = 151; las nueve pasadas dan 49.
- **Qué no se ha comprobado.** Si había nubes sobre la ladera en las pasadas sin puntos. Qué ardió exactamente en 2012, 2014 y 2021, y cuánto. Qué significa la hora del registro de EFFIS. A las dos primeras preguntas volveremos con las imágenes.

## Dato curioso

Siete puntos de nuestro incendio tienen `h` en el campo `CONFIDENCE`, confianza alta. Mira su `BRIGHTNESS`: los siete tienen el mismo número, 367,0 K. No es casualidad, es un techo: la banda I4 no puede medir más de 367 K [1]. Un píxel con tanto fuego que la banda ha tocado techo es precisamente lo que la NASA llama confianza alta [VI]. La temperatura de brillo real de esos siete píxeles era mayor, y cuánto mayor, el sensor no lo puede decir. La banda más sensible al fuego se queda ciega justo con el fuego más fuerte.

## Trucos de programador

- **Primero el lugar, después la hora.** Hemos seleccionado los puntos por distancia una sola vez, y después los hemos repartido por años y por pasadas. Una sola selección por lugar sirve para todas las preguntas a la vez.
- **Distancias, solo en metros.** Antes de cualquier herramienta con distancia, mira el sistema de coordenadas de la capa. En grados, el número 375 no significa nada.
- **La hora de los satélites, siempre en UTC.** Pasamos a hora local solo para contárselo a la gente; en los ficheros y en el diario dejamos UTC.
- **Un campo con tres.** `pass_utc` une fecha, hora y satélite, y la pasada se convierte en una sola categoría: para el color, para contar, para la tabla.
- **Un texto que empieza por la fecha se ordena solo por tiempo.** `04-06 0129` siempre va antes que `04-07 0231`.
- **El contador en la leyenda.** `Show Feature Count` en una capa coloreada por categorías muestra el número de objetos de cada categoría. No hace falta abrir la tabla.

## Términos nuevos

| Término | Qué es |
|---|---|
| Fuego activo (active fire) | píxel en el que el satélite, en el momento de la pasada, ha encontrado lo que emite un fuego |
| VIIRS | sensor de los satélites Suomi NPP, NOAA-20 y NOAA-21; busca fuego con las bandas I4 e I5, con un píxel de 375 m |
| FIRMS | servicio de la NASA que distribuye los puntos de fuego activo |
| Punto de fuego | centro del píxel en el que se ha encontrado fuego; no el lugar del propio fuego |
| Pasada (overpass) | un paso del satélite sobre un lugar; una mirada, con su día y su hora |
| UTC | tiempo universal; en España, en verano, hora local = UTC + 2 horas; en invierno, UTC + 1 hora |
| Temperatura de brillo (brightness temperature) | radiación convertida en temperatura: qué temperatura tendría que tener una superficie para emitir tanto como ha medido la banda |
| Potencia radiativa del fuego, FRP (fire radiative power) | potencia que emite el fuego en el píxel, en MW |
| Near real-time, NRT | datos recientes, hechos en las horas siguientes a la pasada; más tarde los sustituyen los de archivo |
| `Select within distance` | herramienta de QGIS: selecciona los objetos de una capa que están a no más de una distancia dada de los objetos de otra capa |
| `year()`, `format_date()` | funciones de las expresiones de QGIS: sacar el año de una fecha; escribir una fecha como texto con la forma que queramos |
| `\|\|` | signo de las expresiones de QGIS: unir dos trozos de texto |

## Errores posibles

**No ha llegado el correo con el enlace.** Mira la carpeta de spam. El servicio envía el enlace cuando ha procesado la solicitud; para toda España y todos los años no es cuestión de minutos.

**`Select within distance` ha seleccionado todos los puntos de la capa.** En `Select features from` hay una capa en grados (`fire_archive_…`), y no `viirs_spain`. Haz el paso 4 y elige la capa en metros.

**Junto a la zona quemada no hay 151 puntos.** Comprueba la distancia (`375`, `meters`) y la capa de `By comparing to the features from`: tiene que ser `effis_294223`. Si has descargado tus ficheros después que nosotros y desde entonces ha habido fuego nuevo junto a la zona quemada, habrá más puntos: mira las fechas.

**`Preview` muestra un error, o el campo `year` sale vacío (`NULL`).** El nombre del campo está entre comillas simples: `'ACQ_DATE'` es un texto, no un campo. Hace falta `year("ACQ_DATE")`.

**La capa nueva se llama `viirs_294223 — viirs_near_294223`.** Al guardar los puntos de 2026, en el campo `Layer name` se quedó el nombre antiguo: QGIS pone ahí el nombre de la capa desde la que guardamos. El fichero está bien. Para que la capa del proyecto se llame como en el libro, haz clic con el botón derecho en ella → `Rename Layer` y escribe `viirs_294223`.

**`pass_utc` está vacío.** Los nombres de los campos tienen que ir entre comillas dobles, y `'MM-dd'` y `' '`, entre comillas simples.

**En la leyenda no hay seis años, sino un solo símbolo.** En `Symbology` se ha quedado `Single Symbol`, o después de elegir `Value` no se ha pulsado el botón `Classify`.

**El mapa se mueve muy despacio.** Está visible la capa `viirs_spain`, con cuatrocientos mil puntos. Desmárcala.

## Pruébalo con tus datos

Toma un incendio del que conozcas el lugar y el día aproximado. Si es en España, tu capa `viirs_spain` ya lo tiene todo; si no, pide a FIRMS tu país. Selecciona los puntos junto a tu perímetro y repártelos por años y por pasadas. Compara la primera pasada con fuego con lo que se dijo sobre el inicio del incendio, y la tabla de años, con las zonas quemadas de EFFIS en ese lugar. ¿Cuál de las dos fuentes vio más?

## Tres ejercicios

1. Comprueba si la respuesta depende de la distancia. Marca la capa `viirs_spain` y repite `Select within distance` con una distancia de `1000` en lugar de `375`. Abre la tabla de la capa `viirs_spain`, elige abajo `Show Selected Features` y ordena por `ACQ_DATE`. ¿Cuántos puntos hay seleccionados en total y cuántos son de 2026? Después quita la selección y desmarca la capa.

   :::{dropdown} Respuesta
   A nosotros nos salen 215 puntos en total en lugar de 151, y de 2026, los mismos 49, en los mismos dos días, el 6 y el 7 de abril. Las horas de nuestro incendio no dependen de la distancia elegida: incluso a un kilómetro de la zona quemada, en 2026 no hubo otro fuego. En cambio, hay más puntos de años anteriores, y aparecen años nuevos —2013, 2015, 2020, 2022—: son fuegos de los alrededores, no de nuestra zona quemada.
   :::

2. (Sobre la selección por posición.) ¿Cuántos puntos de la capa `viirs_near_294223` están dentro del perímetro de la zona quemada, y no al lado? ¿Los puntos de qué años desaparecen del todo? Haz `Select by location`: `Select features from`, `viirs_near_294223`; predicado, `intersect`; `By comparing to the features from`, `effis_294223`; en la tabla, elige `Show Selected Features` y ordena por `year`.

   :::{dropdown} Respuesta
   Dentro del perímetro hay 111 puntos de 151. Quedan 2012, 2014, 2017 y 2026; los puntos de 2021 y 2023 desaparecen todos: están solo junto al borde de la zona quemada. Es decir, de 2012 y 2014 se puede decir con más seguridad que ardió nuestra propia ladera, y de 2021, solo que hubo fuego junto a su borde.
   :::

3. (Sobre la ley de Wien.) El centro de la banda I4 está en 3,74 µm, y el de la banda I5, en 11,45 µm. ¿Un cuerpo a qué temperatura emite con más fuerza en cada una de estas longitudes de onda?

   :::{dropdown} Respuesta
   2898 / 3,74 = 775 K, unos 500 °C: es el fuego. 2898 / 11,45 = 253 K, unos −20 °C: suelo frío. El suelo de la ladera a 15 °C (288 K) emite con más fuerza hacia los 10 µm, cerca de la banda I5 y lejos de la banda I4. Por eso en I4 el fuego destaca, y en I5 casi no.
   :::

## Lo que ya sabemos hacer

- Distinguir la zona quemada (luz reflejada) del fuego activo (lo que emite la llama) y explicar por qué el fuego se busca en dos bandas del `TIR`.
- Pedir puntos de fuego activo a NASA FIRMS y leer su ficha y sus campos.
- Reunir capas en una sola directamente en el sistema del proyecto y seleccionar objetos por su distancia a un perímetro.
- Sacar de una fecha un campo con el año y un campo de pasada, y repartir los puntos según ellos.
- Pasar de UTC a hora local.
- Decir lo que vieron los satélites, sin atribuirles lo que no podían ver.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| carpetas `DL_FIRE_SV-C2_<number>` y `DL_FIRE_J1V-C2_<number>`: los puntos VIIRS de España, tal como llegaron | `bustantigo/data/firms_<date>/` |
| `viirs_spain.gpkg`: los puntos VIIRS, los dos satélites en una capa, EPSG:32629 | `bustantigo/work/` |
| `viirs_near_294223.gpkg`: los puntos junto a la zona quemada en todos los años, campo `year` | `bustantigo/work/` |
| `viirs_294223.gpkg`: los puntos del incendio de 2026, campo `pass_utc` | `bustantigo/work/` |
| el proyecto con las capas de puntos | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de hoy | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [VI]: NASA Earthdata. VIIRS I-Band 375 m Active Fire Data: satélites, horas de paso, descripción de los campos (centro del píxel, `Scan` y `Track`, hora en UTC, clases de confianza, FRP). <https://www.earthdata.nasa.gov/data/instruments/viirs/viirs-i-band-375-m-active-fire-data> — consultado el 12 de diciembre de 2026.

1. Schroeder, W., Oliva, P., Giglio, L., Csiszar, I. A. (2014). The New VIIRS 375 m active fire detection data product: Algorithm description and initial assessment. *Remote Sensing of Environment* 143: 85–96. DOI 10.1016/j.rse.2013.12.008; copia abierta: <https://zenodo.org/records/14790602> (bandas I4 e I5; tamaño del píxel bajo el satélite y en el borde de la franja; comparación de cada píxel con sus vecinos; nubes; noche y día; techo de la banda I4, 367 K).
2. NASA FIRMS. Archive Download: fuentes y fechas de inicio de las series, acceso, formatos, correo con el enlace, sustitución de los datos recientes por los de archivo. <https://firms.modaps.eosdis.nasa.gov/download/> — consultado el 12 de diciembre de 2026.
3. NASA FIRMS. Readme de los archivos: nombres de los ficheros, `fire_nrt` y `fire_archive`, sistema de coordenadas, condiciones y advertencia del servicio. La página ya no existe en su dirección anterior; copia de Web Archive del 30 de mayo de 2024: <https://web.archive.org/web/20240530124249/https://firms.modaps.eosdis.nasa.gov/download/Readme.txt> — consultado el 14 de diciembre de 2026.
4. QGIS Documentation. Processing algorithms, QGIS: Vector selection → Select within distance. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorselection.html> — consultado el 12 de diciembre de 2026.
5. Boletín Oficial del Estado. Calendario del período de la hora de verano correspondiente a los años 2022 a 2026 (BOE-A-2022-4026). <https://boe.es/boe/dias/2022/03/15/pdfs/BOE-A-2022-4026.pdf> — consultado el 12 de diciembre de 2026.
6. AEMET. Hablando del tiempo: Tiempo Universal Coordinado (UTC). <https://aemetblog.es/2018/10/27/hablando-del-tiempo-tiempo-universal-coordinado-utc/> — consultado el 12 de diciembre de 2026.
7. NOAA NESDIS. Two Satellites, One Orbit, Many Benefits. <https://www.nesdis.noaa.gov/news/two-satellites-one-orbit-many-benefits> — consultado el 12 de diciembre de 2026.
8. EFFIS. Rapid Damage Assessment. <https://forest-fire.emergency.copernicus.eu/about-effis/technical-background/rapid-damage-assessment> — consultado el 12 de diciembre de 2026.
9. EFFIS. Servicio de datos (REST API), registro del área quemada 294223: campo `firedate`. <https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/?id=294223> — consultado el 13 de diciembre de 2026.
