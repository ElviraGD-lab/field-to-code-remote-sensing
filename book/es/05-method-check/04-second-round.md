---
title: "Segunda ronda de etiquetado"
site:
  hide_footer_links: true
---

> **Ruta de la investigación.** Etapa 5 de 8: comprobación del método. La regla con la que aceptaremos el mapa de la zona quemada está apuntada, los 225 puntos de comprobación están repartidos, y cada uno tiene su etiqueta de la primera ronda. Hoy etiquetamos los mismos puntos por segunda vez, comparamos las dos rondas y ponemos a cada punto su etiqueta final. Todo esto, antes de cualquier índice de zona quemada.

## Dónde estamos

Ayer etiquetamos los 225 puntos de comprobación con las imágenes Sentinel-2 del 3 y el 10 de abril de 2026: en orden aleatorio, sin ver el perímetro de EFFIS ni los estratos de la muestra. Nos salieron 109 puntos `burnt`, 110 `unburnt` y 6 `unclear`.

Esta es la clave de corrección con la que comprobaremos el mapa de la zona quemada. Pero de momento la clave tiene un punto débil: la ha puesto una sola persona, una sola vez. No sabemos si pondríamos las mismas etiquetas si volviéramos a mirar.

La pregunta de hoy: **¿hasta qué punto es constante nuestro etiquetado, y cuál es la etiqueta final de cada punto?**

## Qué tendremos al final

- En la capa `ref_units`, la segunda ronda: la etiqueta `label_2` y la línea `note_2` en los 225 puntos. Puestas otro día, en otro orden aleatorio y sin mirar la primera ronda.
- La tabla de concordancia de las dos rondas y un número: en qué proporción de puntos han coincidido las rondas.
- La etiqueta final `label_final` de cada punto. Donde las rondas coinciden, su respuesta común. Donde no, la respuesta de la tercera revisión.
- El fichero `bustantigo/work/reference_labels_<date>.csv`: la clave de corrección terminada, guardada antes de cualquier índice.

Lo que aprendemos a hacer: medir lo constante que es nuestro propio etiquetado y resolver los puntos dudosos con una regla.

## Preparación

- El proyecto `bustantigo/project_qgis/bustantigo.qgz`, abierto.
- La capa `ref_units` (fichero `bustantigo/work/ref_units.gpkg`) con las etiquetas de la primera ronda: columnas `order_1`, `label_1`, `note_1`, `comment_1`.
- Las cuatro capas de imágenes del etiquetado anterior: `s2_0403_10m` y `s2_0410_10m` en falso color con los mismos límites de brillo, y `s2_0403_tci` y `s2_0410_tci` en color natural.
- La segunda ronda no empieza antes del día siguiente a la primera, después de una noche de sueño.
- Tiempo: unos 20 minutos de preparación, alrededor de hora y media para la segunda ronda y unos 30 minutos para la comparación y la tercera revisión. Cada 30–40 minutos, una pausa.

## Investigación

### Qué mide la segunda ronda

Recordemos la báscula. Pesamos un saco dos veces. Si la báscula marca 20 y 23 kg, no podemos fiarnos de ninguno de los dos números. Si marca 20 y 20, la báscula es al menos constante. Pero si de verdad marca bien el peso, así no se sabe: una báscula que siempre se equivoca en 3 kg también marcará dos veces lo mismo.

Nuestro etiquetado es una báscula igual. La segunda ronda responde a la pregunta «¿somos constantes?», no a «¿tenemos razón?». Si las rondas no coinciden en muchos puntos, la clave de corrección no es fiable, y comprobar el mapa con ella dirá poco. Si coinciden casi en todas partes, la clave es constante. Tener razón es otra cuestión, y conocemos su límite: la verdad sale del mismo satélite que el mapa.

El protocolo exige precisamente esto: etiquetar cada punto dos veces, en días distintos, en un orden aleatorio distinto, y dar a conocer la concordancia entre rondas. Donde las dos respuestas no coinciden, el punto se mira por tercera vez; si ni así se puede decidir, la etiqueta es «dudoso» [1].

### Dónde esperar desacuerdos

Los desacuerdos le pasan a todo el que etiqueta imágenes. Powell y sus coautores pidieron a cinco especialistas formados que etiquetaran los mismos sitios de comprobación en la Amazonia. Los especialistas no coincidieron en casi el 30 % de los sitios, y la mayoría de los desacuerdos se dieron en los sitios donde se mezclan dos clases y en las clases de transición entre otras [2].

Para nosotros, un sitio mezclado es un cuadro en el borde de la zona quemada, donde parte de los píxeles pequeños son oscuros y parte están vivos. Por eso esperamos los desacuerdos sobre todo en el borde de la zona quemada y en los cuadros de «dos de cuatro». Un desacuerdo en medio de una gran mancha negra, o lejos, en la ladera viva, es otra cosa. Es señal de que en algún sitio nos ha fallado la mano o de que hemos entendido la regla de forma distinta en los dos días.

### Tres reglas de la segunda ronda

**La regla es la misma, palabra por palabra.** El mismo límite de «más de la mitad del cuadro», la misma cuenta de los cuatro píxeles pequeños, las mismas dos listas de respuestas, la misma tabla «qué se ve — qué etiqueta». Si cambiamos la regla entre rondas, las rondas medirán cosas distintas, y compararlas no tendrá sentido. Si sobre la marcha nos parece que la regla no es buena, no la cambiamos: lo escribimos en unas palabras en el comentario del punto.

**La primera ronda no la vemos.** Las columnas de la primera ronda se quedan en el fichero, pero las escondemos en la tabla. Si tenemos delante la respuesta de la primera ronda, la mano tenderá a repetirla, y la segunda ronda será una copia de la primera. Algunos puntos la vista los reconocerá de todos modos: por ejemplo, un cuadro junto a un camino muy claro. Si los reconocemos, no pasa nada. Decidimos por lo que se ve ahora en el cuadro, no por lo que recordamos.

**La primera ronda no la corregimos.** Nunca, aunque en la segunda ronda quede claro que ayer nos equivocamos. La etiqueta de la primera ronda es el registro de una medición. Si después de la segunda pesada reescribimos la primera, ya no sabremos cuánto tiembla la báscula. El error de la primera ronda lo corregirá la etiqueta final, no una primera ronda reescrita.

### Un nuevo orden aleatorio

El orden de la segunda ronda lo fijamos, como en la primera, con una semilla (*seed*): cada punto tiene su propia semilla, la función `rand` da con ella un número aleatorio, y ordenamos los puntos por esos números.

En la primera ronda, la semilla era 20261220 + el número del punto. ¿Por qué no tomar ahora 20261221 + el número del punto? Veamos qué saldría. El punto 1 tendría la semilla 20261222. Pero esa misma semilla la tenía en la primera ronda el punto 2: 20261220 + 2 = 20261222. Cada punto recibiría el número aleatorio de su vecino de la primera ronda, y el orden casi se repetiría, solo desplazado en un punto.

Por eso tomamos la semilla 9100000 + 13 × el número del punto. Los números empiezan lejos de los primeros y van de 13 en 13, así que ninguna semilla de la segunda ronda coincide con una de la primera. El orden sale completamente distinto. Esta semilla está apuntada en el fichero de decisiones del proyecto desde antes de la primera ronda [1], así que cualquiera que quiera comprobarnos obtendrá el mismo orden.

### Cómo comparar las dos rondas

Ponemos las respuestas en una tabla de tres por tres. Las filas son la respuesta de la primera ronda, y las columnas, la de la segunda. En cada casilla escribimos cuántos puntos tuvieron ese par de respuestas.

```
                    round 2
round 1       burnt   unburnt   unclear
burnt           .        .         .
unburnt         .        .         .
unclear         .        .         .
```

Las casillas de la diagonal, de la esquina superior izquierda a la inferior derecha, son las coincidencias: `burnt` y `burnt`, `unburnt` y `unburnt`, `unclear` y `unclear`. Todas las demás casillas son desacuerdos. La concordancia entre rondas es la suma de la diagonal dividida entre 225.

La tabla dice más que un solo número. El par `burnt` — `unclear` significa que un día nos decidimos y otro no. Es el borde de la zona quemada, y es de esperar. El par `burnt` — `unburnt` es más serio: un día el cuadro nos pareció quemado, y otro, vivo.

¿Cómo obtenemos los nueve números? Podemos contar los puntos nueve veces con un filtro en la calculadora de campos. Pero QGIS tiene una herramienta que lo hace de una sola vez: `Statistics by categories`. Le damos dos columnas, `label_1` y `label_2`, y nos devuelve una tabla en la que cada fila es un par de respuestas, con su número al lado. Una sola ejecución deja menos sitio a los errores, y la suma de todos los números tiene que dar 225: esa es nuestra comprobación.

### Qué hacer con un desacuerdo

Hay tres opciones.

- **Tomar la respuesta de la segunda ronda, por ser la más reciente.** Pero la segunda ronda no es en nada mejor que la primera: la misma persona, la misma regla, solo otro día.
- **Poner «dudoso» en todos los desacuerdos.** Es sencillo, pero tiraríamos puntos que, mirados con atención, se pueden resolver, y habría más dudosos de los necesarios.
- **Mirar por tercera vez.** Así lo exige el protocolo [1]. Esta es la opción que tomamos.

La tercera revisión también la hacemos a ciegas: con las dos rondas escondidas. Si no, no estaríamos decidiendo, sino eligiendo cuál de las dos respuestas nos gusta más. La tercera revisión es una decisión nueva con la misma regla, solo que con más atención: miramos también el entorno del cuadro a una escala más pequeña y las dos fechas en color natural. Si ni así se puede decidir, `unclear`.

![Figura 1. Esquema de la lección: la primera ronda y la segunda ronda, otro día y en otro orden; la comparación; donde las rondas coinciden, la etiqueta final es su respuesta; donde no coinciden, una tercera revisión con las rondas escondidas; las etiquetas finales de los 225 puntos se guardan en un CSV antes de cualquier índice de zona quemada](../../images/ch05-04-two-rounds.svg)

*Figura 1. Dos rondas y la etiqueta final.*

En la figura 1 está todo el recorrido de la lección. Los rectángulos azules son las dos rondas de etiquetado, cada una con su propio orden aleatorio. Los rojos, los sitios en los que comparamos y discutimos con nosotros mismos. Los verdes, el resultado: donde las rondas coinciden, la etiqueta final es simplemente su respuesta; donde no, la da la tercera revisión. Abajo, la condición principal: todo esto ocurre antes de que exista un solo índice de zona quemada.

### Por qué el resultado se guarda en un fichero aparte y antes de los índices

Las etiquetas finales son la clave de corrección con la que comprobaremos el mapa. La clave no se puede tocar una vez que exista el mapa. Por eso hoy la guardamos en un fichero aparte, con la fecha en el nombre. En la investigación de verdad, ese fichero va el mismo día al historial de versiones del proyecto, y la fecha de registro demuestra que las etiquetas estaban puestas antes que el mapa.

### Qué nos puede engañar

- **La memoria.** Las respuestas de la primera ronda pueden venir solas a la cabeza. Ayudan el nuevo orden y las columnas escondidas, y después, la disciplina: decide solo lo que se ve.
- **El cansancio.** La segunda ronda es larga. Hacia el final, la vista distingue peor lo oscuro de lo vivo. Pausas cada 30–40 minutos.
- **Mirar de reojo.** Las columnas escondidas se ven en el formulario del objeto y en la herramienta `Identify Features`. En la segunda ronda no abrimos ni lo uno ni lo otro.
- **Las celdas vacías.** Si falta aunque sea una etiqueta de la segunda ronda, la comparación de ese punto no funcionará. Por eso primero comprobamos que la segunda ronda tiene 225 etiquetas, y solo después comparamos.

## Cómo se hace

Cada fila de la tabla es una acción. Vamos estrictamente de arriba abajo y comprobamos la columna «Qué debe salir» antes de pasar a la fila siguiente.

### Paso 1. Comprobamos el puesto de trabajo

**Para qué.** Nos aseguramos de que la primera ronda está en su sitio y de que el cuadro seleccionado se dibuja con un contorno rojo, sin relleno.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `ref_units` → `Open Attribute Table` (si la tabla ya está abierta abajo en la ventana, trabajamos en ella) | la tabla de `ref_units` |
| 2 | barra de botones de la tabla | pulsar `Open Field Calculator` (el nombre aparece al pasar el ratón) | la ventana de la calculadora de campos |
| 3 | ventana de la calculadora, arriba | **no** marcar `Create a new field` ni `Update existing field` | solo contamos |
| 4 | cuadro grande de la expresión, a la izquierda | escribir `count("label_1")` | en la línea `Preview`, debajo del cuadro: `225` |
| 5 | ventana de la calculadora | pulsar `Cancel` | la ventana se ha cerrado |
| 6 | tabla, número gris de cualquier fila, a la izquierda | clic | en el mapa, el cuadro de ese punto con contorno rojo y la imagen visible dentro |
| 7 | barra de botones de la tabla | pulsar `Deselect all` | ninguna fila resaltada |

La fila 7 es obligatoria. Si en la tabla hay aunque sea una fila seleccionada, la calculadora de campos marca ella sola `Only update 1 selected feature(s)` y rellena la columna nueva solo en esa fila.

Si en la fila 6 el cuadro se ha rellenado entero de amarillo, recuperamos el ajuste de la selección:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 8 | panel `Layers` | doble clic en `ref_units` | la ventana `Layer Properties - ref_units` |
| 9 | columna izquierda de la ventana | clic en `Rendering` | a la derecha, los ajustes de visualización |
| 10 | grupo `Selections` | elegir `Override symbol for selected features` | al lado se activa un botón con una muestra del símbolo |
| 11 | botón con la muestra del símbolo | clic | la ventana de elección del símbolo |
| 12 | lista `Favorites` | clic en `outline red` | la muestra, un contorno rojo |
| 13 | fila `Simple Line` | `Stroke width`, `0.8` | |
| 14 | ventana del símbolo y después `Layer Properties` | `OK` y después `OK` | las ventanas se han cerrado |
| 15 | tabla | clic en el número de una fila y después `Deselect all` | el contorno era rojo; la selección se ha quitado |

**Comprobación.** `Preview` ha mostrado 225: la primera ronda está completa. El cuadro seleccionado tiene un contorno rojo. No hay ninguna fila seleccionada.

### Paso 2. Las columnas de la segunda ronda

**Para qué.** Las respuestas de la segunda ronda van a columnas nuevas. Las columnas de la primera ronda no se tocan.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Layer` | clic en `Toggle Editing` | la opción, marcada: modo de edición activado |
| 2 | tabla | comprobar que no hay ninguna fila resaltada; si la hay, `Deselect all` | no hay filas seleccionadas |
| 3 | barra de botones de la tabla | `Open Field Calculator` | la ventana de la calculadora |
| 4 | ventana, arriba a la izquierda | la casilla `Only update … selected feature(s)`, **sin marcar** (sin filas seleccionadas sale en gris) | |
| 5 | ventana | marcar `Create a new field` | se activan los campos de la columna nueva |
| 6 | `Output field name` | escribir `order_2` | |
| 7 | `Output field type` | elegir `Integer (32 bit)` | |
| 8 | cuadro grande de la expresión | escribir `rand(1, 1000000, 9100000 + 13 * $id)` | `Preview`: un número entero |
| 9 | ventana | `OK` | la columna `order_2`, con números en **todas** las filas |
| 10 | barra de botones de la tabla | `Open Field Calculator` | la ventana de la calculadora |
| 11 | ventana | `Only update … selected feature(s)`, sin marcar; marcar `Create a new field` | |
| 12 | `Output field name` | `label_2` | |
| 13 | `Output field type` | `Text (string)`; `Output field length` no se toca | |
| 14 | cuadro de la expresión | `NULL` | |
| 15 | ventana | `OK` | la columna `label_2`, vacía |
| 16 | barra de botones de la tabla | `Open Field Calculator`; `Only update … selected feature(s)`, sin marcar; `Create a new field` | |
| 17 | `Output field name` / `Output field type` / expresión | `note_2` / `Text (string)` / `NULL` | |
| 18 | ventana | `OK` | la columna `note_2`, vacía |
| 19 | barra de botones de la tabla | `Open Field Calculator`; `Only update … selected feature(s)`, sin marcar; `Create a new field` | |
| 20 | `Output field name` / `Output field type` / expresión | `comment_2` / `Text (string)` / `NULL` | |
| 21 | ventana | `OK` | la columna `comment_2`, vacía |
| 22 | barra de botones de la tabla | `Save edits` | la edición, escrita en el fichero |

¿Qué hace `rand(1, 1000000, 9100000 + 13 * $id)`? `$id` es el número del punto, del 1 al 225. Lo multiplicamos por 13 y le sumamos 9100000: el punto 1 da 9100013; el punto 2, 9100026; el punto 3, 9100039. Esa es la semilla del punto. Con ella, `rand` da un número entero aleatorio del 1 al 1 000 000, siempre el mismo para la misma semilla.

**Comprobación.**

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 23 | barra de botones de la tabla | `Open Field Calculator`, sin marcar nada | |
| 24 | cuadro de la expresión | `count("order_2")` | `Preview`: `225`; todas las filas están rellenas |
| 25 | cuadro de la expresión | borrar y escribir `count_distinct("order_2")` | `Preview`: `225`; todos los números son distintos, y el orden no tiene ambigüedad |
| 26 | ventana | `Cancel` | |

### Paso 3. Las listas de respuestas de la segunda ronda

**Para qué.** La respuesta se elige de una lista en lugar de escribirse: así no hay erratas, y las palabras de la segunda ronda son exactamente las mismas que las de la primera. Para QGIS, `burnt` y `burnt ` con un espacio son respuestas distintas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | doble clic en `ref_units` | la ventana `Layer Properties - ref_units` |
| 2 | columna izquierda | clic en `Attributes Form` | en el centro, la lista `Available Widgets` y, en ella, la carpeta `Fields` |
| 3 | `Fields` | clic en `label_2` | a la derecha, los ajustes del campo; debajo de `Widget Type` pone `Text Edit` |
| 4 | lista `Text Edit` | elegir `Value Map` | una tabla `Value` / `Description` con una fila vacía |
| 5 | celda vacía de `Value` | doble clic, escribir `burnt`, tecla `Tab` | el cursor, en `Description` de la misma fila |
| 6 | `Description` | escribir `burnt`, tecla `Enter` | debajo, una fila vacía nueva |
| 7 | fila nueva | `Value`, `unburnt`; `Tab`; `Description`, `unburnt`; `Enter` | |
| 8 | fila nueva | `Value`, `unclear`; `Tab`; `Description`, `unclear`; `Enter` | tres filas rellenas y una vacía |
| 9 | tabla `Value Map` | revisar las letras; una errata se corrige con doble clic; una fila sobrante, con un clic y `Remove Selected` | exactamente `burnt`, `unburnt`, `unclear` |
| 10 | parte de abajo de la ventana | `Apply` | la ventana sigue abierta |
| 11 | `Fields` | clic en `note_2` | |
| 12 | `Widget Type` | elegir `Value Map` | una tabla vacía |
| 13 | tabla | las siete filas de la lista de abajo; en cada una, `Value` y `Description` iguales: doble clic, el texto, `Tab`, el mismo texto, `Enter` | siete filas rellenas y una vacía |
| 14 | parte de abajo de la ventana | `Apply` | |
| 15 | `comment_2` | no tocar: se queda en `Text Edit` | |
| 16 | parte de abajo de la ventana | `OK` | la ventana se ha cerrado |

Las siete filas de `note_2`, una por fila de la tabla:

```
charred on most of the unit
charred on half or less
no change between dates
rock or road
dark on both dates (shadow or old burn)
edge, cannot decide
other, see comment
```

**Comprobación.**

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 17 | cualquier celda de `label_2` | clic | la flecha de la lista; en la lista, tres palabras |
| 18 | | tecla `Esc` | no se ha elegido nada |
| 19 | cualquier celda de `note_2` | clic | en la lista, siete filas |
| 20 | | tecla `Esc` | |

### Paso 4. Escondemos la primera ronda y ponemos el nuevo orden

**Para qué.** En la segunda ronda no debemos ver las respuestas de la primera.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | encabezado de cualquier columna de la tabla, por ejemplo `fid` | clic con el botón **derecho** | un menú |
| 2 | menú | `Organize Columns` | una ventana con la lista de columnas, cada una con su marca |
| 3 | lista | quitar la marca de `order_1`, `label_1`, `note_1` y `comment_1` | |
| 4 | ventana | `OK` | esas cuatro columnas no se ven; en el fichero siguen estando |
| 5 | encabezado `order_2` | un clic | una flechita junto al encabezado; los números, de menor a mayor |
| 6 | barra de estado, abajo en la ventana principal, campo `Scale` | borrar el número, escribir `1:2500`, `Enter` | escala 1:2500 |
| 7 | panel `Layers` | activadas solo `ref_units` (la de más arriba), `s2_0410_10m`, `s2_0403_10m`, `s2_0410_tci` y `s2_0403_tci`; de las imágenes, arriba `s2_0410_10m`; EFFIS, los estratos de la muestra y `check_points`, desactivados | |

**Comprobación.** En la tabla se ven `fid`, `x_px`, `y_px`, `order_2`, `label_2`, `note_2` y `comment_2`, y ninguna columna con un 1 en el nombre.

### Paso 5. Etiquetamos un punto

**Para qué.** Esta es la segunda ronda en sí. Para cada punto, las mismas acciones, en orden, sin saltarse ninguna. Empezamos por la primera fila de la tabla.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | tabla, número gris de la fila, a la izquierda | clic | la fila resaltada; el cuadro, en el mapa, con contorno rojo |
| 2 | barra de botones de la tabla | `Pan map to the selected rows` | el cuadro en el centro del mapa, escala 1:2500 |
| 3 | mapa, con `s2_0410_10m` arriba | contar los píxeles pequeños oscuros, casi negros, dentro del contorno | un número del 0 al 4 |
| 4 | panel `Layers` | desmarcar `s2_0410_10m` | se ve `s2_0403_10m`: si lo oscuro ya era oscuro antes del incendio |
| 5 | si el color es dudoso: panel `Layers` | desmarcar `s2_0403_10m` | se ve `s2_0410_tci`; el carbón, negro parduzco |
| 6 | panel `Layers` | desmarcar `s2_0410_tci` | se ve `s2_0403_tci` |
| 7 | panel `Layers` | volver a marcar `s2_0410_tci`, `s2_0403_10m` y `s2_0410_10m` | arriba, otra vez `s2_0410_10m` |
| 8 | celda `label_2` de esta fila | clic y elegir la respuesta según la tabla de abajo | |
| 9 | celda `note_2` de esta fila | clic y elegir una línea | |
| 10 | celda `comment_2` | solo si hemos elegido `other, see comment`: doble clic, unas palabras en inglés, `Enter` | |
| 11 | tabla | el número de la fila siguiente, y otra vez desde el punto 2 | |

Cómo elegir la respuesta: la misma tabla que en la primera ronda, sin un solo cambio:

| Qué se ve | `label_2` | `note_2` |
|---|---|---|
| 3 o 4 píxeles pequeños oscuros el 10 de abril, que el 3 de abril estaban vivos (rojos) | `burnt` | `charred on most of the unit` |
| 1 de 4 oscuro y el resto vivo en las dos fechas; o 2 de 4, y se ve que lo quemado ocupa la mitad del cuadrado o menos | `unburnt` | `charred on half or less` |
| 2 de 4, y se ve que lo quemado ocupa más de la mitad del cuadrado | `burnt` | `charred on most of the unit` |
| nada ha cambiado entre las fechas | `unburnt` | `no change between dates` |
| roca clara o un camino en las dos fechas | `unburnt` | `rock or road` |
| oscuro en las dos fechas | `unburnt` | `dark on both dates (shadow or old burn)` |
| no se puede decidir (2 de 4 en el borde de la quema; roca o sombra mezcladas con lo quemado) | `unclear` | la línea que mejor describe el cuadrado; en el borde de la quema, `edge, cannot decide` |

Cada 25 puntos pulsamos `Save edits` en la barra de la tabla. Cada 30–40 minutos, una pausa, aunque no estemos cansados.

### Paso 6. Comprobamos que la segunda ronda está completa

**Para qué.** Una etiqueta que falte estropeará la comparación. Hay que encontrarla antes de comparar.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | barra de botones de la tabla | `Save edits` | |
| 2 | menú `Layer` | `Toggle Editing` | la marca se ha quitado: modo de edición desactivado |
| 3 | barra de botones de la tabla | `Open Field Calculator`, sin marcar nada | |
| 4 | cuadro de la expresión | `count("label_2")` | `Preview`: `225` |
| 5 | cuadro de la expresión | `count("fid", filter:="label_2" = 'burnt')` | un número: apuntarlo en un papel |
| 6 | cuadro de la expresión | `count("fid", filter:="label_2" = 'unburnt')` | un número: apuntarlo |
| 7 | cuadro de la expresión | `count("fid", filter:="label_2" = 'unclear')` | un número: apuntarlo; los tres números suman 225 |
| 8 | ventana | `Cancel` | |

Si en la fila 4 sale menos de 225: hacemos clic en el encabezado `label_2`, y las filas vacías se juntarán arriba o abajo de la tabla; activamos la edición y las etiquetamos según el paso 5.

### Paso 7. La tabla de concordancia

**Para qué.** La segunda ronda está terminada y guardada. Ahora ya podemos abrir la primera y comparar.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | encabezado de cualquier columna | botón derecho → `Organize Columns` | la ventana con la lista de columnas |
| 2 | lista | marcar `label_1`, `note_1` y `comment_1` → `OK` | las dos rondas se ven una al lado de la otra |
| 3 | menú `Processing` | `Toolbox` | a la derecha, el panel `Processing Toolbox` |
| 4 | cuadro de búsqueda, arriba en el panel | escribir `statistics by categories` | |
| 5 | grupo `Vector analysis` | doble clic en `Statistics by categories` | la ventana de la herramienta |
| 6 | `Input layer` | elegir `ref_units` | |
| 7 | `Field to calculate statistics on` | dejarlo vacío | la herramienta solo cuenta los puntos |
| 8 | `Field(s) with categories` | botón `…` a la derecha | una lista de campos con casillas |
| 9 | lista de campos | marcar `label_1` y `label_2` → `OK` | dos campos elegidos |
| 10 | `Statistics by category` | dejar `[Create temporary layer]` | |
| 11 | ventana | `Run`; cuando la barra de abajo llegue al final, `Close` | en `Layers`, una capa nueva, `Statistics by category` |
| 12 | panel `Layers` | botón derecho en `Statistics by category` → `Open Attribute Table` | una tabla con las columnas `label_1`, `label_2` y `count` |
| 13 | esa tabla, barra de botones | `Open Field Calculator`, sin marcar nada | |
| 14 | cuadro de la expresión | `sum("count")` | `Preview`: `225` |
| 15 | ventana | `Cancel` | |

**Lo pasamos a papel.** Dibujamos la tabla vacía de tres por tres del apartado «Cómo comparar las dos rondas». Cada fila de `Statistics by category` va a su casilla: la fila de la tabla de papel, según `label_1`; la columna, según `label_2`. Los pares que no aparecen en el resultado no se han dado ni una vez: en sus casillas escribimos 0.

| N.º | Qué calcular | Cómo |
|---|---|---|
| 16 | número de puntos coincidentes | sumar las tres casillas de la diagonal |
| 17 | concordancia entre rondas, % | coincidentes / 225 × 100 con la calculadora; por ejemplo, 210 / 225 × 100 = 93,3 % |
| 18 | número de desacuerdos | 225 − coincidentes |

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 19 | ventana de la tabla `Statistics by category` | cerrarla | |
| 20 | panel `Layers` | botón derecho en `Statistics by category` → `Remove Layer…` → `OK` | la capa ya no está |

**Comprobación.** La suma de las nueve casillas es 225. La suma de cada fila de la tabla de papel es igual al número de puntos con esa respuesta en la primera ronda (en nuestro caso, 109, 110 y 6), y la suma de cada columna, al número del paso 6.

En nuestro caso, la herramienta ha dado cuatro filas (figura 2): `burnt` — `burnt`, 109; `unburnt` — `unburnt`, 110; `unclear` — `burnt`, 1; `unclear` — `unclear`, 5. Los otros cinco pares no se han dado ni una vez. La diagonal: 109 + 110 + 5 = 224. La concordancia: 224 / 225 × 100 = 99,6 %. Hay un solo desacuerdo.

![Figura 2. La tabla Statistics by category: cuatro filas, burnt/burnt 109, unburnt/unburnt 110, unclear/burnt 1 y unclear/unclear 5](../../images/ch05-04-agreement-table.jpg)

*Figura 2. Los pares de respuestas de las dos rondas y su número. Captura de pantalla de la autora, QGIS.*

### Paso 8. La etiqueta final donde las rondas coinciden

**Para qué.** Donde las dos rondas dieron la misma respuesta, esa es la final. Donde no coinciden, dejamos vacía la celda final: la rellenará la tercera revisión.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Layer` | `Toggle Editing` | modo de edición activado |
| 2 | tabla `ref_units`, barra de botones | `Deselect all` | no hay filas seleccionadas |
| 3 | barra de botones | `Open Field Calculator` | |
| 4 | ventana | `Only update … selected feature(s)`, sin marcar; marcar `Create a new field` | |
| 5 | `Output field name` / `Output field type` | `label_final` / `Text (string)` | |
| 6 | cuadro de la expresión | `if("label_1" = "label_2", "label_1", NULL)` | `Preview`: una palabra o `NULL` |
| 7 | ventana | `OK` | la columna `label_final` |
| 8 | barra de botones | `Open Field Calculator`; `Only update … selected feature(s)`, sin marcar; `Create a new field` | |
| 9 | `Output field name` / `Output field type` | `note_final` / `Text (string)` | |
| 10 | cuadro de la expresión | `if("label_1" = "label_2", "note_2", NULL)` | |
| 11 | ventana | `OK` | la columna `note_final` |
| 12 | barra de botones | `Open Field Calculator`; `Only update … selected feature(s)`, sin marcar; `Create a new field` | |
| 13 | `Output field name` / `Output field type` / expresión | `comment_final` / `Text (string)` / `NULL` | |
| 14 | ventana | `OK` | la columna `comment_final`, vacía |
| 15 | barra de botones | `Save edits` | |

![Figura 3. La ventana Field Calculator de la capa ref_units: la casilla Only update 0 selected feature(s) en gris, Create a new field marcada, Output field name note_final, tipo Text (string), expresión if("label_1" = "label_2", "note_2", NULL); Preview: 'charred on most of the unit'](../../images/ch05-04-final-expression.jpg)

*Figura 3. La línea final de «qué se ve», según una condición: no hay filas seleccionadas, y la columna se rellena en las 225 filas. Captura de pantalla de la autora, QGIS.*

¿Cómo se lee `if("label_1" = "label_2", "label_1", NULL)`? La función `if` tiene tres partes separadas por comas: la condición, qué poner si la condición se cumple y qué poner si no. La condición es que las etiquetas de las dos rondas sean iguales. Si lo son, en la celda va el valor de la columna `label_1` (que es el mismo que el de `label_2`). Si no, `NULL`, una celda vacía.

Los nombres de las columnas van entre comillas **dobles**. Entre comillas simples, QGIS entiende un texto normal: `'label_1'` es simplemente la palabra label_1, no el contenido de la columna.

La línea de `note_final` la tomamos de la segunda ronda: donde las etiquetas coinciden, es la descripción más reciente de lo que se ve.

Comprobamos una fila a mano: buscamos una fila en la que `label_1` y `label_2` sean iguales, y en `label_final` está la misma palabra; y una fila en la que sean distintas, y `label_final` está vacía.

**Listas para las columnas finales.**

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 16 | panel `Layers` | doble clic en `ref_units` → `Attributes Form` | |
| 17 | `Fields` | clic en `label_final`; `Widget Type`, `Value Map` | una tabla `Value` / `Description` vacía |
| 18 | tabla | tres filas: `burnt`, `unburnt`, `unclear`; en cada una, `Value` y `Description` iguales (doble clic, la palabra, `Tab`, la palabra, `Enter`) | tres filas rellenas |
| 19 | parte de abajo de la ventana | `Apply` | |
| 20 | `Fields` | clic en `note_final`; `Widget Type`, `Value Map` | |
| 21 | tabla | las siete filas de la lista del paso 3, con `Value` y `Description` iguales | siete filas rellenas |
| 22 | parte de abajo de la ventana | `Apply` y después `OK` | la ventana se ha cerrado |

**Comprobación.**

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 23 | barra de botones de la tabla | `Open Field Calculator`, sin marcar nada | |
| 24 | cuadro de la expresión | `count("label_final")` | exactamente el número de puntos coincidentes del paso 7 |
| 25 | ventana | `Cancel` | |

Dos caminos distintos, la tabla de concordancia y la expresión `if`, han dado el mismo número.

### Paso 9. La tercera revisión

**Para qué.** Los puntos dudosos los decidimos de nuevo, con la misma regla, sin ver ninguna de las respuestas anteriores.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | encabezado de cualquier columna | botón derecho → `Organize Columns` | |
| 2 | lista | quitar la marca de `label_1`, `note_1`, `comment_1`, `label_2`, `note_2` y `comment_2` → `OK` | no se ven las respuestas de ninguna de las dos rondas |
| 3 | encabezado `label_final` | clic | las celdas vacías, los puntos dudosos, se han juntado arriba o abajo |
| 4 | número gris de la primera fila con `label_final` vacío | clic | el cuadro, con contorno rojo |
| 5 | barra de botones de la tabla | `Pan map to the selected rows` | el cuadro en el centro del mapa |
| 6 | campo `Scale` | `1:10000`, `Enter` | se ve el entorno: el borde de la zona quemada, caminos, roca, sombra |
| 7 | campo `Scale` | `1:2500`, `Enter` | otra vez de cerca |
| 8 | mapa, con `s2_0410_10m` arriba | contar los píxeles pequeños oscuros dentro del contorno | un número del 0 al 4 |
| 9 | panel `Layers` | desmarcar `s2_0410_10m` | se ve `s2_0403_10m` |
| 10 | panel `Layers` | desmarcar `s2_0403_10m` | se ve `s2_0410_tci` |
| 11 | panel `Layers` | desmarcar `s2_0410_tci` | se ve `s2_0403_tci` |
| 12 | panel `Layers` | volver a marcar `s2_0410_tci`, `s2_0403_10m` y `s2_0410_10m` | arriba, `s2_0410_10m` |
| 13 | celda `label_final` | elegir la respuesta según la tabla del paso 5; si no se puede decidir, `unclear` | |
| 14 | celda `note_final` | elegir la línea que mejor describa lo que se ve | |
| 15 | celda `comment_final` | solo si `other, see comment`: unas palabras, `Enter` | |
| 16 | tabla | la siguiente fila con `label_final` vacío, y otra vez desde el punto 4 | |
| 17 | barra de botones | cuando se acaben los dudosos, `Save edits` | |

### Paso 10. Comprobamos el resultado

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | barra de botones de la tabla | `Open Field Calculator`, sin marcar nada | |
| 2 | cuadro de la expresión | `count("label_final")` | `225` |
| 3 | cuadro de la expresión | `count("fid", filter:="label_final" = 'burnt')` | un número: apuntarlo |
| 4 | cuadro de la expresión | `count("fid", filter:="label_final" = 'unburnt')` | un número: apuntarlo |
| 5 | cuadro de la expresión | `count("fid", filter:="label_final" = 'unclear')` | un número: apuntarlo; los tres números suman 225 |
| 6 | cuadro de la expresión | `count("fid", filter:="label_1" <> "label_2" and "label_final" = 'unclear')` | cuántos puntos dudosos han quedado como dudosos: apuntarlo |
| 7 | ventana | `Cancel` | |
| 8 | encabezado de cualquier columna | botón derecho → `Organize Columns` → botón `Show All` → `OK` | se ven todas las columnas |
| 9 | barra de botones | `Save edits` | |
| 10 | menú `Layer` | `Toggle Editing` | modo de edición desactivado |

**Comprobación.** 225 etiquetas finales. Cerramos la tabla y la volvemos a abrir: todo sigue en su sitio.

En la figura 4 está toda la tabla antes de la tercera revisión, ordenada por `order_2` de mayor a menor. En la primera fila, el único punto dudoso: en la primera ronda, `unclear` y `rock or road`; en la segunda, `burnt`. La captura se hizo antes de la tercera revisión, así que su `label_final` todavía está vacío; después de la tercera revisión se quedó en `unclear`.

![Figura 4. La tabla ref_units con todas las columnas: order_1, label_1, note_1, comment_1, order_2, label_2, note_2, comment_2, label_final, note_final, comment_final; en la primera fila, label_1 unclear, label_2 burnt y label_final vacío](../../images/ch05-04-two-rounds-table.jpg)

*Figura 4. Las dos rondas y las etiquetas finales en una misma tabla. Captura de pantalla de la autora, QGIS.*

### Paso 11. Guardamos la clave de corrección

**Para qué.** Las etiquetas finales son la clave de corrección, que no debe cambiar después de que exista el mapa. La guardamos en un fichero aparte, con la fecha.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | barra de botones de la tabla `ref_units` | `Deselect all` | no hay filas seleccionadas |
| 2 | panel `Layers` | botón derecho en `ref_units` → `Export` → `Save Features As…` | la ventana para guardar |
| 3 | `Format` | `Comma Separated Value [CSV]` | |
| 4 | `File name` | botón `…` → carpeta `bustantigo/work/` → nombre `reference_labels_<date>` (en lugar de `<date>`, la fecha en que empezamos la segunda ronda, por ejemplo `2026-12-21`) → `Save` | la ruta, en el campo `File name` |
| 5 | `Encoding` | `UTF-8` | |
| 6 | `Save only selected features` | casilla **sin marcar** | |
| 7 | `Select fields to export and their export options` | desplegar; todos los campos marcados | |
| 8 | `Replace all selected raw field values by displayed values` | casilla sin marcar | |
| 9 | `Add saved file to map` | casilla marcada | |
| 10 | ventana | `OK` | en `Layers`, una capa nueva, `reference_labels_<date>` |
| 11 | panel `Layers` | botón derecho en `reference_labels_<date>` → `Open Attribute Table` | en el título, `Features Total: 225`; columnas desde `fid` hasta `comment_final` |
| 12 | ventana de la tabla | cerrarla | |
| 13 | panel `Layers` | botón derecho en `reference_labels_<date>` → `Remove Layer…` → `OK` | la capa se ha quitado; el fichero sigue en la carpeta `work/` |

En la investigación de verdad, este fichero va el mismo día al historial de versiones del proyecto, antes de la primera lección con índices. La fecha de registro demuestra que la clave de corrección estaba puesta antes que el mapa.

### Paso 12. Lo apuntamos en el diario

Abrimos `bustantigo/log.txt` y añadimos, debajo de la anotación de la primera ronda, la fecha y los números de los pasos 6, 7, 9 y 10:

```
- round 2 (<date>): 225 of 225 units labelled; new random order, seed 9100000 + 13 x unit id; round 1 hidden; same rule and lists; burnt …, unburnt …, unclear …
- agreement of rounds 1 and 2: … of 225 (… %); disagreements …
- third look (<date>): … units, both rounds hidden; still unclear …
- final labels: burnt …, unburnt …, unclear …
- source of every label: as in the entry above; dates: round 1 <date>, round 2 <date>
- file: work/reference_labels_<date>.csv (225 rows); no burn index or burn map of 2026 exists
```

## Qué ha salido y qué significa

Cada uno de los 225 puntos de comprobación tiene ya dos etiquetas y una final. En la segunda ronda salieron 110 `burnt`, 110 `unburnt` y 5 `unclear`. Las rondas han coincidido en 224 puntos de 225: una concordancia del 99,6 %.

El único desacuerdo es un punto que el primer día llamamos dudoso (una mancha clara de roca o de camino en el cuadro) y el segundo, zona quemada. Es justo el caso que esperábamos: un cuadro mezclado, en el que la decisión depende de cómo se cuenten los píxeles claros. [NOTA: más arriba se dice que esperábamos los desacuerdos sobre todo en el borde de la zona quemada, y más abajo, que este punto no está en el límite entre la zona quemada y la ladera viva; «justo el caso que esperábamos» quizá deba matizarse: es un cuadro mezclado, pero de roca o camino, no de borde] La tercera revisión, con las respuestas escondidas, no pudo resolverlo, y se quedó en `unclear`. Las etiquetas finales: 109 `burnt`, 110 `unburnt` y 6 `unclear`.

¿Por qué es tan alta la concordancia? Porque en estas imágenes todo se ve con claridad. La diferencia entre «antes» y «después» es fácil de distinguir: el 3 de abril, en el sitio de la zona quemada, hay una ladera viva rojo parduzca; el 10 de abril, una mancha oscura, casi negra. Y se ve con la misma claridad dónde ardió y dónde no: el borde de la zona quemada es nítido, y la mayoría de los puntos están o dentro de la mancha o en la ladera viva. A la vista casi no le queda nada que discutir, y por eso las dos rondas casi no difieren. El único punto dudoso es uno con roca o camino en el cuadro, no con el límite entre la zona quemada y la ladera viva.

Conviene entender qué número es este. Es la concordancia de una persona consigo misma (*intra-rater agreement*): los mismos ojos, la misma imagen, un día después. Habla de constancia, no de acierto, y no se puede poner al lado del 30 % de desacuerdo de Powell y sus coautores: allí discutían cinco personas distintas, y ni siquiera las dos que más coincidían llegaron al 90 % de las muestras [2]. La concordancia entre personas distintas (*inter-rater agreement*) suele ser más baja, pero en nuestro estudio etiqueta una sola persona, y así lo escribimos junto al número.

Qué significa esto para la investigación. La clave de corrección está lista y guardada antes de cualquier mapa. Cuando existan los mapas dNBR y RBR, los compararemos con `label_final` y calcularemos la exactitud del usuario y la exactitud del productor para la clase «zona quemada». Los puntos dudosos los contaremos dos veces —una como zona quemada y otra como no quemada— y publicaremos los dos resultados.

La concordancia entre rondas también la publicaremos, junto a la exactitud del mapa. Muestra cuánto tiembla nuestra clave de corrección: la exactitud del mapa no se puede conocer con más precisión que la constancia de la propia clave.

Límites. Las dos rondas miden la constancia, no si tenemos razón. Y la verdad sigue saliendo del mismo satélite que el mapa: mediremos la concordancia del mapa con una vista atenta sobre las mismas imágenes, no una exactitud independiente.

## Tres preguntas

1. En la segunda ronda ha quedado claro que en la primera un punto estaba mal etiquetado. ¿Corregimos `label_1`?

   :::{dropdown} Respuesta
   No. La etiqueta de la primera ronda es el registro de una medición de la constancia. Si la reescribimos, la concordancia entre rondas saldrá más alta que la real. El error lo corrige la etiqueta final: las rondas no coinciden, y la tercera revisión decide de nuevo.
   :::

2. Las rondas han coincidido en los 225 puntos. ¿Significa eso que las etiquetas son correctas?

   :::{dropdown} Respuesta
   No. Significa que somos constantes. Si las dos veces tomamos una sombra por zona quemada, las rondas coincidirán y las dos estarán equivocadas. Si tenemos razón solo lo comprueba una fuente más exacta, y la nuestra sale del mismo satélite.
   :::

3. ¿Por qué en la tercera revisión escondemos las dos respuestas anteriores?

   :::{dropdown} Respuesta
   Para que la tercera revisión sea una decisión nueva con la regla, y no una elección entre dos respuestas ya hechas. Viendo las dos, tendemos a elegir la que nos parece más familiar, no la que se ve en el cuadro.
   :::

## Por qué podemos fiarnos

- **Una sola regla para las dos rondas.** Las mismas palabras, las mismas listas, la misma tabla «qué se ve — qué etiqueta».
- **La segunda ronda es a ciegas.** Las columnas de la primera ronda están escondidas, el orden es nuevo y el día, otro.
- **El orden se puede repetir.** La semilla de la segunda ronda está apuntada de antemano; `count_distinct("order_2")` ha mostrado 225 números distintos.
- **Las cuentas cuadran.** Cada ronda tiene 225 etiquetas; la suma de la tabla de concordancia es 225; el número de etiquetas finales donde las rondas coinciden es igual a la diagonal de la tabla de concordancia: dos caminos distintos, el mismo número.
- **Los puntos dudosos se han resuelto a ciegas**, con la misma regla, y no eligiendo entre las respuestas anteriores.
- **La clave de corrección está guardada antes que el mapa**, en un fichero aparte con la fecha.
- **Qué no se ha comprobado.** Si las etiquetas son correctas: la verdad sale del mismo satélite que el mapa.

## Dato curioso

En el estudio de Powell y sus coautores en la Amazonia, dos especialistas coincidían en las etiquetas de bosque primario en más del 90 % de los casos, y en las de bosque secundario, de media, en menos de la mitad [2]. El bosque primario no se confunde con nada. El bosque secundario está entre el pasto y el bosque viejo, y dónde empieza lo ve cada uno a su manera. Con la zona quemada pasa lo mismo: el centro de la zona quemada no admite discusión, y su borde es una franja de transición en la que uno discute incluso consigo mismo.

## Trucos de programador

- **`Organize Columns`** esconde columnas en la tabla sin borrarlas del fichero. El botón `Show All` de esa misma ventana lo devuelve todo de un solo gesto.
- **`Statistics by categories`**, sin campo para la estadística, simplemente cuenta cuántas veces aparece cada combinación de valores en las columnas elegidas. Es una tabla de concordancia en una sola ejecución.
- **`if(condition, value_if_true, value_if_false)`** en la calculadora de campos rellena una columna según una condición: una línea de expresión en lugar de editar cientos de celdas.

## Términos nuevos

| Término | Qué es |
|---|---|
| concordancia entre rondas (agreement between rounds) | la proporción de puntos en los que las etiquetas de las dos rondas coinciden |
| concordancia consigo mismo (intra-rater agreement) | la coincidencia de las etiquetas de una misma persona en dos días distintos; habla de constancia, no de acierto, y suele ser más alta que la concordancia entre personas distintas (inter-rater agreement) |
| tabla de concordancia (cross-tabulation) | una tabla cuyas filas son las respuestas de la primera ronda y cuyas columnas son las de la segunda; en las casillas, el número de puntos con ese par; las coincidencias están en la diagonal |
| tercera revisión (adjudication) | una decisión nueva sobre un punto dudoso, con la misma regla y con las respuestas anteriores escondidas |
| etiqueta final (final label) | la etiqueta del punto con la que se comprueba el mapa: la respuesta común de las dos rondas o la respuesta de la tercera revisión |

## Errores posibles

- **`Open Field Calculator` no deja crear una columna.** No está activado el modo de edición: menú `Layer` → `Toggle Editing`.
- **La columna nueva está rellena solo en una fila, y en las demás pone `NULL`.** Al abrir la calculadora había una fila seleccionada y estaba marcada `Only update 1 selected feature(s)`. Pulsen `Deselect all`, abran otra vez `Open Field Calculator`, marquen `Update existing field`, elijan esa columna, la misma expresión y `OK`. Con la misma semilla, `rand` da los mismos números, así que la fila que ya estaba rellena no cambiará.
- **En la celda `label_2` no hay lista.** `Value Map` está configurado para otro campo, o no se ha pulsado `Apply`. Abran `Attributes Form` y revisen `label_2`.
- **En `Statistics by category` hay filas con `label_2` vacío.** En la segunda ronda faltan puntos. Vuelvan al paso 6.
- **`label_final` está vacío en todas partes o tiene en todas partes la misma palabra, `label_1`.** En la expresión `if`, los nombres de las columnas están entre comillas simples. Hacen falta dobles: `"label_1"`, `"label_2"`.
- **El fichero CSV tiene una sola fila.** Estaba marcada `Save only selected features`, y en la tabla había una fila seleccionada. Pulsen `Deselect all`, quiten la marca y vuelvan a guardar.
- **En la segunda ronda se ven las columnas de la primera.** Abran `Organize Columns` y quiten la marca de las columnas con un 1 en el nombre.

## Ejercicio

Un día después del primer etiquetado de los puntos alrededor de su incendio, etiquétenlos por segunda vez: en un nuevo orden aleatorio, con la primera ronda escondida. Hagan la tabla de concordancia, pongan las etiquetas finales y resuelvan los puntos dudosos con una tercera revisión.

:::{dropdown} Respuesta
La señal de que ha salido bien es que cada punto tiene tres etiquetas (las dos rondas y la final), que la suma de la tabla de concordancia es igual al número de puntos y que el número de etiquetas finales donde las rondas coinciden es igual a la suma de la diagonal. Miren dónde están los desacuerdos: si están sobre todo en el borde de la zona quemada, el etiquetado funciona como debe; si están en medio de la zona quemada o lejos de ella, vuelvan a leer su regla.
:::

## Lo que ya sabemos hacer

- Etiquetar por segunda vez a ciegas: un nuevo orden repetible y las respuestas de la primera ronda escondidas.
- Construir la tabla de concordancia de dos rondas con una sola ejecución de `Statistics by categories` y calcular la proporción de coincidencias.
- Rellenar una columna según una condición con la función `if` de la calculadora de campos.
- Resolver los puntos dudosos con una tercera revisión, con la misma regla.
- Guardar la clave de corrección en un fichero aparte antes de cualquier mapa.

## Qué hemos guardado

- `bustantigo/work/ref_units.gpkg`: 225 cuadros con las etiquetas de la primera y la segunda ronda y la etiqueta final;
- `bustantigo/work/reference_labels_<date>.csv`: la clave de corrección del mapa de la zona quemada, 225 filas;
- `bustantigo/log.txt`: las anotaciones sobre la segunda ronda, la concordancia, la tercera revisión y el resultado final.

## Fuentes

Lectura de apoyo: QGIS Documentation. User Manual: Working with the Attribute Table; Vector analysis → Statistics by categories. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectoranalysis.html> — consultado el 21 de diciembre de 2026.

1. Repositorio del proyecto: protocolo de comprobación del mapa de la zona quemada, `research/validation-protocol.md`, apartados 4 y 5; fichero de decisiones `research/decisions.md`, anotación del 20 de diciembre de 2026 (por la tarde).
2. Powell R.L., Matzke N., de Souza C. Jr., Clark M., Numata I., Hess L.L., Roberts D.A. 2004. Sources of error in accuracy assessment of thematic land-cover maps in the Brazilian Amazon. *Remote Sensing of Environment* 90(2): 221–234. DOI 10.1016/j.rse.2003.12.007. Copia abierta: <https://phylo.wdfiles.com/local--files/nicholas-j-matzke/Powell_etal_2004_RSE_error_land-cover_maps_Amazonia.pdf>
3. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tesela T29TPJ: productos del 3 de abril de 2026 (Sentinel-2B) y del 10 de abril de 2026 (Sentinel-2A). Contains modified Copernicus Sentinel data (2026).
