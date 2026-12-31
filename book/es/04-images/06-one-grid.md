---
title: "4.6 Una sola malla"
---

> **Ruta de la investigación.** Etapa 4 de 8: imágenes comparables. Sabemos leer la reflectancia. Hoy ponemos todas las bandas de las dos fechas en una sola malla. Solo después se puede restar el «después» del «antes» píxel a píxel.

## Dónde estamos

Tenemos un par de imágenes, del 3 y del 10 de abril, y sabemos leer en ellas la reflectancia. Pero de momento cada imagen va por su cuenta, y en cada una hay bandas de tres tamaños: 10, 20 y 60 m. Y a partir de ahora vamos a calcular con fórmulas en las que las bandas aparecen juntas. El índice de quemado NBR (Normalized Burn Ratio), que calcularemos más adelante, toma `B8A` y `B12` de una misma imagen, y la diferencia, un mismo píxel en dos fechas.

La fórmula trabaja píxel con píxel. Así que todas las bandas de las dos fechas tienen que estar en una sola malla, celda sobre celda.

La pregunta de hoy: **¿cómo hacemos que dos imágenes se puedan comparar píxel a píxel?**

## Qué tendremos al final

- Un solo producto de SNAP con las dos imágenes dentro: todas las bandas en la malla de 20 m, en una ventana de 5 × 6 km alrededor de la zona quemada.
- Las bandas, con la fecha en el nombre: `B8A_pre`, antes del incendio; `B8A_post`, después.
- La comprobación de que las mallas coinciden: en un píxel de la zona quemada, los dos números son los mismos que leímos en los ficheros con QGIS.

## Preparación

- SNAP con los productos `[1]` (3 de abril) y `[2]` (10 de abril) abiertos. Si SNAP está cerrado, los volvemos a abrir: `File` → `Open Product...` → `MTD_MSIL2A.xml` en la carpeta del producto.
- Unos 50 MB de espacio libre en `bustantigo/work/`.
- El fichero `bustantigo/log.txt`.

## Investigación

**Para qué lo necesita el proyecto.** El mapa de la zona quemada lo construiremos con la diferencia entre «antes» y «después». Si los píxeles de las dos fechas no están celda sobre celda, la diferencia no comparará el mismo sitio, sino sitios vecinos. En el borde de la zona quemada, eso dará una «zona quemada» falsa o una ladera «sin quemar» falsa. Por eso el plan de la investigación lo exige expresamente: las bandas, en una sola malla de 20 m.

**Qué se sabe.** Sentinel-2 tiene bandas con tres tamaños de píxel [1]:

- 10 m: `B2`, `B3`, `B4`, `B8`;
- 20 m: `B5`, `B6`, `B7`, `B8A`, `B11`, `B12` y el mapa de clasificación de la escena (SCL);
- 60 m: `B1`, `B9`.

Las bandas principales para nosotros, `B8A` y `B12`, con las que se calcula el NBR, y la SCL ya están a 20 m. Por eso la malla común es de 20 m. Las bandas de 10 m habrá que agregarlas, y las de 60 m, desagregarlas.

La buena noticia: nuestras dos imágenes son de la misma tesela, T29TPJ. Vimos en los metadatos que la malla de la tesela empieza en el mismo punto, x = 600 000, y = 4 900 020, y que las dos imágenes tienen el mismo sistema de coordenadas. Es decir, los píxeles de las dos fechas ya están uno encima de otro. No habrá que mover nada: solo llevarlo todo al mismo tamaño y meterlo en un solo producto.

**Cómo agregar y cómo desagregar** (figura 1).

- **De 10 m a 20 m.** En un píxel de 20 m caben cuatro píxeles de 10 m. Se puede tomar uno de ellos, o su media. Tomamos la **media** (`Mean`): así vería ese cuadrado un instrumento con un píxel de 20 m.
- **De 60 m a 20 m.** Un píxel de 60 m cubre nueve píxeles de 20 m. Tomamos el **más próximo** (`Nearest`): cada uno de los nueve recibe el número de su píxel grande. No se inventa nada: las bandas de 60 m siguen siendo igual de bastas, solo que escritas en píxeles más pequeños.

![Figura 1. Tres tamaños de píxel y una sola malla de 20 m. Bandas de 10 m (B2, B3, B4, B8): cuatro píxeles pasan a ser uno, su media. Las bandas de 20 m no cambian. Bandas de 60 m: un píxel se copia en nueve](../../images/ch04-06-three-grids.svg)

**Para qué la ventana.** La tesela mide 110 × 110 km, y nosotros necesitamos la ladera. Tomamos la misma ventana de 5 × 6 km alrededor de la zona quemada que usamos para el relieve, pero en la malla de la imagen. Un producto con todas las bandas de las dos fechas en esa ventana ocupa unos 40 MB, no gigabytes: más de dos tercios son los metadatos del fichero `.dim`; las bandas mismas, unos 13 MB. Todo lo que calculemos a partir de ahora se calcula en esta ventana.

**Qué hacemos** (figura 2). Tres operaciones en SNAP: `Resampling` lleva todas las bandas de la imagen a 20 m; `Subset` recorta la ventana, y `Collocation` junta las dos fechas en un solo producto. Las dos primeras operaciones las hacemos para cada fecha.

![Figura 2. La cadena de hoy: cada imagen pasa por Resampling (todas las bandas a 20 m) y Subset (ventana de 250 × 300 píxeles); después, Collocation da un solo producto con las bandas B8A_pre, B8A_post y las demás. La ventana: x 686000–691000, y 4798900–4804900 (EPSG:32629), columnas 4300–4549 y filas 4756–5055 de la malla de 20 m](../../images/ch04-06-chain.svg)

**Qué nos puede engañar.**

- **Una ventana que no sigue la malla.** Si el borde de la ventana pasa por el centro de un píxel, el programa lo redondeará, y la ventana se moverá. Por eso la ventana la damos con números de píxel, no con coordenadas.
- **Fechas confundidas.** En un mismo producto hay dos `B8A`. Por eso les damos enseguida nombres con la fecha: `_pre` y `_post`.
- **Las bandas de 60 m parecen más detalladas de lo que son.** Después de desagregarlas tienen píxeles de 20 m, pero no han ganado detalle. Para la zona quemada no las usamos.

## Cómo se hace

### Paso 1. La imagen del 3 de abril: todas las bandas a 20 m

**Para qué.** Tener una imagen con todas las bandas del mismo tamaño.

1. En `Product Explorer` hacemos un clic en el producto `[1]`.
2. Menú `Raster` → `Geometric` → `Resampling`. Se abre la ventana `Resampling`, con dos pestañas.
3. Pestaña `I/O Parameters`. En `Source Product` está elegido `[1]`. En el apartado `Target Product` desmarcamos `Save as:`: no hace falta guardar toda la tesela, SNAP la calculará sobre la marcha. La casilla `Open in SNAP` se queda marcada.
4. Pestaña `Resampling Parameters`. En el apartado `Define size of resampled product` marcamos `By reference band from source product:` y en la lista de al lado elegimos `B8A`. Debajo aparecerán `Resulting target width: 5490` y `Resulting target height: 5490`: es la malla de 20 m.
5. En el apartado `Define resampling algorithm`: `Upsampling method`, `Nearest`; `Downsampling method`, `Mean`; `Flag downsampling method`, `First`. La casilla `Resample on pyramid levels (for faster imaging)` no la tocamos.
6. Pulsamos `Run`.

![Figura 3. Pestaña Resampling Parameters: tamaño según la banda B8A (5490 × 5490 píxeles), Upsampling Nearest, Downsampling Mean, Flag downsampling First](../../images/ch04-06-resampling-parameters.jpg)

**Comprobación.** En `Product Explorer` ha aparecido el producto `[3]`, cuyo nombre termina en `_resampled`. Hacemos un clic en él y abrimos el menú `Analysis` → `Information`: `Product scene width` y `Product scene height`, `5490`.

### Paso 2. La imagen del 10 de abril: todas las bandas a 20 m

**Para qué.** Lo mismo para la segunda fecha.

1. En `Product Explorer` hacemos un clic en el producto `[2]`.
2. Menú `Raster` → `Geometric` → `Resampling`.
3. Pestaña `I/O Parameters`. En `Source Product` elegimos `[2]`. Desmarcamos `Save as:`; `Open in SNAP` se queda marcada.
4. Pestaña `Resampling Parameters`. Marcamos `By reference band from source product:` y, en la lista, `B8A`. Comprobamos: `Resulting target width: 5490`, `Resulting target height: 5490`.
5. `Upsampling method`, `Nearest`; `Downsampling method`, `Mean`; `Flag downsampling method`, `First`.
6. Pulsamos `Run`.

**Comprobación.** Ha aparecido el producto `[4]`, con el nombre terminado en `_resampled`; en `Analysis` → `Information`, `5490` por `5490`.

### Paso 3. La ventana del 3 de abril

**Para qué.** Recortar de la tesela una ventana alrededor de la zona quemada.

La ventana la damos con números de píxel. Los calculamos nosotros: el número es la distancia a la esquina de la tesela dividida entre 20 m. La esquina de la tesela la leímos en los metadatos: x = 600 000, y = 4 900 020.

```
column of x = 686000:  (686000 - 600000) / 20 = 4300
column of x = 691000:  (691000 - 600000) / 20 = 4550, so the last column is 4549
row of y = 4804900:    (4900020 - 4804900) / 20 = 4756
row of y = 4798900:    (4900020 - 4798900) / 20 = 5056, so the last row is 5055
```

1. En `Product Explorer` hacemos un clic en el producto `[3]`.
2. Menú `Raster` → `Subset...`. Se abre la ventana `Specify Product Subset`.
3. Pestaña `Spatial Subset` y, dentro, pestaña `Pixel Coordinates`. Escribimos: `Scene start X:`, `4300`; `Scene start Y:`, `4756`; `Scene end X:`, `4549`; `Scene end Y:`, `5055`. `Scene step X:` y `Scene step Y:` los dejamos en `1`.
4. Debajo comprobamos: `Subset scene width:`, `250.0`; `Subset scene height:`, `300.0`.

![Figura 4. Ventana Specify Product Subset, pestaña Pixel Coordinates: ventana de la columna 4300 a la 4549 y de la fila 4756 a la 5055, 250 × 300 píxeles. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-06-subset-pixels.jpg)

5. Pestaña `Band Subset`. Pulsamos `Select none` y después marcamos `B1`, `B2`, `B3`, `B4`, `B5`, `B6`, `B7`, `B8`, `B8A`, `B9`, `B11`, `B12` y `quality_scene_classification`, que es la SCL. Los ángulos y las capas auxiliares no nos hacen falta.

![Figura 5. Pestaña Band Subset: marcadas las bandas y quality_scene_classification; las capas auxiliares, sin marcar](../../images/ch04-06-band-subset.jpg)

6. Pulsamos `OK`. Si SNAP pregunta si quiere añadir las capas a las que remiten las máscaras de las bandas elegidas, aceptamos.

**Comprobación.** Ha aparecido el producto `[5]`, cuyo nombre empieza por `subset_0_of_`. `Analysis` → `Information`: `Product scene width`, `250`; `Product scene height`, `300`.

### Paso 4. La ventana del 10 de abril

**Para qué.** Recortar la misma ventana de la segunda fecha.

1. En `Product Explorer` hacemos un clic en el producto `[4]`.
2. Menú `Raster` → `Subset...`.
3. Pestaña `Spatial Subset` → `Pixel Coordinates`: `Scene start X:`, `4300`; `Scene start Y:`, `4756`; `Scene end X:`, `4549`; `Scene end Y:`, `5055`.
4. Comprobamos: `Subset scene width:`, `250.0`; `Subset scene height:`, `300.0`.
5. Pestaña `Band Subset`: `Select none` y después marcamos `B1`, `B2`, `B3`, `B4`, `B5`, `B6`, `B7`, `B8`, `B8A`, `B9`, `B11`, `B12` y `quality_scene_classification`.
6. `OK`.

**Comprobación.** Ha aparecido el producto `[6]`, cuyo nombre empieza por `subset_1_of_` (SNAP numera las ventanas por orden), con un tamaño de `250` por `300`.

### Paso 5. Las dos fechas en un solo producto

**Para qué.** Juntar las ventanas de las dos fechas en un solo producto, para calcular después con una sola fórmula.

1. Menú `Raster` → `Geometric` → `Collocation`. Se abre la ventana `Collocation`.
2. En el apartado `Source Products`, en la lista `Reference (pixel values are conserved):`, elegimos `[5]`, la ventana del 3 de abril. El producto «de referencia» marca la malla, y sus números no cambian.
3. A la lista `Secondary Products` añadimos `[6]`, la ventana del 10 de abril: botón con el signo más a la derecha de la lista → `Add product(s)...` → marcamos `[6]`. La casilla `Include metadata of secondary in result` no la marcamos.
4. En el apartado `Renaming of Source Product Components`, las dos casillas están marcadas. En el campo `Rename reference components:`, en lugar de lo que pone, escribimos `${ORIGINAL_NAME}_pre`. En el campo `Rename secondary components:` escribimos `${ORIGINAL_NAME}_post`. Así, `B8A` del 3 de abril pasará a llamarse `B8A_pre`, y `B8A` del 10 de abril, `B8A_post`.
5. En el apartado `Resampling`, el campo `Method` lo dejamos en `Nearest neighbour resampling`. Nuestras mallas ya coinciden, así que no hay nada que recalcular: cada píxel se toma tal cual.
6. En el apartado `Target Product`: `Name:`, `s2_pair_20m_window`; la casilla `Save as:`, marcada, con el formato `BEAM-DIMAP`. En el campo `Directory:`, la carpeta `bustantigo/work/work`: los productos de SNAP los guardamos ahí, separados de las capas de QGIS. Si esa carpeta todavía no existe, la creamos dentro de `bustantigo/work` (con Finder en el Mac, con el Explorador de archivos en Windows, con el gestor de archivos en Linux), y después la buscamos y la elegimos con el botón `...` a la derecha del campo. `Open in SNAP 14`, marcada.
7. Pulsamos `Run` y esperamos a que se escriba el producto.

![Figura 6. Ventana Collocation: producto de referencia, la ventana del 3 de abril; secundario, la ventana del 10 de abril; nombre s2_pair_20m_window, formato BEAM-DIMAP; terminaciones _pre y _post; Nearest neighbour resampling](../../images/ch04-06-collocation.jpg)

**Comprobación.** En `bustantigo/work/work/` han aparecido el fichero `s2_pair_20m_window.dim` y la carpeta `s2_pair_20m_window.data`. En `Product Explorer` hay un producto nuevo, `[7]`; en su rama `Bands` están las bandas `B1_pre` … `B12_pre` y `B1_post` … `B12_post`, con las longitudes de onda entre paréntesis. Las clases de píxeles están en las carpetas `*quality*_pre` y `*quality*_post`, y al lado, las carpetas de capas auxiliares. En la imagen del 10 de abril puede haber además, al final de la lista, capas sin número de banda (por ejemplo, `aod550_post` o `z_post`). Son capas auxiliares de la imagen; no nos hacen falta y no molestan.

![Figura 7. El producto s2_pair_20m_window en Product Explorer: las bandas de las dos fechas, con las terminaciones _pre y _post](../../images/ch04-06-pair-bands.jpg)

El formato `BEAM-DIMAP` es el formato propio de SNAP: un fichero `.dim` con los metadatos y una carpeta `.data` con las bandas. Es nuestro producto de trabajo; los resultados para el libro y para el artículo los guardaremos más adelante en GeoTIFF.

### Paso 6. Comprobamos que las mallas coinciden

**Para qué.** Asegurarnos de que un mismo píxel de las dos fechas es el mismo sitio.

1. En `Product Explorer` desplegamos `[7]` → `Bands` y hacemos doble clic en `B8A_pre`. Se abre la imagen de la ventana. Después hacemos doble clic en `B8A_post`: se abre la segunda imagen.
2. Pasamos de una pestaña de imagen a la otra. Los caminos, los bordes de los campos y las lomas están en los mismos sitios y no saltan. Solo cambia la zona quemada: en `B8A_post` es oscura.

![Figura 8. B8A_post (a la izquierda) y B8A_pre (a la derecha) en un mismo producto: las lomas y los valles, en los mismos sitios; la zona quemada, oscura solo después del incendio. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-06-pre-post.jpg)

3. Menú `View` → `Tool Windows` → `Pixel Info`. Se abre una ventana con los apartados `Position` y `Bands`.
4. Movemos el ratón por la imagen `B8A_post` hacia nuestro píxel de la zona quemada, hasta que en el apartado `Position` aparezca `Map-X` cerca de `688550` y `Map-Y` cerca de `4802050`. En ese momento, en las filas `Image-X` e `Image-Y` pone `127` y `142`.

**Comprobación.** En el apartado `Bands`: `B8A_pre`, `0.23670`; `B8A_post`, `0.04610`. Al lado aparece `dl`: así escribe SNAP «sin unidades», porque la reflectancia es una fracción. Son los mismos números que obtuvimos a partir de los ficheros con QGIS: 3367 y 1461 con la regla (DN − 1000) / 10 000. Es decir, en nuestro producto, el píxel del 3 de abril y el del 10 de abril son el mismo sitio, y sus números no han cambiado.

En los píxeles vecinos de la zona quemada los números son otros, pero el cuadro es el mismo. Por ejemplo, en el píxel `Image-X` 130, `Image-Y` 103 (`Map-X` 688610, `Map-Y` 4802830), `Pixel Info` muestra `B8A_pre`, `0.26490`, y `B8A_post`, `0.05690` (figura 9): después del incendio quedó alrededor del 21 % de la reflectancia.

![Figura 9. Pixel Info sobre el píxel 130, 103 de la zona quemada: Map-X 688610, Map-Y 4802830; B8A_pre 0.26490, B8A_post 0.05690. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-06-pixel-info.jpg)

El número del píxel también cuadra: en la tesela era la columna 4427 y la fila 4898, y la ventana empieza en la columna 4300 y la fila 4756. 4427 − 4300 = 127; 4898 − 4756 = 142.

### Paso 7. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## One grid — <today's date>
- Resampling (both images): reference band B8A, 20 m, 5490 x 5490; upsampling Nearest, downsampling Mean
- Subset (both images): columns 4300-4549, rows 4756-5055 = x 686000-691000, y 4798900-4804900 (EPSG:32629), 250 x 300 pixels; bands B1-B12 (no B10) and quality_scene_classification
- Collocation: reference 3 April (_pre), secondary 10 April (_post), nearest neighbour; saved as work/work/s2_pair_20m_window.dim (BEAM-DIMAP)
- check, burn pixel 688550, 4802050 (window pixel 127, 142): B8A_pre 0.2367, B8A_post 0.0461 = values read from the files
```

## Qué ha salido y qué significa

Tenemos un solo producto, `s2_pair_20m_window`, con las dos imágenes dentro. Todas las bandas de las dos fechas están en una sola malla de 20 m, en una ventana de 5 × 6 km alrededor de la zona quemada, y cada banda lleva la fecha en el nombre. Lo hemos comprobado en un píxel de la zona quemada: los números son los mismos que en los ficheros originales, y el píxel es el mismo.

Para lo que viene, esto significa que cualquier fórmula aplicada a este producto compara el mismo sitio del terreno. Por él empezaremos: el espectro de un punto antes y después y las máscaras de nubes y sombras; después, la muestra para comprobar el mapa, y solo tras ella, el NBR y la diferencia.

**Límites del resultado.** Las bandas de 10 m las hemos agregado a 20 m, y hemos perdido su detalle. Para la zona quemada no importa: `B8A` y `B12` ya son de 20 m. Las bandas de 60 m están desagregadas, pero siguen siendo bastas: para la zona quemada no las usamos. La ventana es de 5 × 6 km: todo lo que queda fuera de su borde no ha entrado en este producto.

## Tres preguntas

1. ¿Para qué llevar las bandas a una sola malla, si las dos imágenes son de la misma tesela?

   :::{dropdown} Respuesta
   Las esquinas de sus mallas coinciden, pero dentro de cada imagen hay bandas de tres tamaños: 10, 20 y 60 m. Las fórmulas calculan píxel con píxel, así que todas las bandas tienen que tener el mismo tamaño, y las dos fechas tienen que estar en un mismo producto.
   :::

2. ¿Por qué las bandas de 10 m se agregan con la media y las de 60 m se desagregan con el más próximo?

   :::{dropdown} Respuesta
   La media de cuatro píxeles de 10 m es lo que vería un instrumento con un píxel de 20 m. Al desagregar no hay de dónde sacar detalles nuevos, así que cada píxel pequeño recibe el número de su píxel grande.
   :::

3. ¿Por qué la ventana se da con números de píxel y no con coordenadas del mapa?

   :::{dropdown} Respuesta
   El número de píxel es siempre entero, y la ventana encaja exactamente en la malla. Una coordenada puede caer en el centro de un píxel, y el programa redondeará la ventana a su manera.
   :::

## Por qué podemos fiarnos

- **Una sola malla, según los metadatos [2].** Las dos imágenes son de la tesela T29TPJ, con la misma esquina de malla, 600 000 y 4 900 020, y el mismo sistema de coordenadas. No hemos movido nada: solo hemos agregado, desagregado y recortado.
- **El píxel, comprobado con un número.** En el píxel de la zona quemada, el producto ha dado 0,2367 y 0,0461: exactamente lo que leímos en los ficheros con QGIS.

## Dato curioso

Junto a `B8A`, en el producto está `B8`, también del infrarrojo cercano: 842 nm en lugar de 865. Si abrimos `B8_pre` y `B8_post` y pasamos el ratón por el mismo píxel de la zona quemada, `Pixel Info` muestra `0.22300` y `0.04410`. Los números son algo distintos: `B8` es una banda de 10 m, y en nuestro producto su píxel es la media de cuatro. Pero el fuego se ve igual: después del incendio quedó alrededor del 20 % de la reflectancia, como en `B8A`. Para la zona quemada tomamos de todos modos `B8A`: es más estrecha, está a 20 m, como `B12`, y es la que ponemos en la fórmula del NBR. Así está escrito en el plan de la investigación.

## Trucos de programador

- **La ventana, con números de píxel.** El número es la distancia a la esquina de la tesela dividida entre el tamaño del píxel. Así la ventana encaja exactamente en la malla.
- **Las fechas, en los nombres de las bandas.** `_pre` y `_post` dicen enseguida qué es «antes» y qué es «después».
- **Lo grande no se guarda.** Después de `Resampling`, SNAP tiene toda la tesela calculada sobre la marcha, sin escribirla en disco. Solo guardamos el pequeño resultado final.
- **`Pixel Info` muestra a la vez las coordenadas y los números** de todas las bandas abiertas que hay bajo el ratón.

## Términos nuevos

| Término | Explicación sencilla |
|---|---|
| Remuestreo (`Resampling`) | llevar las bandas a un mismo tamaño de píxel |
| Agregación (downsampling) | hacer un píxel grande a partir de píxeles pequeños; aquí, con su media (`Mean`) |
| Desagregación (upsampling) | hacer píxeles pequeños a partir de uno grande; aquí, copiando el más próximo (`Nearest`) |
| Ventana (`Subset`) | rectángulo recortado de la imagen |
| Colocación (`Collocation`) | poner dos productos en una sola malla, dentro de un solo producto |
| Producto de referencia (reference) | el producto cuya malla se mantiene; sus números no cambian |
| `BEAM-DIMAP` | el formato propio de SNAP: un fichero `.dim` y una carpeta `.data` |
| `Pixel Info` | ventana de SNAP: las coordenadas y los números de las bandas bajo el ratón |

## Errores posibles

**En `Resampling` no aparece `B8A` en la lista.** No está marcado `By reference band from source product:`. Márcalo y la lista se activará.

**`Subset scene width` sale `251`, no `250`.** En `Scene end X` pone `4550`. La última columna es la `4549`: las columnas se cuentan desde cero, y de la 4300 a la 4549 hay 250 columnas.

**`Collocation` dice que los productos no son compatibles, o no hay bandas `_post`.** En `Secondary Products` ha entrado otro producto. Tienen que ser las dos ventanas, `subset_0_of_…` y `subset_1_of_…`, no los productos originales.

**En `Pixel Info` salen `0.22300` y `0.04410`, no `0.23670` y `0.04610`.** Está abierta `B8`, no `B8A`. En `Product Explorer` los nombres se parecen: `B8_pre (842.0 nm)` y `B8A_pre (865.0 nm)`.

**En `Pixel Info` no está `B8A_pre`.** `Pixel Info` solo muestra las bandas abiertas. Abre `B8A_pre` con un doble clic.

**SNAP tarda mucho después de `Subset`.** Está calculando `Resampling` sobre la marcha para la ventana elegida. Tardará hasta un minuto; así es más rápido que guardar toda la tesela.

## Pruébalo con tus datos

Haz un producto igual para el par de tu incendio. Si las imágenes de antes y de después son de teselas distintas, las mallas no coincidirán por sí solas: entonces las ajustará en `Collocation` el producto de referencia, y habrá que comprobarlo con un camino o con el borde de un campo. Compara el número de un píxel del producto con el número del fichero.

## Tres ejercicios

1. La ventana empieza en la columna 4300. ¿Qué número tiene en la ventana la columna 4419, la del punto `688390,4801970` dentro de la zona quemada?

   :::{dropdown} Respuesta
   4419 − 4300 = 119.
   :::

2. ¿Cuántos píxeles de 20 m hay en la ventana y qué superficie ocupan?

   :::{dropdown} Respuesta
   250 × 300 = 75 000 píxeles. Un píxel de 20 × 20 m son 400 m²; en total, 30 000 000 m², es decir, 30 km²: los mismos 5 × 6 km.
   :::

3. Abre `quality_scene_classification_pre` y `quality_scene_classification_post` y mira en `Pixel Info` nuestro píxel de la zona quemada. ¿Qué números hay?

   :::{dropdown} Respuesta
   El 3 de abril, `4`; el 10 de abril, `7`. Qué significan las clases de la SCL y por qué la zona quemada ha recibido la clase 7 lo veremos cuando construyamos las máscaras de nubes y sombras.
   :::

## Lo que ya sabemos hacer

- Llevar todas las bandas de una imagen a un mismo tamaño de píxel y elegir el método: la media al agregar, el más próximo al desagregar.
- Recortar una ventana que encaje exactamente en la malla, con números de píxel.
- Juntar dos fechas en un solo producto y poner la fecha en el nombre de las bandas.
- Comprobar la colocación con un número en un píxel.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| el par del 3 y el 10 de abril en la malla de 20 m, ventana de 5 × 6 km | `bustantigo/work/work/s2_pair_20m_window.dim` y `.data` |
| los parámetros y la comprobación | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [SN]: ESA. SNAP Help: Resampling, Subset, Collocation, Pixel Info (ayuda integrada de SNAP 14, menú `Help`).

1. ESA, Copernicus SentiWiki. Sentinel-2 MSI: bandas espectrales y su resolución espacial (10, 20 y 60 m). <https://sentiwiki.copernicus.eu/web/s2-mission> — consultado el 14 de diciembre de 2026.
2. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tesela T29TPJ: productos del 3 y el 10 de abril de 2026. Contains modified Copernicus Sentinel data (2026).
