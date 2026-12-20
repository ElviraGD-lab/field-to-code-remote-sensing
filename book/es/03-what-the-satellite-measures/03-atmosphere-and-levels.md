---
title: "3.3 La atmósfera y los niveles de procesamiento"
---

> **Ruta de la investigación.** Etapa 3 de 8: qué mide el satélite. Los sensores están elegidos. Hoy vemos qué hay entre el píxel y la superficie: la atmósfera y los niveles de procesado. Sin esto no se pueden comparar dos imágenes, y toda la investigación es una comparación.

## Dónde estamos

Sabemos que la hoja, la hierba, el suelo y la zona quemada reflejan la luz de forma distinta. Sabemos que un píxel de Sentinel-2 es un cuadrado de 10 o 20 m y que el satélite toma imagen de la ladera cada pocos días. Pero entre la ladera y el satélite hay casi 800 km de camino, y una parte de ese camino es aire. La luz lo atraviesa dos veces: del Sol a la ladera y de la ladera al satélite. La pregunta de hoy: ¿qué hay entre el píxel y la superficie, y cómo obtenemos la reflectancia de la propia ladera, y no la de la ladera junto con el aire?

## Qué tendremos al final

- Una cuenta en Copernicus Data Space y la primera imagen en Copernicus Browser: la zona quemada de Bustantigo el 10 de abril de 2026, cuatro días después del incendio.
- La misma imagen en dos niveles de procesamiento, L1C y L2A, una junto a otra en la misma pantalla.
- La reflectancia de un trozo de la zona quemada en los dos niveles, en todas las bandas de Sentinel-2.
- La condición de comparabilidad de las imágenes: la regla con la que, de aquí en adelante, elegiremos las imágenes para el mapa de la zona quemada y para la historia de la ladera. La apuntamos en `log.txt`.

## Preparación

- Un navegador (Chrome, Firefox, Safari o Edge) e internet.
- Una dirección de correo electrónico para la cuenta gratuita.
- Una calculadora.

## Investigación

**Para qué lo necesita el proyecto.** Para saber si ha vuelto el matorral, compararemos la ladera en imágenes de distintos años. La diferencia entre dos imágenes tiene que hablar de la ladera, no del tiempo que hacía encima. Si un día el aire estaba limpio y otro había bruma, los números cambiarán aunque en la ladera no haya cambiado nada. Así que, antes de comparar, hay que quitar el aire.

**Qué se sabe: qué hace el aire.**

- El vapor de agua, el oxígeno, el dióxido de carbono y el ozono **absorben** la luz en sus propias longitudes de onda [CC]. Donde la absorción es fuerte, la luz casi no llega al suelo. Son los huecos más anchos de las curvas del USGS, hacia 1,4 y 1,9 µm, y ahí está también la banda B10 de Sentinel-2.
- Las moléculas del aire y las partículas que lleva —polvo, humo, sal, gotitas— **dispersan** una parte de la luz solar: la hoja o el suelo reflejan la luz, mientras que el aire la dispersa en todas direcciones, también hacia el satélite, antes incluso de que llegue al suelo. Esto les pasa sobre todo a las ondas cortas: por eso el cielo es azul y, en la montaña, lo lejano se ve envuelto en una bruma azulada [CC]. Es decir, en el `blue` al satélite le llega la luz de la ladera y también la luz del propio aire.
- Una ladera de espaldas al Sol recibe menos luz que el terreno llano. Esto no es cosa del aire, pero también cambia el número del píxel: una misma superficie dará menos en una ladera norte que en una sur.

**Qué se sabe: los dos niveles de procesamiento de Sentinel-2** [S2].

| Nivel | Qué hay en el píxel | Qué se ha hecho |
|---|---|---|
| L1C | reflectancia en el techo de la atmósfera (top of atmosphere, TOA): toda la luz que ha llegado al satélite —de la ladera y del aire— dividida entre la luz del Sol por encima de la atmósfera | la imagen está llevada a la geometría del mapa (UTM, teselas de 110 × 110 km) |
| L2A | reflectancia de superficie (surface reflectance) | a la L1C se le han quitado la bruma (las partículas del aire), el vapor de agua y los cirros; se ha corregido la iluminación de la ladera con el modelo del relieve Copernicus DEM de 30 m; se ha añadido el mapa de clases de píxeles SCL (nube, sombra, vegetación, agua…) |

El paso de L1C a L2A lo hace el programa Sen2Cor de la ESA [S2, 1]. El espesor de la bruma lo estima a partir de la propia imagen —con las zonas oscuras, la vegetación densa y el agua—; si no las hay, toma la previsión atmosférica CAMS [S2]. El vapor de agua lo estima con las bandas B8A y B9 [S2].

**Qué opciones hay.**

1. **Comparar imágenes L1C.** Es sencillo y rápido, pero la diferencia entre fechas mezclará la ladera con el tiempo atmosférico.
2. **Quitar el aire nosotros mismos**, con nuestro propio programa de corrección atmosférica. Es una ciencia aparte: hacen falta modelos del aire y del relieve y datos sobre la bruma. Para nuestra pregunta, un riesgo de error innecesario.
3. **Usar la L2A ya hecha**, que la ESA publica para cada imagen con ese mismo programa, Sen2Cor.

**Nuestra elección y por qué.** La tercera. El mismo método de corrección para todas las fechas, abierto y documentado [S2, 1]. Así figura en el plan de investigación: Sentinel-2 L2A. Pero la L2A es un cálculo con un modelo, no una medida directa del suelo. Por eso hoy veremos nosotros mismos cuánto cambia Sen2Cor en nuestra ladera y dónde.

**Dónde miramos.** La misma ventana de 300 × 300 m dentro de la zona quemada que la vez anterior: X 688 600–688 900, Y 4 801 800–4 802 100 (EPSG:32629). En grados, de 43,3453 a 43,3481 de latitud norte y de −6,6731 a −6,6693 de longitud. La imagen: Sentinel-2A, 10 de abril de 2026, 11:29 UTC, tesela T29TPJ.

**Qué nos puede engañar (y cómo nos daremos cuenta).**

- **La nubosidad de la escena no es la nubosidad de la ladera.** Para la imagen del 10 de abril, el producto L1C indica un 65,7 % de nubes, y el producto L2A, un 43,2 % [2]. Es la fracción de nubes en toda la tesela de 110 × 110 km. Comprobación: miramos la propia ladera.
- **El filtro de nubosidad esconde imágenes.** Copernicus Browser solo muestra por defecto las imágenes con una nubosidad de hasta el 30 % [3]. Nuestra imagen no aparecerá. Comprobación: ponemos el límite en el 100 % y miramos a ojo.
- **La L2A no corrige solo el aire.** También corrige la iluminación de la ladera. La diferencia L1C − L2A es la suma de dos correcciones. Comprobación: miramos en qué bandas es mayor la diferencia y lo comparamos con lo que se sabe del aire.
- **El trozo de zona quemada lo rodeamos a ojo en pantalla.** Las medias de Copernicus Browser serán algo distintas de nuestros números para la ventana exacta. Comprobación: comparamos la forma y el signo de la diferencia, no la tercera cifra decimal.

## Cómo se hace

### Paso 1. La cuenta de Copernicus Data Space

**Para qué.** Copernicus Browser solo funciona con una cuenta gratuita [3]. Esa misma cuenta nos hará falta cuando descarguemos imágenes.

1. Abrimos <https://browser.dataspace.copernicus.eu>.
2. Arriba en el panel izquierdo pulsamos `Login`. En la página de acceso elegimos `Register` y rellenamos el formulario: nombre, correo, contraseña, país y sector de actividad. Confirmamos la dirección con el correo que nos llega.
3. Volvemos a <https://browser.dataspace.copernicus.eu> y entramos: `Login`, correo y contraseña.

**Comprobación.** Arriba en el panel izquierdo, junto al selector de idioma `EN`, en lugar de `Login` aparece nuestro nombre. Debajo están las pestañas `VISUALISE` y `SEARCH`.

### Paso 2. Buscamos la ladera y la fecha

**Para qué.** Abrir la imagen de cuatro días después del incendio: el 10 de abril de 2026.

**Data**

- Copernicus Sentinel-2A, 10 de abril de 2026, 11:29 UTC, tesela T29TPJ. Copernicus Sentinel data: uso libre con la atribución «Contains modified Copernicus Sentinel data (2026)» [4].

1. En el campo de búsqueda de lugares, arriba a la derecha, escribimos `Bustantigo` y elegimos en la lista Bustantigo, en Allande. La zona quemada es la gran mancha oscura justo al este del pueblo.
2. Acercamos el mapa con la rueda del ratón hasta que la zona quemada ocupe casi toda la pantalla.
3. A la izquierda, en la pestaña `VISUALISE`, junto a la fecha hay un icono de nube con un porcentaje: es el límite de nubosidad. Lo ponemos en `100%`.
4. En el calendario elegimos `2026-04-10`.

![Copernicus Browser: la zona quemada de Bustantigo, 10 de abril de 2026, límite de nubosidad del 100 %, capa Sentinel-2 L1C, True color. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch03-03-browser-date.jpg)

**Comprobación.** En el mapa aparece la imagen del 10 de abril. La zona quemada es una mancha oscura; sobre una parte de la tesela hay nubes, pero sobre la zona quemada no.

### Paso 3. El nivel L1C: reflectancia en el techo de la atmósfera

**Para qué.** Ver lo que ve el satélite antes de quitar el aire.

1. En la sección `DATA COLLECTIONS` elegimos `Sentinel-2` y, debajo, `Sentinel-2 L1C`.
2. En la sección `LAYERS` elegimos `True color`: `red`, `green` y `blue` como los tres colores de la pantalla (bajo el nombre pone `Based on bands B4, B3, B2`).
3. En la capa `True color` pulsamos `Add to` → `Add to Compare`. En el icono de comparación de la fila `DATA COLLECTIONS` aparece un 1.

![Capa Sentinel-2 L1C, True color: el botón Add to ha abierto Add to Compare, Add to Pins y Add to Timelapse. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch03-03-add-to-compare.jpg)

**Comprobación.** La imagen sale en color natural, pero gris y apagada, con un velo azulado: a la luz de la ladera se le ha sumado la luz del aire.

### Paso 4. El nivel L2A: reflectancia de superficie, al lado

**Para qué.** Poner la misma imagen después de Sen2Cor junto a la L1C.

1. En `DATA COLLECTIONS` elegimos `Sentinel-2 L2A`; la fecha es la misma, `2026-04-10`.
2. La capa, `True color`; `Add to` → `Add to Compare`. Ahora el icono de comparación marca 2.

   ![La misma imagen en el nivel L2A, True color: colores más cálidos, la zona quemada marrón, el prado verde. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch03-03-l2a.jpg)

3. Pulsamos el icono de comparación (dos flechas con un 2) en la fila `DATA COLLECTIONS`. Se abre el panel `COMPARE` con dos capas: `Sentinel-2 L2A: True color` y `Sentinel-2 L1C: True color`.
4. En el campo `Effect` está `Split`. Cada capa tiene un deslizador `Split position` con dos tiradores, que marcan la franja del mapa que ocupa la capa. En `Sentinel-2 L2A` llevamos el tirador izquierdo hasta el centro: a la izquierda del mapa queda la L1C, y a la derecha, la L2A. Movemos el tirador adelante y atrás y miramos cómo pasa el límite por la zona quemada.
5. En el campo `Effect` elegimos `Opacity` y movemos el deslizador: una imagen se transparenta a través de la otra.

![Comparación de L1C y L2A en modo Split: a la izquierda, la L1C, gris y con un velo azulado; a la derecha, la L2A, con la zona quemada marrón y el prado verde. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch03-03-compare-split.jpg)

**Comprobación.** En el lado L2A los colores son más cálidos y contrastados: la zona quemada es marrón, el verde del prado es más intenso y no hay velo azul. Eso es lo que ha quitado Sen2Cor.

### Paso 5. El espectro de un trozo de zona quemada en los dos niveles

**Para qué.** Pasar de la imagen a los números: cuánto cambia el aire en cada banda.

1. En el panel derecho pulsamos el icono de área, un pentágono. Al lado aparece una barra de herramientas; en ella elegimos el cuadrado, un área rectangular.
2. Dibujamos un rectángulo sobre un trozo del centro de la zona quemada, oscuro, sin manchas verdes ni caminos. La superficie del área se ve en esa misma barra: nuestra ventana de 300 × 300 m son 0,09 km². Puede ser mayor si todo el trozo es oscuro; a nosotros nos ha salido 0,58 km².
3. En la barra de herramientas pulsamos el icono `Spectral Explorer` (el nombre aparece al pasar el ratón por encima). Se abre la ventana `Spectral explorer` con un gráfico: la reflectancia media del área en las bandas de Sentinel-2 [3]. Aquí las longitudes de onda van en nanómetros: 1600 nm = 1,6 µm. En la pestaña `Values` están los mismos valores en números.
4. Miramos el espectro primero para `Sentinel-2 L2A` y luego para `Sentinel-2 L1C` (el conjunto de datos se elige a la izquierda; el área se queda en el mapa). Apuntamos tres números de cada nivel: la reflectancia en B02 (`blue`), B08 (`NIR`) y B12 (`SWIR`). A ojo miramos también B01 y B09.

![Spectral Explorer: espectro medio del trozo de zona quemada en el nivel L2A; longitudes de onda en nanómetros. Contains modified Copernicus Sentinel data (2026)](../../images/ch03-03-spectral-l2a.jpg)

![Spectral Explorer: el mismo trozo en el nivel L1C; el hundimiento hacia 1375 nm es la banda B10. Contains modified Copernicus Sentinel data (2026)](../../images/ch03-03-spectral-l1c.jpg)

**Comprobación.** En B01 y B02, la reflectancia de la L1C es mayor que la de la L2A: el doble o más. En B09 y B12 es al revés: la L1C da menos. A nosotros, a ojo sobre los gráficos, nos sale para L1C y L2A: B02, 0,09 y 0,04; B08, 0,09 y 0,10; B12, 0,12 y 0,17.

### Paso 6. Calculamos lo que ha quitado Sen2Cor

**Para qué.** Comparar nuestros números con el cálculo exacto para la ventana y entender de dónde sale la diferencia.

Para comparar, estas son las medias de todos los píxeles de la misma ventana: 900 píxeles de 10 m, 225 de 20 m y 25 de 60 m. Son números ya hechos, para explicar; a leer los archivos de los productos píxel a píxel aprenderemos nosotros mismos cuando abramos las imágenes descargadas. Las medias:

| Banda | Dónde | L1C | L2A | L1C − L2A |
|---|---|---|---|---|
| B01 | `visible`, 0,443 µm | 0,118 | 0,038 | +0,080 |
| B02 | `blue`, 0,493 µm | 0,090 | 0,039 | +0,051 |
| B04 | `red`, 0,665 µm | 0,062 | 0,054 | +0,008 |
| B08 | `NIR`, 0,833 µm | 0,080 | 0,091 | −0,011 |
| B09 | `NIR`, 0,945 µm | 0,039 | 0,104 | −0,065 |
| B10 | `SWIR`, 1,374 µm | 0,004 | — | — |
| B12 | `SWIR`, 2,202 µm | 0,125 | 0,168 | −0,043 |

![Espectro de la ventana dentro de la zona quemada, 10 de abril de 2026: en el techo de la atmósfera (L1C, rojo) y en la superficie (L2A, azul). Datos: Copernicus Sentinel-2 (2026), medias de los píxeles de la ventana](../../images/ch03-03-toa-surface.svg)

1. Dividimos con la calculadora: B02 L1C / L2A = 0,090 / 0,039 ≈ 2,3. En el `blue`, el aire ha aportado más luz que la propia ladera.
2. Dividimos igual nuestros números de Spectral Explorer. La relación debe ser del mismo orden: en torno a 2.
3. Miramos B09 (0,945 µm): la L1C da 0,039, y la L2A, 0,104. Aquí absorbe el vapor de agua, y al satélite le llega menos de la mitad.
4. Miramos B10 (1,374 µm): 0,004, casi cero. La luz de la ladera no llega hasta aquí, y sobre la zona quemada no hay cirros.
5. El 10 de abril el Sol estaba a 52° de altura (38° desde la vertical) y venía del sur-sureste (acimut de 155°). Nuestra ladera mira al oeste (explicación, calculada con el modelo del relieve de 2 m: orientación media de la ventana, 262°; pendiente, 23°). Sobre el terreno llano cae la fracción cos 38° = 0,788 de la luz del Sol; sobre nuestra ladera, de media, 0,653 (también explicación, calculada con el modelo del relieve de 2 m). 0,653 / 0,788 = 0,83: la ladera ha recibido un 17 % menos de luz. Sen2Cor también lo ha corregido, y de ahí sale parte del aumento en B08 y B12.

**Comprobación.** En la L2A, la reflectancia en el `SWIR`, 2,202 µm (0,168), es mayor que en el `NIR`, 0,833 µm (0,091): casi el doble. Así se comporta la zona quemada en la curva del USGS. En la L1C la diferencia es menor (0,125 y 0,080): el aire desdibuja la huella del fuego.

### Paso 7. Apuntamos la condición de comparabilidad

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Atmosphere and processing levels — <today's date>
- Copernicus Data Space account; Copernicus Browser
- Sentinel-2A, 2026-04-10 11:29 UTC, tile T29TPJ; scene clouds L1C 65.7 %, L2A 43.2 %; over the burn: none
- window mean, L1C / L2A: B01 0.118/0.038, B02 0.090/0.039, B04 0.062/0.054, B08 0.080/0.091,
  B09 0.039/0.104, B10 0.004/-, B12 0.125/0.168
- my Spectral Explorer, L1C / L2A: B02 ... / ..., B08 ... / ..., B12 ... / ...
- comparability rule: compare dates only in L2A (surface reflectance), same processing (Sen2Cor),
  same season and similar sun; clouds judged over the slope, not over the scene
```

En lugar de `...` escribimos nuestros números de Spectral Explorer. Guardamos `log.txt`.

## Qué ha salido y qué significa

El aire cambia los números en todas las bandas, y no siempre igual.

- **En las ondas cortas, el aire añade luz.** En el `blue`, el techo de la atmósfera da 0,090 y la superficie, 0,039: más de la mitad de la luz que ha llegado al satélite la ha dispersado el propio aire. Por eso la L1C se ve gris azulada.
- **Donde absorbe el vapor de agua, el aire quita luz.** En B09 al satélite le ha llegado 0,039 en lugar de 0,104.
- **En el `NIR` y el `SWIR`, la L1C es más oscura que la L2A.** Una parte de la luz la absorbe el aire, y otra no le ha llegado a la ladera, que está de espaldas al Sol; Sen2Cor ha corregido las dos cosas.
- **En la L2A, la huella del fuego es más nítida.** La relación `SWIR` / `NIR` es de 0,168 / 0,091 ≈ 1,9 en la L2A y de 0,125 / 0,080 ≈ 1,6 en la L1C. El mapa de la zona quemada lo construiremos precisamente sobre esta diferencia.

**La condición de comparabilidad de las imágenes** es el resultado de hoy para el proyecto:

1. Comparamos fechas solo en el nivel L2A, reflectancia de superficie.
2. Todas las imágenes están procesadas con el mismo programa, Sen2Cor.
3. La misma estación y un sol parecido: abril con abril. Sen2Cor corrige la iluminación de la ladera con el modelo del relieve, pero la corrección no es perfecta.
4. Las nubes las valoramos sobre la ladera, no por el porcentaje de la escena.

**Límites del resultado.** Una sola imagen y una sola ventana. No hemos comprobado cuánto se equivoca Sen2Cor en nuestras laderas empinadas: para eso hacen falta medidas en el terreno el mismo día de la toma. El modelo del relieve de Sen2Cor es de 30 m y el nuestro, de 2 m, así que en los pliegues pequeños de la ladera la corrección de la iluminación será más burda.

## Tres preguntas

1. ¿Por qué no se puede usar la L1C para comparar dos fechas, aunque sobre la ladera no haya nubes?

   :::{dropdown} Respuesta
   En la L1C cada píxel contiene la ladera y también el aire. Y el aire cambia de un día a otro: bruma, vapor de agua. La diferencia entre dos L1C mezclará el cambio en la ladera con el cambio del tiempo atmosférico.
   :::

2. ¿Por qué la diferencia L1C − L2A es mayor en el `blue` que en el `red`?

   :::{dropdown} Respuesta
   El aire dispersa sobre todo las ondas cortas. En el `blue` al satélite le llega mucha luz del propio aire; en nuestro caso, más que luz de la ladera.
   :::

3. ¿Por qué la L1C da menos reflectancia que la L2A en el `NIR` y el `SWIR`, si en principio el aire solo añade luz?

   :::{dropdown} Respuesta
   En las ondas largas el aire dispersa poco, pero absorbe: el vapor de agua, sobre todo hacia 0,94 µm. Y nuestra ladera está de espaldas al Sol: ha recibido un 17 % menos de luz que el terreno llano. Sen2Cor ha corregido tanto la absorción como la iluminación.
   :::

## Por qué podemos fiarnos

- **Los números salen de los propios productos de la ESA.** Los dos niveles son la misma imagen; los números del archivo se pasan a reflectancia según la ficha del producto (aplicando el desplazamiento de −1000 y dividiendo entre 10 000) [2].
- **Lo has comprobado tú mismo** en Spectral Explorer: en el `blue` la L1C da más que la L2A, y en B09 y el `SWIR`, menos. El sentido de la diferencia coincide con nuestro cálculo.
- **La física cuadra.** El aire dispersa sobre todo las ondas cortas [CC], y nuestra diferencia es mayor en B01 y B02. El vapor de agua absorbe hacia 0,94 µm, y B09 se hunde en la L1C. B10 da casi cero: así está pensada la banda de los cirros.
- **La aritmética, con calculadora:** 0,090 / 0,039 ≈ 2,3; cos 38° ≈ 0,788; 0,653 / 0,788 ≈ 0,83.
- **Qué no se ha comprobado.** Hasta qué punto es preciso el propio Sen2Cor en nuestra ladera. Eso se comprueba con medidas en el terreno, y no las tenemos.

## Dato curioso

Una misma imagen tiene dos porcentajes de nubes distintos: la L1C, un 65,7 %, y la L2A, un 43,2 % [2]. En estos productos las nubes las buscan algoritmos distintos, y cada uno da su propio porcentaje para toda la tesela. Y sobre nuestra zona quemada, el mapa de clases de la L2A no ha encontrado ni un píxel de nube: la ha puesto en las clases `NOT_VEGETATED` (sin vegetación) y `CAST_SHADOWS`, sombras del relieve; en los metadatos del producto estas clases se llaman `SC_NOT_VEGETATED` y `SC_CAST_SHADOW` [S2]. En la ventana no hay sombra: la ladera está iluminada; lo que pasa es que la zona quemada es oscura. Para Sen2Cor, una zona quemada oscura se parece a una sombra; volveremos a esto cuando hagamos las máscaras de nubes y aprendamos a leer nosotros mismos este mapa de clases.

## Trucos de programador

- **Primero miramos y luego descargamos.** Copernicus Browser enseña la imagen y su espectro sin descargar gigabytes.
- **El límite de nubosidad es un filtro, no una valoración.** Esconde imágenes según el porcentaje de toda la escena. Para una sola ladera, lo ponemos en el 100 % y miramos a ojo.
- **`Add to Compare` y `Split`** son una forma rápida de ver la diferencia entre dos imágenes, dos niveles o dos fechas.
- **La relación entre dos números dice más que su diferencia.** «El doble» se entiende enseguida y no depende de que la superficie sea clara u oscura.

## Términos nuevos

| Término | Qué es |
|---|---|
| Corrección atmosférica (atmospheric correction) | cálculo que quita de la imagen la aportación del aire |
| Reflectancia en el techo de la atmósfera (top-of-atmosphere reflectance, TOA) | luz que llega al satélite desde la ladera y desde el aire, dividida entre la luz del Sol por encima de la atmósfera |
| Reflectancia de superficie (surface reflectance) | reflectancia de la propia superficie, sin el aire; antes se llamaba bottom-of-atmosphere, BOA |
| Nivel de procesamiento (processing level) | lo que ya se ha hecho con la imagen: L1C, llevada a la geometría del mapa; L2A, además, sin el aire |
| Sen2Cor | programa de la ESA que obtiene la L2A a partir de la L1C |
| Bruma (haze) | partículas del aire —polvo, humo, sal, gotitas— que dispersan la luz, también hacia el satélite |
| Dispersa (scattering) | lo que hace el aire con la luz: las moléculas de los gases y las partículas la envían en todas direcciones. La superficie —hoja, suelo, zona quemada— refleja la luz |
| AOT (aerosol optical thickness) | espesor de la bruma estimado por Sen2Cor |
| SCL (scene classification) | mapa de clases de píxeles de la L2A: nube, sombra, vegetación, agua, nieve… |
| Copernicus Data Space Ecosystem | servicio de la UE donde están todas las imágenes Sentinel; Copernicus Browser es su ventana de consulta |

## Errores posibles

**La fecha del 10 de abril no aparece en el calendario.** El límite de nubosidad se ha quedado en el 30 %. Ponlo en `100%`.

**En el modo `Split` las dos mitades son iguales.** Se ha añadido dos veces el mismo conjunto de datos a la comparación. Comprueba los nombres de las capas en el panel de comparación: tienen que ser `L1C` y `L2A`.

**Spectral Explorer da el espectro de hierba verde, no el de la zona quemada.** El área ha tocado el prado del borde de la zona quemada. Rodea un trozo más pequeño y más oscuro.

**Spectral Explorer no se abre.** Solo funciona con imágenes Sentinel-2 y con un área dibujada [3].

## Pruébalo con tus datos

Busca en Copernicus Browser tu ladera, tu campo o tu bosque un día despejado y compara la L1C y la L2A en modo `Split`. Rodea un área con Spectral Explorer. ¿Cuántas veces es mayor la L1C que la L2A en el `blue`? Prueba un día con bruma en la montaña o con humo después de un incendio forestal: la diferencia será mayor.

## Tres ejercicios

1. Abre en Copernicus Browser la misma ladera el 3 de abril de 2026, tres días antes del incendio, en el nivel L2A. Rodea la misma área y apunta la reflectancia en B08 y B12 que da Spectral Explorer. ¿Qué ha cambiado después del incendio?

   :::{dropdown} Respuesta
   El 3 de abril (imagen de Sentinel-2B), B08 da más que B12: más en el `NIR` que en el `SWIR`, que es como refleja la vegetación viva. El 10 de abril es al revés; según las medias de la ventana de la tabla del paso 6, B08, 0,09; B12, 0,17. El fuego se ha llevado el verde: el `NIR` ha bajado y el `SWIR` ha subido. Tus números de Spectral Explorer serán parecidos, pero no iguales: el área está rodeada a ojo.
   :::

2. Con la tabla del paso 6: ¿cuántas veces más refleja en el `NIR`, 0,833 µm, la hoja fresca de roble de la biblioteca del USGS que nuestra zona quemada en el nivel L2A?

   :::{dropdown} Respuesta
   0,85 / 0,091 ≈ 9,3 veces. La zona quemada de Bustantigo refleja en el `NIR` más que la muestra de zona quemada del USGS (0,04): en un píxel de 10 m hay también tallos sin quemar del todo, piedra y suelo.
   :::

3. Una ladera orientada al sur recibe, con el mismo sol, más luz que el terreno llano. ¿Qué signo tendrá en esa ladera la corrección de la iluminación en la L2A?

   :::{dropdown} Respuesta
   El contrario: en una ladera soleada la L1C es más clara de lo que sería en terreno llano, y Sen2Cor reducirá la reflectancia. Por eso las laderas norte y sur no se pueden comparar con la L1C, y con la L2A, solo con cautela: la corrección con el modelo del relieve no es perfecta.
   :::

## Lo que ya sabemos hacer

- Abrir imágenes Sentinel-2 en Copernicus Browser por lugar y fecha, y quitar el filtro de nubosidad.
- Distinguir la L1C de la L2A: reflectancia en el techo de la atmósfera y reflectancia de superficie.
- Comparar dos imágenes en modo `Split` y leer el espectro medio de un área en Spectral Explorer.
- Explicar dónde añade luz el aire, dónde la quita y por qué.
- Formular la condición con la que se pueden comparar imágenes de distintas fechas.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| la cuenta de Copernicus Data Space | el correo y la contraseña, en tu poder |
| la anotación de hoy y la condición de comparabilidad | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [CC]: Natural Resources Canada, Canada Centre for Mapping and Earth Observation. Tutorial: Fundamentals of Remote Sensing, 1.4 Interactions with the Atmosphere. <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/interactions-atmosphere> — consultado el 11 de diciembre de 2026.

[S2] ESA, Copernicus SentiWiki. Sentinel-2 Processing: Level-1C (reflectancia en el techo de la atmósfera) y Level-2A (reflectancia de superficie; Sen2Cor: bruma a partir de zonas oscuras o de CAMS, vapor de agua con B8A y B9, cirros con B10, relieve con Copernicus DEM de 30 m, SCL). <https://sentiwiki.copernicus.eu/web/s2-processing> — consultado el 11 de diciembre de 2026.

1. Main-Knorn, M., Pflug, B., Louis, J., Debaecker, V., Müller-Wilm, U., Gascon, F. (2017). Sen2Cor for Sentinel-2. *Proceedings of SPIE* 10427, Image and Signal Processing for Remote Sensing XXIII, 1042704. DOI 10.1117/12.2278218. Manuscrito abierto: <https://elib.dlr.de/117678/>
2. Copernicus Sentinel-2A, 10 de abril de 2026, tesela T29TPJ: `S2A_MSIL1C_20260410T112131_N0512_R037_T29TPJ_20260410T181507` y `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511`, fichas `MTD_MSIL1C.xml` y `MTD_MSIL2A.xml` (versión de procesamiento 05.12; nubosidad del 65,7 % y del 43,2 %). Copia en el almacenamiento abierto de Google Cloud: <https://console.cloud.google.com/storage/browser/gcp-public-data-sentinel-2> — consultado el 11 de diciembre de 2026.
3. Copernicus Data Space Ecosystem. Copernicus Browser: documentation (cuenta, `VISUALISE`, `Add to Compare`, `Split`, `Opacity`, área de interés, `Spectral Explorer`; límite de nubosidad del 30 % por defecto). <https://documentation.dataspace.copernicus.eu/Applications/Browser.html> — consultado el 11 de diciembre de 2026.
4. European Commission. Legal notice on the use of Copernicus Sentinel Data and Service Information. <https://sentinels.copernicus.eu/documents/247904/690755/Sentinel_Data_Legal_Notice> — consultado el 11 de diciembre de 2026.
