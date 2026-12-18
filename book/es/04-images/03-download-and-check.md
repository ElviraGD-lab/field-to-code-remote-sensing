---
title: "4.3 Descargar y mirar por dentro"
---

> **Ruta de la investigación.** Etapa 4 de 8: imágenes comparables. Sabemos mirar las imágenes en el navegador. Hoy descargamos los dos productos y vemos qué llevan dentro. A partir de aquí trabajamos con números, no con un dibujo.

## Dónde estamos

El par de imágenes para el mapa de la zona quemada ya está elegido: el 3 y el 10 de abril de 2026, tesela `T29TPJ`. Hasta ahora las hemos mirado en Copernicus Browser, y los datos propiamente dichos estaban en el servidor. A partir de aquí vamos a calcular nosotros, en nuestro ordenador. Así que necesitamos las imágenes en nuestro disco. La pregunta de hoy: ¿cómo descargamos justo nuestro producto y qué hay dentro?

## Qué tendremos al final

- Dos productos Sentinel-2 L2A en la carpeta del proyecto `bustantigo/data/`.
- La seguridad de haber descargado justo lo que necesitamos: ese día, esa tesela, con nuestra ladera dentro.
- Una idea clara de qué hay en la carpeta del producto y de dónde buscar las bandas que ya conocemos.

## Preparación

- Un navegador y la cuenta de Copernicus Data Space.
- Unos 4 GB de espacio libre: dos archivos comprimidos de alrededor de 1 GB y dos carpetas descomprimidas del mismo tamaño.
- El fichero `bustantigo/log.txt`.

## Investigación

**Para qué lo necesita el proyecto.** Todo lo que calculemos a partir de ahora —índices, diferencias, el mapa de la zona quemada— saldrá de estos dos productos. Por eso es importante descargar exactamente los productos que elegimos y saber qué hay dentro.

**Qué puede salir mal.** Nos podemos equivocar en dos sitios. El primero: descargar lo que no es, como la tesela vecina, otro día u otro nivel de procesamiento. En la lista de productos aparecen, uno debajo de otro, nombres casi iguales. El segundo: que la descarga no se complete. Entonces el archivo comprimido quedará dañado.

**Cómo lo comprobaremos.**

- *Si es el producto correcto.* Cotejamos el nombre (el día, el nivel `MSIL2A`, la tesela `T29TPJ`) y miramos en el mapa que la huella del producto cubre nuestra ladera. Esa huella la muestra el propio Copernicus Browser.
- *Si está entero.* Aquí nos ayuda el propio archivo comprimido. En un `.zip`, cada fichero lleva apuntada su suma de verificación: un número corto calculado a partir del contenido del fichero [2]. Al descomprimir, el programa la vuelve a calcular y la compara. Si la descarga se cortó o algún fichero está dañado, la descompresión se detiene con un error. Si se descomprime sin errores, los ficheros están enteros.

## Cómo se hace

### Paso 1. Buscamos los productos del día

**Para qué.** Ver todos los productos tomados sobre la ladera el día que nos interesa y elegir el nuestro.

1. Abrimos Copernicus Browser: <https://browser.dataspace.copernicus.eu>. Entramos con nuestra cuenta; el nombre se ve arriba a la izquierda.
2. En el campo `Go to Place`, arriba a la derecha, escribimos `Bustantigo` y elegimos en la lista Bustantigo, en Allande.
3. A la izquierda está la pestaña `VISUALISE`. En la sección `DATA COLLECTIONS` elegimos `Sentinel-2` y, debajo, `Sentinel-2 L2A`.
4. Hacemos clic en la fecha y en el calendario elegimos el 3 de abril de 2026. La imagen del día aparece en el mapa.
5. Bajo el botón verde `Show latest date` pulsamos el enlace `Find products for current view`. Si no se ve el enlace, desplegamos el bloque de la fecha con la flecha de la derecha.

A la izquierda se abre la pestaña `SEARCH`: `Showing 2 results`. Son todos los productos del día que tocan lo que hay ahora en el mapa. En cada ficha de la lista hay una miniatura, el nombre del producto, el satélite (`Mission`), el instrumento (`Instrument`), el tamaño (`Size`) y la hora de la toma (`Sensing time`) [1].

### Paso 2. Comprobamos que es nuestro producto

**Para qué.** No descargar la tesela vecina.

1. Pasamos el ratón por encima de la ficha `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE`. En el mapa se resalta la huella del producto: un relleno verde con el borde discontinuo.
2. Miramos: el marco de nuestra zona de interés está entero dentro de la huella. La huella es grande: va desde la costa, al norte, hasta mucho más al sur del marco.

![Lista de productos del 3 de abril de 2026, con el ratón sobre la ficha T29TPJ: la huella del producto, resaltada; el marco de la zona de interés (amarillo), entero dentro de ella. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-03-products-april-3-tpj.jpg)

3. Pasamos el ratón por encima de la primera ficha, `…_T29TPH_…`. Se resalta otra huella, más al sur. Su borde norte cruza el extremo sur de nuestro marco: la tesela vecina solo roza la zona de interés por el borde, y no nos hace falta.

![La misma lista, con el ratón sobre la ficha T29TPH: la huella de la tesela vecina queda más al sur y solo toca el extremo sur del marco de la zona de interés. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-03-products-april-3-tph.jpg)

**Comprobación.** Leemos el nombre de nuestro producto por partes:

| Parte del nombre | Qué significa |
|---|---|
| `S2B` | satélite Sentinel-2B |
| `MSIL2A` | instrumento MSI, nivel L2A: reflectancia de superficie, después de la corrección atmosférica |
| `20260403T112109` | inicio de la toma de la franja: 3 de abril de 2026, 11:21:09 UTC (nuestra tesela se tomó un poco después, a las 11:29) |
| `R037` | órbita relativa 37 |
| `T29TPJ` | nuestra tesela |
| `20260403T153931` | hora a la que se generó el producto en tierra |

En la ficha, `Size`: `887MB`.

### Paso 3. Los tres botones de la ficha

Abajo a la derecha de la ficha hay tres iconos [1]:

- **La «i» dentro de un círculo: `Product info`.** Abre la ficha completa del producto: todo lo que se sabe de él. Aquí miramos ya la nubosidad de la escena cuando elegimos las imágenes.
- **La mira: `Zoom to product`.** Mueve el mapa para que se vea el producto entero.
- **La flecha hacia abajo: `Download product`.** Descarga el producto.

1. Pulsamos la mira. El mapa se aleja y se ve la tesela entera: un cuadrado de unos 110 por 110 km. Nuestra ladera es un trocito dentro de él.
2. Pulsamos la flecha hacia abajo. Bajo la ficha aparece una barra de descarga [1]. Mientras avanza, se puede seguir usando el navegador. Cuando la barra llegue al final, el archivo comprimido estará en la carpeta de descargas (`Downloads`).

**Comprobación.** En la carpeta de descargas hay un fichero `.zip` con `T29TPJ_20260403` en el nombre.

### Paso 4. Lo llevamos al proyecto y lo descomprimimos

**Para qué.** Dejar el producto donde va a vivir durante todo el proyecto: «tal como llegó», en una carpeta con la fecha de descarga.

1. En `bustantigo/data/` creamos la carpeta `s2_<date>`, donde `<date>` es la fecha de hoy con la forma `2026-12-13`. Así guardamos todos los datos descargados.
2. Movemos allí el archivo comprimido.
3. Lo descomprimimos. **Mac:** doble clic en el archivo comprimido. **Windows:** botón derecho → `Extract All…` → `Extract`. **Linux:** botón derecho → `Extract Here` (en las versiones nuevas de Files, `Extract`).
4. El archivo comprimido lo dejamos al lado: mientras exista, el producto siempre se puede volver a descomprimir.

**Comprobación.** La descompresión ha terminado sin ningún mensaje de error. Junto al archivo comprimido ha aparecido una carpeta que se llama como el producto, con `.SAFE` al final. Si la descompresión se ha detenido con un error, el archivo comprimido está dañado: lo movemos a `archive/` y lo descargamos de nuevo.

### Paso 5. El segundo producto: el 10 de abril

1. En la pestaña `VISUALISE` elegimos en el calendario el 10 de abril de 2026 y pulsamos `Find products for current view`.
2. Ese día la lista es más larga: `Showing 6 results`. Ese día pasaron sobre nuestra zona dos satélites: Sentinel-2A por la órbita `R037` (franja iniciada a las 11:21) y Sentinel-2B por la órbita `R137` (a las 11:06). De ahí que haya productos de distintas teselas y de dos pasadas. Necesitamos uno: `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE`. Pasamos el ratón por encima y comprobamos que el marco de la zona de interés está dentro de la huella resaltada. `Size`: `991MB`.

![Lista de productos del 10 de abril de 2026: seis productos de dos pasadas; el ratón, sobre la ficha T29TPJ de la órbita R037; el marco de la zona de interés, dentro de la huella. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-03-products-april-10.jpg)

3. Pulsamos la flecha hacia abajo y esperamos a que termine la descarga.
4. Movemos el archivo comprimido a la misma carpeta `bustantigo/data/s2_<date>/` y lo descomprimimos: Mac, doble clic; Windows, `Extract All…`; Linux, `Extract Here` (o `Extract`).

**Comprobación.** Se ha descomprimido sin errores, y al lado hay una segunda carpeta `.SAFE`. Aquí el satélite es otro, `S2A`: el gemelo de Sentinel-2B, en la misma órbita.

### Paso 6. Miramos por dentro

**Para qué.** Saber dónde está cada cosa, para no buscar a ciegas más adelante.

Abrimos la carpeta del producto del 3 de abril. En el primer nivel hay esto:

| Qué | Qué es |
|---|---|
| `…-ql.jpg` | una imagen pequeña de toda la tesela. Se abre con doble clic: sirve para ver rápidamente qué hemos descargado |
| `MTD_MSIL2A.xml` | la ficha del producto: satélite, hora, nivel, nubosidad y reglas para pasar los números a reflectancia |
| `manifest.safe` | el inventario: la lista de todos los ficheros del producto |
| `INSPIRE.xml` | una descripción breve del producto para los catálogos de datos europeos |
| `GRANULE` | la imagen de nuestra tesela propiamente dicha: lo principal |
| `DATASTRIP` | información sobre toda la franja de toma de la que se ha recortado la tesela |
| `HTML`, `rep_info` | material auxiliar: una página de descripción y los esquemas con los que están hechos los ficheros de la ficha |

Entramos en `GRANULE`. Hay una sola carpeta, `L2A_T29TPJ_A047396_20260403T112705`: nuestra tesela. Dentro hay:

| Qué | Qué es |
|---|---|
| `IMG_DATA` | las bandas: lo que hemos venido a buscar |
| `QI_DATA` | la calidad: informes de las comprobaciones y máscaras |
| `AUX_DATA` | datos meteorológicos y atmosféricos con los que se hizo la corrección atmosférica |
| `MTD_TL.xml` | la ficha de la tesela: proyección y ángulos del sol |

Abrimos `IMG_DATA`. Hay tres carpetas, una por cada tamaño de píxel:

| Carpeta | Qué contiene | Ocupa en nuestro caso |
|---|---|---|
| `R10m` | 7 ficheros: las bandas `B02`, `B03`, `B04` y `B08`, y tres capas más | 566 MB |
| `R20m` | 14 ficheros: las bandas `B05`, `B06`, `B07`, `B8A`, `B11` y `B12`, además de `B02`–`B04` rebajadas a 20 m, `B01` remuestreada a la malla de 20 m, y capas | 303 MB |
| `R60m` | 15 ficheros: casi todas las bandas a 60 m (salvo `B08`), entre ellas `B09`, y capas | 44 MB |

![La carpeta del producto del 10 de abril en Finder (vista de lista): GRANULE → L2A_T29TPJ_… → IMG_DATA → R20m: las bandas a 20 m, las capas AOT, SCL, TCI y WVP, y sus tamaños](../../images/ch04-03-safe-r20m.jpg)

Cada banda es un fichero aparte. El nombre lo dice todo: `T29TPJ_20260403T112109_B12_20m.jp2` es la tesela, la hora de la toma, la banda y el tamaño del píxel. La terminación `.jp2` corresponde al formato JPEG 2000: una imagen comprimida sin perder ni un solo valor [S2].

Además de las bandas, en estas carpetas están las capas ya hechas del nivel L2A:

- `TCI`: la imagen en color natural (true colour image), como la que vimos en el navegador;
- `SCL`: el mapa de clasificación de la escena: para cada píxel dice qué hay, ya sea nube, sombra, vegetación, suelo desnudo, agua o nieve;
- `AOT`: cuánto aerosol (bruma, polvo) había en el aire;
- `WVP`: cuánto vapor de agua había.

`AOT` y `WVP` son lo que la corrección atmosférica «quitó» de la imagen para obtener la reflectancia de superficie.

Ahora, `QI_DATA`. Aquí están los informes (`…_QUALITY.xml`) y las máscaras: imágenes que marcan los sitios en los que no hay que fiarse o en los que hay que ir con cuidado:

- `MSK_CLDPRB`: la probabilidad de nube en cada píxel;
- `MSK_SNWPRB`: la probabilidad de nieve;
- `MSK_DETFOO`: qué detector tomó cada sitio (una por banda);
- `MSK_QUALIT`: los píxeles defectuosos de cada banda.

![La carpeta QI_DATA del producto del 10 de abril: informes de calidad (XML) y máscaras de nubes, nieve, detectores y píxeles defectuosos por banda](../../images/ch04-03-qi-data.jpg)

**Comprobación.** Las bandas que necesitamos están ahí: `B04` y `B08`, en `R10m`; `B8A`, `B11` y `B12`, en `R20m`; y el mapa de clasificación de la escena, `SCL`, también en `R20m`.

### Paso 7. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Download — <today's date>
- folder: data/s2_<date>/ (zip kept next to the .SAFE)
- S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE: 887MB, slope inside footprint, unzipped without errors
- S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE: 991MB, slope inside footprint, unzipped without errors
- bands we need: R10m B04 B08; R20m B8A B11 B12 SCL
- rule: nothing is saved inside a .SAFE folder; our results go to work/
```

## Qué ha salido y qué significa

Los dos productos del par están en nuestro disco. Sabemos que son exactamente esos: el nombre, el día, la tesela y la huella en el mapa coinciden con lo que elegimos. Y sabemos que están enteros: los archivos comprimidos se han descomprimido sin errores. Sabemos dónde están las bandas para el mapa de la zona quemada y dónde está el mapa de clasificación de la escena, con el que descartaremos nubes y sombras.

**Límites.** La comprobación por descompresión nos dice que los ficheros han llegado sin daños. De la calidad de la propia imagen —nubes, sombras, bruma— no dice nada. Eso lo comprobamos a ojo y con el mapa de clasificación de la escena.

## Tres preguntas

1. ¿Por qué hemos pasado el ratón por las fichas en lugar de descargar sin más el primer producto de la lista?

:::{dropdown} Respuesta
Nuestra zona de interés la tocan dos teselas, y la primera de la lista es la vecina, `T29TPH`, que solo roza el extremo sur del marco. La huella en el mapa muestra al momento qué tesela cubre la zona entera.
:::

2. ¿Cómo hemos sabido que el archivo comprimido se descargó sin daños, sin calcular nada nosotros?

:::{dropdown} Respuesta
En el archivo comprimido, cada fichero lleva apuntada su suma de verificación. El programa de descompresión la recalcula y la coteja él solo. Si se ha descomprimido sin errores, los ficheros están enteros.
:::

3. ¿Por qué para la ladera nos bastan las bandas de 20 m?

:::{dropdown} Respuesta
La ladera son unos pocos kilómetros cuadrados, y a 20 m eso son miles de píxeles. Todas las bandas que necesitamos (`B8A`, `B11`, `B12`, `SCL`) están a 20 m, y los ficheros son mucho más ligeros: en nuestro caso, `B04` a 10 m ocupa 93 MB, y a 20 m, 26 MB.
:::

## Por qué podemos fiarnos

- **El producto es el que buscábamos.** El nombre, la hora de la toma y la tesela los hemos leído en la ficha del producto, y la huella la ha mostrado en el mapa el propio Copernicus Browser.
- **Los ficheros están enteros.** La suma de verificación de cada fichero la apuntó el servidor en el archivo comprimido, y la ha cotejado el programa de descompresión [2].
- **El contenido de la carpeta sale de nuestro propio disco.** Todos los nombres, el número de ficheros y los tamaños de las carpetas de las tablas están tomados de nuestro producto del 3 de abril [3].

## Dato curioso

Miremos los tamaños de las carpetas: 566, 303 y 44 MB. La carpeta `R60m` tiene más ficheros que `R10m` y, sin embargo, ocupa casi trece veces menos. Todo depende del tamaño del píxel. Un píxel de 60 m tiene 36 veces más superficie que uno de 10 m, así que en la tesela hay 36 veces menos píxeles. De ahí sale una regla sencilla: la banda más detallada es la que más pesa. Para una ladera de unos pocos kilómetros cuadrados nos basta con 20 m, y los ficheros serán ligeros.

## Trucos de programador

- **Pasamos el ratón por la ficha antes de descargar.** La huella en el mapa dice al momento si es la tesela correcta. Es más rápido que leer el nombre.
- **El archivo comprimido también es «tal como llegó».** Lo dejamos junto a la carpeta: mientras exista, el producto se puede volver a descomprimir sin descargarlo.
- **En la carpeta del producto, ni un solo fichero nuestro.** A veces los programas proponen guardar el resultado «junto al original», es decir, dentro de `.SAFE`. Elegimos siempre `work/`.
- **La imagen `…-ql.jpg`** es la forma más rápida de recordar, al cabo de un mes, qué producto hay en la carpeta.

## Términos nuevos

| Término | Explicación sencilla |
|---|---|
| Archivo comprimido (zip) | un solo fichero en el que va empaquetada una carpeta entera; así llega el producto desde el servidor |
| Suma de verificación (checksum) | número corto calculado a partir del contenido de un fichero; si cambia el fichero, cambia el número |
| `.SAFE` | carpeta de un producto Sentinel-2: bandas, fichas, máscaras e inventario |
| `Zoom to product` | botón de la mira: mostrar el producto entero en el mapa |
| `Download product` | botón de la flecha: descargar el producto |
| `TCI` | imagen ya hecha en color natural |
| `SCL` | mapa de clasificación de la escena: qué hay en cada píxel (nube, sombra, vegetación, suelo, agua, nieve) |
| `AOT`, `WVP` | aerosol y vapor de agua: lo que ha quitado la corrección atmosférica |
| Máscara | imagen que marca los píxeles de un tipo determinado (nube, nieve, datos defectuosos) |

## Errores posibles

**En la carpeta de descargas aparece directamente una carpeta, no un archivo comprimido.** Safari descomprime él solo lo que se descarga. No pasa nada: si se ha descomprimido, los ficheros están enteros. Muevan la carpeta `.SAFE` a `bustantigo/data/s2_<date>/`.

**La descompresión se ha detenido con un error.** El archivo comprimido está dañado o no se ha descargado del todo. Muévanlo a `archive/` y descárguenlo de nuevo.

**El marco de la zona de interés no está dentro de la huella.** Han elegido la tesela vecina (`T29TPH`) o un producto de otra pasada. Tomen la ficha que tiene `R037` y `T29TPJ` en el nombre.

**En Windows, la carpeta `.SAFE` ha quedado dentro de otra carpeta con el nombre del archivo comprimido.** Windows descomprime así. Muevan `.SAFE` a `s2_<date>`, y la carpeta vacía, a `archive/`.

## Pruébalo con tus datos

Para su incendio, elijan el día según sus reglas, busquen los productos con `Find products for current view`, pasen el ratón por cada ficha y encuentren aquella cuya huella cubre su zona de interés. Si la zona queda en el límite entre dos teselas, necesitarán las dos.

## Tres ejercicios

1. Abran el `…-ql.jpg` del producto del 10 de abril. Busquen las nubes. ¿Dónde están respecto a nuestra ladera?

:::{dropdown} Respuesta
La imagen muestra toda la tesela, y la nubosidad de la escena del 10 de abril es del 43 %, así que en ella hay nubes. La ladera se busca por la forma de los valles, cotejando con el mapa del navegador: sobre la ladera no hay nubes, y por eso se eligió este día.
:::

2. En la carpeta `R20m` del producto del 3 de abril, busquen las bandas con las que se monta la capa `SWIR` del navegador.

:::{dropdown} Respuesta
`B12`, `B8A` y `B04`: `T29TPJ_20260403T112109_B12_20m.jp2`, `…_B8A_20m.jp2` y `…_B04_20m.jp2`.
:::

3. ¿En qué se diferencia un producto L1C de uno L2A en la carpeta `IMG_DATA`? (Recuerden en qué se diferencian los niveles de procesamiento.)

:::{dropdown} Respuesta
En la L1C todas las bandas están en una sola carpeta, cada una con su resolución original, y entre ellas está `B10`, la banda de los cirros. En la L2A las bandas están repartidas en `R10m`, `R20m` y `R60m`, no hay `B10` y, en cambio, están las capas de la corrección atmosférica: `SCL`, `AOT` y `WVP`.
:::

## Lo que ya sabemos hacer

- Encontrar todos los productos de un día sobre la zona de interés y elegir el nuestro por su huella en el mapa.
- Usar los tres botones de la ficha del producto: ficha completa, mostrar en el mapa y descargar.
- Guardar lo descargado «tal como llegó» y entender que descomprimir sin errores es una comprobación de integridad.
- Encontrar en la carpeta `.SAFE` las bandas, el mapa de clasificación de la escena, las máscaras y las fichas.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| dos archivos comprimidos y dos carpetas `.SAFE` (3 y 10 de abril) | `bustantigo/data/s2_<date>/` |
| nombres, tamaños y dónde está cada banda | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [S2]: ESA, Copernicus SentiWiki. Sentinel-2 Products: formato SAFE, fichero `manifest.safe`, carpeta `GRANULE` con las imágenes en JPEG 2000 y los informes de calidad. <https://sentiwiki.copernicus.eu/web/s2-products> — consultado el 13 de diciembre de 2026.

1. Copernicus Data Space Ecosystem. Copernicus Browser: documentation (fichas de los resultados de búsqueda; botones `Product info` y `Download`; barra de descarga). <https://documentation.dataspace.copernicus.eu/Applications/Browser.html> — consultado el 13 de diciembre de 2026. Rótulos `Zoom to product` y `Download product`: Copernicus Browser 1.67.0, 13 de diciembre de 2026.
2. PKWARE. APPNOTE.TXT — .ZIP File Format Specification, 4.1.5: la integridad de cada fichero del archivo comprimido la garantiza una suma de verificación CRC-32. <https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT> — consultado el 13 de diciembre de 2026.
3. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tesela T29TPJ: productos del 3 y el 10 de abril de 2026; nombres, tamaños y contenido de las carpetas. Contains modified Copernicus Sentinel data (2026).
