---
title: "1.1 El puesto de trabajo"
---

> **Ruta de la investigación.** Etapa 1 de 8: el lugar y la pregunta. De momento solo tenemos la pregunta y el plan. Hoy preparamos el lugar de trabajo: el proyecto, el sistema de coordenadas y el orden de los ficheros. Sobre él se apoya todo el trabajo: sin coordenadas en metros no se puede medir ni la zona quemada ni una parcela.

## Dónde estamos

Tenemos una pregunta (qué hacen los incendios recurrentes con la ladera de Bustantigo) y una especificación técnica: qué datos vamos a usar y por qué camino vamos a ir. Pero todavía no tenemos nada con qué trabajar: ni programa, ni carpetas, ni proyecto. Por ahí empezamos. La pregunta de la lección: ¿dónde y en qué coordenadas trabajar para que los metros sean metros y, después de un mes de trabajo, todo se pueda seguir encontrando y comprobando?

## Qué tendremos al final

- La carpeta del proyecto, con un orden claro dentro, y el diario del proyecto.
- El fichero `bustantigo.qgz`: un proyecto de QGIS con el mapa de nuestra ladera abierto en el sistema de coordenadas elegido para todo el trabajo.
- Saber explicar por qué hemos elegido precisamente este sistema de coordenadas y por qué los ficheros están colocados así.

## Investigación

**Para qué lo necesita el proyecto.** Toda la investigación se apoya en comparar: un sitio antes y después del incendio, lo quemado y lo no quemado, la imagen de un año y la de otro. Solo se puede comparar lo que está en el mismo sistema de coordenadas y se encuentra sin confusiones. Hay dos errores silenciosos al empezar que después salen más caros que ningún otro. El primero: capas en sistemas de coordenadas distintos. QGIS las recalcula sin avisar, la superficie sale un poco distinta y no sabemos por qué. El segundo: el desorden en los ficheros. Al cabo de un mes no recordamos qué fichero se descargó y cuál calculamos nosotros, y entonces no se puede comprobar el trabajo.

**Qué se sabe.** La Tierra es redonda y el mapa es plano. Un **sistema de coordenadas** (en inglés, coordinate reference system, CRS) es la regla con la que un punto de la superficie de la Tierra se pasa al plano y recibe dos números, X e Y. Hay muchas reglas; cada una tiene un número en el registro internacional EPSG, y con ese número cualquier programa sabe exactamente de qué regla se trata [1].

**Qué opciones hay.** Para nuestra ladera valen tres sistemas, y cada uno tiene un argumento a favor.

- **Latitud y longitud en grados** (WGS 84, `EPSG:4326`). En él están guardados muchos datos, por ejemplo la base de incendios de EFFIS. Pero un grado no es un metro: la longitud de un grado de longitud depende de la latitud. Una superficie en «grados cuadrados» no dice nada, y las distancias hay que recalcularlas cada vez.
- **El sistema oficial de España para Asturias** (ETRS89 / UTM zone 30N, `EPSG:25830`). En él publican los servicios de Asturias, por ejemplo, los límites municipales. Las coordenadas están en metros. Pero el huso 30 empieza en el meridiano 6° oeste, y nuestra ladera está más al oeste, a 6,67° W [2], es decir, ya en el huso vecino, el 29. Dentro de un huso «ajeno», las deformaciones crecen.
- **El sistema de las imágenes de satélite de nuestra ladera** (WGS 84 / UTM zone 29N, `EPSG:32629`). Las coordenadas están en metros, y nuestra ladera está dentro de su propio huso. Las imágenes Sentinel-2 están cortadas en cuadrados en el sistema UTM, y cada cuadrado está en su huso [3]; el número de huso son las dos primeras cifras del nombre del cuadrado [4]. Nuestro cuadrado se llama `T29TPJ`: huso 29.

**Nuestra elección y por qué.** Cogemos `EPSG:32629`, el sistema de las imágenes. Lo decide el hecho de que una imagen es una malla de píxeles (un píxel es un cuadradito de la malla, una medición), y en las imágenes se apoya casi toda la investigación. Si el proyecto vive en otro sistema, QGIS recalcula la malla al vuelo en pantalla: los píxeles se desplazan y se mezclan, y lo que vemos ya no son los valores que hay en el fichero. Los perímetros y los límites, las capas vectoriales, se recalculan sin pérdidas, punto a punto. Por eso adaptamos todo lo demás a las imágenes, y no al revés. Además, las superficies las mediremos sobre el elipsoide, un modelo de toda la Tierra, sin proyección plana. Así la pequeña deformación de UTM no afectará al resultado, y nos servirá de comprobación.

**El orden de los ficheros también es una decisión, no una costumbre.** Los datos descargados estarán separados de lo que calculemos nosotros. Así, todo lo calculado se puede borrar y volver a obtener a partir de los originales: esa es la comprobación de que el trabajo es reproducible. El diario del proyecto responde a «de dónde ha salido este número» cuando la memoria ya no responde.

**Qué nos puede engañar.** Por Asturias pasa el límite entre husos UTM: el meridiano 6° W [1]. Los datos del este de la región suelen llegar en el huso 30, y los del oeste, en el 29. Si el sistema de coordenadas de una capa está mal escrito o no está escrito, la capa aparecerá en el mapa a cientos de kilómetros de su sitio. Si está bien escrito, QGIS encaja solo los husos 29 y 30. Por eso, desde el primer día vigilamos el botón del sistema de coordenadas de la esquina de la ventana de QGIS. La segunda trampa son los espacios y las letras con signos diacríticos en las rutas de los ficheros: parte de las herramientas falla con rutas así.

## Cómo se hace

### Paso 1. Instalamos QGIS

**Para qué.** QGIS es un sistema de información geográfica gratuito. En él abriremos imágenes y perímetros, mediremos superficies y dibujaremos mapas.

El libro está escrito con QGIS 4.4.0; esta versión salió el 20 de noviembre de 2026 [5]. Vale la 4.4 o una posterior: en una versión más nueva algún botón puede estar en otro sitio, pero los pasos son los mismos.

Lo descargamos de la página <https://qgis.org/download/> [5]:

- **macOS:** un fichero `.dmg`. Lo abrimos y arrastramos QGIS a la carpeta `Applications`.
- **Windows:** un fichero `.msi` (se llama `QGIS-OSGeo4W-…msi`). Lo ejecutamos y aceptamos los pasos de la instalación.
- **Linux:** en la misma página hay instrucciones para cada distribución; no hay un instalador común ya preparado.

**Comprobación.** Abrimos QGIS y miramos la versión. macOS: menú `QGIS` → `About QGIS`. Windows / Linux: menú `Help` → `About`. En la ventana tiene que aparecer la versión 4.4 o superior.

### Paso 2. Ponemos QGIS en inglés

**Para qué.** Los nombres de los botones y de las herramientas del libro están en inglés: así los llaman en la documentación, en los foros y en cualquier equipo al que llegues a trabajar. La respuesta a «cómo se hace X» es muchísimo más fácil de encontrar en inglés.

1. Abrimos la configuración. macOS: menú `QGIS` → `Preferences…` [6]. Windows / Linux: menú `Settings` → `Options…`.
2. A la izquierda elegimos la pestaña `General`.
3. Marcamos la casilla `Override System Locale`.
4. En la lista `User interface translation` elegimos `American English`.
5. Pulsamos `OK`, cerramos QGIS y lo abrimos de nuevo.

**Comprobación.** El menú superior empieza con las palabras `Project`, `Edit`, `View`, `Layer`.

### Paso 3. Creamos las carpetas

**Para qué.** Para que lo descargado esté separado de lo calculado, y todo lo que tiene que ver con el proyecto, en una sola carpeta.

Creamos la carpeta `bustantigo` donde están los proyectos de trabajo; no en el escritorio ni en descargas. En la ruta hasta ella no debe haber espacios ni letras con signos diacríticos.

Dentro, cuatro carpetas y un fichero de texto:

```
bustantigo/
├── data/           # what we download, exactly as it came; we never edit it
├── work/           # what we compute ourselves
├── maps/           # finished maps and figures
├── project_qgis/   # the QGIS project file
└── log.txt         # our project diary
```

La regla principal es una: **en `data/` solo está lo que hemos descargado, y tal como lo hemos descargado.** Todo lo que calculamos nosotros va a `work/`.

`log.txt` es el fichero de texto más simple, sin formato. Es un fichero, no una carpeta. En macOS: abrimos TextEdit, en el menú `Format` elegimos `Make Plain Text` y guardamos con el nombre `log.txt` en la carpeta `bustantigo`. Windows: Notepad guarda un fichero así directamente. Linux: cualquier editor de texto, por ejemplo gedit. Word y programas parecidos no sirven: añaden al fichero un formato que después estorba.

**Comprobación.** En la carpeta `bustantigo` hay cuatro carpetas y el fichero `log.txt`.

### Paso 4. Acordamos los nombres de los ficheros

**Para qué.** El nombre de un fichero tiene que responder a la pregunta «qué es esto» sin abrirlo. Nuestra regla:

```
what_date_detail.extension
```

- solo letras latinas minúsculas, cifras, guion y guion bajo; sin espacios;
- la fecha, en la forma `2026-04-03`: año, mes, día. Así los ficheros se ordenan solos por tiempo;
- las partes del nombre se separan con guion bajo.

Ejemplos que nos aparecerán: `effis_294223.gpkg`, el perímetro del incendio de EFFIS; `nbr_2026-04-03.tif`, un índice de la imagen del 3 de abril de 2026.

### Paso 5. Creamos el proyecto y fijamos el sistema de coordenadas

**Para qué.** Fijar una sola vez el sistema de coordenadas de todo el trabajo: el que hemos elegido en «Investigación».

Primero nos aseguramos nosotros mismos de que nuestra ladera está en el huso 29. El sistema UTM divide la Tierra en 60 franjas, los husos, de 6° de longitud de ancho [1].

**Data**

- Centro de la zona quemada de 2026 según el registro EFFIS 294223: latitud 43,3468° N, longitud 6,6746° W, es decir, `lon = -6.6746` [2].

El número de huso se calcula a partir de la longitud así:

```
zone = floor((lon + 180) / 6) + 1
```

Aquí `lon` es la longitud en grados, con signo menos al oeste de Greenwich; `floor` significa quitar la parte decimal. Sustituimos: `(-6.6746 + 180) / 6 = 28.89`; quitamos la parte decimal, `28`; sumamos uno, `29`. Nuestra ladera está en el huso 29, igual que el cuadrado de imágenes `T29TPJ`.

Para el hemisferio norte, el número en el registro EPSG se obtiene así:

```
EPSG = 32600 + zone
```

`32600 + 29 = 32629`. El nombre completo del sistema es `WGS 84 / UTM zone 29N`, y su número, `EPSG:32629` [1].

Ahora lo hacemos:

1. Menú `Project` → `New`.
2. Menú `Project` → `Properties…` [6].
3. A la izquierda elegimos la pestaña `CRS`.
4. En el campo `Filter` escribimos `32629`.
5. En la lista de abajo hacemos clic en la línea `EPSG:32629 - WGS 84 / UTM zone 29N`.
6. Pulsamos `OK`.

**Comprobación.** En la esquina inferior derecha de la ventana de QGIS hay un botón con el texto `EPSG:32629`. Ese botón muestra siempre el sistema de coordenadas del proyecto [6]; conviene echarle un vistazo siempre.

![Ventana Project Properties, pestaña CRS: seleccionado el sistema EPSG:32629](../../images/ch01-01-project-crs-32629.jpg)

### Paso 6. Añadimos un mapa base

**Para qué.** De momento el mapa está vacío. Un **mapa base** es un mapa del mundo ya hecho que se va cargando de internet por trozos. Solo sirve para ver dónde estamos; no interviene en los cálculos.

1. A la izquierda buscamos el panel `Browser`. Si no está: menú `View` → `Panels` → `Browser`.
2. En él desplegamos la línea `XYZ Tiles`.
3. Hacemos doble clic en `OpenStreetMap` [7].

Aparece el mapa del mundo y, en el panel `Layers`, la nueva capa del mapa base.

Si la línea `OpenStreetMap` no está: hacemos clic con el botón derecho en `XYZ Tiles` → `New Connection…`, en el campo `Name` escribimos `OpenStreetMap`, en el campo `URL`, `https://tile.openstreetmap.org/{z}/{x}/{y}.png`, y pulsamos `OK` [7]. Después hacemos doble clic en la línea `OpenStreetMap` que ha aparecido.

**Comprobación.** En pantalla está el mapa del mundo, y en el panel `Layers`, la capa `OpenStreetMap`.

### Paso 7. Localizamos nuestra ladera

**Para qué.** Asegurarnos de que los números en metros llevan adonde tienen que llevar.

**Data**

Centro de la zona quemada en el sistema EPSG:32629: el mismo punto 43,3468° N, 6,6746° W, escrito en metros:

```
X = 688473 m
Y = 4801954 m
```

`X` es la distancia hacia el este e `Y`, hacia el norte, las dos en metros. El número `Y` se lee fácil: del ecuador a nuestra ladera hay 4802 kilómetros.

1. En la parte inferior de la ventana de QGIS buscamos el campo `Coordinate`.
2. Borramos lo que tiene escrito, tecleamos `688473,4801954` y pulsamos Enter. El mapa se centra en ese punto.
3. Al lado, en el campo `Scale`, elegimos de la lista `1:50000`.

**Comprobación.** Llevamos el cursor al centro del mapa. Los números del campo `Coordinate` cambian siguiendo al cursor [6] y en el centro están cerca de `688473` y `4801954`. En el mapa, las montañas del occidente de Asturias: la carretera AS-364 y las cumbres Pico Agudo y Pico Mancebón.

![Ventana de QGIS después del paso 7: mapa base, escala 1:50000, abajo a la derecha EPSG:32629. Mapa base © colaboradores de OpenStreetMap.](../../images/ch01-01-qgis-slope-1-50000.jpg)

### Paso 8. Guardamos el proyecto

**Para qué.** Para abrir mañana el trabajo en el mismo sitio y para poder llevar la carpeta del proyecto entera a otro lugar.

1. Menú `Project` → `Save As…` [6].
2. Elegimos la carpeta `bustantigo/project_qgis/`.
3. Nombre del fichero: `bustantigo`. QGIS añade solo la extensión `.qgz`.

El fichero de proyecto no contiene los datos. En él está anotado qué capas hay abiertas, de dónde vienen, cómo están coloreadas y en qué sistema de coordenadas se muestra todo. Los datos se quedan en sus carpetas.

De ahí sale un ajuste importante:

1. Menú `Project` → `Properties…`.
2. Pestaña `General`.
3. En la línea `Save paths` tiene que poner `Relative`. Si pone otra cosa, elegimos `Relative` y pulsamos `OK`.
4. Volvemos a guardar el proyecto: macOS `Cmd+S`; Windows / Linux `Ctrl+S`.

`Relative` significa que el proyecto recuerda el camino hasta los datos desde sí mismo («una carpeta más arriba y luego a `data`») y no desde la raíz del disco. Así, la carpeta `bustantigo` se puede llevar a otro disco o a otro ordenador y el proyecto se abre.

**Comprobación.** Cerramos QGIS y abrimos el fichero `bustantigo.qgz` con doble clic. El mapa vuelve al mismo sitio y abajo pone `EPSG:32629`.

### Paso 9. La primera anotación del diario

**Para qué.** El diario es el rastro del trabajo: qué hemos hecho, de dónde vienen los datos, qué números hemos obtenido.

Abrimos `log.txt` y escribimos cuatro líneas. La fecha y la versión son las tuyas; a nosotros nos ha quedado así:

```
## Workplace — 2026-12-01
- QGIS version: 4.4.0
- Project: project_qgis/bustantigo.qgz, CRS EPSG:32629
- Centre of the 2026 burn: X = 688473, Y = 4801954
```

**Comprobación.** El fichero está guardado como texto simple: se abre en cualquier editor, sin formato.

## Qué ha salido y qué significa

Tenemos un puesto de trabajo en el que se puede llevar la investigación durante años: un proyecto en el sistema de coordenadas de las imágenes, carpetas en las que lo descargado no se mezcla con lo calculado, una regla de nombres y un diario. Esta preparación, por sí sola, no dice nada de la ladera. Pero de ella depende que después podamos comparar capas sin errores silenciosos y que otra persona pueda repetir nuestro trabajo.

El límite de este paso: hemos elegido el sistema de coordenadas de trabajo, pero los datos llegarán en sistemas distintos: en grados, en el huso 30, en el huso 29. Cada vez que abramos una capa nueva, comprobaremos en qué sistema está.

## Tres preguntas

1. ¿Por qué hemos elegido para el proyecto el sistema de coordenadas de las imágenes y no el sistema oficial en el que publican sus mapas los servicios de Asturias?

   :::{dropdown} Respuesta
   Una imagen es una malla de píxeles. Si el proyecto está en otro sistema, QGIS recalcula la malla al vuelo y los píxeles de la pantalla dejan de coincidir con los píxeles del fichero. Las capas vectoriales se recalculan sin pérdidas, así que son ellas las que adaptamos a las imágenes. Además, el sistema oficial de Asturias es el huso 30, y nuestra ladera está en el huso 29.
   :::

2. ¿Por qué no se puede medir una superficie en el sistema «latitud y longitud en grados»?

   :::{dropdown} Respuesta
   Un grado no tiene una longitud constante: el grado de longitud se acorta hacia los polos. Una superficie en «grados cuadrados» no se pasa a hectáreas con un solo factor. Hace falta un sistema en metros o un cálculo sobre el elipsoide.
   :::

3. ¿Para qué separarlo todo en `data/` y `work/`?

   :::{dropdown} Respuesta
   En `data/`, solo lo descargado, sin cambios; en `work/`, todo lo que hemos calculado nosotros. Así `work/` se puede borrar y obtener de nuevo a partir de los datos de partida. Si eso sale, el trabajo es reproducible, y cualquiera puede comprobarlo.
   :::

## Por qué podemos fiarnos

El número de huso lo hemos obtenido por dos caminos independientes: con la fórmula a partir de la longitud, 29, y con el nombre del cuadrado de imágenes Sentinel-2 `T29TPJ`, cuyas dos primeras cifras son el número de huso [4], también 29. El número `EPSG:32629` está tomado del registro internacional [1]. El punto en metros ha caído en el mapa donde el mapa base muestra las montañas del occidente de Asturias y nombres conocidos: el sistema está bien fijado.

## Dato curioso

El límite entre husos UTM pasa justo por Asturias. El huso 29 termina en el meridiano 6° de longitud oeste [1], y este cruza la región de norte a sur. Nuestra ladera (6,67° W) está en el huso 29, y Oviedo (5,85° W) [8], ya en el huso 30. Los límites municipales de los servicios de Asturias llegan en el huso 30 incluso para el oeste de la región. Por eso las capas de fuentes distintas casi siempre estarán en sistemas distintos, y habrá que vigilar el botón de la esquina de la ventana durante todo el libro.

## Trucos de programador

- **Guarda más a menudo de lo que parece necesario.** macOS `Cmd+S`, Windows / Linux `Ctrl+S`, después de cada paso que sale bien. QGIS es un programa fiable, pero una imagen grande y una conexión floja pueden dejar colgado a cualquiera.
- **El fichero `.qgz` es un archivo comprimido.** Dentro hay un fichero de texto normal con la descripción del proyecto. Si un día el proyecto no se abre, se puede descomprimir como un zip y leerlo a simple vista.
- **No trabajes nunca en la carpeta de descargas.** Descargado: movido enseguida a `data/`. Un fichero que se queda en `Downloads` se borrará dentro de un mes con el resto de la basura, y el proyecto seguirá apuntando a él.
- **Un proyecto, una carpeta.** Todo lo que tiene que ver con la ladera está dentro de `bustantigo`. Así, la copia de seguridad es la copia de una sola carpeta.

## Términos nuevos

| Término | Qué es |
|---|---|
| CRS (coordinate reference system), sistema de coordenadas | la regla con la que un punto de la Tierra recibe los números X e Y |
| EPSG code, código EPSG | el número del sistema de coordenadas en el registro internacional; el del nuestro es 32629 |
| UTM | la proyección que divide la Tierra en 60 husos de 6° de ancho y mide la posición dentro del huso en metros |
| Elipsoide | modelo matemático de la forma de toda la Tierra; la superficie sobre él se calcula sin proyección plana |
| Project file, fichero de proyecto (`.qgz`) | la anotación de qué capas hay abiertas y cómo se muestran; los datos no están en él |
| Layer, capa | un conjunto de datos en el mapa: el mapa base, un perímetro, una imagen |
| Basemap, mapa base | un mapa de fondo ya hecho, de internet; para orientarse, no para calcular |
| Scale, escala | cuántas veces es el mapa más pequeño que el terreno; 1:50000: un centímetro en pantalla equivale a 500 metros |
| Relative path, ruta relativa | el camino hasta un fichero desde la carpeta del proyecto, y no desde la raíz del disco |
| Reproducibilidad | propiedad de un trabajo: se puede repetir a partir de los datos de partida y obtener los mismos números |

## Errores posibles

**Después del paso 6 el mapa sigue vacío.** El mapa base viene de internet. Comprueba la conexión; después, en el panel `Layers`, haz clic con el botón derecho en la capa del mapa base → `Zoom to Layer(s)`.

**Después del paso 7 el mapa muestra el mar o nada.** Lo más probable es que no esté fijado el sistema de coordenadas del proyecto y los números se hayan entendido como grados. Mira el botón de abajo a la derecha: si no pone `EPSG:32629`, vuelve al paso 5 y repite el paso 7.

**El campo `Coordinate` no acepta los números.** Entre X e Y tiene que haber una coma sin espacio, y dentro de los números, ni comas ni puntos: `688473,4801954`. Si el campo sigue sin reaccionar, pulsa macOS `Cmd+K`, Windows / Linux `Ctrl+K`: el cursor se coloca en la barra de búsqueda de abajo a la izquierda [6]; escribe allí `-6.6746 43.3468` y elige la línea que propone ir a la coordenada.

**El menú sigue en el idioma anterior.** El idioma solo cambia después de reiniciar QGIS.

**El proyecto se ha abierto, pero las capas están marcadas con un signo de exclamación.** QGIS no ha encontrado los ficheros en la ruta anotada. Es decir, la carpeta se ha movido y las rutas no eran `Relative`. Haz clic en el signo e indica dónde está ahora el fichero; después corrige el ajuste del paso 8.

## Pruébalo con tus datos

Coge el lugar de tu incendio y calcula el huso con la fórmula del paso 5. Para el hemisferio norte el código es `32600 + zone`; para el sur, `32700 + zone`. Compruébalo con el nombre del cuadrado de imágenes Sentinel-2 de tu zona: las dos primeras cifras después de la letra `T` son el número de huso. Si tu área cae en el límite entre dos husos, elige el huso en el que está la mayor parte y anota esa decisión en el diario.

Las carpetas y la regla de nombres, cógelas tal cual: no dependen del lugar.

## Tres ejercicios

1. Calcula el huso UTM y el código EPSG de Oviedo, longitud 5,85° W. No cambies el proyecto.

   :::{dropdown} Respuesta
   `lon = -5.85`; `(-5.85 + 180) / 6 = 29.03`; quitamos la parte decimal, `29`; más uno, huso `30`; `EPSG = 32600 + 30 = 32630`.
   :::

2. (Sobre la especificación técnica.) ¿Por qué la historia de incendios desde 2000 la haremos con imágenes Landsat y no con Sentinel-2, aunque Sentinel-2 tiene más detalle?

   :::{dropdown} Respuesta
   Sentinel-2 toma imágenes solo desde 2015, y Landsat, sin interrupción desde los años ochenta. Para una historia desde 2000 hace falta una serie de imágenes de todos esos años, y solo Landsat la tiene. Los instrumentos de los Landsat han cambiado en ese tiempo, así que usamos mosaicos donde están llevados a una misma escala y comprobamos la precisión de la historia por años.
   :::

3. (Sobre la especificación técnica.) Pronto descargaremos el archivo con la base de incendios de EFFIS y recortaremos de ella el perímetro de nuestro incendio. ¿Dónde va el archivo y dónde el perímetro recortado? ¿Por qué?

   :::{dropdown} Respuesta
   El archivo, en `data/`, en una carpeta con la fecha de descarga, sin cambios: es lo que hemos descargado. El perímetro, en `work/`: lo hemos hecho nosotros. Así el perímetro siempre se puede volver a obtener a partir del archivo.
   :::

## Lo que ya sabemos hacer

- Instalar QGIS y ponerlo en inglés, para que los nombres de la pantalla coincidan con el libro y con la documentación.
- Elegir el sistema de coordenadas del proyecto y explicar por qué: metros, su propio huso UTM, la malla de las imágenes.
- Sacar el número de huso UTM a partir de la longitud y comprobarlo con el nombre del cuadrado de imágenes.
- Crear la carpeta del proyecto de forma que lo descargado esté separado de lo que hacemos nosotros, y poner a los ficheros nombres claros.
- Localizar un lugar en el mapa por sus coordenadas y guardar el proyecto con rutas relativas.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `bustantigo.qgz` | `bustantigo/project_qgis/` |
| `log.txt` con la primera anotación | `bustantigo/` |
| las carpetas vacías `data/`, `work/`, `maps/` | `bustantigo/` |

![La carpeta del proyecto después de la lección](../../images/ch01-01-project-folders.jpg)

## Fuentes

Lectura de apoyo: QGIS Documentation. A Gentle Introduction to GIS, 8. Coordinate Reference Systems. <https://docs.qgis.org/latest/en/docs/gentle_gis_introduction/coordinate_reference_systems.html> — consultado el 2 de diciembre de 2026.

1. EPSG:32629, WGS 84 / UTM zone 29N. <https://epsg.io/32629> — consultado el 1 de diciembre de 2026.
2. European Forest Fire Information System (EFFIS). Burnt areas, registro 294223. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services>
3. Copernicus SentiWiki. Sentinel-2 Products: teselas de 110 × 110 km en el sistema UTM/WGS84. <https://sentiwiki.copernicus.eu/web/s2-products> — consultado el 7 de diciembre de 2026.
4. NASA HLS. Tiling System: las dos primeras cifras del nombre de la tesela son el huso UTM. <https://hls.gsfc.nasa.gov/products-description/tiling-system> — consultado el 7 de diciembre de 2026.
5. QGIS. Download. <https://qgis.org/download/> — consultado el 1 de diciembre de 2026.
6. QGIS Documentation. User Manual: QGIS GUI. <https://docs.qgis.org/latest/en/docs/user_manual/introduction/qgis_gui.html> — consultado el 1 de diciembre de 2026.
7. QGIS Documentation. User Manual: Opening Data. <https://docs.qgis.org/latest/en/docs/user_manual/managing_data_source/opening_data.html> — consultado el 1 de diciembre de 2026.
8. Instituto Geográfico Nacional. Red de Nivelación de Alta Precisión, línea 403, señal NP1997 (Oviedo): 5° 50′ 52″ W, 43° 21′ 42″ N (ETRS89). <https://datos-geodesia.ign.es/REDNAP/Lin00403/Lin00403.pdf> — consultado el 1 de diciembre de 2026.
