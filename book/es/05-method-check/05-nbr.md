---
title: "NBR"
site:
  hide_footer_links: true
---

> **Ruta de la investigación.** Etapa 5 de 8: comprobación del método. La clave de corrección está lista: los 225 puntos tienen sus etiquetas finales, apuntadas antes de cualquier índice. Hoy calculamos el primer índice de quema, NBR, en las dos fechas. Y antes comprobamos si en las imágenes hay algo que tengamos que enmascarar: nubes, sus sombras, agua.

## Dónde estamos

Tenemos el producto de trabajo de SNAP: las dos fechas, el 3 y el 10 de abril de 2026, en una misma malla de 20 m, con una ventana de 250 × 300 píxeles alrededor de la zona quemada. Las bandas llevan la fecha en el nombre: `B8A_pre`, `B8A_post`, etcétera.

Cuando miramos el espectro de un punto antes y después del incendio, vimos lo principal. En el píxel quemado, el infrarrojo cercano (`B8A`) cayó casi cinco veces: 0,2367 → 0,0461. El infrarrojo de onda corta (`B12`) apenas cambió: 0,1192 → 0,1171. Y en la ladera no quemada, `B8A` hasta subió un poco: 0,2227 → 0,2412.

La vista ve ese cambio enseguida. Pero el mapa de la zona quemada tiene que poner un número en cada uno de los 75 000 píxeles de la ventana, no en tres puntos.

La pregunta de hoy: **¿cómo convertimos la física de la reflectancia en un solo número para cada píxel, y qué hay en las imágenes que puede estropear ese número?**

## Qué tendremos al final

- Dos bandas nuevas en el producto del par: `NBR_pre` y `NBR_post`, el índice de quema en cada píxel de la ventana, antes y después del incendio.
- Una tabla: cuántos píxeles asignó el mapa de clases SCL a cada clase en cada fecha, y la decisión de qué enmascarar.
- Una anotación en el diario del proyecto.

Lo que aprendemos a hacer: construir un índice a partir de dos bandas en SNAP (`Band Maths`) y comprobar una máscara de nubes y sombras ya hecha con nuestros propios ojos y con números, en lugar de fiarnos de ella sin más.

## Preparación

- SNAP, abierto.
- El producto de trabajo del par: `bustantigo/work/work/s2_pair_20m_window.dim` (con la carpeta `s2_pair_20m_window.data` al lado). Lo hicimos cuando pusimos las dos fechas en una sola malla.
- Una calculadora a mano.
- Tiempo: alrededor de una hora.

## Investigación

### Qué dice la física

Ya sabemos cómo cambia el fuego la reflectancia.

- El **infrarrojo cercano** (`NIR`; aquí, la banda `B8A`, 0,865 µm) lo reflejan mucho las hojas vivas: la luz se dispersa muchas veces dentro de la hoja y vuelve a salir. Si la hoja se quema, la reflectancia cae.
- El **infrarrojo de onda corta** (`SWIR`; aquí, `B12`, 2,2 µm) lo absorbe el agua de las hojas. Si la vegetación se seca y se quema, el agua desaparece, queda la tierra al descubierto, y la reflectancia suele subir.

Key y Benson, autores del método de evaluación de zonas quemadas del sistema FIREMON (publicado por el Servicio Forestal de EE. UU.), lo explican así: estas dos bandas son las que más responden al fuego, y responden en sentidos opuestos: después del incendio, el `NIR` baja y el `SWIR` sube [1, p. LA-27].

En nuestro píxel, el `SWIR` apenas ha subido. Es decir, aquí el cambio lo lleva sobre todo el `NIR`. Es normal: cuánto sube el `SWIR` depende de lo que había debajo del matorral y de cuánta ceniza y carbón han quedado.

### Tres maneras de sacar un solo número de dos bandas

**Manera 1. Tomar solo la banda `B8A` después del incendio.** En ella, la zona quemada es oscura. Pero recordemos cómo calculamos la iluminación de las laderas: la ladera vuelta hacia el Sol recibía el 121 % de la luz del terreno llano, y la del norte, el 59 %. El mismo matorral sale en `B8A` el doble de oscuro en la ladera norte que en la sur. Con una sola banda, una ladera norte oscura y una zona quemada se confunden con facilidad.

**Manera 2. Tomar la relación `B12` / `B8A`.** Ya la calculamos en tres puntos. La relación no teme a la iluminación: si las dos bandas se oscurecen el mismo número de veces, su relación no cambia. Pero la relación no tiene techo: cuando `B8A` se acerca a cero, se dispara a decenas y centenas. Comparar esos números y trazar un límite entre ellos es incómodo.

**Manera 3. La diferencia normalizada.** Eso es precisamente NBR (*Normalized Burn Ratio*, índice normalizado de quema):

```
NBR = (B8A - B12) / (B8A + B12)
```

La diferencia de las dos bandas se divide entre su suma. Key y Benson explican para qué: dividir entre la suma normaliza el brillo total del píxel y elimina el efecto del relieve dentro de una imagen y el de la distinta iluminación en imágenes distintas [1, p. LA-27].

Comprobémoslo nosotros mismos, con números. En el píxel quemado, el 3 de abril: (0,2367 − 0,1192) / (0,2367 + 0,1192) = 0,1175 / 0,3559 = 0,330. Ahora imaginemos que el mismo matorral está en una ladera norte y recibe el 59 % de la luz: las dos bandas se multiplican por 0,59. Obtenemos 0,1397 y 0,0703. NBR = (0,1397 − 0,0703) / (0,1397 + 0,0703) = 0,0694 / 0,2100 = 0,330. Lo mismo: el factor 0,59 está en el numerador y en el denominador, y se simplifica.

NBR también tiene límites: siempre está entre −1 y +1 [1, p. LA-34]. Si `B8A` es mayor que `B12`, NBR es positivo: es vegetación viva. Si es menor, negativo. Una zona quemada reciente da un NBR en torno a cero o por debajo de cero [1, p. LA-35].

### Nuestra elección

Tomamos NBR: así está escrito en el plan de la investigación [2]. Las bandas, `B8A` y `B12`. ¿Por qué `B8A` y no `B8`, si las dos son infrarrojo cercano? `B8A` ya está en la misma malla de 20 m que `B12`: no hace falta recalcular nada. Así está escrito también en el plan de la investigación: allí, la fórmula de NBR lleva `B8A` [2].

La figura 1 es todo el cálculo en un píxel quemado.

![Figura 1. Píxel quemado 688550, 4802050: el 3 de abril, B8A 0,2367 y B12 0,1192, NBR 0,33; el 10 de abril, B8A 0,0461 y B12 0,1171, NBR −0,44](../../images/ch05-05-nbr-one-pixel.svg)

*Figura 1. Un píxel quemado antes y después del incendio. Las barras rojas son el infrarrojo cercano, `B8A`; las azules, el infrarrojo de onda corta, `B12`. Antes del incendio, la roja es el doble de alta que la azul, y NBR es positivo. Después del incendio, la roja ha caído por debajo de la azul, y NBR se ha vuelto negativo. Los números son del producto del par, reflectancia de superficie de Sentinel-2 L2A.*

### Qué puede estropear el número: nubes, sombras, agua

NBR solo es honesto donde el satélite vio el propio terreno.

- Una **nube** es brillante en todas las bandas. El NBR sobre una nube es un número que no dice nada de la ladera.
- La **sombra de una nube** es oscura en todas las bandas. Sobre ella, NBR tiene ruido, y la zona quemada puede «aparecer» donde no la hay.
- El **agua** casi no refleja el infrarrojo. El NBR sobre ella es la relación entre dos números muy pequeños: con ruido, y sin nada que decir sobre la vegetación.

Por eso, antes del cálculo, esos píxeles se enmascaran. ¿Dónde los encontramos? El producto L2A ya trae un mapa de clases de píxeles: SCL (*scene classification*, clasificación de la escena). Lo hace el programa Sen2Cor, el mismo que quita de la imagen el aporte de la atmósfera. Hay doce clases, y están en los metadatos de cada producto, en el fichero `MTD_MSIL2A.xml`:

| Número | Nombre en los metadatos | Qué es |
|---|---|---|
| 0 | `SC_NODATA` | sin datos |
| 1 | `SC_SATURATED_DEFECTIVE` | píxel saturado o defectuoso |
| 2 | `SC_CAST_SHADOW` | sombra del relieve |
| 3 | `SC_CLOUD_SHADOW` | sombra de nube |
| 4 | `SC_VEGETATION` | vegetación |
| 5 | `SC_NOT_VEGETATED` | sin vegetación |
| 6 | `SC_WATER` | agua |
| 7 | `SC_UNCLASSIFIED` | no se ha podido asignar a ninguna clase |
| 8 | `SC_CLOUD_MEDIUM_PROBA` | nube, probabilidad media |
| 9 | `SC_CLOUD_HIGH_PROBA` | nube, probabilidad alta |
| 10 | `SC_THIN_CIRRUS` | cirros finos |
| 11 | `SC_SNOW_ICE` | nieve o hielo |

Podríamos enmascarar sin más todo lo que SCL ha llamado nube, sombra y agua. Pero el plan de la investigación exige otra cosa: primero cotejar SCL con las imágenes, y solo después usarlo; donde se equivoque, dibujar la máscara a mano [2]. La razón es sencilla. SCL lo hace un programa con reglas pensadas para todo el mundo. Una zona quemada es un caso raro para esas reglas: oscura, sin verde, parecida tanto a una sombra como a tierra desnuda. Si SCL ha confundido la zona quemada con sombra y nosotros enmascaramos las «sombras», enmascararemos la zona quemada, y nuestro mapa perderá lo más importante.

### Cómo comprobar la máscara con números

Con la vista miraremos dónde está cada clase. Y con números comprobaremos una idea sencilla.

La sombra del relieve depende de dónde está el Sol. El 3 y el 10 de abril, el satélite tomó la ladera a la misma hora del día; se ve en los nombres de los productos: `20260403T112109` y `20260410T112131`, es decir, a las 11:21 en tiempo universal. Y en siete días de principios de abril, la altura del Sol a mediodía cambia unos tres grados. Así que **una sombra de verdad es oscura en las dos fechas**. Un píxel que era claro el 3 de abril y se ha vuelto oscuro el 10 de abril no es una sombra. Es lo que ha pasado entre las dos fechas.

La herramienta de SNAP para esto es `Statistics`. Sabe calcular dentro de una máscara: cuántos píxeles hay en ella y cuál es la media de una banda. Las máscaras de las clases SCL ya están en nuestro producto: cuando pusimos las dos fechas en una sola malla, SNAP las pasó junto con las bandas y les añadió la fecha: `scl_cloud_shadow_pre`, `scl_cloud_shadow_post`, etcétera.

### Qué nos puede engañar

- **Bandas confundidas.** `B8` en lugar de `B8A`, y los números saldrán un poco distintos. Lo comprobamos a mano en un píxel.
- **Fechas confundidas.** `NBR_pre` calculado con las bandas `_post`. Comprobación: en el píxel quemado, `NBR_pre` es positivo y `NBR_post`, negativo.
- **Una banda virtual.** En la ventana `Band Maths` hay una casilla, `Virtual`: con ella, SNAP guarda solo la fórmula, no los números. Necesitamos los números en el disco, así que la desmarcamos.

## Cómo se hace

Cada fila de la tabla es una acción. Vamos de arriba abajo y comprobamos la columna «Qué debe salir».

### Paso 1. Abrimos el producto del par

**Para qué.** Todos los cálculos de la lección se hacen dentro de este producto.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `File` | `Open Product...` | la ventana para elegir el fichero |
| 2 | ventana para elegir | carpeta `bustantigo/work/work/` → fichero `s2_pair_20m_window.dim` → `Open` | en `Product Explorer`, un producto nuevo, `[1]` `s2_pair_20m_window` (el número entre corchetes puede ser otro) |
| 3 | `Product Explorer` | desplegar el producto → `Bands` | entre las bandas, `B8A_pre`, `B12_pre`, `B8A_post`, `B12_post`, `quality_scene_classification_pre`, `quality_scene_classification_post` |
| 4 | `Product Explorer` | desplegar `Masks` | máscaras con los nombres `scl_…_pre` y `scl_…_post`, doce por fecha |

Si el producto ya está abierto desde la vez anterior, nos saltamos este paso.

### Paso 2. Miramos el mapa de clases

**Para qué.** Primero, ver qué piensa SCL de cada fecha.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Product Explorer` → `Bands` | doble clic en `B8A_post` | la imagen del 10 de abril: la zona quemada es una gran mancha oscura |
| 2 | `Product Explorer` → `Bands` | doble clic en `quality_scene_classification_post` | la imagen de las clases del 10 de abril, en colores |
| 3 | ventana `Colour Manipulation` (suele estar abajo a la izquierda; si no está, menú `View` → `Tool Windows` → `Colour Manipulation`) | mirar la tabla de clases | cada clase con su color y su nombre, por ejemplo `VEGETATION`, `NOT_VEGETATED`, `TOPOGRAPHIC_AND_CASTED_SHADOWS` |
| 4 | pestañas de las imágenes, arriba | pasar de `B8A_post` a `quality_scene_classification_post` y al revés | en el sitio de la mancha oscura de la zona quemada no hay vegetación, sino una mezcla de «sombra», «sin vegetación» y «sin clasificar» |
| 5 | `Product Explorer` → `Bands` | doble clic en `B8A_pre` y después en `quality_scene_classification_pre` | el 3 de abril, casi toda la ventana es `VEGETATION`; no hay nubes |

En SNAP, los nombres de las clases son un poco más largos que en los metadatos: `SC_CAST_SHADOW` aquí es `TOPOGRAPHIC_AND_CASTED_SHADOWS`. Es la misma clase 2, la sombra del relieve.

### Paso 3. Contamos los píxeles de cada clase

**Para qué.** «A simple vista no hay nubes» todavía no es una respuesta. Vamos a contar.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Product Explorer` → `Bands` | un clic en `B8A_pre` | la banda, seleccionada |
| 2 | menú `Analysis` | `Statistics` | la ventana `Statistics` |
| 3 | ventana `Statistics` | marcar `Use ROI mask(s):` | debajo, la lista de máscaras del producto |
| 4 | lista de máscaras | marcar las doce máscaras `scl_…_pre` | |
| 5 | ventana `Statistics` | `Refresh View` | un bloque de resultados para cada máscara; en una máscara vacía, en lugar de números, el mensaje `The ROI-Mask '…' is empty.` |
| 6 | bloques de resultados | en cada bloque, buscar la línea `#Pixels total:` y apuntar el número en un papel | |
| 7 | `Product Explorer` → `Bands` | clic en `B8A_post` | |
| 8 | lista de máscaras | desmarcar las máscaras `_pre` y marcar las doce máscaras `scl_…_post` | |
| 9 | ventana `Statistics` | `Refresh View`; apuntar `#Pixels total:` de cada máscara | |

A nosotros nos ha salido así:

| Clase | 3 de abril | 10 de abril |
|---|---|---|
| 2: sombra del relieve | 995 | 4987 |
| 4: vegetación | 70 522 | 54 804 |
| 5: sin vegetación | 3483 | 14 267 |
| 7: sin clasificar | 0 | 942 |
| 0, 1, 3, 6, 8, 9, 10, 11: sin datos, defectuosos, sombra de nube, agua, nubes, cirros, nieve | 0 | 0 |
| total | 75 000 | 75 000 |

**Comprobación.** La suma en cada fecha es 75 000 = 250 × 300: cada píxel de la ventana ha caído exactamente en una clase.

Qué vemos. **En nuestra ventana no hay nubes, sombras de nube ni agua, ni el 3 ni el 10 de abril.** En cambio, el 10 de abril «sin vegetación» se ha multiplicado por cuatro, la «sombra del relieve», por cinco, y ha aparecido «sin clasificar». Entre las dos fechas, la ladera no ha girado, y el Sol casi no se ha movido. ¿Qué es entonces lo que se ha vuelto «sombra»?

### Paso 4. Comprobamos las «sombras» con números

**Para qué.** Saber si es una sombra de verdad. Una sombra de verdad es oscura en las dos fechas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Product Explorer` → `Bands` | clic en `B8A_pre` | |
| 2 | ventana `Statistics`, lista de máscaras | dejar marcadas solo `scl_vegetation_post`, `scl_not_vegetated_post`, `scl_topographic_and_casted_shadows_post` y `scl_unclassified_post` | |
| 3 | ventana `Statistics` | `Refresh View`; en cada bloque, apuntar la línea `Mean:` | la media de `B8A` **del 3 de abril** en los píxeles a los que SCL dio ese nombre **el 10 de abril** |
| 4 | `Product Explorer` → `Bands` | clic en `B8A_post` | |
| 5 | ventana `Statistics` | `Refresh View`; apuntar `Mean:` | la media de `B8A` **del 10 de abril** en los mismos píxeles |
| 6 | `Product Explorer` → `Bands` | clic en `B8A_pre` | |
| 7 | lista de máscaras | marcar solo `scl_vegetation_pre` y `scl_topographic_and_casted_shadows_pre` | |
| 8 | ventana `Statistics` | `Refresh View`; apuntar `Mean:` | la media de `B8A` del 3 de abril en la «sombra» y en la vegetación del 3 de abril |

A nosotros nos ha salido así (reflectancia media en `B8A`):

| Píxeles a los que SCL llamó… | 3 de abril | 10 de abril |
|---|---|---|
| vegetación el 10 de abril | 0,2637 | 0,2902 |
| sombra del relieve el 10 de abril | 0,2942 | 0,1306 |
| «sin vegetación» el 10 de abril | 0,2527 | 0,1365 |
| «sin clasificar» el 10 de abril | 0,2251 | 0,0539 |
| sombra del relieve el 3 de abril | 0,2741 | — |
| vegetación el 3 de abril | 0,2640 | — |

Analicemos la fila «sombra del 10 de abril». El 3 de abril, esos píxeles eran incluso más claros que la vegetación: 0,2942 frente a 0,2637. Siete días después, eran la mitad de claros. Una sombra no se comporta así: es oscura en las dos fechas. Son píxeles que cambiaron entre el 3 y el 10 de abril. Lo mismo pasa con «sin vegetación» y «sin clasificar». **SCL ha llamado a la zona quemada sombra, tierra desnuda y «no se sabe qué».**

Y la «sombra del 3 de abril» tampoco es de verdad: en `B8A` no es más oscura que la vegetación (0,2741 frente a 0,2640). Una sombra de verdad sería bastante más oscura.

**Decisión.** Enmascaramos solo lo que hace que NBR no tenga sentido: sin datos, píxeles defectuosos, sombras de nube, nubes, cirros, agua y nieve (clases 0, 1, 3, 6, 8, 9, 10 y 11). En nuestra ventana no hay píxeles así en ninguna de las dos fechas: la máscara está vacía, y calculamos NBR en los 75 000 píxeles. Las clases 2, 5 y 7 no las enmascaramos: en nuestro par cubren la zona quemada, no sombras.

### Paso 5. NBR en un píxel, a mano

**Para qué.** Antes de confiarle la fórmula al programa, la calculamos nosotros. Después comparamos.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | pestañas de las imágenes | abrir la imagen `B8A_post` | |
| 2 | a la izquierda, pestaña `Pixel Info` | abrirla | |
| 3 | imagen | llevar el ratón hacia un píxel quemado hasta que `Pixel Info` muestre `Map-X` cerca de `688550` y `Map-Y` cerca de `4802050` | |
| 4 | `Pixel Info`, apartado `Bands` | apuntar `B8A_pre`, `B12_pre`, `B8A_post` y `B12_post` (si falta alguna banda, abrirla con doble clic: `Pixel Info` muestra solo las bandas abiertas) | `0.23670`, `0.11920`, `0.04610`, `0.11710` |
| 5 | calculadora | (0,2367 − 0,1192) / (0,2367 + 0,1192) | 0,1175 / 0,3559 = 0,3301 |
| 6 | calculadora | (0,0461 − 0,1171) / (0,0461 + 0,1171) | −0,0710 / 0,1632 = −0,4350 |
| 7 | imagen | llevar el ratón a un píxel no quemado: `Map-X` cerca de `687410`, `Map-Y` cerca de `4802490`; apuntar las mismas cuatro bandas | `0.22270`, `0.09790`, `0.24120`, `0.09720` |
| 8 | calculadora | (0,2227 − 0,0979) / (0,2227 + 0,0979) y (0,2412 − 0,0972) / (0,2412 + 0,0972) | 0,3893 y 0,4255 |

Qué vemos. En la zona quemada, NBR ha caído de +0,33 a −0,44. En la ladera no quemada casi no ha cambiado, e incluso ha subido un poco: +0,39 → +0,43.

### Paso 6. NBR antes del incendio, en toda la ventana

**Para qué.** Calcular la fórmula en cada uno de los 75 000 píxeles.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Product Explorer` | clic en el nombre del producto, `s2_pair_20m_window` | el producto, seleccionado |
| 2 | menú `Raster` | `Band Maths...` | la ventana `Band Maths` |
| 3 | `Target product` | nuestro producto, `s2_pair_20m_window` | |
| 4 | `Name` | borrar lo que pone y escribir `NBR_pre` | |
| 5 | `Description` | `NBR, 3 April 2026` | |
| 6 | `Unit` y `Spectral wavelength` | no tocar | |
| 7 | casilla `Virtual (save expression only, don't store data)` | **desmarcar** | |
| 8 | casilla `Replace NaN and infinity results by` | no tocar: está marcada sola y en gris, es decir, no se puede cambiar | la casilla, en gris |
| 9 | casilla `Generate associated uncertainty band` | no tocar: está en gris y vacía | la casilla, en gris y vacía |
| 10 | campo `Band maths expression:` | borrarlo todo y escribir `(B8A_pre - B12_pre) / (B8A_pre + B12_pre)` | |
| 11 | ventana | `OK` | en `Bands`, una banda nueva, `NBR_pre`; SNAP abre enseguida su imagen |

### Paso 7. NBR después del incendio

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Product Explorer` | clic en el nombre del producto | |
| 2 | menú `Raster` | `Band Maths...` | la ventana `Band Maths` |
| 3 | `Target product` | `s2_pair_20m_window` | |
| 4 | `Name` | `NBR_post` | |
| 5 | `Description` | `NBR, 10 April 2026` | |
| 6 | casilla `Virtual (save expression only, don't store data)` | **desmarcar** | |
| 7 | casillas `Replace NaN and infinity results by` y `Generate associated uncertainty band` | no tocar: las dos están en gris; la primera, marcada sola, y la segunda, vacía | |
| 8 | campo `Band maths expression:` | `(B8A_post - B12_post) / (B8A_post + B12_post)` | |
| 9 | ventana | `OK` | la banda `NBR_post` y su imagen |

### Paso 8. Cotejamos el programa con la calculadora

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | imagen `NBR_post` | el ratón sobre el píxel quemado: `Map-X` cerca de `688550`, `Map-Y` cerca de `4802050` | |
| 2 | `Pixel Info` | leer `NBR_pre` y `NBR_post` (las dos imágenes abiertas) | cerca de `0.3301` y `-0.4350`, como en la calculadora |
| 3 | imagen | el ratón sobre el píxel no quemado: cerca de `687410`, `4802490` | `NBR_pre` cerca de `0.3893`, `NBR_post` cerca de `0.4255` |
| 4 | pestañas de las imágenes | pasar de `NBR_pre` a `NBR_post` y al revés | el 3 de abril, la ladera es uniforme; el 10 de abril, en el sitio de la zona quemada hay una mancha oscura |

### Paso 9. NBR en toda la ventana, con números

**Para qué.** Ver qué valores de NBR hay en nuestra ventana.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Product Explorer` → `Bands` | clic en `NBR_pre` | |
| 2 | ventana `Statistics` | desmarcar `Use ROI mask(s):`; `Refresh View` | una sola tabla para toda la ventana |
| 3 | tabla | apuntar `#Pixels total:`, `Minimum:`, `Maximum:` y `Median:` | `75000`; mínimo cerca de `-0.34`, máximo cerca de `0.80`, mediana cerca de `0.34` |
| 4 | `Product Explorer` → `Bands` | clic en `NBR_post`; `Refresh View` | mínimo cerca de `-0.51`, máximo cerca de `0.75`, mediana cerca de `0.34` |

Qué vemos. La mediana es la misma en las dos fechas, en torno a 0,34: la mayor parte de la ventana es ladera no quemada, y para ella no ha cambiado nada. En cambio, el mínimo del 10 de abril ha bajado más, hasta −0,51: es la zona quemada. Los valores de los extremos son los píxeles más quemados y los más vivos.

SNAP calcula la `Median` de la ventana `Statistics` a partir del histograma, así que la tercera cifra decimal puede variar un poco. `Minimum` y `Maximum` son exactos.

### Paso 10. Guardamos

**Para qué.** Las bandas nuevas, `NBR_pre` y `NBR_post`, de momento solo existen en la memoria de SNAP. Guardamos el mismo producto del par con el que hemos trabajado toda la lección, en el mismo fichero: `bustantigo/work/work/s2_pair_20m_window.dim`. No creamos un fichero nuevo.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Product Explorer` | clic en la línea de más arriba del producto: `[1] s2_pair_20m_window` (el número entre corchetes puede ser otro), no en una banda ni en una máscara | la línea del producto, seleccionada |
| 2 | menú `File` | `Save Product` | SNAP escribe el producto en el mismo fichero, `s2_pair_20m_window.dim`, y en la carpeta `s2_pair_20m_window.data` que está a su lado. Si aun así SNAP abre la ventana para elegir el fichero o pregunta si sustituirlo, elegir la misma carpeta, `bustantigo/work/work/`, el mismo nombre, `s2_pair_20m_window`, y aceptar la sustitución |
| 3 | Finder (en Windows, el Explorador de archivos; en Linux, el gestor de archivos) | carpeta `bustantigo/work/work/s2_pair_20m_window.data/` | dentro, los ficheros `NBR_pre.img`, `NBR_pre.hdr`, `NBR_post.img` y `NBR_post.hdr` |

Si los ficheros no están, es que al crear la banda estaba marcada la casilla `Virtual`. Clic derecho en la banda → `Convert Band`, y otra vez `Save Product`.

### Paso 11. Lo apuntamos en el diario

Abrimos `bustantigo/log.txt` y añadimos al final, con la fecha:

```
## Burn index NBR — <date>
- scene classification (SCL) checked against the images, window 250 x 300 pixels: no clouds, cloud shadows, water or snow on 3 or 10 April 2026
- SCL classes 2 (shadow), 5 (not vegetated), 7 (unclassified) on 10 April cover pixels that were bright on 3 April: the burn, not shadows; not masked
- mask: classes 0, 1, 3, 6, 8, 9, 10, 11 (empty on both dates); NBR computed in all 75000 pixels
- NBR = (B8A - B12) / (B8A + B12); bands NBR_pre, NBR_post in work/work/s2_pair_20m_window.dim
- check, burn pixel 688550, 4802050: NBR_pre 0.3301, NBR_post -0.4350 (calculator = SNAP)
```

## Qué ha salido y qué significa

Cada uno de los 75 000 píxeles de la ventana tiene ya dos números: el NBR antes del incendio y después. En la zona quemada, NBR ha caído de +0,33 a −0,44; en la ladera no quemada casi no ha cambiado.

La máscara la hemos comprobado, no nos hemos fiado de ella. En nuestra ventana no hay nubes, ni sus sombras, ni agua en ninguna de las dos fechas, así que no hay nada que enmascarar. Y lo más importante: hemos visto que el mapa de clases SCL, en nuestro par, llama a la zona quemada sombra y tierra desnuda. Si por costumbre hubiéramos enmascarado las «sombras», habríamos enmascarado parte de la zona quemada, y después nos extrañaría que el mapa de la zona quemada saliera más pequeño que la zona quemada real.

Qué significa esto para la investigación. NBR es la base de los dos mapas que vamos a comprobar: la diferencia de NBR antes y después (dNBR) y su variante relativa (RBR). El principio «la zona quemada es una caída de NBR entre dos fechas» se usará después para el calendario del fuego con imágenes Landsat.

Límites. NBR es un solo número sacado de dos bandas. Distingue lo vivo de lo quemado, pero no sabe por qué ha caído NBR: el fuego, una tala o un arado dan una caída parecida. Distinguir un incendio de otros cambios lo permiten las fechas, la forma de la mancha y nuestras etiquetas.

## Tres preguntas

1. ¿Para qué se divide la diferencia de las bandas entre su suma? ¿No basta con la diferencia?

   :::{dropdown} Respuesta
   La diferencia depende de la iluminación. En una ladera norte, las dos bandas son más oscuras, y la diferencia es menor, aunque el matorral sea el mismo. Al dividir entre la suma, el factor común de la iluminación se simplifica: lo comprobamos con números, 0,330 y 0,330.
   :::

2. SCL, el 10 de abril, llamó a parte de la zona quemada «sombra del relieve». ¿Cómo supimos que no es sombra?

   :::{dropdown} Respuesta
   Una sombra de verdad es oscura en las dos fechas, porque en una semana el Sol casi no se ha movido. Y esos píxeles, el 3 de abril, eran más claros que la vegetación (0,2942), y solo el 10 de abril se volvieron oscuros (0,1306). Cambió lo que hay en el terreno, no la iluminación.
   :::

3. ¿Por qué no enmascaramos las clases 2, 5 y 7?

   :::{dropdown} Respuesta
   En nuestro par cubren la propia zona quemada. Si las enmascaráramos, perderíamos justo lo que buscamos.
   :::

## Por qué podemos fiarnos

- **La fórmula sale del plan de la investigación y del método de Key y Benson** [1, 2]; las bandas son `B8A` y `B12`, en una misma malla de 20 m.
- **Comprobado con la calculadora:** en dos píxeles, SNAP ha dado los mismos números que nosotros a mano.
- **La normalización, comprobada con números:** el factor de iluminación 0,59 no ha cambiado NBR.
- **La máscara, comprobada de dos maneras:** contando los píxeles por clases (la suma es 75 000 en cada fecha) y con la reflectancia media antes y después.
- **Qué no se ha comprobado.** Si en nuestra ventana hay sombras de verdad que SCL no ha visto. Lo dirá el ruido de la diferencia de NBR en el terreno no quemado, que mediremos cuando calculemos dNBR.

## Dato curioso

NBR se inventó para las imágenes Landsat, y en el método de Key y Benson está escrito con los números de las bandas de Landsat: (R4 − R7) / (R4 + R7); la banda 4 es el infrarrojo cercano, y la 7, el de onda corta [1, p. LA-27]. En Sentinel-2, esas mismas zonas del espectro se llaman `B8A` y `B12`. Por eso el mismo principio sirve para los dos satélites: lo comprobamos con Sentinel-2 en 2026 y después lo pasaremos a Landsat para los años anteriores. Otra costumbre de ese método: NBR se multiplica a menudo por 1000, y entonces no va de −1 a +1, sino de −1000 a +1000 [1, p. LA-34]. Si en un artículo aparece NBR = −435, es nuestro píxel quemado del 10 de abril, −0,435.

## Trucos de programador

- **`Statistics` con máscaras** calcula de una vez en muchas máscaras: un solo botón, `Refresh View`, y cada máscara tiene su número de píxeles y su media.
- **La media dentro de la máscara es una comprobación rápida de una clase.** No hace falta mirar cada píxel: si la «sombra» no es, de media, más oscura que la vegetación, no es una sombra.
- **`Virtual` en `Band Maths`** va bien para probar: la fórmula se calcula sobre la marcha y no ocupa espacio. Para un resultado que se va a seguir usando, desmarcamos la casilla.

## Términos nuevos

| Término | Qué es |
|---|---|
| NBR (Normalized Burn Ratio) | índice normalizado de quema: (`NIR` − `SWIR`) / (`NIR` + `SWIR`); de −1 a +1; la vegetación viva da valores positivos, y una zona quemada reciente, en torno a cero o por debajo |
| diferencia normalizada (normalized difference) | la diferencia de dos bandas dividida entre su suma; el factor común de la iluminación se simplifica |
| SCL (scene classification) | el mapa de clases de píxeles del producto L2A: nube, sombra, vegetación, agua y otras; doce clases |
| máscara (mask) | los píxeles que se quitan del cálculo porque su número no dice nada del terreno |
| `Band Maths` | la ventana de SNAP en la que una banda nueva se calcula con una fórmula a partir de otras bandas |

## Errores posibles

- **En `Band Maths` sale el error «expression not valid».** Hay una errata en el nombre de una banda. Los nombres, exactamente como en `Product Explorer`: `B8A_pre`, no `B8a_pre`; el signo menos es un guion normal.
- **`NBR_pre` es negativo en el píxel quemado.** En la fórmula pone `_post` en lugar de `_pre`. Borren la banda (clic derecho → `Delete`) y créenla de nuevo.
- **En `Pixel Info` no aparece `NBR_pre`.** La imagen de la banda no está abierta. Doble clic en la banda.
- **En la carpeta `.data` no está `NBR_pre.img`.** Al crear la banda estaba marcada la casilla `Virtual`. Clic derecho en la banda → `Convert Band`, y después `File` → `Save Product`.
- **Junto al producto ha aparecido un segundo producto con un nombre ajeno** (por ejemplo, `aspect_class_2m_window.tiff.dim`). Es que, al guardar, SNAP abrió la ventana para elegir el fichero con otro nombre, y el producto del par se escribió otra vez con ese nombre. Nuestro producto es `s2_pair_20m_window.dim`: comprueben que en su carpeta `.data` están `NBR_pre.img` y `NBR_post.img`. La copia sobrante no la borren: muévanla a la carpeta `archive/`, para que en el proyecto no haya un fichero cuyo nombre diga algo distinto de lo que contiene.
- **En `Statistics`, la lista de máscaras está vacía.** Está seleccionado el producto o una carpeta, no una banda. Hagan clic en una banda de `Bands`.

## Ejercicio

Con el par de imágenes de su incendio, comprueben el mapa de clases SCL: cuántos píxeles de cada clase hay en cada fecha y cuál es la reflectancia media en el infrarrojo cercano, antes y después, en los píxeles a los que SCL ha llamado sombra. Decidan qué enmascarar y calculen NBR antes y después.

:::{dropdown} Respuesta
La señal de que ha salido bien es que la suma de píxeles por clases es igual al número de píxeles de la ventana en cada fecha; que la decisión sobre la máscara está apuntada con su razón; que en el píxel quemado NBR es bastante más bajo después del incendio que antes, y en el no quemado casi no ha cambiado, y que SNAP da lo mismo que la calculadora.
:::

## Lo que ya sabemos hacer

- Construir un índice a partir de dos bandas en SNAP con la ventana `Band Maths`.
- Explicar por qué la diferencia normalizada no teme a la iluminación de la ladera.
- Contar los píxeles y calcular la media de una banda dentro de máscaras con la ventana `Statistics`.
- Comprobar con números el mapa de clases SCL: una sombra de verdad es oscura en las dos fechas.
- Decidir qué enmascarar y apuntar la decisión con su razón.

## Qué hemos guardado

- `bustantigo/work/work/s2_pair_20m_window.dim` y `.data`: el producto del par con las bandas nuevas `NBR_pre` y `NBR_post`;
- `bustantigo/log.txt`: la anotación sobre la comprobación de la máscara y el cálculo de NBR.

## Fuentes

Lectura de apoyo: ESA. SNAP Help: Band Maths, Statistics, Mask Manager (ayuda integrada de SNAP 14, menú `Help`).

1. Key C.H., Benson N.C. 2006. Landscape Assessment (LA). In: Lutes D.C. et al. FIREMON: Fire Effects Monitoring and Inventory System. Gen. Tech. Rep. RMRS-GTR-164-CD. Fort Collins, CO: USDA Forest Service, Rocky Mountain Research Station. LA 1–55. <https://research.fs.usda.gov/treesearch/24066> — consultado el 22 de diciembre de 2026.
2. Repositorio del proyecto: plan de la investigación, `research/analysis-plan.md`, apartado 8.1.
3. ESA. Sentinel-2 L2A, metadatos del producto, `MTD_MSIL2A.xml`, apartado de las clases SCL (Scene_Classification_List), productos del 3 de abril de 2026 y del 10 de abril de 2026, tesela T29TPJ. Contains modified Copernicus Sentinel data (2026).
