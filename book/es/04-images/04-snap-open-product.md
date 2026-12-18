---
title: "4.4 SNAP: abrir el producto"
---

> **Ruta de la investigación.** Etapa 4 de 8: imágenes comparables. Los productos están en el disco. Hoy los abrimos en SNAP y leemos los metadatos de cada imagen. En ellos se ve si estas dos imágenes se pueden comparar.

## Dónde estamos

Las dos imágenes del par están en nuestro disco, en `bustantigo/data/s2_<date>/`: la del 3 de abril, antes del incendio, y la del 10 de abril, después. Sabemos qué hay dentro de la carpeta `.SAFE`: las bandas en tres tamaños de píxel, las máscaras, los metadatos del producto, `MTD_MSIL2A.xml`, y los metadatos de la tesela, `MTD_TL.xml`.

Hasta ahora, todo lo que sabemos de las imágenes lo hemos leído en sus nombres y en las fichas del navegador: las dos son de nivel L2A, de la órbita `R037` y de la tesela `T29TPJ`, y están procesadas con la misma versión del programa. Con eso elegimos el par. Pero el nombre es como la etiqueta de la portada. Los metadatos propiamente dichos todavía no los hemos abierto.

Hoy los abrimos. Para eso necesitamos un programa que sepa leer los productos Sentinel-2 enteros: SNAP. La pregunta de hoy: **¿qué sabe la imagen de sí misma, y podemos comprobar con sus metadatos que nuestras dos imágenes son comparables?**

## Qué tendremos al final

- SNAP instalado, con los dos productos abiertos.
- Sabremos dónde guarda SNAP la información del producto: la ventana `Information` y la rama `Metadata`.
- Los metadatos de las dos imágenes, reunidos en una sola tabla de «antes» y «después».
- Sabremos en qué es igual el par, en qué se diferencia y qué significa eso para el mapa de la zona quemada.

## Preparación

- Unos 2 GB de espacio libre para SNAP.
- Las dos carpetas `.SAFE` en `bustantigo/data/s2_<date>/`.
- El fichero `bustantigo/log.txt`.

## Investigación

**Para qué lo necesita el proyecto.** El mapa de la zona quemada lo construiremos comparando dos imágenes píxel a píxel: cómo estaba un sitio el 3 de abril y cómo estaba el 10. Esa comparación es honesta solo si las dos imágenes se han tomado de la misma manera. Si no, la diferencia en los números puede no venir del fuego, sino de la forma en que se tomaron.

¿Qué tiene que coincidir exactamente? Vamos por partes, porque cada condición tiene su motivo.

- **El nivel de procesamiento.** L1C es la reflectancia en el techo de la atmósfera; L2A, la reflectancia de superficie. Si comparamos L1C con L2A, en la diferencia entra el aire.
- **La versión de procesamiento.** La ESA cambia de vez en cuando el programa que convierte los datos en bruto en un producto. La misma imagen procesada con versiones distintas da números algo distintos.
- **La órbita y la dirección de vuelo.** Desde la misma órbita, el satélite mira la ladera desde el mismo lado y con el mismo ángulo, y pasa sobre ella a la misma hora del día. Las sombras dependen del Sol: en una semana casi no se ha movido, así que las sombras cayeron casi igual sobre la ladera.
- **La malla.** Para comparar píxel con píxel, los píxeles de las dos imágenes tienen que estar en el mismo sistema de coordenadas y en la misma malla.

Parte de esto ya lo sabemos por el nombre. Pero el nombre se forma a partir de los metadatos, y los metadatos son la fuente original. Además, en ellos hay cosas que no están en el nombre: la dirección de vuelo, el sistema de coordenadas, la hora exacta de la toma de nuestra tesela. Así que lo comprobamos en los metadatos.

**Por qué SNAP.** Los metadatos son un fichero de texto, y se pueden abrir con cualquier editor. Pero tienen cientos de líneas, y buscar a ojo lo que hace falta es lento y poco fiable. QGIS sabe mostrar las bandas, pero no ordena los metadatos de Sentinel-2. SNAP (Sentinel Application Platform) lo hace la Agencia Espacial Europea precisamente para las imágenes Sentinel. Lee la carpeta `.SAFE` por sí solo: muestra las bandas y ordena los metadatos en un árbol en el que cada fila tiene su nombre. Todos los pasos siguientes con las imágenes —una sola malla, el espectro de un punto, los índices— también los haremos en SNAP. El programa es gratuito y funciona en Windows, Mac y Linux; ahora mismo, en la web de la ESA está la versión 14.0.0 [1].

**Qué nos puede engañar.**

- **La nubosidad de los metadatos es la de toda la escena.** Es la proporción de nubes en todo el cuadrado de unos 110 × 110 km. De nuestra ladera no dice nada; las nubes sobre la zona de interés las comprobamos a ojo.
- **No hay una hora de toma, sino dos.** El satélite no toma un cuadrado, sino una franja larga, mientras vuela de norte a sur. En el nombre del producto y en los metadatos del producto está el inicio de toda la franja. Nuestra tesela la tomó más tarde, y esa hora está en los metadatos de la tesela. Para la ladera importa la segunda.
- **La hora está en UTC.** En abril, la hora local de Asturias va dos horas por delante.
- **Los dos satélites son gemelos, pero no copias.** Sentinel-2A y Sentinel-2B vuelan por la misma órbita, pero cada uno tiene su propio instrumento, y sus bandas se diferencian un poco en longitud de onda [2]. Si las imágenes del par las tomaron satélites distintos, lo apuntaremos.

## Cómo se hace

### Paso 1. Instalamos SNAP

**Para qué.** Tener el programa con el que trabajaremos con las imágenes hasta el final del libro.

1. Abrimos la página de descarga de SNAP: <https://step.esa.int/main/download/snap-download/>.
2. En la tabla buscamos la fila **Sentinel Toolboxes**. Incluye herramientas para imágenes de radar y ópticas; las ópticas son las que necesitamos para Sentinel-2 [1]. En esa fila tomamos el instalador para nuestro sistema:
   - **Windows**: un fichero `.exe`;
   - **Mac**: un fichero `.dmg`. Hay dos: uno para procesadores Apple (ARM) y otro para Intel. Qué procesador tiene el ordenador se ve en el menú Apple → `About This Mac`, en la fila `Chip` o `Processor`;
   - **Linux**: un fichero `.sh`.
3. Ejecutamos el fichero descargado y seguimos el instalador, aceptando las opciones por defecto. Si el instalador propone configurar Python, lo saltamos: en este libro no hace falta programar.
4. Abrimos SNAP. **Mac:** carpeta `Applications` → `esa-snap` → `snap`. **Windows:** menú `Start` → `SNAP`. **Linux:** el icono de SNAP en el menú de programas.

**Comprobación.** Se ha abierto la ventana de SNAP. A la izquierda está el panel `Product Explorer`, la lista de productos abiertos, de momento vacía. Si no aparece el panel, lo abrimos con el menú `View` → `Tool Windows` → `Product Explorer`.

### Paso 2. Abrimos el producto del 3 de abril

**Para qué.** Cargar en SNAP el producto entero: todas las bandas y los metadatos.

El producto es una carpeta, y SNAP abre un fichero. ¿Qué fichero elegimos? Aquel a partir del cual el programa encontrará todo lo demás: los metadatos, `MTD_MSIL2A.xml` [3]. Ahí está escrito dónde está cada banda y cada máscara.

1. Menú `File` → `Open Product...`.
2. En la ventana `Open Product` vamos a `bustantigo/data/s2_<date>/` y entramos en la carpeta `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE`.
3. Dentro elegimos el fichero `MTD_MSIL2A.xml` y pulsamos `Open`.

![Ventana Open Product de SNAP: abierta la carpeta del producto del 3 de abril y elegidos los metadatos MTD_MSIL2A.xml](../../images/ch04-04-open-product.jpg)

Abrirlo tarda hasta un minuto: SNAP lee los metadatos y, a partir de ellos, monta el producto.

**Comprobación.** En `Product Explorer` ha aparecido la fila `[1] S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931`. `[1]` es el número del producto en SNAP: los productos se numeran por orden de apertura.

### Paso 3. Qué hay dentro del producto en SNAP

**Para qué.** Comparar lo que muestra SNAP con la carpeta `.SAFE` que ya recorrimos, y entender dónde está ahora cada cosa.

1. Hacemos clic en el triángulo a la izquierda de `[1]`. El producto se despliega en ramas: `Metadata`, `Index Codings`, `Vector Data`, `Tie-Point Grids`, `Bands`, `Masks`. Hoy necesitamos dos: `Metadata` y `Bands`.
2. Desplegamos `Bands`.

![Product Explorer: el producto [1] desplegado; en la rama Bands, las carpetas de capas auxiliares y las bandas de B1 (443 nm) a B12 (2190 nm)](../../images/ch04-04-product-explorer.jpg)

**Comprobación.** Al final de la rama `Bands` están las bandas, con sus longitudes de onda: `B1 (443.0 nm)`, `B2 (490.0 nm)` … `B8A (865.0 nm)`, `B9 (945.0 nm)`, `B11 (1610.0 nm)`, `B12 (2190.0 nm)`. No está la banda `B10`: no forma parte del producto L2A. Por encima de las bandas están las carpetas de capas auxiliares: ángulos del sol y de observación (`sun`, `view`), calidad, máscaras de nubes y de nieve.

Lo importante aquí es esto. En la carpeta `.SAFE`, las bandas estaban repartidas en tres carpetas, `R10m`, `R20m` y `R60m`, y muchas estaban en más de una. SNAP muestra cada banda una sola vez, con su resolución original: `B4`, a 10 m; `B12`, a 20 m; `B9`, a 60 m. El resultado es un producto con bandas de distintos tamaños. Nos lo volveremos a encontrar cuando las llevemos a una sola malla.

### Paso 4. La ventana `Information`: lo principal del producto

**Para qué.** Antes de entrar en los metadatos, tener lo principal en una sola tabla.

1. En `Product Explorer` hacemos un clic en la fila `[1]` para seleccionarla.
2. Menú `Analysis` → `Information`.

![Ventana Information del producto del 3 de abril: nombre, tipo S2_MSI_Level-2A, forma de lectura, tamaño de la escena de 10980 × 10980 píxeles, hora de inicio de la toma](../../images/ch04-04-information.jpg)

**Comprobación.** Leemos las filas:

| Fila | En nuestro caso | Qué es |
|---|---|---|
| `Product type:` | `S2_MSI_Level-2A` | Sentinel-2, instrumento MSI, nivel L2A |
| `Product reader:` | `Sentinel-2 MSI L2A - Native resolutions - WGS84 / UTM zone 29N` | cómo ha leído SNAP el producto |
| `Product scene width:` | `10980 pixels` | ancho de la escena en píxeles de 10 m |
| `Product scene height:` | `10980 pixels` | alto de la escena |
| `Product start time (UTC):` | `03-APR-2026 11:21:09.024000` | inicio de la toma de la franja |

Dos filas merecen una lectura atenta. `Product reader` dice cómo ha abierto SNAP el producto: «Native resolutions», cada banda con su resolución original, justo lo que vimos en `Bands`; «WGS84 / UTM zone 29N», en qué sistema de coordenadas. Y el tamaño: 10 980 píxeles de 10 m son 109,8 km. Es el mismo cuadrado «de unos 110 por 110 km» que enseñaba el botón `Zoom to product` del navegador.

### Paso 5. Los metadatos del producto: nivel, versión, satélite, órbita

**Para qué.** Leer en la fuente original lo que hasta ahora solo sabíamos por el nombre.

1. En `Product Explorer` desplegamos `Metadata`. Dentro hay tres ramas: `Level-2A_User_Product`, los metadatos del producto; `Level-2A_DataStrip_ID`, la información de la franja de toma, y `Granules`, los metadatos de nuestra tesela.
2. Desplegamos `Level-2A_User_Product` → `General_Info`.
3. Hacemos doble clic en `Product_Info`. A la derecha se abre la pestaña `[1] Product_Info`, una tabla con las columnas `Name`, `Value` y `Type`.

![Pestaña Product_Info: hora de inicio, nivel Level-2A, tipo S2MSI2A, versión de procesamiento 05.12; las filas Datatake, Query_Options y Product_Organisation se despliegan](../../images/ch04-04-product-info.jpg)

**Comprobación.** Leemos:

| Fila | En nuestro caso | Qué es |
|---|---|---|
| `PRODUCT_START_TIME` | `2026-04-03T11:21:09.024Z` | inicio de la toma de la franja, UTC |
| `PROCESSING_LEVEL` | `Level-2A` | nivel de procesamiento |
| `PRODUCT_TYPE` | `S2MSI2A` | tipo de producto |
| `PROCESSING_BASELINE` | `05.12` | versión de procesamiento |

El nivel y la versión son los mismos que en el nombre (`MSIL2A`, `N0512`). Ahora, el satélite y la órbita. Están una fila más arriba, en `Datatake`. Un datatake es una toma continua: el satélite enciende el instrumento y va tomando la franja mientras vuela.

4. En la misma tabla hacemos doble clic en la fila `Datatake`. Se abre en su propia pestaña, `[1] Datatake`.

**Comprobación.** Leemos:

| Fila | En nuestro caso | Qué es |
|---|---|---|
| `SPACECRAFT_NAME` | `Sentinel-2B` | satélite |
| `DATATAKE_SENSING_START` | `2026-04-03T11:21:09.024Z` | inicio de la toma continua |
| `SENSING_ORBIT_NUMBER` | `37` | órbita relativa |
| `SENSING_ORBIT_DIRECTION` | `DESCENDING` | dirección de vuelo: descendente, de norte a sur |

Fijémonos: el inicio de la toma continua y el inicio del producto son la misma hora, las 11:21:09. Es el inicio de la franja. Y la dirección de vuelo no estaba en el nombre: la añaden los metadatos. El satélite volaba de norte a sur.

### Paso 6. Los metadatos de la tesela: cuándo se tomó y en qué malla está

**Para qué.** Saber la hora de la toma de nuestra tesela y la malla en la que están sus píxeles.

La franja empieza en algún punto lejano, al norte. A nuestra tesela el satélite llega más tarde. Esa hora no está en los metadatos del producto, sino en los de la tesela.

1. En `Metadata` desplegamos `Granules` → `Level-2A_Tile_29TPJ`.
2. Hacemos doble clic en `General_Info`. Leemos la fila `SENSING_TIME`.

**Comprobación.** En nuestro caso, `2026-04-03T11:29:12.231297Z`. Nuestra tesela se tomó a las 11:29:12 UTC, ocho minutos después del inicio de la franja. Esa es la hora de la toma de nuestra ladera.

Ahora, la malla.

3. En `Level-2A_Tile_29TPJ` desplegamos `Geometric_Info` y hacemos doble clic en `Tile_Geocoding`.
4. Leemos las filas `HORIZONTAL_CS_NAME` y `HORIZONTAL_CS_CODE`.
5. En la misma tabla hay tres filas `Size` y tres filas `Geoposition`, una por cada tamaño de píxel: 10, 20 y 60 m. Hacemos doble clic en la primera `Geoposition` y leemos `ULX` y `ULY`.

![Pestaña Tile_Geocoding: tres filas Size y tres Geoposition (una por tamaño de píxel), sistema de coordenadas WGS84 / UTM zone 29N, código EPSG:32629](../../images/ch04-04-tile-geocoding.jpg)

**Comprobación.**

| Fila | En nuestro caso | Qué es |
|---|---|---|
| `HORIZONTAL_CS_NAME` | `WGS84 / UTM zone 29N` | sistema de coordenadas |
| `HORIZONTAL_CS_CODE` | `EPSG:32629` | su código |
| `ULX` | `600000` | x de la esquina superior izquierda de la tesela, m |
| `ULY` | `4900020` | y de la esquina superior izquierda de la tesela, m |

`EPSG:32629` es exactamente el sistema de coordenadas de nuestro proyecto de QGIS y de nuestras capas vectoriales. Así que la imagen encajará sobre nuestras capas sin reproyectar, y no habrá que recalcular los píxeles.

Y comprobamos que nuestra ladera está de verdad en esta tesela. La tesela empieza en x = 600 000 y se extiende 109 800 m hacia el este, hasta 709 800. Desde y = 4 900 020 baja 109 800 m hacia el sur, hasta 4 790 220. Nuestra ladera está hacia x = 688 600 e y = 4 801 800. Está dentro, a unos 11,6 km del borde sur de la tesela.

### Paso 7. Lo mismo para la imagen del 10 de abril

**Para qué.** Tener los mismos metadatos de la segunda imagen del par y compararlos.

1. Menú `File` → `Open Product...`. Vamos a `bustantigo/data/s2_<date>/S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE`, elegimos `MTD_MSIL2A.xml` y pulsamos `Open`. En `Product Explorer` aparece `[2]`.
2. Hacemos un clic en `[2]`. Menú `Analysis` → `Information`. Leemos `Product type:`, `Product scene width:`, `Product scene height:` y `Product start time (UTC):`.
3. En `[2]` desplegamos `Metadata` → `Level-2A_User_Product` → `General_Info` y hacemos doble clic en `Product_Info`. Leemos `PROCESSING_LEVEL` y `PROCESSING_BASELINE`. En la misma tabla hacemos doble clic en `Datatake` y leemos `SPACECRAFT_NAME`, `SENSING_ORBIT_NUMBER` y `SENSING_ORBIT_DIRECTION`.
4. En `[2]` desplegamos `Metadata` → `Granules` → `Level-2A_Tile_29TPJ` y hacemos doble clic en `General_Info`. Leemos `SENSING_TIME`.
5. Ahí mismo desplegamos `Geometric_Info` y hacemos doble clic en `Tile_Geocoding`. Leemos `HORIZONTAL_CS_CODE`.

**Comprobación.** Reunimos los metadatos de las dos imágenes en una sola tabla:

| | Imagen anterior al incendio | Imagen posterior al incendio |
|---|---|---|
| Satélite | Sentinel-2B | Sentinel-2A |
| Inicio de la toma de la franja, UTC | 3 de abril de 2026, 11:21:09 | 10 de abril de 2026, 11:21:31 |
| Toma de nuestra tesela, UTC | 11:29:12 | 11:29:33 |
| Nivel de procesamiento | Level-2A | Level-2A |
| Versión de procesamiento | 05.12 | 05.12 |
| Órbita relativa | 37 | 37 |
| Dirección de vuelo | DESCENDING | DESCENDING |
| Sistema de coordenadas | EPSG:32629 | EPSG:32629 |
| Tamaño de la escena, en píxeles de 10 m | 10980 × 10980 | 10980 × 10980 |

### Paso 8. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## SNAP: open product — <today's date>
- SNAP <version>; both products opened from MTD_MSIL2A.xml
- pre-fire  S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931: Sentinel-2B, strip start 11:21:09 UTC, tile sensed 11:29:12 UTC, Level-2A, baseline 05.12, orbit 37 DESCENDING, EPSG:32629, 10980 x 10980
- post-fire S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511: Sentinel-2A, strip start 11:21:31 UTC, tile sensed 11:29:33 UTC, Level-2A, baseline 05.12, orbit 37 DESCENDING, EPSG:32629, 10980 x 10980
- pair: same level, processing, orbit, direction and grid; different satellites (twins) -> a limit to note
- tile 29TPJ upper-left corner 600000 / 4900020 m; the slope is inside, about 11.6 km from the southern edge
```

En lugar de `<version>` escribimos la versión de SNAP que aparece en el menú `Help` → `About`.

## Qué ha salido y qué significa

Los metadatos de las dos imágenes coinciden en todo lo que las hace comparables. El nivel es el mismo: reflectancia de superficie, sin el aire. El programa de procesamiento es el mismo, así que los números se han calculado igual. La órbita y la dirección de vuelo son las mismas: el satélite miró la ladera desde el mismo lado y con el mismo ángulo. Y el Sol casi no se movió en una semana, así que las sombras cayeron casi igual. El sistema de coordenadas y la malla son los mismos, y es la malla de nuestro proyecto. Incluso la hora de la toma de la tesela es casi la misma: las 11:29 los dos días.

Para el mapa de la zona quemada esto significa lo principal: la diferencia entre las dos imágenes en nuestra ladera vendrá de lo que pasó en el terreno, y no de cómo se tomaron.

Hay una diferencia: las tomaron satélites distintos, Sentinel-2B y Sentinel-2A. Son gemelos en la misma órbita, pero cada uno tiene su propio instrumento, y sus bandas difieren un poco. El fuego cambia la reflectancia de la ladera de forma drástica, y la diferencia entre los instrumentos es mucho menor. Por eso, para el mapa de la zona quemada, es una corrección pequeña. Pero no la escondemos: la apuntamos como una particularidad del par. Si el resultado queda en el límite, sabremos dónde mirar.

**Límites.** Los metadatos dicen cómo se tomó la imagen. Si sobre la ladera estaba despejado, no lo dicen: eso lo comprobamos a ojo. Y cómo el número guardado en el fichero de una banda se convierte en reflectancia, lo veremos aparte.

## Tres preguntas

1. ¿Para qué leer los metadatos, si casi todo lo principal está en el nombre del producto?

:::{dropdown} Respuesta
El nombre se forma a partir de los metadatos, y los metadatos son la fuente original. Además, en ellos hay cosas que no están en el nombre: la dirección de vuelo, la hora de la toma de nuestra tesela, el sistema de coordenadas, el tamaño y la posición de la tesela.
:::

2. ¿Por qué decimos que la hora de la toma son las 11:29, y no las 11:21 que aparecen en el nombre?

:::{dropdown} Respuesta
Las 11:21 son el inicio de la toma continua con la que el satélite toma toda la franja. Nuestra tesela la tomó ocho minutos después, a las 11:29; esa hora está en los metadatos de la tesela.
:::

3. La nubosidad de la escena del 10 de abril es del 43 %. ¿Por qué sirve igualmente esta imagen?

:::{dropdown} Respuesta
Esa proporción está calculada sobre toda la escena, de unos 110 × 110 km. Sobre nuestra ladera no había nubes: lo comprobamos a ojo en color natural y en `SWIR`.
:::

## Por qué podemos fiarnos

- **La información sale de la fuente original.** Hemos leído los metadatos de los propios productos y teselas, no las etiquetas que los acompañan.
- **Dos caminos coinciden.** Todo lo que estaba en el nombre y en la ficha del navegador —satélite, inicio de la toma, nivel, órbita, versión de procesamiento— lo han confirmado los metadatos.
- **Los números cuadran entre sí.** 10 980 píxeles de 10 m dan 109,8 km: el mismo cuadrado que en el navegador. La esquina de la tesela y su tamaño dan unos límites dentro de los cuales está nuestra ladera.

## Dato curioso

Miremos la hora de la toma de nuestra tesela: el 3 de abril, las 11:29:12; el 10 de abril, las 11:29:33. Dos satélites distintos, una semana de diferencia, y la hora es casi la misma. No es casualidad. La órbita de Sentinel-2 es heliosíncrona: cuando va hacia el sur, el satélite cruza el ecuador siempre a las 10:30 de la hora solar local [2]. Por eso pasa sobre un mismo lugar siempre a la misma hora del día. Así, en días cercanos de una misma estación, el Sol está casi igual en el momento de la toma, y esas imágenes se pueden comparar entre sí. De una estación a otra, en cambio, la altura del Sol cambia mucho.

## Trucos de programador

- **El producto se abre por sus metadatos.** `MTD_MSIL2A.xml` es la puerta de entrada al producto para SNAP; no hace falta abrir las bandas una a una.
- **`Analysis` → `Information`** muestra lo principal de lo que esté seleccionado: el producto o una banda.
- **El número `[1]`, `[2]`** es el número del producto en esta sesión de SNAP. Cuando hay varios productos abiertos, por él se ve con cuál estamos trabajando.
- **Los metadatos son un árbol.** Buscamos por el sentido: lo del producto, en `Level-2A_User_Product`; lo de la toma continua, en `Datatake`; lo de la tesela, su hora y sus coordenadas, en `Granules`.

## Términos nuevos

| Término | Explicación sencilla |
|---|---|
| SNAP (Sentinel Application Platform) | programa gratuito de la ESA para trabajar con imágenes Sentinel |
| `Product Explorer` | panel de SNAP con la lista de productos abiertos y su contenido |
| Metadatos (metadata) | información sobre los datos: quién, cuándo y cómo los tomó y los procesó; en SNAP, la rama `Metadata` |
| Toma continua (datatake) | toma ininterrumpida de una franja, desde que se enciende el instrumento hasta que se apaga |
| Dirección de vuelo (`DESCENDING`) | el satélite vuela de norte a sur; `ASCENDING`, de sur a norte |
| Órbita heliosíncrona | órbita en la que el satélite pasa sobre cada lugar a la misma hora local |

## Errores posibles

**`Product Explorer` sigue vacío después de `Open`.** Han elegido otro fichero. Ábranlo de nuevo y elijan `MTD_MSIL2A.xml` en el primer nivel de la carpeta `.SAFE`, no un fichero de `GRANULE`.

**La ventana `Information` está vacía o muestra una banda.** Está seleccionada otra fila. Hagan un clic en la fila del producto `[1]` y vuelvan a abrir `Analysis` → `Information`.

**El doble clic en `Product_Info` no ha abierto nada.** Hagan clic en la propia palabra, no en el triángulo de al lado.

**El Mac no deja abrir SNAP la primera vez.** Abran `Applications` → `esa-snap`, hagan clic con el botón derecho en `snap` y elijan `Open`.

## Pruébalo con tus datos

Abran en SNAP los productos de su incendio y reúnan sus metadatos en una tabla como esta. Si las órbitas son distintas, apúntenlo: las imágenes de órbitas distintas miran la ladera con ángulos distintos. Si las versiones de procesamiento son distintas, apúntenlo también: los números de las bandas se han calculado de forma distinta.

## Tres ejercicios

1. En la rama `Bands` del producto `[1]`, seleccionen la banda `B12` y abran `Analysis` → `Information`. ¿Qué tamaño de ráster tiene? ¿Por qué no es 10980?

:::{dropdown} Respuesta
`Raster width:` y `Raster height:`, 5490. La banda `B12` se toma con un píxel de 20 m, y 5490 × 20 m son los mismos 109,8 km.
:::

2. Busquen en los metadatos del producto del 10 de abril la nubosidad de la escena: `Level-2A_User_Product` → `Quality_Indicators_Info`, fila `Cloud_Coverage_Assessment`. ¿Coincide con la nubosidad de la ficha del navegador?

:::{dropdown} Respuesta
`43.175372`, el mismo número que en la ventana `PRODUCT INFO` del navegador.
:::

3. Nuestra ladera está hacia x = 688 600, y = 4 801 800. ¿A cuántos kilómetros está del borde este de la tesela? (Recuerden cómo se relacionan las coordenadas con los metros en el sistema UTM.)

:::{dropdown} Respuesta
El borde este de la tesela es x = 709 800. 709 800 − 688 600 = 21 200 m, unos 21 km.
:::

## Lo que ya sabemos hacer

- Instalar SNAP y abrir en él un producto Sentinel-2 a través de sus metadatos.
- Encontrar lo principal del producto en la ventana `Information`.
- Leer en los metadatos del producto el nivel, la versión de procesamiento, el satélite, la órbita y la dirección de vuelo, y en los de la tesela, la hora de la toma de la tesela y el sistema de coordenadas.
- Comprobar con los metadatos que un par de imágenes se puede comparar, y apuntar en qué se diferencia.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| los metadatos del par: satélite, hora, procesamiento, órbita, coordenadas | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [SN]: ESA. SNAP Help: Product Explorer; Product/Band Information (ayuda integrada de SNAP 14, menú `Help`).

1. ESA STEP. SNAP Download: versión 14.0.0; instaladores de Sentinel Toolboxes para Windows, macOS (ARM e Intel) y Linux. <https://step.esa.int/main/download/snap-download/> — consultado el 14 de diciembre de 2026.
2. ESA, Copernicus SentiWiki. Sentinel-2 Mission: órbita heliosíncrona, 10:30 de hora solar local media en el nodo descendente; dos satélites en la misma órbita; características espectrales de los instrumentos S2A, S2B y S2C. <https://sentiwiki.copernicus.eu/web/s2-mission> — consultado el 14 de diciembre de 2026.
3. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tesela T29TPJ: productos del 3 y el 10 de abril de 2026, ficheros `MTD_MSIL2A.xml` y `MTD_TL.xml`. Contains modified Copernicus Sentinel data (2026).
