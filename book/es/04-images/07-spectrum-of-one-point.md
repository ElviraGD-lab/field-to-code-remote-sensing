---
title: "4.7 El espectro de un punto, antes y después"
---

> **Ruta de la investigación.** Etapa 4 de 8: imágenes comparables. Las imágenes están en una sola malla. Hoy miramos el espectro de un punto antes y después del incendio. De él saldrá la fórmula con la que buscaremos la zona quemada.

## Dónde estamos

Tenemos mucho trabajo detrás, y todo ha sido preparación. Elegimos el par de imágenes, del 3 y del 10 de abril [2]; aprendimos a leer en ellas la reflectancia con la regla de los metadatos, y juntamos las dos fechas en un solo producto, `s2_pair_20m_window`, donde cada píxel es el mismo sitio del terreno los dos días.

De la zona quemada en sí sabemos todavía poco, y todo a trozos. En la composición en color `SWIR` es pardo rojiza. En uno de sus píxeles, `B8A` bajó de 0,2367 a 0,0461: quedó la quinta parte de la reflectancia. Pero la imagen tiene doce bandas, y qué hizo el fuego con las demás todavía no lo hemos visto.

Pronto elegiremos la fórmula con la que construiremos el mapa de la zona quemada. La fórmula comprimirá los doce números de cada píxel en uno solo. Antes de comprimir nada, un ingeniero mira los datos en bruto enteros: qué hay en ellos, qué cambia mucho, qué casi no cambia. Eso es lo que hacemos hoy, con tres puntos que no están elegidos al azar.

La pregunta de hoy: **¿qué le hizo el fuego a la reflectancia de nuestra ladera, en todas las bandas a la vez?**

## Qué tendremos al final

- El espectro de un punto de la zona quemada antes y después del incendio: doce bandas, dos curvas en un mismo gráfico.
- Nuestra predicción a partir de las curvas de la biblioteca del USGS, y la respuesta de los datos: dónde se ha cumplido y dónde no.
- La relación `B12` / `B8A` en tres puntos, antes y después, y la idea clara de por qué una sola imagen «después» puede engañar.
- El argumento en el que se apoya la elección de bandas para el mapa de la zona quemada.
- Saber leer el espectro de un píxel y comprobar un indicio de zona quemada con una comparación «antes–después con control».

## Preparación

- SNAP. Si el producto `s2_pair_20m_window` no está abierto, lo abrimos: `File` → `Open Product...` → `bustantigo/work/work/s2_pair_20m_window.dim` → `Open`.
- Excel o LibreOffice Calc, y nuestro fichero `bustantigo/work/spectra_usgs.xlsx`, con las curvas de la biblioteca.
- QGIS con el proyecto `bustantigo.qgz`.
- El fichero `bustantigo/log.txt`.

## Investigación

**Para qué lo necesita el proyecto.** El mapa de la zona quemada lo construiremos con una fórmula de dos bandas. En el plan de la investigación son `B8A` y `B12` [1]. El plan está escrito de antemano, y esa elección se hizo a partir de la literatura. Hoy la comprobamos con nuestros datos: ¿es verdad que, en nuestra ladera, las dos bandas que el fuego más separa son precisamente estas? Si no lo es, tenemos que saberlo ahora, y no cuando el mapa ya esté hecho.

**Qué sabemos ya.**

*El espectro de un píxel es una curva vista en doce puntos.* Cuando dibujamos las curvas de la biblioteca del USGS, cada una tenía 2151 valores, uno por cada milésima de micrómetro. El satélite no puede hacer eso: mide la luz en doce tramos estrechos, las bandas. Sus centros los apuntamos en una tabla cuando elegimos el satélite: de `B1`, en 0,443 µm, a `B12`, en 2,202 µm. Los doce números de un píxel, colocados según su longitud de onda, son el **espectro de un punto**: la misma curva, solo que con pocos puntos.

*Cómo es la curva de la vegetación viva.* La leímos por partes en la hoja de roble. En el `red`, la clorofila absorbe, y la reflectancia es baja. Entre 0,68 y 0,75 µm está el borde rojo, una subida brusca. En el `NIR` hay una meseta: las células de la hoja reflejan mucho. En el `SWIR`, el agua de la hoja absorbe, y la reflectancia vuelve a bajar. En un arbusto pasa lo mismo, pero de forma más suave: en el campo, el espectrómetro ve también las sombras entre las ramas y el suelo que hay debajo.

*Qué sabemos de la zona quemada.* De las seis superficies de la biblioteca, solo la zona quemada tenía una reflectancia mayor en el `SWIR` que en el `NIR`. Apuntamos los números en tres sitios del espectro [4]:

| Superficie | `red`, 0,665 µm | `NIR`, 0,833 µm | `SWIR`, 2,203 µm | `SWIR` / `NIR` |
|---|---|---|---|---|
| arbusto de chamise | 0,07 | 0,25 | 0,10 | 0,40 |
| hierba seca | 0,23 | 0,31 | 0,25 | 0,81 |
| limo seco (suelo desnudo) | 0,49 | 0,53 | 0,48 | 0,91 |
| superficie quemada | 0,03 | 0,04 | 0,16 | 4,0 |

La última columna la calculamos nosotros con la calculadora: 0,10 / 0,25 = 0,40, y así con las demás.

**La predicción.** Si nuestra ladera era matorral antes del incendio y después pasó a ser zona quemada, como en la biblioteca, en el punto de la zona quemada tiene que pasar esto:

- el `red` bajará, más o menos de 0,07 a 0,03;
- el `NIR` bajará muchísimo, unas seis veces: de 0,25 a 0,04;
- el `SWIR` hacia 2,2 µm subirá, de 0,10 a 0,16;
- el borde rojo desaparecerá: sin hojas vivas no habrá subida del `red` al `NIR`;
- la relación `SWIR` / `NIR` subirá de 0,4 a 4.

Hemos escrito la predicción antes de mirar nuestros números. Es la regla principal de una comprobación honesta: si primero miramos y después «predecimos», cualquier suposición se cumple.

**Qué opciones hay: cómo obtener el espectro de un punto.**

1. **`Spectral Explorer` en Copernicus Browser.** Ya lo hemos usado: da los números de las bandas en un área que rodeamos a mano. Pero es la media del área, no un píxel, y cada fecha es una consulta aparte.
2. **QGIS, `Identify` sobre los ficheros de las bandas.** Así leímos `B8A` en un píxel. Para 24 bandas son 24 ficheros y 24 números copiados a mano.
3. **Las chinchetas de SNAP en nuestro producto.** Una chincheta es una marca en un píxel. SNAP muestra en una tabla los números de todas las bandas en ese píxel. Nuestro producto ya tiene las dos fechas en una sola malla, así que una chincheta da a la vez 24 números: 12 bandas antes y 12 después, exactamente en el mismo sitio.

**Nuestra elección y por qué.** Las chinchetas de SNAP: un píxel, las dos fechas, todas las bandas, y una tabla que se puede pasar a Excel. Precisamente para esto llevamos las imágenes a una sola malla.

**Qué puntos y por qué precisamente tres.** Nuestra investigación es una comparación «antes–después con control»: miramos el sitio quemado antes y después del incendio y, al lado, un sitio igual que no ardió. Hoy hacemos lo mismo en pequeño, con tres píxeles:

- **`burn`**: el centro de la zona quemada. Es el mismo píxel en el que ya leímos `B8A`. Aquí vemos qué hizo el fuego.
- **`unburnt`**: la ladera a 200 m al oeste del borde de la zona quemada. Aquí no hubo fuego. Muestra el **fondo**: cómo cambia la reflectancia entre el 3 y el 10 de abril sin ningún fuego, porque son otro día, otro satélite y otro aire.
- **`terrain_cell`**: la celda del relieve en la que calculamos a mano la pendiente y la orientación. Está dentro del perímetro del incendio. La tomamos para poner a prueba la regla: ¿dentro de la zona quemada se ve lo mismo en todas partes?

**Qué nos puede engañar (y cómo nos daremos cuenta).**

- **Un punto no es un mapa.** Un píxel puede salir atípico. Por eso sacamos conclusiones sobre lo que vemos en estos puntos, y sobre la zona quemada entera, solo a partir del mapa y de su comprobación.
- **El indicio «después» sin el «antes».** Que ahora el `SWIR` sea mayor que el `NIR` no significa todavía que el sitio ardiera: quizá ya reflejaba así antes. Comprobación: el mismo punto el 3 de abril.
- **Tomar el fondo por el fuego.** La imagen del 3 de abril la tomó Sentinel-2B; la del 10 de abril, Sentinel-2A, y el aire era distinto esos días. Comprobación: el punto `unburnt`. Si allí casi todo sigue igual, los grandes cambios de `burn` los hizo el fuego.
- **Nuestra ladera no son las muestras de Estados Unidos.** La biblioteca da la forma de las curvas, no los números exactos de nuestro brezo y nuestro tojo. Por eso comparamos la predicción por el sentido y la fuerza de los cambios, no por las centésimas.

## Cómo se hace

### Paso 1. Tres puntos: coordenadas y números de píxel

**Para qué.** En SNAP, la chincheta se pone con coordenadas en grados, y el píxel lo encuentra el programa. El número de píxel lo calculamos antes nosotros mismos, a mano, y con él comprobaremos después que la chincheta ha caído donde debe. Es el mismo truco que al recortar la ventana: el número de píxel es la distancia a la esquina de la ventana dividida entre 20 m.

**Data**

- Esquina de la ventana del producto: x = 686000, y = 4804900; píxel de 20 m. Las columnas se cuentan desde el borde izquierdo, y las filas, desde el borde superior, empezando por cero.
- Sistema de coordenadas del producto: WGS 84 / UTM, zona 29 (`EPSG:32629`) [2].

1. Para cada punto calculamos la columna, (x − 686000) / 20, y la fila, (4804900 − y) / 20. Quitamos la parte decimal: ese es el número de píxel.

| Punto | x | y | columna | fila |
|---|---|---|---|---|
| `burn` | 688550 | 4802050 | (2550 / 20 = 127,5) → 127 | (2850 / 20 = 142,5) → 142 |
| `terrain_cell` | 688474 | 4801954 | (2474 / 20 = 123,7) → 123 | (2946 / 20 = 147,3) → 147 |
| `unburnt` | 687410 | 4802490 | (1410 / 20 = 70,5) → 70 | (2410 / 20 = 120,5) → 120 |

2. La chincheta la ponemos en el centro del píxel, no en cualquier parte de él: así no quedará en el límite entre dos vecinos. El centro del píxel 127 es 127,5; en metros, 686000 + 127,5 × 20 = 688550. Así obtenemos los centros de los tres píxeles.

SNAP pide las coordenadas de la chincheta en grados, así que pasamos los metros a grados en QGIS. En el proyecto `bustantigo.qgz` abrimos la tabla de cualquier capa vectorial, por ejemplo `effis_294223`: botón derecho en la capa → `Open Attribute Table` → `Open Field Calculator`. No marcamos ninguna casilla. En el cuadro de la expresión escribimos `y(transform(make_point(688550, 4802050), 'EPSG:32629', 'EPSG:4326'))` y leemos en la línea `Preview` la latitud: `43.347648`. Cambiamos la primera letra `y` por `x` y leemos la longitud: `-6.673619`. Aquí `make_point` pone un punto con dos números, `transform` lo pasa de los metros de nuestro sistema `EPSG:32629` a los grados de `EPSG:4326`, e `y` y `x` sacan del punto la latitud y la longitud. `Preview` muestra más cifras: tomamos seis decimales. Calculamos igual los otros dos puntos y pulsamos `Cancel`: en la tabla no escribimos nada.

Esto es lo que sale:

| Punto | centro del píxel, x, y | `Latitude` | `Longitude` |
|---|---|---|---|
| `burn` | 688550, 4802050 | 43.347648 | -6.673619 |
| `terrain_cell` | 688470, 4801950 | 43.346769 | -6.674640 |
| `unburnt` | 687410, 4802490 | 43.351892 | -6.687523 |

La longitud al oeste de Greenwich se escribe con signo menos.

**Comprobación.** El píxel `burn` es el 127, 142: el mismo que comprobamos al llevar las imágenes a una sola malla. Es decir, sus números ya los conocemos: `B8A`, 0,2367 y 0,0461.

### Paso 2. Abrimos la imagen y la ventana de las chinchetas

**Para qué.** La chincheta se ve sobre la imagen, y sus números SNAP los muestra en una ventana aparte: `Pin Manager`.

1. En `Product Explorer` desplegamos el producto `s2_pair_20m_window` → `Bands` y abrimos `B8A_post` con doble clic. En ella, la zona quemada es oscura: en el `NIR`, después del incendio, casi no refleja.
2. Menú `View` → `Tool Windows` → `Pin Manager`. Abajo se abre la ventana `Pin Manager`, con una tabla vacía y unos botones.

**Comprobación.** La ventana se ha abierto, y en la cabecera de la tabla están las columnas `X` e `Y`. Todavía no hay filas.

### Paso 3. Tres chinchetas

**Para qué.** Fijar tres píxeles para leer sus números sin el ratón y sin riesgo de pasar al píxel vecino.

1. En `Pin Manager` pulsamos el botón `Create and add new pin` (su nombre aparece al pasar el ratón por encima). Se abre la ventana `New Pin`.
2. `Name`: `burn`. `Label`: `burn`.
3. `Latitude`: `43.347648`. `Longitude`: `-6.673619`. Debajo hay unos campos grises, `Pixel X` y `Pixel Y`: no los tocamos ni miramos sus números. El píxel de la chincheta lo encontrará SNAP cuando pulsemos `OK`, y lo comprobaremos en la tabla.
4. `OK`.
5. Otra vez `Create and add new pin`: `Name` y `Label`, `terrain_cell`; `Latitude`, `43.346769`; `Longitude`, `-6.674640`; `OK`.
6. Otra vez: `Name` y `Label`, `unburnt`; `Latitude`, `43.351892`; `Longitude`, `-6.687523`; `OK`.

![Figura 1. Ventana New Pin: nombre y etiqueta burn, Latitude 43.347648, Longitude −6.673619, las coordenadas del centro del píxel en grados](../../images/ch04-07-new-pin.jpg)

**Comprobación.** En la tabla hay tres filas. En las columnas `X` e `Y`, alrededor de 127.5 y 142.5, 123.5 y 147.5, 70.5 y 120.5; la tercera cifra decimal puede variar, porque SNAP pasa él mismo los grados a píxeles. La parte entera tiene que coincidir exactamente con nuestros números: 127 y 142, 123 y 147, 70 y 120. Sobre la imagen `B8A_post` hay tres iconos: `burn` y `terrain_cell` dentro de la mancha oscura de la zona quemada, y `unburnt` más al oeste, en la ladera clara.

Aquí han coincidido dos caminos independientes: nuestra aritmética en metros y la conversión de SNAP desde los grados. Si dan el mismo píxel, no nos hemos equivocado ni en las coordenadas ni en los números.

### Paso 4. Los números de todas las bandas en la tabla

**Para qué.** De momento, la tabla solo muestra dónde están las chinchetas. Le pedimos que muestre qué hay en esos píxeles.

1. En `Pin Manager` pulsamos el botón `Filter pixel data to be displayed in table`. Se abre una ventana con la lista de todas las bandas del producto y sus casillas.
2. Pulsamos `Select none`: se desmarcan todas las casillas. El producto tiene más de cincuenta capas, y la mayoría no nos hacen falta ahora.
3. Marcamos las doce bandas del 3 de abril: `B1_pre`, `B2_pre`, `B3_pre`, `B4_pre`, `B5_pre`, `B6_pre`, `B7_pre`, `B8_pre`, `B8A_pre`, `B9_pre`, `B11_pre`, `B12_pre`.
4. Marcamos las mismas doce bandas del 10 de abril: de `B1_post` a `B12_post`. Las capas auxiliares —`quality_scene_classification`, `B_detector_footprint`, `B_nodata` y otras— no las marcamos.
5. `OK`.

**Comprobación.** A la derecha de la tabla han aparecido 24 columnas con los nombres de las bandas. En la fila `burn` están `B8A_pre`, 0.2367, y `B8A_post`, 0.0461. Son los números que ya leímos en este píxel. Si son otros, la chincheta no está en el píxel correcto: hay que revisar `X` e `Y`.

Recorremos con la vista la fila `burn` de izquierda a derecha, de `B1_pre` a `B12_pre`. Los números son pequeños en las primeras bandas, crecen de golpe hacia `B6`–`B8A` y vuelven a bajar hacia `B12`. Es la curva de la vegetación viva, solo que escrita con doce números. Ahora, la serie `B1_post` … `B12_post`: los números son pequeños casi en todas partes, y solo al final, en `B11` y `B12`, son claramente mayores. Ya en la tabla se ve que la subida del centro ha desaparecido. Para verlo entero, hacemos un gráfico.

![Figura 2. Las chinchetas burn y unburnt sobre B8A_post (a la izquierda) y B8A_pre (a la derecha); abajo, Pin Manager: X, Y, Lon, Lat y los números de las bandas en los tres píxeles. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-07-pins-on-b8a.jpg)

### Paso 5. La tabla en Excel

**Para qué.** En Excel dibujaremos las curvas y calcularemos las relaciones entre bandas, igual que hicimos con las curvas de la biblioteca.

1. En la tabla de `Pin Manager` hacemos clic en la fila `burn` y después, con la tecla `Shift` pulsada, en la fila `unburnt`. Quedan seleccionadas las tres filas.
2. Botón derecho sobre las filas seleccionadas → `Copy selected data to clipboard`.
3. Abrimos Excel, con un libro nuevo en blanco. Hacemos clic en la celda `A1` y pegamos: `Cmd+V` en macOS, `Ctrl+V` en Windows y Linux.
4. Guardamos: `File` → `Save As…`, carpeta `bustantigo/work/`, nombre `pin_spectra`, formato `Excel Workbook (.xlsx)`.

En LibreOffice Calc, al pegar se abre la ventana `Text Import`: separador, `Tab`; `OK`.

**Comprobación.** En la primera fila están los nombres de las columnas, entre ellos `B1_pre` … `B12_pre` y `B1_post` … `B12_post`; debajo, las tres filas de las chinchetas. Los números son los mismos que en `Pin Manager`.

### Paso 6. Las curvas del punto de la zona quemada

**Para qué.** Ver el espectro de antes y el de después como dos líneas y compararlas con la predicción.

**Data**

- Centros de las bandas de Sentinel-2 en µm, de nuestra tabla de bandas: B1 0,443; B2 0,493; B3 0,560; B4 0,665; B5 0,704; B6 0,741; B7 0,783; B8 0,833; B8A 0,865; B9 0,945; B11 1,614; B12 2,202.

1. Abajo, en el libro, pulsamos `+`, y aparece una hoja nueva. Doble clic en su nombre, escribimos `burn_curves` y pulsamos `Return` (en Windows y Linux, `Enter`).
2. En `A1` escribimos `wavelength_um`; en `B1`, `pre`; en `C1`, `post`.
3. En `A2` … `A13` escribimos los doce centros de las bandas por orden, de `0.443` a `2.202`.
4. Volvemos a la primera hoja. En la fila `burn` seleccionamos las doce celdas bajo los encabezados de `B1_pre` a `B12_pre` (van seguidas) y las copiamos: `Cmd+C` (`Ctrl+C`).
5. En la hoja `burn_curves`, botón derecho en `B2` → `Paste Special…` → casilla `Transpose` → `OK`. La fila de doce números queda en columna.
6. Del mismo modo pasamos a `C2` las doce celdas de la fila `burn` de `B1_post` a `B12_post`: `Paste Special…` → `Transpose`.
7. Seleccionamos `A1:C13`. `Insert` → `Chart` → `X Y (Scatter)` → `Scatter with Straight Lines and Markers`.
8. Ponemos títulos a los ejes, como en las curvas de la biblioteca: `Chart Design` → `Add Chart Element` → `Axis Titles`. El horizontal, `wavelength, um`; el vertical, `reflectance (0-1)`.

El tipo tiene que ser de dispersión, `X Y (Scatter)`: así los puntos se colocan según las longitudes de onda de la columna `A`, y las distancias entre bandas son las reales. Entre `B9` y `B11` hay un hueco de 0,67 µm: ahí el satélite no tiene bandas.

En Excel para Windows: `Insert` → icono `Insert Scatter (X, Y) or Bubble Chart` → `Scatter with Straight Lines and Markers`. En LibreOffice: `Edit` → `Paste Special` → `Paste Special…` → casilla `Transpose`; el gráfico, `Insert` → `Chart…` → `XY (Scatter)` → `Points and Lines` → `Finish`.

**Comprobación.** Dos líneas de doce puntos cada una. Abrimos al lado la hoja `spectra_chart` de `spectra_usgs.xlsx` y comparamos.

- La línea `pre` repite la forma del arbusto de la biblioteca: baja en la parte visible, una subida brusca de `B4` a `B7` —el borde rojo—, una meseta en el `NIR` en torno a 0,22–0,24 y una bajada hacia `B12`.
- La línea `post` está baja casi en todas partes, sin borde rojo, y solo sube suavemente en el `SWIR`, hasta 0,12 en `B12`. Se parece a la curva de la superficie quemada de la biblioteca.
- En el último punto, `B12`, las dos líneas casi se juntan.

![Figura 3. Espectro del punto burn: el 3 de abril (pre), una curva de vegetación con borde rojo y meseta en el NIR; el 10 de abril (post), baja en todas partes, con subida solo en el SWIR; en B12 las líneas casi se juntan](../../images/ch04-07-burn-curves.jpg)

Lo último es una sorpresa. Volveremos a ello.

### Paso 7. La relación `B12` / `B8A`

**Para qué.** Reducir la diferencia principal a un solo número: qué hay más en el píxel, `SWIR` o `NIR`. En la biblioteca, esta relación era 4 en la zona quemada, 0,4 en el arbusto y menor que 1 en la hierba y en el suelo.

1. Primera hoja. A la derecha de la última columna rellenada, en la fila de los encabezados, escribimos `ratio_pre`, y en la celda siguiente, `ratio_post`.
2. Bajo `ratio_pre`, en la fila `burn`: escribimos `=`, hacemos clic en la celda `B12_pre` de esa fila, escribimos `/`, hacemos clic en la celda `B8A_pre` de esa fila y pulsamos `Return`.
3. Bajo `ratio_post`, igual: `=` → celda `B12_post` → `/` → celda `B8A_post` → `Return`.
4. Seleccionamos las dos celdas nuevas y arrastramos hacia abajo el cuadradito de la esquina inferior derecha de la selección, hasta las filas `terrain_cell` y `unburnt`.
5. `Home` → botón `Decrease Decimal`, hasta que queden dos decimales. Guardamos: `Cmd+S` (`Ctrl+S`).

**Comprobación.**

| Punto | `ratio_pre` | `ratio_post` |
|---|---|---|
| `burn` | 0,50 | 2,54 |
| `terrain_cell` | 1,12 | 1,53 |
| `unburnt` | 0,44 | 0,40 |

Un número lo comprobamos con la calculadora: en `burn`, 0,1171 / 0,0461 = 2,54.

![Figura 4. La hoja pins de pin_spectra.xlsx: tres chinchetas, 24 bandas y dos columnas nuevas, ratio_pre y ratio_post](../../images/ch04-07-pin-spectra-table.jpg)

Miramos la columna `ratio_pre`. En `burn` y `unburnt`, 0,50 y 0,44: casi como el arbusto de la biblioteca, 0,40. Pero en `terrain_cell`, 1,12. Ya antes del incendio, en esta celda el `SWIR` era mayor que el `NIR`. En la biblioteca, solo la zona quemada reflejaba así; en la hierba seca y en el suelo desnudo, la relación era menor que 1.

### Paso 8. Los puntos y el perímetro del incendio

**Para qué.** Hemos dicho que dos puntos están «dentro de la zona quemada» y que uno «no ardió». Lo comprobamos, no a ojo, sino con el perímetro del incendio de la base de EFFIS [3], que tenemos en el proyecto.

1. QGIS, proyecto `bustantigo.qgz`. En el panel de capas activamos `effis_294223`.
2. Abajo, en la ventana de QGIS, en el campo `Coordinate`, borramos lo que haya, escribimos `688474,4801954` y pulsamos Enter. Al lado, en el campo `Scale`, escribimos `1:2000` y volvemos a pulsar Enter.
3. Activamos la herramienta `Identify Features` y hacemos clic en el centro del mapa.
4. Repetimos los puntos 2 y 3 para `688550,4802050` y para `687410,4802490`.

**Comprobación.** Para `688474,4801954` y `688550,4802050`, en el panel `Identify Results` aparece un objeto de la capa `effis_294223`, y en su campo `FIREDATE`, el 6 de abril de 2026. Para `687410,4802490` no aparece ningún objeto de la capa `effis_294223`: el punto está fuera del perímetro. Si en el proyecto hay rásteres activados, sus filas aparecerán en el panel: no cuentan.

### Paso 9. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Spectrum of one point — <today's date>
- product: work/work/s2_pair_20m_window.dim; pins (lat, lon): burn 43.347648, -6.673619; terrain_cell 43.346769, -6.674640; unburnt 43.351892, -6.687523
- Pin Manager X, Y: burn ..., ...; terrain_cell ..., ...; unburnt ..., ...
- burn, pre / post: B4 ... / ..., B8A ... / ..., B11 ... / ..., B12 ... / ...
- B12/B8A pre / post: burn ... / ...; terrain_cell ... / ...; unburnt ... / ...
- EFFIS 294223: burn and terrain_cell inside, unburnt outside
- table and chart: work/pin_spectra.xlsx (sheet burn_curves)
```

En lugar de `...` escribimos nuestros números de la tabla.

## Qué ha salido y qué significa

**La predicción y los datos.** Ponemos uno al lado de otro lo que predijimos con la biblioteca y lo que ha dado el punto `burn`.

| | predicción según la biblioteca | punto `burn`, del 3 al 10 de abril |
|---|---|---|
| `red` (`B4`) | bajará, 0,07 → 0,03 | bajó: 0,0699 → 0,0294 |
| `NIR` (`B8A`) | bajará unas seis veces, 0,25 → 0,04 | bajó cinco veces: 0,2367 → 0,0461 |
| `SWIR` 2,2 µm (`B12`) | subirá, 0,10 → 0,16 | casi no cambió: 0,1192 → 0,1171 |
| borde rojo | desaparecerá | desapareció: de `B4` a `B7` iba de 0,07 a 0,21; ahora, de 0,03 a 0,04 |
| `SWIR` / `NIR` | 0,4 → 4 | 0,50 → 2,54 |

Casi todo se ha cumplido, en el sentido y en la fuerza. La ladera carbonizada se oscureció en la parte visible, perdió el borde rojo y casi dejó de reflejar el `NIR`. El fuego mató las hojas, y con ellas se fue todo lo que hace que la curva de la vegetación sea como es.

**La sorpresa: `B12`.** Esperábamos que el `SWIR` subiera, y se ha quedado donde estaba. Por qué, con un solo punto no se puede decir. Solo podemos nombrar lo que pudo pasar: nuestro matorral ya reflejaba antes del incendio más en el `SWIR` que el arbusto de la biblioteca (0,12 frente a 0,10); en un píxel de 20 × 20 m, después del incendio, se mezclan carbón, ceniza, suelo y tallos sin quemar; la muestra de zona quemada de la biblioteca no es nuestra ladera. Lo importante es otra cosa: la relación ha subido de todos modos cinco veces, porque el `NIR` se ha hundido. Es decir, en nuestra ladera el trabajo principal de la pareja de bandas lo hace `B8A`, y `B12` sirve de apoyo, porque casi no se mueve. Cómo se comporta `B12` en toda la zona quemada lo veremos en el mapa.

**La respuesta a la pregunta de hoy.** Lo que más cambió el fuego fue el `NIR`, las bandas `B8`, `B8A` y `B7`: la reflectancia bajó cinco veces. Las bandas visibles `B2`–`B4` bajaron entre una vez y media y dos veces y media. `B11` bajó a menos de la mitad, de 0,2188 a 0,0975. Y `B12` casi no cambió. Una fórmula que compara `B8A` y `B12` toma la banda que el fuego más cambia y la banda que casi no toca. En nuestra ladera se ha confirmado la elección del plan de la investigación.

**El control: la ladera no quemada.** Aquí `B8A` incluso subió un poco, de 0,2227 a 0,2412, y la relación casi no cambió: 0,44 y 0,40. Es el fondo, la diferencia entre dos días y dos satélites. Al lado de los cambios de `burn` es pequeño: así que esos cambios los hizo el fuego, no la imagen.

**La prueba de la regla: la celda del relieve.** Está dentro del perímetro del incendio, pero cambió poco: `B8A` bajó de 0,1773 a 0,1344, una cuarta parte, no cinco veces. Y ya antes del incendio la relación aquí era 1,12, mayor que 1. La regla «si el `SWIR` es mayor que el `NIR`, es zona quemada», aplicada a la sola imagen del 10 de abril, la habría llamado zona quemada. Pero ya tenía ese aspecto el 3 de abril. Qué había aquí antes del incendio no lo sabemos: en nuestras seis superficies, ni la hierba ni el suelo tenían una relación así. Quizá restos de una zona quemada antigua, quizá roca o una mezcla. Es una pregunta para la fotografía aérea: con ella elegiremos más adelante los sitios de referencia de suelo desnudo, hierba y matorral.

La conclusión para el mapa es sencilla e importante: **la zona quemada se busca por el cambio entre fechas, no en una sola imagen «después»**. Y otra más: el perímetro de EFFIS no es nuestro mapa. Dentro de él hay sitios que el fuego cambió poco, y la comprobación de nuestro mapa tendrá que tenerlo en cuenta.

**Límites del resultado.** Tres píxeles no son la zona quemada entera. Un píxel puede ser atípico, y 20 m son una mezcla de todo lo que hay en la ladera. Las conclusiones de hoy hablan del sentido de los cambios y del método, no de la superficie ni de la intensidad del incendio.

## Tres preguntas

1. ¿Por qué no se puede buscar la zona quemada en una sola imagen «después», con la regla «`B12` mayor que `B8A`»?

   :::{dropdown} Respuesta
   Así reflejan también sitios que no ardieron o que ya tenían ese aspecto antes: en la celda del relieve, la relación era 1,12 ya el 3 de abril. La regla, aplicada a una sola imagen, llamaría zona quemada a un sitio así. Lo único fiable es el cambio entre fechas.
   :::

2. La predicción decía que `B12` subiría, y no cambió. ¿Significa eso que la pareja `B8A` y `B12` no sirve para nuestra ladera?

   :::{dropdown} Respuesta
   Sí sirve. La relación `B12` / `B8A` subió igualmente cinco veces, porque `B8A` bajó cinco veces. La pareja funciona cuando una banda cambia mucho y la otra no. En nuestra ladera cambia mucho `B8A`, y `B12` sirve de apoyo.
   :::

3. ¿Para qué un punto en la ladera no quemada, si ya vemos que la zona quemada ha cambiado?

   :::{dropdown} Respuesta
   Para separar el fuego del fondo. Entre el 3 y el 10 de abril cambiaron el día, el satélite y el aire, y eso cambia la reflectancia también sin fuego. El punto no quemado muestra cuánto: allí `B8A` casi no cambió, y `B1` subió más que en la zona quemada. Es decir, la bajada de `B8A` en la zona quemada viene del fuego, y la subida de `B1`, del aire.
   :::

## Por qué podemos fiarnos

- **Dos caminos independientes han llevado al mismo píxel.** Los números de píxel los calculamos a mano a partir de los metros, y SNAP, a partir de los grados, y coinciden.
- **Los números cuadran con el trabajo anterior.** En `burn`, la tabla ha dado `B8A_pre` 0.2367 y `B8A_post` 0.0461: los mismos números que leímos en los ficheros de las imágenes y en `Pixel Info`.
- **La predicción está escrita antes de los datos.** Comparamos con lo que predijimos de antemano, en lugar de ajustar la explicación a lo que vimos.
- **Hay control.** El punto no quemado ha mostrado cuánto cambia todo sin fuego.
- **Los puntos están comprobados con el perímetro de EFFIS** en QGIS: dos dentro y uno fuera.
- **La relación está comprobada con la calculadora:** 0,1171 / 0,0461 = 2,54.

## Dato curioso

Miremos en la tabla `B1`, la banda más azul, de 0,443 µm. Subió tanto en el punto de la zona quemada (de 0,0216 a 0,0312) como en la ladera no quemada (de 0,0062 a 0,0205) [2]. El fuego no tiene nada que ver: en la ladera no quemada, `B1` subió incluso más. Es la banda más «del aire»: en ella hay más luz dispersada por el aire que en ninguna otra; lo vimos cuando comparamos la reflectancia en el techo de la atmósfera con la reflectancia de superficie. La diferencia entre dos días en `B1` habla más del aire que del terreno. Es un buen ejemplo de para qué hace falta un punto de control: sin él, la subida de `B1` se atribuiría fácilmente al fuego.

## Trucos de programador

- **La chincheta, en el centro del píxel.** Coordenadas del centro, no de la esquina: así la chincheta no queda en el límite entre dos píxeles. Un número de píxel con medio, 127.5, en la tabla es la prueba de que ha salido así.
- **Primero, `Select none`.** El producto tiene más de cincuenta capas; marcamos solo las bandas que hacen falta.
- **La tabla de chinchetas se copia a Excel entera:** botón derecho → `Copy selected data to clipboard`.
- **Una fila se convierte en columna** con `Paste Special…` → `Transpose`.

## Términos nuevos

| Término | Qué es |
|---|---|
| chincheta (`pin`) | marca en un píxel de un producto de SNAP; guarda las coordenadas y muestra los números de las bandas en ese píxel |
| `Pin Manager` | ventana de SNAP con la tabla de chinchetas del producto |
| espectro de un punto | la reflectancia de un píxel en todas las bandas, colocada según la longitud de onda: una curva de reflectancia vista en doce puntos |
| fondo | cambio de la reflectancia entre fechas sin fuego: otro día, otro satélite, otro aire |
| punto de control | sitio parecido al que se estudia en el que no ha pasado nada; muestra el fondo |

## Errores posibles

**La chincheta ha caído lejos de la zona quemada, y `X` e `Y` no son los esperados.** Se han confundido `Latitude` y `Longitude`, o se ha perdido el signo menos de la longitud. En nuestro caso, la latitud es 43,…, y la longitud, −6,….

**En la fila `burn` no aparecen 0.2367 y 0.0461.** La chincheta está en el píxel vecino: comprueba `X` e `Y`. El número se puede corregir directamente en la tabla, con un doble clic en la celda.

**En Excel no hay fila con los nombres de las columnas, solo números.** Se han copiado solo las filas de las chinchetas. Pégalas a partir de la segunda fila y escribe en la primera los nombres de las columnas tal como aparecen en la cabecera de `Pin Manager`.

**A la derecha de la tabla no hay columnas de bandas.** El filtro no se ha aplicado: vuelve a `Filter pixel data to be displayed in table`, marca las 24 bandas y pulsa `OK`.

**En el eje X del gráfico salen los números de punto 1, 2, 3…** Se ha elegido otro tipo de gráfico. Hace falta `X Y (Scatter)`: así, en el eje X van las longitudes de onda de la columna `A`.

**`Identify Results` está vacío para un punto dentro de la zona quemada.** La capa `effis_294223` está desactivada, o en la lista `Mode`, abajo en el panel, no pone `Top Down`.

## Pruébalo con tus datos

Haz para tu incendio la misma comparación «antes–después con control»: una chincheta en el centro de la zona quemada y otra en una ladera parecida, no quemada, cerca. Primero escribe la predicción a partir de las curvas de la biblioteca, y después dibujen las curvas. ¿Qué banda ha cambiado más en tu incendio? ¿Se ha cumplido la predicción para `B12`? Busca dentro del perímetro un sitio donde el `SWIR` ya fuera mayor que el `NIR` antes del incendio.

## Tres ejercicios

1. ¿Cuántas veces bajó `B4` en el punto de la zona quemada, y qué le pasó en la ladera no quemada?

   :::{dropdown} Respuesta
   En la zona quemada bajó de 0,0699 a 0,0294, 2,4 veces (0,0699 / 0,0294 = 2,38). En la ladera no quemada, `B4` subió: de 0,0451 a 0,0520.
   :::

2. ¿Qué número hay en el fichero de la banda `B8A` del 10 de abril en el punto de la zona quemada, si la reflectancia es 0,0461? Recuerda la regla de los metadatos de la imagen.

   :::{dropdown} Respuesta
   Número = (reflectancia + 0,1) × 10 000 = (0,0461 + 0,1) × 10 000 = 1461.
   :::

3. Busca en la tabla de la biblioteca cuántas veces es mayor la reflectancia del arbusto en el `NIR` que en el `red`. ¿Y en el punto `burn` el 3 de abril, cuántas veces es mayor `B8A` que `B4`?

   :::{dropdown} Respuesta
   En el arbusto, 0,25 / 0,07 ≈ 3,6 (con los números redondeados de la tabla; sin redondear, 3,9). En el punto `burn`, 0,2367 / 0,0699 ≈ 3,4. Por este rasgo, nuestra ladera se parecía mucho antes del incendio al arbusto de la biblioteca.
   :::

## Lo que ya sabemos hacer

- Poner una chincheta en el centro del píxel que queremos y comprobarla por dos caminos: en metros y en grados.
- Leer el espectro de un píxel en dos fechas y ver qué bandas ha cambiado el fuego.
- Escribir la predicción antes de los datos y comparar con ella el resultado con honestidad.
- Separar el fuego del fondo con un punto de control: hacer un «antes–después con control» en pequeño.
- No fiarnos de un indicio de zona quemada en una sola imagen hasta ver cómo era el sitio antes del incendio.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| las chinchetas `burn`, `terrain_cell` y `unburnt` | en el producto `bustantigo/work/work/s2_pair_20m_window.dim`. SNAP las guarda en el producto; al cerrarlo, pregunta si guardar los cambios: `Yes` |
| la tabla, las curvas y las relaciones | `bustantigo/work/pin_spectra.xlsx` |
| los números | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [SN]: ESA. SNAP Help: Pin Management (ayuda integrada de SNAP 14, menú `Help`).

1. Repositorio del proyecto: plan de la investigación, apartado 8.1: NBR = (B8A − B12) / (B8A + B12). <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/blob/main/research/analysis-plan.md> — consultado el 17 de diciembre de 2026.
2. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tesela T29TPJ: productos del 3 de abril de 2026 (Sentinel-2B) y del 10 de abril de 2026 (Sentinel-2A); sistema de coordenadas `EPSG:32629`. Contains modified Copernicus Sentinel data (2026).
3. EFFIS. Burnt areas, `effis_layer.zip`: perímetro del incendio 294223. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> — descargado el 2 de diciembre de 2026.
4. Kokaly, R. F. et al., 2017. USGS Spectral Library Version 7 Data. https://doi.org/10.5066/F7RR1WDJ — curvas del arbusto, la hierba seca, el limo seco y la superficie quemada.
