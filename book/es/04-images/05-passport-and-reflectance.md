---
title: "4.5 Los metadatos de la imagen: el Sol y el número en reflectancia"
---

> **Ruta de la investigación.** Etapa 4 de 8: imágenes comparables. Los metadatos están leídos. Hoy pasamos del número del fichero a la reflectancia. Todos los índices que vienen después se calculan a partir de la reflectancia.

## Dónde estamos

Hemos abierto en SNAP las dos imágenes del par y hemos leído en sus metadatos cómo se tomaron. Se pueden comparar: coinciden el nivel, el procesamiento, la órbita y la malla.

En los metadatos hay otras dos cosas que nos harán falta a cada paso a partir de ahora.

- **Dónde estaba el Sol.** Del Sol depende cuánta luz recibió cada ladera. El sombreado del relieve lo hicimos con un «sol» que colocamos nosotros, donde le venía bien al ojo. Ahora sabremos dónde estaba el Sol de verdad.
- **Cómo se leen los números.** Decimos que una banda guarda la reflectancia, la fracción de luz entre 0 y 1. Pero si abrimos el fichero de una banda, nos encontramos números como 3367. Cómo se pasa de uno a otro también está escrito en los metadatos.

La pregunta de hoy: **¿dónde estaba el Sol cuando se tomó nuestra ladera, y cómo se convierte el número del fichero en reflectancia?**

## Qué tendremos al final

- Los dos ángulos del Sol del 3 y del 10 de abril, leídos en los metadatos, y lo que significan para nuestras laderas.
- La regla con la que el número del fichero se convierte en reflectancia. La encontraremos dos veces: en los metadatos y en SNAP.
- La reflectancia de un píxel de la zona quemada antes y después del incendio, calculada con nuestras propias manos.

## Preparación

- SNAP con los productos `[1]` (3 de abril) y `[2]` (10 de abril) abiertos. Si SNAP está cerrado, los volvemos a abrir como la otra vez: `File` → `Open Product...` → el fichero `MTD_MSIL2A.xml` de la carpeta del producto.
- El proyecto `bustantigo.qgz` en QGIS.
- Una calculadora.
- El fichero `bustantigo/log.txt`.

## Investigación

**Para qué lo necesita el proyecto.** A partir de ahora calcularemos con las imágenes índices y el mapa de la zona quemada, y más adelante, el verdor de la hierba en imágenes de distintos años. Todo eso se calcula a partir de la reflectancia. Si pasamos mal el número a reflectancia, el error entrará en cada píxel de cada imagen.

El Sol importa por otro motivo. El mismo arbusto, en una ladera que mira al Sol y en otra que le da la espalda, el satélite lo verá distinto: en la primera, más claro; en la segunda, más oscuro. Nuestra zona quemada está sobre una loma, y el fuego pasó por sus dos vertientes. Así que necesitamos saber qué vertiente estaba mejor iluminada el día de la imagen.

### Cómo se indica la posición del Sol

La posición del Sol en el cielo se indica con dos ángulos (figura 1).

**La altura**: cuánto ha subido el Sol sobre el horizonte. 0°, el Sol en el horizonte; 90°, justo encima de nuestra cabeza. La altura del «sol» ya la pusimos al hacer el sombreado: allí era de 45°.

**El ángulo cenital**: lo mismo, pero contado desde arriba: cuánto se aparta el Sol del punto que está justo encima de nuestra cabeza. El ángulo cenital y la altura suman siempre 90°. Los metadatos de Sentinel-2 guardan el ángulo cenital, así que hay que conocerlo.

**El acimut**: en qué lado del horizonte está el Sol. Se cuenta desde el norte en el sentido de las agujas del reloj, exactamente igual que la orientación de una ladera: 90°, el este; 180°, el sur. Por eso el acimut del Sol y la orientación de la ladera se pueden comparar directamente.

![Figura 1. Los dos ángulos del Sol el 10 de abril de 2026 a las 11:29 UTC. A la izquierda, vista lateral: la altura de 52° se cuenta desde el horizonte, y el ángulo cenital de 38°, desde la vertical; juntos suman 90°. A la derecha, vista desde arriba: el acimut de 155° se cuenta desde el norte en el sentido de las agujas del reloj; el Sol está al sur-sureste](../../images/ch04-05-sun-angles.svg)

### Cómo se guarda el número en el fichero

La reflectancia es un número decimal, por ejemplo 0,2367. Guardar números decimales sale caro: 4 bytes por píxel. Un número entero cabe en 2 bytes. Por eso la ESA hace lo mismo que una tienda con los precios: en lugar de 23,67 euros, escribe 2367 céntimos. La reflectancia se multiplica por 10 000 y se guarda como número entero: 0,2367 se convierte en 2367. A este número del fichero se le llama **DN** (digital number).

Hay una complicación. Los números enteros del fichero no pueden ser negativos, y la reflectancia a veces sí lo es. Sobre superficies muy oscuras, como el agua o una sombra profunda, después de la corrección atmosférica sale a veces un poco por debajo de cero. Es el ruido del instrumento y la imprecisión de la corrección. Para no perder esos valores, desde el 25 de enero de 2022 la ESA movió el comienzo de la escala: la reflectancia cero ya no se guarda con el número 0, sino con el 1000. Este movimiento se llama **desplazamiento** (offset) [1, 2]. El número 0 del fichero se reservó para «sin datos».

De ahí sale la regla de conversión (figura 2):

```
reflectance = (DN - 1000) / 10000
```

Primero restamos 1000: quitamos el desplazamiento. Después dividimos entre 10 000: quitamos los «céntimos».

![Figura 2. Dos escalas: arriba, el número del fichero; abajo, la reflectancia. A la reflectancia cero le corresponde el número 1000; los números del 1 al 999 son la reflectancia negativa de las superficies muy oscuras; el 0 significa «sin datos». Nuestro píxel de la zona quemada: 3367 → 0,237 (3 de abril) y 1461 → 0,046 (10 de abril)](../../images/ch04-05-number-ruler.svg)

### Qué nos puede engañar

- **El número desnudo en lugar de la reflectancia.** QGIS no sabe nada de las reglas de Sentinel-2 y muestra el número del fichero tal cual: 3367, no 0,237. Es fácil darse cuenta: la reflectancia nunca es mayor que 1, y el número del fichero va por miles.
- **El desplazamiento olvidado.** Si solo dividimos entre 10 000 y no restamos 1000, cada reflectancia sale 0,1 mayor que la real. Qué resulta de eso lo veremos en nuestro píxel.
- **Las imágenes antiguas.** Las imágenes procesadas antes del 25 de enero de 2022 no tienen desplazamiento, y para ellas la regla es otra: simplemente dividir entre 10 000 [3]. Más tarde, la ESA volvió a procesar el archivo histórico con versiones nuevas del programa [4], así que las imágenes de años anteriores aparecen de las dos maneras. Esto nos importa: para la historia de la ladera tomaremos imágenes de muchos años. Por eso, la regla de cada imagen la leemos siempre en sus metadatos.

## Cómo se hace

### Paso 1. Dónde estaba el Sol

**Para qué.** Leer los dos ángulos del Sol en los metadatos de nuestra tesela.

Los ángulos están en los metadatos de la tesela, junto al sistema de coordenadas que leímos la otra vez.

1. En `Product Explorer` desplegamos `[1]` → `Metadata` → `Granules` → `Level-2A_Tile_29TPJ` → `Geometric_Info`.
2. Dentro hay dos ramas: `Tile_Geocoding` (ya la abrimos) y `Tile_Angles`, «ángulos de la tesela». Desplegamos `Tile_Angles` con un clic en el triángulo de su izquierda.
3. Dentro de `Tile_Angles`, la primera fila es `Sun_Angles_Grid`, y la segunda, `Mean_Sun_Angle`, «ángulo medio del Sol». Debajo viene una lista larga, `Viewing_Incidence_Angles_Grids`: son los ángulos con los que miraba el propio instrumento. Hoy no nos hacen falta.
4. Hacemos doble clic en `Mean_Sun_Angle`. A la derecha se abre la pestaña `[1] Mean_Sun_Angle`.
5. Lo mismo para la segunda imagen: `[2]` → `Metadata` → `Granules` → `Level-2A_Tile_29TPJ` → `Geometric_Info` → `Tile_Angles` → doble clic en `Mean_Sun_Angle`.

**Comprobación.** En cada pestaña hay dos filas:

| Fila | 3 de abril | 10 de abril | Qué es |
|---|---|---|---|
| `ZENITH_ANGLE` | `40.71…` | `38.02…` | ángulo cenital, en grados |
| `AZIMUTH_ANGLE` | `155.78…` | `155.40…` | acimut, en grados |

![Pestaña Mean_Sun_Angle del producto del 3 de abril en SNAP: ZENITH_ANGLE 40.7100722089447, AZIMUTH_ANGLE 155.789627347366](../../images/ch04-05-mean-sun-angle.jpg)

Pasamos el ángulo cenital a altura: 90° − 40,7° = 49,3° el 3 de abril, y 90° − 38,0° = 52,0° el 10 de abril. El Sol estaba más o menos a medio camino entre el horizonte y el cenit. En una semana, a la misma hora, subió 2,7°: es primavera, y los días se alargan.

El acimut de 155° es el sur-sureste. En esa misma dirección buscamos el Sol cuando distinguíamos la sombra de una nube de la zona quemada.

¿Por qué se llama ángulo medio? La tesela es un cuadrado de 110 × 110 km, y sobre sus distintos bordes el Sol está en una posición algo distinta. En los metadatos está la media de toda la tesela. Sobre nuestra ladera, el ángulo puede apartarse de la media en fracciones de grado; para un trabajo fino, los metadatos traen también la malla de ángulos `Sun_Angles_Grid`, con un paso de 5 km. A nosotros nos basta la media.

### Paso 2. Qué significa el Sol para nuestras laderas

**Para qué.** Entender qué laderas estaban mejor iluminadas el día de la imagen y cuáles peor.

Aquí no hay que pulsar nada: calculamos con la calculadora.

Cuando hicimos el sombreado, vimos de qué depende la iluminación de una ladera: de lo de frente que le lleguen los rayos. La ladera vuelta hacia el Sol recibe los rayos casi de frente. La que le da la espalda, de refilón. Lo calculamos para el Sol real del 10 de abril y para una ladera de 26° de pendiente, como nuestra celda del relieve. Cada orientación la comparamos con el terreno llano de al lado: su iluminación la tomamos como el 100 %.

La fórmula ya la conocemos por el sombreado: cos(i) = sin(h) · cos(s) + cos(h) · sin(s) · cos(a − e). Aquí h es la altura del Sol; a, su acimut; s, la pendiente de la ladera, y e, su orientación. En el sombreado pusimos un sol convencional; ahora ponemos el real: h = 52,0°, a = 155,4° (metadatos de la tesela, 10 de abril). La pendiente es s = 26°.

1. Dos números que no dependen de la orientación: sin(52,0°) · cos(26°) = 0,788 · 0,899 = 0,708 y cos(52,0°) · sin(26°) = 0,616 · 0,438 = 0,270.
2. Terreno llano: pendiente 0, y cos(i) = sin(52,0°) = 0,788. Ese es nuestro 100 %.
3. Ladera al sur, e = 180°: cos(155,4° − 180°) = cos(−24,6°) = 0,909. cos(i) = 0,708 + 0,270 · 0,909 = 0,954. Comparado con el terreno llano: 0,954 / 0,788 = 1,21, es decir, el 121 %.
4. Ladera al norte, e = 0°: cos(155,4°) = −0,909. cos(i) = 0,708 − 0,270 · 0,909 = 0,463; 0,463 / 0,788 = 0,59, es decir, el 59 %.
5. Nuestra celda, e = 230°: cos(155,4° − 230°) = cos(−74,6°) = 0,266. cos(i) = 0,708 + 0,270 · 0,266 = 0,780; 0,780 / 0,788 = 0,99, es decir, el 99 %.

Las demás orientaciones se calculan igual; las ocho están reunidas en la figura 3.

![Figura 3 (la misma fórmula para las ocho orientaciones). Cuánta luz solar recibe una ladera de 26° de pendiente según hacia dónde mira; 10 de abril de 2026, 11:29 UTC; el 100 % es el terreno llano de al lado. Las laderas orientadas al sur y al sureste reciben alrededor del 120 %; al este, el 104 %; al suroeste, el 102 %; al oeste, el 76 %; al norte y al noroeste, el 58–59 %](../../images/ch04-05-sun-on-slopes.svg)

Qué se ve en la figura:

- **La ladera de cara al Sol** (sur, sureste) recibe más luz que el terreno llano: alrededor del 120 %.
- **La ladera de lado al Sol** (este, suroeste) recibe más o menos lo mismo que el terreno llano.
- **La ladera de espaldas al Sol** (norte, noroeste), algo más de la mitad.

Nuestra celda mira al suroeste, a 230°. Recibió el 99 %: casi como el terreno llano.

Y una observación que es fácil pasar por alto. En el sombreado pusimos el «sol» al noroeste, y la vertiente oeste de nuestra loma salió clara, y la este, oscura. El Sol real estaba al sur-sureste, y todo es al revés: la vertiente este de la loma recibió el 104 %, y la oeste, el 76 % (la misma fórmula con e = 90° y e = 270°). El sombreado sirve para ver la forma del relieve. Para saber cuánta luz recibió una ladera el día de la imagen, hace falta el Sol real.

¿Por qué importa esto para la investigación? El mismo brezo, en una ladera norte, recibió casi la mitad de luz solar directa que en una ladera sur, y en la imagen se verá más oscuro. El nivel L2A lo corrige en parte: el programa Sen2Cor tiene en cuenta el relieve con el modelo de elevaciones Copernicus DEM, con un paso de 30 m: así está escrito en los metadatos de nuestros productos, campo `PRODUCTION_DEM_TYPE` = `CopernicusDEM30` [5, 6]. Pero el modelo de 30 m no ve los pequeños escalones que ve nuestro modelo de 2 m, y la diferencia no se borra del todo. Por eso, lo quemado y lo no quemado los comparamos dentro de las mismas clases de orientación: norte con norte, sur con sur. Así está escrito en nuestro plan de investigación.

### Paso 3. La regla de conversión en los metadatos del producto

**Para qué.** Encontrar en los metadatos los dos números de la regla: entre cuánto dividir y cuánto restar.

1. En `Product Explorer` desplegamos `[2]` → `Metadata` → `Level-2A_User_Product` → `General_Info`.
2. Hacemos doble clic en `Product_Image_Characteristics`, «características de la imagen». Se abre la pestaña `[2] Product_Image_Characteristics`.
3. Arriba hay muchas filas `PHYSICAL_GAINS`. Son para otra conversión; no nos hacen falta. Bajamos hasta la fila `QUANTIFICATION_VALUES_LIST` y la desplegamos con el triángulo.

**Comprobación.** La primera fila de dentro es `BOA_QUANTIFICATION_VALUE`, con el valor `10000`. Es el número entre el que dividimos. `BOA` (bottom of atmosphere) significa «en la superficie, bajo la atmósfera», es decir, la reflectancia del nivel L2A.

4. Desplegamos la fila `BOA_ADD_OFFSET_VALUES_LIST`.

**Comprobación.** Dentro hay filas `BOA_ADD_OFFSET`, todas con `-1000`. Es el desplazamiento, una fila por cada banda del instrumento. Es decir, el desplazamiento es el mismo en todas las bandas.

5. Por el mismo camino abrimos `Product_Image_Characteristics` de `[1]`.

**Comprobación.** El 3 de abril, los mismos números: `10000` y `-1000`.

![Product_Image_Characteristics en SNAP: en QUANTIFICATION_VALUES_LIST, BOA_QUANTIFICATION_VALUE 10000; en BOA_ADD_OFFSET_VALUES_LIST, trece filas BOA_ADD_OFFSET con el valor -1000](../../images/ch04-05-product-image-characteristics.jpg)

En los metadatos, la regla está escrita así: sumar el desplazamiento y dividir entre el factor de escala. El desplazamiento es negativo, así que «sumar −1000» es lo mismo que «restar 1000». Obtenemos nuestra regla: (DN − 1000) / 10 000.

### Paso 4. La misma regla dentro de SNAP

**Para qué.** Comprobar que SNAP, que va a convertir los números por nosotros, lo hace con la misma regla.

1. En `Product Explorer` desplegamos `[2]` → `Bands` y hacemos un clic en la banda `B8A`.
2. Menú `Analysis` → `Information`.

**Comprobación.** La ventana `Information` muestra la información de la banda. Nos interesan cuatro filas:

| Fila | En nuestro caso | Qué es |
|---|---|---|
| `Raw data type:` | `uint16` | cómo está el número en el fichero: entero, 2 bytes |
| `Geophysical data type:` | `float32` | qué muestra SNAP: un número decimal |
| `Scaling factor:` | `1.0E-4` | por cuánto multiplica SNAP el número del fichero: 0,0001 |
| `Scaling offset:` | `-0.1` | qué suma SNAP después de multiplicar |

La notación `1.0E-4` significa 1,0 × 10⁻⁴, es decir, 0,0001.

![Ventana Information de la banda B8A del producto del 10 de abril en SNAP: Raw data type uint16, Geophysical data type float32, Scaling factor 1.0E-4, Scaling offset -0.1](../../images/ch04-05-b8a-information.jpg)

SNAP calcula así: número × 0,0001 − 0,1. Parece otra regla, pero es la misma. Multiplicar por 0,0001 es lo mismo que dividir entre 10 000. Y 0,1 es nuestro 1000, también dividido entre 10 000. Lo comprobamos con el número 3367, que enseguida veremos nosotros mismos en el fichero:

```
metadata: (3367 - 1000) / 10000 = 0.2367
SNAP:      3367 * 0.0001 - 0.1  = 0.3367 - 0.1 = 0.2367
```

El resultado es el mismo. Es decir, cuando SNAP muestra una banda, muestra la reflectancia real, con el desplazamiento.

### Paso 5. El número del fichero

**Para qué.** Ver con nuestros propios ojos el número que hay en el fichero. Nos lo enseñará QGIS, que lee el fichero tal cual.

**Data**

- La banda `B8A` del 3 de abril: en la carpeta del producto `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE` → `GRANULE` → `L2A_T29TPJ_A047396_20260403T112705` → `IMG_DATA` → `R20m` → `T29TPJ_20260403T112109_B8A_20m.jp2`.
- La banda `B8A` del 10 de abril: en la carpeta del producto `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE` → `GRANULE` → `L2A_T29TPJ_A056405_20260410T112408` → `IMG_DATA` → `R20m` → `T29TPJ_20260410T112131_B8A_20m.jp2`.
- Las dos carpetas de producto están en `bustantigo/data/s2_<date>/`.

1. Abrimos `bustantigo.qgz` en QGIS.
2. Menú `Layer` → `Add Layer` → `Add Raster Layer…` Con teclas: macOS, `Cmd+Shift+R`; Windows y Linux, `Ctrl+Shift+R`. Se abre la ventana `Data Source Manager` en la pestaña `Raster`.
3. `Source Type`: está marcado `File`. Lo dejamos.
4. En el campo `Raster dataset(s)` pulsamos `…` y vamos por la ruta del primer fichero de la lista `Data`. Elegimos `T29TPJ_20260403T112109_B8A_20m.jp2`, pulsamos `Open` y después `Add`.
5. Volvemos a pulsar `…`, vamos por la ruta del segundo fichero, elegimos `T29TPJ_20260410T112131_B8A_20m.jp2` y pulsamos `Open`, `Add` y `Close`.

En el panel `Layers` han aparecido dos capas: `T29TPJ_20260403T112109_B8A_20m` y `T29TPJ_20260410T112131_B8A_20m`. Cada una es la tesela entera en tonos de gris.

6. Botón derecho en la capa `T29TPJ_20260410T112131_B8A_20m` → `Properties…` → pestaña `Information`. Miramos la fila `Data type` en el apartado `Information from provider`.

**Comprobación.** `Data type` es `UInt16 - Sixteen bit unsigned integer`: un número entero sin signo de 16 bits, es decir, de 2 bytes. Es lo mismo que SNAP llamaba `uint16`. Cerramos la ventana.

7. Llevamos el mapa a un punto en el centro de la zona quemada. Abajo, en la ventana de QGIS, en el campo `Coordinate`, borramos lo que haya, escribimos `688550,4802050` y pulsamos Enter. En el campo `Scale` escribimos `1:2000` y volvemos a pulsar Enter. Este punto es el centro de un píxel de la banda `B8A`; aquí el fuego pasó con fuerza.
8. Activamos la herramienta `Identify Features`. Abajo, en el panel `Identify Results`, en la lista `Mode`, tiene que estar `Top Down`.
9. Hacemos clic justo en el centro del mapa.

**Comprobación.** En el panel `Identify Results` desplegamos los bloques de las dos capas nuevas. En el panel, los nombres salen cortados: `T29TPJ_2…`. Arriba está la capa que añadimos la última, la del 10 de abril; debajo, la del 3 de abril. Leemos la fila `Band 1`:

| Capa | `Band 1` |
|---|---|
| `T29TPJ_20260410T112131_B8A_20m` (arriba) | `1461` |
| `T29TPJ_20260403T112109_B8A_20m` (abajo) | `3367` |

Más abajo, en el apartado `(Derived)`, las dos tienen `Column` 4427 y `Row` 4898: es el mismo píxel en las dos imágenes.

![QGIS: la banda B8A ampliada, con píxeles de 20 m; en el panel Identify Results, la capa de arriba (10 de abril) tiene Band 1 = 1461, y la de abajo (3 de abril), 3367; Column 4427, Row 4898. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-05-identify.jpg)

Ahí está el número del fichero. Son miles, no fracciones de la unidad: todavía no es la reflectancia.

### Paso 6. Pasamos el número a reflectancia

**Para qué.** Obtener la reflectancia con nuestras propias manos y entender qué nos dice.

Calculamos con la regla:

```
3 April:  (3367 - 1000) / 10000 = 2367 / 10000 = 0.2367
10 April: (1461 - 1000) / 10000 =  461 / 10000 = 0.0461
```

**Comprobación.** La reflectancia del píxel en `B8A` (`NIR`): 0,237 antes del incendio y 0,046 después. Son los mismos números que obtendríamos si leyéramos este píxel en SNAP (figura 4, a la izquierda).

Qué dicen estos números. Después del incendio, la reflectancia en el `NIR` cayó a la quinta parte: de 0,237 quedó 0,046, es decir, el 19 % de la de antes. Así tiene que ser: la hoja viva refleja bien el `NIR`, y la zona quemada, mal. Comparémoslo con lo que medimos en Copernicus Browser el 10 de abril: en el centro de la zona quemada, `B8A` daba 0,067, y en la ladera sin quemar, 0,341. Después del incendio, nuestro píxel es como la zona quemada.

Ahora veamos qué pasaría si olvidáramos el desplazamiento y solo dividiéramos entre 10 000:

```
3 April:  3367 / 10000 = 0.3367   (instead of 0.2367)
10 April: 1461 / 10000 = 0.1461   (instead of 0.0461)
```

Los dos números han subido 0,1. Pero lo peor es otra cosa: ha cambiado la proporción. Con la regla correcta, después del incendio quedó el 19 % de la reflectancia; con el desplazamiento olvidado, el 43 % (figura 4, a la derecha). El fuego parecería la mitad de fuerte de lo que fue en realidad. Y los índices de zona quemada a los que vamos se calculan precisamente con proporciones así entre bandas.

![Figura 4. A la izquierda: el mismo píxel; en el fichero, 3367; con la regla de los metadatos (−1000, ÷ 10 000) y con la regla de SNAP (× 0,0001 − 0,1) sale la misma reflectancia, 0,2367. A la derecha: la reflectancia del píxel de la zona quemada antes y después del incendio; con el desplazamiento, después del incendio queda el 19 %; sin él, el 43 %, y el fuego parece la mitad de fuerte](../../images/ch04-05-one-pixel.svg)

### Paso 7. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Image metadata: sun and reflectance — <today's date>
- sun (Mean_Sun_Angle, tile metadata): 3 April zenith 40.71, azimuth 155.79; 10 April zenith 38.02, azimuth 155.41
- sun height = 90 - zenith: 49.3 (3 April), 52.0 (10 April); sun in the south-south-east
- light on a 26 deg slope, 10 April, flat ground = 100%: facing S or SE about 120%, E 104%, SW 102%, W 76%, N 59%; our cell (SW) 99%
- rule (both metadata files): BOA_QUANTIFICATION_VALUE 10000, BOA_ADD_OFFSET -1000 in all bands
- reflectance = (DN - 1000) / 10000; SNAP B8A: scaling factor 1.0E-4, offset -0.1 -> the same rule
- B8A at the burn point 688550, 4802050 (QGIS Identify, column 4427, row 4898): DN 3367 -> 0.2367 (3 April), DN 1461 -> 0.0461 (10 April); 19% left after the fire
- offset forgotten: 0.3367 and 0.1461 -> 43% left instead of 19%; read the rule in the metadata of every image
```

Las dos capas `B8A` las dejamos en QGIS: todavía nos harán falta.

## Qué ha salido y qué significa

Hemos leído en los metadatos dos cosas en las que nos apoyaremos a partir de ahora.

**El Sol.** Los dos días estaba al sur-sureste, a unos 50° sobre el horizonte. Las laderas que miran al sur y al sureste recibieron más luz que el terreno llano. Las orientadas al norte, algo más de la mitad. La vertiente este de nuestra loma estuvo mejor iluminada que la oeste. Por eso, lo quemado y lo no quemado los comparamos dentro de una misma orientación.

**Los números.** El número del fichero todavía no es la reflectancia. La reflectancia sale con la regla (DN − 1000) / 10 000. Esta regla está escrita en los metadatos, y SNAP calcula con ella. A partir de ahora tomaremos la reflectancia de SNAP: lo hemos comprobado. Y para las imágenes de años anteriores, la regla la leemos cada vez en los metadatos: no todas las imágenes tienen desplazamiento.

**Límites del resultado.** La luz por orientaciones la hemos calculado para una ladera de una sola pendiente, 26°, y para un solo momento: el 10 de abril a las 11:29. La reflectancia está calculada para un píxel y una banda. Qué dice ese píxel de la vegetación todavía no lo sabemos.

## Tres preguntas

1. La altura del Sol es de 52°. ¿Cuánto vale el ángulo cenital?

   :::{dropdown} Respuesta
   90° − 52° = 38°. La altura se cuenta desde el horizonte, y el ángulo cenital, desde el punto que está sobre nuestra cabeza; juntos suman 90°.
   :::

2. ¿Por qué en el fichero hay 3367, y no 0,2367?

   :::{dropdown} Respuesta
   En el fichero, un número entero ocupa 2 bytes, y uno decimal, 4. Por eso la reflectancia se guarda como entero: se multiplica por 10 000 y la escala se desplaza 1000 para que quepan también los valores negativos. La regla inversa está en los metadatos.
   :::

3. ¿Por qué una ladera norte se ve en la imagen más oscura que una sur, aunque en las dos crezca lo mismo?

   :::{dropdown} Respuesta
   En el momento de la toma, el Sol estaba al sur. La ladera sur recibía los rayos casi de frente y estaba mejor iluminada; la norte, de refilón. El 10 de abril, una ladera de 26° orientada al sur recibió alrededor del 120 % de la luz del terreno llano, y una orientada al norte, alrededor del 59 %.
   :::

## Por qué podemos fiarnos

- **La regla está en dos sitios.** Los metadatos (−1000, ÷ 10 000) y SNAP (× 0,0001 − 0,1) dan, con el número 3367, el mismo resultado: 0,2367.
- **La iluminación de las laderas está calculada con la misma fórmula que el sombreado.** El sur, el norte y nuestra celda los calculamos con la calculadora; las demás orientaciones de la figura salen de la misma fórmula. La fórmula la comprobamos cuando hicimos el sombreado: para nuestra celda y el «sol» del sombreado, el cálculo dio 170, y QGIS mostró 170.
- **La reflectancia es razonable.** Está entre 0 y 1, y después del incendio cayó en el `NIR`, como tiene que pasar en una zona quemada.

## Dato curioso

El satélite de la órbita 37 pasa sobre nuestra ladera siempre a la misma hora, hacia las 11:29 UTC. Pero el Sol, en ese momento, está en posiciones muy distintas según el mes. El 21 de junio sube hasta 67°; el 10 de abril, hasta 52°; el 21 de diciembre, solo hasta 22° [7].

Tomemos una ladera norte de 26° de pendiente (figura 5). En junio y en abril, los rayos le llegan desde arriba. En diciembre, el Sol está a 22°, más bajo de lo inclinada que está la ladera. Los rayos pasan por encima, y la ladera entera queda en su propia sombra. La regla es sencilla: **si el Sol está más bajo que la pendiente de la ladera, la ladera que le da la espalda no recibe ni un rayo de luz directa.**

![Figura 5 (alturas del Sol según la calculadora solar de la NOAA [7]). Altura del Sol a las 11:29 UTC y una ladera norte de 26° de pendiente: el 21 de junio (67°) y el 10 de abril (52°), los rayos llegan a la ladera; el 21 de diciembre (22°), el rayo pasa por encima, y la ladera queda en su propia sombra. Figura aproximada: el 21 de diciembre, el acimut del Sol es de 166°](../../images/ch04-05-sun-seasons.svg)

Por eso, para la historia de la ladera compararemos imágenes de la misma época del año. Una imagen de invierno de una ladera norte habla más de la sombra que de la vegetación.

## Trucos de programador

- **Primero, los metadatos.** Antes de calcular nada con una imagen, buscamos en sus metadatos el factor de escala y el desplazamiento. Es un minuto, y un error en la regla estropea todo lo que se calcule después.
- **SNAP muestra la reflectancia; QGIS, el número del fichero.** Si en un programa sale 0,237 y en el otro 3367, puede ser el mismo píxel.
- **`Analysis` → `Information` sobre una banda** muestra con qué regla convierte SNAP los números.
- **El acimut del Sol y la orientación de la ladera se cuentan igual**, desde el norte en el sentido de las agujas del reloj. Si están cerca, la ladera mira al Sol. Si se diferencian en 180°, le da la espalda.

## Términos nuevos

| Término | Explicación sencilla |
|---|---|
| Altura del Sol | cuántos grados ha subido el Sol sobre el horizonte |
| Ángulo cenital del Sol | cuántos grados se aparta el Sol del punto que está justo encima de nuestra cabeza; altura + ángulo cenital = 90° |
| Acimut del Sol | en qué lado del horizonte está el Sol; se cuenta desde el norte en el sentido de las agujas del reloj, como la orientación |
| `Mean_Sun_Angle` | ángulo medio del Sol en toda la tesela, en los metadatos de la tesela |
| Número del fichero (DN) | número entero con el que la banda está guardada en el fichero; todavía no es la reflectancia |
| Factor de escala (`BOA_QUANTIFICATION_VALUE`) | entre cuánto se divide el número del fichero; en Sentinel-2 L2A, 10 000 |
| Desplazamiento (`BOA_ADD_OFFSET`) | movimiento de la escala para poder guardar reflectancias negativas; desde el 25 de enero de 2022, −1000 |
| `uint16`, `UInt16` | número entero sin signo de 2 bytes, de 0 a 65 535 |
| `Scaling factor`, `Scaling offset` | la regla de conversión de SNAP: multiplicar y después sumar |

## Errores posibles

**En `Tile_Angles` no se ve `Mean_Sun_Angle`.** Es la segunda fila, justo debajo de `Sun_Angles_Grid`. Más abajo empieza la larga lista `Viewing_Incidence_Angles_Grids`; si han bajado por ella, vuelvan arriba.

**En la ventana `Information` no aparece la fila `Scaling factor`.** Está seleccionado el producto, no una banda. Hagan un clic en `B8A` en la rama `Bands` y vuelvan a abrir `Analysis` → `Information`.

**A ustedes `Scaling offset` les sale `0.0`, y en los metadatos el desplazamiento es −1000.** En la configuración de SNAP está desactivada la conversión con desplazamiento. Abran la configuración de SNAP (Windows y Linux, `Tools` → `Options`; macOS, la opción de preferencias del menú `snap`), vayan a la pestaña `OptTbx` → `Sentinel-2 Reader`, marquen la casilla `Add negative radiometric offset` y vuelvan a abrir el producto [3].

**`Band 1` en QGIS sale algo distinto de nuestros números.** El mapa se muestra a escala pequeña, y QGIS lee una copia reducida del ráster. Pongan `1:2000` en el campo `Scale` y hagan clic justo en el centro del mapa.

**No se encuentra el fichero `B8A`.** Está en la carpeta `R20m`. En la carpeta `R10m` no hay banda `B8A`.

## Pruébalo con tus datos

Abran los metadatos del producto de su incendio. Busquen el ángulo del Sol y miren qué laderas de su zona quemada miraban ese día al Sol y cuáles le daban la espalda. Busquen en `Product_Image_Characteristics` la fila `BOA_ADD_OFFSET_VALUES_LIST`. Si no está, la imagen se procesó con una versión antigua, y no hay que restar el desplazamiento.

## Tres ejercicios

1. Según la figura 3: ¿qué vertiente de la loma estaba mejor iluminada el 10 de abril, la este o la oeste? ¿Por qué en el sombreado salía al revés?

   :::{dropdown} Respuesta
   La este, con un 104 % frente a un 76 %: el Sol estaba al sur-sureste, es decir, un poco al este del sur. En el sombreado, el «sol» estaba al noroeste, y por eso salió clara la vertiente oeste.
   :::

2. Abran en QGIS, de la misma manera, la banda `B12` de las dos fechas: `IMG_DATA` → `R20m` → `T29TPJ_20260403T112109_B12_20m.jp2` y `T29TPJ_20260410T112131_B12_20m.jp2`. Lean `Band 1` en el mismo punto, `688550,4802050`, y pásenlo a reflectancia. ¿Qué es mayor después del incendio, `B12` o `B8A`?

   :::{dropdown} Respuesta
   El 3 de abril, `Band 1` es 2192, y la reflectancia, (2192 − 1000) / 10 000 = 0,119; el 10 de abril, 2171, y la reflectancia, 0,117. `B12` casi no ha cambiado, y `B8A` ha bajado de 0,237 a 0,046. Antes del incendio, `B8A` era mayor que `B12`; después, al revés: el `SWIR` es mayor que el `NIR`, como en la zona quemada de la capa `SWIR`.
   :::

3. El punto `688390,4801970` también está dentro del perímetro de la zona quemada de EFFIS. Lean en él `B8A` de las dos fechas y pásenlo a reflectancia. ¿Qué ven?

   :::{dropdown} Respuesta
   El 3 de abril, 2599, con una reflectancia de 0,160; el 10 de abril, 2670, con una reflectancia de 0,167. La reflectancia en el `NIR` no ha bajado; incluso ha subido un poco: en este píxel no se ve fuego, aunque está dentro del perímetro. El perímetro de EFFIS está trazado a grandes rasgos, con imágenes de píxeles grandes, y dentro puede haber sitios que el fuego rodeó. Por eso, más adelante construiremos nuestro propio mapa de la zona quemada, píxel a píxel.
   :::

## Lo que ya sabemos hacer

- Encontrar en los metadatos de la tesela la posición del Sol y pasar el ángulo cenital a altura.
- Entender qué laderas estaban mejor iluminadas el día de la imagen y cuáles peor.
- Encontrar en los metadatos del producto la regla de conversión: el factor de escala y el desplazamiento.
- Ver en SNAP con qué regla convierte una banda.
- Leer en QGIS el número del fichero y pasarlo a reflectancia con nuestras propias manos.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| los ángulos del Sol, la luz según la orientación de la ladera, la regla de conversión, la reflectancia de `B8A` antes y después | `bustantigo/log.txt` |
| las capas `B8A` del 3 y el 10 de abril | el proyecto `bustantigo.qgz` |

## Fuentes

Lectura de apoyo [SN]: ESA. SNAP Help: los apartados sobre los metadatos del producto y sobre la ventana `Information` (ayuda integrada de SNAP 14, menú `Help`).

1. ESA, Sentinel Online. Sentinel-2 MSI: Level-2A Algorithms and Products: desde la versión de procesamiento 04.00 (25 de enero de 2022), la escala L2A está desplazada con `BOA_ADD_OFFSET` para guardar la reflectancia negativa sobre superficies muy oscuras; al principio, −1000 en todas las bandas; DN = 0 sigue significando «sin datos». La página ya no está en la dirección anterior; copia de Web Archive del 23 de febrero de 2024: <https://web.archive.org/web/20240223141216/https://sentinel.esa.int/web/sentinel/technical-guides/sentinel-2-msi/level-2a-algorithms-products> — consultado el 16 de diciembre de 2026.
2. ESA, Copernicus. Copernicus Sentinel-2: Major Products Upgrade Upcoming (2021): el desplazamiento `BOA_ADD_OFFSET` en los productos L2A. <https://sentinels.copernicus.eu/-/copernicus-sentinel-2-major-products-upgrade-upcoming> — consultado el 14 de diciembre de 2026.
3. ESA STEP Forum. [INFO] Introduction of additional Radiometric Offset in PB04.00 products: desplazamiento L2A de −1000; antes de la versión 04.00, los valores negativos se recortaban; en SNAP, la conversión con desplazamiento se activa con la opción `Add negative radiometric offset` de `Sentinel-2 Reader`. <https://forum.step.esa.int/t/info-introduction-of-additional-radiometric-offset-in-pb04-00-products/35431> — consultado el 14 de diciembre de 2026. Nombre de la opción cotejado en SNAP 14.0.0.
4. ESA, Copernicus SentiWiki. S2 Processing: las mejoras de las versiones de procesamiento hasta la 04.00 se han trasladado al archivo histórico. <https://sentiwiki.copernicus.eu/web/s2-processing> — consultado el 14 de diciembre de 2026.
5. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tesela T29TPJ: productos del 3 y el 10 de abril de 2026, metadatos `MTD_MSIL2A.xml` (`Product_Image_Characteristics`) y `MTD_TL.xml` (`Mean_Sun_Angle`, `Sun_Angles_Grid`); bandas `B8A` y `B12`, de 20 m, en los puntos 688550, 4802050 y 688390, 4801970. Contains modified Copernicus Sentinel data (2026).
6. Copernicus Data Space Ecosystem. Imminent deployment of Copernicus DEM at 30m resolution for Sentinel-2 products, 6 de diciembre de 2023: desde la versión de procesamiento 05.10, los productos L1C y L2A se hacen con el Copernicus DEM de 30 m. <https://dataspace.copernicus.eu/node/909> — consultado el 17 de diciembre de 2026.
7. NOAA Global Monitoring Laboratory. Solar Calculator: altura y acimut del Sol para 43,35° N, 6,67° O, 11:29 UTC: 21 de junio de 2026, 67°; 10 de abril, 52°; 21 de diciembre, 22° (acimut de 166°). <https://gml.noaa.gov/grad/solcalc/> — consultado el 20 de diciembre de 2026.
