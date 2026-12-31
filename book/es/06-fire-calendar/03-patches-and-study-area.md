---
title: "6.3 Los parches y el límite de la zona de estudio"
---

> **Ruta de la investigación.** Etapa 6 de 8: calendario del fuego. Ya conocemos el historial de fuego de cada lugar: en qué años ha ardido desde 1985 y cuántas veces. Hoy nos quedamos solo con el terreno del que trata nuestra investigación, lo dividimos en parches quemados y encontramos la zona de estudio en la que responderemos a las preguntas. Después viene la etapa de la vegetación.

## Dónde estamos

La vez anterior obtuvimos la capa `fire_history`: 17 077 lugares, y en cada uno están apuntados los años de los incendios.

Esta capa tiene dos problemas.

1. **Tiene todo el terreno seguido:** bosque, tierras de cultivo, prados, valles, cumbres, concejos vecinos. Y la investigación trata solo de la ladera de montaña con matorral que se quema para hacer pasto.
2. **Tiene mucha basura.** 15 036 lugares tienen menos de 5 hectáreas. La mayoría son franjas estrechas en los bordes, donde casi coinciden los límites de incendios de años distintos.

La pregunta de hoy: **¿cuántos parches quemados de verdad hay en nuestro terreno, y bastan para las respuestas?**

## Para qué sirve a la investigación

Queremos comparar laderas que ardieron una vez, dos veces, y tres o más. Para que la comparación sea honesta, en cada grupo hacen falta varios ejemplos independientes.

Un ejemplo independiente es un **parche quemado**: un trozo entero de ladera con una sola historia de fuego. Dentro del parche todo ardió en los mismos años, así que un parche es un solo ejemplo, tenga las hectáreas que tenga.

El plan de la investigación pone dos reglas, escritas antes de contar:

- en cada grupo, al menos **8 parches**; con menos no se puede estimar la dispersión dentro del grupo;
- la zona de estudio es **el cuadrado más pequeño** alrededor de la zona quemada de 2026 en el que esto se cumple: primero, 10 × 10 km; si no basta, 15 × 15 km, y así sucesivamente.

Hoy cumplimos esas reglas.

## Qué tendremos al final

- `work/land_10km.gpkg`: nuestro terreno en el cuadrado de 10 × 10 km.
- `work/patches_10km.gpkg`, **el resultado principal**: los parches quemados de 5 hectáreas o más, cada uno con su historial de fuego.
- `work/small_pieces_10km.gpkg`: los trozos de menos de 5 hectáreas: no los contamos, pero los mostramos.
- La respuesta: cuántos parches hay en cada grupo y si sirve el cuadrado de 10 km.

Lo que aprendemos a hacer: montar una máscara del terreno a partir de varias condiciones y unir los trozos con la misma historia en parches conectados.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. Hacen falta las capas `fire_2026`, `fire_history`, `MFE_12` y `mdt02_bustantigo`, y la capa de concejos `ideas_concejos — concejos`. Todas están ya en el proyecto.
- Unos 300 MB de espacio en el disco.
- Tiempo: dos horas y media.

## Investigación

El trabajo va en tres pasos: **recortar el terreno sobrante → unir los parches → contar.**

### Primero: recortar el terreno sobrante

Nuestro terreno tiene que cumplir cuatro condiciones. Cada una recorta lo suyo.

| Condición | Qué recorta | De dónde la sacamos |
|---|---|---|
| dentro del cuadrado alrededor de la zona quemada de 2026 | todo lo que está lejos | lo construimos nosotros |
| en Allande o en Tineo | los concejos vecinos: no son nuestra zona de búsqueda | la capa de concejos |
| terreno desarbolado | bosque, tierras de cultivo, prados de siega, pueblos: allí el terreno no lo cambia el fuego, sino el arado, la guadaña y las plantaciones | el mapa de vegetación MFE25, campo `UsoMFE` = `Desarbolado` |
| de 400 a 1200 m | el fondo de los valles profundos y las cumbres: allí el clima es otro, y la vida de la ladera, también | el modelo del relieve MDT02 |

El terreno desarbolado y los límites son perímetros. La altura es un raster. El ráster lo convertiremos en perímetros igual que el mapa de la zona quemada: primero, un ráster de «1, la altura sirve; 0, no sirve»; después, los perímetros de los unos.

El modelo MDT02 tiene celdas de 2 m. Esa precisión no hace falta para el límite de «por encima o por debajo de 400 m», y los perímetros saldrían de millones de escalones. Por eso, antes, pasamos a celdas de 10 m con la altura media. El límite se desplazará como mucho 10 m: una minucia al lado de un parche de 5 hectáreas.

### Segundo: unir los parches

Cuando superpongamos el historial de fuego sobre nuestro terreno, el terreno quedará cortado en trozos. Cada trozo tiene sus años de incendios (campo `fire_years`).

Pero los trozos vecinos con los **mismos** años son una misma ladera. Los han cortado líneas que no tienen nada que ver con el fuego, por ejemplo, el límite entre dos teselas del mapa de vegetación. Es decir, esos trozos hay que unirlos. Lo hace la herramienta `Dissolve`.

Pero solo se pueden unir los trozos que se **tocan** entre sí. Dos trozos con la historia «2017,2026» en extremos opuestos del cuadrado son dos laderas distintas, dos parches. De eso se encarga la casilla `Keep disjoint features separate`.

Aquí nos sirve haber ordenado los años en el historial de los lugares: para el programa, «2017,2026» y «2026,2017» son valores distintos, y esos trozos no se unirían.

### Tercero: contar

Contamos solo los parches **de 5 hectáreas o más**. Por qué 5: es el incendio más pequeño que dibuja ESFire30. Todo lo más pequeño son, sobre todo, franjas en los bordes de los incendios, y con ellas la regla de los ocho parches se cumpliría en falso. Los trozos de menos de 5 hectáreas no los tiramos en silencio: mostramos cuántos son y qué superficie ocupan.

Dividimos los parches en tres grupos: ardieron 1 vez, 2 veces, 3 o más. Si en cada grupo hay al menos 8, el cuadrado de 10 km sirve, y no hace falta construir nada más.

### Qué nos puede engañar

- **Geometrías no válidas.** Si en el mapa de vegetación hay una figura con un límite no válido, la superposición se parará. La arreglamos de antemano, como arreglamos la mancha de la zona quemada.
- **El borde del modelo del relieve.** Nuestro MDT02 son cuatro hojas alrededor del incendio. El cuadrado de 10 km cae dentro de ellas. Para un cuadrado mayor habría que descargar más hojas.
- **Olvidar el umbral de 5 hectáreas.** Sin él saldrán miles de parches, y la regla «se cumplirá» sobre la basura.

## Todo el camino de la lección en un relato

1. Encontramos el centro de la zona quemada de 2026 y construimos a su alrededor un cuadrado de 10 × 10 km.
2. Del cuadrado nos quedamos solo con lo que está en Allande y Tineo.
3. Del mapa de vegetación tomamos el terreno desarbolado, lo arreglamos y nos quedamos con el que está en el cuadrado.
4. Del modelo del relieve hacemos los perímetros del terreno de 400 a 1200 m, y nos quedamos con el terreno desarbolado solo a esas alturas. Ese es nuestro terreno.
5. Superponemos sobre nuestro terreno el historial de fuego: cada trozo recibe sus años de incendios.
6. Unimos los trozos vecinos con los mismos años en parches.
7. Dividimos los parches en «de 5 hectáreas o más» y «menores».
8. Contamos los parches de 5 hectáreas o más de cada grupo y comprobamos la regla de los ocho parches.

## Cómo se hace

### Paso 1. El centro de la zona quemada de 2026

**Qué hacemos y para qué.** La herramienta `Centroids` pone un punto en el centroide de cada objeto. La capa `fire_2026` tiene un solo objeto, la mancha de la zona quemada, así que saldrá un solo punto. La casilla `Create centroid for each part` no la marcamos: la mancha tiene cuatro partes (lo vimos cuando arreglamos su geometría), y necesitamos un solo centro de toda la mancha.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Project` | `Save` | el proyecto, guardado |
| 2 | menú `Processing` | `Toolbox` (en macOS, `Cmd+Alt+T`; en Windows y Linux, `Ctrl+Alt+T`) | el panel `Processing Toolbox` |
| 3 | cuadro de búsqueda del panel | escribir `centroids`; en el grupo `Vector geometry`, doble clic en `Centroids` | la ventana `Centroids` |
| 4 | `Input layer` | elegir `fire_2026` | |
| 5 | `Create centroid for each part` | no marcar la casilla | |
| 6 | `Centroids`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `burn_centre`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 7 | ventana | `Run` y después `Close` | la capa `burn_centre`, un punto |

**Comprobación.** `Identify Features`, clic en el punto de `burn_centre`. En la ventana `Identify Results`, desplegar `(Derived)`: `X`, cerca de `688469.0`; `Y`, cerca de `4801951.5`.

**Qué vimos y qué significa.** El centro de la zona quemada es el punto 688 469, 4 801 951, en los metros de nuestro sistema de coordenadas. Está a seis metros del punto 688 474, 4 801 954, en el que miramos el espectro antes y después del incendio: en medio de la ladera que ardió en 2026.

### Paso 2. Un cuadrado de 10 × 10 km

**Qué hacemos y para qué.** La herramienta `Rectangles, ovals, diamonds` construye alrededor de cada punto una figura del tamaño que se le indique. Le damos un rectángulo de 10 000 m de ancho y de alto, sin giro: saldrá un cuadrado de 10 × 10 km con los lados alineados con los ejes de coordenadas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `rectangles`; en el grupo `Vector geometry`, doble clic en `Rectangles, ovals, diamonds` | la ventana `Rectangles, Ovals, Diamonds` |
| 2 | `Input layer` | elegir `burn_centre` | |
| 3 | `Shape` | elegir `Rectangle` | |
| 4 | `Width` | escribir `10000`; a la derecha tiene que poner `meters` | |
| 5 | `Height` | escribir `10000`; a la derecha, `meters` | |
| 6 | `Rotation` | dejar `0` | |
| 7 | `Segments` | dejarlo como está: para un rectángulo no importa | |
| 8 | `Polygon`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `square_10km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 9 | ventana | `Run` y después `Close` | la capa `square_10km` |

**Comprobación.** Panel `Statistics` (menú `View` → `Panels` → `Statistics`), capa `square_10km`, botón `ε`, expresión `area($geometry) / 10000` → `OK`: `Sum`, `10000`, es decir, 10 000 ha = 10 × 10 km.

**Qué vimos y qué significa.** El cuadrado ha caído alrededor de la zona quemada, y la zona quemada queda en medio. Si se activa la capa de concejos, se ve que parte del cuadrado está en concejos vecinos. Esa parte la recortamos ahora.

![Figura 1. El cuadrado square_10km de 10 × 10 km alrededor de la zona quemada de 2026; en el centro, el punto burn_centre; el perímetro azul es la zona quemada.](../../images/ch06-03-01-square.jpg)

*Figura 1. Un cuadrado de 10 × 10 km alrededor de la zona quemada de 2026. Captura de pantalla de la autora, QGIS. Datos: ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 3. La zona de búsqueda: Allande y Tineo

**Qué hacemos y para qué.** De la capa de concejos tomamos dos, Allande y Tineo, y los guardamos en un fichero propio. La expresión es la misma con la que los seleccionamos cuando comprobamos ESFire30.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `extract by expression`; en el grupo `Vector selection`, doble clic en `Extract by expression` | la ventana `Extract by Expression` |
| 2 | `Input layer` | elegir `ideas_concejos — concejos` | |
| 3 | `Expression` | escribir `"CONCEJO" IN ('ALLANDE', 'TINEO')` | |
| 4 | `Matching features`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `search_area`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching` | dejar `[Skip output]` | |
| 6 | ventana | `Run` y después `Close` | la capa `search_area`, dos objetos |

**Qué vimos y qué significa.** La capa `search_area` son dos concejos: toda la zona de búsqueda.

![Figura 2. La capa search_area —Allande y Tineo— debajo del cuadrado: se ve que parte del cuadrado sale de sus límites.](../../images/ch06-03-02-search-area.jpg)

*Figura 2. La zona de búsqueda —Allande y Tineo— y el cuadrado. Captura de pantalla de la autora, QGIS. Datos: ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; mapa de fondo © OpenStreetMap contributors.*

### Paso 4. El cuadrado dentro de Allande y Tineo

**Qué hacemos y para qué.** La herramienta `Intersection` deja solo la parte del cuadrado que está dentro de Allande y Tineo, y la corta por el límite entre los concejos. Conserva los campos de las dos capas; las listas `Input fields to keep` y `Overlay fields to keep` las dejamos vacías: así se conservan todos los campos.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `intersection`; en el grupo `Vector overlay`, doble clic en `Intersection` | la ventana `Intersection` |
| 2 | `Input layer` | elegir `square_10km` | |
| 3 | `Overlay layer` | elegir `search_area` | |
| 4 | `Input fields to keep` y `Overlay fields to keep` | dejarlas vacías | |
| 5 | `Intersection`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `search_square_10km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 6 | ventana | `Run` y después `Close` | la capa `search_square_10km`, dos objetos |

**Comprobación.** Botón derecho en `search_square_10km` → `Open Attribute Table`: dos filas; en el campo `CONCEJO`, `ALLANDE` y `TINEO`. Panel `Statistics` (menú `View` → `Panels` → `Statistics`), capa `search_square_10km`, botón `ε`, expresión `area($geometry) / 10000` → `OK`: `Sum`, `7680.7`.

**Qué vimos y qué significa.** De las 10 000 ha del cuadrado, 7680,7 ha están en Allande y Tineo: 3202,1 ha en Allande y 4478,6 ha en Tineo (se ve si se selecciona una fila de la tabla y se mira `Sum` con la casilla `Selected features only`). Las otras 2319 ha son concejos vecinos: no son nuestra zona de búsqueda.

![Figura 3. La capa search_square_10km (azul claro): el cuadrado recortado por los límites de Allande y Tineo.](../../images/ch06-03-03-search-square.jpg)

*Figura 3. El cuadrado recortado por los límites de Allande y Tineo. Captura de pantalla de la autora, QGIS. Datos: ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; mapa de fondo © OpenStreetMap contributors.*

### Paso 5. El terreno desarbolado según el mapa MFE25

**Qué hacemos y para qué.** Del mapa de vegetación tomamos los objetos con `UsoMFE` = `Desarbolado`. La herramienta `Extract by attribute` lo hace sin expresión: elegimos el campo, el signo y el valor. El valor lo escribimos exactamente como está en el mapa: con mayúscula inicial y sin comillas.

**Datos**

- **La capa `MFE_12`: el mapa forestal oficial de Asturias, el Mapa Forestal de España 1:25 000 (MFE25).** Lo descargamos cuando averiguamos qué crecía en la ladera antes del fuego: la página del MITECO «MFE25, base cartográfica IFN4. Principado de Asturias», el archivo `mfe_principadodeasturias.zip`; lo tenemos en `bustantigo/data/mfe25_<date>/mfe_principadodeasturias/`. Entonces también lo leímos: el mapa lo dibuja un fotointérprete sobre la ortofoto del PNOA, divide el terreno en teselas de vegetación homogénea y describe cada una; para Asturias, el mapa más reciente está hecho con imágenes de 2006–2007 y se publicó en 2012. Licencia CC BY 4.0, con la cita «© Ministerio para la Transición Ecológica y el Reto Demográfico».
- **El campo `UsoMFE`**: el tipo de terreno según el mapa. Entonces no lo usamos, así que lo vemos ahora. En el mapa de Asturias tiene siete valores: `Arbolado` (bosque), `Arbolado ralo` (bosque claro), `Arbolado disperso` (árboles sueltos), `Desarbolado` (terreno desarbolado: matorral, brezal, prados naturales, roquedos, canchales, suelo desnudo, terreno desarbolado quemado), `Cultivos` (tierras de cultivo y prados de siega), `Artificial` (terreno edificado, carreteras) y `Agua` (agua). Se pueden ver así: botón derecho en `MFE_12` → `Properties…` → `Symbology` → `Categorized`, `Value`, `UsoMFE` → `Classify`; aparecerán todos los valores del campo. Después, `Cancel`, para no cambiar los colores de la capa. Necesitamos uno: `Desarbolado`.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `extract by attribute`; en el grupo `Vector selection`, doble clic en `Extract by attribute` | la ventana `Extract by Attribute` |
| 2 | `Input layer` | elegir `MFE_12` | |
| 3 | `Selection attribute` | elegir `UsoMFE` | |
| 4 | `Operator` | elegir `=` | |
| 5 | `Value` | escribir `Desarbolado` | |
| 6 | `Extracted (attribute)`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `mfe_desarbolado`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 7 | `Extracted (non-matching)` | dejar `[Skip output]` | |
| 8 | ventana | `Run` y después `Close` | la capa `mfe_desarbolado` |
| 9 | panel `Layers` | botón derecho en `mfe_desarbolado` → `Show Feature Count` | `[7734]` |

**Qué vimos y qué significa.** 7734 objetos de terreno desarbolado en toda Asturias. La capa está en el sistema de coordenadas del propio mapa, `EPSG:25830`; no pasa nada: al superponerla, QGIS la pasará solo al sistema del cuadrado.

![Figura 4. La capa mfe_desarbolado: el terreno desarbolado del MFE25 en todo el mapa de Asturias, 7734 objetos.](../../images/ch06-03-04-mfe-desarbolado.jpg)

*Figura 4. El terreno desarbolado del MFE25 en toda Asturias. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; mapa de fondo © OpenStreetMap contributors.*

### Paso 6. Arreglamos las geometrías del terreno desarbolado

**Qué hacemos y para qué.** En el mapa de vegetación hay un objeto con la geometría no válida. La superposición se pararía en él con el mensaje `has invalid geometry`, así que lo arreglamos de antemano con la misma herramienta y el mismo método que la mancha de la zona quemada.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `fix geometries`; en el grupo `Vector geometry`, doble clic en `Fix geometries` | la ventana `Fix Geometries` |
| 2 | `Input layer` | elegir `mfe_desarbolado` | |
| 3 | `Repair method` | elegir `Structure` | |
| 4 | `Fixed geometries`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `mfe_desarbolado_valid`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 5 | ventana | `Run` y después `Close` | la capa `mfe_desarbolado_valid`, `[7734]` |

**Qué vimos y qué significa.** Hay los mismos objetos: el arreglo no borra nada. El objeto no válido era uno, y ahora su geometría está escrita según las reglas.

![Figura 5. La capa mfe_desarbolado_valid: el mismo terreno desarbolado después de arreglar las geometrías; en el mapa no ha cambiado nada.](../../images/ch06-03-05-mfe-valid.jpg)

*Figura 5. El terreno desarbolado después de arreglar las geometrías. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; mapa de fondo © OpenStreetMap contributors.*

### Paso 7. El terreno desarbolado en el cuadrado

**Qué hacemos y para qué.** Superponemos el terreno desarbolado sobre el cuadrado dentro de Allande y Tineo. Quedará solo el terreno desarbolado de nuestra zona de búsqueda dentro del cuadrado. La capa de entrada es el cuadrado: así el resultado estará en su sistema de coordenadas, `EPSG:32629`, como todas nuestras capas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `intersection`; en el grupo `Vector overlay`, doble clic en `Intersection` | la ventana `Intersection` |
| 2 | `Input layer` | elegir `search_square_10km` | |
| 3 | `Overlay layer` | elegir `mfe_desarbolado_valid` | |
| 4 | `Input fields to keep` y `Overlay fields to keep` | dejarlas vacías | |
| 5 | `Intersection`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `mfe_square_10km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 6 | ventana | `Run` y después `Close` | la capa `mfe_square_10km`, `[35]` |

**Comprobación.** Panel `Statistics`, capa `mfe_square_10km`, expresión `area($geometry) / 10000`: `Sum`, `5736.9`.

**Qué vimos y qué significa.** En el cuadrado, dentro de Allande y Tineo, hay 5736,9 ha de terreno desarbolado: tres cuartas partes de la zona de búsqueda del cuadrado. En la tabla de la capa se ve qué terreno es: en el campo `DesTipEstr` pone casi siempre `Arbustedos` (matorral), 5689,2 ha; un poco de `Herbazal-Pastizal` (prado natural), 35,8 ha, y de `Canchales` (pedreras), 11,8 ha. Esta es justo la ladera de montaña de la que trata nuestra pregunta: matorral que arde y vuelve a crecer.

![Figura 6. La capa mfe_square_10km (naranja): el terreno desarbolado dentro del cuadrado, en Allande y Tineo, 35 objetos.](../../images/ch06-03-06-mfe-square.jpg)

*Figura 6. El terreno desarbolado en el cuadrado. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); límites: Administración del Principado de Asturias, CC BY 4.0; IGN; mapa de fondo © OpenStreetMap contributors.*

### Paso 8. Las alturas en una malla de 10 m

**Qué hacemos y para qué.** Pasamos el modelo del relieve a celdas de 10 m, con la media de las alturas. La herramienta `Warp (reproject)` sabe hacer dos cosas a la vez: pasar un ráster a otro sistema de coordenadas y darle un nuevo tamaño de celda. Nuestro MDT02 está en `ETRS89 / UTM zone 29N`, y todas nuestras capas, en `EPSG:32629`; lo pasamos. El método de remuestreo es `Average`: la altura de la celda nueva es la media de todas las celdas antiguas que han caído en ella.

**Datos**

- **La capa `mdt02_bustantigo`: el modelo del relieve MDT02, segunda cobertura.** Es un modelo del propio terreno, sin vegetación ni construcciones: la altura sobre el mar en cada celda de 2 × 2 m, hecho con el vuelo láser del PNOA. Lo descargamos cuando conocimos el ráster y el modelo del relieve: CNIG, Centro de Descargas, producto `MDT02 - 2ª cobertura`, las cuatro hojas que hay bajo la zona quemada —0026-3, 0026-4, 0050-1 y 0050-2—, en el sistema `ETRS89 / UTM zone 29N`; las tenemos en `bustantigo/data/mdt02_<date>/`. Cuando miramos el ráster por dentro, juntamos las cuatro hojas en un ráster virtual, `work/mdt02_bustantigo.vrt`, y ese es el que usamos. Las celdas vacías (NoData) del MDT02 llevan el número −32767. Licencia CC BY 4.0, con la cita «Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es».

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `warp`; en el grupo `GDAL` → `Raster projections`, doble clic en `Warp (reproject)` | la ventana `Warp (Reproject)` |
| 2 | `Input layer` | elegir `mdt02_bustantigo` | |
| 3 | `Source CRS` | dejarlo vacío: QGIS tomará el sistema del fichero | |
| 4 | `Target CRS`, icono para elegir el sistema, a la derecha | buscar `EPSG:32629 - WGS 84 / UTM zone 29N` → `OK` | |
| 5 | `Resampling method to use` | elegir `Average` | |
| 6 | `Nodata value for output bands` | dejarlo vacío | |
| 7 | `Output file resolution in target georeferenced units` | escribir `10` | |
| 8 | `Reprojected`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `dem10`, tipo `TIF files (*.tif)` → `Save` | |
| 9 | ventana | `Run` y después `Close` | la capa `dem10` |

**Comprobación.** Botón derecho en `dem10` → `Properties…` → pestaña `Information`: tamaño, `2765` × `1937` celdas; tamaño de celda, `10` × `-10`; sistema, `EPSG:32629`. `OK`.

**Qué vimos y qué significa.** Es el mismo relieve, pero con celdas veinticinco veces mayores en superficie. A ojo, la imagen casi no ha cambiado: los valles y las lomas siguen en su sitio. Se han ido los detalles pequeños, de un par de metros, que no necesitamos para el límite de 400 m.

![Figura 7. La capa dem10: el modelo del relieve en una malla de 10 m; lo claro, alto; lo oscuro, bajo; los valles se ven como ramas oscuras.](../../images/ch06-03-07-dem10.jpg)

*Figura 7. El modelo del relieve en una malla de 10 m. Captura de pantalla de la autora, QGIS. Datos: MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 9. El ráster «de 400 a 1200 m»

**Qué hacemos y para qué.** En la calculadora de rásteres escribimos una condición. Una comparación en la calculadora da 1 si la condición se cumple, y 0 si no. `AND` exige que las dos condiciones se cumplan a la vez. Es decir, una celda solo recibirá un 1 si su altura no es menor que 400 ni mayor que 1200 m.

Un ejemplo a mano. Una celda con una altura de 650 m: 650 ≥ 400, 1; 650 ≤ 1200, 1; 1 AND 1 = 1. Una celda en un valle, a 320 m: 320 ≥ 400, 0; 0 AND cualquier cosa = 0.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `raster calculator`; en el grupo `Raster analysis`, doble clic en `Raster calculator` | la ventana `Raster calculator` |
| 2 | `Input layers`, botón `…` a la derecha | marcar solo `dem10`, `OK` | una capa elegida |
| 3 | `Expression` | escribir `("dem10@1" >= 400) AND ("dem10@1" <= 1200)` | |
| 4 | `Calculated`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `band_400_1200`, tipo `TIF files (*.tif)` → `Save` | |
| 5 | ventana | `Run` y después `Close` | la capa `band_400_1200` |

**Comprobación.** `Identify Features`, clic en una celda de `band_400_1200` en medio de la zona quemada de 2026: el valor es `1`. Clic en una celda de otro color en el fondo de cualquier valle profundo: `0`.

**Qué vimos y qué significa.** En el mapa, un ráster de dos colores: las laderas de altura media son unos; el fondo de los valles profundos y alguna cumbre por encima de 1200 m, ceros. Más allá del borde de las hojas del MDT02 no hay ninguna celda.

![Figura 8. La capa band_400_1200: en blanco, la altura de 400 a 1200 m (1); en negro, más baja o más alta (0).](../../images/ch06-03-08-band.jpg)

*Figura 8. El ráster «de 400 a 1200 m». Captura de pantalla de la autora, QGIS. Datos: MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 10. El ráster de alturas, en perímetros

**Qué hacemos y para qué.** Rodeamos las manchas de ceros y de unos, como rodeamos el mapa de la zona quemada. Aquí no marcamos la casilla de la conectividad de 8 vecinos: solo necesitamos la superficie del terreno que sirve, no las manchas por separado, así que da igual que las partes que se tocan por una esquina sean un polígono o dos.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `polygonize`; en el grupo `GDAL` → `Raster conversion`, doble clic en `Polygonize (raster to vector)` | la ventana `Polygonize (Raster to Vector)` |
| 2 | `Input layer` | elegir `band_400_1200` | |
| 3 | `Band number` | dejar `Band 1` | |
| 4 | `Name of the field to create` | dejar `DN` | |
| 5 | `Use 8-connectedness` | no marcar la casilla | |
| 6 | `Vectorized`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `band_polygons`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 7 | ventana | `Run` y después `Close` | la capa `band_polygons`, `[59]` |

**Qué vimos y qué significa.** 59 polígonos: manchas de terreno de 400 a 1200 m y manchas por encima o por debajo.

![Figura 9. La capa band_polygons: el mismo ráster en perímetros, 59 polígonos.](../../images/ch06-03-09-band-polygons.jpg)

*Figura 9. El ráster de alturas en perímetros. Captura de pantalla de la autora, QGIS. Datos: MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 11. Nos quedamos con las alturas de 400 a 1200 m

**Qué hacemos y para qué.** Nos quedamos con los polígonos con `DN` = 1.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `extract by expression`; en el grupo `Vector selection`, doble clic en `Extract by expression` | la ventana `Extract by Expression` |
| 2 | `Input layer` | elegir `band_polygons` | |
| 3 | `Expression` | escribir `"DN" = 1` | |
| 4 | `Matching features`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `band_in`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching` | dejar `[Skip output]` | |
| 6 | ventana | `Run` y después `Close` | la capa `band_in`, `[24]` |

**Qué vimos y qué significa.** 24 polígonos de terreno de 400 a 1200 m. Aquí no hay geometrías no válidas: sin la conectividad de 8 vecinos, los polígonos no se tocan a sí mismos por una esquina, así que no hace falta arreglar nada.

![Figura 10. La capa band_in: solo quedan los polígonos con una altura de 400 a 1200 m, 24 objetos.](../../images/ch06-03-10-band-in.jpg)

*Figura 10. Las alturas de 400 a 1200 m. Captura de pantalla de la autora, QGIS. Datos: MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 12. El terreno del estudio

**Qué hacemos y para qué.** Superponemos el terreno desarbolado del cuadrado sobre las alturas de 400 a 1200 m. Es la última de las cuatro condiciones: sale el terreno del estudio.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `intersection`; en el grupo `Vector overlay`, doble clic en `Intersection` | la ventana `Intersection` |
| 2 | `Input layer` | elegir `mfe_square_10km` | |
| 3 | `Overlay layer` | elegir `band_in` | |
| 4 | `Input fields to keep` y `Overlay fields to keep` | dejarlas vacías | |
| 5 | `Intersection`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `land_10km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 6 | ventana | `Run` y después `Close` | la capa `land_10km`, `[34]` |
| 7 | menú `Project` | `Save` | el proyecto, guardado |

**Comprobación.** Panel `Statistics`, capa `land_10km`, expresión `area($geometry) / 10000`: `Sum`, `5670.9`.

**Qué vimos y qué significa.** El terreno del estudio en el cuadrado de 10 km son 5670,9 ha. La condición de las alturas solo ha recortado 66 ha del terreno desarbolado (5736,9 − 5670,9): casi todo el matorral del cuadrado ya está a alturas de 400 a 1200 m. Encaja bien con que el incendio de 2026 esté entre 460 y 1090 m.

![Figura 11. La capa land_10km (oscura, dentro del cuadrado): el terreno del estudio, desarbolado, de 400 a 1200 m, en Allande y Tineo.](../../images/ch06-03-11-land.jpg)

*Figura 11. El terreno del estudio. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 13. El historial de fuego en el terreno del estudio

**Qué hacemos y para qué.** Superponemos el historial de fuego de cada lugar sobre el terreno del estudio. La capa de entrada es `fire_history`: así cada trozo del resultado tendrá los campos del historial, `fire_years`, `n_fires` y `last_year`. Los trozos de `fire_history` que quedan fuera del terreno del estudio se caen solos.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `intersection`; en el grupo `Vector overlay`, doble clic en `Intersection` | la ventana `Intersection` |
| 2 | `Input layer` | elegir `fire_history` | |
| 3 | `Overlay layer` | elegir `land_10km` | |
| 4 | `Input fields to keep` y `Overlay fields to keep` | dejarlas vacías | |
| 5 | `Intersection`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `burnt_land_10km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 6 | ventana | `Run`; esperar unos diez segundos; después, `Close` | la capa `burnt_land_10km`, `[2024]` |

**Comprobación.** Panel `Statistics`, capa `burnt_land_10km`, expresión `area($geometry) / 10000`: `Sum`, `4495.1`.

**Qué vimos y qué significa.** De las 5670,9 ha del terreno del estudio, 4495,1 ha han ardido al menos una vez desde 1985: el 79 %. No han ardido 1175,8 ha. Cuatro quintas partes del matorral de montaña alrededor de Bustantigo han pasado por el fuego desde 1985.

![Figura 12. La capa burnt_land_10km: el historial de fuego en el terreno del estudio, 2024 trozos.](../../images/ch06-03-12-burnt-land.jpg)

*Figura 12. El historial de fuego en el terreno del estudio. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 14. Unimos los trozos con la misma historia en parches

**Qué hacemos y para qué.** La herramienta `Dissolve` une los objetos que tienen el mismo valor en el campo elegido. El campo es `fire_years`. La casilla `Keep disjoint features separate` está escondida en el apartado `Advanced Parameters`, abajo en la ventana: hay que desplegarlo. Con esta casilla, los trozos con la misma historia que no se tocan entre sí se quedarán como parches aparte.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `dissolve`; en el grupo `Vector geometry`, doble clic en `Dissolve` | la ventana `Dissolve` |
| 2 | `Input layer` | elegir `burnt_land_10km` | |
| 3 | `Dissolve field(s)`, botón `…` a la derecha | marcar solo `fire_years`, `OK` | en el campo, `1 field(s) selected` |
| 4 | abajo en la ventana, `Advanced Parameters` | hacer clic en el triángulo para desplegar el apartado | se ve la casilla `Keep disjoint features separate` |
| 5 | `Keep disjoint features separate` | marcar la casilla | |
| 6 | `Dissolved`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `patches_all_10km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 7 | ventana | `Run` y después `Close` | la capa `patches_all_10km`, `[4884]` |

**Qué vimos y qué significa.** Los 2024 trozos se han unido y se han vuelto a separar en 4884 parches conectados. Hay más parches que trozos porque muchos trozos de `fire_history` son varias partes sueltas de una misma historia en sitios distintos, y ahora cada parte conectada es un parche. La superficie no ha cambiado: unir no añade ni quita nada (compruébalo con `Sum` en el panel `Statistics`: otra vez `4495.1`).

![Figura 13. La capa patches_all_10km: los trozos con la misma historia unidos en parches conectados, 4884.](../../images/ch06-03-13-patches-all.jpg)

*Figura 13. Los trozos con la misma historia, unidos en parches. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 15. Los parches de 5 hectáreas o más

**Qué hacemos y para qué.** Repartimos los parches en dos ficheros: de 5 hectáreas (50 000 m²) o más, los parches; los menores, trozos que no cuentan como parches. El segundo fichero también lo guardamos: el plan exige mostrar cuántos son y qué superficie tienen.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `extract by expression`; en el grupo `Vector selection`, doble clic en `Extract by expression` | la ventana `Extract by Expression` |
| 2 | `Input layer` | elegir `patches_all_10km` | |
| 3 | `Expression` | escribir `area($geometry) >= 50000` | |
| 4 | `Matching features`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `patches_10km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `small_pieces_10km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 6 | ventana | `Run` y después `Close` | las capas `patches_10km` y `small_pieces_10km` |
| 7 | panel `Layers` | botón derecho en cada una → `Show Feature Count` | `patches_10km`, `[209]`; `small_pieces_10km`, `[4675]` |

**Comprobación.** 209 + 4675 = 4884: todos los parches se han repartido entre los dos ficheros. Panel `Statistics`, expresión `area($geometry) / 10000`: en `patches_10km`, `Sum` es `2705.9`; en `small_pieces_10km`, `1789.2`; juntos, 4495,1.

**Qué vimos y qué significa.** Parches de verdad de 5 hectáreas o más hay 209, con 2705,9 ha de terreno quemado. Otros 4675 trozos de menos de 5 hectáreas ocupan 1789,2 ha: dos quintas partes del terreno quemado. Es mucho, y es importante decirlo con honestidad: en este terreno, el fuego ha pasado tantas veces y de forma tan irregular que sus historias están rotas en retazos pequeños. Responderemos a las preguntas con los parches de 5 hectáreas o más, y la superficie de los trozos la mostraremos al lado de cada respuesta.

![Figura 14. Las capas patches_10km (209 parches de 5 hectáreas o más) y small_pieces_10km (4675 trozos de menos de 5 hectáreas).](../../images/ch06-03-14-patches.jpg)

*Figura 14. Los parches de 5 hectáreas o más y los trozos pequeños. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 16. Cuántos parches hay en cada grupo

**Qué hacemos y para qué.** Contamos los parches de 5 hectáreas o más según su número de incendios: uno, dos, tres o más. Esa es precisamente la comprobación de la regla.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | seleccionar la capa `patches_10km` | |
| 2 | menú `Edit` → `Select` | `Select Features by Expression…`; expresión `"n_fires" = 1` → `Select Features`, `Close` | |
| 3 | botón derecho en `patches_10km` → `Open Attribute Table` | leer el título | `Selected: 64` |
| 4 | panel `Statistics`, capa `patches_10km`, expresión `area($geometry) / 10000`, casilla `Selected features only` | leer `Sum` | `1119.4` |
| 5 | menú `Edit` → `Select` | `Select Features by Expression…`; expresión `"n_fires" = 2` → `Select Features`, `Close` | en el título de la tabla, `Selected: 70` |
| 6 | panel `Statistics` | leer `Sum` | `938.3` |
| 7 | menú `Edit` → `Select` | `Select Features by Expression…`; expresión `"n_fires" >= 3` → `Select Features`, `Close` | en el título de la tabla, `Selected: 75` |
| 8 | panel `Statistics` | leer `Sum` | `648.1` |
| 9 | menú `Edit` → `Select` | `Deselect Features from All Layers` | la selección, quitada |

**Qué vimos y qué significa.**

| Cuántas veces ha ardido desde 1985 | Parches de 5 ha o más | Superficie, ha |
|---|---|---|
| 1 | 64 | 1119,4 |
| 2 | 70 | 938,3 |
| 3 o más | 75 | 648,1 |

En cada grupo hay muchos más de ocho parches: de 64 a 75. La regla se cumple ya con el cuadrado más pequeño, el de 10 km. Es decir, **la zona de estudio es el cuadrado de 10 × 10 km alrededor de la zona quemada de 2026**, dentro de Allande y Tineo, en el terreno desarbolado de 400 a 1200 m. No hace falta un cuadrado mayor, y no tendremos que juntar los grupos «dos» y «tres o más»: a la pregunta del suelo desnudo podremos responder como a una pregunta de tendencia, con uno, dos, y tres o más incendios.

### Paso 17. Lo comprobamos en un lugar conocido

**Qué hacemos y para qué.** La ladera bajo Bustantigo, el punto 688474, 4801954. La vez anterior vimos aquí un trozo de 132 ha con la historia «2017,2026». Ahora, en el terreno del estudio, tiene que haberse convertido en un parche con la misma historia, pero menor: parte de aquel trozo estaba fuera del terreno desarbolado.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | abajo en la ventana de QGIS, campo `Coordinate` | escribir `688474,4801954`, Enter | el mapa se ha centrado en el punto |
| 2 | campo `Scale` | escribir `1:5000`, Enter | |
| 3 | panel `Layers` | seleccionar la capa `patches_10km` | |
| 4 | barra de herramientas | `Identify Features`, clic en el centro del mapa | la ventana `Identify Results` |
| 5 | ventana `Identify Results` | leer `fire_years` y, en `(Derived)`, `Area (Cartesian)` | `fire_years` = `2017,2026`; superficie, unas 17 ha (las unidades y el redondeo los elige QGIS: puede salir `17 ha` o unos `167000 m²`) |

**Qué vimos y qué significa.** El parche bajo el punto ardió en 2017 y 2026, como tiene que ser, y ocupa unas 17 ha. El resto de aquel trozo de 132 ha o no es terreno desarbolado según el mapa MFE25, o son parches aparte con la misma historia: el mayor parche «2017,2026» del cuadrado tiene 101,8 ha.

![Figura 15. La ventana Identify Results en la ladera bajo Bustantigo: un parche de patches_10km con la historia 2017,2026, n_fires 2, superficie de 17 ha.](../../images/ch06-03-15-identify.jpg)

*Figura 15. Un parche en la ladera bajo Bustantigo: los años 2017 y 2026. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026).*

### Paso 18. Miramos los parches en el mapa

**Qué hacemos y para qué.** Coloreamos los parches según su número de incendios y ponemos el cuadrado encima, para ver la zona de estudio entera.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `patches_10km` → `Properties…` → pestaña `Symbology` | |
| 2 | lista de arriba | elegir `Categorized` | |
| 3 | `Value` | elegir `n_fires` | |
| 4 | `Color ramp` | elegir `Reds` | |
| 5 | botón de abajo | `Classify` | filas 1, 2, 3, 4 y 5 |
| 6 | ventana | `OK` | los parches, coloreados |
| 7 | panel `Layers` | botón derecho en `square_10km` → `Properties…` → `Symbology`; `Simple Fill`; `Fill style`, `No Brush`; `Stroke width`, `0.8` → `OK` | el cuadrado se ve como un solo marco |
| 8 | panel `Layers` | desmarcar todas las capas menos `patches_10km`, `land_10km`, `square_10km` y el mapa de fondo | |
| 9 | menú `Project` | `Save` | el proyecto, guardado |

**Qué vimos y qué significa.** Dentro del marco del cuadrado, el terreno del estudio es gris, y sobre él hay parches rojos. Los parches claros, que ardieron una vez, son mayores; los oscuros, que ardieron tres o más veces, son más pequeños y se agrupan en las mismas laderas. Los huecos blancos dentro del cuadrado son bosque, tierras de cultivo, prados de siega, valles y terreno de los concejos vecinos: no están en la investigación.

![Figura 16. Los parches de patches_10km coloreados según el número de incendios (1, 64; 2, 70; 3, 56; 4, 15; 5, 4), sobre el terreno del estudio, dentro del marco del cuadrado de 10 km.](../../images/ch06-03-16-map-square.jpg)

*Figura 16. Los parches según el número de incendios en el terreno del estudio. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

![Figura 17. Lo mismo, más de cerca: la zona quemada de 2026 (perímetro azul) está sobre parches con historias distintas.](../../images/ch06-03-17-map-zoom.jpg)

*Figura 17. La zona quemada de 2026 sobre parches con historias distintas. Captura de pantalla de la autora, QGIS. Datos: MFE25 © MITECO; MDT02: Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es; ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 19. Lo apuntamos en el diario

**Qué hacemos y para qué.** El diario es la memoria del proyecto: qué tomamos, qué hicimos y qué obtuvimos.

Abrimos `bustantigo/log.txt` y añadimos al final la fecha y nuestros números en lugar de `...`:

```
## Fire patches and the study area — <date>
- square 10 x 10 km around the centroid of the 2026 burn (..., ...): work/square_10km.gpkg; in Allande and Tineo: ... ha
- non-forest land, MFE25 UsoMFE = Desarbolado, in the square: ... ha; between 400 and 1200 m (MDT02 averaged to 10 m): work/land_10km.gpkg, ... ha
- fire history on that land: work/burnt_land_10km.gpkg, ... ha burnt at least once since 1985; not burnt ... ha
- Dissolve by fire_years, disjoint parts kept separate: ... connected pieces; patches of at least 5 ha: work/patches_10km.gpkg, ..., ... ha; smaller pieces: work/small_pieces_10km.gpkg, ..., ... ha
- patches by number of fires: 1 fire ..., 2 fires ..., 3 or more ...; rule of 8 patches per group: met with the 10 km square
- check: point 688474, 4801954: patch with fire_years ..., ... ha
- limit: MFE25 is drawn on images of 2006-2007; pieces smaller than 5 ha are reported, not used in the answers
```

## Qué ha salido y qué significa

| | Superficie, ha |
|---|---|
| Cuadrado de 10 × 10 km | 10 000,0 |
| de él, en Allande y Tineo | 7 680,7 |
| terreno desarbolado (MFE25 `Desarbolado`) | 5 736,9 |
| de 400 a 1200 m: **terreno del estudio** | 5 670,9 |
| ha ardido al menos una vez desde 1985 | 4 495,1 |
| en parches de 5 ha o más | 2 705,9 |
| en trozos de menos de 5 ha | 1 789,2 |
| no ha ardido desde 1985 | 1 175,8 |

**La zona de estudio es el cuadrado de 10 km.** En él hay 209 parches quemados de 5 hectáreas o más: 64 ardieron una vez; 70, dos veces, y 75, tres o más (de ellos, 56, tres veces; 15, cuatro, y 4, cinco). La regla de los ocho parches se cumple con mucho margen.

**Qué significa esto para las preguntas.**

- Tenemos los tres grupos, y en cada uno hay decenas de parches. Es decir, se pueden comparar lugares con uno, dos y tres incendios, y los intervalos los calcularemos por parches.
- El terreno del estudio es casi todo matorral. Es justo la ladera de la que trata la pregunta: el matorral, el fuego y lo que viene después.
- Cuatro quintas partes de este terreno han ardido en cuarenta años. Aquí el fuego repetido no es una excepción, sino la vida normal de la ladera.

**Qué no da la lección.** Dos quintas partes del terreno quemado están en trozos de menos de 5 hectáreas y no entrarán en las respuestas. Es el precio de una regla honesta: con astillas no se construye una comparación. El terreno no quemado, de momento, es un solo bloque, de 1175,8 ha; lo dividiremos por clases de orientación y pendiente cuando comparemos el terreno quemado con el no quemado.

## Tres preguntas

1. ¿Por qué contamos parches, y no celdas ni hectáreas?

   :::{dropdown} Respuesta
   Las celdas de un mismo parche ardieron en los mismos años y crecen en las mismas condiciones, así que no son independientes: son una sola observación partida en miles de pedazos. Si contáramos celdas, parecería que hay millones de observaciones, y los intervalos saldrían engañosamente estrechos. Un parche es mucho más independiente que una celda: parches distintos han vivido historias distintas. Pero tampoco los parches son del todo independientes: los parches de un mismo incendio grande ardieron el mismo día. Lo tendremos en cuenta en las conclusiones.
   :::

2. ¿Para qué sirve la casilla `Keep disjoint features separate` de `Dissolve`?

   :::{dropdown} Respuesta
   Sin ella, `Dissolve` uniría todos los trozos con la misma historia en un solo objeto, aunque estuvieran en extremos opuestos del cuadrado. Saldría un «parche» por cada historia, y habría tantos parches como historias distintas, y no tantos como trozos de terreno conectados. La regla de los ocho parches contaría otra cosa.
   :::

3. El cuadrado de 10 km ha pasado la regla con margen. ¿Por qué no tomamos un cuadrado mayor, si en él habría todavía más parches?

   :::{dropdown} Respuesta
   La regla está escrita antes de contar: el cuadrado más pequeño que la cumpla. Cuanto mayor es el cuadrado, más terreno con otras condiciones contiene —otras laderas, otras alturas, otros dueños—, y más difícil es separar el efecto del fuego de todo lo demás. Tomar más de lo necesario sería elegir la zona de estudio después de haber visto los datos, y eso es justo lo que el plan no permite.
   :::

## Por qué podemos fiarnos

- **La regla está escrita de antemano.** La regla del cuadrado, la definición de terreno desarbolado y el umbral de 5 hectáreas están escritos en el plan de la investigación y registrados en OSF desde antes de calcular el historial de fuego por lugares. La manera de cumplir la regla (el centro, el cuadrado, las alturas en una malla de 10 m) está apuntada en el diario de decisiones desde antes de apuntar la zona de estudio.
- **Las superficies cuadran en cada paso.** Unir en parches no ha cambiado la superficie del terreno quemado (4495,1 ha antes y después); los parches y los trozos pequeños dan juntos las mismas 4495,1 ha; 209 + 4675 = 4884 (pasos 14 y 15).
- **Un punto conocido.** En la ladera bajo Bustantigo, el parche ha conservado la historia «2017,2026» (paso 17).
- **El margen de la regla.** En el grupo más pequeño hay 64 parches frente a los ocho necesarios. Aunque ESFire30 haya omitido algún incendio y algún parche haya caído en el grupo equivocado, en cada grupo seguirá habiendo decenas de parches.
- **Qué no se ha comprobado.** El mapa MFE25 está dibujado con imágenes de 2006–2007: donde desde entonces el matorral se ha cerrado en bosque o se ha convertido en pasto, el mapa no lo sabe. Eso lo comprobaremos con el láser: la altura de la vegetación mostrará dónde hay ahora matorral y dónde árboles.

## Dato curioso

El centroide de una figura no tiene por qué estar dentro de ella. En una herradura o en una media luna, cae en el vacío entre los dos extremos. En nuestra mancha de zona quemada, el centro está dentro —lo vimos en el mapa—, pero con parches de forma complicada no siempre pasa. Por eso, en QGIS, junto a `Centroids` está la herramienta `Point on surface`: pone un punto que está garantizado que cae sobre la propia figura [1].

## Trucos de programador

**Reutilizar expresiones en el panel `Statistics`.** La expresión `area($geometry) / 10000` la hemos escrito muchas veces. En la ventana de expresiones (botón `ε`), en la lista del centro, hay un grupo `Recent`: ahí están las últimas expresiones, y un doble clic inserta la que haga falta sin escribirla. Ahorra tiempo y protege de erratas cuando la misma expresión hace falta en una decena de sitios.

## Términos nuevos

| Término | Qué es |
|---|---|
| Zona de búsqueda | el terreno dentro del cual el plan permite buscar la zona de estudio: Allande y Tineo. |
| Zona de estudio | el terreno en el que respondemos a las preguntas: el cuadrado de 10 km, el terreno desarbolado de 400 a 1200 m. |
| Máscara (mask) | una capa que deja el terreno que hace falta y recorta todo lo demás. |
| Centroide (centroid) | el punto de equilibrio de una figura. |
| Parche quemado | un trozo conectado del terreno del estudio con una sola historia de fuego, de al menos 5 hectáreas. |
| Media al agrandar las celdas (Average resampling) | una manera de remuestrear un ráster a celdas mayores en la que el valor de la celda nueva es la media de las celdas antiguas que contiene. |
| Conectividad (disjoint / connected) | si las partes se tocan por un borde; las partes no conectadas de una misma historia son parches distintos. |

## Errores posibles

- **La superposición se ha parado con el mensaje `has invalid geometry`.** La capa de entrada no se ha arreglado. Pásala por `Fix geometries` (método `Structure`) y repite la superposición con la capa arreglada.
- **En `patches_all_10km` hay muchos menos objetos que 4884.** No estaba marcada la casilla `Keep disjoint features separate`: no se desplegó el apartado `Advanced Parameters` de la ventana `Dissolve`. Repite el paso 14.
- **En `mfe_desarbolado` hay cero objetos.** El valor de `Value` no está escrito como en el mapa: tiene que ser `Desarbolado`, con mayúscula inicial, sin comillas ni espacios.
- **El cuadrado ha salido diminuto o enorme.** En la ventana `Rectangles, ovals, diamonds`, a la derecha de `Width` y `Height`, no pone `meters`. Elige `meters` y repite el paso 2.
- **La capa `dem10` está vacía o negra.** No se ha elegido `Target CRS`, o en `Output file resolution` no se ha escrito `10`. Repite el paso 8.
- **En la calculadora de rásteres hay un error en la expresión.** El nombre de la capa entre comillas tiene que coincidir con el del panel `Layers` y terminar en `@1`, el número de la banda: `"dem10@1"`.
- **Salen 210 parches y no 209 (71 y no 70 en el grupo de «dos incendios»).** Pasa si el historial de fuego se ha hecho a partir de una capa de incendios con otro orden de los objetos: las astillas de los bordes se cortan un poco distinto. La superficie del terreno del estudio es la misma, la del terreno quemado cambia menos de una hectárea, y la regla de los ocho parches se cumple con el mismo margen.

## Ejercicio

¿Cuántos parches de 5 hectáreas o más contienen el incendio de 2026, y cuál es el mayor? Una pista: la expresión `"fire_years" LIKE '%2026%'` selecciona los parches en cuya historia está el año 2026; el signo `%` significa «cualesquiera caracteres en este sitio».

:::{dropdown} Respuesta
33 parches. El mayor tiene 101,8 ha y la historia «2017,2026»: una ladera que ardió en 2017 y otra vez nueve años después. Los siguientes tienen 29,7 ha («2012,2026») y 23,1 ha («2026»: terreno que ardía por primera vez desde 1985). El incendio de 2026 se ha repartido entre 33 parches con historias anteriores distintas: por eso un mismo incendio nos dará una comparación entre laderas que ardieron una, dos y muchas veces.
:::

## Lo que ya sabemos hacer

- Construir el punto central y un cuadrado del tamaño que haga falta a su alrededor.
- Hacer una máscara del terreno a partir de varias condiciones: límites, mapa de vegetación, alturas.
- Agrandar las celdas de un ráster con la media y convertir una condición de alturas en perímetros.
- Unir los trozos con el mismo valor de un campo en parches conectados.
- Cumplir una regla de elección de la zona de estudio escrita de antemano y comprobarla por grupos.

## Qué hemos guardado

En la carpeta `bustantigo/work/`:

- `burn_centre.gpkg`: el centro de la zona quemada de 2026: 688 469, 4 801 951.
- `square_10km.gpkg`: el cuadrado de 10 × 10 km alrededor del centro.
- `search_area.gpkg`: Allande y Tineo.
- `search_square_10km.gpkg`: el cuadrado dentro de Allande y Tineo: 7680,7 ha.
- `mfe_desarbolado.gpkg`: el terreno desarbolado del MFE25 en toda Asturias: 7734 objetos.
- `mfe_desarbolado_valid.gpkg`: lo mismo con las geometrías arregladas.
- `mfe_square_10km.gpkg`: el terreno desarbolado en el cuadrado: 5736,9 ha.
- `dem10.tif`: el modelo del relieve MDT02 en una malla de 10 m.
- `band_400_1200.tif`: el ráster «1, de 400 a 1200 m».
- `band_polygons.gpkg`: ese ráster en perímetros: 59 polígonos.
- `band_in.gpkg`: el terreno de 400 a 1200 m: 24 polígonos.
- `land_10km.gpkg`: **el terreno del estudio**: 5670,9 ha.
- `burnt_land_10km.gpkg`: el historial de fuego en el terreno del estudio: 2024 trozos, 4495,1 ha.
- `patches_all_10km.gpkg`: todos los parches conectados: 4884.
- `patches_10km.gpkg`: **los parches quemados de 5 hectáreas o más**: 209, 2705,9 ha.
- `small_pieces_10km.gpkg`: los trozos de menos de 5 hectáreas: 4675, 1789,2 ha.

El proyecto `bustantigo.qgz` está guardado con los parches coloreados según el número de incendios y el marco del cuadrado.

## Fuentes

1. Lectura de apoyo: documentación de QGIS 4.4, herramientas `Centroids`, `Rectangles, ovals, diamonds`, `Intersection`, `Dissolve`, `Warp (reproject)` y `Raster calculator`: <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/> (consultado el 26 de diciembre de 2026).
2. MITECO. Mapa Forestal de España 1:25 000, Principado de Asturias. Dibujado sobre la ortofoto PNOA de 2006–2007 y publicado en 2012. <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> (descargado el 5 de diciembre de 2026). Licencia CC BY 4.0. © Ministerio para la Transición Ecológica y el Reto Demográfico.
3. CNIG. Modelo Digital del Terreno MDT02, segunda cobertura. <https://centrodedescargas.cnig.es> (descargado el 8 de diciembre de 2026). Licencia CC BY 4.0.
4. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. 2026. ESFire30: unravelling four decades of wildfire burned area data in peninsular Spain. *International Journal of Wildland Fire* 35(9): WF26035. https://doi.org/10.1071/WF26035 ; datos: ESFire30, version 3 (26 May 2026), Zenodo, CC BY 4.0, https://doi.org/10.5281/zenodo.20257001

El mapa de la zona quemada de 2026 está hecho con imágenes Sentinel-2: Contains modified Copernicus Sentinel data (2026).
