---
title: "4.1 Reglas de selección y búsqueda"
---

> **Ruta de la investigación.** Etapa 4 de 8: imágenes comparables. Sabemos qué mide el satélite. Hoy escribimos las reglas para elegir imágenes y encontramos la pareja «antes y después» del incendio de 2026. Con esa pareja aprenderemos a ver la zona quemada y comprobaremos el método.

## Dónde estamos

Sabemos qué mide el satélite y que entre él y la ladera hay aire. Conocemos la condición de comparabilidad: solo se pueden comparar imágenes de nivel L2A, de la misma estación, y las nubes hay que mirarlas sobre la ladera, no por el porcentaje de la escena. Sabemos las horas del incendio: los satélites con el sensor VIIRS vieron fuego desde la 01:29 UTC del 6 de abril hasta las 02:51 UTC del 7 de abril de 2026, y en 2026 no hubo otro fuego junto a la zona quemada. Ahora necesitamos dos imágenes Sentinel-2 de las que saldrá el mapa de la zona quemada: una anterior al incendio y otra posterior. Imágenes sobre la ladera hay decenas. La pregunta de hoy: ¿qué dos sirven, y cómo elegirlas de forma que la elección se pueda defender?

## Qué tendremos al final

- Las reglas de selección de imágenes, apuntadas en `log.txt` antes de buscar.
- La lista de imágenes Sentinel-2 L2A sobre la ladera del 3 al 20 de abril de 2026.
- El par de imágenes para el mapa de la zona quemada, con la ficha de cada una y la explicación de por qué precisamente esas; de momento, provisional: una de las miradas que piden las reglas la haremos más adelante.
- Saber encontrar imágenes con el calendario de Copernicus Browser, pasar de una imagen a su producto, leer el nombre del producto y distinguir la nubosidad de la escena de la nubosidad de nuestra zona de interés.

## Preparación

- Un navegador y la cuenta de Copernicus Data Space.
- El fichero `bustantigo/log.txt`.

## Investigación

**Para qué lo necesita el proyecto.** El mapa de la zona quemada lo obtendremos comparando la ladera antes y después del incendio. Todo lo que distinga las dos imágenes acabará en el mapa: la zona quemada, pero también una nube, la sombra de una nube, el humo, la nieve y la hierba que haya tenido tiempo de crecer en el mes que separa las imágenes. Necesitamos un par en el que solo cambie una cosa: la zona quemada. Cuanto mejor sea el par, menos habrá que explicar después.

**Por qué las reglas se escriben antes de buscar.** Supongamos que primero miramos las imágenes y después decidimos cuáles «sirven». Entonces es fácil ajustar las reglas a lo que nos ha gustado: esta imagen es bonita, así que la bruma fina «no cuenta». Es la misma libertad del investigador de la que hablamos cuando repartimos la ladera en clases: una elección hecha cuando ya se ve el resultado se puede inclinar hacia cualquier lado. Por eso el orden es este: primero las reglas, con fecha; después, la búsqueda. Si ningún par cumple todas las reglas, tomamos el mejor, nombramos la regla incumplida y comprobamos cómo ha influido. Las reglas no se relajan en silencio.

Las reglas de nuestro proyecto están escritas en el repositorio abierto desde el 10 de noviembre de 2026, antes de elegir las imágenes [1]. Son siete. La regla 7 la precisamos el 4 de diciembre: la primera versión decía «no hay quemas anteriores en la zona», pero nuestra ladera ya había ardido antes; así es el propio estudio. La fecha y el motivo están en el mismo fichero, en el apartado de cambios [1]. Aquí están, en palabras sencillas y con el motivo de cada una.

| N.º | Regla | Por qué |
|---|---|---|
| 1 | Nivel de procesamiento: L2A | comparamos la reflectancia de superficie, sin el aire |
| 2 | Imagen posterior al incendio: la primera imagen despejada después de que se apague el fuego, sin humo y sin fuego activo | el humo tapa la zona quemada; cuanto más se espera, más ceniza se lleva la lluvia y más crece la hierba |
| 3 | Imagen anterior al incendio: la imagen despejada más cercana antes del inicio del incendio. Bien: hasta 2 semanas entre imágenes; aceptable: hasta 6 semanas; más: tomamos la más cercana, lo apuntamos como punto débil y comprobamos qué cambia | en unas semanas la ladera cambia también sin fuego: en primavera la hierba crece deprisa |
| 4 | Sobre la zona de interés no hay nubes, sombras de nubes ni bruma; miramos a ojo en color natural y en el `SWIR` | una nube y su sombra cambiarán los números más que el fuego |
| 5 | Sobre la zona de interés no hay nieve | la nieve no es zona quemada, pero también es un cambio brusco |
| 6 | Las dos imágenes, de la misma órbita, si es posible; si no, se apunta | desde la misma órbita, el satélite mira la ladera con el mismo ángulo |
| 7 | Entre la imagen anterior y nuestro incendio no hay otro fuego en la zona de interés | si no, en el mapa se fundirán dos incendios en uno |

**La zona de interés.** Las reglas no se comprueban en toda la escena, sino en la zona de interés: la zona quemada y una franja de 1 km alrededor [1]. La escena es un cuadrado de 110 × 110 km; una nube sobre el mar a cien kilómetros de la ladera no nos afecta. El porcentaje de nubes de la escena solo sirve para estrechar la búsqueda. Ya lo hemos visto: la imagen del 10 de abril tiene en su ficha un 43,2 % de nubes, y sobre la zona quemada, ni una.

**Qué se sabe de las imágenes Sentinel-2.** Cada imagen se distribuye en cuadrados, las teselas; nuestra ladera está en la tesela `T29TPJ`. Cada producto tiene un nombre largo, y en él está escrito casi todo lo que hace falta para elegir [2]. El satélite pasa sobre un mismo lugar siempre por la misma trayectoria; a esa trayectoria se le llama órbita relativa, y tiene un número.

**Qué opciones hay: cómo buscar.**

1. **El calendario de la pestaña `VISUALISE`.** Marca él solo los días en que hay imágenes sobre el lugar que está en el mapa. Un clic en el día muestra la imagen al momento.
2. **La pestaña `SEARCH` con condiciones.** El satélite, el nivel, la nubosidad y las fechas se indican a mano, y el servicio devuelve una lista de productos. Es el camino para buscar en un territorio grande o a lo largo de muchos años.
3. **El catálogo, desde un programa.** Copernicus Data Space tiene acceso para programas; es el camino del código, no el de este libro.

**Nuestra elección y por qué.** El calendario. Necesitamos una ladera y unas pocas semanas: el calendario muestra todas las fechas a la vez, sin una sola condición, y cada una se puede mirar enseguida a ojo; y la regla 4 solo se comprueba a ojo y solo sobre la propia ladera. La ficha de la imagen la sacaremos de ahí mismo: bajo la fecha hay un enlace, `Find products for current view`, que abre la lista de productos justo de ese día. La pestaña `SEARCH` con condiciones la dejamos para cuando haya cientos de fechas.

**Qué nos puede engañar (y cómo nos daremos cuenta).**

- **El límite de nubosidad del calendario.** El calendario tiene un deslizador, `Max. cloud coverage`. Los días con más nubes que el límite los muestra apagados, y las flechas de fecha se los saltan. Comprobación: el deslizador, al 100 %.
- **Varias teselas.** Sobre un mismo lugar, un mismo día, hay varios productos: uno por tesela. Nuestra ladera está junto al borde sur de la tesela `T29TPJ`. Comprobación: miramos las huellas de los productos en el mapa y tomamos el producto en el que la ladera entra entera.
- **La zona quemada se parece a una sombra.** Una mancha oscura en la imagen posterior puede ser la zona quemada o la sombra de una nube. Comprobación: miramos si al lado está la propia nube y comparamos con el perímetro de la zona quemada que conocemos.
- **Bruma, nubes y sombras.** La bruma se busca en color natural: ahí se ve como un velo blanquecino. Las nubes y sus sombras se ven mejor en el `SWIR`, y en él la zona quemada no se confunde con una sombra. Por eso la regla 4 exige dos miradas. Esa mirada la haremos cuando veamos cómo las bandas se convierten en los colores de la pantalla; hasta entonces, el par es provisional.

## Cómo se hace

### Paso 1. Apuntamos las reglas

**Para qué.** Para que las reglas tengan una fecha anterior a la de la elección. Nuestras reglas ya están en el repositorio, con fecha del 10 de noviembre. En tu proyecto, esta es su primera anotación.

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Image selection rules — <today's date>, written before the search
- area of interest: the burn plus 1 km; scene cloud cover only narrows the search
- 1 level L2A
- 2 post-fire: first clear image after the fire is out, no smoke, no active fire
- 3 pre-fire: closest clear image before the fire; up to 2 weeks good, up to 6 weeks acceptable, more = weakness to record and test
- 4 no clouds, cloud shadows or haze over the area: true colour and SWIR, by eye
- 5 no snow over the area
- 6 same relative orbit if possible, otherwise record it
- 7 no other fire on the area between the pre-fire image and the fire
- if no pair passes: best pair, broken rule recorded and tested; rules are not relaxed silently
```

Guardamos `log.txt`.

**Comprobación.** Las reglas están apuntadas y todavía no hemos abierto ni una imagen.

### Paso 2. Abrimos la ladera

**Para qué.** El calendario muestra las fechas para el lugar que está ahora en el mapa y para el conjunto de datos elegido. Así que primero fijamos las dos cosas.

1. Abrimos <https://browser.dataspace.copernicus.eu> y entramos con nuestra cuenta.
2. En el campo `Go to Place`, arriba a la derecha, escribimos `Bustantigo` y elegimos en la lista Bustantigo, en Allande.
3. Acercamos el mapa con la rueda del ratón hasta que la escala de abajo a la derecha marque `1 km`: en pantalla, la ladera al este del pueblo y unos kilómetros alrededor.
4. A la izquierda está abierta la pestaña `VISUALISE`. En la sección `DATA COLLECTIONS` elegimos `Sentinel-2` y, debajo, `Sentinel-2 L2A`. En la sección `LAYERS`, `True color`.

**Comprobación.** En el mapa, la imagen de la ladera en color natural; arriba a la izquierda, en la sección `DATE`, hay alguna fecha.

### Paso 3. Leemos el calendario

**Para qué.** Saber qué días hay imágenes sobre la ladera, antes de mirarlas.

1. En la sección `DATE` hacemos clic en la fecha. Debajo se abre el calendario.
2. Encima del calendario está el deslizador `Max. cloud coverage`. Lo llevamos a la derecha, hasta `100%`.
3. En las listas de encima de la cuadrícula de días elegimos el mes `April` y el año `2026`.

![Calendario de la pestaña VISUALISE, abril de 2026, Max. cloud coverage al 100 %: enmarcados, los días con imagen sobre la ladera. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-01-calendar.jpg)

Una parte de los días está en casillas grises con marco azul. Son los días en que hay imagen sobre el lugar que está en el mapa. Los demás días están vacíos: esos días el satélite no pasó sobre la ladera o su franja pasó de largo.

En abril tenemos nueve días así: 3, 8, 10, 13, 18, 20, 23, 28 y 30. El incendio fue el 6 y el 7 de abril, entre el 3 y el 8. Es decir, no hay imagen del propio incendio: la más cercana antes es la del 3 de abril, y la primera después, la del 8 de abril. Ahí están los dos primeros candidatos, y todavía no hemos buscado nada.

**Qué hace el deslizador.** Lo miramos una vez, para no caer en la trampa después. Volvemos a abril y llevamos `Max. cloud coverage` a la izquierda, hasta `50%`.

![El mismo calendario con Max. cloud coverage al 50 %: el 8, el 13 y el 23 de abril han perdido el marco. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-01-calendar-50.jpg)

El 8, el 13 y el 23 de abril han perdido el marco: las casillas siguen grises, pero apagadas. Esos días hay imágenes, solo que con más nubes que el límite, y el calendario las ha apartado. Con un límite aún más bajo desaparecería también la imagen del 10 de abril, aquella en la que no hay ni una nube sobre la zona quemada. Volvemos a poner el deslizador en `100%`.

**Comprobación.** Con `100%`, en abril hay nueve días enmarcados. El mismo porcentaje aparece junto a la fecha, al lado del icono de la nube.

### Paso 4. Marcamos la zona de interés

**Para qué.** Las reglas se comprueban en la zona de interés: la zona quemada y un kilómetro alrededor. A ojo, «un kilómetro alrededor» es distinto para cada uno, y en tres imágenes seguidas se nos irá moviendo. Dibujamos el marco una vez, y en cada imagen miraremos el mismo sitio. Lo dibujamos con una línea, no con un polígono: Copernicus Browser también tiene un botón para polígonos, el de arriba en la misma columna, pero el polígono va relleno y no deja ver la ladera. Para dibujar el marco hay que ver la zona quemada, así que abrimos un momento el primer día después del incendio. De momento no lo valoramos: solo nos sirve de fondo.

1. En el calendario hacemos clic en el día `8`. El mapa muestra la imagen del 8 de abril; en la ladera se ve la mancha oscura de la zona quemada.
2. A la derecha del mapa hay una columna de botones. Pulsamos el segundo empezando por arriba: un segmento con un punto en cada extremo, `Draw a line`. A su izquierda se despliegan dos botones.
3. Pulsamos el botón del lápiz; también se llama `Draw a line`.
4. Hacemos clic en el mapa en las cuatro esquinas del marco alrededor de la zona quemada. Entre el borde de la zona quemada y el marco dejamos alrededor de un kilómetro: la medida es la escala `1 km` de abajo a la derecha del mapa.
5. Con el quinto clic ponemos un punto junto al primero y volvemos a hacer clic en él. El aviso junto al cursor dice `Click any existing marker to finish`: la línea se termina con un clic en cualquier punto ya puesto.

En el mapa hay un marco amarillo. A la izquierda del botón del lápiz ha aparecido la longitud de la línea; a nosotros nos da `18.58 km`. El marco se queda en su sitio cuando cambiamos de día en el calendario y cuando pasamos a la pestaña `SEARCH`: solo desaparece cuando lo quitamos nosotros.

**Comprobación.** La zona quemada está entera dentro del marco, y entre su borde y el marco hay en todas partes alrededor de un kilómetro. Si el marco no ha quedado bien, pulsamos el botón verde `Remove line` —el mismo, el segundo de la columna— y lo dibujamos de nuevo.

### Paso 5. La imagen anterior al incendio

**Para qué.** Regla 3: la imagen despejada más cercana antes del inicio del incendio. Vamos desde el incendio hacia atrás y nos paramos en la primera que cumple.

1. En el calendario hacemos clic en el día `3`. La fecha de encima del calendario pasa a `2026-04-03`, y el mapa muestra la imagen de ese día.
2. Recorremos con la vista todo lo que hay dentro del marco: buscamos manchas blancas de nubes, manchas oscuras de sombras junto a ellas, un velo blanquecino, nieve en las cumbres.

![La ladera el 3 de abril de 2026, True color; el marco amarillo es la zona de interés: todavía no hay zona quemada, ni nubes, ni nieve. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-01-april-3.jpg)

**Comprobación.** La ladera es pardo verdosa, sin nubes, sombras ni nieve. La zona quemada de 2026 aún no existe. La mancha oscura más al este, junto a La Cebedal, es una zona quemada antigua; la vimos en la imagen del principio del libro. La regla 7 ya la comprobamos con los puntos VIIRS: entre el 3 de abril y el primer punto de fuego, el 6 de abril a la 01:29 UTC, no hubo otro fuego junto a la zona quemada.

La imagen anterior al incendio es la del 3 de abril. No hace falta seguir hacia atrás, hasta marzo: la regla 3 se detiene en la imagen despejada más cercana.

### Paso 6. La imagen posterior al incendio

**Para qué.** Regla 2: la primera imagen despejada después de que se apague el fuego. Vamos desde el incendio hacia delante.

1. En el calendario hacemos clic en el día `8`.
2. Miramos la zona del marco igual que en la imagen del 3 de abril.

![La ladera el 8 de abril de 2026, True color; el marco amarillo es la zona de interés: la zona quemada ya se ve, pero sobre su parte nordeste hay nubes semitransparentes. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-01-april-8.jpg)

La zona quemada se ve: una mancha oscura donde la esperamos. Pero desde el nordeste se le echan encima unas franjas blanquecinas y semitransparentes —nubes finas—, y al suroeste de la zona quemada hay nubes densas con sus sombras. A través del velo fino la ladera se ve, y el ojo está dispuesto a perdonarlo. El satélite no lo perdonará: debajo, la reflectancia es otra, y en el mapa ese sitio saldrá «menos quemado» que el de al lado. La regla 4 no se cumple. La imagen del 8 de abril no la tomamos.

3. En el calendario hacemos clic en el día `10`.
4. Miramos la zona del marco con la misma atención.

![La ladera el 10 de abril de 2026, True color; el marco amarillo es la zona de interés: sobre la zona quemada y alrededor, todo despejado. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-01-april-10.jpg)

**Comprobación.** El 10 de abril, sobre la zona quemada y alrededor, está despejado: ni nubes, ni sombras, ni humo. Es la misma imagen en la que comparamos los niveles L1C y L2A. El último punto de fuego es del 7 de abril, a las 02:51 UTC; hasta el 10 de abril pasaron más de tres días.

La imagen posterior al incendio es la del 10 de abril.

### Paso 7. Qué producto hay detrás de la imagen

**Para qué.** Hasta ahora hemos mirado lo que se ve en pantalla. Pero lo que hay que descargar y apuntar en el diario es el producto: un fichero con su nombre y su ficha. Buscamos los productos de nuestros dos días y comprobamos que cubren la ladera entera.

1. En el calendario está elegido el día `10`. Bajo el botón verde `Show latest date` pulsamos el enlace `Find products for current view`.

El panel izquierdo pasa a la pestaña `SEARCH` y muestra una lista: `Showing … results`. Son todos los productos del día elegido sobre lo que hay en el mapa. No hemos puesto ninguna condición: el día, el satélite y el nivel los ha tomado el servicio de lo que estaba abierto.

2. Alejamos el mapa con la rueda del ratón hasta que se vean las huellas de los productos: unos cuadrados grandes.

En cada fila de la lista hay una miniatura de la escena, el nombre del producto, `Sensing time` (la hora de la toma en UTC), el tamaño y el botón `Visualise`. Hay varios productos porque la imagen se distribuye por teselas, y en el mapa se ven varias teselas. Las filas se distinguen por un trozo del nombre: `T29TPJ`, `T29TPH`, `T29TQJ`, etc. A nosotros, para el 10 de abril, nos salen seis; cuántos te salgan a ti depende de qué parte del mapa tengas en pantalla.

3. Pasamos el ratón por las filas de la lista, una por una: la huella del producto de la fila sobre la que está el ratón se resalta en el mapa con una línea discontinua verde. Nos paramos en la fila que tiene `T29TPJ` en el nombre.

![Lista de productos del 10 de abril de 2026 y sus huellas en el mapa: la huella de T29TPJ, resaltada con línea discontinua verde; la ladera está junto a su borde sur. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-01-footprints.jpg)

Nuestra ladera está dentro de la huella de `T29TPJ`, justo junto a su borde sur. La tesela vecina del sur, `T29TPH`, entra en ese mismo borde con una franja estrecha: las teselas vecinas se solapan un poco. Nuestro producto es `T29TPJ`: este nombre lo vemos desde el principio del libro, y ahora vemos también por qué: en él está la ladera entera.

Leemos el nombre por partes:

```
S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE
```

| Parte | Qué es |
|---|---|
| `S2A` | satélite: Sentinel-2A |
| `MSIL2A` | sensor MSI, nivel L2A |
| `20260410T112131` | inicio de la toma: 10 de abril de 2026, 11:21:31 UTC |
| `N0512` | versión del programa de procesamiento: 05.12 |
| `R037` | órbita relativa 37 |
| `T29TPJ` | tesela |
| `20260410T195511` | cuándo se procesó el producto |

4. En la fila del producto `T29TPJ` pulsamos el icono redondo con la letra «i». Se abre la ventana `PRODUCT INFO`.
5. A la izquierda, en la sección `ATTRIBUTES`, está desplegada la fila `Summary`: nombre, tamaño, hora de la toma. A la derecha, `PREVIEW`, la imagen de toda la escena, y `FOOTPRINT`, su posición en el mapa.
6. Debajo de `Summary` pulsamos la flecha al final de la fila `Product`. Buscamos la fila `Cloud cover`.

![Ventana PRODUCT INFO del producto del 10 de abril de 2026: sección Product, fila Cloud cover, 43.175372. Contains modified Copernicus Sentinel data (2026)](../../images/ch04-01-product-info.jpg)

La imagen del 10 de abril tiene un `Cloud cover` de 43.175372, es decir, un 43,2 %: el mismo número que ya conocemos. Miramos `PREVIEW`: toda la mitad norte de la escena es mar bajo las nubes. De ahí sale el 43 %. Nuestra ladera está en el sur de la escena, donde está despejado.

7. Cerramos la ventana con la cruz de arriba a la derecha.
8. Volvemos a la pestaña `VISUALISE`, hacemos clic en el día `3` del calendario y volvemos a pulsar `Find products for current view`. En la fila del producto `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_…` abrimos con el icono «i» la ventana `PRODUCT INFO` y leemos `Cloud cover`.
9. Lo mismo para el día `8`.

**Comprobación.** A nosotros nos sale:

| Día | Producto | `Cloud cover` | Sobre la ladera |
|---|---|---|---|
| 3 de abril | `S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_…` | 0.022804, es decir, 0,0 % | despejado |
| 8 de abril | `S2C_MSIL2A_20260408T112111_N0512_R037_T29TPJ_…` | 52,9 % | nubes finas sobre la zona quemada |
| 10 de abril | `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_…` | 43,2 % | despejado |

En esta tabla hay tres cosas que conviene notar.

**El porcentaje de la escena no dice nada de la ladera.** El 8 y el 10 de abril es casi igual, 53 y 43, y sobre la ladera una imagen no sirve y la otra está limpia.

**La órbita es la misma.** Los tres productos tienen `R037`, y el inicio de la toma de la franja es el mismo, las 11:21 UTC. Así tiene que ser: sobre la ladera solo pasa esta trayectoria. La vecina, `R080`, también toca la tesela `T29TPJ`, pero otra parte de ella, y sus días no aparecen en el calendario. La regla 6 se cumple sola.

**Hay tres satélites.** `S2B`, `S2C`, `S2A`: tres satélites distintos con el mismo sensor MSI. Por eso los días del calendario no van a intervalos iguales: 3, 8, 10, 13, es decir, cada 5, 2 y 3 días. Normalmente Sentinel-2 trabaja con dos satélites, ahora 2B y 2C, que pasan sobre un mismo lugar cada 5 días. Sentinel-2A sigue en servicio en 2025–2026, más allá de su vida prevista, y toma imágenes adicionales [4].

### Paso 8. Todos los candidatos en una tabla

**Para qué.** Apuntar entre qué hemos elegido. Dentro de un mes, a la pregunta «¿y por qué no otra imagen?» responde esta lista. Tomamos los días del 3 al 20 de abril: uno antes del incendio y cinco después. Los días posteriores al 10 de abril son la reserva: si la mirada en el `SWIR` rechaza la imagen del 10 de abril, el siguiente candidato ya está apuntado.

Los días salen del calendario. El satélite y las nubes de la escena, del nombre y de la ficha del producto `T29TPJ` de cada día [3]; tres filas las has comprobado tú mismo, y las demás se comprueban igual.

| Fecha | Satélite | Nubes de la escena, % | Posición respecto al incendio |
|---|---|---|---|
| 3 de abril | 2B | 0,0 | antes |
| 8 de abril | 2C | 52,9 | después |
| 10 de abril | 2A | 43,2 | después |
| 13 de abril | 2B | 84,6 | después |
| 18 de abril | 2C | 69,4 | después |
| 20 de abril | 2A | 77,9 | después |

**Comprobación.** Seis fechas, del 3 al 20 de abril; todas `T29TPJ`, `R037` y versión de procesamiento 05.12.

### Paso 9. Comprobamos el par con todas las reglas

**Para qué.** Asegurarnos de que no se nos ha olvidado ninguna regla y apuntar la ficha de cada imagen.

| N.º | Regla | 3 de abril y 10 de abril de 2026 |
|---|---|---|
| 1 | L2A | sí, las dos |
| 2 | la posterior, la primera despejada, sin humo ni fuego | sí: el 8 de abril, rechazada por las nubes; el 10 de abril, despejada; no hay fuego desde el 7 de abril |
| 3 | la anterior, la despejada más cercana; hasta 2 semanas, bien | sí: 7 días entre las imágenes |
| 4 | sin nubes, sombras ni bruma | en color natural, sí; la mirada en el `SWIR` está pendiente |
| 5 | sin nieve | sí |
| 6 | la misma órbita | sí: `R037`; los satélites son distintos, 2B y 2A |
| 7 | sin otro fuego entre la anterior y el incendio | sí, según los puntos VIIRS |

Fichas:

| | Imagen anterior al incendio | Imagen posterior al incendio |
|---|---|---|
| Fecha e inicio de la toma de la franja, UTC | 3 de abril de 2026, 11:21 | 10 de abril de 2026, 11:21 |
| Satélite | Sentinel-2B | Sentinel-2A |
| Órbita relativa | R037 | R037 |
| Tesela | T29TPJ | T29TPJ |
| Nubes de la escena | 0,0 % | 43,2 % |
| Nubes sobre la zona de interés | ninguna | ninguna |
| Versión de procesamiento | 05.12 | 05.12 |

**Comprobación.** Seis de las siete reglas se cumplen del todo; la cuarta, a medias. Apuntamos una circunstancia, aunque las reglas no la prohíben: las imágenes son de satélites distintos. La altura y el acimut del Sol también están en los metadatos de la tesela: los leeremos cuando abramos los productos.

### Paso 10. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Rules and search — <today's date>
- Copernicus Browser, VISUALISE, Sentinel-2 L2A, calendar with Max. cloud coverage 100 %: days with images over the slope, 3 to 20 April 2026: 6; products by Find products for current view; tile T29TPJ, all R037
- area of interest marked by eye with Draw a line: a frame about 1 km around the burn
- T29TPJ dates and scene clouds: 04-03 0.0 | 04-08 52.9 | 04-10 43.2 | 04-13 84.6 | 04-18 69.4 | 04-20 77.9
- pre-fire: S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ, clear over the area; 2 days 14 h before the first VIIRS fire point
- 2026-04-08 rejected: thin clouds over the north-east of the burn (rule 4)
- post-fire: S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ, clear over the area; more than 3 days after the last VIIRS fire point
- 7 days between the images; same orbit R037; satellites differ (2B, 2A)
- rule 4: true colour checked; SWIR view still to do -> the pair is provisional
```

Guardamos `log.txt`.

## Qué ha salido y qué significa

Tenemos un par de imágenes para el mapa de la zona quemada: el 3 y el 10 de abril de 2026. No lo hemos elegido porque las imágenes sean bonitas, sino porque es el único par que dan las reglas: la imagen despejada más cercana antes del incendio y la primera despejada después.

El par ha salido sólido. Entre las dos imágenes hay solo siete días. En una semana de principios de abril la hierba crece poco, y la diferencia entre las imágenes es casi solo el fuego. Las dos imágenes son de la misma órbita y están procesadas con la misma versión del programa.

Lo que conviene recordar:

- **Los satélites son distintos.** Sentinel-2B y Sentinel-2A llevan sensores iguales por diseño, pero son dos instrumentos. Las reglas no lo prohíben; lo hemos apuntado en la ficha. Cuando midamos sobre el terreno no quemado cuánto se diferencian las imágenes por sí solas, esta diferencia entrará en el ruido medido.
- **El par es provisional.** La regla 4 exige además mirar en el `SWIR`: en color natural, la sombra de una nube sobre la zona quemada, que es oscura, puede confundirse con la propia zona quemada. Si al mirar en el `SWIR` encontramos una nube o una sombra en alguna de las imágenes, volveremos a la lista y tomaremos el siguiente candidato.
- **La lista de candidatos está apuntada.** Los seis días del 3 al 20 de abril están en el diario. Cualquiera puede abrir esas mismas seis imágenes y comprobar si está de acuerdo con nuestra elección.
- **No hemos ido a marzo.** Solo hará falta en un caso: si la mirada en el `SWIR` rechaza la imagen del 3 de abril. Entonces abriremos marzo e iremos desde el incendio hacia atrás de la misma manera.

Y una observación sobre la propia búsqueda: el porcentaje de nubes de la escena nos habría engañado dos veces. Un límite bajo en el calendario habría escondido la imagen del 10 de abril. Y «la menos nublada de las dos» según ese porcentaje no significa nada: el 8 y el 10 de abril se diferencian en diez puntos en la escena, y por completo sobre la ladera.

**Límites del resultado.** Hemos mirado la ladera a ojo, en color natural y en pantalla. El ojo deja pasar la bruma fina y las sombras sobre la zona quemada, que es oscura. El marco de la zona de interés lo hemos dibujado a ojo, con la escala: no es un kilómetro exacto desde el perímetro de la zona quemada. Por eso vendrán dos comprobaciones más: la mirada en el `SWIR` y el mapa de clases de píxeles que llega con la imagen L2A.

## Tres preguntas

1. ¿Por qué las reglas de selección se apuntan antes de buscar, y no después?

   :::{dropdown} Respuesta
   Después de buscar ya hemos visto las imágenes, y es fácil ajustar las reglas a lo que nos ha gustado. Apuntadas de antemano, con fecha, no lo permiten: cualquiera puede comprobar que la elección sale de las reglas, y no las reglas de la elección.
   :::

2. La imagen del 8 de abril está más cerca del incendio, y en ella se ve la zona quemada. ¿Por qué hemos tomado la del 10 de abril?

   :::{dropdown} Respuesta
   El 8 de abril hay nubes finas sobre la parte nordeste de la zona quemada. Debajo, la reflectancia es otra, y el mapa de la zona quemada saldría mal en ese sitio. La regla 2 pide la primera imagen despejada, no simplemente la primera.
   :::

3. ¿Por qué no se pueden elegir las imágenes por el porcentaje de nubes de la ficha?

   :::{dropdown} Respuesta
   Es la proporción de nubes en toda la tesela de 110 × 110 km. El 10 de abril tiene un 43,2 %, y el 20 de abril, un 77,9 %, y sobre nuestra ladera el 10 de abril está despejado, mientras que el 20 de abril hay una nube pequeña. El 8 de abril tiene un 52,9 %, y las nubes están justo sobre la zona quemada. De la ladera, este porcentaje no dice nada.
   :::

## Por qué podemos fiarnos

- **Las reglas están escritas antes de la elección.** En el repositorio del proyecto, el 10 de noviembre de 2026 [1]; en el tuyo, en `log.txt`, en el primer paso de hoy.
- **No se ha saltado ningún día.** El límite de nubosidad del calendario es del 100 %. Entre la imagen del 3 de abril y el incendio no hay otros días con imagen; entre el incendio y la imagen del 10 de abril hay uno, el 8 de abril, y está nombrado junto con el motivo del rechazo.
- **La nubosidad de la escena sale de la ficha del producto**, no de la imagen en pantalla; el 43,2 % de la imagen del 10 de abril coincide con lo que leímos antes.
- **Las horas del incendio salen de una fuente independiente.** Que el 3 de abril la ladera todavía no ardía y el 10 de abril ya no, no lo dicen las imágenes, sino los puntos VIIRS.
- **Lo que ve el ojo lo comprobaremos con números.** Cada producto L2A trae un mapa de clases de píxeles, nubes incluidas. Aprenderemos a leerlo cuando descarguemos las imágenes, y entonces comprobaremos con él lo que hemos visto a ojo.
- **Qué no se ha comprobado.** Las nubes y las sombras en el `SWIR`. Cuánto se diferencian los sensores de los dos satélites en nuestra ladera.

## Dato curioso

Miramos otra vez la última fila de la tabla: 20 de abril, 77,9 % de nubes en la escena. Casi cuatro quintas partes de la tesela bajo las nubes. Y sobre nuestra ladera está casi despejada: una sola nube pequeña en medio de la zona quemada, y la regla 4 ya no la deja pasar. El porcentaje de nubes habla de la escena; de la ladera solo habla la mirada a la propia ladera.

## Trucos de programador

- **El nombre del producto es una ficha en una línea.** Satélite, nivel, hora de la toma, versión de procesamiento, órbita, tesela. Si aprendes a leer el nombre, la mitad de las veces no hace falta abrir nada.
- **Límite de nubosidad, siempre al 100 % si la zona es pequeña.** Filtramos a ojo, no con el deslizador.
- **El calendario es el camino más corto a las fechas.** Muestra todos los días con imagen sobre lo que hay en el mapa, sin una sola condición. La pestaña `SEARCH` con condiciones hace falta cuando el lugar es grande o los años son muchos.
- **Lo rechazado también se apunta.** «8 de abril: nubes finas sobre el nordeste de la zona quemada» vale en el diario tanto como el nombre de la imagen elegida: dentro de un mes es la respuesta a «¿y por qué no la del 8?».
- **`Find products for current view` es el puente entre la imagen y el fichero.** Miramos la imagen, pulsamos el enlace y vemos los nombres y las huellas de los productos justo de ese día.

## Términos nuevos

| Término | Qué es |
|---|---|
| Zona de interés (area of interest, AOI) | lugar en el que se comprueban las reglas: para nosotros, la zona quemada y 1 km alrededor |
| Escena | toda la imagen de una tesela; el porcentaje de nubes de la ficha se refiere a ella |
| Tesela (tile) | cuadrado de 110 × 110 km en el que se distribuyen las imágenes Sentinel-2; la nuestra es `T29TPJ` |
| Producto (product) | una imagen de una tesela con un nivel de procesamiento; tiene su propio nombre y su propia ficha |
| Órbita relativa (relative orbit) | número de la trayectoria por la que el satélite pasa sobre un lugar; la nuestra es `R037` |
| Imagen anterior al incendio, imagen posterior al incendio (pre-fire, post-fire image) | el par de imágenes del que sale el mapa de la zona quemada |
| Ficha de la imagen | fecha y hora, satélite, órbita, tesela, nubes de la escena y de la zona de interés, versión de procesamiento |
| `Max. cloud coverage` | deslizador del calendario: los días con más nubes que el límite se muestran apagados, sin marco |
| `Find products for current view` | enlace bajo la fecha: lista de productos del día elegido sobre lo que hay en el mapa |
| `Draw a line` | botón a la derecha del mapa: una línea por puntos; con él dibujamos el marco de la zona de interés |
| Huella del producto (footprint) | lugar de la Tierra que cubre el producto |
| `PRODUCT INFO` | ventana con la ficha del producto; las nubes de la escena están en la sección `Product`, fila `Cloud cover` |

## Errores posibles

**En el calendario, el 8 o el 10 de abril no tienen marco.** El deslizador `Max. cloud coverage` está por debajo del 100 %. Llévalo a la derecha del todo.

**En el calendario no hay ningún día enmarcado.** En `DATA COLLECTIONS` no está elegido `Sentinel-2 L2A`, o el mapa no está sobre la ladera.

**La línea no se termina: detrás del cursor se arrastra un segmento.** Haz clic en cualquier punto ya puesto de la línea.

**En la lista de productos no hay ninguna fila con `T29TPJ`.** Antes de pulsar el enlace, el mapa estaba apartado de la ladera. Vuelve a la pestaña `VISUALISE`, pon el mapa sobre la ladera y pulsa otra vez `Find products for current view`.

**En el mapa no se ven las huellas de los productos.** El mapa está muy acercado a la ladera, y la huella de una tesela mide cien kilómetros de ancho. Aleja el mapa con la rueda del ratón.

**Después del botón `Visualise`, la imagen solo se ve en una franja estrecha junto al borde sur de la zona quemada.** Se ha abierto el producto de la tesela vecina, `T29TPH`. Abre el producto con `T29TPJ` en el nombre.

## Pruébalo con tus datos

Toma tu incendio. Apunta las reglas en tu diario antes de buscar: las mismas siete u otras, si tu tarea es distinta. Busca en el calendario todos los días con imágenes L2A en las tres semanas anteriores al incendio y en las dos posteriores. Abre los productos de dos o tres días: ¿cuántas teselas y cuántas órbitas hay sobre tu lugar? ¿Qué imágenes anterior y posterior dan las reglas, y cuántos días hay entre ellas? Si son más de dos semanas, apúntalo como punto débil.

## Tres ejercicios

1. Supón que la mirada en el `SWIR` ha encontrado la sombra de una nube en la imagen del 10 de abril. ¿Qué imagen posterior al incendio dan las reglas? Abre en el calendario los días siguientes, uno por uno, y comprueba la zona del marco. ¿Cuántos días habrá entre las imágenes del par y cómo se llama eso en la regla 3?

   :::{dropdown} Respuesta
   El día siguiente es el 13 de abril, y después el 18: los dos días la zona está bajo las nubes. El 20 de abril la escena tiene un 77,9 % de nubes, y una nube pequeña está justo sobre el centro de la zona quemada. La regla 4 no se cumple. Los siguientes días del calendario son el 23 y el 28 de abril, y hay que comprobarlos del mismo modo. Si valiera la imagen del 23 de abril, entre las imágenes habría 20 días: según la regla 3 eso ya no es «bien» (hasta 2 semanas), sino «aceptable» (hasta 6 semanas). Y cualquier par así sería más débil que el nuestro: cuantos más días entre las imágenes, más crece la hierba y más ceniza se lleva la lluvia.
   :::

2. (Sobre el tiempo universal.) En todas las imágenes de nuestra lista, la toma de la franja empieza hacia las 11:21 UTC. ¿Qué hora local es el 10 de abril? ¿Y qué hora sería el 24 de marzo?

   :::{dropdown} Respuesta
   El 10 de abril rige el horario de verano, UTC + 2: las 13:21. El 24 de marzo el horario de verano todavía no había empezado (empezó el 29 de marzo), UTC + 1: las 12:21. En el reloj de la pared, la hora de la toma ha cambiado en una hora, pero a las 11:21 UTC el Sol está donde estaba.
   :::

3. (Sobre los husos UTM.) Lee en el nombre de la tesela `T29TPJ` en qué huso UTM está la imagen. ¿Habrá que reproyectarla al sistema de nuestro proyecto?

   :::{dropdown} Respuesta
   Las dos primeras cifras después de la `T` son el número de zona: 29. El sistema de la imagen es WGS 84 / UTM zone 29N, `EPSG:32629`: el mismo que elegimos para el proyecto precisamente por eso. No hace falta reproyectar.
   :::

## Lo que ya sabemos hacer

- Apuntar las reglas de selección antes de buscar y explicar para qué sirve cada una.
- Encontrar los días con imagen en el calendario de la pestaña `VISUALISE` y pasar de una imagen a sus productos con el enlace `Find products for current view`.
- Leer el nombre de un producto: satélite, nivel, hora, versión de procesamiento, órbita, tesela.
- Encontrar la nubosidad de la escena en la ficha del producto y comprobar a ojo las nubes sobre nuestra zona de interés.
- Elegir el par de imágenes anterior y posterior al incendio según las reglas, y apuntar qué se ha rechazado y por qué.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| las reglas de selección, la lista de seis fechas, el par y las fichas de las imágenes | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [S2]: ESA, Copernicus SentiWiki. Sentinel-2 Products: teselas, niveles, nombres de los productos. <https://sentiwiki.copernicus.eu/web/s2-products> — consultado el 12 de diciembre de 2026.

1. Repositorio del proyecto: reglas de selección de imágenes para el mapa de la zona quemada de 2026, escritas el 10 de noviembre de 2026 (`research/image-selection-criteria.md`). <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/tree/main/research>
2. Copernicus Data Space Ecosystem. Copernicus Browser: documentation (botones a la derecha del mapa, `Find products for current view`, lista de productos). <https://documentation.dataspace.copernicus.eu/Applications/Browser.html> — consultado el 12 de diciembre de 2026.
3. Copernicus Data Space Ecosystem, catálogo de productos: Sentinel-2 L2A, tesela T29TPJ, del 3 al 20 de abril de 2026 (nombres, hora de la toma, nubosidad de la escena). <https://browser.dataspace.copernicus.eu> — obtenido el 12 de diciembre de 2026. Contains modified Copernicus Sentinel data (2026).
4. ESA, Copernicus SentiWiki. Sentinel-2 Mission: dos satélites operativos (2B y 2C) y prolongación del servicio de Sentinel-2A. <https://sentiwiki.copernicus.eu/web/s2-mission> — consultado el 13 de diciembre de 2026.
