---
title: "1.1 El puesto de trabajo"
---

## Dónde estamos

Tenemos una pregunta: la ladera de Bustantigo arde una y otra vez; ¿qué le hace el fuego: vuelve el matorral, se queda el pasto o se abre el suelo desnudo? Tenemos cuatro pasos hacia la respuesta. Lo que todavía no tenemos es con qué trabajar: ni programa, ni carpetas, ni proyecto. Por ahí empezamos, y la pregunta de la lección es esta: ¿dónde y en qué coordenadas trabajar para que los metros sean metros?

## Qué tendremos al final

La carpeta del proyecto con un orden claro dentro y el fichero `bustantigo.qgz`: un proyecto de QGIS con el mapa de nuestra ladera abierto en el sistema de coordenadas correcto. En ese fichero iremos metiendo todo lo que hagamos a lo largo del libro.

## Por qué dedicarle una lección entera

Dentro de veinte lecciones tendremos unas quince imágenes de un gigabyte cada una, los perímetros de doce incendios, el modelo del relieve y un centenar de capas derivadas. Si no hay orden desde el primer día, en la vigésima tardaremos más en buscar un fichero que en calcular. Y si las capas están en sistemas de coordenadas distintos y no nos hemos dado cuenta, la superficie saldrá mal y no sabremos por qué.

Por eso ahora decidimos tres cosas una sola vez y para todo el libro: dónde está cada cosa, cómo se llama y en qué sistema de coordenadas trabajamos.

## Paso 1. Instalamos QGIS

QGIS es un programa gratuito para trabajar con mapas y datos espaciales. En él abriremos las imágenes, calcularemos índices, mediremos superficies y dibujaremos mapas.

El libro está escrito con QGIS 4.4.0; esta versión salió el 20 de noviembre de 2026 [1]. Vale la 4.4 o una posterior: en una versión más nueva algún botón puede estar en otro sitio, pero los pasos son los mismos.

Lo descargamos de la página <https://qgis.org/download/> [1]:

- **macOS:** un fichero `.dmg`. Lo abrimos y arrastramos QGIS a la carpeta `Applications`.
- **Windows:** un fichero `.msi` (se llama `QGIS-OSGeo4W-…msi`). Lo ejecutamos y aceptamos los pasos de la instalación.
- **Linux:** en la misma página hay instrucciones para cada distribución; no hay un instalador común ya preparado.

**Comprobación.** Abrimos QGIS y miramos la versión. macOS: menú `QGIS` → `About QGIS`. Windows / Linux: menú `Help` → `About`. En la ventana tiene que aparecer la versión 4.4 o superior.

## Paso 2. Ponemos QGIS en inglés

QGIS puede abrirse en el idioma de tu sistema. Lo pasamos a inglés, y este es el motivo: los nombres de los botones y de las herramientas del libro están en inglés; así los llaman en la documentación, en los foros y en cualquier equipo al que llegues a trabajar. Encontrar en la red la respuesta a «cómo se hace X» es muchísimo más fácil en inglés.

1. Abrimos la configuración. macOS: menú `QGIS` → `Preferences…` [2]. Windows / Linux: menú `Settings` → `Options…`.
2. A la izquierda elegimos la pestaña `General`.
3. Marcamos la casilla `Override System Locale`.
4. En la lista `User interface translation` elegimos `American English`.
5. Pulsamos `OK`, cerramos QGIS y lo abrimos de nuevo.

**Comprobación.** El menú superior empieza con las palabras `Project`, `Edit`, `View`, `Layer`.

## Paso 3. Creamos las carpetas

Creamos la carpeta `bustantigo` donde guardes tus proyectos de trabajo; no en el escritorio ni en descargas. En la ruta hasta ella no debe haber espacios ni letras con signos diacríticos: parte de las herramientas que usa QGIS falla con rutas así.

Dentro, cuatro carpetas y un fichero de texto:

```
bustantigo/
├── data/           # what we download, exactly as it came; we never edit it
├── work/           # what we compute ourselves
├── maps/           # finished maps and figures
├── project_qgis/   # the QGIS project file
└── log.txt         # our project diary
```

La regla principal aquí es una: **en `data/` solo está lo que hemos descargado, y tal como lo hemos descargado.** Todo lo que calculamos nosotros va a `work/`. Así, en cualquier momento se puede borrar `work/` y obtenerlo todo otra vez a partir de los datos de partida; y esa es precisamente la comprobación de que el trabajo es reproducible.

`log.txt` es el fichero de texto más simple, sin formato. Es un fichero, no una carpeta. En macOS: abrimos TextEdit, en el menú `Format` elegimos `Make Plain Text` y guardamos con el nombre `log.txt` en la carpeta `bustantigo`. Windows: Notepad guarda un fichero así directamente. Word y programas parecidos no sirven: añaden al fichero un formato que después estorba.

## Paso 4. Acordamos los nombres de los ficheros

El nombre de un fichero tiene que responder a la pregunta «qué es esto» sin abrirlo. Nuestra regla:

```
what_date_detail.extension
```

- solo letras latinas minúsculas, cifras, guion y guion bajo; sin espacios;
- la fecha, en la forma `2026-04-03`: año, mes, día. Así los ficheros se ordenan solos por tiempo;
- las partes del nombre se separan con guion bajo.

Ejemplos que aparecerán en las lecciones siguientes: `effis_294223.gpkg`, el perímetro del incendio de EFFIS; `nbr_2026-04-03.tif`, el índice NBR de la imagen del 3 de abril de 2026.

## Paso 5. Creamos el proyecto y fijamos el sistema de coordenadas

La Tierra es redonda y el mapa es plano. Un **sistema de coordenadas** (en inglés, coordinate reference system, abreviado CRS) es la regla con la que los puntos de la superficie de la Tierra se pasan al plano y reciben números: X e Y. Hay muchas reglas de estas, y cada una tiene un número en el registro internacional EPSG. Con ese número, cualquier programa sabe exactamente de qué regla se trata.

Necesitamos un sistema en el que las coordenadas sean metros. Entonces la distancia entre dos puntos sale con una simple resta, y la superficie, en metros cuadrados, sin conversiones. Ese sistema lo da la proyección UTM: divide la Tierra en 60 franjas verticales, los husos, de 6° de longitud de ancho, y dentro de cada huso mide la posición en metros.

**Data**

- Centro de la zona quemada de 2026 según el registro EFFIS 294223: latitud 43,3468° N, longitud 6,6746° W, es decir, `lon = -6.6746` [3].
- Sistema de coordenadas de nuestras imágenes Sentinel-2, tomado de los metadatos de la imagen del 3 de abril de 2026 (`MTD_TL.xml`, campo `HORIZONTAL_CS_NAME`): `WGS84 / UTM zone 29N`.

El número de huso se calcula a partir de la longitud así:

```
zone = floor((lon + 180) / 6) + 1
```

Aquí `lon` es la longitud en grados, con signo menos al oeste de Greenwich; `floor` significa quitar la parte decimal. Sustituimos: `(-6.6746 + 180) / 6 = 28.89`; quitamos la parte decimal, `28`; sumamos uno, `29`. Nuestra ladera está en el huso 29, como dicen los metadatos de la imagen.

Para el hemisferio norte, el número en el registro EPSG se obtiene así:

```
EPSG = 32600 + zone
```

`32600 + 29 = 32629`. El nombre completo del sistema es `WGS 84 / UTM zone 29N`, y su número, `EPSG:32629` [4].

Elegimos precisamente este para el proyecto porque es en el que llegan las imágenes. Una imagen es una malla de píxeles, y si el proyecto vive en otro sistema, QGIS recalcula esa malla al vuelo cada vez. Es más lento y, sobre todo, los píxeles dejan de coincidir con lo que hay en el fichero. Las capas vectoriales, perímetros y límites, se recalculan sin pérdidas, así que las adaptamos a las imágenes y no al revés.

Ahora lo hacemos:

1. Menú `Project` → `New`.
2. Menú `Project` → `Properties…` [2].
3. A la izquierda elegimos la pestaña `CRS`.
4. En el campo `Filter` escribimos `32629`.
5. En la lista de abajo hacemos clic en la línea `EPSG:32629 - WGS 84 / UTM zone 29N`.
6. Pulsamos `OK`.

**Comprobación.** En la esquina inferior derecha de la ventana de QGIS hay un botón con el texto `EPSG:32629`. Ese botón muestra siempre el sistema de coordenadas del proyecto [2]; acostúmbrate a echarle un vistazo.

![Ventana Project Properties, pestaña CRS: seleccionado el sistema EPSG:32629](../../images/ch01-01-project-crs-32629.jpg)

## Paso 6. Añadimos un mapa base

De momento el mapa está vacío. Añadimos un **mapa base**: un mapa del mundo ya hecho que se va cargando de internet por trozos. Solo sirve para ver dónde estamos; no interviene en los cálculos.

1. A la izquierda buscamos el panel `Browser`. Si no está: menú `View` → `Panels` → `Browser`.
2. En él desplegamos la línea `XYZ Tiles`.
3. Hacemos doble clic en `OpenStreetMap` [5].

Aparece el mapa del mundo y, en el panel `Layers`, la nueva capa del mapa base.

Si la línea `OpenStreetMap` no está: hacemos clic con el botón derecho en `XYZ Tiles` → `New Connection…`, en el campo `Name` escribimos `OpenStreetMap`, en el campo `URL`, `https://tile.openstreetmap.org/{z}/{x}/{y}.png`, y pulsamos `OK` [5].

## Paso 7. Localizamos nuestra ladera

**Data**

Centro de la zona quemada en el sistema EPSG:32629, conversión del punto 43,3468° N, 6,6746° W:

```
X = 688473 m
Y = 4801954 m
```

`X` es la distancia hacia el este e `Y`, hacia el norte, las dos en metros. El número `Y` se lee fácil: del ecuador a nuestra ladera hay 4802 kilómetros.

1. En la parte inferior de la ventana de QGIS buscamos el campo `Coordinate`.
2. Borramos lo que tiene escrito, tecleamos `688473,4801954` y pulsamos Enter. El mapa se centra en ese punto.
3. Al lado, en el campo `Scale`, elegimos de la lista `1:50000`.

**Comprobación.** Llevamos el cursor al centro del mapa. Los números del campo `Coordinate` cambian siguiendo al cursor [2] y en el centro están cerca de `688473` y `4801954`. En el mapa, las montañas del occidente de Asturias: la carretera AS-364 y las cumbres Pico Agudo y Pico Mancebón.

![Ventana de QGIS después del paso 7: mapa base, escala 1:50000, abajo a la derecha EPSG:32629. Mapa base © colaboradores de OpenStreetMap.](../../images/ch01-01-qgis-slope-1-50000.jpg)

## Paso 8. Guardamos el proyecto

1. Menú `Project` → `Save As…` [2].
2. Elegimos la carpeta `bustantigo/project_qgis/`.
3. Nombre del fichero: `bustantigo`. QGIS añade solo la extensión `.qgz`.

El fichero de proyecto no contiene los datos. En él está anotado qué capas hay abiertas, de dónde vienen, cómo están coloreadas y en qué sistema de coordenadas se muestra todo. Los datos se quedan en sus carpetas.

De ahí sale un ajuste importante. Menú `Project` → `Properties…` → pestaña `General` → línea `Save paths`: tiene que poner `Relative`. Significa que el proyecto recuerda el camino hasta los datos desde sí mismo («una carpeta más arriba y luego a `data`») y no desde la raíz del disco. Así, la carpeta `bustantigo` se puede llevar entera a otro disco o a otro ordenador y el proyecto se abre.

**Comprobación.** Cerramos QGIS y abrimos el fichero `bustantigo.qgz` con doble clic. El mapa vuelve al mismo sitio y abajo pone `EPSG:32629`.

## Paso 9. La primera anotación del diario

Abrimos `log.txt` y escribimos cuatro líneas. La fecha y la versión son las tuyas; a nosotros nos ha quedado así:

```
## 1.1 Workplace — 2026-12-01
- QGIS version: 4.4.0
- Project: project_qgis/bustantigo.qgz, CRS EPSG:32629
- Centre of the 2026 burn: X = 688473, Y = 4801954
```

Así será después de cada lección: qué hemos hecho, qué ficheros han aparecido, qué números hemos obtenido. Dentro de un mes, este fichero responderá a «de dónde ha salido este número» antes que la memoria.

## Dato curioso

El límite entre husos UTM pasa justo por Asturias. El huso 29 termina en el meridiano 6° de longitud oeste [4], y este cruza la región de norte a sur. Nuestra ladera (6,67° W) está en el huso 29. Oviedo (5,85° W) [6] ya está en el huso 30. Dos lugares de una misma región viven en sistemas de coordenadas distintos, y un mapa montado con datos de las dos mitades sin prestar atención a esto se desplazará cientos de kilómetros.

Por eso miramos el botón de la esquina inferior derecha desde la primera lección.

## Trucos de programador

- **Guarda más a menudo de lo que parece necesario.** `Ctrl+S` (macOS: `Cmd+S`) después de cada paso que sale bien. QGIS es un programa fiable, pero una imagen grande y una conexión floja pueden dejar colgado a cualquiera.
- **El fichero `.qgz` es un archivo comprimido.** Dentro hay un fichero de texto normal con la descripción del proyecto. Si un día el proyecto no se abre, se puede descomprimir como un zip y leerlo a simple vista.
- **No trabajes nunca en la carpeta de descargas.** Descargado: movido enseguida a `data/`. Un fichero que se queda en `Downloads` se borrará dentro de un mes con el resto de la basura, y el proyecto seguirá apuntando a él.
- **Un proyecto, una carpeta.** Todo lo que tiene que ver con la ladera está dentro de `bustantigo`. Así, la copia de seguridad es la copia de una sola carpeta.

## Términos nuevos

| Término | Qué es |
|---|---|
| CRS (coordinate reference system), sistema de coordenadas | la regla con la que un punto de la Tierra recibe los números X e Y |
| EPSG code, código EPSG | el número del sistema de coordenadas en el registro internacional; el del nuestro es 32629 |
| UTM | la proyección que divide la Tierra en 60 husos y mide la posición dentro del huso en metros |
| Project file, fichero de proyecto (`.qgz`) | la anotación de qué capas hay abiertas y cómo se muestran; los datos no están en él |
| Layer, capa | un conjunto de datos en el mapa: el mapa base, un perímetro, una imagen |
| Basemap, mapa base | un mapa de fondo ya hecho, de internet; para orientarse, no para calcular |
| Scale, escala | cuántas veces es el mapa más pequeño que el terreno; 1:50000: un centímetro en pantalla equivale a 500 metros |
| Relative path, ruta relativa | el camino hasta un fichero desde la carpeta del proyecto, y no desde la raíz del disco |

## Errores posibles

**Después del paso 6 el mapa sigue vacío.** El mapa base viene de internet. Comprueba la conexión; después, en el panel `Layers`, haz clic con el botón derecho en la capa del mapa base → `Zoom to Layer(s)`.

**Después del paso 7 el mapa muestra el mar o nada.** Lo más probable es que no esté fijado el sistema de coordenadas del proyecto y los números se hayan entendido como grados. Mira el botón de abajo a la derecha: si no pone `EPSG:32629`, vuelve al paso 5 y repite el paso 7.

**El campo `Coordinate` no acepta los números.** Entre X e Y tiene que haber una coma sin espacio, y dentro de los números, ni comas ni puntos: `688473,4801954`. Si el campo sigue sin reaccionar, pulsa `Ctrl+K` (macOS: `Cmd+K`): el cursor se coloca en la barra de búsqueda de abajo a la izquierda [2]; escribe allí `-6.6746 43.3468` y elige la línea que propone ir a la coordenada.

**El menú sigue en el idioma anterior.** El idioma solo cambia después de reiniciar QGIS.

**El proyecto se ha abierto, pero las capas están marcadas con un signo de exclamación.** QGIS no ha encontrado los ficheros en la ruta anotada. Es decir, la carpeta se ha movido y las rutas no eran `Relative`. Haz clic en el signo e indica dónde está ahora el fichero; después corrige el ajuste del paso 8.

## Pruébalo con tus datos

Coge el lugar de tu incendio y calcula el huso con la fórmula del paso 5. Para el hemisferio norte el código es `32600 + zone`; para el sur, `32700 + zone`. Compruébalo con los metadatos de cualquier imagen Sentinel-2 de tu zona: el sistema de coordenadas está escrito en el nombre de su tesela; las dos primeras cifras después de la letra `T` son el número de huso. La nuestra es la tesela `T29TPJ`, huso 29.

Las carpetas y la regla de nombres, cógelas tal cual: no dependen del lugar.

## Tres preguntas

1. ¿Por qué hemos elegido para el proyecto el sistema de coordenadas de las imágenes y no el sistema en el que se publican los mapas oficiales españoles?

   :::{dropdown} Respuesta
   Una imagen es una malla de píxeles. Si el proyecto está en otro sistema, QGIS recalcula la malla al vuelo y los píxeles de la pantalla dejan de coincidir con los píxeles del fichero. Las capas vectoriales se recalculan sin pérdidas, así que son ellas las que adaptamos a las imágenes.
   :::

2. ¿Qué se guarda exactamente en el fichero `bustantigo.qgz` y qué pasa si se borra la carpeta `data/`?

   :::{dropdown} Respuesta
   En el fichero de proyecto están la lista de capas, las rutas hasta ellas, el estilo y el sistema de coordenadas. Los datos no están en él. Si se borra `data/`, el proyecto se abre, pero las capas aparecen vacías, con un signo de exclamación.
   :::

3. ¿Para qué separarlo todo en `data/` y `work/`?

   :::{dropdown} Respuesta
   En `data/`, solo lo descargado, sin cambios; en `work/`, todo lo que hemos calculado nosotros. Así `work/` se puede borrar y obtener de nuevo a partir de los datos de partida. Si eso sale, el trabajo es reproducible.
   :::

## Tres ejercicios

1. Calcula el huso UTM y el código EPSG de Oviedo, longitud 5,85° W. No cambies el proyecto.

   :::{dropdown} Respuesta
   `lon = -5.85`; `(-5.85 + 180) / 6 = 29.03`; quitamos la parte decimal, `29`; más uno, huso `30`; `EPSG = 32600 + 30 = 32630`.
   :::

2. En el prólogo se dice que en la base de datos de EFFIS hay 2693 zonas quemadas en Asturias, de ellas 290 en Allande y Tineo. ¿Qué proporción es?

   :::{dropdown} Respuesta
   `290 / 2693 = 0.108`, es decir, alrededor del 11 %: aproximadamente una de cada nueve zonas quemadas de la región en esta base de datos.
   :::

3. Abre en el repositorio del libro el fichero `research/data-register.md` y busca cuántos productos Sentinel-2 hay anotados en él y desde qué órbita se tomaron.

   :::{dropdown} Respuesta
   Cinco productos: cuatro de nivel L2A (3, 8, 10 y 20 de abril de 2026) y uno de nivel L1C (3 de abril de 2026); todos de la órbita relativa R037, tesela T29TPJ.
   :::

## Lo que ya sabemos hacer

- Instalar QGIS y ponerlo en inglés, para que los nombres de la pantalla coincidan con el libro y con la documentación.
- Crear la carpeta del proyecto de forma que lo descargado esté separado de lo que hacemos nosotros.
- Poner a los ficheros nombres que dicen qué hay dentro y de qué fecha es.
- Sacar el número de huso UTM a partir de la longitud y explicar por qué para las superficies hace falta un sistema de coordenadas en metros.
- Localizar un lugar en el mapa por sus coordenadas y guardar el proyecto.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `bustantigo.qgz` | `bustantigo/project_qgis/` |
| `log.txt` con la primera anotación | `bustantigo/` |
| las carpetas vacías `data/`, `work/`, `maps/` | `bustantigo/` |

![La carpeta del proyecto después de la lección](../../images/ch01-01-project-folders.jpg)

## Fuentes

Lectura de apoyo: QGIS Documentation. A Gentle Introduction to GIS, 8. Coordinate Reference Systems. <https://docs.qgis.org/latest/en/docs/gentle_gis_introduction/coordinate_reference_systems.html> — consultado el 2 de diciembre de 2026.

1. QGIS. Download. <https://qgis.org/download/> — consultado el 1 de diciembre de 2026.
2. QGIS Documentation. User Manual: QGIS GUI. <https://docs.qgis.org/latest/en/docs/user_manual/introduction/qgis_gui.html> — consultado el 1 de diciembre de 2026.
3. European Forest Fire Information System (EFFIS). Burnt areas database, registro 294223. <https://forest-fire.emergency.copernicus.eu> — descarga del 19 de noviembre de 2026.
4. EPSG:32629, WGS 84 / UTM zone 29N. <https://epsg.io/32629> — consultado el 1 de diciembre de 2026.
5. QGIS Documentation. User Manual: Opening Data. <https://docs.qgis.org/latest/en/docs/user_manual/managing_data_source/opening_data.html> — consultado el 1 de diciembre de 2026.
6. Instituto Geográfico Nacional. Red de Nivelación de Alta Precisión, línea 403, señal NP1997 (Oviedo): 5° 50′ 52″ W, 43° 21′ 42″ N (ETRS89). <https://datos-geodesia.ign.es/REDNAP/Lin00403/Lin00403.pdf> — consultado el 1 de diciembre de 2026.
