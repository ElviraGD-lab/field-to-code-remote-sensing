---
title: "8.1 El calendario del fuego de la ladera"
site:
  hide_footer_links: true
---

> **Ruta de la investigación.** Etapa 8 de 8: respuestas. Tenemos el historial de incendios de cada lugar desde 1985, la altura de la vegetación en las tres fechas del vuelo láser y el índice de vegetación NDVI en seis fechas. Ahora empezamos a responder a las preguntas de la investigación. El primer paso es el calendario del fuego: en qué años y meses arde la ladera y cuántos años tarda el fuego en volver al mismo lugar.

## Dónde estamos

Cuando construimos el historial de incendios, cada lugar recibió la lista de los años en que ardió. Después delimitamos el terreno del estudio: 5670,9 ha de terreno desarbolado entre 400 y 1200 m de altitud, en el cuadrado de 10 × 10 km alrededor del área quemada de 2026. De ellas, 4495,1 ha han ardido al menos una vez desde 1985.

Hasta ahora hemos usado estos datos solo como base para los pasos siguientes. No les hemos hecho preguntas sencillas. ¿En qué años ardió la ladera y cuántas hectáreas cada año? ¿En qué meses? ¿Al cabo de cuántos años vuelve el fuego al mismo lugar?

Un ejemplo sencillo muestra que son preguntas distintas, con respuestas distintas. La ladera bajo Bustantigo ardió en 2017 y de nuevo en 2026: a ese lugar el fuego volvió al cabo de nueve años. Pero en los años entre esos dos incendios también ardió el terreno del estudio, solo que en otros lugares. La ladera en conjunto puede arder casi todos los años, y cada lugar concreto, una vez cada varios años. Son dos números distintos, y hoy obtendremos los dos.

Las respuestas a estas preguntas hacen falta antes que todas las demás. La pregunta principal de la investigación es qué hacen los incendios repetidos con la ladera. Antes de medir la vegetación hay que conocer el propio régimen de incendios: lo frecuente y lo regular que es.

La pregunta de hoy: **¿en qué años y meses arde la ladera y al cabo de cuántos años vuelve a arder?**

## Para qué sirve a la investigación

El calendario del fuego tiene tres usos.

El primero es comprobar la premisa de partida. Suponemos que la ladera se quema a propósito para obtener pasto. Si es así, los incendios deben concentrarse en una época del año determinada: aquella en que la vegetación del año anterior está seca y la hierba nueva todavía no ha crecido. Los incendios debidos a la sequía de verano y a las tormentas se repartirían a lo largo del año de otra manera.

El segundo es la hipótesis sobre el matorral. El fuego solo puede volver al mismo lugar cuando allí vuelve a haber algo que arda. Por tanto, el intervalo entre dos incendios en el mismo lugar acota por arriba el tiempo en que la vegetación combustible tiene ocasión de volver. Todavía no es una medición del matorral, pero es una estimación independiente, que compararemos con la medición del vuelo láser.

El tercero es elegir los lugares para los cálculos siguientes. Para ver cómo vuelve la vegetación después de un incendio hacen falta lugares en los que se conozca el número de años transcurridos desde el fuego, y que ese número sea distinto de unos a otros. El calendario mostrará qué años dan suficiente terreno para ello.

## Qué tendremos al final

- **Tabla «año — hectáreas»** del terreno del estudio, 1985–2026: la capa `work/fire_calendar_ha.gpkg`.
- **Tabla por número de incendios:** cuántas hectáreas ardieron una vez, dos veces, tres veces o más.
- **Tabla por año del último incendio:** cuánto tiempo hace que ardió cada lugar.
- **Tabla de intervalos:** cuántos años pasaron entre el último incendio y el anterior, por superficie.
- **Tabla de meses** según los perímetros de EFFIS de 2017–2024.
- Cuatro diagramas a partir de estas tablas.

Lo que aprendemos a hacer: convertir una capa de polígonos en una tabla resumen; calcular la superficie por categorías; extraer un número de un campo de texto; leer una distribución, y no un solo número medio.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`.
- En el proyecto deben estar estas capas:

| Capa | Qué contiene | Cuántos objetos |
|---|---|---|
| `fires_1985_2026` | los perímetros de todos los incendios en Allande y Tineo: ESFire30 para 1985–2025 y nuestro mapa de 2026; campo `year` | 2670 |
| `land_10km_one` | el terreno del estudio como un solo objeto | 1 |
| `burnt_land_10km` | el terreno quemado del estudio, dividido en piezas con el mismo historial; campos `fire_years`, `n_fires`, `last_year` | 2024 |
| `square_10km` | el cuadrado del estudio | 1 |

- El fichero `bustantigo/work/effis_search.gpkg`: perímetros de incendios de EFFIS de 2016–2025 en Allande y Tineo, 210 objetos. Lo guardamos cuando comprobamos el historial de ESFire30.
- Tiempo: alrededor de hora y media. Cada cálculo lleva unos segundos.

Recordemos qué contienen los tres campos de la capa `burnt_land_10km`. El campo `fire_years` contiene los años de los incendios separados por comas y en orden creciente, por ejemplo, `1991,2017,2026`. El campo `n_fires` contiene el número de incendios, en este ejemplo, 3. El campo `last_year` contiene el año del último incendio, en este ejemplo, 2026.

## Investigación

### Qué se sabe ya sobre los incendios en el noroeste de España

En la mayor parte de España, los incendios se concentran en verano. En el norte del país, la temporada principal es otra: el final del invierno y el comienzo de la primavera, febrero y marzo. Según la estimación de geógrafos de la Universidad de Cantabria, a ella corresponde hasta el 60 % de la superficie quemada del norte, y se debe sobre todo a la actividad humana [2]. El plan anual de prevención de incendios del Principado de Asturias informa de las causas: la mayor parte de la superficie investigada ardió en incendios intencionados, y una proporción apreciable de ellos está relacionada con la obtención de pastos [3].

Son datos sobre la región en su conjunto. Sobre nuestra ladera no demuestran nada. Los comprobaremos con nuestros propios datos.

### Tres maneras de describir el régimen de incendios

El régimen de incendios se puede describir de varias maneras, y cada una responde a su propia pregunta.

**Superficie por años.** Para cada año sumamos la superficie de todos los incendios en el terreno del estudio. Obtenemos una serie de 42 números. Muestra si la ladera arde de manera uniforme o si el fuego llega en años grandes y escasos.

**Número de incendios en un mismo lugar.** Para cada lugar contamos cuántas veces ha ardido. Esto ya lo hemos hecho: es el campo `n_fires`.

**Intervalo entre incendios en un mismo lugar.** Para cada lugar que ha ardido al menos dos veces calculamos cuántos años pasaron entre dos incendios. Es precisamente este indicador el que informa sobre la vuelta de la vegetación combustible.

El primer y el tercer indicador se confunden con facilidad. Expliquemos la diferencia con un ejemplo. Supongamos que cada año arde la décima parte de la ladera. Entonces la superficie por años es la misma. Pero el intervalo entre incendios en un mismo lugar puede ser cualquiera: si el fuego llega cada año a una décima parte nueva, es de diez años; si el fuego quema diez años seguidos la misma décima parte, es de un año, y las otras nueve décimas de la ladera no arden nunca. La superficie por años describe la ladera en conjunto; el intervalo, un lugar concreto.

![Figura 1. Dos cuadrículas de diez por diez: a la izquierda, cada año arde una décima parte nueva de la ladera; a la derecha, cada año arde la misma parte.](../../images/ch08-01-scheme-area-and-interval.svg)

*Figura 1. La misma superficie quemada al año con intervalos distintos en un mismo lugar. A la izquierda, cada parte de la ladera arde una vez cada diez años; a la derecha, una parte arde todos los años y nueve no arden nunca.*

### Qué intervalo calculamos

Un lugar que ha ardido tres veces tiene dos intervalos; uno que ha ardido cinco veces, cuatro. Nosotros tomamos uno: **el intervalo entre el último incendio y el anterior**. Hay dos razones. En primer lugar, se puede calcular con una sola expresión directamente en la tabla de la capa. En segundo lugar, los últimos incendios corresponden a los años en que el historial de ESFire30 es más completo: el mapa se construyó con imágenes Landsat, y para los primeros años hay menos imágenes.

Esta elección es convencional. Los intervalos anteriores no los tenemos en cuenta, y la conclusión se refiere a la última vuelta del fuego.

### Por qué calculamos por superficie y no por número de piezas

La capa `burnt_land_10km` está formada por 2024 piezas de tamaños muy distintos: desde unos pocos metros cuadrados hasta decenas de hectáreas. Si se cuentan las piezas, un recorte de 5 m² en el límite entre dos perímetros pesa lo mismo que una ladera de 50 ha. Por eso todas las tablas las construimos con la suma de superficies: cada hectárea se cuenta una sola vez.

### De dónde sacar los meses

En el historial de ESFire30, cada incendio solo tiene el año. El día de inicio del incendio está registrado en otra fuente: en los perímetros de EFFIS, el sistema europeo de información sobre incendios forestales [5], campo `FIREDATE`. Tenemos perímetros de EFFIS de 2016–2025. Es una serie corta, diez años en lugar de cuarenta y dos, y en ella solo entran los incendios que el sistema ha cartografiado. Para la pregunta sobre la época del año basta; para conclusiones sobre años concretos, no.

### Qué nos puede engañar

- **Lo incompleto del historial.** Cuando cotejamos ESFire30 con los perímetros de EFFIS, resultó que el historial cubre el 73,5 % de la superficie de los perímetros de EFFIS del mismo año [6]. Parte de los incendios faltan en él. Por tanto, la superficie real por años no es menor que la nuestra, y los intervalos reales no son más largos que los nuestros.
- **Los primeros años.** Cuanto más antiguo es el año, menos imágenes hay y más probable es que falte un incendio. El aumento de la superficie en los últimos años puede deberse en parte a que los datos son mejores.
- **El comienzo de la serie.** El historial empieza en 1985. Un lugar que ardió en 1980 y en 2020 aparece en nuestros datos como si hubiera ardido una sola vez. La proporción de terreno «sin incendio repetido» está sobrestimada.
- **La superficie del perímetro de EFFIS.** En el campo `AREA_HA` figura la superficie de todo el incendio, incluida su parte fuera del cuadrado. La tabla de meses muestra la época del año, no la superficie en nuestro terreno.
- **La fecha de EFFIS.** El campo `FIREDATE` es la fecha con la que el sistema registró el incendio. Puede diferir del día de inicio en uno o dos días. Para el mes no tiene importancia.

## Todo el camino de la lección en un relato

1. **Cargamos** los perímetros de EFFIS y comprobamos todas las capas.
2. **Recortamos** de los perímetros de todos los incendios la parte que está en el terreno del estudio.
3. **Fundimos** los perímetros recortados por años y obtenemos un objeto por cada año con incendio.
4. **Calculamos** la superficie de cada año: es la tabla «año — hectáreas».
5. **Calculamos** para cada pieza de terreno quemado su superficie y el intervalo entre el último incendio y el anterior.
6. **Sumamos** la superficie por número de incendios, por año del último incendio y por intervalo.
7. **Seleccionamos** los perímetros de EFFIS que tocan el cuadrado, extraemos el mes de la fecha y sumamos por meses.
8. **Apuntamos** los pasos y los números en el diario.

Nombres de las capas nuevas:

| Capa | Contenido |
|---|---|
| `effis_fires` | perímetros de EFFIS de 2016–2025 en Allande y Tineo |
| `fires_on_land` | las partes de los perímetros de incendios que están en el terreno del estudio |
| `fire_calendar`, `fire_calendar_ha` | un objeto por año; en la segunda capa, el campo `ha` |
| `burnt_ha`, `burnt_gap` | el terreno quemado con los campos `piece_ha` y `gap_last` |
| `stat_n_fires`, `stat_last_year`, `stat_gap` | tablas de superficie por categorías |
| `gap9_2026` | el terreno que ardió en 2017 y de nuevo en 2026 |
| `effis_square`, `effis_month`, `effis_month_ha` | perímetros de EFFIS junto al cuadrado, con el mes y con la superficie como número |
| `stat_month` | tabla por meses |

## Cómo se hace

En esta lección no hay ningún cálculo largo ni ninguna ventana de procesamiento por lotes. Cada herramienta la abrimos en su ventana normal, rellenamos unos cuantos campos y pulsamos `Run`. Después de cada paso, primero miramos el mapa y luego leemos los números.

Todos los resultados los guardamos en la carpeta `bustantigo/work/`. En la ventana para guardar escribimos solo el nombre del fichero, sin la extensión, y en la lista de tipos de debajo del nombre elegimos `GPKG files (*.gpkg)`.

### Paso 1. Cargamos los perímetros de EFFIS y comprobamos las capas

**Qué hacemos y para qué.** Para los años y los intervalos, todo lo necesario ya está en el proyecto. Para los meses hace falta una capa con las fechas de los incendios. Está en el fichero que guardamos al comprobar el historial de ESFire30. La cargamos y le damos un nombre corto, con el que es fácil encontrarla en las listas de las herramientas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | QGIS | abrir el proyecto `bustantigo/project_qgis/bustantigo.qgz` | el proyecto, abierto |
| 2 | menú `Layer` → `Add Layer` → `Add Vector Layer…` | en la línea `Vector Dataset(s)`, pulsar el botón `…`; abrir la carpeta `bustantigo/work/`; elegir el fichero `effis_search.gpkg` → `Open` | en la línea, la ruta al fichero |
| 3 | la misma ventana | pulsar `Add` y después `Close` | en el panel `Layers`, una capa nueva con un nombre largo |
| 4 | panel `Layers` | clic derecho en la capa nueva → `Rename Layer` → escribir `effis_fires` → `Enter` | la capa se llama `effis_fires` |
| 5 | panel `Layers` | clic derecho en la capa `effis_fires` → marcar `Show Feature Count` | junto al nombre, el número `[210]`: la capa tiene 210 perímetros |
| 6 | panel `Layers` | activar del mismo modo `Show Feature Count` en las capas `fires_1985_2026`, `burnt_land_10km` y `land_10km_one` | `[2670]`, `[2024]` y `[1]` |
| 7 | panel `Layers` | clic derecho en la capa `effis_fires` → `Open Attribute Table` | una tabla de 210 filas |

**Comprobación.** En la tabla de la capa `effis_fires` buscamos tres columnas. `FIREDATE` es la fecha y la hora del incendio, por ejemplo, `2023-03-29 13:16:00`. `AREA_HA` es la superficie del incendio en hectáreas. `COMMUNE` es el municipio, `Allande` o `Tineo`. Los números de la columna `AREA_HA` están alineados a la izquierda de la celda: es señal de que QGIS los guarda como texto. Volveremos sobre ello cuando sumemos la superficie. Cerramos la tabla.

**Qué vimos y qué significa.** Las cinco capas están en su sitio, y el número de objetos de cada una coincide con el que habíamos apuntado antes. Podemos calcular.

![Figura 2. Mapa de QGIS: los perímetros de incendios de la capa fires_1985_2026 cubren dos municipios; en el centro, la capa burnt_land_10km y el perímetro azul del área quemada de 2026.](../../images/ch08-01-all-fires.jpg)

*Figura 2. Las capas de partida de la lección: los perímetros de todos los incendios de 1985–2026 en Allande y Tineo (`fires_1985_2026`, en verde), el terreno quemado del estudio (`burnt_land_10km`) y el perímetro del área quemada de 2026. En el panel `Layers` se ve el número de objetos de cada capa. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

### Paso 2. Nos quedamos solo con la parte de los incendios que está en el terreno del estudio

**Qué hacemos y para qué.** La capa `fires_1985_2026` cubre enteros dos municipios, y nuestro terreno del estudio es una pequeña parte de ellos. Si sumáramos la superficie de los perímetros tal cual, obtendríamos los incendios de todo Allande y todo Tineo. Necesitamos solo la parte de cada perímetro que cae en el terreno del estudio.

Esto lo hace la herramienta `Intersection`, intersección. Recibe dos capas. De cada objeto de la primera capa conserva la parte que se superpone con la segunda y descarta todo lo demás. Un perímetro que no toca el terreno del estudio desaparece por completo. Un perímetro que está en él a medias se recorta por su límite. Los atributos del perímetro recortado se conservan, y lo principal para nosotros es que se conserva el año.

**Datos**

- **Historial de incendios:** ESFire30, versión 3, áreas quemadas de España por años de 1985 a 2025 [4], y nuestro mapa del incendio de 2026. Capa `fires_1985_2026`, 2670 perímetros, campo `year`.
- **Terreno del estudio:** terreno desarbolado entre 400 y 1200 m de altitud en el cuadrado de 10 × 10 km, 5670,9 ha. Capa `land_10km_one`, un solo objeto.
- **Licencia:** ESFire30, CC BY 4.0.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda en la parte superior del panel `Processing Toolbox` | escribir `intersection`; en el grupo `Vector overlay`, abrir con doble clic `Intersection` | la ventana `Intersection` |
| 2 | lista `Input layer` | elegir `fires_1985_2026` | es la capa que recortamos |
| 3 | lista `Overlay layer` | elegir `land_10km_one` | es la capa por la que recortamos |
| 4 | línea `Input fields to keep (leave empty to keep all fields)`, botón `…` a la derecha | en la lista de campos, marcar solo `year` → `OK` | en la línea pone que hay un campo elegido; de los atributos del incendio solo quedará el año |
| 5 | línea `Overlay fields to keep (leave empty to keep all fields)` | no tocarla | los atributos del terreno del estudio pasarán al resultado; no nos estorban |
| 6 | línea `Intersection`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `fires_on_land`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `fires_on_land.gpkg` |
| 7 | casilla `Open output file after running algorithm` | comprobar que está marcada | el resultado aparecerá solo en el proyecto |
| 8 | ventana | pulsar `Run`; cuando aparezca el aviso de que ha terminado, pulsar `Close` | en el panel `Layers`, una capa nueva, `fires_on_land` |

**Comprobación.** Activamos el recuento de objetos de la capa `fires_on_land`: clic derecho → `Show Feature Count`. Junto al nombre aparece `[350]`. De los 2670 incendios de los dos municipios, 350 tocaron nuestro terreno.

**Qué vimos y qué significa.** Desmarcamos la capa `fires_1985_2026` y dejamos activadas `fires_on_land` y `square_10km`. Ahora todos los perímetros están dentro del cuadrado y siguen el contorno del terreno del estudio: donde en el cuadrado hay bosque o un pueblo, los perímetros están recortados. Los perímetros se superponen unos a otros en varias capas. Esos son precisamente los incendios repetidos que vamos a contar.

![Figura 3. Mapa de QGIS: la capa fires_on_land, de 350 objetos, ocupa el centro del mapa y sigue el contorno del terreno del estudio.](../../images/ch08-01-fires-on-land.jpg)

*Figura 3. El resultado de la intersección: la capa `fires_on_land`, 350 objetos. De los perímetros de los dos municipios solo ha quedado la parte que está en el terreno del estudio. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

### Paso 3. Reunimos todos los incendios de un año en un solo objeto

**Qué hacemos y para qué.** En un mismo año pudo haber varios incendios en el terreno del estudio, y en la capa `fires_on_land` ese año tiene varios objetos. Necesitamos una fila por año. La herramienta `Dissolve`, fusión, une en un solo objeto todos los objetos que tienen el mismo valor en el campo elegido. Elegimos el campo `year`.

La fusión tiene una propiedad que aquí nos viene bien. Si dos incendios del mismo año se superponen, en el objeto fundido la superposición se cuenta una sola vez. La superficie del año sale honesta: es la superficie del terreno por el que pasó el fuego ese año.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `dissolve`; en el grupo `Vector geometry`, abrir con doble clic `Dissolve` | la ventana `Dissolve` |
| 2 | lista `Input layer` | elegir `fires_on_land` | |
| 3 | línea `Dissolve field(s)`, botón `…` a la derecha | en la lista de campos, marcar solo `year` → `OK` | se fundirán los objetos con el mismo año; si no se elige el campo, todos los años se funden en un solo objeto |
| 4 | línea `Dissolved`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `fire_calendar`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `fire_calendar.gpkg` |
| 5 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva, `fire_calendar` |

**Comprobación.** Activamos `Show Feature Count` en la capa `fire_calendar`: `[41]`. La serie abarca 42 años, de 1985 a 2026. Hay 41 objetos. Por tanto, en el terreno del estudio hubo incendio en 41 años de 42.

![Figura 4. Mapa de QGIS: la capa fire_calendar, de 41 objetos, en azul claro encima de las demás capas.](../../images/ch08-01-fire-calendar-layer.jpg)

*Figura 4. La capa `fire_calendar` después de la fusión por años: 41 objetos, uno por cada año con incendio. Los objetos de años distintos se superponen. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

**Qué vimos y qué significa.** Es el primer hallazgo de la lección, y es fácil entenderlo mal. No significa que cada lugar arda todos los años. Significa que casi todos los años hay al menos un incendio en algún punto del terreno del estudio. De qué tamaño, lo mostrará el paso siguiente.

### Paso 4. Calculamos las hectáreas de cada año

**Qué hacemos y para qué.** Cada uno de los 41 objetos tiene forma, pero no tiene número. Añadimos a la tabla el campo `ha`, con la superficie en hectáreas. Lo hace la herramienta `Field calculator`: calcula la expresión dada para cada objeto y escribe el resultado en un campo nuevo.

Nuestra expresión es esta: `round(area($geometry) / 10000, 1)`. Veámosla por partes.

- `$geometry` es la forma del objeto actual.
- `area(…)` es su superficie en metros cuadrados en el sistema de coordenadas de la capa. En nuestro caso es EPSG:32629, un sistema métrico, así que la superficie es correcta.
- `/ 10000` pasa los metros cuadrados a hectáreas: una hectárea tiene 10 000 m².
- `round(…, 1)` redondea a un decimal.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `field calculator`; en el grupo `Vector table`, abrir con doble clic `Field calculator` | la ventana `Field calculator` |
| 2 | lista `Input layer` | elegir `fire_calendar` | |
| 3 | campo `Field name` | escribir `ha` | así se llamará la columna nueva |
| 4 | lista `Result field type` | elegir `Decimal (double)` | un número con parte decimal |
| 5 | campos `Result field length` y `Result field precision` | dejar `0` | QGIS elegirá solo el tamaño del campo |
| 6 | campo `Formula` | escribir `round(area($geometry) / 10000, 1)` | |
| 7 | línea `Calculated`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `fire_calendar_ha`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `fire_calendar_ha.gpkg` |
| 8 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva, `fire_calendar_ha` |
| 9 | panel `Layers` | clic derecho en la capa `fire_calendar_ha` → `Open Attribute Table` | una tabla de 41 filas; entre las columnas está `year`, y la última es la nueva columna `ha` |
| 10 | tabla de atributos | hacer clic en el encabezado de la columna `year` | las filas quedan ordenadas por años, de 1985 a 2026 |

Esto es lo que figura en la tabla. La comparamos con la nuestra.

| Año | ha | Año | ha | Año | ha |
|---|---|---|---|---|---|
| 1985 | 407,3 | 1999 | 16,0 | 2013 | 59,8 |
| 1986 | 9,4 | 2000 | 397,1 | 2014 | 198,6 |
| 1987 | 131,3 | 2001 | 47,5 | 2015 | 138,6 |
| 1988 | 36,1 | 2002 | 101,7 | 2016 | 8,4 |
| 1989 | 563,3 | 2003 | 35,1 | 2017 | 1597,2 |
| 1990 | 53,7 | 2004 | 33,9 | 2018 | 21,4 |
| 1991 | 201,4 | 2005 | 159,0 | 2019 | 184,2 |
| 1992 | 64,8 | 2006 | 54,3 | 2020 | 466,7 |
| 1993 | 36,4 | 2007 | 44,5 | 2021 | 77,7 |
| 1994 | 69,9 | 2008 | 34,3 | 2022 | 287,8 |
| 1995 | 679,6 | 2009 | 281,6 | 2023 | 759,1 |
| 1996 | 74,7 | 2010 | 90,3 | 2024 | 4,8 |
| 1997 | 411,9 | 2011 | 41,8 | 2025 | sin incendios |
| 1998 | 87,8 | 2012 | 581,4 | 2026 | 691,3 |

![Figura 5. Tabla de atributos de la capa fire_calendar_ha: en el encabezado, Features Total: 41; las filas están ordenadas por la columna year empezando por 1985.](../../images/ch08-01-calendar-table.jpg)

*Figura 5. La tabla de atributos de la capa `fire_calendar_ha`, ordenada por la columna `year`. La tabla tiene 41 filas; la columna `ha` es la última, en la parte derecha de la tabla. Captura de pantalla de la autora, QGIS.*

La misma tabla en forma de diagrama:

![Figura 6. Diagrama de barras de la superficie quemada por años de 1985 a 2026; la barra más alta es la de 2017, 1597 ha; en oscuro, los nueve años con 400 ha o más.](../../images/ch08-01-calendar.svg)

*Figura 6. Superficie quemada en el terreno del estudio por años, 1985–2026. Las barras oscuras son los años en que ardieron al menos 400 ha. Construido con la tabla de la capa `fire_calendar_ha`. Fuentes: ESFire30 v3, CC BY 4.0; el mapa del incendio de 2026 es nuestro.*

**Lo miramos con los ojos.** Vale la pena ver en el mapa la cifra de 1597 ha en un solo año. Dejamos en el mapa la capa `fire_calendar_ha` y mostramos en ella un solo año.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | activar las capas `square_10km`, `land_10km_one` y `fire_calendar_ha`; desactivar las demás | |
| 2 | panel `Layers` | clic derecho en la capa `fire_calendar_ha` → `Filter…` | la ventana `Query Builder` |
| 3 | campo inferior de la ventana, `Provider Specific Filter Expression` | escribir `"year" = 2017` → `OK` | en el mapa queda un solo objeto: el terreno que ardió en 2017 |
| 4 | la misma ventana, de nuevo con `Filter…` | sustituir la expresión por `"year" = 2023` → `OK`; después, por `"year" = 2026` → `OK` | los incendios de 2023 y de 2026, uno tras otro |
| 5 | la misma ventana | pulsar `Clear` y después `OK` | en la capa vuelven a estar los 41 años |

![Figura 7. El cuadrado del estudio, el terreno del estudio en verde claro; en azul, el terreno que ardió en 2017: una gran mancha en el centro y manchas en el sur y en el este.](../../images/ch08-01-fire-2017.jpg)

*Figura 7. Los incendios de 2017 en el terreno del estudio, 1597,2 ha. Filtro `"year" = 2017`. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

![Figura 8. El mismo cuadrado; en azul, el terreno que ardió en 2023: manchas en el noroeste, en el este y en la esquina sureste.](../../images/ch08-01-fire-2023.jpg)

*Figura 8. Los incendios de 2023 en el terreno del estudio, 759,1 ha. Filtro `"year" = 2023`. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

![Figura 9. El mismo cuadrado; en azul, el terreno que ardió en 2026: una sola mancha en el centro del cuadrado.](../../images/ch08-01-fire-2026.jpg)

*Figura 9. El incendio de 2026 en el terreno del estudio, 691,3 ha. Filtro `"year" = 2026`. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

Los incendios de 2017 ocupan más de la cuarta parte del terreno del estudio y se reparten en varias manchas grandes por todo el cuadrado. El incendio de 2026 está en el centro del cuadrado y repite en parte una de las manchas de 2017.

**Comprobación.** Sumamos la columna `ha`.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `basic statistics`; en el grupo `Vector analysis`, abrir con doble clic `Basic statistics for fields` | la ventana de la herramienta |
| 2 | lista `Input layer` | elegir `fire_calendar_ha` | |
| 3 | lista `Field to calculate statistics on` | elegir `ha` | |
| 4 | ventana | pulsar `Run`; pasar a la pestaña `Log` y leer las líneas del resultado | `COUNT` 41; `SUM` 9241.7; `MAX` 1597.2 |
| 5 | ventana | `Close` | |

La segunda comprobación se hace con el año que mejor conocemos. En la fila de 2026 figuran 691,3 ha. Nuestro mapa del incendio de 2026 cubre 703,24 ha. La diferencia, de unas 12 ha, es la parte del área quemada que está sobre bosque y fuera del límite del terreno del estudio. El número es verosímil.

**Qué vimos y qué significa.** Para ver si el fuego cambia con el tiempo, dividimos la serie en cuatro tramos y sumamos la superficie con la calculadora.

| Años | Años en el tramo | Ardieron, ha | Media anual, ha |
|---|---|---|---|
| 1985–1994 | 10 | 1573,6 | 157,4 |
| 1995–2004 | 10 | 1885,3 | 188,5 |
| 2005–2014 | 10 | 1545,6 | 154,6 |
| 2015–2026 | 12 | 4237,2 | 353,1 |
| total | 42 | 9241,7 | 220,0 |

Comprobemos la primera fila: 407,3 + 9,4 + 131,3 + 36,1 + 563,3 + 53,7 + 201,4 + 64,8 + 36,4 + 69,9 = 1573,6 ha; 1573,6 / 10 = 157,4 ha al año.

![Figura 10. Cuatro barras de la superficie media quemada al año por periodos: 157,4, 188,5 y 154,6 ha al año en los tres primeros decenios y 353,1 ha al año en 2015–2026; la línea discontinua es la media de los 42 años, 220,0 ha al año.](../../images/ch08-01-periods.svg)

*Figura 10. Superficie media quemada al año en el terreno del estudio en cuatro periodos. La línea discontinua es la media de los 42 años. Construido con la tabla de la capa `fire_calendar_ha`.*

De la tabla y del diagrama se siguen cuatro observaciones.

1. **En algún punto de la ladera arde casi todos los años.** Hubo incendio en el terreno del estudio en 41 años de 42. No significa que cada lugar arda todos los años: en un año corriente, el fuego recorre menos de 100 ha de 5670,9.
2. **La mayor parte de la superficie la aportan unos pocos años.** En nueve años ardieron al menos 400 ha: 1985, 1989, 1995, 1997, 2012, 2017, 2020, 2023 y 2026. A ellos corresponden 6157,8 ha, es decir, el 66,6 % de toda la superficie de los 42 años. En los 32 años restantes con incendios, el fuego recorrió de media 96 ha.
3. **Un año destaca.** En 2017 ardieron 1597,2 ha: el 28 % del terreno del estudio en un solo año.
4. **En los últimos doce años arde el doble.** De media, 353 ha al año, frente a 155–189 ha en los decenios anteriores. Parte de esta diferencia puede deberse a que el historial de los últimos años es más completo. Con nuestros datos no se pueden separar estas dos causas.

Y otro número más. En 42 años ardieron 9241,7 ha, y todo el terreno del estudio ocupa 5670,9 ha. Dividimos: 9241,7 / 5670,9 = 1,63. El fuego ha recorrido una superficie 1,63 veces mayor que el propio terreno. Eso solo es posible en un caso: los mismos lugares arden más de una vez. A ellos pasamos ahora.

### Paso 5. Damos a cada pieza de terreno su superficie y el intervalo entre incendios

**Qué hacemos y para qué.** Hasta ahora hemos mirado los años. Ahora miramos los lugares. En la capa `burnt_land_10km`, el terreno quemado está dividido en 2024 piezas, y cada pieza tiene un solo historial: los mismos años de incendio en toda su superficie. El historial está escrito en tres campos, pero en la tabla faltan dos cosas: la superficie de la pieza y el número de años entre su último incendio y el anterior. Añadimos los dos campos, uno en cada ejecución de la herramienta `Field calculator`.

Primero, la superficie. La expresión es la misma que en el paso anterior, pero sin redondear: `area($geometry) / 10000`. Las piezas son 2024, y muchas miden menos de una décima de hectárea. Si se redondeara cada una, la suma se distorsionaría.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `field calculator`; en el grupo `Vector table`, abrir con doble clic `Field calculator` | la ventana `Field calculator` |
| 2 | lista `Input layer` | elegir `burnt_land_10km` | |
| 3 | campo `Field name` | escribir `piece_ha` | la superficie de la pieza en hectáreas |
| 4 | lista `Result field type` | elegir `Decimal (double)` | |
| 5 | campos `Result field length` y `Result field precision` | dejar `0` | |
| 6 | campo `Formula` | escribir `area($geometry) / 10000` | |
| 7 | línea `Calculated`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `burnt_ha`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `burnt_ha.gpkg` |
| 8 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva, `burnt_ha` |

Ahora, el intervalo. Hay que sacarlo del campo `fire_years`, donde los años están escritos como texto separados por comas. La expresión es más larga:

```
if("n_fires" >= 2, "last_year" - to_int(string_to_array("fire_years", ',')["n_fires" - 2]), NULL)
```

Recorrámosla por partes con una pieza que tiene `fire_years` = `1991,2017,2026`, `n_fires` = 3 y `last_year` = 2026.

1. `string_to_array("fire_years", ',')` corta el texto por las comas. Sale una lista de tres elementos: `1991`, `2017`, `2026`.
2. QGIS numera los elementos de la lista empezando por cero, no por uno. `1991` tiene el número 0; `2017`, el número 1, y `2026`, el número 2.
3. Necesitamos el penúltimo elemento: el año del incendio anterior al último. En una lista de tres elementos, su número es 1. En general, es `n_fires − 2`: 3 − 2 = 1. La expresión `["n_fires" - 2]` detrás de la lista toma el elemento con ese número, es decir, `2017`.
4. `to_int(…)` convierte el texto `2017` en el número 2017: solo se pueden restar números.
5. `"last_year" - …` resta ese número del año del último incendio: 2026 − 2017 = 9.
6. `if("n_fires" >= 2, …, NULL)` comprueba si hubo al menos dos incendios. Si los hubo, escribe la diferencia. Si hubo un solo incendio, escribe `NULL`, un valor vacío: esa pieza no tiene intervalo.

Comprobemos la expresión con un segundo ejemplo. Una pieza con `fire_years` = `1985,2017`, `n_fires` = 2 y `last_year` = 2017: el número del penúltimo elemento es 2 − 2 = 0, es decir, `1985`; 2017 − 1985 = 32 años.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | abrir con doble clic `Field calculator` | la ventana `Field calculator` |
| 2 | lista `Input layer` | elegir `burnt_ha` | la capa con la superficie que acabamos de crear |
| 3 | campo `Field name` | escribir `gap_last` | el intervalo anterior al último incendio |
| 4 | lista `Result field type` | elegir `Integer (32 bit)` | un número entero de años |
| 5 | campos `Result field length` y `Result field precision` | dejar `0` | |
| 6 | campo `Formula` | copiar la expresión de la lección entera, desde `if(` hasta el último paréntesis, y pegarla | |
| 7 | línea `Calculated`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `burnt_gap`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `burnt_gap.gpkg` |
| 8 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva, `burnt_gap`, con 2024 objetos |

![Figura 11. Mapa de QGIS: la capa burnt_gap, de 2024 objetos, piezas naranjas con límites negros dentro del cuadrado del estudio.](../../images/ch08-01-burnt-gap.jpg)

*Figura 11. La capa `burnt_gap`: el terreno quemado del estudio, 2024 piezas, cada una con su propio historial de incendios. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

**Comprobación.** Lo comprobamos en un lugar cuyo historial conocemos: la ladera bajo el pueblo de Bustantigo.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | hacer clic en la capa `burnt_gap` para que sea la capa activa | |
| 2 | campo `Coordinate`, en la parte inferior de la ventana de QGIS | escribir `688474, 4801954` → `Enter` | el mapa se ha situado en el punto bajo Bustantigo |
| 3 | barra de herramientas | elegir `Identify Features` y hacer clic en el centro del mapa | el panel `Identify Results` |
| 4 | panel `Identify Results` | leer los campos | `fire_years`: `2017,2026`; `n_fires`: `2`; `last_year`: `2026`; `gap_last`: `9` |

Lo calculamos nosotros mismos: 2026 − 2017 = 9. La expresión funciona.

![Figura 12. Panel Identify Results de la capa burnt_gap: n_fires 2, last_year 2026, fire_years 2017,2026.](../../images/ch08-01-identify.jpg)

*Figura 12. El panel `Identify Results` para la pieza bajo Bustantigo: `n_fires`, 2; `last_year`, 2026; `fire_years`, `2017,2026`. El campo `gap_last` está al final de la lista, por debajo de la parte visible. Captura de pantalla de la autora, QGIS.*

**Lo miramos con los ojos.** Coloreamos la capa `burnt_gap` según el año del último incendio.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | clic derecho en la capa `burnt_gap` → `Properties…` → pestaña `Symbology` | la ventana de estilo |
| 2 | lista superior, donde pone `Single Symbol` | elegir `Graduated` | |
| 3 | lista `Value` | elegir `last_year` | |
| 4 | lista `Color ramp` | elegir `Reds` | cuanto más reciente el incendio, más oscuro el rojo |
| 5 | lista `Mode` | elegir `Equal Interval`; en el campo `Classes`, poner `5` | |
| 6 | ventana | pulsar `Classify` y después `OK` | el terreno, coloreado según cuánto hace que ardió |

![Figura 13. Mapa de QGIS: la capa burnt_gap coloreada según el año del último incendio en cinco clases, de blanco a rojo; en la leyenda, las clases 1985–1993.2, 1993.2–2001.4, 2001.4–2009.6, 2009.6–2017.8, 2017.8–2026.](../../images/ch08-01-last-year-map.jpg)

*Figura 13. El terreno quemado según el año del último incendio, cinco clases iguales. Entre paréntesis en la leyenda, el número de piezas de cada clase. El perímetro azul es el área quemada de 2026. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

La mayor parte del mapa tiene los dos tonos más oscuros: ese terreno ardió por última vez después de 2009. Hay pocas manchas claras, de terreno que no ha ardido desde los años ochenta y noventa.

### Paso 6. Sumamos la superficie por número de incendios, por año del último incendio y por intervalo

**Qué hacemos y para qué.** Necesitamos tres tablas resumen: cuánto terreno ardió una vez, dos, tres; cuánto terreno ardió por última vez en cada año; cuánto terreno corresponde a cada intervalo. Las tres se construyen con una misma herramienta, `Statistics by categories`.

Funciona así. Indicamos un campo de categorías, por ejemplo, `n_fires`. La herramienta agrupa los objetos que tienen el mismo valor en ese campo: todas las piezas con un incendio, todas las piezas con dos, etcétera. Después, para cada grupo calcula estadísticas de un segundo campo que hemos indicado: el número de objetos, la suma, la media. Necesitamos la suma de las superficies `piece_ha`.

Ejecutamos la herramienta tres veces. Solo cambian el campo de categorías y el nombre del fichero.

Primera ejecución: por número de incendios.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `statistics by categories`; en el grupo `Vector analysis`, abrir con doble clic `Statistics by categories` | la ventana de la herramienta |
| 2 | lista `Input layer` | elegir `burnt_gap` | |
| 3 | lista `Field to calculate statistics on` | elegir `piece_ha` | sumamos la superficie |
| 4 | línea `Field(s) with categories`, botón `…` a la derecha | marcar solo `n_fires` → `OK` | grupos por número de incendios |
| 5 | línea `Statistics by category`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `stat_n_fires`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `stat_n_fires.gpkg` |
| 6 | ventana | `Run` y después `Close` | en el panel `Layers`, la tabla `stat_n_fires` |

Segunda ejecución: por año del último incendio.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | abrir con doble clic `Statistics by categories` | la ventana de la herramienta |
| 2 | lista `Input layer` | elegir `burnt_gap` | |
| 3 | lista `Field to calculate statistics on` | elegir `piece_ha` | |
| 4 | línea `Field(s) with categories`, botón `…` a la derecha | marcar solo `last_year` → `OK` | grupos por año del último incendio |
| 5 | línea `Statistics by category`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `stat_last_year`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `stat_last_year.gpkg` |
| 6 | ventana | `Run` y después `Close` | en el panel `Layers`, la tabla `stat_last_year` |

Tercera ejecución: por intervalo.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | abrir con doble clic `Statistics by categories` | la ventana de la herramienta |
| 2 | lista `Input layer` | elegir `burnt_gap` | |
| 3 | lista `Field to calculate statistics on` | elegir `piece_ha` | |
| 4 | línea `Field(s) with categories`, botón `…` a la derecha | marcar solo `gap_last` → `OK` | grupos por número de años entre incendios |
| 5 | línea `Statistics by category`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `stat_gap`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `stat_gap.gpkg` |
| 6 | ventana | `Run` y después `Close` | en el panel `Layers`, la tabla `stat_gap` |

Los resultados son tablas sin geometría: en el mapa no dibujan nada, y en el panel `Layers` tienen el icono de tabla. Cada una se abre con clic derecho → `Open Attribute Table`. Cada una tiene muchas columnas; necesitamos tres: el campo de la categoría (`n_fires`, `last_year` o `gap_last`), `count`, el número de piezas del grupo, y `sum`, la suma de sus superficies en hectáreas.

#### Cuántas veces ardió el terreno

La tabla `stat_n_fires`. Le hemos añadido la fila del terreno no quemado y las proporciones; la proporción es la superficie dividida entre 5670,9 ha.

| Número de incendios | Piezas (`count`) | Superficie, ha (`sum`) | Proporción del terreno del estudio |
|---|---|---|---|
| 0 (no ardió) | — | 1175,8 | 20,7 % |
| 1 | 332 | 1617,1 | 28,5 % |
| 2 | 645 | 1562,3 | 27,5 % |
| 3 | 598 | 852,2 | 15,0 % |
| 4 | 325 | 375,5 | 6,6 % |
| 5 | 107 | 86,5 | 1,5 % |
| 6 | 16 | 1,5 | 0,03 % |
| 7 | 1 | menos de 0,05 | — |

La fila «0» no está en la tabla de la capa: el terreno no quemado no forma parte de la capa `burnt_land_10km`. Su superficie, 1175,8 ha, la obtuvimos cuando construimos el límite de la zona.

![Figura 14. Una franja dividida en partes según el número de incendios: no ardió, 20,7 %; un incendio, 28,5 %; dos incendios, 27,5 %; tres incendios, 15,0 %; cuatro incendios, 6,6 %.](../../images/ch08-01-number-of-fires.svg)

*Figura 14. El terreno del estudio según el número de incendios desde 1985. Construido con la tabla `stat_n_fires`.*

Comprobamos la tabla de dos maneras.

La primera. Sumamos las superficies del terreno que ha ardido: 1617,1 + 1562,3 + 852,2 + 375,5 + 86,5 + 1,5 = 4495,1 ha. Es la superficie del terreno quemado que conocemos desde que construimos el límite de la zona. Cuadra.

La segunda. Multiplicamos cada superficie por el número de incendios y sumamos: 1 × 1617,1 + 2 × 1562,3 + 3 × 852,2 + 4 × 375,5 + 5 × 86,5 + 6 × 1,5 = 9241,8 ha. Con la tabla de los años obtuvimos 9241,7 ha. Hemos llegado al mismo número por dos caminos distintos: una vez sumamos los incendios por años, y la otra, por lugares. La diferencia de 0,1 ha se debe al redondeo.

Qué se ve en la tabla. Solo la quinta parte del terreno del estudio no ha ardido en 42 años. Más de la mitad, el 50,7 %, ha ardido dos veces o más. A 462 ha el fuego llegó cuatro y cinco veces.

#### Cuánto hace que ardió cada lugar

La tabla `stat_last_year` tiene 41 filas, una por año. Las sumamos con la calculadora en tres grupos.

| Año del último incendio | Superficie, ha | Proporción del terreno quemado |
|---|---|---|
| 2017–2026 | 3417,4 | 76,0 % |
| 2005–2016 | 528,6 | 11,8 % |
| 1985–2004 | 548,8 | 12,2 % |

La suma de las tres filas, 4494,8 ha, es 0,3 ha menor que 4495,1 ha: las filas están redondeadas a la décima de hectárea antes de sumar.

Las cinco filas más grandes de la tabla: 2017, 1079,8 ha; 2023, 757,3 ha; 2026, 691,3 ha; 2020, 382,7 ha; 2022, 259,9 ha.

Qué se ve en la tabla. Tres cuartas partes del terreno quemado ardieron por última vez en 2017 o después. La ladera es «joven»: en la mayor parte de ella han pasado menos de diez años desde el fuego. Estos cinco años, 2017, 2020, 2022, 2023 y 2026, nos harán falta cuando midamos cómo vuelve la vegetación después de un incendio.

![Figura 15. Diagrama de barras de la superficie del terreno quemado según el año del último incendio, de 1985 a 2026; tres grupos de años: 1985–2004, 548,8 ha; 2005–2016, 528,6 ha; 2017–2026, 3417,4 ha; las barras más altas son las de 2017, 2023 y 2026.](../../images/ch08-01-last-fire.svg)

*Figura 15. El terreno quemado del estudio según el año del último incendio. Cada hectárea se cuenta una sola vez, en el año en que ardió por última vez. Construido con la tabla `stat_last_year`.*

#### Al cabo de cuántos años volvió el fuego al mismo lugar

La tabla `stat_gap` tiene 40 filas. En 39 de ellas figura un intervalo, de 1 a 41 años. En una fila el valor está vacío: son las 1617,1 ha de terreno que ardió una sola vez, que no tiene intervalo. Sumamos las filas con intervalo en cinco grupos.

| Intervalo entre el último incendio y el anterior | Superficie, ha | Proporción |
|---|---|---|
| de 1 a 5 años | 285,3 | 9,9 % |
| de 6 a 8 años | 318,9 | 11,1 % |
| de 9 a 12 años | 787,7 | 27,4 % |
| de 13 a 20 años | 597,2 | 20,8 % |
| 21 años o más | 888,7 | 30,9 % |
| total de lo que ardió más de una vez | 2877,8 | 100 % |

El total de 2877,8 ha resulta de sumar las filas redondeadas; con las superficies sin redondear es de 2878,0 ha, es decir, 4495,1 − 1617,1.

![Figura 16. Una franja de proporciones y cinco barras de superficie por grupos de intervalo: de 1 a 5 años, 285,3 ha; de 6 a 8 años, 318,9 ha; de 9 a 12 años, 787,7 ha; de 13 a 20 años, 597,2 ha; 21 años o más, 888,7 ha.](../../images/ch08-01-gap-groups.svg)

*Figura 16. El terreno que ardió más de una vez, en cinco grupos según el intervalo entre el último incendio y el anterior. Arriba, las proporciones; abajo, la superficie. Construido con la tabla `stat_gap`.*

La misma tabla sin agrupar, con una barra por cada año de intervalo:

![Figura 17. Diagrama de barras de la superficie según el intervalo entre incendios, de 1 a 41 años; la barra más alta es la de 9 años, 412,3 ha; una línea discontinua marca los 13 años.](../../images/ch08-01-gap.svg)

*Figura 17. Número de años entre el último incendio y el anterior en el terreno que ardió más de una vez. La línea discontinua es la mediana por superficie. Construido con la tabla `stat_gap`.*

Con un solo número, una distribución así la describe la mediana: el intervalo que divide por la mitad, en superficie, el terreno que ardió más de una vez. Busquémosla. La mitad de la superficie es 2877,8 / 2 = 1438,9 ha. Recorremos la tabla de arriba abajo sumando la superficie. Con los intervalos de 1 a 12 años se reúnen 285,3 + 318,9 + 787,7 = 1391,9 ha: faltan 47 ha para llegar a la mitad. La fila siguiente de la tabla, 13 años, añade 109,8 ha, y la suma pasa de la mitad: 1501,7 ha. Por tanto, la mediana es de 13 años: la mitad del terreno que ardió más de una vez volvió a arder no más de 13 años después del incendio anterior.

La misma suma en orden se puede dibujar. Para cada intervalo representamos la proporción del terreno que volvió a arder en ese número de años o menos. La línea sube de cero a cien por cien; donde cruza el 50 % está la mediana.

![Figura 18. Proporción acumulada del terreno que ardió más de una vez según el intervalo entre incendios: 9,9 % en 5 años, 21,0 % en 8 años, 48,4 % en 12 años, 69,1 % en 20 años; una línea discontinua marca el 50 % en los 13 años; a los 9 años la línea sube bruscamente.](../../images/ch08-01-gap-cumulative.svg)

*Figura 18. Proporción del terreno que ardió más de una vez y que volvió a arder en un número de años dado o menos. La línea discontinua es la mediana, 13 años. El escalón brusco de los 9 años corresponde a los incendios de 2017 y 2026. Construido con la tabla `stat_gap`.*

En la figura se leen los mismos números que en la tabla de grupos: en 5 años volvió a arder el 9,9 % de este terreno; en 8 años, 9,9 + 11,1 = 21,0 %; en 12 años, 21,0 + 27,4 = 48,4 %.

La fila más grande de la tabla es la de 9 años, 412,3 ha. El intervalo que le sigue en superficie, 14 años, da 219,8 ha, casi la mitad. Averigüemos qué terreno es. Nueve años antes de 2026 es 2017, el año del mayor incendio. Comprobemos la suposición: seleccionamos las piezas cuyo intervalo es de 9 años y cuyo último incendio fue en 2026.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `extract by expression`; en el grupo `Vector selection`, abrir con doble clic `Extract by expression` | la ventana de la herramienta |
| 2 | lista `Input layer` | elegir `burnt_gap` | |
| 3 | campo `Expression` | escribir `"gap_last" = 9 AND "last_year" = 2026` | se deben cumplir las dos condiciones a la vez |
| 4 | línea `Matching features`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `gap9_2026`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `gap9_2026.gpkg` |
| 5 | ventana | `Run` y después `Close` | la capa `gap9_2026`, 82 objetos |
| 6 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `basic statistics`; abrir con doble clic `Basic statistics for fields` | la ventana de la herramienta |
| 7 | lista `Input layer` | elegir `gap9_2026` | |
| 8 | lista `Field to calculate statistics on` | elegir `piece_ha` | |
| 9 | ventana | `Run`; en la pestaña `Log`, leer la línea `SUM`; `Close` | `SUM` 366.0 |

La suposición se ha confirmado. De las 412,3 ha con un intervalo de 9 años, 366,0 ha son terreno que ardió en 2017 y de nuevo en 2026.

**Lo miramos con los ojos.** Activamos la capa `gap9_2026` encima del perímetro del área quemada `effis_294223` y desactivamos las demás capas. La capa ocupa más de la mitad del área quemada: 366,0 ha de 691,3 ha. El incendio de 2026 pasó sobre todo por el mismo terreno que el incendio de 2017.

![Figura 19. Mapa de QGIS: dentro del perímetro azul del área quemada de 2026, la capa gap9_2026, de 82 objetos, ocupa más de la mitad del perímetro.](../../images/ch08-01-gap9-2026.jpg)

*Figura 19. La capa `gap9_2026` dentro del perímetro del área quemada de 2026 (`effis_294223`): el terreno que ardió en 2017 y de nuevo en 2026, 366,0 ha. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

### Paso 7. En qué meses arde la ladera

**Qué hacemos y para qué.** La última pregunta es la época del año. Tomamos los perímetros de EFFIS con fechas, nos quedamos con los que tocan el cuadrado del estudio, extraemos de la fecha el número del mes y sumamos los incendios y su superficie por meses.

En este paso hay cuatro ejecuciones: una selección por posición, dos cálculos de campos y una tabla resumen.

Primero, la selección. La herramienta `Extract by location` conserva los objetos de una capa que están en una relación dada con los objetos de otra. Necesitamos la relación `intersect`: el perímetro del incendio cae al menos en parte en el cuadrado.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `extract by location`; en el grupo `Vector selection`, abrir con doble clic `Extract by location` | la ventana de la herramienta |
| 2 | lista `Extract features from` | elegir `effis_fires` | seleccionamos incendios |
| 3 | casillas `Where the features (geometric predicate)` | dejar una sola casilla marcada, la de `intersect`; las demás deben estar desmarcadas | un incendio sirve si toca el cuadrado |
| 4 | lista `By comparing to the features from` | elegir `square_10km` | |
| 5 | línea `Extracted (location)`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `effis_square`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `effis_square.gpkg` |
| 6 | ventana | `Run` y después `Close` | la capa `effis_square`, 45 objetos |

Ahora, el mes. La fecha está escrita en el campo `FIREDATE` como texto, siempre con la misma forma: `2023-03-29 13:16:00`. Contemos los caracteres: cuatro cifras del año y un guion son cinco caracteres; el mes ocupa los puestos sexto y séptimo. La función `substr("FIREDATE", 6, 2)` recorta del texto dos caracteres empezando por el sexto: sale `03`. La función `to_int` convierte el texto `03` en el número 3.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | abrir con doble clic `Field calculator` | la ventana `Field calculator` |
| 2 | lista `Input layer` | elegir `effis_square` | |
| 3 | campo `Field name` | escribir `month` | el número del mes |
| 4 | lista `Result field type` | elegir `Integer (32 bit)` | |
| 5 | campos `Result field length` y `Result field precision` | dejar `0` | |
| 6 | campo `Formula` | escribir `to_int(substr("FIREDATE", 6, 2))` | |
| 7 | línea `Calculated`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `effis_month`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `effis_month.gpkg` |
| 8 | ventana | `Run` y después `Close` | la capa `effis_month` |

Ahora, la superficie. En el primer paso observamos que en el campo `AREA_HA` los números se guardan como texto. El texto no se puede sumar. Creamos un campo nuevo en el que la misma superficie está escrita como número: la función `to_real` convierte el texto `1175.462` en el número 1175,462.

El nombre del campo nuevo es `ha_effis`, y no `area_ha`. En el formato GeoPackage, los nombres de los campos no distinguen entre mayúsculas y minúsculas. El campo `area_ha` coincidiría con el ya existente `AREA_HA`, y la herramienta no podría crearlo.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | abrir con doble clic `Field calculator` | la ventana `Field calculator` |
| 2 | lista `Input layer` | elegir `effis_month` | |
| 3 | campo `Field name` | escribir `ha_effis` | la superficie del incendio como número |
| 4 | lista `Result field type` | elegir `Decimal (double)` | |
| 5 | campos `Result field length` y `Result field precision` | dejar `0` | |
| 6 | campo `Formula` | escribir `to_real("AREA_HA")` | |
| 7 | línea `Calculated`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `effis_month_ha`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `effis_month_ha.gpkg` |
| 8 | ventana | `Run` y después `Close` | la capa `effis_month_ha` |

Y la tabla resumen por meses.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | abrir con doble clic `Statistics by categories` | la ventana de la herramienta |
| 2 | lista `Input layer` | elegir `effis_month_ha` | |
| 3 | lista `Field to calculate statistics on` | elegir `ha_effis` | sumamos la superficie de los incendios |
| 4 | línea `Field(s) with categories`, botón `…` a la derecha | marcar solo `month` → `OK` | grupos por meses |
| 5 | línea `Statistics by category`, botón `…` a la derecha | `Save to File…` → carpeta `bustantigo/work/`, nombre `stat_month`, tipo `GPKG files (*.gpkg)` → `Save` | en la línea, la ruta al fichero `stat_month.gpkg` |
| 6 | ventana | `Run` y después `Close` | la tabla `stat_month` |
| 7 | panel `Layers` | clic derecho en la tabla `stat_month` → `Open Attribute Table` | siete filas |

La tabla tiene siete filas: los meses 1, 2, 3, 4, 5, 10 y 11. Los otros cinco meses no aparecen en ella, porque en ellos no hubo ningún incendio. Los hemos añadido con ceros para que se vea el año entero.

![Figura 20. La tabla stat_month: siete filas, los meses 1, 2, 3, 4, 5, 10, 11; columnas count y sum.](../../images/ch08-01-stat-month.jpg)

*Figura 20. La tabla `stat_month`: siete filas. Las columnas necesarias son `month`, `count` y `sum`. Captura de pantalla de la autora, QGIS.*

| Mes | Incendios (`count`) | Superficie de los perímetros, ha (`sum`) |
|---|---|---|
| enero | 9 | 524,2 |
| febrero | 6 | 666,2 |
| marzo | 10 | 4326,1 |
| abril | 9 | 981,9 |
| mayo | 3 | 10,4 |
| junio | 0 | 0 |
| julio | 0 | 0 |
| agosto | 0 | 0 |
| septiembre | 0 | 0 |
| octubre | 6 | 739,5 |
| noviembre | 2 | 25,8 |
| diciembre | 0 | 0 |
| total | 45 | 7274,1 |

![Figura 21. Dos diagramas de barras por meses: el número de incendios y la superficie de los perímetros; de junio a septiembre no hay barras; la barra de superficie más alta es la de marzo, 4326 ha.](../../images/ch08-01-months.svg)

*Figura 21. Los meses de los incendios según los 45 perímetros de EFFIS de 2017–2024 que tocan el cuadrado del estudio. Arriba, el número de incendios; abajo, la superficie de los perímetros enteros. Construido con la tabla `stat_month`. Fuente: EFFIS, © European Union.*

La tabla resumen suma juntos ocho años. Para ver cada incendio por separado, abrimos la tabla de atributos de la capa `effis_month_ha` y representamos las 45 filas en una sola figura: en horizontal, el día del año del campo `FIREDATE`; en vertical, el año; el tamaño del círculo, la superficie del campo `ha_effis`.

![Figura 22. Cada incendio como un círculo: en horizontal, los meses; en vertical, los años de 2017 a 2026; todos los círculos están entre enero y mayo y en octubre–noviembre; el círculo más grande es el del 29 de marzo de 2023; la franja de junio a septiembre está vacía; un anillo azul señala el incendio del 6 de abril de 2026.](../../images/ch08-01-fires-by-date.svg)

*Figura 22. Los 45 incendios por fechas: año y día del año. La superficie del círculo es proporcional a la del perímetro. El anillo azul es el incendio de 2026, que se muestra para comparar y no entra en los 45. Construido con la tabla de la capa `effis_month_ha`. Fuente: EFFIS, © European Union.*

En la figura se ve lo que no aparece en la tabla resumen. Los incendios llegan en grupos: el 2 y el 4 de enero de 2022, ocho perímetros en tres días; el 29 de marzo de 2023, cinco perímetros en un solo día, entre ellos los dos más grandes de toda la serie, de 2361,8 y 1175,5 ha. En días así arde a la vez en muchos lugares.

**Comprobación.** Sumamos la columna «Incendios»: 9 + 6 + 10 + 9 + 3 + 6 + 2 = 45. Es el número de objetos de la capa `effis_square`: no se ha perdido ningún incendio ni se ha contado ninguno dos veces.

La capa `effis_fires` contiene perímetros de 2016–2025, y en el cuadrado solo han entrado perímetros de 2017–2024. No es un error: en 2016, el fichero de EFFIS no tiene perímetros en los dos municipios, y los incendios de 2025 no tocaron el cuadrado. Esto concuerda con el calendario: en 2025 no tiene ni una hectárea.

**Qué vimos y qué significa.**

1. **En verano, la ladera no arde.** De junio a septiembre no hay ni un perímetro en ocho años. En la mayor parte de España es precisamente en estos meses cuando se producen la mayoría de los incendios.
2. **El fuego llega de enero a abril.** A estos cuatro meses corresponden 9 + 6 + 10 + 9 = 34 incendios de 45 y 524,2 + 666,2 + 4326,1 + 981,9 = 6498,4 ha de 7274,1 ha, es decir, el 89 % de la superficie. Solo a marzo y abril corresponden 19 incendios y 5308,0 ha, el 73 %.
3. **Hay una segunda ola, menor, en octubre y noviembre:** 8 incendios y 765,3 ha.
4. **El incendio de 2026 empezó el 6 de abril** y encaja en el mismo cuadro.

### Paso 8. Lo apuntamos en el diario y guardamos el proyecto

**Qué hacemos y para qué.** Los números de la lección entrarán en las respuestas a las preguntas de la investigación, así que apuntamos en el diario cómo se han obtenido.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | editor de texto | abrir el fichero `bustantigo/log.txt` y añadir al final el bloque de abajo; en lugar de `<date>`, poner la fecha de hoy | la anotación de la lección en el diario |
| 2 | QGIS, menú `Project` | `Save` | el proyecto, guardado con todas las capas nuevas |

```
## Fire calendar of the slope — <date>
- Intersection of fires_1985_2026 with land_10km_one (field year kept): work/fires_on_land.gpkg, 350 features
- Dissolve by year: work/fire_calendar.gpkg, 41 features (no fire in 2025); ha = round(area / 10000, 1): work/fire_calendar_ha.gpkg
- sum of all years 9241.7 ha on 5670.9 ha of study land; largest years: 2017 1597.2, 2023 759.1, 2026 691.3, 1995 679.6, 2012 581.4, 1989 563.3, 2020 466.7, 1997 411.9, 1985 407.3
- by period, ha: 1985-1994 1573.6; 1995-2004 1885.3; 2005-2014 1545.6; 2015-2026 4237.2
- burnt_land_10km with piece_ha = area / 10000 (work/burnt_ha.gpkg) and gap_last = last_year minus the year before it (work/burnt_gap.gpkg)
- Statistics by categories, sum of piece_ha: work/stat_n_fires.gpkg, work/stat_last_year.gpkg, work/stat_gap.gpkg
- by number of fires, ha: 1: 1617.1; 2: 1562.3; 3: 852.2; 4: 375.5; 5: 86.5; 6: 1.5; sum 4495.1; area x number of fires 9241.8
- by last year, ha: 2017-2026 3417.4; 2005-2016 528.6; 1985-2004 548.8
- gap before the last fire, ha: 1-5 years 285.3; 6-8 years 318.9; 9-12 years 787.7; 13-20 years 597.2; 21 years or more 888.7; sum 2877.8; median by area 13 years; largest single value 9 years, 412.3 ha
- gap 9 years and last year 2026: work/gap9_2026.gpkg, 82 pieces, 366.0 ha (burnt in 2017 and again in 2026)
- check at 688474, 4801954: fire_years 2017,2026, gap_last 9
- EFFIS outlines that intersect square_10km: work/effis_square.gpkg, 45 of 210 (years 2017-2024); month = to_int(substr(FIREDATE, 6, 2)); ha_effis = to_real(AREA_HA): work/effis_month_ha.gpkg; work/stat_month.gpkg
- fires / ha of the whole outlines by month: Jan 9 / 524.2; Feb 6 / 666.2; Mar 10 / 4326.1; Apr 9 / 981.9; May 3 / 10.4; Jun-Sep 0; Oct 6 / 739.5; Nov 2 / 25.8; Dec 0; sum 45 / 7274.1
```

## Qué ha salido y qué significa

Los dos números principales de la lección se pueden tomar fácilmente por una contradicción: la ladera arde casi todos los años, y el fuego vuelve al cabo de un decenio. No hay contradicción. El primer número describe la ladera en conjunto: cada año hay un incendio en algún punto de ella. El segundo describe un lugar concreto: el fuego vuelve a llegar a él al cabo de años. La ladera es grande, y el fuego recorre cada vez una parte distinta.

Los números principales de la lección, en una sola hoja:

![Figura 23. Ocho tarjetas con números: incendio en 41 años de 42; de media, 220 ha al año; nueve años aportaron el 66,6 % de la superficie; el 79,3 % del terreno ardió al menos una vez; el 76,0 % del terreno quemado ardió por última vez en 2017–2026; la mediana del intervalo es de 13 años; el intervalo más frecuente es de 9 años; el 89 % de la superficie arde de enero a abril.](../../images/ch08-01-summary.svg)

*Figura 23. El calendario del fuego de la ladera en ocho números. Fuentes: ESFire30 v3, CC BY 4.0, y nuestro mapa del incendio de 2026, para los años y los intervalos; perímetros de EFFIS de 2017–2024, para los meses.*

Los mismos hallazgos en una tabla, con la capa de la que se ha tomado cada número.

| Pregunta | Respuesta | De dónde |
|---|---|---|
| ¿Con qué frecuencia arde la ladera en conjunto? | hubo incendio en algún punto del terreno del estudio en 41 años de 42 | `fire_calendar_ha` |
| ¿Cuánto arde al año? | de media, 220 ha; en 2015–2026, 353 ha | `fire_calendar_ha` |
| ¿De manera uniforme? | no: nueve años aportaron el 66,6 % de toda la superficie; solo 2017, 1597,2 ha | `fire_calendar_ha` |
| ¿Qué parte del terreno ha ardido? | el 79,3 %, al menos una vez; el 50,7 %, dos veces o más | `stat_n_fires` |
| ¿Cuánto hace que ardió el terreno? | el 76,0 % del terreno quemado ardió por última vez en 2017 o después | `stat_last_year` |
| ¿Al cabo de cuántos años vuelve el fuego al mismo lugar? | la mitad del terreno que ardió más de una vez, en 13 años o menos; la quinta parte, en 8 años o menos | `stat_gap` |
| ¿Qué intervalo es el más frecuente? | 9 años: 412,3 ha, de ellas 366,0 ha, de los incendios de 2017 y 2026 | `stat_gap`, `gap9_2026` |
| ¿En qué meses? | de enero a abril, el 89 % de la superficie; en verano, ningún incendio | `stat_month` |

### Cuatro conclusiones de la lección

**Conclusión 1. La ladera arde al final del invierno y en primavera, no en verano.**

| | |
|---|---|
| Qué vemos | De enero a abril, 34 incendios de 45 y el 89 % de la superficie. De junio a septiembre, ningún incendio en ocho años. |
| Qué significa | Esta época del año corresponde a las quemas: el fuego llega cuando la vegetación del año anterior está seca y la hierba nueva todavía no ha crecido. La ladera no arde por la sequía de verano. Esto concuerda con lo que se sabe del norte de España [2, 3] y con la premisa de partida de la investigación. |
| Qué no sabemos | La causa de cada incendio concreto. Nuestros datos muestran el momento, no a la persona. |

**Conclusión 2. Al mismo lugar el fuego vuelve aproximadamente al cabo de un decenio.**

| | |
|---|---|
| Qué vemos | El intervalo más frecuente entre dos incendios en un mismo lugar es de 9 años. La mediana es de 13 años. La quinta parte del terreno que ardió más de una vez volvió a arder en 8 años o menos. |
| Qué significa | El fuego solo puede volver allí donde vuelve a haber algo que arda. De ahí la hipótesis: **la vegetación combustible de esta ladera se recupera en unos 9–13 años, y en la quinta parte del terreno, en 8 años o menos.** |
| Cómo lo comprobaremos | Con la medición del vuelo láser. Si la hipótesis es correcta, en el terreno que ardió en 2017 debería haber en 2024 bastante más matorral que en 2020–21. |

**Conclusión 3. El incendio de 2026 es un incendio repetido.**

| | |
|---|---|
| Qué vemos | De las 691,3 ha de este incendio en el terreno del estudio, 366,0 ha habían ardido en 2017, nueve años antes. Por primera vez desde 1985 ardieron 55,1 ha, es decir, el 8 %. |
| Qué significa | El incendio con el que empezó este libro no es un suceso casual, sino una vuelta más del mismo ciclo: incendio, años sin fuego, incendio de nuevo. |

**Conclusión 4. Tenemos terreno con distinto número de años desde el incendio.**

Para medir cómo vuelve la vegetación hacen falta lugares de los que se sepa cuántos años han pasado desde el fuego. El calendario muestra que cuatro incendios dan mucho terreno para ello. En la tabla figuran la superficie que ardió por última vez en ese año y la posición de cada vuelo láser respecto al incendio.

| Año del último incendio | Superficie, ha | Segundo vuelo, noviembre de 2020 – julio de 2021 | Tercer vuelo, desde mayo de 2024 |
|---|---|---|---|
| 2017 | 1079,8 | 3–4 años después del incendio | 7 años después del incendio |
| 2020 | 382,7 | el año del incendio o un año después | 4 años después del incendio |
| 2022 | 259,9 | antes del incendio | 2 años después del incendio |
| 2023 | 757,3 | antes del incendio | un año después del incendio |

Los años del tercer vuelo están contados desde 2024. El día de vuelo solo está establecido con exactitud para una hoja, el 22 de julio de 2024; los días de vuelo de las demás hojas se apuntan en el registro de datos antes de calcular el número de años desde el incendio para las respuestas.

La fila más valiosa es la primera. El terreno que ardió en 2017 se ha escaneado con láser dos veces después del incendio: a los 3–4 años y a los 7 años. En él se ve la vuelta de la vegetación en un mismo lugar. Las dos filas de abajo permiten otra comparación: el mismo lugar antes y después del incendio. Usaremos estos cuatro años cuando midamos la vuelta del matorral.

**Limitaciones.**

- El historial de ESFire30 es incompleto: en el cotejo cubrió el 73,5 % de la superficie de los perímetros de EFFIS del mismo año. La superficie real por años no es menor que la nuestra, y los intervalos reales no son más largos.
- El aumento de la superficie en 2015–2026 puede deberse en parte a que los datos de los últimos años son mejores.
- La serie empieza en 1985; el terreno que ardió antes se cuenta como no quemado.
- Se ha tenido en cuenta un solo intervalo por lugar: entre el último incendio y el anterior.
- Los meses solo se conocen para 2017–2024 y solo para los incendios cartografiados por EFFIS; la superficie de la tabla de meses es la de los perímetros enteros, incluidas las partes fuera del cuadrado.
- El intervalo entre incendios acota por arriba el tiempo de recuperación, pero no lo mide: un lugar pudo estar listo para arder antes de que le prendieran fuego.

## Tres preguntas

1. ¿Por qué las tablas se construyen con la suma de superficies y no con el número de piezas?

   :::{dropdown} Respuesta
   Las piezas tienen tamaños muy distintos. En la tabla `stat_n_fires` hay 332 piezas con un incendio y 645 con dos, casi el doble; sin embargo, en superficie estos grupos son casi iguales, 1617,1 y 1562,3 ha. Una conclusión basada en el número de piezas sería errónea.
   :::

2. En 42 años ardieron 9241,7 ha, y el terreno del estudio ocupa 5670,9 ha. ¿No hay aquí un error?

   :::{dropdown} Respuesta
   No. Un mismo lugar que ha ardido tres veces entra tres veces en la suma por años. Comprobación: las superficies por número de incendios, multiplicadas por ese número, dan 9241,8 ha.
   :::

3. La mediana del intervalo es de 13 años. ¿Significa eso que el matorral crece en 13 años?

   :::{dropdown} Respuesta
   No. El intervalo muestra cuándo volvió a arder el lugar, y pudo no arder en cuanto estuvo listo. Además, la quinta parte del terreno volvió a arder ya en 8 años o menos. El intervalo da una hipótesis y una cota superior; la vuelta del matorral en sí hay que medirla.
   :::

## Por qué podemos fiarnos

- **Dos caminos independientes dan la misma suma:** 9241,7 ha por años y 9241,8 ha por lugares.
- **La suma por número de incendios coincide con la superficie conocida del terreno quemado:** 4495,1 ha.
- **La fila de 2026 se ha cotejado con nuestro mapa del incendio:** 691,3 ha de 703,24 ha están en el terreno del estudio.
- **La expresión del intervalo se ha comprobado en el punto bajo Bustantigo:** 2026 − 2017 = 9.
- **El número de incendios de la tabla de meses es igual al número de objetos de la capa:** 45.
- **Qué no se ha comprobado.** Lo completo que es el historial para cada año por separado. Las causas de los incendios. La coincidencia de las fechas de EFFIS con el día de inicio del incendio.

## Dato curioso

El indicador que hemos obtenido dividiendo se usa desde hace tiempo en la ciencia de los incendios. Si se divide la superficie de un territorio entre la superficie media que arde al año, se obtiene el número de años en que el fuego recorre una superficie igual a todo el territorio. Se llama periodo de rotación del fuego (fire rotation period). Para nuestro terreno del estudio es 5670,9 / 220,0 = 25,8 años. El indicador describe el territorio en conjunto y no dice nada de un lugar concreto: en nuestra ladera, la quinta parte del terreno no ha ardido nunca, y una parte ha ardido cinco veces.

## Trucos de programador

- **Contar por superficie, no por objetos.** Después de cualquier intersección de capas aparecen recortes pequeños; la suma de superficies no es sensible a ellos, y el número de objetos sí.
- **Una misma suma por dos caminos.** Si una magnitud se puede obtener por dos caminos distintos, el segundo camino es la comprobación más barata del primero.
- **El nombre de un campo nuevo se comprueba sin distinguir mayúsculas y minúsculas.** En GeoPackage, `area_ha` y `AREA_HA` son el mismo nombre.
- **Un texto en un campo no es un número.** Antes de sumar, el campo se convierte en número: `to_int`, `to_real`.
- **Numeración desde cero.** En una lista de tres elementos, el último tiene el número 2.

## Términos nuevos

| Término | Significado |
|---|---|
| régimen de incendios (fire regime) | con qué frecuencia, en qué época del año y sobre qué superficie arde un territorio |
| calendario del fuego | tabla de la superficie quemada por años y por meses |
| intervalo entre incendios (fire return interval) | número de años entre dos incendios en un mismo lugar |
| periodo de rotación del fuego (fire rotation period) | número de años en que arde una superficie igual a todo el territorio |
| mediana por superficie | valor por debajo del cual está la mitad de la superficie |
| `Statistics by categories` | herramienta que divide los objetos en grupos según el valor de un campo y calcula estadísticas de otro campo en cada grupo |

## Errores posibles

- **En el proyecto ya hay una capa con perímetros de EFFIS, pero tiene cero objetos.** Es una capa temporal de un trabajo anterior: al cerrar el proyecto, su contenido no se guarda. Trabajamos con la capa `effis_fires`, cargada desde el fichero.
- **La capa `fire_calendar` tiene un objeto en lugar de 41.** En el campo `Dissolve field(s)` no está marcado `year`: se han fundido todos los años.
- **En la columna `gap_last` todo es cero.** En la expresión se ha escrito `"n_fires" - 1` en lugar de `"n_fires" - 2`: se ha tomado el último año, y la diferencia es cero.
- **La herramienta informa de que no se ha podido crear el campo.** El nombre del campo nuevo coincide con uno existente si no se distinguen mayúsculas y minúsculas.
- **En la tabla `stat_month` hay un solo mes o valores vacíos.** En la expresión `substr` se han puesto otros números: el mes empieza en el sexto carácter y ocupa dos.
- **La suma de `ha_effis` es cero.** Las estadísticas se han calculado con el campo de texto `AREA_HA` en lugar de `ha_effis`.

## Ejercicio

Analicemos el incendio de 2026 según su pasado. Con la herramienta `Extract by expression` seleccionamos de la capa `burnt_gap` las piezas que cumplen la expresión `"last_year" = 2026` y calculamos para ellas `Statistics by categories` por el campo `gap_last`, con la suma de `piece_ha`. ¿Qué tres intervalos ocupan más superficie, a qué años del incendio anterior corresponden y qué parte de este terreno ardió en 2026 por primera vez desde 1985?

:::{dropdown} Respuesta
9 años, 366,0 ha (incendio anterior en 2017); 14 años, 120,1 ha (2012); 12 años, 42,5 ha (2014). La fila con el valor vacío, 55,1 ha, es el terreno que ardió en 2026 por primera vez desde 1985: 55,1 / 691,3 = 8 %. El 92 % restante es un incendio repetido.
:::

## Lo que ya sabemos hacer

- Construir una tabla de superficie por años a partir de una capa de perímetros.
- Calcular el intervalo entre sucesos a partir de un campo de texto con una lista de años.
- Calcular la superficie por categorías y encontrar la mediana por superficie.
- Extraer el mes de una fecha escrita como texto.
- Comprobar una suma por un segundo camino independiente.

## Qué hemos guardado

| Fichero | Carpeta |
|---|---|
| `fires_on_land.gpkg`, `fire_calendar.gpkg`, `fire_calendar_ha.gpkg`: el calendario por años | `bustantigo/work/` |
| `burnt_ha.gpkg`, `burnt_gap.gpkg`: el terreno quemado con su superficie y su intervalo | `bustantigo/work/` |
| `stat_n_fires.gpkg`, `stat_last_year.gpkg`, `stat_gap.gpkg`: tablas de superficie | `bustantigo/work/` |
| `gap9_2026.gpkg`: el terreno que ardió en 2017 y en 2026 | `bustantigo/work/` |
| `effis_square.gpkg`, `effis_month.gpkg`, `effis_month_ha.gpkg`, `stat_month.gpkg`: los meses | `bustantigo/work/` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

1. Lectura de apoyo: documentación de QGIS, herramientas `Intersection`, `Dissolve`, `Field calculator`, `Statistics by categories`, `Extract by location`: <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/> (consultado el 29 de diciembre de 2026).
2. Carracedo Martín V., García Codron J. C., Rasilla Álvarez D. 2016. Increasing late winter-early spring fire activity in Northern Spain: climate change or human footprint? *Geophysical Research Abstracts* 18: EGU2016-12619 (resumen de congreso). <https://meetingorganizer.copernicus.org/EGU2016/EGU2016-12619.pdf> — consultado el 29 de diciembre de 2026.
3. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (datos de 2024). <https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519>
4. Ochoa C. et al. ESFire30, versión 3. Zenodo. https://doi.org/10.5281/zenodo.20257001 — licencia CC BY 4.0.
5. EFFIS — European Forest Fire Information System. Perímetros de áreas quemadas (Burnt Areas). <https://forest-fire.emergency.copernicus.eu/applications/data-and-services>
6. Repositorio del proyecto: plan de la investigación, `research/analysis-plan.md`, y resultados de la comprobación del historial de incendios, `research/results/esfire30_check_allande_tineo.csv`.
