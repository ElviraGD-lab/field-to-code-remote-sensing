---
title: "6.2. No todo lo azul es nuestro incendio"
---

## Dónde lo dejamos

Pusimos el mismo estiramiento en las imágenes del 3 y del 10 de abril. El terreno que no ha ardido quedó del mismo color en las dos fechas, y lo quemado el 10 de abril, en azul. Pero al este de lo quemado quedó una mancha azul oscuro, y se ve ya el 3 de abril, tres días antes del incendio.

## Qué queremos saber

**La idea principal de esta lección: lo quemado es lo que ha cambiado entre las imágenes de «antes» y «después», no lo que sale azul en una imagen.** Es como las huellas en la nieve: una huella fresca no se distingue de la de ayer por su forma, sino porque ayer aquí no estaba.

**La pregunta:** ¿la mancha del este es parte de nuestro incendio o es otra cosa? ¿Y nos estorba en el análisis?

**Nuestra hipótesis antes de empezar:**

1. La mancha es una zona quemada anterior, no nuestro incendio. Entre el 3 y el 10 de abril, su reflectancia apenas ha cambiado.
2. La mancha está fuera de nuestro marco, es decir, de la zona que analizamos.

**Cómo sabremos que nos hemos equivocado:**

- **La hipótesis 1 es falsa** si la reflectancia de B8A en la mancha ha cambiado más de un 10 % entre el 3 y el 10 de abril.

  De dónde sale el 10 %. En un punto que no ardió ya medimos el cambio de B8A: +7,7 %. En el centro de lo quemado fue de −24 %. Así que el umbral del 10 % está por encima de lo que pasa en un terreno sin quemar y por debajo de lo que produce un incendio.
- **La hipótesis 2 es falsa** si las coordenadas de la mancha caen dentro del marco.

**El plan, en tres pasos:**

1. Calculamos los límites del marco en grados.
2. Ponemos una marca en el centro de la mancha y vemos sus coordenadas: ¿está dentro del marco?
3. Comparamos la reflectancia de la mancha en las dos fechas: ¿ha cambiado?

## Datos de partida

| Magnitud | Valor | De dónde sale |
|---|---|---|
| Contorno de lo quemado de EFFIS, longitud | de −6,6930 a −6,6566 | registro de EFFIS 294223, campo `bbox` |
| Contorno de lo quemado de EFFIS, latitud | de 43,3285 a 43,3642 | ibídem |
| Margen del marco alrededor del contorno | 1 km | nuestras reglas para elegir las imágenes: marco = contorno de lo quemado más 1 km por cada lado |
| 1° de longitud en nuestra latitud | 80,9 km | ya lo calculamos: 111,32 km × cos(43,35°) |
| 1° de latitud | 111,32 km | en una Tierra esférica, el grado de latitud mide lo mismo en todas partes |
| Pin 1 (centro de lo quemado) | Lat 43,3468, Lon −6,6746; X 8847,3, Y 9806,6 | **Pin Manager** |
| Pin 2 (fuera de lo quemado) | Lat 43,3468, Lon −6,7000; X 8641,4, Y 9812,3 | **Pin Manager** |
| Pin 1, B8A | 3 de abril 0,1773; 10 de abril 0,1344 (−24 %) | **Pin Manager** |
| Pin 2, B8A | 3 de abril 0,2175; 10 de abril 0,2343 (+7,7 %) | **Pin Manager** |
| Tamaño del píxel en las columnas X, Y | 10 m | SNAP cuenta los píxeles con la rejilla más detallada del producto, la de 10 m |

## Paso 1. Los límites del marco en grados

El marco es el contorno de lo quemado ensanchado 1 km hacia todos los lados. El contorno de EFFIS viene en grados, así que también hay que pasar ese 1 km a grados.

**En longitud (oeste – este):** 1 km = 1 / 80,9 ≈ 0,0124°.

- oeste: −6,6930 − 0,0124 = **−6,7054**;
- este: −6,6566 + 0,0124 = **−6,6442**.

**En latitud (sur – norte):** 1 km = 1 / 111,32 ≈ 0,0090°.

- sur: 43,3285 − 0,0090 = **43,3195**;
- norte: 43,3642 + 0,0090 = **43,3732**.

El marco: longitud de −6,7054 a −6,6442, latitud de 43,3195 a 43,3732.

**Lo comprobamos de una segunda manera**, con los píxeles. En las columnas X e Y, **Pin Manager** cuenta píxeles de 10 m. Entre Pin 1 y Pin 2:

- en X: 8847,3 − 8641,4 = 205,9 píxeles;
- 205,9 × 10 m = 2059 m ≈ **2,06 km**.

Con los grados nos salió 0,0254° × 80,9 ≈ 2,05 km. Las dos maneras coinciden con menos de 10 m de diferencia, es decir, menos de un píxel. Así que los 80,9 km por grado de longitud son correctos, y nos podemos fiar de los límites del marco.

## Paso 2. Una marca en el centro de la mancha

1. Hacemos clic en la ventana de la imagen del 10 de abril.
2. En la barra de herramientas elegimos **Pin placing tool** (el icono del alfiler).
3. Hacemos clic en el centro de la mancha azul oscuro que hay al este de lo quemado. Aparece **Pin 3**.
4. En **Pin Manager** apuntamos los valores de Pin 3: **X**, **Y**, **Lon** y **Lat**.
5. Pasamos la marca a la imagen del 3 de abril: seleccionamos Pin 3 en **Pin Manager** y pulsamos el botón **Transfer the selected pins to other products**. En la lista marcamos el producto del 3 de abril.

Comparamos la Lon de la marca con el límite este del marco, −6,6442:

- si la Lon es **mayor** que −6,6442 (más cerca de cero), la marca está al este del marco, **fuera del marco**;
- si la Lon está entre −6,7054 y −6,6442 y la Lat entre 43,3195 y 43,3732, está **dentro del marco**.

La distancia al borde la calculamos como antes:

**distancia (km) = (Lon de la marca − Lon del borde) × 80,9**

Y la comprobamos de la segunda manera, con los píxeles: la distancia de Pin 1 a la marca nueva en X, multiplicada por 10 m, tiene que coincidir con (Lon de la marca − (−6,6746)) × 80,9.

## Paso 3. ¿Ha cambiado la mancha entre las dos fechas?

1. En el filtro de **Pin Manager** dejamos `B8A`, `B11` y `B12`.
2. Hacemos clic en la ventana del 3 de abril y apuntamos los tres números de Pin 3.
3. Hacemos clic en la ventana del 10 de abril y apuntamos los tres números de Pin 3.
4. Calculamos el cambio de cada banda, igual que con Pin 1 y Pin 2:

**cambio (%) = (valor del 10 de abril − valor del 3 de abril) / valor del 3 de abril × 100**

Miramos B8A: si el cambio, en valor absoluto, es menor del 10 %, la mancha no ha cambiado; si es mayor, ha cambiado.

## Qué ha salido

**La hipótesis 2 se ha cumplido; la hipótesis 1, solo a medias.** La mancha, efectivamente, no es nuestro incendio y está fuera del marco. Pero no se ha quedado quieta: en una semana, su reflectancia ha subido mucho.

### Dónde está la mancha

**Pin Manager** mostró para Pin 3: X 9389,0, Y 9733,0, Lon −6,607562, Lat 43,352047.

- **La latitud**, 43,3520, está entre 43,3195 y 43,3732: en latitud, la mancha está a la altura del marco.
- **La longitud**, −6,6076, es mayor que −6,6442, es decir, está más cerca de cero. **La mancha está al este del marco.**

Cuánto más al este:

- desde el borde este de lo quemado de EFFIS: −6,607562 − (−6,6566) = 0,049038°; 0,049038 × 80,9 ≈ **3,97 km**;
- desde el borde este del marco: −6,607562 − (−6,6442) = 0,036638°; 0,036638 × 80,9 ≈ **2,96 km**.

**Comprobación de la segunda manera.** De Pin 1 a Pin 3:

- con los grados: −6,607562 − (−6,6746) = 0,067038°; 0,067038 × 80,9 ≈ 5,423 km;
- con los píxeles: 9389,0 − 8847,3 = 541,7 píxeles; 541,7 × 10 m = 5417 m ≈ 5,417 km.

La diferencia es de 6 m, menos de un píxel. **La mancha está casi 3 km más allá del límite este del marco y no entra en nuestro análisis.**

```{figure} ../../images/ch06-snap-pin3-2026-04-03.jpg
:label: es-fig-ch06-snap-pin3-2026-04-03
:alt: Pin 3 en el centro de la mancha al este, con el estiramiento común: a la izquierda, el 3 de abril; a la derecha, el 10 de abril. Abajo, Pin Manager con los valores del 3 de abril: B8A = 0,0201.
:width: 100%

**Pin 3** en el centro de la mancha al este, con el estiramiento común: a la izquierda, el 3 de abril; a la derecha, el 10 de abril. Abajo, **Pin Manager** con los valores del 3 de abril: B8A = 0,0201. Contiene datos modificados de Copernicus Sentinel (2026).
```

### Cómo ha cambiado la mancha

| Pin 3 | B8A | B11 | B12 |
|---|---|---|---|
| 3 de abril | 0,0201 | 0,072 | 0,0961 |
| 10 de abril | 0,0822 | 0,1396 | 0,1527 |

```{figure} ../../images/ch06-snap-pin3-2026-04-10.jpg
:label: es-fig-ch06-snap-pin3-2026-04-10
:alt: Lo mismo con la ventana del 10 de abril activa: B8A de Pin 3 = 0,0822. La mancha se ha aclarado en una semana.
:width: 100%

Lo mismo con la ventana del 10 de abril activa: B8A de Pin 3 = 0,0822. La mancha se ha aclarado en una semana. Contiene datos modificados de Copernicus Sentinel (2026).
```

Calculamos el cambio con la fórmula del paso 3:

- **B8A:** 0,0822 − 0,0201 = 0,0621. 0,0621 / 0,0201 ≈ 3,09 → **+309 %**. La reflectancia se ha multiplicado más o menos por 4.
- **B11:** 0,1396 − 0,072 = 0,0676. 0,0676 / 0,072 ≈ 0,939 → **+94 %**.
- **B12:** 0,1527 − 0,0961 = 0,0566. 0,0566 / 0,0961 ≈ 0,589 → **+59 %**.

B8A ha cambiado un +309 %, y el umbral era del 10 %. **La parte de la hipótesis 1 que decía «la reflectancia apenas ha cambiado» es falsa.**

### ¿Será el tiempo atmosférico y el sol?

Lo primero que se nos ocurre es que no ha cambiado el terreno, sino las condiciones de la toma: otro tiempo atmosférico, otro sol. Lo comprobamos con nuestro punto de control. Pin 2 está en terreno sin quemar, en las mismas imágenes, con el mismo sol y la misma atmósfera. Su B8A solo ha cambiado un +7,7 %. Si todo se explicara por el tiempo atmosférico y el sol, la mancha habría cambiado más o menos lo mismo. Pero ha cambiado 309 / 7,7 ≈ 40 veces más. **Así que lo que ha cambiado es el propio terreno de la mancha.**

### Qué es la mancha

Veamos hacia dónde se ha movido la reflectancia. Aquí importa la dirección:

- **Nuestro incendio (Pin 1):** B8A **ha bajado** un 24 %. Así se ve un incendio: han ardido las plantas que reflejaban el infrarrojo cercano.
- **La mancha (Pin 3):** B8A **ha subido** cuatro veces. Es la dirección contraria: no «ha ardido», sino «se ha aclarado después de arder».

Y otra comparación. El 3 de abril, B8A en la mancha valía 0,0201, y en Pin 2, sin quemar, 0,2175. 0,0201 / 0,2175 ≈ 0,09: la mancha reflejaba menos de una décima parte de lo que refleja una ladera viva. Así se ve una superficie casi negra: carbón fresco. El 10 de abril, B8A en la mancha vale 0,0822, es decir, 0,0822 / 0,2343 ≈ 0,35 de Pin 2. Sigue siendo tres veces más oscura que una ladera viva, así que sigue siendo una zona quemada, pero ya no tan negra.

De ahí la conclusión: **la mancha es otro incendio, que ardió poco antes del 3 de abril de 2026.** El 3 de abril estaba cubierta de carbón negro fresco. Durante la semana siguiente, la zona quemada se aclaró bastante. Por qué exactamente —si la lluvia se llevó el carbón, si lo barrió el viento, o si asomaron la ceniza o la tierra— no lo podemos saber con dos imágenes. Tampoco sabemos la fecha exacta de ese incendio: para eso harían falta imágenes anteriores al 3 de abril.

### Qué significa esto para nuestro proyecto

1. **La mancha no estorba a nuestro análisis:** está casi 3 km fuera del marco.
2. **La idea principal se precisa.** Lo quemado es un cambio entre «antes» y «después», **y además en una dirección concreta:** la banda del infrarrojo cercano baja. Que suba no es un incendio, sino lo que le pasa después a una zona quemada.
3. **La huella de una zona recién quemada cambia muy deprisa.** En una sola semana, B8A en la mancha se ha multiplicado por 4. Esto tiene que ver directamente con nuestra segunda pregunta: a qué ritmo deja el satélite de ver el incendio. Parece que los cambios más rápidos pueden darse en los primeros días después del incendio. Por eso es tan importante que nuestra imagen de «después» se tomara solo cuatro días después del incendio.

## Si algo falla

1. **La marca solo aparece en una imagen.** Las marcas pertenecen al producto, no a la pantalla. Hay que pasarla con el botón **Transfer the selected pins to other products** de **Pin Manager**.
2. **La Lon parece «menor», aunque el punto está más al este.** En los números negativos, más cerca de cero significa mayor: −6,6076 es mayor que −6,6442. En longitud oeste, cuanto más al este, más cerca de cero.
3. **En la columna X aparece un número con puntos suspensivos.** La columna es estrecha. La ensanchamos con el ratón arrastrando el borde del encabezado.

:::{tip} Dato curioso
El 3 de abril, B8A en la mancha valía 0,02. Es casi como el agua, que absorbe el infrarrojo cercano casi por completo. Pero el agua también es oscura en el SWIR, y en la mancha B12 valía 0,096. Así distingue el satélite el carbón fresco del agua: el carbón es oscuro en el infrarrojo cercano y bastante más claro en el SWIR.
:::

:::{admonition} Tus datos
- El marco de nuestro propio incendio se calcula igual: los límites del contorno más el margen, pasado a grados. Para la longitud, 111,32 × cos(latitud) km por grado; para la latitud, 111,32 km por grado.
- Cualquier mancha «sospechosa» cercana la comprobamos con tres preguntas: ¿está dentro del marco? ¿Estaba ya en la imagen de «antes»? ¿Hacia dónde ha cambiado la banda del infrarrojo cercano?
- Siempre ponemos un punto de control en terreno sin quemar: es lo único que muestra cuánto cambio producen el tiempo atmosférico y el sol.
:::

## Resumen

**Conceptos nuevos**

- **Marco**: la zona de análisis, es decir, el contorno de lo quemado más un margen por cada lado. Ejemplo: longitud de −6,7054 a −6,6442, latitud de 43,3195 a 43,3732.
- **Punto de control**: un punto del terreno que seguro que no ha cambiado; con él se ve cuánto cambio producen las condiciones de la toma. Ejemplo: Pin 2, B8A +7,7 % en una semana.
- **Dirección del cambio**: hacia dónde ha cambiado la reflectancia entre las dos fechas. Ejemplo: en un incendio, B8A baja (Pin 1, −24 %); en una zona quemada antigua que se ha aclarado, B8A sube (Pin 3, +309 %).

**Lo esencial**

- Lo azul en una imagen todavía no es nuestro incendio. Nuestro incendio es lo que ha cambiado entre «antes» y «después».
- No importa solo el tamaño del cambio, sino también su dirección: en un incendio, la banda del infrarrojo cercano baja.
- Los cambios debidos al tiempo atmosférico y al sol los comprobamos con un punto de control.
- Una zona recién quemada puede cambiar mucho ya en la primera semana.

## Preguntas para un ingeniero

1. ¿Por qué, para comprobar si era «el tiempo atmosférico o el terreno», usamos Pin 2 en vez de comparar las dos imágenes a ojo?

:::{dropdown} Respuesta
A ojo vemos el estiramiento, no la reflectancia. Pin 2 nos da un número: cuánto cambia el terreno sin quemar con las mismas condiciones de toma. Solo con él podemos decir que el +309 % no es cosa del tiempo atmosférico.
:::

2. La mancha está fuera del marco. ¿Para qué nos hemos puesto a estudiarla?

:::{dropdown} Respuesta
Para no meter en nuestro contorno una zona quemada ajena y para probar el método en un sitio donde la respuesta es otra. De paso hemos visto lo deprisa que cambia una zona recién quemada, y eso tiene que ver con nuestra segunda pregunta.
:::

3. ¿Pudo arder la mancha entre el 3 y el 10 de abril, junto con nuestro incendio?

:::{dropdown} Respuesta
No. El 3 de abril ya era oscura, con B8A en 0,02. Y entre las dos fechas, B8A no ha bajado, sino que ha subido.
:::

## Ejercicios

1. **Entender:** ¿por qué con una sola imagen no se puede saber si una zona quemada es reciente?
2. **Corregir:** «La mancha sale azul en la imagen de después del incendio, así que ardió el 6 de abril». ¿Qué falla?
3. **Recordar:** en un píxel del archivo de la banda B12 está guardado el número 2263. ¿Qué reflectancia es, y por qué?

Las respuestas están en la página [Soluciones](../solutions.md).

## La pregunta que queda abierta

Sabemos que la mancha ajena está fuera del marco y que no entrará en el análisis. Ahora hay que dibujar el límite de lo que ardió precisamente el 6 de abril y comparar su superficie con las 681 ha y las 700 ha de las fuentes oficiales. Con ese contorno rápido planificaremos los puntos para la salida al campo.

---

## Notas y fuentes

- Imágenes Sentinel-2 L2A del 3 y del 10 de abril de 2026, tesela T29TPJ, órbita R037 (Copernicus Data Space Ecosystem), abiertas en SNAP 14.
- Contorno de lo quemado de EFFIS, registro 294223: límites (bbox), longitud −6,6930…−6,6566, latitud 43,3285…43,3642. https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294223/ (consultado el 21/11/2026)
- Reglas del proyecto para elegir las imágenes (marco = contorno de lo quemado más 1 km): `research/image-selection-criteria.md` en el repositorio del libro.
