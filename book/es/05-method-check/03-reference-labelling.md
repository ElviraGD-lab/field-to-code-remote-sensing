---
title: "Etiquetado de referencia"
---

> **Ruta de la investigación.** Etapa 5 de 8: comprobación del método. La regla con la que aceptaremos el mapa de la zona quemada está apuntada, y los 225 puntos aleatorios para la comprobación están repartidos. Hoy ponemos en esos puntos la verdad: a ojo, con las imágenes, antes de que exista ningún mapa.

## Dónde estamos

Ya decidimos con qué medida aceptaremos el mapa de la zona quemada: la exactitud del usuario y la exactitud del productor para la clase «zona quemada», cada una de al menos el 85 %. Para calcular esos dos números, en cada punto de comprobación hay que conocer la verdad: si aquí ardió o no en abril de 2026. De momento tenemos 225 puntos sin respuesta.

La pregunta de hoy: **¿de dónde sacamos la verdad para la comprobación, y cómo la ponemos para que no se pueda ajustar al mapa?**

## Qué tendremos al final

- La capa `ref_units`: 225 cuadros de 20 × 20 m. Cada cuadro es el píxel que comprobamos. En cada uno, la etiqueta de la primera ronda (`burnt`, `unburnt` o `unclear`) y una línea breve sobre lo que se ve.
- Una anotación en el diario: de qué imágenes sacamos la verdad y qué día empezamos. Está hecha antes de la primera etiqueta.
- La segunda ronda viene después, otro día: los mismos puntos en otro orden y, al final, la etiqueta final de cada punto.

Lo que aprendemos a hacer: etiquetar imágenes con una regla escrita de antemano, a ciegas y en orden aleatorio.

## Preparación

- El proyecto `bustantigo/project_qgis/bustantigo.qgz`, abierto.
- La capa `work/check_points.gpkg`, con los 225 puntos y las columnas `x_px` e `y_px`. La hicimos al repartir la muestra.
- Los productos Sentinel-2 L2A del 3 y del 10 de abril de 2026, en la carpeta `bustantigo/data/s2_2026-11-19/`. Los descargamos cuando vimos qué hay dentro de un producto.
- Tiempo: unos 30 minutos de preparación y alrededor de hora y media para la ronda de etiquetado. Cada 30–40 minutos hacemos una pausa. La vista se cansa, y una vista cansada etiqueta peor. No es una debilidad, es algo que nos pasa a todas las personas.

## Investigación

### Por qué la verdad tiene que ir aparte del mapa

Empecemos con un ejemplo del colegio. Un profesor corrige un examen. Para eso tiene una clave de corrección: las respuestas correctas. La clave de corrección solo sirve si se cumplen dos condiciones.

La primera: la clave es más fiable que las respuestas del alumno. Si la hubiera preparado alguien que sabe del tema menos que el alumno, la corrección no diría nada.

La segunda: la clave está hecha **antes** de que el profesor lea el examen. Si el profesor mira primero la respuesta del alumno y después decide qué es lo correcto, sin querer empezará a darle la razón al alumno.

Con el mapa de la zona quemada pasa lo mismo. Nuestro mapa son las respuestas del alumno. Las etiquetas de los 225 puntos son la clave de corrección. Olofsson y sus coautores lo dicen claramente: la verdad de los puntos de comprobación tiene que ser bastante más exacta que el mapa que comprueba [1]. Y nuestro protocolo exige la segunda condición: las etiquetas se ponen antes de que exista el mapa y sin mirar ningún índice de zona quemada [2]. Por eso hoy no calculamos nada. Solo miramos y apuntamos.

### Qué consideramos zona quemada

La regla está escrita de antemano en el protocolo, palabra por palabra [2]:

- **zona quemada (`burnt`)**: el incendio de abril de 2026 quemó o chamuscó la vegetación en más de la mitad del cuadro de 20 × 20 m;
- **no quemada (`unburnt`)**: vegetación que este incendio no tocó, roca desnuda, caminos, agua, construcciones y tierra que ardió en otra ocasión, pero no en esta;
- **dudoso (`unclear`)**: con las imágenes no se puede decidir.

¿Por qué «más de la mitad»? Un píxel del mapa es un solo número para todo el cuadro de 20 × 20 m. Si ardió exactamente la mitad del cuadro, el mapa puede decir «sí» o «no», y ninguna de las dos respuestas será un error. Hace falta un límite fijado antes de mirar los puntos. Si no, en cada punto dudoso decidiríamos según el humor del día.

¿Cómo se ve «más de la mitad»? Las imágenes con las que etiquetamos tienen un píxel de 10 m. Es decir, en nuestro cuadro de 20 × 20 m caben exactamente cuatro píxeles pequeños, dos por dos. Exactamente, porque las mallas de 10 m y de 20 m de Sentinel-2 empiezan en la misma esquina de la tesela, y nuestros cuadros están medidos desde ese mismo comienzo en pasos de 20 m. Así, la regla se convierte en una cuenta:

- 3 o 4 píxeles pequeños oscuros de 4: zona quemada;
- 0 o 1 de 4: no quemada;
- exactamente 2 de 4: miramos con más atención por dónde pasa el borde de la zona quemada dentro de esos píxeles. Si ni así se puede decidir, dudoso.

La etiqueta «dudoso» no es un fracaso. El protocolo exige calcular la superficie dos veces, una contando los puntos dudosos como zona quemada y otra como no quemada, y publicar los dos números [2]. Un «no lo sé» honesto vale más que una respuesta adivinada.

### De dónde sacamos la verdad

El protocolo fija el orden de las fuentes de referencia, de mejor a peor [2]:

1. la ortofoto PNOA de 2026 (20 cm según la página de estado del PNOA [3]; vuelo sobre Asturias del 5 de julio al 19 de septiembre de 2026);
2. imágenes PlanetScope de abril de 2026 (unos 3 m), si nos dan acceso;
3. las bandas de Sentinel-2 con píxel de 10 m del 3, 8, 10 y 20 de abril, en color natural y en falso color.

Cuanto más arriba en la lista, más pequeño el detalle. En la ortofoto de 20 cm se ve cada mata. En PlanetScope se ven manchas de unos pocos metros. En Sentinel-2 de 10 m, en nuestro cuadro hay solo cuatro píxeles.

Y la regla principal: tomamos **la mejor fuente que haya el día en que empieza el etiquetado**, y apuntamos qué fuente es y qué día [2]. El día de comienzo es el que decide. Después, la fuente ya no cambia.

Qué hay hoy lo comprobaremos nosotros mismos en el primer paso: la ortofoto de 2026, en la página del estado del proyecto PNOA, y el acceso a PlanetScope, en nuestro correo.

### Qué significa esto, con honestidad

Si solo está disponible la tercera fuente, la clave de corrección y las respuestas del alumno vendrán **del mismo satélite**. El mapa de la zona quemada también lo dibujaremos con Sentinel-2, con las mismas dos fechas. Es un punto débil, y el protocolo lo nombró de antemano: cada etiqueta se marca como etiqueta del mismo satélite, y el resultado se llama concordancia con el mismo satélite, no exactitud independiente [2].

¿Por qué sirve de todos modos una comprobación así? Porque nosotros miramos de otra manera que como «mirará» el mapa. El mapa tomará un solo número de dos bandas con píxel de 20 m y lo comparará con un umbral. Nosotros miramos el color en luz visible y en el infrarrojo cercano, con píxel de 10 m, los vecinos, lo que había antes del incendio y después. Es como comprobar una suma con una resta: encontraremos un error en la cuenta, pero no un error en los propios números. Por ejemplo, si en la imagen hay una sombra que tanto a nosotros como al mapa nos parecerá zona quemada, ese error no lo pillaremos. Es el límite de la comprobación, y no lo escondemos.

### Por qué dos rondas

El protocolo exige etiquetar cada punto dos veces, en días distintos y en un orden aleatorio distinto. Donde las dos respuestas no coinciden, se mira por tercera vez. Si ni así se puede decidir, «dudoso» [2].

¿Para qué? Etiqueta una sola persona. No se la puede comparar con otra persona, pero sí consigo misma. Un ejemplo: pesamos un saco dos veces. Si la báscula marca 20 y 23 kg, no podemos fiarnos de ninguno de los dos números. Si marca 20 y 20, la báscula es al menos constante. Pero si de verdad marca bien el peso, así no se sabe. Aquí pasa lo mismo: las dos rondas miden lo constantes que somos, no si tenemos razón [2].

¿Por qué en días distintos? Para que en la segunda ronda no recordemos las respuestas de la primera, sino que decidamos de nuevo.

¿Por qué en orden aleatorio? Por dos razones.

- **El cansancio.** Si vamos por orden —primero todos los puntos de dentro de la zona quemada, luego el borde, luego fuera—, las últimas etiquetas, las más cansadas, le tocarán a un solo estrato. Sus errores serán mayores que los de los demás, y no lo veremos. El orden aleatorio reparte el cansancio por igual.
- **La costumbre.** Después de diez zonas quemadas seguidas, la vista espera la undécima y la «ve» con más facilidad. Cuando los puntos están mezclados, no hay nada que esperar.

El orden lo fijaremos con un número, la semilla (*seed*), como al repartir los puntos: cualquiera que quiera comprobarnos obtendrá el mismo orden.

### Por qué no miramos el perímetro de EFFIS

Los estratos de la muestra —«dentro», «borde», «fuera»— están construidos con el perímetro de EFFIS. Si al etiquetar vemos el perímetro o el nombre del estrato de un punto, la mano tenderá a darle la razón a EFFIS. Entonces nuestras etiquetas acabarán siendo una copia del perímetro de EFFIS, y ya no comprobaríamos el mapa con la verdad, sino con EFFIS. Por eso, al etiquetar, el perímetro y los estratos de la muestra están desactivados, y en la tabla de etiquetado quedan solo el número del punto y su centro.

Del todo a ciegas no se puede: en el borde de la quema los cuadrados están más juntos que dentro y fuera (75 puntos en 182 ha frente a 609 y 1374 ha), y la quema misma se ve en la imagen. Por eso decide solo lo que se ve dentro del marco, no dónde está el cuadrado.

### Qué nos puede engañar

- **La sombra de la ladera.** En falso color es oscura, como la zona quemada. La diferencia es sencilla: la sombra es oscura en las dos fechas, y la zona quemada, solo el 10 de abril. Por eso cada punto lo miramos en las dos fechas.
- **Una zona quemada antigua.** Hay sitios que ardieron antes, por ejemplo junto a La Cebedal. Allí la tierra ya está parda el 3 de abril. No es zona quemada de este incendio: etiqueta `unburnt`.
- **La roca y los caminos.** Dentro de la zona quemada hay afloramientos de roca. En falso color son claros, blancos o azulados, en las dos fechas. Si la roca ocupa más de la mitad del cuadro, `unburnt`.
- **El borde de la zona quemada.** Medio cuadro negro, medio vivo. Aquí contamos los píxeles pequeños y no nos da vergüenza poner `unclear`.
- **Nuestra propia expectativa.** Sabemos que el incendio fue grande. Ese conocimiento no debe decidir por los ojos: decide solo lo que se ve en el cuadro.

### Nuestra elección

Si no hay ortofoto de 2026 ni acceso a PlanetScope, tomamos Sentinel-2 con píxel de 10 m, dos fechas: el 3 de abril (antes del incendio) y el 10 de abril (después). Cada fecha la miramos de dos maneras:

- **color natural**: la imagen ya hecha del producto, `TCI` (*true colour image*): así vería la ladera el ojo;
- **falso color**: las bandas B8, B4 y B3 en las luces roja, verde y azul de la pantalla. Ya vimos esta composición en Copernicus Browser. La vegetación viva se ve roja, porque refleja mucho el infrarrojo cercano; la zona quemada, oscura; la roca y los caminos, claros.

¿Por qué no el 8 y el 20 de abril? Esos días hay nubes sobre parte de nuestra ventana, y el 10 de abril no hay ninguna. Con dos fechas basta para ver el cambio. El protocolo admite esas cuatro fechas, y tomamos dos de ellas.

## Cómo se hace

### Paso 1. Qué fuentes hay hoy

**Para qué.** La regla es la mejor fuente el día de comienzo. Así que primero averiguamos qué hay hoy.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | navegador | dirección <https://pnoa.ign.es/web/portal/pnoa-imagen/estado-del-proyecto> | la página del estado del proyecto PNOA |
| 2 | tabla de vuelos de esa página | fila `AST`, `Asturias`, `2026` | fechas de vuelo 05/07/2026–19/09/2026; en las columnas de productos, un icono que la leyenda de la página explica como «Producción en espera» |
| 3 | tabla de ortofotos de la misma página | filas de Asturias | la fila `AST`, `Asturias`, `2026`, si aparece, sin √ en la columna `Mosaico Máxima Actualidad`: la ortofoto no está publicada (el 20.12.2026 la última fila era la de 2023; el 22.12.2026 apareció la de 2026, sin √) |
| 4 | nuestro correo | un mensaje de Planet sobre el acceso por el programa Education and Research | si no hay mensaje con el acceso, PlanetScope no está disponible |

**Comprobación.** No hay ortofoto de 2026, y PlanetScope no está disponible. Así que hoy la mejor fuente es la tercera: Sentinel-2 con píxel de 10 m. Si ya tienen acceso a PlanetScope, la fuente es la segunda, y a partir de aquí toman las imágenes de ella.

### Paso 2. Apuntamos la decisión antes de la primera etiqueta

**Para qué.** La fecha de la anotación demuestra el orden: primero decidimos de dónde sacamos la verdad, y después empezamos a etiquetar. Si lo apuntamos más tarde, nadie podrá comprobar que no elegimos la fuente mirando las etiquetas.

Abrimos `bustantigo/log.txt` y añadimos al final, con la fecha de hoy:

```
## Reference labelling — <date>
- source (validation protocol, section 4, item 3): Sentinel-2 L2A 10 m, 3 and 10 April 2026; true colour (TCI) and false colour (B8, B4, B3)
- PNOA 2026 orthophoto: not published (PNOA status page, checked <date>); PlanetScope: no access
- every label flagged: same sensor as the map
- labelling started <date>; no burn index or burn map of 2026 exists
- units: the 20 m pixels of the 225 sample points; EFFIS outline and strata hidden; random order, seed 20261220 + unit id
```

En la investigación de verdad, esa misma anotación va, a la misma hora, al fichero de decisiones del proyecto y a su historial de versiones. La fecha del commit es la prueba del orden.

### Paso 3. Las imágenes del 3 y el 10 de abril en QGIS

**Para qué.** Para etiquetar, necesitamos las dos fechas en un mismo proyecto, en la misma malla.

Cada producto Sentinel-2 tiene sus metadatos, el fichero `MTD_MSIL2A.xml`. Los leímos cuando vimos qué sabe la imagen de sí misma. QGIS sabe abrir el producto entero a través de esos metadatos: encuentra él solo las bandas y propone elegir un grupo según el tamaño del píxel.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | Finder (en Windows, el Explorador de archivos; en Linux, el gestor de archivos) | carpeta `bustantigo/data/s2_2026-11-19/S2B_MSIL2A_20260403T112109_N0512_R037_T29TPJ_20260403T153931.SAFE/` | dentro, el fichero `MTD_MSIL2A.xml` |
| 2 | arrastrar `MTD_MSIL2A.xml` al mapa de QGIS | — | la ventana `Select Items to Add`, con la lista de partes del producto |
| 3 | ventana `Select Items to Add` | marcar `True color image, UTM 29N` y `Bands B2, B3, B4, B8, AOT, WVP with 10m resolution, UTM 29N` → `Add Layers` | dos capas nuevas |
| 4 | botón derecho en la capa de `True color` | `Rename Layer` → `s2_0403_tci` | |
| 5 | botón derecho en la capa de `10m resolution` | `Rename Layer` → `s2_0403_10m` | |
| 6 | lo mismo con la carpeta `S2A_MSIL2A_20260410T112131_N0512_R037_T29TPJ_20260410T195511.SAFE/` | nombres `s2_0410_tci` y `s2_0410_10m` | cuatro capas de imágenes |

**Comprobación.** Activamos `s2_0410_tci` y desactivamos `s2_0403_tci`: en medio de la ladera hay una gran mancha entre negra y parda. Activamos `s2_0403_tci`: en el mismo sitio, la ladera parda y verde, sin mancha.

### Paso 4. Falso color con el mismo contraste en las dos fechas

**Para qué.** La capa `s2_0403_10m` guarda cuatro bandas. Le diremos nosotros a QGIS qué banda va a cada luz de la pantalla, y fijaremos los mismos límites de brillo para las dos fechas.

¿Por qué los mismos? Normalmente, QGIS estira cada imagen a su manera: lo más oscuro de la imagen lo pone en negro, y lo más claro, en blanco. Así, la misma ladera puede verse de distinto color en las dos fechas solo porque en la otra imagen los píxeles más oscuros y más claros eran otros. Si fijamos los mismos límites, un color significará la misma reflectancia en las dos fechas.

De dónde salen los números. Recordamos la regla de los metadatos de la imagen: número del fichero = (reflectancia + 0,1) × 10 000. Es decir:

- el número 1000 es una reflectancia de (1000 / 10 000) − 0,1 = 0;
- el número 2500 es 0,25 − 0,1 = 0,15;
- el número 5000 es 0,5 − 0,1 = 0,4.

Cuando miramos el espectro de un punto antes y después del incendio, la ladera viva del 3 de abril reflejaba en el infrarrojo cercano (banda B8A, vecina de B8) 0,22–0,24. El límite superior de 0,4 deja margen para las matas más brillantes; el rojo y el verde reflejan bastante menos. Por eso, para B8 tomamos los límites 0–0,4 (números 1000–5000), y para B4 y B3, 0–0,15 (números 1000–2500).

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | doble clic en `s2_0403_10m` | pestaña `Symbology` | |
| 2 | `Render type` | `Multiband color` | tres filas: `Red band`, `Green band`, `Blue band` |
| 3 | `Red band` | banda `Band 4` (`B8, central wavelength 842 nm`); `Min` `1000`, `Max` `5000` | |
| 4 | `Green band` | banda `Band 1` (`B4, central wavelength 665 nm`); `Min` `1000`, `Max` `2500` | |
| 5 | `Blue band` | banda `Band 2` (`B3, central wavelength 560 nm`); `Min` `1000`, `Max` `2500` | |
| 6 | `OK` | — | la ladera, rojo parduzca |
| 7 | botón derecho en `s2_0403_10m` | `Styles` → `Copy Style` | |
| 8 | botón derecho en `s2_0410_10m` | `Styles` → `Paste Style` | las mismas bandas y límites en la segunda imagen |

![Figura 1. Ventana Layer Properties de la capa s2_0403_10m, pestaña Symbology: Multiband color; Red band, Band 4 (B8), Min 1000, Max 5000; Green band, Band 1 (B4), y Blue band, Band 2 (B3), Min 1000, Max 2500](../../images/ch05-03-false-colour-settings.jpg)

*Figura 1. Falso color con los mismos límites de brillo. Captura de pantalla de la autora, QGIS.*

**Comprobación.** Activamos `s2_0410_10m`: la zona quemada es una gran mancha oscura, casi negra con algo de verde; alrededor, la ladera viva, rojo parduzca. Activamos `s2_0403_10m`: en el sitio de la mancha, la misma ladera rojo parduzca. Las franjas claras azuladas están en las dos fechas: son roca y canchales, el fuego no tiene nada que ver.

### Paso 5. Los cuadros de los píxeles que comprobamos

**Para qué.** No comprobamos un punto, sino el píxel de 20 × 20 m en el que está. Los centros de esos píxeles ya los calculamos: las columnas `x_px` e `y_px`. Ahora dibujamos los propios cuadros, para que la vista vea dónde acaba el píxel que comprobamos.

¿Cómo se pasa del centro al cuadro? Desmontamos la expresión por partes, de dentro hacia fuera:

1. `make_point("x_px", "y_px")`: el punto en el centro del píxel. No el punto aleatorio de la muestra, sino justo el centro de su píxel.
2. `buffer(…, 10)`: un círculo de 10 m de radio alrededor de ese punto.
3. `bounds(…)`: el rectángulo más pequeño en el que cabe el círculo. Para un círculo de 10 m de radio, es un cuadrado de 20 m de lado: 10 m desde el centro hacia la izquierda, la derecha, arriba y abajo. Exactamente nuestro píxel.

Lo comprobamos a mano con el primer punto. El centro: `689010`, `4803690`. El cuadro: en x, de 689010 − 10 = 689000 a 689010 + 10 = 689020; en y, de 4803680 a 4803700. El borde 689000 está en la malla: desde el comienzo de la malla, 686000, hasta él hay 3000 m, exactamente 150 píxeles de 20 m.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, búsqueda | `geometry by expression` → en el grupo `Vector geometry`, doble clic en `Geometry by expression` | la ventana de la herramienta |
| 2 | `Input layer` | `check_points` | |
| 3 | `Output geometry type` | `Polygon` | |
| 4 | `Geometry expression` | `bounds(buffer(make_point("x_px", "y_px"), 10))` | |
| 5 | `Modified geometry` → `…` → `Save to File…` | carpeta `bustantigo/work/`, nombre `ref_units`, tipo `GPKG files (*.gpkg)` | |
| 6 | `Run` | — | la capa `ref_units`, 225 objetos |
| 7 | botón derecho en `ref_units` | `Open Attribute Table` → `Open Field Calculator`; sin marcar nada, en el cuadro de la expresión, `$area` | `Preview`: `400` |
| 8 | `Cancel`; doble clic en `ref_units` → `Symbology` | en `Favorites`, clic en `outline blue`; en la fila `Simple Line`: `Stroke color`, amarillo; `Stroke width`, `0.6` | cuadros amarillos sin relleno, con la imagen visible dentro |

**Comprobación.** `Preview` ha mostrado 400: 20 × 20 = 400 m²; cada cuadro es exactamente un píxel. Si acercamos un cuadro sobre la imagen `s2_0410_10m`, dentro se ven exactamente cuatro píxeles pequeños, dos por dos, y sus bordes coinciden con los del cuadro (figura 2).

![Figura 2. Un cuadro amarillo de 20 × 20 m sobre el falso color del 10 de abril, a una escala de 1:400 más o menos: dentro, exactamente cuatro píxeles de 10 m, dos por dos](../../images/ch05-03-four-pixels.jpg)

*Figura 2. El píxel de 20 m que comprobamos y los cuatro píxeles de 10 m que hay dentro. Captura de pantalla de la autora, QGIS. Contains modified Copernicus Sentinel data (2026).*

### Paso 6. La tabla de etiquetado a ciegas

**Para qué.** En la tabla no puede haber nada que sople la respuesta: ni el nombre del estrato de la muestra ni el perímetro de EFFIS. En cambio, tiene que tener columnas para las respuestas y un orden aleatorio.

Primero desactivamos en el panel de capas todo lo relacionado con EFFIS y con la muestra: `effis_294223`, `check_area_1km`, `strat_inside`, `strat_edge`, `strat_outside`, `check_points`, `map_wide`, `map_narrow`. Quedan activadas las cuatro imágenes y `ref_units`.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | botón derecho en `ref_units` | `Open Attribute Table`; menú `Layer` → `Toggle Editing` | modo de edición |
| 2 | botón `Delete field` de la barra de la tabla | marcar `rand_point_id`, `layer`, `path` → `OK` | quedan `fid`, `x_px`, `y_px` |
| 3 | `Open Field Calculator` | `Create a new field`; nombre `order_1`; tipo `Integer (32 bit)`; expresión `rand(1, 1000000, 20261220 + $id)` | `Preview`: un número entero |
| 4 | `OK` | — | la columna `order_1` |
| 5 | `Open Field Calculator` | `Create a new field`; nombre `label_1`; tipo `Text (string)`; expresión `NULL` | |
| 6 | `OK` y después, igual | la columna `note_1` (`Text (string)`, `NULL`) y la columna `comment_1` (`Text (string)`, `NULL`) | tres columnas vacías para las respuestas |
| 7 | botón `Save edits` de la barra de la tabla | — | la edición, escrita en el fichero |

¿Qué hace `rand(1, 1000000, 20261220 + $id)`? `$id` es el número del punto, del 1 al 225. Le sumamos 20261220 y obtenemos para cada punto su propia semilla (*seed*). Con ella, la función `rand` da un número entero aleatorio del 1 al 1 000 000. Con la misma semilla, el número es siempre el mismo. Si ordenamos los puntos por ese número, obtenemos un orden aleatorio que cualquiera puede repetir.

Ahora hacemos que la respuesta se elija de una lista en lugar de escribirse: así no habrá erratas como `brunt`. Para eso, en QGIS cada campo tiene el ajuste `Value Map`: escribimos de antemano la lista de respuestas permitidas, y en la celda de la tabla aparece una lista desplegable.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | doble clic en `ref_units` | la ventana `Layer Properties - ref_units` |
| 2 | columna izquierda de la ventana | clic en `Attributes Form` | título de la ventana, `Layer Properties - ref_units — Attributes Form` |
| 3 | parte central de la ventana | buscar la lista `Available Widgets` y, en ella, la carpeta `Fields` | los campos `fid`, `x_px`, `y_px`, `order_1`, `label_1`, `note_1`, `comment_1`; la parte derecha de la ventana, vacía |
| 4 | `Fields` | clic en `label_1` | a la derecha, el grupo `General` y, debajo, `Widget Type` con la lista `Text Edit` |
| 5 | lista `Text Edit` | elegir `Value Map` | una tabla `Value` (lo que se escribirá en el fichero) y `Description` (lo que vemos en la lista) con una fila vacía; los botones `Load Data from Layer`, `Load Data from CSV File`, `Add "NULL" value` y `Remove Selected` no se pulsan |
| 6 | celda vacía de `Value` | doble clic, escribir `burnt`, tecla `Tab` | el cursor, en `Description` de la misma fila |
| 7 | `Description` | escribir `burnt`, tecla `Enter` | debajo, una fila vacía nueva |
| 8 | fila nueva | `Value`, `unburnt`; `Tab`; `Description`, `unburnt`; `Enter` | |
| 9 | fila nueva | `Value`, `unclear`; `Tab`; `Description`, `unclear`; `Enter` | tres filas rellenas y una vacía |
| 10 | tabla `Value Map` | revisar las letras; una errata se corrige con doble clic; una fila sobrante, con un clic y `Remove Selected` | exactamente `burnt`, `unburnt`, `unclear` |
| 11 | parte de abajo de la ventana | `Apply` | la ventana sigue abierta |
| 12 | `Fields` | clic en `note_1` | |
| 13 | `Widget Type` | elegir `Value Map` | una tabla vacía |
| 14 | tabla | las siete filas de la lista de abajo; en cada una, `Value` y `Description` iguales: doble clic, el texto, `Tab`, el mismo texto, `Enter` | siete filas rellenas y una vacía |
| 15 | parte de abajo de la ventana | `Apply` | |
| 16 | `comment_1` | no tocar: se queda en `Text Edit`; ahí escribimos a mano si hace falta | |
| 17 | parte de abajo de la ventana | `OK` | la ventana `Layer Properties` se ha cerrado |

Las siete filas de `note_1`, una por fila de la tabla:

```
charred on most of the unit
charred on half or less
no change between dates
rock or road
dark on both dates (shadow or old burn)
edge, cannot decide
other, see comment
```

**Comprobación.**

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 18 | menú `Layer` | mirar `Toggle Editing` | está marcado (si no, hacer clic) |
| 19 | cualquier celda de `label_1` | clic | la flecha de la lista; en la lista, `burnt`, `unburnt`, `unclear` |
| 20 | | tecla `Esc` | no se ha elegido nada |
| 21 | cualquier celda de `note_1` | clic | en la lista, siete filas |
| 22 | | tecla `Esc` | |
| 23 | tabla | cerrarla y volver a abrirla: botón derecho en `ref_units` → `Open Attribute Table` | las columnas `order_1`, `label_1`, `note_1`, `comment_1` siguen ahí |

### Paso 7. Preparamos el puesto de trabajo

**Para qué.** La tabla y el mapa tienen que verse a la vez, el mapa tiene que ir solo al punto siguiente, y el cuadro seleccionado no debe rellenarse.

Cuando seleccionamos una fila en la tabla, QGIS dibuja el objeto seleccionado con relleno amarillo. Nuestro cuadro se rellenaría entero, y los cuatro píxeles pequeños de debajo dejarían de verse. Por eso le decimos a QGIS que dibuje el cuadro seleccionado solo con un contorno rojo.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | doble clic en `ref_units` | la ventana `Layer Properties - ref_units` |
| 2 | columna izquierda | clic en `Rendering` | |
| 3 | grupo `Selections` | elegir `Override symbol for selected features` (de las tres: `Use default selection color`, `Override color for selected features`, `Override symbol for selected features`) | al lado se activa un botón con una muestra del símbolo |
| 4 | botón con la muestra del símbolo | clic | la ventana de elección del símbolo |
| 5 | lista `Favorites` | clic en `outline red`; en la fila `Simple Line`, `Stroke width` `0.8` | |
| 6 | ventana del símbolo y después `Layer Properties` | `OK` y después `OK` | las ventanas se han cerrado |
| 7 | panel `Layers` | si la tabla está cerrada: botón derecho en `ref_units` → `Open Attribute Table` | la tabla de `ref_units` |
| 8 | barra de botones de la tabla | `Dock Attribute Table` (el nombre aparece al pasar el ratón) | la tabla se coloca abajo en la ventana principal, debajo del mapa |
| 9 | encabezado `order_1` | un clic | una flechita; los números, de menor a mayor: es nuestro orden aleatorio |
| 10 | campo `Scale` de la barra de estado de abajo | borrar el número, escribir `1:2500`, `Enter` | |
| 11 | panel `Layers` | activadas solo `ref_units` (la de más arriba; si está más abajo, arrastrarla arriba), `s2_0410_10m`, `s2_0403_10m`, `s2_0410_tci` y `s2_0403_tci`; de las imágenes, arriba `s2_0410_10m` | los cuadros se dibujan encima de las imágenes |

A escala 1:2500, un cuadro de 20 m mide 8 mm en la pantalla, y los cuatro píxeles pequeños se ven bien. Si hace falta entender qué hay alrededor (el borde de la zona quemada, una sombra, un camino), escribimos `1:10000` en el campo `Scale`, miramos y volvemos a `1:2500`.

### Paso 8. Etiquetamos un punto

**Para qué.** Este es el etiquetado en sí. Para cada punto, las mismas acciones, en orden, sin saltarse ninguna. Empezamos por la primera fila de la tabla.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | tabla, número gris de la fila, a la izquierda | clic | la fila resaltada; el cuadro, en el mapa, con contorno rojo |
| 2 | barra de botones de la tabla | `Pan map to the selected rows` | el cuadro en el centro del mapa, escala 1:2500 |
| 3 | mapa, con `s2_0410_10m` arriba | contar los píxeles pequeños oscuros, casi negros, dentro del contorno | un número del 0 al 4 |
| 4 | panel `Layers` | desmarcar `s2_0410_10m` | se ve `s2_0403_10m`: si lo oscuro ya era oscuro antes del incendio; si es así, sombra o zona quemada antigua |
| 5 | si el color es dudoso: panel `Layers` | desmarcar `s2_0403_10m` | se ve `s2_0410_tci`; el carbón, negro parduzco |
| 6 | panel `Layers` | desmarcar `s2_0410_tci` | se ve `s2_0403_tci` |
| 7 | panel `Layers` | volver a marcar `s2_0410_tci`, `s2_0403_10m` y `s2_0410_10m` | arriba, otra vez `s2_0410_10m` |
| 8 | celda `label_1` de esta fila | clic y elegir la respuesta según la tabla de abajo | |
| 9 | celda `note_1` de esta fila | clic y elegir una línea | |
| 10 | celda `comment_1` | solo si hemos elegido `other, see comment`: doble clic, unas palabras en inglés, `Enter` | |
| 11 | tabla | el número de la fila siguiente, y otra vez desde el punto 2 | |

En las figuras 3 y 4 está el mismo punto en las dos fechas. El 10 de abril, los cuatro píxeles pequeños dentro del contorno rojo son oscuros, casi negros con algo de verde; el 3 de abril, en el mismo sitio, había una ladera viva rojo parduzca. Es `burnt`.

![Figura 3. El cuadro de un punto con contorno rojo sobre el falso color del 10 de abril: los cuatro píxeles son oscuros; abajo, la tabla ref_units con la fila seleccionada](../../images/ch05-03-unit-after.jpg)

*Figura 3. Un punto después del incendio, el 10 de abril. Captura de pantalla de la autora, QGIS. Contains modified Copernicus Sentinel data (2026).*

![Figura 4. El mismo cuadro sobre el falso color del 3 de abril: una ladera viva rojo parduzca](../../images/ch05-03-unit-before.jpg)

*Figura 4. El mismo punto antes del incendio, el 3 de abril. Captura de pantalla de la autora, QGIS. Contains modified Copernicus Sentinel data (2026).*

Cómo elegir la respuesta:

| Qué se ve | `label_1` | `note_1` |
|---|---|---|
| 3 o 4 píxeles pequeños oscuros el 10 de abril, que el 3 de abril estaban vivos (rojos) | `burnt` | `charred on most of the unit` |
| 1 de 4 oscuro y el resto vivo en las dos fechas; o 2 de 4, y se ve que lo quemado ocupa la mitad del cuadrado o menos | `unburnt` | `charred on half or less` |
| 2 de 4, y se ve que lo quemado ocupa más de la mitad del cuadrado | `burnt` | `charred on most of the unit` |
| nada ha cambiado entre las fechas | `unburnt` | `no change between dates` |
| roca clara o un camino en las dos fechas | `unburnt` | `rock or road` |
| oscuro en las dos fechas | `unburnt` | `dark on both dates (shadow or old burn)` |
| no se puede decidir (2 de 4 en el borde de la quema; roca o sombra mezcladas con lo quemado) | `unclear` | la línea que mejor describe el cuadrado; en el borde de la quema, `edge, cannot decide` |

Cada 25 puntos pulsamos el botón `Save edits` de la barra de la tabla (o `Cmd + S`; en Windows y Linux, `Ctrl + S`). Cada 30–40 minutos, una pausa, aunque no estemos cansados.

### Paso 9. Comprobamos que está todo etiquetado

**Para qué.** Un punto saltado es un agujero en la muestra. Hay que encontrarlo hoy.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | barra de botones de la tabla | `Save edits` | |
| 2 | menú `Layer` | `Toggle Editing` | la marca se ha quitado: modo de edición desactivado |
| 3 | barra de botones de la tabla | `Open Field Calculator` | la ventana de la calculadora |
| 4 | ventana | **no** marcar `Create a new field` ni `Update existing field`: solo contamos | |
| 5 | cuadro grande de la expresión, a la izquierda | `count("label_1")` | `Preview`: `225` |
| 6 | cuadro de la expresión | `count("fid", filter:="label_1" = 'burnt')` | el número de puntos con zona quemada: apuntarlo en un papel |
| 7 | cuadro de la expresión | `count("fid", filter:="label_1" = 'unburnt')` | un número: apuntarlo |
| 8 | cuadro de la expresión | `count("fid", filter:="label_1" = 'unclear')` | un número: apuntarlo; los tres números suman 225 |
| 9 | ventana | `Cancel` | |

¿Qué hace `count("label_1")`? Cuenta solo las celdas rellenas de la columna. Si ha dado menos de 225, falta alguna etiqueta: hacemos clic en el encabezado `label_1`, y las filas vacías se juntarán arriba o abajo de la tabla.

**Comprobación.** Cerramos la tabla y la volvemos a abrir: las etiquetas siguen ahí.

### Paso 10. Lo apuntamos

Añadimos en `log.txt`, debajo de la anotación del paso 2, la fecha y los tres números del paso 9:

```
- round 1 (<date>): 225 of 225 units labelled; burnt …, unburnt …, unclear …
- file: work/ref_units.gpkg (fields order_1, label_1, note_1, comment_1)
```

## Qué ha salido y qué significa

Cada uno de los 225 puntos de comprobación tiene ya una etiqueta, puesta antes de cualquier mapa y de cualquier índice, a ciegas y en orden aleatorio. Después, otro día, etiquetaremos los mismos puntos por segunda vez, en otro orden, obtendremos la etiqueta final de cada punto y sabremos lo constante que es nuestro etiquetado.

Qué significa esto para la investigación. Cuando existan los mapas dNBR y RBR, los compararemos con estas etiquetas y calcularemos la exactitud del usuario y la del productor para la clase «zona quemada». De esos dos números depende que aceptemos el método cuyo principio se usará para el calendario del fuego.

Límites. Las etiquetas están puestas con el mismo satélite con el que se dibujará el mapa. Es decir, mediremos la concordancia del mapa con una vista atenta sobre las mismas imágenes, no una exactitud independiente. Así lo escribiremos junto a cada número.

## Tres preguntas

1. ¿Por qué no se pueden poner las etiquetas después de que exista el mapa de la zona quemada?

   :::{dropdown} Respuesta
   Al ver el mapa, empezaríamos sin querer a darle la razón en los sitios dudosos, como un profesor que mira la respuesta del alumno antes que la clave de corrección. Entonces la comprobación daría una exactitud más alta que la real.
   :::

2. Un punto es oscuro el 3 y el 10 de abril. ¿Qué etiqueta lleva, y por qué?

   :::{dropdown} Respuesta
   `unburnt`. Lo oscuro antes del incendio es la sombra de la ladera o una zona quemada antigua. El incendio de abril de 2026 no cambió nada aquí, y solo llamamos zona quemada a lo que quemó este incendio.
   :::

3. ¿Para qué una segunda ronda, si la primera ya se ha hecho con cuidado?

   :::{dropdown} Respuesta
   Etiqueta una sola persona, y solo se la puede comprobar consigo misma. La segunda ronda, otro día y en otro orden, muestra lo constantes que son nuestras decisiones. Donde las rondas no coinciden, el punto es dudoso, y lo miramos otra vez.
   :::

## Por qué podemos fiarnos

- **El orden está apuntado antes de las etiquetas.** La fuente, la fecha y la regla están en el diario antes de la primera etiqueta.
- **La regla de «zona quemada» está escrita de antemano en el protocolo**, y la hemos traducido a la cuenta de cuatro píxeles pequeños.
- **A ciegas y mezclado.** El perímetro de EFFIS y los estratos de la muestra están desactivados; el orden es aleatorio y repetible.
- **Comprobaciones sobre la marcha.** La superficie de cada cuadro es de 400 m²; en cada cuadro hay exactamente cuatro píxeles de 10 m; los 225 puntos están etiquetados; después de editar, la tabla se ha cerrado y se ha vuelto a abrir.
- **Qué no se ha comprobado.** Si las etiquetas son correctas. Ese es justamente el límite: la verdad sale del mismo satélite que el mapa.

## Dato curioso

Olofsson y sus coautores dividen la comprobación de un mapa en tres partes: cómo elegir los puntos, cómo poner en ellos la verdad y cómo calcular después [1]. A la segunda parte la llaman *response design*, el «diseño de la respuesta». El diseño de la muestra lo hicimos la otra vez; el diseño de la respuesta, hoy, y calcularemos cuando exista el mapa.

## Trucos de programador

- **`Copy Style` y `Paste Style`** pasan todos los ajustes de visualización de una capa a otra en un solo gesto.
- **`Value Map`** convierte la escritura de un texto en una elección de una lista: las erratas se vuelven imposibles.
- **`Pan map to the selected rows`** lleva el mapa a la fila seleccionada sin cambiar la escala. Su vecino, `Zoom map to the selected rows`, acerca tanto que el cuadro llena toda la pantalla: para etiquetar, es demasiado cerca.

## Términos nuevos

| Término | Qué es |
|---|---|
| etiquetado de referencia (reference labels) | la verdad en los puntos de comprobación, con la que se mide la exactitud del mapa |
| clave de corrección del etiquetado | la regla con la que se pone cada etiqueta; aquí, la regla del protocolo y la cuenta de cuatro píxeles [NOTA: en el texto, la «clave de corrección» son las propias etiquetas (las respuestas correctas del profesor), y en esta tabla es la regla con la que se ponen; conviene elegir uno de los dos sentidos] |
| fuente de referencia (reference source) | las imágenes con las que se ponen las etiquetas |
| concordancia con el mismo satélite | la exactitud medida con etiquetas del mismo satélite que el mapa; dice menos que una exactitud independiente |
| concordancia consigo mismo (intra-rater agreement) | la coincidencia de las etiquetas de una misma persona en dos días distintos; habla de constancia, no de acierto, y suele ser más alta que la concordancia entre personas distintas (inter-rater agreement) |
| `Value Map` | ajuste de un campo en QGIS: el valor se elige de una lista dada |
| *response design* | en Olofsson y sus coautores, el plan de cómo poner la verdad en los puntos de comprobación |

## Errores posibles

- **En la ventana `Select Items to Add` no está la fila `10m resolution`.** No han arrastrado `MTD_MSIL2A.xml`, sino otro fichero. Hacen falta los metadatos de la raíz de la carpeta `.SAFE`, no un fichero de la carpeta `GRANULE`.
- **La imagen en falso color sale toda gris o toda roja.** Se han confundido las bandas. `Red band`, `Band 4` (B8); `Green band`, `Band 1` (B4); `Blue band`, `Band 2` (B3).
- **Los cuadros no coinciden con los píxeles de la imagen.** En `Geometry by expression` pone `$x` y `$y` en lugar de `"x_px"` y `"y_px"`: el cuadro se ha construido alrededor del punto aleatorio, y no del centro del píxel.
- **En la celda `label_1` no se puede elegir de la lista.** No está activado el modo de edición (`Toggle Editing`), o `Value Map` está configurado para otro campo.
- **Al cerrar la tabla, las etiquetas han desaparecido.** No se ha pulsado el botón `Save edits`. Activen la edición, recuperen las etiquetas y guarden.
- **En la tabla se ve la columna `layer`.** No se ha borrado de `ref_units`. Bórrenla antes de etiquetar: al etiquetar no se puede ver el nombre del estrato de la muestra.

## Ejercicio

Para su incendio, repartan unas decenas de puntos aleatorios alrededor de la zona quemada y etiquétenlos igual: la regla de «más de la mitad», dos fechas, color natural y falso color, el perímetro de la base ya hecha desactivado y orden aleatorio. Un día después, etiqueten los mismos puntos otra vez, en otro orden.

:::{dropdown} Respuesta
La señal de que ha salido bien es que cada punto tiene dos etiquetas y una final, y que está calculada la proporción de coincidencias de las dos rondas. Si los desacuerdos no están en el borde de la quema sino en su centro o lejos de ella, relean su regla.
:::

## Lo que ya sabemos hacer

- Elegir la fuente de referencia según el orden escrito y apuntar la elección antes de la primera etiqueta.
- Abrir en QGIS el producto Sentinel-2 entero a través de sus metadatos y construir el falso color con el mismo contraste en las dos fechas.
- Construir los cuadros de los píxeles que se comprueban a partir de sus centros.
- Etiquetar a ciegas, en un orden aleatorio repetible, eligiendo de una lista.
- Medir lo constante que es nuestro etiquetado con dos rondas.

## Qué hemos guardado

- `bustantigo/work/ref_units.gpkg`: 225 cuadros con las etiquetas de la primera ronda;
- `bustantigo/log.txt`: la anotación sobre la fuente y sobre la primera ronda.

## Fuentes

Lectura de apoyo: QGIS Documentation. User Manual, Working with the Attribute Table; The Vector Properties Dialog → Attributes Form → Value Map. <https://docs.qgis.org/latest/en/docs/user_manual/working_with_vector/attribute_table.html> — consultado el 20 de diciembre de 2026.

1. Olofsson P. et al. 2014. Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148: 42–57. DOI 10.1016/j.rse.2014.02.015. Manuscrito abierto: <https://nottingham-repository.worktribe.com/output/728216>
2. Repositorio del proyecto: protocolo de comprobación del mapa de la zona quemada, `research/validation-protocol.md`, apartados 2, 4, 5 y 7.
3. Instituto Geográfico Nacional. PNOA: estado del proyecto. <https://pnoa.ign.es/web/portal/pnoa-imagen/estado-del-proyecto> — consultado el 20 de diciembre de 2026.
4. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tesela T29TPJ: productos del 3 de abril de 2026 (Sentinel-2B) y del 10 de abril de 2026 (Sentinel-2A). Contains modified Copernicus Sentinel data (2026).
