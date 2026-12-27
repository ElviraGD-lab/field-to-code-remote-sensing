---
title: "5.2 La muestra para la comprobación"
---

> **Ruta de la investigación.** Etapa 5 de 8: comprobación del método. La regla con la que aceptaremos el mapa de la zona quemada está apuntada. Hoy elegimos los sitios en los que conoceremos la verdad: puntos aleatorios dentro del área de comprobación. Hay que elegirlos antes de que exista el mapa.

## Dónde estamos

Tenemos un área de comprobación, el perímetro de EFFIS y un kilómetro alrededor, y un criterio: la exactitud del usuario y la exactitud del productor para la zona quemada, cada una de al menos el 85 %. Para calcular esos números con el mapa real, hacen falta datos de referencia: sitios en los que decidiremos nosotros mismos, a ojo, si ardieron o no.

Mirar todos los píxeles del área no es posible: son más de cincuenta mil. Así que miramos una parte. Y enseguida aparece la pregunta principal: qué parte, y quién la elige.

La pregunta de hoy: **¿cuántos puntos hacen falta y cómo repartirlos para que la comprobación sea honesta?**

## Qué tendremos al final

- Tres capas del área de comprobación: `strat_inside`, `strat_edge` y `strat_outside`.
- El cálculo de cuántos puntos hacen falta, hecho con nuestras propias manos.
- El fichero `work/check_points.gpkg`: 225 puntos aleatorios, 75 en cada estrato, con el centro de su píxel.
- Saber repartir puntos aleatorios por estratos y explicar por qué los elige el azar y no nosotros.

## Preparación

- QGIS con el proyecto `bustantigo.qgz`, que tiene las capas `effis_294223` y `check_area_1km`.
- La misma configuración de medidas: elipsoide `WGS 84`, superficie en hectáreas.
- Una calculadora.

## Investigación

**Para qué lo necesita el proyecto.** Con estos puntos decidiremos si nos fiamos del método. Y saber comprobar un mapa con honestidad nos hará falta también para el calendario del fuego. Si los puntos están elegidos de forma deshonesta, la respuesta será deshonesta, por muy cuidadosos que seamos al calcular.

**Qué se sabe ya.** La comprobación de mapas tiene tres reglas sencillas [1].

1. **Los puntos los elige el azar.** Si los ponemos nosotros, la mano se irá a donde todo está claro: al centro de la zona quemada y lejos de ella. Los sitios difíciles del borde se quedarán sin comprobar, y el mapa parecerá mejor de lo que es.
2. **El área se divide en estratos.** Un estrato es una parte del área en la que esperamos más o menos lo mismo. En cada estrato se lanzan sus propios puntos. Así, los sitios poco frecuentes, pero importantes, reciben suficientes puntos.
3. **El número de puntos se calcula de antemano**, a partir de lo precisa que necesitamos que sea la respuesta.

La palabra «estrato» no tiene aquí nada que ver con una capa de QGIS: es una parte del área. En inglés se dice *stratum*, y el muestreo por estratos, *stratified sampling*.

**Nuestros tres estratos** están escritos en el protocolo de comprobación [2]. Se construyen a partir del perímetro de EFFIS. Esto es importante: el perímetro no lo hemos hecho nosotros ni está hecho con nuestro mapa, así que los estratos no favorecen al método.

- **dentro**: a más de 60 m del borde del perímetro, hacia dentro. Aquí casi seguro hay zona quemada;
- **borde**: una franja de 60 m a cada lado del perímetro, tres píxeles a cada lado. Aquí no sabemos qué veremos;
- **fuera**: todo lo demás, hasta el límite del área. Aquí casi seguro no hay zona quemada.

¿Por qué el borde aparte? Recordemos el experimento mental con los dos mapas: los dos se equivocaban justo en el borde. El borde ocupa una parte pequeña del área. Si lanzáramos los puntos sobre toda el área sin estratos, en el borde caerían solo unos pocos, y no sabríamos nada de los errores del borde.

**Opciones para repartir los puntos.**

1. **Al azar en toda el área, sin estratos.** Es sencillo. Su punto débil: casi todos los puntos caerán en sitios fáciles.
2. **En una cuadrícula con paso fijo.** Una cobertura regular. Su punto débil: la cuadrícula puede coincidir con el dibujo de la ladera, por ejemplo con las lomas, y otra vez habría pocos puntos en el borde.
3. **Al azar dentro de cada estrato.** Cada estrato recibe su propio número de puntos, y el sitio dentro del estrato lo elige el azar.

**Nuestra elección y por qué.** La tercera opción. Está escrita en el protocolo desde antes de la muestra [2], y es la única que da al borde tanta atención como al centro.

**Cuántos puntos. Primero, sin fórmulas.** Imaginemos que revisamos un saco de manzanas para saber cuántas están podridas. Si el saco acaba de llegar de la huerta y todas las manzanas parecen iguales, basta con sacar unas pocas para ver que casi todas están bien. Pero si el saco es variado, mitad buenas y mitad malas, con unas pocas manzanas es fácil equivocarse: sacamos tres buenas seguidas y creemos que todo el saco está bien. Un saco variado necesita más pruebas.

Con nuestros estratos pasa lo mismo:

- **dentro**, el saco es casi de un solo color: esperamos que, de cada 100 píxeles, unos 95 hayan ardido. No hacen falta muchos puntos;
- **fuera**, también casi de un solo color: unos 98 de cada 100 no ardieron;
- **el borde** es variado: más o menos mitad y mitad. Aquí es donde hacen falta más pruebas.

Y hay otro lado: un estrato grande pesa más en la respuesta general que uno pequeño, sencillamente porque ocupa más sitio.

**Ahora, lo mismo con números.** La variabilidad de un estrato se mide con un solo número. En la regla de Olofsson y sus coautores entra la exactitud esperada en el estrato: qué proporción de los sitios del estrato nombrará bien el mapa [1]. El mapa todavía no existe, así que la exactitud la suponemos. Un buen mapa llamará quemado al centro de la zona quemada y no quemado a la tierra de alrededor. Se equivocará donde la tierra no es como la mayor parte del estrato: en un islote sin quemar dentro de la zona quemada o en una quema antigua ajena fuera. Es decir, la exactitud esperada en un estrato es igual a la proporción de su clase principal. La llamamos *p*. Dentro, es la proporción esperada de zona quemada, 0,95. En el borde, donde la mitad ardió y la mitad no, de verdad no sabemos qué dirá el mapa, y tomamos el número más prudente: 0,5. La variabilidad es la raíz cuadrada de *p* × (1 − *p*). Lo comprobamos en tres casos; con la calculadora es fácil:

- *p* = 0,5: 0,5 × 0,5 = 0,25, raíz, **0,5**. La mayor variabilidad posible;
- *p* = 0,95: 0,95 × 0,05 = 0,0475, raíz, **0,218**;
- *p* = 0,98: 0,98 × 0,02 = 0,0196, raíz, **0,140**.

Cuanto más se acerca un estrato a «todo igual», más pequeño es el número. Es el saco de manzanas, escrito con una cifra.

Después viene la regla del trabajo de Olofsson y sus coautores [1], en cuatro operaciones:

1. Multiplicamos la variabilidad de cada estrato por la proporción de la superficie del área que ocupa ese estrato. Así, un estrato grande pesa más que uno pequeño.
2. Sumamos los tres productos.
3. Dividimos la suma entre el error estándar que estamos dispuestos a aceptar.
4. Elevamos el resultado al cuadrado. Ese es el número de puntos.

¿Por qué al cuadrado? La precisión crece más despacio que el número de pruebas. Para equivocarnos la mitad, no hacen falta el doble de pruebas, sino el cuádruple. El cuadrado de la regla refleja ese precio.

El error estándar está escrito en el protocolo: 0,02 [2]. ¿Qué significa? Imaginemos que lanzamos los puntos muchas veces de nuevo y cada vez calculamos la exactitud global. Las respuestas se diferenciarían un poco entre sí y de la verdad. El error estándar es cuánto se aparta normalmente una de esas respuestas de la verdad: en nuestro caso, unos dos puntos porcentuales. Y con una probabilidad del 95 %, no más de dos errores estándar, es decir, cuatro puntos.

Ahí mismo está el límite inferior: al menos 75 puntos en cada estrato. ¿Para qué, si la regla ya calcula el número de puntos? La regla calcula la exactitud global, pero decidimos por la exactitud de la clase «zona quemada», y esa la regla no la calculaba. El mapa se equivocará sobre todo en el borde estrecho. Si repartiéramos los puntos según la superficie de los estratos, al borde le tocarían muy pocos: ocupa menos de una décima parte del área. Con unos pocos puntos no se entiende cómo se equivoca el mapa allí donde más se equivoca. Por eso, al menos 75 en cada estrato.

Las proporciones esperadas, 0,95, 0,5 y 0,98, las fijamos ahora, antes de los puntos. Son suposiciones nuestras, no mediciones. De ellas depende solo el número de puntos, no la respuesta: la verdad de cada punto la veremos después nosotros mismos.

**Qué nos puede engañar.**

- **Dos puntos en el mismo píxel.** Lo que comprobamos son píxeles de 20 m, no puntos. Para que dos lanzamientos no caigan en el mismo píxel, fijamos una distancia mínima entre puntos de 30 m: es más que la diagonal del píxel, 28,3 m.
- **Los puntos no se pueden volver a lanzar.** Si el reparto no nos gusta y lanzamos otra vez, la muestra deja de ser aleatoria. Por eso apuntamos el número con el que empieza la serie de números aleatorios. Se llama semilla (*seed*). Con el mismo número, el reparto se repite para cualquiera que quiera comprobarnos.

## Cómo se hace

### Paso 1. El estrato «dentro»

**Para qué.** Separarnos 60 m hacia dentro del borde del perímetro.

**Data:** `effis_294223`, `EPSG:32629`; ancho de la franja, −60 m [2].

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Buffer` | la ventana `Buffer` |
| 2 | `Input layer` | `effis_294223` | |
| 3 | `Distance` | `-60`, unidades `meters` | |
| 4 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2` | |
| 5 | `Dissolve result` | sin marcar | |
| 6 | `Buffered` → `…` → `Save to File…` | carpeta `bustantigo/work/`, nombre `strat_inside`, tipo `GPKG files (*.gpkg)` | |
| 7 | `Run` y después `Close` | — | la capa `strat_inside` |

**Comprobación.** `strat_inside` está dentro del perímetro y se separa de su borde.

### Paso 2. El perímetro con 60 m de margen

**Para qué.** Una capa auxiliar: el perímetro ampliado 60 m. De ella sacaremos el «borde» y el «fuera».

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Buffer` | la ventana `Buffer` |
| 2 | `Input layer` | `effis_294223` | |
| 3 | `Distance` | `60`, unidades `meters` | |
| 4 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2` | |
| 5 | `Dissolve result` | sin marcar | |
| 6 | `Buffered` | dejar `[Create temporary layer]` | |
| 7 | `Run` y después `Close` | — | la capa `Buffered` |
| 8 | botón derecho en `Buffered` → `Rename Layer` | `effis_plus60` y después `Return` (`Enter`) | la capa `effis_plus60` |

### Paso 3. El estrato «borde»

**Para qué.** El borde es el perímetro ampliado sin su centro. La herramienta `Difference` quita de la primera capa todo lo que cubre la segunda. Ya la usamos cuando buscamos el último incendio.

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, campo de búsqueda | `Difference`; doble clic bajo `Vector overlay` | la ventana `Difference` |
| 2 | `Input layer` | `effis_plus60` | |
| 3 | `Overlay layer` | `strat_inside` | |
| 4 | `Difference` → `…` → `Save to File…` | carpeta `bustantigo/work/`, nombre `strat_edge`, tipo `GPKG files (*.gpkg)` | |
| 5 | `Run` y después `Close` | — | la capa `strat_edge` |

**Comprobación.** `strat_edge` es un anillo de 120 m de ancho a lo largo de todo el perímetro.

### Paso 4. El estrato «fuera»

**Para qué.** Todo lo que, dentro del área de comprobación, queda más allá del borde.

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Difference` | la ventana `Difference` |
| 2 | `Input layer` | `check_area_1km` | |
| 3 | `Overlay layer` | `effis_plus60` | |
| 4 | `Difference` → `…` → `Save to File…` | carpeta `bustantigo/work/`, nombre `strat_outside`, tipo `GPKG files (*.gpkg)` | |
| 5 | `Run` y después `Close` | — | la capa `strat_outside` |

**Comprobación.** `strat_outside` es un anillo ancho con un agujero en el sitio de la zona quemada.

### Paso 5. La superficie de los tres estratos

**Para qué.** Las proporciones de superficie hacen falta para calcular el número de puntos. Y además es una comprobación: los tres estratos juntos tienen que dar toda el área.

Para la capa `strat_inside`:

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | botón derecho en `strat_inside` | `Open Attribute Table`; menú `Layer` → `Toggle Editing` | modo de edición |
| 2 | `Open Field Calculator` | `Create a new field`; nombre `stratum_ha`; tipo `Decimal number (real)`; expresión `$area` | `Preview` muestra la superficie |
| 3 | `OK`; botón `Save Edits` de la barra de la tabla; menú `Layer` → `Toggle Editing` | — | `stratum_ha`: `609.404` |

Para la capa `strat_edge`:

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | botón derecho en `strat_edge` | `Open Attribute Table`; menú `Layer` → `Toggle Editing` | modo de edición |
| 2 | `Open Field Calculator` | `Create a new field`; nombre `stratum_ha`; tipo `Decimal number (real)`; expresión `$area` | |
| 3 | `OK`; `Save Edits`; menú `Layer` → `Toggle Editing` | — | `stratum_ha`: `181.608` |

Para la capa `strat_outside`:

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | botón derecho en `strat_outside` | `Open Attribute Table`; menú `Layer` → `Toggle Editing` | modo de edición |
| 2 | `Open Field Calculator` | `Create a new field`; nombre `stratum_ha`; tipo `Decimal number (real)`; expresión `$area` | |
| 3 | `OK`; `Save Edits`; menú `Layer` → `Toggle Editing` | — | `stratum_ha`: `1374.214` |

**Comprobación.** 609,40 + 181,61 + 1374,21 = 2165,22 ha. El área de comprobación es de 2165,23 ha. La diferencia de una centésima es el redondeo. Los estratos han cubierto toda el área sin solaparse.

Proporciones: dentro, 609,40 / 2165,23 = 0,281; borde, 181,61 / 2165,23 = 0,084; fuera, 1374,21 / 2165,23 = 0,635. El borde es solo el 8 % del área.

### Paso 6. Cuántos puntos

**Para qué.** Calcular el número de puntos con la regla de «Investigación». Calculamos con la calculadora, fila a fila.

| estrato | proporción de superficie | proporción esperada *p* | variabilidad | proporción × variabilidad |
|---|---|---|---|---|
| dentro | 0,281 | 0,95 | 0,218 | 0,061 |
| borde | 0,084 | 0,50 | 0,500 | 0,042 |
| fuera | 0,635 | 0,98 | 0,140 | 0,089 |
| **suma** | 1,000 | | | **0,192** |

Dividimos la suma entre el error estándar: 0,192 / 0,02 = 9,6. La elevamos al cuadrado: 9,6 × 9,6 = 92,2. Redondeamos hacia arriba: 93 puntos para toda el área.

Pero el protocolo exige al menos 75 en cada estrato. Con 93 puntos para tres estratos no llegamos. Así que decide el límite inferior: 75 × 3 = **225 puntos**.

**Comprobación.** Miremos la última columna. El borde ocupa el 8 % de la superficie, y aporta a la suma casi tanto como el «dentro», con su 28 %. Un saco variado pesa más de lo que abulta.

### Paso 7. Puntos aleatorios en cada estrato

**Para qué.** Lanzar 75 puntos en cada estrato. La herramienta `Random points in polygons` pone el número de puntos que le digamos en sitios aleatorios dentro de un polígono.

Para el estrato «dentro»:

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, campo de búsqueda | `Random points in polygons`; doble clic bajo `Vector creation` | la ventana de la herramienta |
| 2 | `Input polygon layer` | `strat_inside` | |
| 3 | `Number of points for each feature` | `75` | |
| 4 | `Minimum distance between points` | `30`, unidades `meters` | |
| 5 | `Global minimum distance between points` | `0` | |
| 6 | `Maximum number of search attempts (for Min. dist. > 0)` | `10` | |
| 7 | `Random seed` | `20260406` | |
| 8 | `Include polygon attributes` | desmarcar | |
| 9 | `Random points in polygons` | dejar `[Create temporary layer]` | |
| 10 | `Run` y después `Close` | — | la capa `Random points in polygons` |
| 11 | botón derecho en ella → `Rename Layer` | `points_inside` | la capa `points_inside` |

Para el estrato «borde»:

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Random points in polygons` | la ventana de la herramienta |
| 2 | `Input polygon layer` | `strat_edge` | |
| 3 | `Number of points for each feature` | `75` | |
| 4 | `Minimum distance between points` | `30`, unidades `meters` | |
| 5 | `Global minimum distance between points` | `0` | |
| 6 | `Maximum number of search attempts (for Min. dist. > 0)` | `10` | |
| 7 | `Random seed` | `20260406` | |
| 8 | `Include polygon attributes` | desmarcar | |
| 9 | `Random points in polygons` | dejar `[Create temporary layer]` | |
| 10 | `Run` y después `Close`; `Rename Layer` | `points_edge` | la capa `points_edge` |

Para el estrato «fuera»:

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Random points in polygons` | la ventana de la herramienta |
| 2 | `Input polygon layer` | `strat_outside` | |
| 3 | `Number of points for each feature` | `75` | |
| 4 | `Minimum distance between points` | `30`, unidades `meters` | |
| 5 | `Global minimum distance between points` | `0` | |
| 6 | `Maximum number of search attempts (for Min. dist. > 0)` | `10` | |
| 7 | `Random seed` | `20260406` | |
| 8 | `Include polygon attributes` | desmarcar | |
| 9 | `Random points in polygons` | dejar `[Create temporary layer]` | |
| 10 | `Run` y después `Close`; `Rename Layer` | `points_outside` | la capa `points_outside` |

El número `20260406` es la fecha del incendio escrita de corrido. Sirve cualquier número; lo importante es apuntarlo.

**Comprobación.** En el mapa hay tres nubes de puntos: en el centro de la zona quemada, a lo largo de su borde y alrededor. Los puntos no están repartidos de forma regular: en unos sitios están más juntos y en otros más separados. Así tiene que ser: es el azar, no una cuadrícula.

![Figura 1. Los tres estratos del área de comprobación y los 225 puntos aleatorios: azul oscuro dentro de la zona quemada, azul claro a lo largo del borde del perímetro, amarillo alrededor, en la franja hasta el límite del área.](../../images/ch05-02-strata-and-points.jpg)

*Figura 1. Los estratos del área de comprobación y los puntos de la muestra. Captura de pantalla de la autora, QGIS. Perímetro © European Union, EFFIS; fondo: contains modified Copernicus Sentinel data (2026).*

### Paso 8. Un solo fichero de puntos

**Para qué.** Juntar las tres capas de puntos en una sin perder de qué estrato viene cada punto. La herramienta `Merge vector layers` junta las capas en una y añade ella sola la columna `layer`, con el nombre de la capa de origen.

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, campo de búsqueda | `Merge vector layers`; doble clic bajo `Vector general` | la ventana de la herramienta |
| 2 | `Input layers` → `…` | marcar `points_inside`, `points_edge`, `points_outside` → `OK` | `3 inputs selected` |
| 3 | `Destination CRS` | dejar vacío | |
| 4 | `Add source layer information (layer name and path)` | marcada | |
| 5 | `Merged` → `…` → `Save to File…` | carpeta `bustantigo/work/`, nombre `check_points`, tipo `GPKG files (*.gpkg)` | |
| 6 | `Run` y después `Close` | — | la capa `check_points` |

**Comprobación.** Abrimos la tabla de `check_points`. En el título de la ventana pone `Features Total: 225`. En la columna `layer` aparecen los nombres `points_inside`, `points_edge` y `points_outside`.

Contamos un estrato. Con este truco elegimos un incendio de una capa grande.

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | barra de la tabla | `Select features using an expression` | la ventana de la expresión |
| 2 | cuadro de la expresión | `"layer" = 'points_edge'` | |
| 3 | `Select Features` y después `Close` | — | en el título de la tabla, `Selected: 75` |
| 4 | barra de la tabla | `Deselect all features from the layer` | selección quitada |

### Paso 9. El centro del píxel de cada punto

**Para qué.** Lo que comprobaremos es el píxel en el que ha caído el punto. Apuntamos el centro de ese píxel.

Cómo se calcula lo vemos con un punto. La malla de nuestro producto empieza en la esquina x = 686000 y avanza en pasos de 20 m. Supongamos que el punto está en x = 688306.

1. Cuántos metros hay desde el comienzo de la malla: 688306 − 686000 = 2306.
2. Cuántos píxeles enteros caben en esos metros: 2306 / 20 = 115,3. Enteros, 115. La función `floor` quita precisamente la parte decimal: `floor(115.3)` = 115.
3. Dónde empieza ese píxel: 115 × 20 = 2300 m desde el comienzo de la malla, es decir, x = 688300.
4. El centro del píxel está 10 m más allá: 688310.

La expresión de abajo hace esas mismas cuatro operaciones para cada punto. `$x` e `$y` son las coordenadas del punto. Para `y` es igual, solo que el comienzo de la malla es 4798900.

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | tabla de `check_points` | menú `Layer` → `Toggle Editing` | modo de edición |
| 2 | `Open Field Calculator` | `Create a new field`; nombre `x_px`; tipo `Decimal number (real)`; expresión `floor(($x - 686000) / 20) * 20 + 686010` | `Preview` muestra un número que termina en 10, 30, 50, 70 o 90 |
| 3 | `OK` | — | la columna `x_px` |
| 4 | `Open Field Calculator` | `Create a new field`; nombre `y_px`; tipo `Decimal number (real)`; expresión `floor(($y - 4798900) / 20) * 20 + 4798910` | |
| 5 | `OK` | — | la columna `y_px` |
| 6 | botón `Save Edits` de la barra de la tabla | — | la edición, escrita en el fichero |
| 7 | menú `Layer` → `Toggle Editing` | — | modo de edición desactivado |

**Comprobación.** Cerramos la tabla y la volvemos a abrir: las columnas `x_px` e `y_px` siguen ahí. Todos los valores terminan en 10, 30, 50, 70 o 90. Son los centros de los píxeles, no sus bordes.

¿Hay dos puntos en el mismo píxel? La distancia de 30 m solo la fijamos dentro de cada estrato, y los puntos de estratos vecinos podían caer juntos. Abrimos `Open Field Calculator` sin marcar nada, escribimos en el campo de expresión `count_distinct(concat("x_px", ' ', "y_px"))` y miramos `Preview`: `225`. La función `concat` une los dos centros en una sola cadena, y `count_distinct` cuenta cuántas cadenas distintas hay en la capa. 225 cadenas distintas para 225 puntos: cada punto está en su propio píxel. Cerramos la ventana con `Cancel`: la columna no hace falta.

![Figura 2. Tabla de la capa check_points: 225 puntos, la columna layer con el nombre del estrato de la muestra y la columna x_px con el centro del píxel.](../../images/ch05-02-check-points-table.jpg)

*Figura 2. La tabla de los puntos de la muestra. Captura de pantalla de la autora, QGIS.*

### Paso 10. Lo apuntamos

Al final de `bustantigo/log.txt`:

```
## Sample for the check — <today's date>
- strata from EFFIS 294223 (validation protocol, section 3): inside (more than 60 m inside) ... ha; edge (within 60 m, both sides) ... ha; outside ... ha; sum ... ha
- sample size: target standard error of overall accuracy 0.02; assumed shares 0.95, 0.50, 0.98; formula gives ... units; minimum 75 per stratum decides: 225 units
- Random points in polygons: 75 per stratum, minimum distance 30 m, seed 20260406
- work/check_points.gpkg: 225 points, field layer = stratum, x_px and y_px = centre of the 20 m pixel
- drawn before any burn index or map; not redrawn
```

Las capas temporales `effis_plus60`, `points_inside`, `points_edge` y `points_outside` ya no hacen falta.

## Qué ha salido y qué significa

Tenemos 225 puntos: 75 en el centro de la zona quemada, 75 en su borde y 75 alrededor. Cada punto es un píxel de 20 m, y conocemos su centro.

Miremos qué han hecho los estratos. El borde ocupa el 8 % del área. Sin estratos, de los 225 puntos le habrían tocado unos 19. Ahora tiene 75. El sitio donde los mapas se equivocan más a menudo se comprueba con cuatro veces más densidad.

Una muestra así tiene un precio. Los puntos ya no representan el área por igual: un punto del borde vale por 2,4 ha, y un punto de fuera, por 18,3 ha. Por eso, al calcular la exactitud, habrá que ponderar cada punto con la proporción de su estrato. Lo haremos cuando cotejemos el mapa.

**Para la investigación.** La muestra está lista y apuntada antes del mapa. El paso siguiente es mirar cada punto en las imágenes y decidir si el píxel ardió o no.

**Límite del resultado.** Las proporciones esperadas, 0,95, 0,5 y 0,98, son suposiciones. Si las proporciones reales resultan distintas, el error estándar saldrá mayor o menor de lo previsto, y lo calcularemos con honestidad a partir de los propios puntos.

## Tres preguntas

1. ¿Por qué no podemos poner los puntos nosotros mismos, eligiendo sitios «típicos»?

   :::{dropdown} Respuesta
   Sin querer, elegiremos sitios claros y evitaremos los difíciles. El mapa parecerá más exacto de lo que es. El azar no sabe dónde está lo difícil.
   :::

2. La fórmula ha dado 93 puntos, y tomamos 225. ¿No es trabajo de más?

   :::{dropdown} Respuesta
   Con 93 puntos bastaría para conocer la exactitud global con un error estándar de 0,02. Pero decidimos por la exactitud de la clase «zona quemada», y esa fórmula no la calculaba. Por eso el protocolo exige al menos 75 puntos en cada estrato: así, también en el borde estrecho, donde el mapa más se equivoca, habrá puntos suficientes para ver cómo se equivoca.
   :::

3. ¿Para qué apuntar la semilla (`seed`)?

   :::{dropdown} Respuesta
   Con ella, cualquiera obtendrá el mismo reparto de puntos y comprobará que no los hemos vuelto a lanzar hasta que nos gustara el reparto.
   :::

## Por qué podemos fiarnos

- **Los estratos están construidos con un perímetro ajeno.** El perímetro de EFFIS no lo hemos hecho nosotros ni está hecho con nuestro mapa.
- **Comprobaciones sobre la marcha.** Los tres estratos han sumado la superficie del área. En el fichero común hay 225 puntos, 75 en cada estrato. Los centros de los píxeles terminan en decenas, y hay 225 centros distintos: ningún par de puntos cayó en el mismo píxel.
- **Qué no se ha comprobado.** Las proporciones esperadas 0,95, 0,5 y 0,98 son suposiciones nuestras. Cuánta zona quemada hay de verdad en los estratos lo dirá el etiquetado.

## Dato curioso

En 1936, la revista estadounidense *Literary Digest* hizo la mayor encuesta antes de las elecciones presidenciales. Envió diez millones de papeletas, y volvieron casi 2,4 millones [3]. Según los resultados de la revista, Landon obtenía 1 293 669 votos, y Roosevelt, 972 897 [4]. Ganó Roosevelt. Las direcciones las sacó la revista de listas de propietarios de coches y de guías telefónicas, y solo respondieron quienes quisieron [3]. Más de dos millones de respuestas no la salvaron: el tamaño de la muestra no cura la forma en que se ha elegido. Nuestros 225 puntos, elegidos por el azar, son más honestos.

## Términos nuevos

| Término | Qué es |
|---|---|
| muestra (sample) | parte de los sitios con la que se juzga toda el área |
| estrato (stratum) | parte del área en la que esperamos más o menos lo mismo |
| muestreo aleatorio estratificado (stratified random sampling) | puntos aleatorios lanzados por separado en cada estrato |
| semilla (seed) | número con el que empieza la serie de números aleatorios; con el mismo número, el reparto se repite |
| error estándar (standard error) | cuánto se aparta normalmente de la verdad una estimación hecha con una muestra; con una probabilidad del 95 %, no más de dos errores estándar |

## Errores posibles

- **`Random points in polygons` no guarda el resultado en un fichero y habla de un `fid` repetido.** Se ha quedado marcada la casilla `Include polygon attributes`: el número del polígono se copia en cada punto, y GeoPackage no acepta números repetidos. Desmarquen la casilla.
- **En un estrato hay menos de 75 puntos.** La distancia mínima es demasiado grande. Con 30 m hay sitio de sobra en los tres estratos.
- **En `check_points` no está la columna `layer`.** En `Merge vector layers` se ha desmarcado `Add source layer information`.
- **Al cerrar la tabla, las columnas `x_px` e `y_px` han desaparecido.** La calculadora mostró los números, pero la edición no se escribió en el fichero: no se pulsó `Save Edits`. Repitan el paso y guarden.

## Ejercicio

Construyan una muestra para otro incendio de la capa de EFFIS, por ejemplo para la zona quemada de 2017 en nuestra ladera: el área de comprobación, los tres estratos, sus superficies y el número de puntos según la fórmula. ¿Qué estrato aporta más a la suma, y por qué?

:::{dropdown} Respuesta
Los números dependen de la forma de la zona quemada. Una zona quemada alargada o recortada tiene un borde largo, y la proporción del estrato «borde» es mayor que en la nuestra. Entonces el «borde» es el que más aporta a la suma, y la fórmula pide más puntos.
:::

## Lo que ya sabemos hacer

- Dividir el área de comprobación en estratos a partir de un perímetro independiente.
- Calcular el número de puntos a partir de las superficies de los estratos y del error estándar aceptado.
- Repartir puntos aleatorios con la herramienta `Random points in polygons` y juntar capas con la herramienta `Merge vector layers`.
- Encontrar el centro del píxel a partir de las coordenadas de un punto.

## Qué hemos guardado

- `work/strat_inside.gpkg`, `work/strat_edge.gpkg` y `work/strat_outside.gpkg`: los tres estratos del área de comprobación.
- `work/check_points.gpkg`: los 225 puntos de la muestra.
- La anotación en `log.txt`.

## Fuentes

Lectura de apoyo: QGIS Documentation. User Manual, Processing algorithms: Vector creation → Random points in polygons; Vector general → Merge vector layers; Working with the Attribute Table → Field Calculator. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorcreation.html> — consultado el 20 de diciembre de 2026.

1. Olofsson P. et al. 2014. Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148: 42–57. DOI 10.1016/j.rse.2014.02.015. Manuscrito abierto: <https://nottingham-repository.worktribe.com/output/728216>
2. Repositorio del proyecto: protocolo de comprobación del mapa de la zona quemada, `research/validation-protocol.md`, apartado 3.
3. Lohr S. L., Brick J. M. 2017. Roosevelt Predicted to Win: Revisiting the 1936 Literary Digest Poll. *Statistics, Politics and Policy* 8(1): 65–84.
4. The Literary Digest, 31 de octubre de 1936: Landon, 1,293,669; Roosevelt, 972,897. Texto en la web History Matters, George Mason University (página cerrada; copia de Internet Archive del 13 de marzo de 2026). <https://web.archive.org/web/20260313230915/https://historymatters.gmu.edu/d/5168/>
