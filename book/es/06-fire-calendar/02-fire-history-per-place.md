---
title: "6.2 Cuántas veces y cuándo ardió cada lugar"
---

> **Ruta de la investigación.** Etapa 6 de 8: calendario del fuego. El historial de incendios ya hecho de ESFire30 está comprobado en Allande y Tineo: casi todo lo que contiene ardió de verdad, y lo que omite son sobre todo incendios pequeños. Hoy le añadimos nuestro incendio de 2026 y convertimos la lista de incendios en el historial de cada lugar: cuántas veces ardió y en qué años. El paso siguiente son los parches y el límite de la zona de estudio en la que responderemos a las preguntas.

## Dónde estamos

Tenemos dos capas de fuego. La primera, `esfire30_search`: los 2669 incendios de 1985–2025 de ESFire30 que tocan Allande y Tineo. Cada incendio tiene el campo `year`. La segunda, nuestro mapa de la zona quemada de 2026, `burn_rbr`: un ráster en el que el píxel 1 es zona quemada y el 0, no quemada.

Las dos capas responden a la pregunta «dónde ardió tal año». Nuestra pregunta es otra: qué ha hecho el fuego con un lugar que ha ardido muchas veces. Para eso hay que dar la vuelta a los datos: no «incendio → dónde», sino «lugar → cuándo y cuántas veces».

Un ejemplo sencillo. La ladera bajo Bustantigo ardió en 2017 y en 2026. En la capa de ESFire30 es un solo registro: el incendio de 2017. En el mapa de 2026, unos píxeles quemados. Todavía no está escrito en ningún sitio que es el mismo lugar y que ardió dos veces. Hoy lo escribiremos.

La pregunta de hoy: **¿cuántas veces y en qué años ha ardido cada lugar desde 1985?**

## Para qué sirve a la investigación

Cada una de las tres preguntas de la investigación compara lugares con distinta historia de fuego:

- **Si vuelve el matorral**: hay que saber cuántos años han pasado desde el último incendio.
- **Si se queda el pasto**: lo mismo, qué crece a los seis años o más del incendio.
- **Si se abre el suelo desnudo**: hay que comparar lugares que ardieron una, dos, y tres o más veces.

Es decir, de cada lugar tienen que estar apuntadas tres cosas: los años de los incendios, su número y el año del último. Sin eso no se pueden formar los grupos de «0, 1, 2, y 3 o más incendios», ni contar los años desde el fuego.

## Qué tendremos al final

- El fichero `work/fire_2026.gpkg`: el incendio de 2026 en la misma forma que los incendios de ESFire30, un perímetro con el campo `year` = 2026.
- El fichero `work/fires_1985_2026.gpkg`: todos los incendios de 1985–2026 en una sola capa.
- El fichero `work/fire_history.gpkg`, **el resultado principal**: el terreno cortado en trozos, cada uno con su conjunto de años de incendios. Campos: `fire_years` (los años separados por comas), `n_fires` (cuántas veces ardió) y `last_year` (el año del último incendio).
- Los ficheros intermedios de los pasos, también en `work/`; la lista, al final de la lección.
- La respuesta a cuánto terreno bajo el incendio de 2026 había ardido antes, y cuántas veces.

Lo que aprendemos a hacer: superponer muchos perímetros que se solapan y reunir, para cada lugar, lo que tiene encima.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el proyecto tienen que estar las capas `esfire30_search` y `burn_rbr`.
- Unos 200 MB de espacio en el disco.
- Tiempo: dos horas. Dos pasos tardan en calcularse: la superposición, alrededor de un minuto; la reunión por trozos, dos o tres minutos.

## Investigación

### Un incendio y un lugar son cosas distintas

Miremos la capa de ESFire30 en el mapa. Los perímetros están unos encima de otros, como hojas de papel de calco: el incendio de 1995; encima, el de 2005; encima, el de 2017. Donde hay tres hojas una encima de otra, el lugar ardió tres veces. Donde hay una, una vez.

Tenemos que cortar esa pila de manera que cada trocito de terreno sepa cuántas hojas tiene encima y cuáles son. Ese es el historial del lugar.

### Cómo cortar la pila: las opciones

1. **Un raster.** Dividir el terreno en celdas y contar, para cada celda, cuántos perímetros la cubren. Es sencillo, pero una celda no es un lugar: el límite del incendio pasará por el medio de la celda, y para decidir si la celda ardió habrá que usar una regla de «más de la mitad». Y, sobre todo, un ráster no dice por sí solo qué años hay en la celda, y los años los necesitamos: de ellos se calcula el tiempo desde el incendio.
2. **Elegir los perímetros uno a uno.** Para cada lugar, seleccionar todos los perímetros que lo cubren. Para un punto funciona: así lo hicimos en lecciones anteriores. Para todo el terreno de Allande y Tineo, no: hay miles de lugares.
3. **La superposición de perímetros (Union).** La herramienta `Union` corta todos los perímetros por las líneas de todos los demás. Al final salen trocitos, y dentro de cada uno el conjunto de perímetros es el mismo. Es exactamente lo que necesitamos, y sin perder precisión: los límites siguen siendo los límites de los incendios, no los de unas celdas.

Elegimos la superposición. El ráster también nos hará falta, pero más adelante: cuando midamos la altura de la vegetación en la malla del vuelo láser, pasaremos a esa misma malla el historial de fuego ya terminado.

### Cómo funciona la superposición de una sola capa

Normalmente, `Union` superpone dos capas. Si se le da una sola, la superpone consigo misma. Veamos qué hace con un ejemplo sencillo. Hay dos cuadrados: el incendio de 1995 y el de 2017, que se solapan por una esquina. `Union` dará:

- un trozo donde solo ardió en 1995, con el registro «1995»;
- un trozo donde solo ardió en 2017, con el registro «2017»;
- y, en el sitio del solape, **dos trozos iguales**: uno con el registro «1995» y otro con el registro «2017».

Esto último es importante. La herramienta no escribe «1995 y 2017» en una sola fila. En el sitio del solape pone tantas copias del trozo como perímetros lo cubrían, y a cada copia le da los datos de su perímetro. Es decir, después de la superposición nos hace falta otro paso: reunir los trozos iguales en uno solo y apuntar juntos todos sus años. Eso lo hace la herramienta `Aggregate`.

### Cómo saber que unos trozos son iguales

Las copias de un mismo trozo coinciden exactamente: tienen las mismas esquinas, con las mismas coordenadas. QGIS sabe escribir la forma de un objeto como texto, como la lista de las coordenadas de sus esquinas. Ese texto se llama WKT (Well-Known Text), y la expresión que lo da es `geom_to_wkt($geometry)`. Los trozos iguales tienen el mismo texto, y los distintos, un texto distinto. Es decir, si reunimos los trozos por ese texto, cada grupo es un lugar con todos sus incendios.

### El incendio de 2026 tiene que convertirse en un perímetro como los demás

ESFire30 son perímetros. Nuestro mapa de 2026 es un raster. Para superponerlos, convertimos el ráster en perímetros, y después hacemos lo que está escrito en el plan de la investigación: el incendio de 2026 entra en el historial con manchas de zona quemada de al menos 5 hectáreas. Cinco hectáreas es el incendio más pequeño que dibuja ESFire30. Si en 2026 dejáramos manchas más pequeñas, ese año «vería mejor» que los demás, y los lugares que ardieron en 2026 recibirían incendios de más en comparación con los que ardieron en 1990.

Una mancha son píxeles quemados que se tocan entre sí. Se pueden tocar por un lado o por una esquina. Según el plan, contamos también las esquinas: es la conectividad de 8 vecinos (8-connectedness), porque un píxel tiene ocho vecinos, cuatro por los lados y cuatro por las esquinas.

Un píxel de nuestro mapa mide 20 × 20 m, es decir, 400 m². Cinco hectáreas son 50 000 m². 50 000 / 400 = 125 píxeles. Una mancha de 2026 se queda en el historial si tiene al menos 125 píxeles quemados.

### Qué nos puede engañar

- **Una geometría no válida.** Las manchas con conectividad de 8 vecinos se tocan a sí mismas por una esquina, y para los programas esa figura «no es correcta» (invalid): su límite se cruza consigo mismo en un punto. Las herramientas de superposición se paran con una figura así. Lo notaremos por el mensaje de error y lo arreglaremos con la herramienta `Fix geometries`.
- **Las astillas de la superposición.** Los perímetros de años distintos están dibujados sobre mallas de píxeles un poco distintas, y al pasarlos al sistema de coordenadas de nuestro proyecto sus bordes se desplazan fracciones de metro. Al superponerlos, en esos sitios aparecen trocitos-astilla de menos de un metro cuadrado, y a veces incluso líneas sin superficie. Las líneas y las figuras vacías las quitaremos enseguida: no son lugares. Los trozos pequeños los dejamos; qué se considera un parche lo decidiremos después, con la regla de las 5 hectáreas.
- **El mismo año dos veces.** Si dos perímetros del mismo año se solapan, el lugar no ardió dos veces. Por eso no contamos el número de perímetros, sino el número de años **distintos**.
- **El orden de los años.** Los años de un trozo se apuntan en el orden en que la herramienta encontró las copias. Un lugar puede quedar con «2026,2017», y otro vecino con la misma historia, con «2017,2026». Para el programa son dos textos distintos. Por eso, al final, ordenamos los años de menor a mayor.

## Todo el camino de la lección en un relato

Primero convertimos el mapa de la zona quemada de 2026 en perímetros. Cada mancha de zona quemada y cada mancha de terreno no quemado se convierte en un polígono aparte; como vecinos contamos los píxeles que se tocan tanto por un lado como por una esquina.

De esos polígonos nos quedamos solo con la zona quemada, y solo con las manchas de 125 píxeles o más, de 5 hectáreas para arriba. Así, 2026 entra en el historial con la misma regla con la que ESFire30 dibuja sus años. La mancha que queda se toca a sí misma por una esquina, y los programas consideran que su geometría no es válida; la arreglamos. Después le apuntamos el año: 2026. Ahora el incendio de 2026 tiene exactamente el mismo aspecto que un incendio de ESFire30: un perímetro con el campo `year`.

Lo juntamos con todos los incendios de ESFire30 en una sola capa. Sale una pila de 2670 perímetros de 1985–2026.

Cortamos la pila con la herramienta `Union`, consigo misma. En el sitio de cada solape aparecen tantos trozos iguales como incendios lo cubrieron, y cada trozo lleva el año de tu incendio. La superposición deja basura: líneas sin superficie, figuras vacías y un par de geometrías no válidas. Arreglamos las geometrías y tiramos todo lo que no tiene superficie.

Reunimos los trozos iguales en uno solo por el texto de su forma. Para cada trozo reunido apuntamos tres campos: todos los años distintos separados por comas, el número de años distintos y el año más reciente. Por último, ordenamos los años de menor a mayor, para que las historias iguales se escriban igual.

Comprobamos el resultado de dos maneras. La primera, con aritmética: si multiplicamos cada trozo por su número de incendios y sumamos, debe salir la suma de las superficies de todos los incendios de partida, porque cada incendio está cortado en trozos sin que sobre nada. La segunda, con un punto que conocemos de lecciones anteriores: en la ladera bajo Bustantigo, el historial debe mostrar el incendio de 2017, conocido por EFFIS, y el de 2026.

## Cómo se hace

### Paso 1. El mapa de la zona quemada de 2026, en perímetros

**Qué hacemos y para qué.** La herramienta `Polygonize (raster to vector)` rodea cada mancha de píxeles iguales y hace con ella un polígono. En un campo que llamaremos `DN` escribirá el valor de los píxeles de la mancha: 1, zona quemada; 0, no quemada. Marcamos la casilla de la conectividad de 8 vecinos porque así lo exige el plan: los píxeles que se tocan por una esquina son una misma mancha.

**Datos**

- `burn_rbr`: el mapa de la zona quemada de 2026 con RBR y el umbral 0,04; 250 × 300 píxeles de 20 m; 17 701 píxeles quemados.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Project` | `Save` | el proyecto, guardado |
| 2 | menú `Processing` | `Toolbox` (en macOS, `Cmd+Alt+T`; en Windows y Linux, `Ctrl+Alt+T`) | el panel `Processing Toolbox` |
| 3 | cuadro de búsqueda del panel | escribir `polygonize`; en el grupo `GDAL` → `Raster conversion`, doble clic en `Polygonize (raster to vector)` | la ventana `Polygonize (Raster to Vector)` |
| 4 | `Input layer` | elegir `burn_rbr` | |
| 5 | `Band number` | dejar `Band 1` | |
| 6 | `Name of the field to create` | dejar `DN` | |
| 7 | `Use 8-connectedness` | marcar la casilla | |
| 8 | `Vectorized`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `rbr_polygons`, tipo `GPKG files (*.gpkg)` → `Save` | en el campo, la ruta a `rbr_polygons.gpkg` |
| 9 | ventana | `Run`; esperar el mensaje de que ha terminado, abajo en la ventana, y después `Close` | la capa `rbr_polygons` |
| 10 | panel `Layers` | botón derecho en `rbr_polygons` → `Show Feature Count` | `[71]` |

**Comprobación.** Botón derecho en `rbr_polygons` → `Open Attribute Table`. En la columna `DN`, los valores 0 y 1. Menú `Edit` → `Select` → `Select Features by Expression…`, expresión `"DN" = 1` → `Select Features`, `Close`. En el título de la tabla, `Selected: 37`. Quitar la selección: menú `Edit` → `Select` → `Deselect Features from All Layers`.

**Qué vimos y qué significa.** El mapa se ha dividido en 71 manchas: 37 manchas de zona quemada y 34 de terreno no quemado. Las manchas no quemadas son el terreno alrededor del incendio y los islotes de dentro. Hay 37 manchas de zona quemada aunque el incendio es uno: junto a la mancha grande hay píxeles sueltos y grupos pequeños, bordes donde el umbral ha caído sobre el ruido o retazos que el fuego tocó por separado.

### Paso 2. Nos quedamos con las manchas de zona quemada de 5 hectáreas o más

**Qué hacemos y para qué.** De los 71 polígonos elegimos los que son a la vez zona quemada y tienen al menos 125 píxeles.

¿Cómo se cuentan los píxeles de un polígono? Su superficie en metros cuadrados se divide entre la superficie de un píxel, 400 m². La superficie la tomamos con la expresión `area($geometry)`: es la superficie sobre el plano, en los metros de nuestro proyecto, en los que están dibujados los propios píxeles. Hay una expresión parecida, `$area`, pero esa calcula la superficie sobre el elipsoide terrestre, y para un cuadrado de 20 × 20 m no saldrá exactamente 400 m², sino un poco más o un poco menos. Para contar píxeles hace falta la superficie plana. El resultado de la división lo redondeamos con la función `round`: un decimal como 124,99999 es ruido de cálculo, no un cuarto de píxel.

Un ejemplo a mano. Una mancha tiene 17 581 píxeles. Su superficie es 17 581 × 400 = 7 032 400 m². Dividimos al revés: 7 032 400 / 400 = 17 581 ≥ 125: la mancha se queda. Un píxel suelto: 400 / 400 = 1 < 125: se va.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `extract by expression`; en el grupo `Vector selection`, doble clic en `Extract by expression` | la ventana `Extract by Expression` |
| 2 | `Input layer` | elegir `rbr_polygons` | |
| 3 | `Expression` | escribir `"DN" = 1 AND round(area($geometry) / 400) >= 125` | |
| 4 | `Matching features`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `fire_2026_patches`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching` | dejar `[Skip output]` | |
| 6 | ventana | `Run` y después `Close` | la capa `fire_2026_patches` |
| 7 | panel `Layers` | botón derecho en `fire_2026_patches` → `Show Feature Count` | `[1]` |

**Comprobación.** Panel `Statistics` (menú `View` → `Panels` → `Statistics`): en la lista de arriba, la capa `fire_2026_patches`; en la segunda lista, el botón `ε` a la derecha, y en la ventana de expresiones, escribir `area($geometry)` → `OK`. En la línea `Sum`, `7032400` m²: 17 581 píxeles × 400 m² = 703,24 ha.

**Qué vimos y qué significa.** Ha quedado una sola mancha: el propio incendio. Las otras 36 manchas de zona quemada suman en total 120 píxeles: 17 701 − 17 581 = 120, es decir, 4,8 ha. No entrarán en el historial: ESFire30 no dibuja incendios tan pequeños en ningún año, y a 2026 le aplicamos la misma regla.

### Paso 3. Arreglamos la geometría de la mancha

**Qué hacemos y para qué.** En la mancha hay un sitio donde dos de sus partes se tocan solo por la esquina de un píxel. La conectividad de 8 vecinos dijo que es una sola mancha. Pero el límite del polígono, en ese punto, pasa por sí mismo, como un ocho. Para las reglas de la geometría, esa figura no es válida (invalid). Si se le da a una herramienta de superposición, se parará con un mensaje que dice que el objeto `has invalid geometry`.

La herramienta `Fix geometries` reescribe la figura no válida según las reglas, sin cambiar su superficie. El método de arreglo `Structure` conserva la figura como superficie: del «ocho» hará varias partes de un mismo objeto que se tocan en un punto. El otro método, `Linework`, reconstruye la figura a partir de las líneas de su límite; hace falta cuando lo que está mal son las propias líneas, y nuestras líneas están bien.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `fix geometries`; en el grupo `Vector geometry`, doble clic en `Fix geometries` | la ventana `Fix Geometries` |
| 2 | `Input layer` | elegir `fire_2026_patches` | |
| 3 | `Repair method` | elegir `Structure` | |
| 4 | `Fixed geometries`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `fire_2026_valid`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 5 | ventana | `Run` y después `Close` | la capa `fire_2026_valid` |

**Comprobación.** Panel `Statistics`, capa `fire_2026_valid`, botón `ε`, expresión `area($geometry)` → `OK`: `Sum` sigue siendo `7032400`. Después, `Identify Features`, clic dentro de la mancha de `fire_2026_valid`, desplegar `(Derived)`: en la línea `Parts`, `4`.

**Qué vimos y qué significa.** La superficie es la misma hasta el metro cuadrado: es decir, el arreglo no ha recortado ni añadido nada. La mancha se ha convertido en un objeto de cuatro partes: las partes que solo se tocaban por una esquina ahora están apuntadas por separado, pero siguen siendo un solo incendio.

### Paso 4. Le apuntamos el año a la mancha

**Qué hacemos y para qué.** Los incendios de ESFire30 tienen el campo `year`. Para que el incendio de 2026 entre con ellos en la misma pila sin perder el año, le damos un campo igual, con el mismo nombre. Usamos `Field calculator` del `Processing Toolbox`: guarda el resultado directamente en un fichero nuevo.

En esta ventana, los tipos de campo tienen otros nombres que en la calculadora de campos de la tabla de atributos. Aquí, el número entero se llama `Integer (32 bit)`. Es lo mismo que `Whole Number (integer)` en la tabla de atributos: un número entero sin parte decimal. No elijas `Integer List`: es una lista de números en una sola celda, y el año no se guardará ahí.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `field calculator`; en el grupo `Vector table`, doble clic en `Field calculator` | la ventana `Field Calculator` |
| 2 | `Input layer` | elegir `fire_2026_valid` | |
| 3 | `Field name` | escribir `year` | |
| 4 | `Result field type` | elegir `Integer (32 bit)` | |
| 5 | `Result field length` | dejar `0` | |
| 6 | `Formula` | escribir `2026` | |
| 7 | `Calculated`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `fire_2026`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 8 | ventana | `Run` y después `Close` | la capa `fire_2026` |

**Comprobación.** Botón derecho en `fire_2026` → `Open Attribute Table`: una fila, con los campos `fid`, `DN` y `year`; en `year`, `2026`.

**Qué vimos y qué significa.** El incendio de 2026 está apuntado ahora igual que cada incendio de ESFire30: un perímetro y un año. El campo `DN`, con su uno, ya no nos hace falta, pero tampoco molesta.

### Paso 5. Todos los incendios de 1985–2026 en una sola capa

**Qué hacemos y para qué.** Juntamos los 2669 incendios de ESFire30 y el incendio de 2026 en una sola capa. La herramienta `Merge vector layers` ya la conocemos. Una diferencia: desmarcamos la casilla `Add source layer information`. La capa `esfire30_search` ya tiene los campos `layer` y `path`: los escribió esta misma herramienta cuando juntamos los años de ESFire30, y contienen el nombre del fichero de partida de cada año. Si dejamos la casilla marcada, la herramienta los sobrescribirá con el nombre `esfire30_search` para todos los incendios a la vez, y ese nombre útil se perderá.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `merge`; en el grupo `Vector general`, doble clic en `Merge vector layers` | la ventana `Merge Vector Layers` |
| 2 | `Input layers`, botón `…` | en la lista, marcar `esfire30_search` y `fire_2026`, y nada más | |
| 3 | la misma ventana | `OK` | en el campo, `2 input(s) selected` |
| 4 | `Destination CRS`, icono para elegir el sistema, a la derecha | buscar `EPSG:32629 - WGS 84 / UTM zone 29N` → `OK` | en el campo, `EPSG:32629` |
| 5 | `Add source layer information (layer name and path)` | desmarcar la casilla | |
| 6 | `Merged`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `fires_1985_2026`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 7 | ventana | `Run` y después `Close` | la capa `fires_1985_2026` |
| 8 | panel `Layers` | botón derecho en `fires_1985_2026` → `Show Feature Count` | `[2670]` |

**Qué vimos y qué significa.** 2669 + 1 = 2670: están todos los incendios. En la tabla de la capa, los incendios de ESFire30 tienen el campo `DN` vacío (`NULL`), y el incendio de 2026, vacíos los campos `layer` y `path`. A nosotros nos importa un solo campo, `year`, y está relleno en todos.

### Paso 6. Cortamos la pila: la superposición de la capa consigo misma

**Qué hacemos y para qué.** La herramienta `Union` corta cada incendio con las líneas de todos los demás. La segunda capa (`Overlay layer`) no la indicamos: así la herramienta superpone la capa consigo misma. En el sitio de cada solape aparecerán tantos trozos iguales como incendios lo cubrieron, y cada trozo llevará el año de tu incendio.

**Datos**

- `fires_1985_2026`: los 2670 incendios de 1985–2026.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `union`; en el grupo `Vector overlay`, doble clic en `Union` | la ventana `Union` |
| 2 | `Input layer` | elegir `fires_1985_2026` | |
| 3 | `Overlay layer [optional]` | dejarlo vacío | |
| 4 | `Union`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `fires_union`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 5 | ventana | `Run`; esperar alrededor de un minuto, hasta que aparezca abajo en la ventana el mensaje de que ha terminado; después, `Close` | la capa `fires_union` |
| 6 | panel `Layers` | botón derecho en `fires_union` → `Show Feature Count` | `[52092]` |

**Qué vimos y qué significa.** De 2670 incendios han salido 52 092 trozos. Son tantos porque, en primer lugar, cada solape está apuntado varias veces, una copia por cada incendio, y en segundo lugar, los bordes de los incendios de años distintos casi coinciden y, al cortarlos, dan muchísimos trocitos diminutos. Ahora pondremos orden.

### Paso 7. Arreglamos las geometrías después de la superposición

**Qué hacemos y para qué.** Al cortar bordes que casi coinciden, el programa a veces da figuras que no son polígonos normales: unas cuantas no son válidas, como nuestra mancha, y algunas se han encogido hasta ser una línea o se han quedado vacías. La herramienta siguiente, `Extract by expression`, se parará con una geometría no válida, así que primero arreglamos.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `fix geometries`; en el grupo `Vector geometry`, doble clic en `Fix geometries` | la ventana `Fix Geometries` |
| 2 | `Input layer` | elegir `fires_union` | |
| 3 | `Repair method` | elegir `Structure` | |
| 4 | `Fixed geometries`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `fires_union_valid`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 5 | ventana | `Run` y después `Close` | la capa `fires_union_valid` |
| 6 | panel `Layers` | botón derecho en `fires_union_valid` → `Show Feature Count` | `[52092]` |

**Qué vimos y qué significa.** Hay los mismos trozos: el arreglo no borra nada, solo corrige cómo están escritas las figuras. Las líneas y las figuras vacías siguen ahí: las quitaremos en el paso siguiente.

### Paso 8. Tiramos lo que no tiene superficie

**Qué hacemos y para qué.** Un lugar del terreno es un polígono con una superficie mayor que cero. Una línea o una figura vacía no es un lugar, sino un rastro del cálculo. Nos quedamos solo con los polígonos que tienen superficie.

La expresión `geometry_type($geometry)` devuelve el tipo de la figura con una palabra: `Polygon`, un polígono; `Line`, una línea; `Point`, un punto. La segunda condición, `area($geometry) > 0`, descarta los polígonos que se han encogido hasta cero.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `extract by expression`; en el grupo `Vector selection`, doble clic en `Extract by expression` | la ventana `Extract by Expression` |
| 2 | `Input layer` | elegir `fires_union_valid` | |
| 3 | `Expression` | escribir `geometry_type($geometry) = 'Polygon' AND area($geometry) > 0` | |
| 4 | `Matching features`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `fires_union_clean`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 5 | `Non-matching` | dejar `[Skip output]` | |
| 6 | ventana | `Run` y después `Close` | la capa `fires_union_clean` |
| 7 | panel `Layers` | botón derecho en `fires_union_clean` → `Show Feature Count` | `[50780]` |

**Qué vimos y qué significa.** Se han ido 52 092 − 50 780 = 1312 figuras: 281 líneas, 165 figuras vacías y 866 polígonos de superficie cero. Su superficie total es cero: es decir, no hemos perdido ni un metro cuadrado de terreno.

### Paso 9. Reunimos las copias en un solo trozo

**Qué hacemos y para qué.** Ahora, lo principal. La herramienta `Aggregate` reúne los objetos en grupos y calcula para cada grupo lo que le pidamos. Agruparemos por el texto de la forma, `geom_to_wkt($geometry)`: las copias de un mismo lugar caerán en el mismo grupo. Para cada grupo pediremos tres cosas:

- **`years`**: todos los años distintos separados por comas. La función `concatenate_unique` une los valores en una sola cadena y toma cada uno una sola vez. Solo sabe unir texto, así que antes convertimos el año en texto: `to_string("year")`.
- **`n_fires`**: cuántas veces ardió. La función `count_distinct` cuenta los valores **distintos**. No `count`: si dos perímetros del mismo año se solapan, el lugar no ardió dos veces.
- **`last_year`**: el año del último incendio. La función `maximum` toma el valor más alto.

Un ejemplo a mano. Un lugar de la ladera bajo Bustantigo está, después de la superposición, en dos copias: una con `year` = 2017 y otra con `year` = 2026. El grupo es uno. `years` = «2026,2017» o «2017,2026», según cómo encuentre la herramienta las copias. `n_fires` = 2. `last_year` = 2026.

En la ventana `Aggregate`, la tabla `Aggregates` ya viene rellena: una fila por cada campo de la capa de entrada. Esas filas no las necesitamos: las borramos y creamos tres nuestras. Cada fila de la tabla es un campo futuro: en la columna `Source Expression`, qué tomamos; en `Aggregate Function`, qué hacemos con ello; en `Output field name`, cómo llamamos al resultado; en `Type`, de qué tipo será el campo.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `aggregate`; en el grupo `Vector geometry`, doble clic en `Aggregate` | la ventana `Aggregate` |
| 2 | `Input layer` | elegir `fires_union_clean` | la tabla `Aggregates` se ha rellenado con filas para los campos de la capa |
| 3 | `Group by expression` | borrar `NULL` y escribir `geom_to_wkt($geometry)` | |
| 4 | tabla `Aggregates`, primera fila | hacer clic en ella | la fila, seleccionada |
| 5 | tabla `Aggregates`, última fila | hacer clic en ella con `Shift` pulsado | seleccionadas todas las filas |
| 6 | botones a la derecha de la tabla | `Delete selected field` (el icono con un menos) | la tabla, vacía |
| 7 | botones a la derecha de la tabla | `Add new field` (el icono con un más) | una fila nueva, vacía |
| 8 | fila nueva, columna `Source Expression` | doble clic, escribir `to_string("year")`, Enter | |
| 9 | la misma fila, `Aggregate Function` | elegir `concatenate_unique` | |
| 10 | la misma fila, `Delimiter` | escribir una coma `,` sin espacio | |
| 11 | la misma fila, `Output field name` | escribir `years` | |
| 12 | la misma fila, `Type` | elegir `Text (string)` | |
| 13 | botones a la derecha de la tabla | `Add new field` | una segunda fila vacía |
| 14 | segunda fila, `Source Expression` | doble clic, escribir `"year"`, Enter | |
| 15 | segunda fila, `Aggregate Function` | elegir `count_distinct` | |
| 16 | segunda fila, `Output field name` | escribir `n_fires` | |
| 17 | segunda fila, `Type` | elegir `Whole Number (integer)` | |
| 18 | botones a la derecha de la tabla | `Add new field` | una tercera fila vacía |
| 19 | tercera fila, `Source Expression` | doble clic, escribir `"year"`, Enter | |
| 20 | tercera fila, `Aggregate Function` | elegir `maximum` | |
| 21 | tercera fila, `Output field name` | escribir `last_year` | |
| 22 | tercera fila, `Type` | elegir `Whole Number (integer)` | |
| 23 | `Aggregated`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `fire_history_raw`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 24 | ventana | `Run`; esperar dos o tres minutos, hasta que aparezca abajo en la ventana el mensaje de que ha terminado; después, `Close` | la capa `fire_history_raw` |
| 25 | panel `Layers` | botón derecho en `fire_history_raw` → `Show Feature Count` | `[17077]` |

**Qué vimos y qué significa.** De 50 780 trozos han salido 17 077 lugares. Cada lugar es una fila con tres campos. En la tabla se ve que, en el campo `years`, los años están en distinto orden: aquí «2026,2017», allí «1995,2017,2005». No es un error de la herramienta, sino lo que ya hemos dicho: el orden depende de en qué orden encontró la herramienta las copias. Lo arreglamos en el último paso.

![Figura 1. Tabla de la capa fire_history_raw: en el campo years, los años están en el orden en que la herramienta encontró las copias, por ejemplo «2017,1985» y «2023,2018,2…».](../../images/ch06-02-years-unsorted.jpg)

*Figura 1. Los años de un trozo están en el orden en que los encontró la herramienta. Captura de pantalla de la autora, QGIS.*

### Paso 10. Ordenamos los años

**Qué hacemos y para qué.** Dos historias iguales tienen que escribirse igual: si no, después el programa no entenderá que dos trozos vecinos tienen la misma historia, y no los unirá en un parche. Ordenamos los años de menor a mayor y los escribimos en un campo nuevo, `fire_years`.

La expresión se compone de tres funciones, de dentro hacia fuera:

1. `string_to_array("years", ',')`: corta la cadena por las comas y hace con ella una lista: «2026,2017» → [«2026», «2017»].
2. `array_sort(…)`: ordena la lista de menor a mayor: [«2017», «2026»]. Aquí los años son texto, no números, pero todos tienen cuatro cifras, así que el orden alfabético coincide con el numérico.
3. `array_to_string(…, ',')`: vuelve a unir la lista en una cadena separada por comas: «2017,2026».

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `field calculator`; en el grupo `Vector table`, doble clic en `Field calculator` | la ventana `Field Calculator` |
| 2 | `Input layer` | elegir `fire_history_raw` | |
| 3 | `Field name` | escribir `fire_years` | |
| 4 | `Result field type` | elegir `Text (string)` | |
| 5 | `Result field length` | dejar `0` | |
| 6 | `Formula` | escribir `array_to_string(array_sort(string_to_array("years", ',')), ',')` | |
| 7 | `Calculated`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `fire_history`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 8 | ventana | `Run` y después `Close` | la capa `fire_history`, `[17077]` |

**Comprobación 1: el número de años coincide con `n_fires`.** Seleccionamos la capa `fire_history`, menú `Edit` → `Select` → `Select Features by Expression…`, expresión `array_length(string_to_array("fire_years", ',')) <> "n_fires"` → `Select Features`, `Close`. En la tabla de atributos, en el título, `Selected: 0`. Es decir, cada lugar tiene en la lista exactamente tantos años como dice `n_fires`.

**Qué vimos y qué significa.** En cada uno de los 17 077 lugares, los años están de menor a mayor, y una misma historia se escribe con un mismo texto. Este es el historial de fuego de cada lugar.

### Paso 11. Lo comprobamos en un lugar conocido

**Qué hacemos y para qué.** Tomamos el punto de la ladera bajo Bustantigo en el que miramos el espectro antes y después del incendio de 2026. De este lugar sabemos dos cosas: en 2026 ardió, y EFFIS rodea aquí un incendio de abril de 2017. El historial tiene que mostrar los dos.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | abajo en la ventana de QGIS, campo `Coordinate` | borrar lo que haya, escribir `688474,4801954`, Enter | el mapa se ha centrado en el punto |
| 2 | al lado, campo `Scale` | escribir `1:5000`, Enter | |
| 3 | panel `Layers` | seleccionar la capa `fire_history` | |
| 4 | barra de herramientas | `Identify Features` | |
| 5 | mapa | hacer clic en el centro del mapa | la ventana `Identify Results` |
| 6 | ventana `Identify Results` | leer los campos | `fire_years` = `2017,2026`; `n_fires` = `2`; `last_year` = `2026`; en el campo `years`, `2026,2017` |

**Qué vimos y qué significa.** El historial coincide con lo que sabemos: 2017 y 2026. El trozo alrededor del punto son 132 ha de terreno con la misma historia. Y aquí se ve también para qué hacía falta el último paso: en el campo en bruto `years`, los años están en orden inverso, «2026,2017».

![Figura 2. Ventana Identify Results en el punto 688474, 4801954 de la ladera bajo Bustantigo: years, 2026,2017; fire_years, 2017,2026; n_fires, 2; last_year, 2026.](../../images/ch06-02-identify-point.jpg)

*Figura 2. El historial de un lugar de la ladera bajo Bustantigo: los incendios de 2017 y 2026. Captura de pantalla de la autora, QGIS.*

### Paso 12. ¿Cuadra la superficie?

**Qué hacemos y para qué.** Es una comprobación con aritmética. Cada incendio está cortado en trozos sin que sobre nada. Si un trozo ardió tres veces, su superficie formaba parte de tres incendios. Es decir, si multiplicamos la superficie de cada lugar por `n_fires` y sumamos, debe salir la suma de las superficies de los 2670 incendios. Las dos sumas las calculará el panel `Statistics`: sabe sumar no solo un campo, sino también una expresión.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `View` → `Panels` | `Statistics` | el panel `Statistics` |
| 2 | panel `Statistics`, lista de arriba | elegir `fires_1985_2026` | |
| 3 | segunda lista, botón `ε` a la derecha | en la ventana de expresiones, escribir `area($geometry) / 10000` → `OK` | |
| 4 | tabla del panel | línea `Sum` | `95126.6` (ha; las últimas cifras pueden variar en las centésimas) |
| 5 | lista de arriba | elegir `fire_history` | |
| 6 | segunda lista, botón `ε` | escribir `area($geometry) * "n_fires" / 10000` → `OK` | |
| 7 | tabla del panel | línea `Sum` | `95140.0` |
| 8 | segunda lista, botón `ε` | escribir `area($geometry) / 10000` → `OK` | |
| 9 | tabla del panel | línea `Sum` | `52679.4` |

**Qué vimos y qué significa.** Las dos sumas, 95 126,6 y 95 140,0 ha, se separan en 13,4 ha, es decir, un 0,014 %. La diferencia no viene de incendios perdidos ni sobrantes: un incendio entero son hectáreas, no centésimas de un uno por ciento. La dan las astillas de los bordes que casi coinciden: al cortar, algunos trocitos vecinos se montan un poquito unos sobre otros, unos centímetros, y en todo el terreno eso suma 13 hectáreas. Para el historial de fuego no es nada.

La última suma, 52 679,4 ha, es todo el terreno que ha ardido al menos una vez desde 1985, incluidas las partes de los incendios que salen de Allande y Tineo.

### Paso 13. Miramos el historial en el mapa

**Qué hacemos y para qué.** Coloreamos los lugares según su número de incendios, para ver el historial a ojo: dónde ardió a menudo y dónde pocas veces.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `fire_history` → `Properties…` → pestaña `Symbology` | |
| 2 | lista de arriba | elegir `Categorized` | |
| 3 | `Value` | elegir `n_fires` | |
| 4 | `Color ramp` | elegir `Reds` | |
| 5 | botón de abajo | `Classify` | filas 1, 2, 3… 10 |
| 6 | ventana | `OK` | los lugares, coloreados: cuanto más oscuro, más incendios |
| 7 | menú `Project` | `Save` | el proyecto, guardado |

**Qué vimos y qué significa.** Casi todo el terreno está salpicado de manchas: unos sitios ardieron una vez, otros muchas. Los lugares oscuros se agrupan en las mismas laderas, donde los incendios vuelven una y otra vez. Y en los lugares más oscuros se ve algo particular: son diminutos. Esa será nuestra próxima pregunta.

![Figura 3. La capa fire_history coloreada según el número de incendios, entre Pola de Allande y Tineo: cuanto más oscuro, más veces ha ardido el lugar desde 1985.](../../images/ch06-02-fire-history-map.jpg)

*Figura 3. Cuántas veces ha ardido cada lugar desde 1985. Captura de pantalla de la autora, QGIS. Datos: ESFire30 (Ochoa et al. 2026); contains modified Copernicus Sentinel data (2026); mapa de fondo © OpenStreetMap contributors.*

### Paso 14. Lo apuntamos en el diario

**Qué hacemos y para qué.** El diario es la memoria del proyecto: qué tomamos, qué hicimos y qué obtuvimos.

Abrimos `bustantigo/log.txt` y añadimos al final la fecha y nuestros números en lugar de `...`:

```
## Fire history of every place, 1985-2026 — <date>
- 2026 burn: burn_rbr polygonized (8-connectedness): work/rbr_polygons.gpkg, ... polygons; burnt patches of at least 125 pixels (5 ha): work/fire_2026.gpkg, ... patch, ... ha, year 2026
- all fires 1985-2026: work/fires_1985_2026.gpkg, ... polygons
- Union of the layer with itself: ... pieces; fixed, lines and empty shapes removed: ... pieces
- Aggregate by geom_to_wkt($geometry): work/fire_history.gpkg, ... places; fields fire_years (sorted), n_fires (distinct years), last_year
- checks: years in fire_years equal n_fires in all places; sum of fire areas ... ha, sum of place area x n_fires ... ha; point 688474, 4801954: fire_years ...
- land of the 2026 burn that had burnt before: ... of ... ha
- limit: fires missed by ESFire30 are not in the history; the number of fires is a lower bound
```

## Qué ha salido y qué significa

El fuego, de 1985 a 2026, ha cortado el terreno en 17 077 lugares con historias distintas. Cuánto terreno ha ardido cuántas veces (incluidas las partes de los incendios que salen de Allande y Tineo):

| Cuántas veces ardió | Lugares | Superficie, ha |
|---|---|---|
| 1 | 2 315 | 27 242,3 |
| 2 | 4 679 | 14 222,3 |
| 3 | 4 642 | 7 076,1 |
| 4 | 3 101 | 2 897,5 |
| 5 | 1 545 | 898,6 |
| 6 | 583 | 278,0 |
| 7 | 164 | 50,0 |
| 8 | 40 | 8,7 |
| 9–10 | 8 | 6,0 |
| total | 17 077 | 52 679,4 |

Se puede calcular así: panel `Statistics`, capa `fire_history`, expresión `area($geometry) / 10000` y la casilla `Selected features only`, después de seleccionar con la expresión `"n_fires" = 1`, luego `"n_fires" = 2`, y así sucesivamente.

**El terreno del incendio de 2026.** De las 703,3 ha de la zona quemada de 2026 (suma de los trozos; la mancha mide 703,24 ha, la diferencia está en el redondeo de los trozos):

| Historial antes de 2026 | Superficie, ha |
|---|---|
| no había ardido desde 1985 | 56,4 |
| había ardido 1 vez | 230,7 |
| había ardido 2 veces | 238,5 |
| había ardido 3 veces | 139,7 |
| había ardido 4 veces | 37,8 |
| había ardido 5 veces | 0,2 |

646,9 de las 703,3 ha, el 92 %, habían ardido antes al menos una vez. El incendio de 2026 no llegó a un terreno nuevo, sino a una ladera que se quema una y otra vez. Precisamente por eso aquí tiene sentido la pregunta sobre los incendios repetidos. Y recordemos: ESFire30 omite parte de los incendios, así que los incendios reales no fueron menos, y quizá fueran más.

**Qué no da la lección.** Por ahora es el historial de unos trozos, no una respuesta. En primer lugar, los trozos salen de Allande y Tineo e incluyen bosque, prados y tierras de cultivo, y la investigación mira solo el terreno desarbolado entre 400 y 1200 m. En segundo lugar, de los 17 077 lugares, 15 036 tienen menos de 5 hectáreas. La mayoría son esas astillas de los bordes, donde los incendios de años distintos casi coinciden. Cuántos parches de verdad tenemos y si bastan para las respuestas es lo que veremos a continuación.

## Tres preguntas

1. ¿Por qué calculamos `n_fires` con la función `count_distinct` y no con `count`?

   :::{dropdown} Respuesta
   `count` cuenta las copias del trozo, y hay tantas copias como perímetros cubrieron el lugar. Si dos perímetros del mismo año se solapan, `count` daría dos incendios, aunque ese año el lugar ardió una sola vez. `count_distinct` cuenta los años distintos: ese es el número de incendios.
   :::

2. ¿Por qué tomamos el incendio de 2026 solo con manchas de 5 hectáreas o más, si nuestro mapa también ve manchas más pequeñas?

   :::{dropdown} Respuesta
   ESFire30 no dibuja incendios de menos de 5 hectáreas en ningún año. Si 2026 entrara en el historial con las manchas pequeñas, «vería mejor» que todos los demás años, y los lugares que ardieron en 2026 recibirían incendios de más en comparación con los que ardieron en otros años. Una misma regla para todos los años hace que la cuenta sea honesta.
   :::

3. ¿Qué habría pasado si nos hubiéramos saltado el último paso, el de ordenar los años?

   :::{dropdown} Respuesta
   Una misma historia podría haberse escrito con textos distintos, por ejemplo «2017,2026» y «2026,2017». Después, cuando los trozos vecinos con la misma historia se unan en parches, esos trozos no se unirían, y los parches se partirían en pedazos. Saldrían más parches de los que hay en realidad, y la regla del plan —al menos ocho parches en cada grupo— nos engañaría.
   :::

## Por qué podemos fiarnos

- **Los datos.** Los incendios de 1985–2025, de ESFire30, versión 3, el conjunto de la Universidad de Alcalá que hemos comprobado en Allande y Tineo [2]. El incendio de 2026, nuestro mapa, que comprobamos con 225 puntos.
- **La aritmética de la superficie.** La superficie de los lugares multiplicada por su número de incendios ha coincidido con la suma de las superficies de todos los incendios hasta el 0,014 % (paso 12). Es decir, la superposición ha cortado los incendios sin perder ni añadir nada.
- **Un punto conocido.** En la ladera bajo Bustantigo, el historial ha mostrado los años 2017 y 2026: el mismo incendio de 2017 que rodea EFFIS y nuestro incendio de 2026 (paso 11).
- **La superficie de la mancha de 2026**, antes y después del arreglo, es de 7 032 400 m²: exactamente 17 581 píxeles de 400 m² (pasos 2 y 3).
- **El número de años de la lista** ha coincidido con `n_fires` en los 17 077 lugares (paso 10).
- **Qué no se ha comprobado.** Los incendios que ESFire30 omitió no están en el historial. El número de incendios de cada lugar es una cota inferior.

## Dato curioso

El corte de perímetros en QGIS no lo hace el propio programa, sino la biblioteca GEOS, una biblioteca abierta de geometría escrita en C++. La usan también la base de datos PostGIS y la biblioteca Shapely de Python. Por eso, la superposición que hemos hecho con un botón daría en PostGIS o en Python los mismos trozos [3].

## Trucos de programador

**El historial de herramientas.** El menú `Processing` → `History` guarda cada ejecución de una herramienta con todos sus parámetros. Un doble clic en una línea abre la ventana de la herramienta con los mismos ajustes. Si hay que repetir la lección —por ejemplo, cuando salga una nueva versión de ESFire30—, no hace falta volver a rellenar la tabla de `Aggregate`: la abrimos desde el historial y cambiamos solo la capa de entrada.

## Términos nuevos

| Término | Qué es |
|---|---|
| Superposición (union) | cortar unos perímetros por las líneas de los otros de manera que, dentro de cada trozo, el conjunto de perímetros sea el mismo. |
| WKT (Well-Known Text) | la forma de un objeto escrita como texto, como la lista de las coordenadas de sus esquinas. |
| Agregación (aggregate) | reunir objetos en grupos y calcular para cada grupo una suma, un número, el valor más alto o la unión en una cadena. |
| Conectividad de 8 vecinos (8-connectedness) | la regla según la cual los vecinos de un píxel son ocho: cuatro por los lados y cuatro por las esquinas. |
| Geometría no válida (invalid geometry) | una figura que no cumple las reglas de la geometría, por ejemplo, cuyo límite se cruza consigo mismo. Muchas herramientas se paran con ella. |
| Historial de fuego del lugar | los años de los incendios, su número y el año del último incendio de un trozo de terreno. |

## Errores posibles

- **La herramienta se ha parado con el mensaje `has invalid geometry`.** En la entrada hay una geometría no válida. Pasa la capa por `Fix geometries` (método `Structure`) y vuelve a ejecutar la herramienta con la capa arreglada.
- **En `fires_1985_2026` hay más o menos de 2670 objetos.** En la ventana `Merge vector layers` están marcadas otras capas. Abre de nuevo la ventana y revisa las casillas: solo `esfire30_search` y `fire_2026`.
- **En `Aggregate` han salido tantos objetos como había en la entrada (50 780).** Lo más probable es que en `Group by expression` se haya quedado `NULL` o que la expresión tenga un error. Tiene que ser `geom_to_wkt($geometry)`.
- **`n_fires` es mayor que el número de años de `fire_years` en algunos lugares.** En la segunda fila de la tabla `Aggregates` está elegida la función `count`, y hace falta `count_distinct`.
- **En el campo `year` del incendio de 2026 no hay nada.** En `Field calculator` está elegido el tipo `Integer List`, o la fórmula está vacía. Hace falta `Integer (32 bit)` y la fórmula `2026`.
- **En el paso 2 ha quedado más de una mancha.** Lo más probable es que no estuviera marcada la casilla `Use 8-connectedness` en el paso 1: entonces, las partes del incendio que se tocan por una esquina se han convertido en manchas aparte. Repite el paso 1 con la casilla marcada.
- **El número de trozos o de lugares es un poco distinto del de la lección (por ejemplo, 52 480 trozos después de la superposición y 17 144 lugares en lugar de 52 092 y 17 077).** No es un error. La superposición corta en astillas los bordes de los incendios que casi coinciden, y cómo las corta exactamente depende del orden de los objetos en la capa. Si la capa `esfire30_search` se ha hecho de nuevo o con otro orden, las astillas salen algo distintas. Las superficies por número de incendios cambian entonces en decenas de hectáreas sobre decenas de miles, y el historial del punto conocido bajo Bustantigo es el mismo: 2017 y 2026.

## Ejercicio

Encuentra el lugar que más veces ha ardido. La expresión para seleccionarlo: `"n_fires" = maximum("n_fires")`. ¿Cuántas veces ardió, en qué años y qué superficie tiene? ¿Qué dice esto de los lugares más «calientes» de nuestra tabla?

:::{dropdown} Respuesta
Se seleccionan dos lugares de 10 incendios. Uno tiene los años 1989, 1991, 1996, 2000, 2005, 2009, 2011, 2016, 2018 y 2021, y una superficie de 0,18 ha, menos de una quinta parte de hectárea (campo `Area (Cartesian)` de la ventana `Identify Results`: unos 1797 m²). El otro es una astilla de superficie casi nula. Ninguno de los dos es una ladera. Esos trozos son bordes donde se juntan muchos incendios, no laderas en las que se pueda medir la vegetación. Si se miran solo los lugares de 5 hectáreas o más, el máximo es de 6 incendios. Las filas más «calientes» de la tabla son, sobre todo, astillas de los bordes, y por eso, para seguir, hace falta un umbral de tamaño del parche.
:::

## Lo que ya sabemos hacer

- Convertir un ráster en perímetros con conectividad de 8 vecinos y seleccionar las manchas por su número de píxeles.
- Arreglar geometrías no válidas y quitar la basura de la superposición.
- Superponer una capa consigo misma y reunir las copias de los trozos por el texto de su forma.
- Apuntar para cada lugar los años de los incendios, su número y el año del último.
- Comprobar una superposición con la aritmética de las superficies.

## Qué hemos guardado

En la carpeta `bustantigo/work/`:

- `rbr_polygons.gpkg`: el mapa de la zona quemada de 2026 en perímetros: 71 manchas de zona quemada y de terreno no quemado.
- `fire_2026_patches.gpkg`: las manchas de zona quemada de 2026 de 5 hectáreas o más: una mancha, 703,24 ha.
- `fire_2026_valid.gpkg`: la misma mancha con la geometría arreglada.
- `fire_2026.gpkg`: el incendio de 2026 con el campo `year`.
- `fires_1985_2026.gpkg`: los 2670 incendios de 1985–2026.
- `fires_union.gpkg`: la superposición: 52 092 trozos.
- `fires_union_valid.gpkg`: la superposición con las geometrías arregladas.
- `fires_union_clean.gpkg`: la superposición sin líneas ni figuras vacías: 50 780 trozos.
- `fire_history_raw.gpkg`: los lugares reunidos, con los años aún sin ordenar: 17 077 lugares.
- `fire_history.gpkg`: **el historial de fuego de cada lugar**: 17 077 lugares con los campos `fire_years`, `n_fires` y `last_year`.

El proyecto `bustantigo.qgz` está guardado con la capa `fire_history` coloreada según el número de incendios.

## Fuentes

1. Lectura de apoyo: documentación de QGIS 4.4, herramientas `Union`, `Aggregate`, `Fix geometries` y `Polygonize (raster to vector)`: <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/> (consultado el 26 de diciembre de 2026).
2. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. 2026. ESFire30: unravelling four decades of wildfire burned area data in peninsular Spain. *International Journal of Wildland Fire* 35(9): WF26035. https://doi.org/10.1071/WF26035 ; datos: ESFire30, version 3 (26 May 2026), Zenodo, CC BY 4.0, https://doi.org/10.5281/zenodo.20257001
3. GEOS — Geometry Engine, Open Source: <https://libgeos.org/> (consultado el 26 de diciembre de 2026).

El mapa de la zona quemada de 2026 está hecho con imágenes Sentinel-2: Contains modified Copernicus Sentinel data (2026).
