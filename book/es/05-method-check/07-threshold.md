---
title: "5.7 Umbral: dónde trazar el límite de «quemado»"
---

> **Ruta de la investigación.** Etapa 5 de 8: comprobación del método. La clave de corrección está lista: los 225 cuadros tienen sus etiquetas finales, apuntadas antes de cualquier índice. Los dos mapas de cambio, dNBR y RBR, están calculados, y sabemos cuánto «se mueven» en el terreno sin fuego y cuánto marcan en el núcleo de la zona quemada. Hoy trazamos el límite: a partir de qué valor consideramos quemado un píxel. El límite lo buscamos solo con las zonas de calibración y lo apuntamos antes de abrir las etiquetas.

## Dónde estamos

Tenemos dos mapas de cambio: `dnbr` y `rbr`. Con las zonas de calibración obtuvimos la tabla `calib_stats`:

| | Terreno no quemado (`calib_outside`) | Núcleo de la zona quemada (`calib_inside`) |
|---|---|---|
| Píxeles | 34 299 | 15 145 |
| dNBR: media ± dispersión | −0,0526 ± 0,0656 | 0,6243 ± 0,2100 |
| dNBR: de… a… | −0,3891 … 0,3112 | −0,0736 … 0,9431 |
| RBR: media ± dispersión | −0,0429 ± 0,0545 | 0,4486 ± 0,1414 |
| RBR: de… a… | −0,3514 … 0,2319 | −0,0930 … 0,6461 |

La zona quemada cambia mucho más que el ruido: las medias están separadas por más de diez «tamaños del ruido». Pero los valores extremos de las dos zonas se solapan: en el terreno no quemado hay píxeles con dNBR de hasta +0,31, y en el núcleo de la zona quemada, de hasta −0,07. Es decir, cualquier límite se equivocará en algunos píxeles. La pregunta de hoy es dónde trazarlo para que los errores sean los menos posibles.

## Para qué sirve a la investigación

Nuestra investigación pregunta qué hacen los incendios recurrentes con la ladera: si vuelve el matorral, si se queda el pasto, si crece el suelo desnudo. Para eso hay que saber dónde y cuándo ardió. Ahora estamos aprendiendo a encontrar la zona quemada en las imágenes y comprobando cómo nos sale. El mapa «quemado / no quemado» es precisamente lo que después cotejaremos con las 225 etiquetas para conocer la exactitud del método. Y sin umbral no hay mapa: un índice, por sí solo, es solo un número en cada píxel.

Hay algo más. La historia de incendios ya hecha que usaremos después también la construyó alguien con un umbral. Cuando recorramos nosotros mismos el camino «índice → umbral → comprobación», entenderemos dónde tiene sus puntos débiles un mapa así y cómo comprobarlo.

## Qué tendremos al final

- Dos tablas de errores en Excel: para cada umbral posible, cuánto terreno no quemado llamará el mapa zona quemada por error y cuánta zona quemada no detectará.
- Un umbral para dNBR y otro para RBR, elegidos con la misma regla.
- Dos mapas «quemado / no quemado»: `work/burn_dnbr.tif` y `work/burn_rbr.tif`.
- Una comprobación: las proporciones de errores de los mapas coinciden con la tabla.
- Una anotación en el diario del proyecto: la regla y los dos umbrales, antes del cotejo con las etiquetas.

Lo que aprendemos a hacer: elegir un umbral con los datos, contando los errores en los dos sentidos, y convertir un mapa de números en un mapa de «sí / no».

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el proyecto están las capas `dnbr`, `rbr`, `calib_areas` y `calib_stats`.
- Excel (o LibreOffice Calc).
- Una calculadora.
- Tiempo: alrededor de una hora.

## Investigación

### Qué es un umbral

Un umbral es un solo número. Todo lo que es mayor o igual que él lo llamamos «quemado»; todo lo que es menor, «no quemado». De un mapa en el que cada píxel tiene su número sale un mapa en el que cada píxel solo dice «sí» o «no».

Imaginemos un examen del colegio con el que se decide si un alumno aprueba o no. Si ponemos el aprobado demasiado alto, suspenderemos a quienes sabían la materia. Si lo ponemos demasiado bajo, aprobaremos a quienes no la sabían. No hay una nota ideal si las notas de los dos grupos se solapan aunque sea un poco. Pero sí hay una nota con la que, en total, los errores son los menos posibles.

Con la zona quemada pasa lo mismo. Con el umbral uno se puede equivocar de dos maneras:

- **quemado de más**: el mapa llamará zona quemada a un píxel no quemado con un dNBR alto;
- **quemado no detectado**: el mapa llamará no quemado a un píxel quemado con un dNBR bajo.

Si subimos el umbral, hay menos quemado de más y más quemado no detectado. Si lo bajamos, al revés. Es como unas tijeras: los dos errores tiran siempre en sentidos opuestos.

### Cómo sabemos qué terreno ardió y cuál no

Para contar los errores hay que conocer la verdad. Las etiquetas de los 225 cuadros no las vamos a abrir ahora: son el examen del mapa, y no se puede ajustar el umbral con ellas. Si no, el mapa estaría hecho a la medida del examen, y el examen dejaría de comprobar nada.

Por eso la verdad la sacamos de las zonas de calibración. De `calib_outside` sabemos que este terreno no ardió en el incendio de 2026: está a más de 60 m del perímetro de la zona quemada. De `calib_inside` sabemos que es el núcleo de la zona quemada: está a más de 60 m hacia dentro del perímetro. Los cuadros de la muestra están recortados de las dos zonas. Así se decidió en el plan de la investigación antes incluso de que existiera ningún índice [3].

Las zonas no son perfectas. Dentro del núcleo hay islotes que no ardieron: los vimos en el mapa `dnbr` como manchas grises. Fuera hay sitios que cambiaron mucho por otra causa. Por eso los «errores» en las zonas de calibración no son la exactitud del mapa, sino solo una manera de comparar los umbrales entre sí. La exactitud del mapa la dirán las etiquetas.

### Qué maneras hay de elegir un umbral

**Tomar un umbral ya hecho de la literatura.** En la tabla más conocida para dNBR, la de Key y Benson, «no quemado» son los valores de −0,100 a +0,099 [1]. Es decir, el límite de «quemado» está en torno a 0,10. Pero la tabla está hecha con imágenes Landsat y en otros bosques, y los propios autores llaman flexibles a sus umbrales: se ajustan a cada sitio. Y para RBR, esa tabla no tiene umbrales: el índice se inventó después [2].

**Tomar «el ruido más un margen».** Por ejemplo, la media del terreno no quemado más dos dispersiones: para dNBR, −0,0526 + 2 × 0,0656 = 0,0786. Esta manera solo mira el terreno no quemado. Cuánta zona quemada dejará sin detectar, no lo sabe.

**Tomar el punto medio entre las medias.** Para dNBR, (−0,0526 + 0,6243) / 2 = 0,2858. Esta manera no ve que la dispersión de la zona quemada es tres veces mayor que la del terreno no quemado. El límite quedaría demasiado cerca de la zona quemada, y se perderían muchos píxeles poco quemados.

**Contar los dos errores para cada umbral y tomar el umbral con la suma más pequeña.** Esta manera mira las dos zonas a la vez y todo el reparto de los valores, no solo las medias y los extremos. Es el «aprobado con el menor número de errores».

### Nuestra elección, y por qué

Tomamos la última manera. Es la única de las cuatro que usa todo lo que sabemos: el ruido, la zona quemada y cómo se reparten los valores. Funciona igual para dNBR y para RBR. Y se puede comprobar a mano: cada número es simplemente un recuento de píxeles.

Tres precisiones de la regla, escritas de antemano:

1. **Los errores se cuentan como proporciones, no como píxeles.** Tenemos más del doble de terreno no quemado que de núcleo de la zona quemada (34 299 frente a 15 145). Si sumáramos píxeles, el terreno no quemado pesaría más, y el umbral se iría hacia arriba. Las proporciones dan a las dos zonas el mismo peso: dejar sin detectar una zona quemada e inventar una son igual de malos para la investigación. Los incendios de más estropearán la comparación con los sitios «no quemados» igual que los no detectados.
2. **Probamos umbrales de 0,01 en 0,01.** No necesitamos más precisión: la diferencia entre umbrales vecinos es menor que el ruido.
3. **Si dos escalones dan la misma suma, tomamos el umbral menor.** Así la regla da siempre una sola respuesta.

El umbral ya hecho de Key y Benson lo usamos como comprobación de sentido común: nuestro umbral para dNBR no debería quedar lejos de él sin una razón.

### Cómo contar los dos errores para cada umbral

Para cada umbral necesitamos saber cuántos píxeles del terreno no quemado **no son menores** que el umbral, y cuántos píxeles del núcleo de la zona quemada **son menores** que él. Calcularlo para un centenar de umbrales uno a uno llevaría mucho tiempo. Por eso hacemos una sola vez un histograma, una tabla de «cuántos píxeles hay en cada escalón de valores», y después solo sumamos.

Paso a paso:

1. **Multiplicamos el mapa por 100.** Un dNBR de 0,0634 pasa a ser 6,34.
2. **Quitamos la parte decimal.** 6,34 pasa a ser 6. Ahora los valores son números enteros, y cada «escalón» es una franja de 0,01 de ancho: el escalón 6 es dNBR de 0,06 a 0,0699… Con los valores negativos, QGIS también quita sin más la parte decimal: −0,0634 pasa a ser −6. A los umbrales mayores que cero esto no les afecta.
3. **Histograma por zonas.** La herramienta `Zonal histogram` cuenta, para cada zona, cuántos píxeles han caído en cada escalón, y lo escribe en las columnas `HISTO_-38`, `HISTO_-37`, … `HISTO_94`.
4. **En Excel, acumulamos.** Si sumamos los píxeles del núcleo de la zona quemada de todos los escalones por debajo de 6, sabremos cuánta zona quemada dejará sin detectar el umbral 0,06. Si sumamos los píxeles del terreno no quemado de los escalones del 6 para arriba, sabremos cuánto quemado de más dará ese mismo umbral.

Comprobemos la idea con un ejemplo pequeño. Supongamos que en el núcleo de la zona quemada hay 10 píxeles: dos en el escalón 3, uno en el escalón 5 y siete en escalones por encima de 6. El umbral 0,06 dejará sin detectar 2 + 1 = 3 píxeles, es decir, 3 / 10 = 0,3. El umbral 0,04 solo dejará sin detectar los dos del escalón 3: 2 / 10 = 0,2. Cuanto más bajo es el umbral, menos zona quemada se queda sin detectar, como tiene que ser.

### Por qué no basta con un histograma de QGIS en pantalla

En las propiedades de un ráster, QGIS sabe dibujar un histograma. Pero lo dibuja de todo el ráster, no de nuestras zonas, y no da números que se puedan sumar. Necesitamos recuentos exactos de píxeles en cada zona, y esos los da `Zonal histogram`.

### Qué nos puede engañar

- **Las zonas de calibración no están del todo limpias.** Los islotes no quemados dentro del núcleo entrarán en el «quemado no detectado», aunque ahí el mapa tenga razón. Por eso la proporción de no detectado en las zonas será mayor que la real. En la elección del umbral influye poco: los islotes dan el mismo añadido con cualquier umbral.
- **El umbral solo sirve para este par de imágenes.** El ruido lo medimos en la semana entre el 3 y el 10 de abril. Para otro par de fechas, el umbral se busca de nuevo.
- **La tentación de mirar las etiquetas.** Mientras el umbral no esté apuntado en el diario, la capa `ref_units` con las etiquetas no se abre.

## Cómo se hace

Todas las herramientas están en QGIS, en el panel `Processing Toolbox` (menú `Processing` → `Toolbox`, si no se ve). Después, las tablas, en Excel.

### Paso 1. Los escalones de dNBR

**Para qué.** Convertir dNBR en escalones enteros de 0,01.

Primero multiplicamos por 100:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `raster calculator`; en el grupo `Raster analysis`, doble clic en `Raster calculator` | la ventana `Raster calculator` |
| 2 | `Input layers`, botón `…` a la derecha | marcar solo `dnbr`, `OK` | una capa elegida |
| 3 | `Expression` | escribir `"dnbr@1" * 100` | |
| 4 | `Calculated` | dejar `[Save to temporary file]` | |
| 5 | ventana | `Run` y después `Close` | en `Layers`, una capa nueva, `Calculated` |
| 6 | panel `Layers` | botón derecho en `Calculated` → `Rename Layer`, escribir `dnbr_x100`, `Return` | la capa se llama `dnbr_x100` |

Ahora quitamos la parte decimal:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `round`; en el grupo `Raster analysis`, doble clic en `Round raster` | la ventana `Round raster` |
| 2 | `Input raster` | `dnbr_x100` | |
| 3 | `Band number` | `Band 1` | |
| 4 | `Rounding direction` | `Round down` | |
| 5 | `Number of decimals places` | `0` | |
| 6 | `Output raster` | dejar `[Save to temporary file]` | |
| 7 | ventana | `Run` y después `Close` | en `Layers`, una capa nueva, `Output raster` |
| 8 | panel `Layers` | botón derecho en `Output raster` → `Rename Layer`, escribir `dnbr_steps`, `Return` | la capa se llama `dnbr_steps` |

**Comprobación.** La herramienta `Identify Features` (el icono con la letra «i» de la barra de herramientas), con un clic en el píxel quemado 688550, 4802050 de la capa `dnbr_steps`: el valor es `76`. Allí el dNBR es 0,7652: multiplicado por 100, 76,52; sin la parte decimal, 76.

![Figura 1. La ventana Raster calculator: Input layers — 1 input(s) selected; Expression "dnbr@1" * 100](../../images/ch05-07-times-100.jpg)

*Figura 1. Multiplicamos dNBR por 100. Captura de pantalla de la autora, QGIS.*

![Figura 2. La ventana Round ráster: Input ráster dnbr_x100, Band number Band 1 (Gray), Rounding direction Round down, Number of decimals places 0](../../images/ch05-07-round-down.jpg)

*Figura 2. Quitamos la parte decimal. Captura de pantalla de la autora, QGIS.*

### Paso 2. El histograma de dNBR por zonas

**Para qué.** Contar cuántos píxeles de cada zona hay en cada escalón.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `zonal`; en el grupo `Raster analysis`, doble clic en `Zonal histogram` | la ventana `Zonal histogram` |
| 2 | `Raster layer` | `dnbr_steps` | |
| 3 | `Band number` | `Band 1` | |
| 4 | `Vector layer containing zones` | `calib_areas` | |
| 5 | `Output column prefix` | dejar `HISTO_` | |
| 6 | `Output zones` → botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `hist_dnbr`, tipo `XLSX files (*.xlsx)` → `Save` | |
| 7 | ventana | `Run` y después `Close` | en `Layers`, una capa nueva, `hist_dnbr` |

Si en la lista de tipos no está `XLSX files (*.xlsx)`, la guardamos como `GPKG files (*.gpkg)` y después, en el panel `Layers`: botón derecho en `hist_dnbr` → `Export` → `Save Features As…` → `Format`: `MS Office Open XML spreadsheet [XLSX]`, nombre `hist_dnbr`, carpeta `bustantigo/work/` → `OK`.

En la pestaña `Log` puede salir un aviso naranja: `The input raster is a floating-point raster` (figura 4). La herramienta avisa de que el tipo del ráster es decimal. Pero los valores de `dnbr_steps` ya son enteros: la parte decimal la quitamos en el paso 1, y cada escalón se cuenta por separado. Al final del registro está la línea `Algorithm 'Zonal histogram' finished`: la tabla está hecha. El mismo aviso saldrá también en el histograma de RBR.

![Figura 3. La ventana Zonal histogram: Raster layer dnbr_steps, Band number Band 1 (Gray), Vector layer containing zones calib_areas, Output column prefix HISTO_, Output zones — hist_dnbr.xlsx en la carpeta bustantigo/work](../../images/ch05-07-zonal-histogram.jpg)

*Figura 3. El histograma de dNBR por las dos zonas. Captura de pantalla de la autora, QGIS.*

![Figura 4. La pestaña Log de la ventana Zonal histogram: un aviso naranja The input ráster is a floating-point ráster; debajo, Results, la ruta a hist_dnbr.xlsx y la línea Algorithm 'Zonal histogram' finished](../../images/ch05-07-histogram-warning.jpg)

*Figura 4. El aviso sobre el ráster decimal; la tabla está hecha de todos modos. Captura de pantalla de la autora, QGIS.*

### Paso 3. La tabla de errores de dNBR en Excel

**Para qué.** Sumar, para cada umbral, el quemado no detectado y el quemado de más.

Primero damos la vuelta a la tabla para que los escalones vayan de arriba abajo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | Finder (en Windows, el Explorador de archivos; en Linux, el gestor de archivos) | doble clic en `bustantigo/work/hist_dnbr.xlsx` | el fichero se ha abierto en Excel: tres filas, muchas columnas |
| 2 | columna `layer` | mirar en qué fila está `calib_inside` y en cuál `calib_outside` | normalmente, la fila 2 es `calib_inside` y la fila 3, `calib_outside` |
| 3 | fila 1 | buscar la primera celda en la que pone `HISTO_-38` y hacer clic en ella | la celda, seleccionada |
| 4 | teclado | `Shift+Cmd+→` (en Windows y Linux, `Shift+Ctrl+→`) y después dos veces `Shift+↓` | seleccionadas tres filas, de `HISTO_-38` a `HISTO_94` |
| 5 | teclado | `Cmd+C` (en Windows y Linux, `Ctrl+C`) | la selección, rodeada de un marco que se mueve |
| 6 | abajo en la ventana | el botón `+` junto al nombre de la hoja | una hoja nueva, vacía |
| 7 | hoja nueva | clic en la celda `A1`; menú `Edit` → `Paste Special…`; marcar `Transpose`; `OK` (en Windows: botón derecho → `Paste Special…` → `Transpose`) | tres columnas: `A`, de `HISTO_-38` a `HISTO_94`; `B` y `C`, números de píxeles; 133 filas |

Si en el paso 2 la primera fila era `calib_outside`, las columnas `B` y `C` están cambiadas: entonces, más abajo, en todos los sitios donde pone `B` tomamos `C`, y al revés.

Quitamos las letras de la columna `A` para que queden los números de los escalones:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | encabezado de la columna `A` | clic en la letra `A` | toda la columna, seleccionada |
| 2 | menú `Edit` → `Find` → `Replace…` (en Windows, `Ctrl+H`) | `Find what`: `HISTO_`; `Replace with`: dejarlo vacío; `Replace All`; cerrar la ventana | en la columna `A`, números de `-38` a `94` |

Ahora las fórmulas. En ellas solo hay clics en celdas y los signos `+`, `-` y `/`:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | celda `D1` | escribir `0`, `Return` | 0 |
| 2 | celda `D2` | escribir `=D1+B1`, `Return` | el número de píxeles de la zona quemada del primer escalón |
| 3 | celda `D2` | hacer clic en ella; arrastrar el cuadradito de la esquina inferior derecha hacia abajo, hasta la fila 133 | columna `D`: cuántos píxeles de la zona quemada hay **por debajo** del escalón de esa fila |
| 4 | celda `E1` | escribir `0`, `Return` | 0 |
| 5 | celda `E2` | escribir `=E1+C1`, `Return` | |
| 6 | celda `E2` | arrastrar el cuadradito hacia abajo, hasta la fila 133 | columna `E`: cuántos píxeles del terreno no quemado hay por debajo del escalón |
| 7 | celda `F1` | escribir `=D1/15145`, `Return` | 0: la proporción de quemado no detectado con el umbral de esa fila |
| 8 | celda `G1` | escribir `=(34299-E1)/34299`, `Return` | 1: la proporción de quemado de más; con el umbral −0,38, todo se ha llamado zona quemada |
| 9 | celda `H1` | escribir `=F1+G1`, `Return` | 1: la suma de los dos errores |
| 10 | celdas `F1`, `G1`, `H1` | seleccionar las tres; arrastrar el cuadradito de la esquina inferior derecha de la selección hacia abajo, hasta la fila 133 | las columnas `F`, `G` y `H`, rellenas |

Los números 15145 y 34299 son los píxeles de las zonas de la tabla `calib_stats` (`dnbr_count`).

**Comprobación.** En la fila 133 (escalón 94), el valor de `D` más el de `B` de esa fila es igual a 15145, y `E` más `C`, a 34299: están contados todos los píxeles.

Buscamos el umbral con la suma de errores más pequeña:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | encabezado de la columna `H` | clic en la letra `H` | la columna, seleccionada |
| 2 | menú `Home` → `Conditional Formatting` → `Top/Bottom Rules` → `Bottom 10 Items…` | en el campo, en lugar de `10`, escribir `1`; `OK` | una sola celda de la columna `H`, resaltada |
| 3 | fila resaltada | leer el número del escalón en la columna `A` y los números de `F`, `G` y `H` | escalón `6`: `F` = 0,0287, `G` = 0,0039, `H` = 0,0326 |
| 4 | fila del escalón `10` | leer `F`, `G` y `H` | 0,0385; 0,0014; 0,0399 |
| 5 | menú `File` → `Save As…` | carpeta `bustantigo/work/`, nombre `threshold_dnbr`, formato `Excel Workbook (.xlsx)` → `Save` | el fichero, guardado |

El escalón 6 es el umbral de dNBR **0,06**.

![Figura 5. La hoja de Excel con la tabla de errores de dNBR: en la columna A, los escalones desde −38; en las columnas B–E, el recuento de píxeles; en F y G, las dos proporciones de error; en H, su suma; en la fila del escalón 6, F 0,0287, G 0,0039, H 0,0326](../../images/ch05-07-error-table.jpg)

*Figura 5. La tabla de errores de dNBR: en el escalón 6 la suma de errores es la menor. Captura de pantalla de la autora, Excel.*

### Paso 4. Los escalones de RBR

**Para qué.** Lo mismo para RBR: escalones enteros de 0,01.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Raster calculator` (grupo `Raster analysis`) | la ventana `Raster calculator` |
| 2 | `Input layers`, botón `…` | marcar solo `rbr`, `OK` | una capa elegida |
| 3 | `Expression` | escribir `"rbr@1" * 100` | |
| 4 | `Calculated` | dejar `[Save to temporary file]` | |
| 5 | ventana | `Run` y después `Close` | una capa nueva, `Calculated` |
| 6 | panel `Layers` | botón derecho en `Calculated` → `Rename Layer`, escribir `rbr_x100`, `Return` | |

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Round raster` (grupo `Raster analysis`) | la ventana `Round raster` |
| 2 | `Input raster` | `rbr_x100` | |
| 3 | `Band number` | `Band 1` | |
| 4 | `Rounding direction` | `Round down` | |
| 5 | `Number of decimals places` | `0` | |
| 6 | `Output raster` | dejar `[Save to temporary file]` | |
| 7 | ventana | `Run` y después `Close` | una capa nueva, `Output raster` |
| 8 | panel `Layers` | botón derecho en `Output raster` → `Rename Layer`, escribir `rbr_steps`, `Return` | |

**Comprobación.** `Identify Features`, píxel quemado 688550, 4802050 de la capa `rbr_steps`: el valor es `57` (RBR 0,5748 × 100 = 57,48).

### Paso 5. El histograma de RBR por zonas

**Para qué.** Lo mismo para RBR: contar cuántos píxeles de cada zona hay en cada escalón. El umbral de cada índice se busca por separado: RBR tiene sus propios números, y el umbral de dNBR no le sirve.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Zonal histogram` (grupo `Raster analysis`) | la ventana `Zonal histogram` |
| 2 | `Raster layer` | `rbr_steps` | |
| 3 | `Band number` | `Band 1` | |
| 4 | `Vector layer containing zones` | `calib_areas` | |
| 5 | `Output column prefix` | dejar `HISTO_` | |
| 6 | `Output zones` → botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `hist_rbr`, tipo `XLSX files (*.xlsx)` → `Save` | |
| 7 | ventana | `Run` y después `Close` | una capa nueva, `hist_rbr` |

### Paso 6. La tabla de errores de RBR en Excel

**Para qué.** Sumar, para cada umbral de RBR, el quemado no detectado y el quemado de más, y encontrar el umbral con la suma más pequeña, con la misma regla que para dNBR.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | Finder (en Windows, el Explorador de archivos; en Linux, el gestor de archivos) | doble clic en `bustantigo/work/hist_rbr.xlsx` | el fichero se ha abierto en Excel |
| 2 | columna `layer` | mirar en qué fila está `calib_inside` | normalmente, en la fila 2 |
| 3 | fila 1 | hacer clic en la celda `HISTO_-35` | |
| 4 | teclado | `Shift+Cmd+→` (en Windows y Linux, `Shift+Ctrl+→`) y después dos veces `Shift+↓` | seleccionadas tres filas, de `HISTO_-35` a `HISTO_64` |
| 5 | teclado | `Cmd+C` (en Windows y Linux, `Ctrl+C`) | |
| 6 | abajo en la ventana | el botón `+` | una hoja nueva |
| 7 | hoja nueva | celda `A1`; `Edit` → `Paste Special…`; marcar `Transpose`; `OK` | tres columnas, 100 filas |
| 8 | encabezado de la columna `A` | clic en la letra `A`; `Edit` → `Find` → `Replace…`; `Find what`: `HISTO_`; `Replace with`: vacío; `Replace All`; cerrar | en la columna `A`, números de `-35` a `64` |

Si la primera fila era `calib_outside`, más abajo cambiamos `B` y `C` entre sí.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | celda `D1` | escribir `0`, `Return` | |
| 2 | celda `D2` | escribir `=D1+B1`, `Return`; arrastrar el cuadradito hacia abajo, hasta la fila 100 | los píxeles de la zona quemada por debajo del escalón |
| 3 | celda `E1` | escribir `0`, `Return` | |
| 4 | celda `E2` | escribir `=E1+C1`, `Return`; arrastrar el cuadradito hacia abajo, hasta la fila 100 | los píxeles del terreno no quemado por debajo del escalón |
| 5 | celda `F1` | escribir `=D1/15145`, `Return` | la proporción de quemado no detectado |
| 6 | celda `G1` | escribir `=(34299-E1)/34299`, `Return` | la proporción de quemado de más |
| 7 | celda `H1` | escribir `=F1+G1`, `Return` | la suma |
| 8 | celdas `F1`, `G1`, `H1` | seleccionar las tres y arrastrar el cuadradito hacia abajo, hasta la fila 100 | |
| 9 | encabezado de la columna `H` | clic en `H`; `Home` → `Conditional Formatting` → `Top/Bottom Rules` → `Bottom 10 Items…`; `1`; `OK` | una celda, resaltada |
| 10 | fila resaltada | leer `A`, `F`, `G` y `H` | escalón `4`: `F` = 0,0256, `G` = 0,0034, `H` = 0,0290 |
| 11 | menú `File` → `Save As…` | carpeta `bustantigo/work/`, nombre `threshold_rbr`, formato `Excel Workbook (.xlsx)` → `Save` | |

**Comprobación.** En la fila 100 (escalón 64): `D` + `B` = 15145 y `E` + `C` = 34299.

El escalón 4 es el umbral de RBR **0,04**.

### Paso 7. Dos mapas «quemado / no quemado»

**Para qué.** Obtener los propios mapas, que después cotejaremos con las etiquetas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Raster calculator` (grupo `Raster analysis`) | la ventana `Raster calculator` |
| 2 | `Input layers`, botón `…` | marcar solo `dnbr`, `OK` | |
| 3 | `Expression` | escribir `"dnbr@1" >= 0.06` | |
| 4 | `Calculated` → botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `burn_dnbr`, tipo de fichero GeoTIFF (`.tif`) → `Save` | |
| 5 | ventana | `Run` y después `Close` | una capa nueva, `burn_dnbr`: un mapa en blanco y negro |

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Raster calculator` (grupo `Raster analysis`) | la ventana `Raster calculator` |
| 2 | `Input layers`, botón `…` | marcar solo `rbr`, `OK` | |
| 3 | `Expression` | escribir `"rbr@1" >= 0.04` | |
| 4 | `Calculated` → botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `burn_rbr`, tipo de fichero GeoTIFF (`.tif`) → `Save` | |
| 5 | ventana | `Run` y después `Close` | una capa nueva, `burn_rbr` |

La comparación `>=` da en cada píxel 1 si la condición se cumple, y 0 si no. Es decir, 1 es «quemado» y 0, «no quemado».

**Comprobación.** `Identify Features`, píxel quemado 688550, 4802050: en `burn_dnbr` y en `burn_rbr`, el valor `1`. Píxel no quemado 687410, 4802490: en los dos mapas, `0` (allí el dNBR es −0,0363).

![Figura 6. La ventana Raster calculator: Expression "dnbr@1" >= 0.06; en el campo Calculated, la ruta al fichero burn_dnbr en la carpeta bustantigo/work](../../images/ch05-07-burn-calculator.jpg)

*Figura 6. El umbral de dNBR, 0,06. Captura de pantalla de la autora, QGIS.*

![Figura 7. El mapa burn_dnbr en QGIS: blanco es 1, «quemado»; negro es 0, «no quemado»; una gran mancha blanca de la zona quemada y algunos puntos blancos sueltos alrededor](../../images/ch05-07-burn-dnbr-map.jpg)

*Figura 7. El mapa «quemado / no quemado» según dNBR. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

![Figura 8. El mapa burn_rbr en QGIS: casi la misma zona quemada blanca sobre fondo negro](../../images/ch05-07-burn-rbr-map.jpg)

*Figura 8. El mismo mapa según RBR, con el umbral 0,04. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

### Paso 8. Comprobamos los mapas por zonas

**Para qué.** Asegurarnos de que los mapas han hecho exactamente lo que prometía la tabla. La media de un mapa de ceros y unos es la proporción de unos: si de 100 píxeles 4 valen uno, la media es 4 / 100 = 0,04.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Zonal statistics` (grupo `Raster analysis`) | la ventana `Zonal statistics` |
| 2 | `Input layer` | `calib_areas` | |
| 3 | `Raster layer` | `burn_dnbr` | |
| 4 | `Raster band` | `Band 1` | |
| 5 | `Output column prefix` | borrar `_` y escribir `bd_` | |
| 6 | `Statistics to calculate`, botón `…` | marcar solo `Count`, `Sum` y `Mean`; la flecha `<` de arriba de la lista | |
| 7 | `Outputs` → `Zonal Statistics` | dejar `[Create temporary layer]` | |
| 8 | ventana | `Run` y después `Close` | una capa temporal, `Zonal Statistics` |

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Zonal statistics` | la ventana `Zonal statistics` |
| 2 | `Input layer` | `Zonal Statistics`, la capa temporal de la pasada anterior | |
| 3 | `Raster layer` | `burn_rbr` | |
| 4 | `Raster band` | `Band 1` | |
| 5 | `Output column prefix` | borrar y escribir `br_` | |
| 6 | `Statistics to calculate`, `…` | marcar solo `Count`, `Sum` y `Mean`; flecha `<` | |
| 7 | `Outputs` → `Zonal Statistics` → `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `calib_burn`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 8 | ventana | `Run` y después `Close` | una capa nueva, `calib_burn` |
| 9 | panel `Layers` | botón derecho en la capa temporal `Zonal Statistics` → `Remove Layer…` | |
| 10 | panel `Layers` | botón derecho en `calib_burn` → `Open Attribute Table`; desplazarse a la derecha | `calib_outside`: `bd_sum` 134, `bd_mean` 0,0039; `br_sum` 117, `br_mean` 0,0034. `calib_inside`: `bd_sum` 14710, `bd_mean` 0,9713; `br_sum` 14758, `br_mean` 0,9744 |

**Comprobación.** En `calib_outside`, `bd_mean` es igual a la `G` de la tabla de dNBR en el escalón 6 (0,0039). En `calib_inside`, `bd_mean` más la `F` de esa misma fila es igual a 1: 0,9713 + 0,0287 = 1. Con RBR, igual: 0,9744 + 0,0256 = 1.

Quitamos las capas de trabajo y guardamos el proyecto:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `dnbr_x100` → `Remove Layer…`; lo mismo con `dnbr_steps`, `rbr_x100`, `rbr_steps`, `hist_dnbr` y `hist_rbr` | quedan `dnbr`, `rbr`, `calib_areas`, `calib_stats`, `burn_dnbr`, `burn_rbr`, `calib_burn` y las capas de antes |
| 2 | menú `Project` | `Save` | el proyecto, guardado |

![Figura 9. La ventana Zonal statistics: Input layer calib_areas, Raster layer burn_dnbr, Output column prefix bd_, Statistics to calculate Count, Sum, Mean](../../images/ch05-07-burn-zonal.jpg)

*Figura 9. La proporción de unos del mapa en cada zona. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

### Paso 9. Apuntamos en el diario la regla y los umbrales

**Para qué.** Dejar fijados en el diario la regla y los dos umbrales mientras las etiquetas siguen sin abrir.

Los umbrales se apuntan **antes** de cotejar los mapas con las etiquetas. Abrimos `bustantigo/log.txt` y añadimos al final la fecha y nuestros números en lugar de `...`:

```
## Threshold for the burn maps — <date>
- rule (written before the maps are compared with the labels; labels not opened): for each index, the threshold with the smallest sum of two shares on the calibration areas: share of calib_inside pixels below the threshold + share of calib_outside pixels at or above it; candidates in steps of 0.01; equal sums -> the lower threshold
- steps: index x 100, Round raster (Round down, 0 decimals), Zonal histogram on calib_areas; sums in Excel
- files: work/hist_dnbr.xlsx, work/hist_rbr.xlsx, work/threshold_dnbr.xlsx, work/threshold_rbr.xlsx
- dNBR: threshold ...; missed burn core ..., extra burn on unburnt land ..., sum ...; at 0.10: ..., ..., ...
- RBR: threshold ...; missed burn core ..., extra burn on unburnt land ..., sum ...
- maps: work/burn_dnbr.tif ("dnbr@1" >= ...), work/burn_rbr.tif ("rbr@1" >= ...); 1 = burnt, 0 = not burnt
- check (Zonal statistics, work/calib_burn.gpkg): calib_outside bd_mean ..., br_mean ...; calib_inside bd_mean ..., br_mean ...
```

## Qué ha salido y qué significa

A nosotros nos ha salido así:

| | dNBR | RBR |
|---|---|---|
| Umbral con la suma de errores más pequeña | 0,06 | 0,04 |
| Quemado no detectado en el núcleo | 0,0287 (435 píxeles) | 0,0256 (387 píxeles) |
| Quemado de más en el terreno no quemado | 0,0039 (134 píxeles) | 0,0034 (117 píxeles) |
| Suma | 0,0326 | 0,0290 |

**Hay pocos errores con cualquier umbral razonable.** Con el umbral de dNBR 0,10, la suma es 0,0399; con 0,06, 0,0326. La diferencia es menor que un punto porcentual. Es una buena noticia: la zona quemada y el terreno no quemado están separados con tanta claridad que el mapa casi no depende de en qué punto exacto de esa franja se trace el límite.

**Por qué el umbral está tan bajo.** Nuestro umbral de dNBR, 0,06, está dentro de la franja que Key y Benson llaman «no quemado» (hasta +0,099) [1]. La razón está en nuestras imágenes: entre ellas solo hay una semana, y en una semana la ladera no quemada casi no ha cambiado. Nuestro ruido es pequeño —una dispersión de 0,066 alrededor de −0,05—, y el límite puede estar más cerca de cero sin abarcar lo que no debe. La tabla de Key y Benson está hecha en otros sitios y con imágenes Landsat, donde el ruido puede ser otro. Por eso los propios autores llaman flexibles a sus umbrales: se ajustan a cada sitio y a cada imagen.

**Qué se ha quedado por debajo del umbral.** Los dos mapas llaman no quemado a cerca del 3 % del núcleo de la zona quemada. No tiene por qué ser un error: son islotes que el fuego rodeó sin quemar, las manchas grises dentro de la zona quemada que vimos en el mapa `dnbr`. Cuántos son islotes de verdad y cuántos omisiones del mapa lo dirán las etiquetas. Del terreno no quemado se ha llamado «quemado» a menos de medio por ciento de los píxeles.

**¿dNBR o RBR?** La suma de errores de RBR es algo menor: 0,0290 frente a 0,0326. Pero son errores en las zonas de calibración, que tampoco son perfectas. Con qué mapa nos quedamos lo decidirán las 225 etiquetas, con la regla escrita de antemano en el plan: gana el mapa con más exactitud en la clase «quemado», y si la diferencia es menor que un error estándar, RBR [3].

**Límites.** Los umbrales solo valen para este par de imágenes. La regla para elegirlos es general: para cualquier otro par se puede repetir con sus zonas de calibración.

## Tres preguntas

1. ¿Por qué los errores se suman como proporciones y no como número de píxeles?

   :::{dropdown} Respuesta
   En las zonas hay más del doble de terreno no quemado que de núcleo de la zona quemada. La suma de píxeles le daría más peso, y el umbral se iría hacia arriba, dejando zona quemada sin detectar. Las proporciones dan a los dos errores el mismo peso.
   :::

2. ¿Por qué no se puede ajustar el umbral con las 225 etiquetas?

   :::{dropdown} Respuesta
   Las etiquetas son la comprobación del mapa. Un umbral ajustado con ellas haría el mapa a la medida de la comprobación, y la exactitud saldría mejor que la real.
   :::

3. ¿Por qué la media de un mapa «quemado / no quemado» dentro de una zona es igual a la proporción de píxeles quemados?

   :::{dropdown} Respuesta
   En el mapa solo hay ceros y unos. La suma es el número de unos, y la media, la suma dividida entre el número de píxeles, es decir, la proporción de unos.
   :::

## Por qué podemos fiarnos

- **La regla está escrita antes del cotejo.** La manera de elegir el umbral y los dos umbrales están en el diario del proyecto, y las etiquetas no se han abierto. El orden «primero el umbral con las zonas, después las etiquetas» está escrito en el plan de la investigación desde antes de calcular los índices [3].
- **Cada número es un recuento de píxeles.** La tabla de Excel es la suma de los recuentos del histograma, sin funciones ya hechas.
- **Las cuentas cuadran:** en la última fila de la tabla están contados los 15 145 y los 34 299 píxeles.
- **El mapa repite la tabla:** las proporciones de unos de los mapas por zonas han coincidido con las de Excel hasta el cuarto decimal.
- **Comprobación de sentido común:** el píxel quemado es «quemado» en los dos mapas, y el no quemado, «no quemado»; el umbral de dNBR está cerca del límite de la tabla de Key y Benson, y entendemos por qué está un poco por debajo.
- **Qué no se ha comprobado.** Cómo de exacto es el mapa de verdad. Lo dirán las etiquetas.

## Dato curioso

La regla «toma el umbral con la suma de errores más pequeña» es más antigua que los satélites. De una manera parecida se elige en medicina el límite de un análisis de sangre: por encima, «enfermo»; por debajo, «sano». Pasar por alto a un enfermo y asustar a un sano son dos errores, y los médicos también dibujan cómo cambian cuando se mueve el límite. Si los dos errores son igual de malos, el límite se pone donde su suma es más pequeña. Si uno es peor —por ejemplo, pasar por alto a un enfermo es mucho más peligroso—, se le da más peso, y el límite se desplaza.

## Trucos de programador

- **Escalones en lugar de cien ejecuciones.** En vez de contar los errores para cada umbral por separado, hacemos una sola vez un histograma, y después solo sumamos.
- **Una comparación en la calculadora de rásteres da 1 o 0.** La expresión `"dnbr@1" >= 0.06` es ya una máscara de «sí / no».
- **La media de una máscara es una proporción.** Cualquier mapa de «sí / no» se puede comprobar por zonas con un solo `Zonal statistics` con `Mean`.
- **Una suma acumulada a mano.** `=D1+B1` y arrastrar hacia abajo es una suma acumulada sin ninguna función. Funciona igual en Excel y en LibreOffice, en cualquier idioma.

## Términos nuevos

| Término | Qué es |
|---|---|
| umbral | el número a partir del cual un píxel se considera quemado |
| quemado de más | terreno no quemado que el mapa ha llamado zona quemada |
| quemado no detectado | zona quemada que el mapa ha llamado no quemada |
| histograma | una tabla de cuántos valores han caído en cada escalón |
| suma acumulada | la suma de todos los valores desde el principio de la columna hasta esa fila |
| `Zonal histogram` | herramienta de QGIS: el histograma de un ráster dentro de cada polígono |
| `Round raster` | herramienta de QGIS: redondea los valores de un ráster |

## Errores posibles

- **En `dnbr_steps`, el píxel quemado vale `77`, no `76`.** En `Rounding direction` está elegido `Round to nearest`. Quita la capa y hazla de nuevo con `Round down`.
- **En la tabla de Excel hay más o menos de 133 escalones.** En el paso 3 no se ha seleccionado hasta el final de la fila, o se han incluido columnas anteriores a `HISTO_`. Empieza con una hoja nueva.
- **En la última fila, `D` + `B` no es igual a 15145.** La fórmula no está arrastrada hasta el final, o en `D1` no hay un 0. Revisa `D1` y arrastra `D2` hasta la fila 133.
- **Sale resaltado un escalón lejos del 6 (para dNBR).** Lo más probable es que estén cambiadas las columnas `B` y `C`: en el paso 2, la primera fila era `calib_outside`. Cambia `B` y `C` en las fórmulas.
- **El mapa `burn_dnbr` sale todo negro o todo blanco.** En la expresión falta `>=` o hay una coma en lugar de un punto: tiene que ser exactamente `"dnbr@1" >= 0.06`.
- **`bd_mean` en `calib_outside` no es 0,0039.** El mapa está hecho con otro umbral o con otra capa. Revisa la expresión del paso 7.

## Ejercicio

Para tu par de imágenes y tus zonas de calibración, encuentra el umbral de dNBR con la suma de los dos errores más pequeña. Después calcula la suma de errores para el umbral 0,10 y compáralas.

:::{dropdown} Respuesta
La señal de que ha salido bien es que en la última fila de la tabla están contados todos los píxeles de las dos zonas, y que las proporciones del mapa «quemado / no quemado» por zonas coinciden con la tabla. Si tu umbral está bastante por encima de 0,10, mira cuántos días hay entre las imágenes y qué pudo cambiar en ese tiempo en el terreno no quemado.
:::

## Lo que ya sabemos hacer

- Contar los dos errores de un mapa —el quemado de más y el no detectado— para cualquier umbral.
- Elegir un umbral con los datos, con una regla escrita de antemano.
- Hacer el histograma de un ráster por zonas y sumas acumuladas en Excel.
- Convertir un mapa de números en un mapa de «sí / no» y comprobarlo por zonas.

## Qué hemos guardado

- `bustantigo/work/hist_dnbr.xlsx` y `bustantigo/work/hist_rbr.xlsx`: los histogramas por zonas;
- `bustantigo/work/threshold_dnbr.xlsx` y `bustantigo/work/threshold_rbr.xlsx`: las tablas de errores;
- `bustantigo/work/burn_dnbr.tif` y `bustantigo/work/burn_rbr.tif`: los dos mapas «quemado / no quemado»;
- `bustantigo/work/calib_burn.gpkg`: la comprobación de los mapas por zonas;
- el proyecto `bustantigo.qgz`;
- `bustantigo/log.txt`: la regla y los umbrales.

## Fuentes

1. Key C.H., Benson N.C. 2006. Landscape Assessment (LA). In: Lutes D.C. et al. FIREMON: Fire Effects Monitoring and Inventory System. Gen. Tech. Rep. RMRS-GTR-164-CD. Fort Collins, CO: USDA Forest Service, Rocky Mountain Research Station. LA 1–55. <https://research.fs.usda.gov/treesearch/24066> — tabla LA-2 de la p. LA-39.
2. Parks S.A., Dillon G.K., Miller C. 2014. A new metric for quantifying burn severity: the relativized burn ratio. *Remote Sensing* 6(3): 1827–1844. https://doi.org/10.3390/rs6031827
3. Repositorio del proyecto: plan de la investigación, `research/analysis-plan.md`, apartado 8.1.
