---
title: "4.2 El color en la pantalla"
---

> **Ruta de la investigación.** Etapa 4 de 8: imágenes comparables. La pareja de imágenes está elegida. Hoy aprendemos a ver la zona quemada a ojo con distintas combinaciones de bandas. El ojo hará falta para la comprobación: la verdad para el mapa de la zona quemada la etiquetaremos nosotros sobre las imágenes.

## Dónde estamos

Tenemos un par de imágenes para el mapa de la zona quemada: el 3 y el 10 de abril de 2026. De momento es provisional. La regla 4 pide mirar la zona de interés a ojo dos veces: en color natural y en el `SWIR`. La primera mirada ya la hicimos; la segunda la dejamos para más adelante. Y no por casualidad: antes de mirar en el `SWIR`, hay que entender qué vamos a ver ahí. Una imagen L2A guarda la ladera en doce bandas, y la pantalla solo tiene tres colores. Alguien decide qué banda se muestra con qué color, y de esa decisión depende que veamos la zona quemada o que se nos pase. La pregunta de hoy: ¿cómo se convierten las bandas de una imagen en los colores de la pantalla, y cómo se distingue por el color una zona quemada de una sombra o de una nube?

## Qué tendremos al final

- Una composición de bandas propia, montada a mano, y la idea clara de que cualquier capa ya hecha son tres bandas y una regla de brillo.
- Los números que hay detrás del color: por qué en el `SWIR` la zona quemada se ve pardo rojiza y la ladera viva, verde.
- Una forma de distinguir la zona quemada de la sombra de una nube: por el color, no por lo oscura que sea.
- La regla 4 comprobada del todo: el par del 3 y el 10 de abril, definitivo, con su anotación en `log.txt`.

## Preparación

- Un navegador y la cuenta de Copernicus Data Space.
- El marco de la zona de interés alrededor de la zona quemada que dibujamos al elegir las imágenes. Si ya no está en el mapa, lo dibujaremos de nuevo en el primer paso.
- El fichero `bustantigo/log.txt`.

## Investigación

**Para qué lo necesita el proyecto.** Todo lo que calculemos a partir de ahora —índices, diferencias, el umbral, el mapa de la zona quemada— lo comprobaremos a ojo sobre estas mismas imágenes. El ojo solo sirve si sabemos qué estamos mirando. Y la regla 4 está esperando la mirada en el `SWIR`: sin ella, el par no es definitivo.

**Qué se sabe.**

*Cómo hace el color la pantalla.* Cada punto de la pantalla son tres luces diminutas: una roja, una verde y una azul. El brillo de cada una se indica con un número de 0 a 255. Si las tres están a 0, el punto es negro. Si las tres están a 255, es blanco. Si las tres son iguales, es gris. Si la roja brilla más que las otras, el punto sale rojizo. Cualquier color de la pantalla son tres números.

*Cómo una imagen se convierte en color.* Un producto L2A de Sentinel-2 tiene doce bandas (la banda B10 no está en él), y la pantalla, tres luces. Así que hay que elegir tres bandas y decidir cuál encenderá la luz roja, cuál la verde y cuál la azul. Esa elección se llama **composición de bandas** (composite) [CC]. Si a la luz roja le damos la banda roja B4, a la verde la banda verde B3 y a la azul la banda azul B2, sale el color natural: más o menos lo que vería el ojo. Cualquier otra elección es **falso color** (false colour): el color de la pantalla ya no es el color del terreno.

*Cómo la reflectancia se convierte en brillo.* La banda guarda la reflectancia, una fracción entre 0 y 1. La luz necesita un número entre 0 y 255. La regla que pasa de una a otro se llama **realce** (estiramiento, stretch). La capa `SWIR` de Copernicus Browser usa esta regla: con reflectancia 0, la luz está apagada; a partir de ahí, el brillo crece de forma uniforme, en proporción a la reflectancia, hasta que la reflectancia llega a 0,37, que ya es el 92 % del brillo; lo que es todavía más claro, como las nubes y la nieve, se comprime para que no se funda en un blanco uniforme [1, 2]. Para la ladera, eso quiere decir algo sencillo: brillo de la luz = reflectancia / 0,4 × 255. Una reflectancia de 0,2 da la mitad del brillo, 128.

*Qué sabemos de la zona quemada.* Las curvas de reflectancia nos enseñaron que la hoja refleja mucho en el `NIR` y poco en el `SWIR`, y la zona quemada, poco en el `NIR` y más en el `SWIR`. Es la única de las seis superficies cuya reflectancia en el `SWIR` es mayor que en el `NIR`. Así que, si el `SWIR` enciende la luz roja y el `NIR` la verde, la hoja se verá verde y la zona quemada, roja.

**Qué opciones hay: qué capa tomar.** En Copernicus Browser, las capas ya hechas de las imágenes Sentinel-2 L2A llevan escritas sus bandas. Estas son las que pueden mostrar la zona quemada:

1. **`True color`**: B4, B3, B2, color natural. La zona quemada se ve oscura. Pero también son oscuras las sombras de las nubes, la sombra de la propia ladera y la tierra mojada: en luz visible, todo eso se parece.
2. **`False color`**: B8, B4, B3. A la luz roja va el `NIR`, y por eso la vegetación viva sale roja. La zona quemada se ve oscura, igual que una sombra: en esta capa no hay `SWIR`, y es precisamente ahí donde se diferencian la sombra y la zona quemada.
3. **`False color (urban)`**: B12, B11, B4. Dos bandas del `SWIR`, pero sin el `NIR`, que es donde más se diferencian la hoja y la zona quemada.
4. **`SWIR`**: B12, B8A, B4. En la luz roja, el `SWIR` de 2,2 µm; en la verde, el `NIR` estrecho de 0,865 µm; en la azul, la banda roja. Son exactamente los dos sitios del espectro donde la hoja y la zona quemada se separan en sentidos opuestos.
5. **`Custom`**: tres bandas cualesquiera, a elección propia.

**Nuestra elección y por qué.** Miramos en `SWIR`: en esta capa, la zona quemada y la ladera viva no solo tienen distinta oscuridad, sino distinto color. Esta misma combinación de bandas, 12-8A-4, es la que eligió el servicio NASA FIRMS para seguir las zonas quemadas; en esas imágenes, lo muy quemado se ve rojo ladrillo; lo quemado en parte, rosado, y lo no quemado, verde [3, 4]. Pero antes montaremos la composición nosotros mismos, en `Custom`: así veremos que una capa ya hecha no tiene nada de magia, que son tres bandas y un realce. `True color` sigue siendo la segunda mirada; tiene su propio trabajo, del que hablamos más abajo.

**Qué nos puede engañar (y cómo nos daremos cuenta).**

- **La sombra de una nube es oscura, como la zona quemada.** Comprobación: el color, no la oscuridad. La sombra apaga las tres luces, y la ladera verde en sombra sigue siendo verde, solo que oscura. La zona quemada cambia la proporción: la luz roja pasa a brillar más que la verde. Y otra cosa: la sombra está junto a su nube, en el lado contrario al Sol. El 10 de abril el Sol estaba al sur-sureste, con un acimut de 155°; por tanto, las sombras caen al nor-noroeste de las nubes. Dos días antes o después, a la misma hora de la toma, el Sol está casi en el mismo sitio.
- **El brillo de la pantalla no es la reflectancia.** Cada capa tiene su realce: la misma ladera puede verse con distinto brillo en dos capas. Los números los sacamos de `Spectral Explorer`, no de la imagen en pantalla.
- **Los colores son un convenio.** Lo rojo en `SWIR` no es rojo en el terreno. El color dice qué banda es más fuerte, y nada más.
- **El humo y la bruma son casi transparentes en el `SWIR`.** Las ondas largas atraviesan el humo; para eso precisamente se usa el `SWIR` durante un incendio: para ver el suelo a través del humo [3]. Es decir, la bruma que buscamos con la regla 4 es justo lo que el `SWIR` no va a enseñar. Por eso, el humo y la bruma los buscamos en color natural, donde se ven como un velo blanquecino. El `SWIR` aporta otra cosa: las nubes y sus sombras, y en él la zona quemada no se confunde con una sombra. Dos miradas, dos comprobaciones distintas, y la regla 4 necesita las dos.

## Cómo se hace

### Paso 1. Abrimos la ladera el 10 de abril

**Para qué.** Empezamos por la imagen en la que se ve la zona quemada: la del 10 de abril.

1. Abrimos <https://browser.dataspace.copernicus.eu> y entramos con nuestra cuenta.
2. En el campo `Go to Place`, arriba a la derecha, escribimos `Bustantigo` y elegimos en la lista Bustantigo, en Allande. Acercamos el mapa con la rueda del ratón hasta que la escala de abajo a la derecha marque `1 km`.
3. A la izquierda, en la pestaña `VISUALISE`, sección `DATA COLLECTIONS`, elegimos `Sentinel-2` y, debajo, `Sentinel-2 L2A`.
4. En la sección `DATE` hacemos clic en la fecha. El deslizador `Max. cloud coverage`, encima del calendario, lo llevamos a la derecha, hasta `100%`. En el calendario elegimos abril de 2026 y hacemos clic en el día `10`.
5. En la sección `LAYERS` elegimos `True color`.
6. Si en el mapa no está el marco amarillo de la zona de interés, lo dibujamos de nuevo: a la derecha del mapa, en la columna de botones, el segundo empezando por arriba es `Draw a line`; a su izquierda está el botón del lápiz, también `Draw a line`; hacemos clic en las cuatro esquinas del marco, a un kilómetro del borde de la zona quemada, y terminamos con un clic en el primer punto.

**Comprobación.** Encima de la fecha pone `2026-04-10`. En el mapa, la ladera en color natural; la zona quemada es una mancha oscura, entre parda y gris, dentro del marco.

### Paso 2. Montamos nosotros el color natural

**Para qué.** Ver que `True color` no es más que tres bandas en tres luces.

1. En la sección `LAYERS` bajamos por la lista hasta la última fila, `Custom`, con el rótulo `Create custom visualisation`. Hacemos clic en ella.
2. Se abre un panel con tres pestañas: `Composite`, `Index` y `Custom`. Está elegida `Composite`. Bajo el texto `Drag bands onto RGB fields` [5] hay doce círculos de colores con los nombres de las bandas, de `B01` a `B12`, y entre ellos `B8A`. Debajo hay tres campos, `R:`, `G:` y `B:`: la luz roja, la verde y la azul. Ya tienen puesta alguna banda.
3. Arrastramos con el ratón el círculo `B04` hasta el campo `R:`. Lo soltamos: en el campo `R:` pone ahora `B04`.
4. Arrastramos `B03` al campo `G:`.
5. Arrastramos `B02` al campo `B:`.

El mapa se vuelve a dibujar solo: aquí no hay ningún botón de «aplicar».

**Comprobación.** En los campos pone `R: B04`, `G: B03`, `B: B02`. En el mapa, color natural: la zona quemada, oscura; los prados, de un verde pardo. Si los colores salen algo más oscuros o más apagados que en la capa `True color`, no es un error: la capa `True color` además refuerza el contraste, y eso se ve en su regla si pulsamos el icono `</>` de la capa. Las bandas son las mismas.

### Paso 3. Cambiamos las bandas y sale el `SWIR`

**Para qué.** Darle el `SWIR` a la luz roja y el `NIR` a la verde, y ver qué le pasa a la zona quemada.

1. Arrastramos el círculo `B12` al campo `R:`.
2. Arrastramos `B8A` al campo `G:`.
3. Arrastramos `B04` al campo `B:`.

![Composición propia en Custom → Composite: en los campos, R: B12, G: B8A, B: B04; la ladera, de un verde intenso; la zona quemada, pardo rojiza; el marco amarillo es la zona de interés. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-02-custom-swir.jpg)

La ladera se ha vuelto de un verde intenso, y la zona quemada, de un pardo rojizo oscuro. Más al este, junto a La Cebedal, asoma la zona quemada antigua, también pardo rojiza; la vimos de este mismo color en la imagen del principio del libro.

4. Encima de las pestañas pulsamos el botón verde `Back`. Vuelve la lista de capas.
5. Buscamos en la lista `SWIR`, con el rótulo `Based on bands B12, B8A, B4`, y hacemos clic en ella.

![La ladera el 10 de abril de 2026, capa SWIR (B12, B8A, B4); el marco amarillo es la zona de interés: la ladera, verde; la zona quemada, pardo rojiza; sin nubes ni sombras. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-02-swir-april-10.jpg)

**Comprobación.** La imagen es la misma que hemos montado nosotros. La capa ya hecha `SWIR` son las mismas tres bandas en las mismas luces.

### Paso 4. Los números que hay detrás del color

**Para qué.** Comprobar que el color de la pantalla es de verdad la reflectancia en tres bandas, y no un adorno. Tomamos dos sitios: el centro de la zona quemada y la ladera sin quemar de al lado.

1. En el panel derecho pulsamos el pentágono. Al lado aparece una barra de herramientas; en ella pulsamos el cuadrado.
2. Hacemos clic en el mapa en una esquina del rectángulo, en el centro de la zona quemada, en un sitio de color pardo rojizo oscuro, sin manchas verdes. Después hacemos clic en la esquina opuesta. No hace falta arrastrar el ratón: el rectángulo se pone con dos clics. La superficie se ve en la barra de herramientas; a nosotros nos sale 0,15 km².
3. En la barra de herramientas pulsamos el icono `Spectral Explorer`, una línea quebrada (el nombre aparece al pasar el ratón por encima). En la ventana `Spectral explorer` abrimos la pestaña `Values` y apuntamos tres números: `B04`, `B8A` y `B12`. Cerramos la ventana con la cruz.
4. Quitamos el rectángulo: en la barra de herramientas pulsamos el pentágono verde de la derecha, `Remove area of interest`. Si no lo hacemos, el rectángulo siguiente se sumará al primero, y la media será la de los dos.
5. Del mismo modo ponemos un rectángulo en la ladera verde al este de la zona quemada, junto a la zona quemada antigua de La Cebedal, pero sin tocarla; a nosotros nos sale 0,21 km². Apuntamos las mismas tres bandas. Quitamos el rectángulo.

**Comprobación.** A nosotros nos sale así [6] (medias de cada rectángulo; a ti te saldrán números algo distintos, porque tu rectángulo no coincidirá con el nuestro píxel a píxel):

| | `B04`, banda roja → luz azul | `B8A`, `NIR` → luz verde | `B12`, `SWIR` → luz roja |
|---|---|---|---|
| Zona quemada | 0,044 | 0,067 | 0,139 |
| Ladera sin quemar | 0,082 | 0,341 | 0,141 |

Ahora pasamos la reflectancia al brillo de las luces: reflectancia / 0,4 × 255.

1. Zona quemada, luz roja: 0,139 / 0,4 × 255 ≈ 89. Verde: 0,067 / 0,4 × 255 ≈ 43. Azul: 0,044 / 0,4 × 255 ≈ 28. La roja brilla el doble que la verde, y la azul, poco: un pardo rojizo oscuro.
2. Ladera: roja ≈ 90, verde ≈ 217, azul ≈ 52. La verde es la que más brilla: verde.

De ahí salen los colores. En la zona quemada, el `SWIR` es mayor que el `NIR`: 0,139 / 0,067 ≈ 2,1. En la ladera, al revés: 0,141 / 0,341 ≈ 0,41. Es exactamente lo que mostraban las curvas de reflectancia de la hoja y de la zona quemada, solo que ahora en nuestra ladera y con nuestra imagen. Fijémonos en una cosa: en el `SWIR`, la zona quemada y la ladera son casi iguales, 0,139 y 0,141. Todo el color lo pone el `NIR`: la ladera tiene cinco veces más.

Y ahora, por qué en color natural la zona quemada se ve peor. Allí la luz verde toma `B03`, y la azul, `B02`. En `Spectral Explorer`, para los mismos rectángulos: `B04`, 0,044 en la zona quemada y 0,082 en la ladera; `B03`, 0,038 y 0,076; `B02`, 0,031 y 0,048. La diferencia es de unas pocas centésimas. En cambio, en `B8A`: 0,067 y 0,341, cinco veces más. El ojo ve la zona quemada, pero el satélite, en el `NIR`, la ve con mucha más nitidez.

### Paso 5. ¿Zona quemada o sombra?

**Para qué.** Aprender a distinguir la zona quemada de la sombra de una nube, por el color y por los números. Hay sombras en la imagen del 8 de abril, el mismo día que rechazamos por las nubes.

1. En la sección `DATE` hacemos clic en la fecha y, en el calendario, en el día `8`. La capa sigue siendo `SWIR`.
2. Recorremos con la vista la zona de interés. Al suroeste de la zona quemada hay nubes densas; en `SWIR` son blancas. Junto a cada una, al norte, hay una mancha casi negra con su misma forma: es su sombra sobre la ladera verde. También hay sombras sobre la propia zona quemada. Acercamos el mapa a la parte sur de la zona quemada, al rótulo Teixedo: allí hay una nube pequeña, de un blanco azulado, y al norte de ella, sobre la ladera pardo rojiza, una mancha negra. Es la sombra de la nube sobre la zona quemada.

![La ladera el 8 de abril de 2026, capa SWIR, parte sur de la zona quemada junto a Teixedo: una nube pequeña de un blanco azulado y, al norte, la mancha negra de su sombra sobre la ladera pardo rojiza; los marcadores son el rectángulo puesto en la sombra. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-02-swir-april-8.jpg)

Miramos las dos sombras. La sombra sobre la ladera verde es de un verde negruzco: debajo está la misma ladera, solo que le ha llegado poca luz. La sombra sobre la zona quemada es más oscura que la zona quemada, casi negra, con un tono pardo. Ninguna de las dos sombras ha cambiado el color de lo que tiene debajo: lo verde sigue verde, y lo pardo, pardo.

3. Ponemos un rectángulo dentro de la sombra sobre la zona quemada: pentágono, cuadrado, dos clics. La sombra es pequeña, así que el rectángulo también lo es, entero dentro de la mancha negra; a nosotros nos sale 5734,93 m², unos 0,006 km².
4. `Spectral Explorer` → `Values`: apuntamos `B04`, `B8A` y `B12`. Cerramos la ventana.
5. El rectángulo no lo quitamos. En la sección `DATE` pasamos al día `10`: no hay nube, y el mismo rectángulo queda sobre la zona quemada iluminada.
6. Otra vez `Spectral Explorer` → `Values`: las mismas tres bandas. Cerramos la ventana y quitamos el rectángulo.

**Comprobación.** A nosotros nos sale así:

| El mismo sitio de la zona quemada | `B04` | `B8A` | `B12` | `B12` / `B8A` |
|---|---|---|---|---|
| 8 de abril, a la sombra | 0,021 | 0,028 | 0,043 | 1,5 |
| 10 de abril, al sol | 0,035 | 0,054 | 0,131 | 2,4 |
| Para comparar: ladera sin quemar, 10 de abril | 0,082 | 0,341 | 0,141 | 0,41 |

A la sombra, la zona quemada ha recibido menos luz en todas las bandas: en `B8A`, la mitad (0,028 en lugar de 0,054); en `B12`, un tercio (0,043 en lugar de 0,131). Las bandas han bajado de forma desigual, y por eso la relación se ha movido: 1,5 en lugar de 2,4. Pero lo principal se mantiene: el `SWIR` es mayor que el `NIR`. La sombra sobre la zona quemada es más oscura que la zona quemada, pero sigue siendo pardo rojiza: no se vuelve verde. Hicimos la misma comprobación con la sombra sobre la ladera verde, al suroeste de la zona quemada: allí, la relación a la sombra y al sol es de 0,56 y 0,52. Se puede repetir de la misma manera. La ladera a la sombra ha seguido siendo «verde» también en los números.

La regla para el ojo: **la sombra no cambia el color, solo lo oscurece**. Oscuro y verde: sombra sobre la ladera. Oscuro y pardo: zona quemada, a la sombra o no. Y una comprobación más: la sombra tiene su nube, del lado del Sol.

Y una consecuencia importante para el trabajo que viene. La sombra sobre la zona quemada cambia los números: la relación ha bajado de 2,4 a 1,5. Si una sombra así cae en una imagen con la que calculamos el mapa de la zona quemada, el sitio que quede debajo saldrá «quemado de otra manera» que el de al lado. Por eso la regla 4 no deja entrar sombras de nubes en las imágenes del par.

Ya que estamos, miramos el nordeste de la zona de interés el 8 de abril. Donde en color natural veíamos franjas blanquecinas, en `SWIR` hay un velo apagado, gris azulado: la ladera de debajo se ve menos verde. Las nubes finas también se ven en `SWIR`.

### Paso 6. La regla 4 para nuestro par

**Para qué.** Terminar la comprobación que dejamos a medias: mirar la zona de interés en `SWIR` el 3 y el 10 de abril.

1. En la sección `DATE` elegimos el día `10`. Capa `SWIR`.
2. Recorremos con la vista todo lo que hay dentro del marco: manchas blancas de nubes, manchas de sombra de un verde negruzco, un velo gris.
3. Elegimos el día `3` y miramos de la misma manera.

![La ladera el 3 de abril de 2026, capa SWIR: la ladera, verde; la zona quemada de 2026 todavía no existe; la zona quemada antigua junto a La Cebedal, pardo rojiza; sin nubes, sombras ni velo. Contains modified Copernicus Sentinel data (2026); rótulos del mapa © OpenStreetMap contributors](../../images/ch04-02-swir-april-3.jpg)

**Comprobación.** El 10 de abril, dentro del marco no hay nubes, ni sombras, ni velo: ladera verde y zona quemada pardo rojiza. El 3 de abril, ladera verde; la zona quemada de 2026 todavía no existe, y lo único pardo rojizo es la zona quemada antigua junto a La Cebedal. Ninguno de los dos días hay manchas blancas, así que tampoco hay nubes que pudieran proyectar una sombra.

La regla 4 se cumple en las dos imágenes: en color natural no hay humo ni bruma, y en `SWIR` no hay nubes ni sombras de nubes. El par del 3 y el 10 de abril es definitivo.

### Paso 7. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Colour on the screen — <today's date>
- composite: three bands on the red, green and blue of the screen; Custom > Composite: B04/B03/B02 = true colour, B12/B8A/B04 = layer SWIR
- SWIR layer stretch: reflectance / 0.4 * 255 (linear up to about 0.37, brighter values compressed)
- Spectral Explorer, 10 April 2026, L2A, B04 / B8A / B12: burn ... / ... / ...; unburnt slope ... / ... / ...
- cloud shadow on the burn, 8 April vs same place 10 April, B04 / B8A / B12: ... / ... / ... vs ... / ... / ...; B12/B8A shadow ..., light ...
- burn vs shadow: a shadow darkens and keeps the colour (dark green on the slope, dark brown on the burn); the burn makes B12 > B8A (red-brown); a shadow on the burn shifts the numbers -> no cloud shadows on the pair (rule 4)
- rule 4, SWIR view: 2026-04-03 clear, 2026-04-10 clear (no clouds, cloud shadows or veil over the area)
- pair 2026-04-03 / 2026-04-10 is final
```

En lugar de `...` escribimos nuestros números. Guardamos `log.txt`.

## Qué ha salido y qué significa

El par del 3 y el 10 de abril de 2026 ha superado las siete reglas. Hemos mirado la zona de interés dos veces, y cada vez buscábamos una cosa distinta: en color natural, humo y bruma; en `SWIR`, nubes y sombras. No hay ni lo uno ni lo otro. El par es definitivo, y a partir de él haremos el mapa de la zona quemada.

Y hemos aprendido qué es el color en la pantalla: tres bandas en tres luces y una regla que convierte la reflectancia en brillo. Las capas ya hechas son simplemente tríos bien elegidos. En `SWIR`, la zona quemada es roja porque su `SWIR` es mayor que su `NIR`, y la ladera viva es verde porque en ella pasa lo contrario. Lo hemos comprobado con números en nuestra propia ladera.

Lo más útil para el trabajo que viene es la forma de distinguir la zona quemada de una sombra. La sombra oscurece, pero no cambia lo principal: donde el `SWIR` es mayor que el `NIR`, lo sigue siendo. La zona quemada, en cambio, cambia la propia proporción entre las bandas. Este mismo rasgo, la relación entre el `NIR` y el `SWIR`, será la base del índice con el que buscaremos la zona quemada con números, y no a ojo.

**Límites del resultado.** Los números son medias de rectángulos puestos a ojo; otro rectángulo dará números algo distintos. La sombra la hemos medido en dos sitios, sobre la zona quemada y sobre la ladera; la sombra sobre la zona quemada movió bastante la relación entre las bandas, y la de la ladera, casi nada. Y el color en pantalla depende del realce de la capa: no se puede medir sobre la imagen, solo con `Spectral Explorer`.

## Tres preguntas

1. ¿Qué es una composición de bandas, y por qué el satélite puede tener muchas bandas mientras la pantalla tiene solo tres colores?

   :::{dropdown} Respuesta
   La pantalla hace el color con tres luces: roja, verde y azul. Una composición es la elección de tres bandas de la imagen para esas tres luces. Un producto L2A tiene doce bandas, así que hay muchos tríos posibles, y cada uno enseña algo distinto.
   :::

2. ¿Por qué en la capa `SWIR` la zona quemada se ve pardo rojiza y la ladera viva, verde?

   :::{dropdown} Respuesta
   En la luz roja está el `SWIR` (B12), y en la verde, el `NIR` (B8A). En la zona quemada, la reflectancia en el `SWIR` es mayor que en el `NIR` (en nuestro caso, 0,139 y 0,067), así que brilla la roja. En la ladera viva es al revés (0,141 y 0,341), y brilla la verde.
   :::

3. La sombra de una nube y la zona quemada son oscuras las dos. ¿Cómo se distinguen por el color, y por qué funciona este método?

   :::{dropdown} Respuesta
   La sombra quita luz en todas las bandas, pero no cambia la proporción principal: en la ladera verde, el `NIR` sigue siendo mayor que el `SWIR`, y la sombra se ve verde oscura; en la zona quemada, el `SWIR` sigue siendo mayor que el `NIR`, y la sombra se ve parda oscura. La zona quemada, en cambio, cambia ella misma la proporción: el `SWIR` pasa a ser mayor que el `NIR`, y en `SWIR` se ve pardo rojiza. La segunda comprobación: la nube al lado, del lado del Sol.
   :::

## Por qué podemos fiarnos

- **Las bandas y la regla de la capa salen del propio programa.** El rótulo de la capa `SWIR` en la lista es `Based on bands B12, B8A, B4`; en su regla, que se abre con el icono `</>`, están las mismas bandas y un realce de 0 a 0,4. Nuestra propia composición, con esas mismas bandas, dio la misma imagen.
- **Los colores cuadran con el cálculo.** Según los números de `Spectral Explorer`, la zona quemada tenía que verse pardo rojiza oscura (89, 43, 28), y la ladera, verde (90, 217, 52). Así es como se ven.
- **La sombra se ha comprobado en el mismo sitio.** A la sombra y al sol, el mismo rectángulo. En la zona quemada, la relación `B12` / `B8A` es 1,5 a la sombra y 2,4 al sol, las dos mayores que 1; en la ladera verde, 0,56 y 0,52, las dos menores que 1. La sombra no ha pasado ningún sitio al otro lado.
- **Cuadra con la física de la reflectancia.** La zona quemada es la única de las seis superficies cuyo `SWIR` es mayor que su `NIR`; en nuestra ladera se ha repetido.
- **Qué no se ha comprobado.** Nuestro rasgo lo hemos probado con dos sombras y en dos sitios de la zona quemada. En toda la zona quemada y con todas las sombras lo comprobará el mapa que construiremos con números.

## Dato curioso

La sombra de una nube no apaga la ladera del todo: la ilumina el cielo. Pero el cielo no ilumina como el Sol: el cielo azul es luz de onda corta dispersada, y su parte es distinta en cada banda. Por eso la sombra no es simplemente «más oscura». En nuestras dos sombras se ve en los números. En la ladera verde, `B8A` y `B12` bajaron casi por igual, más o menos a una cuarta parte (en nuestro caso, `B8A` 0,052 frente a 0,236 y `B12` 0,029 frente a 0,123). En la zona quemada, `B8A` bajó a la mitad, y `B12`, a un tercio. Por qué las dos sombras se comportan de forma distinta no se puede decir con dos rectángulos: las sombras tienen distinto espesor, y debajo hay superficies distintas. Una cosa está clara: la sombra no se puede «restar» con un solo número. Por eso, las imágenes con sombras de nubes, sencillamente, no las tomamos.

## Trucos de programador

- **Primero, el rótulo de la capa.** `Based on bands B12, B8A, B4` dice en un segundo qué va en cada luz.
- **El icono `</>` abre la regla de la capa.** Ahí se ve qué bandas y qué realce usa. Capas que parecen iguales pueden estirar el brillo de forma distinta.
- **Los números, de `Spectral Explorer`, no de la imagen.** El brillo en pantalla es el resultado del realce, no la reflectancia.
- **El rectángulo se pone con dos clics** y se quita con el pentágono verde, `Remove area of interest`. Si no se quita, el siguiente se suma al primero.
- **La sombra se comprueba con el Sol.** Si sabemos el acimut del Sol, sabemos a qué lado de la nube buscar su sombra.

## Términos nuevos

| Término | Qué es |
|---|---|
| Composición de bandas (composite) | tres bandas de una imagen mostradas con el rojo, el verde y el azul de la pantalla |
| Color natural (true colour) | la composición B4, B3, B2: las bandas roja, verde y azul, cada una en su propio color |
| Falso color (false colour) | cualquier otra composición; el color de la pantalla no es el color del terreno |
| Realce (estiramiento, stretch) | regla con la que la reflectancia se convierte en un brillo de pantalla de 0 a 255 |
| `SWIR` (capa) | composición B12, B8A, B4; la zona quemada, pardo rojiza; la vegetación viva, verde |
| `Custom` → `Composite` | composición propia: las bandas se arrastran a los campos `R:`, `G:`, `B:` |
| `</>` | icono de la capa: abre su regla, con las bandas y el realce |
| Sombra de nube | sitio al que la nube no ha dejado llegar la luz directa del Sol; está al lado de la nube contrario al Sol |

## Errores posibles

**El círculo de la banda no se queda en el campo.** Suelta el botón del ratón justo encima del campo `R:`, `G:` o `B:`, no al lado.

**La imagen sale casi negra.** En las luces hay bandas con poca reflectancia —por ejemplo, `B01`, `B02`, `B03`— o los campos no están como en el paso. Comprueba qué hay en los campos.

**El rectángulo no se dibuja: detrás del ratón se arrastra una línea.** Se pone con dos clics, no arrastrando. Haz clic en la esquina opuesta.

**Los números de `Spectral Explorer` son raros: según ellos, la zona quemada es verde.** El rectángulo ha tocado el borde verde de la zona quemada, o se ha quedado el rectángulo anterior y se le ha sumado el nuevo. Quita el área con el pentágono verde y vuelve a poner el rectángulo, más pequeño.

**El 8 de abril no aparece en el calendario.** El deslizador `Max. cloud coverage` está por debajo del 100 %. Llévalo a la derecha del todo.

**Sale `Statistical Info` en lugar del gráfico del espectro.** Es el icono de al lado. `Spectral Explorer` es la línea quebrada; `Statistical Info` no está disponible para la capa `SWIR`, y el programa lo dice.

## Pruébalo con tus datos

Abre tu incendio en la primera imagen despejada después del fuego. Míralo en `True color`, `False color` y `SWIR`. ¿En qué capa se ve la zona quemada con más nitidez? Busca en cualquier imagen nublada de fechas cercanas la sombra de una nube —sobre la ladera y, con suerte, sobre la zona quemada— y pon un rectángulo en ella. Toma el mismo sitio un día despejado. ¿Se queda `B12` / `B8A` del mismo lado de 1?

## Tres ejercicios

1. Monta en `Custom` la composición B08, B04, B03 y compárala con la capa `False color`. ¿De qué color ha quedado la ladera viva y por qué? ¿Se ve la zona quemada?

   :::{dropdown} Respuesta
   La imagen es la misma que `False color`: son sus mismas bandas. La ladera viva es roja: en la luz roja está el `NIR`, y la hoja refleja mucho en el `NIR`. La zona quemada se ve oscura, de un pardo marrón: tiene poco `NIR` (`B8`, en nuestro caso, 0,064 frente a 0,319 en la ladera), y de rojo y de verde, las dos tienen poco. La zona quemada se ve, pero en esta capa la sombra de una nube también es oscura, y distinguirlas por el color cuesta más que en `SWIR`.
   :::

2. (Sobre el realce.) En la capa `SWIR`, brillo de la luz = reflectancia / 0,4 × 255. ¿Qué reflectancia da la mitad del brillo? ¿Por qué la nube de la imagen del 8 de abril sale blanca, y no simplemente clara?

   :::{dropdown} Respuesta
   La mitad del brillo, 128, corresponde a una reflectancia de 0,2. La nube refleja mucho en las tres bandas, normalmente más de 0,37, donde el realce ya comprime lo más claro. Las tres luces brillan casi al máximo, y cuando las tres brillan mucho y por igual, el punto es blanco.
   :::

3. (Sobre el Sol.) El 10 de abril a las 11:29 UTC, cuando se tomó nuestra tesela, el Sol estaba en un acimut de 155°. ¿Hacia qué lado de la nube hay que buscar su sombra? ¿Y si la imagen se hubiera tomado por la mañana, con el Sol al este?

   :::{dropdown} Respuesta
   La sombra cae hacia el lado contrario al Sol: 155° + 180° = 335°, es decir, al nor-noroeste. Por la mañana, con el Sol al este, la sombra caería al oeste de la nube.
   :::

## Lo que ya sabemos hacer

- Explicar cómo tres bandas de una imagen se convierten en el color de la pantalla, y leer el rótulo de cualquier capa.
- Montar nuestra propia composición en `Custom` y abrir la regla de una capa ya hecha con el icono `</>`.
- Pasar la reflectancia de `Spectral Explorer` al brillo de la pantalla con el realce de la capa.
- Distinguir la zona quemada de la sombra de una nube: la sombra oscurece, pero no cambia el color en `SWIR`; la zona quemada hace que `B12` sea mayor que `B8A`; la sombra tiene su nube del lado del Sol.
- Comprobar la regla 4 con dos miradas: el humo y la bruma, en color natural; las nubes y las sombras, en `SWIR`.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| las composiciones, los números de la zona quemada, de la ladera y de la sombra, la comprobación de la regla 4 y el par definitivo | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [CC]: Natural Resources Canada, Canada Centre for Mapping and Earth Observation. Tutorial: Fundamentals of Remote Sensing, 1.7 Characteristics of Images (imagen digital, brillo del píxel, composición de tres bandas en los tres colores primarios). <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/characteristics-images> — consultado el 13 de diciembre de 2026.

1. Sentinel Hub. Custom scripts: Sentinel-2 SWIR RGB composite (bandas B12, B8A, B04; la vegetación, verde; los suelos, pardos; el agua, negra). <https://custom-scripts.sentinel-hub.com/sentinel-2/swir-rgb/> — consultado el 13 de diciembre de 2026.
2. Sentinel Hub. Evalscript utility functions: `HighlightCompressVisualizer` (realce lineal entre un mínimo y un máximo, con compresión de los valores más claros). <https://docs.sentinel-hub.com/api/latest/evalscript/functions> — consultado el 13 de diciembre de 2026. Regla de la capa `SWIR` en Copernicus Browser (icono `</>`): `HighlightCompressVisualizer(0.0, 0.4)`, bandas B12, B8A, B04.
3. NASA Earthdata. New HLS false color composite layer added to FIRMS: las bandas 12-8A-4 permiten ver la superficie a través del humo y los límites de las zonas quemadas. <https://www.earthdata.nasa.gov/learn/articles/hls-false-color-composite> — consultado el 13 de diciembre de 2026.
4. NASA Earth Observatory. Seeing Through Smoke (2012): en una composición de visible, infrarrojo cercano e infrarrojo de onda corta, lo muy quemado se ve rojo ladrillo; lo quemado en parte, rosado, y lo no quemado, verde. <https://science.nasa.gov/earth/earth-observatory/seeing-through-smoke-79233> — consultado el 13 de diciembre de 2026.
5. Copernicus Data Space Ecosystem. Copernicus Browser: documentation (`Custom`, arrastrar las bandas a los campos R, G, B). <https://documentation.dataspace.copernicus.eu/Applications/Browser.html> — consultado el 13 de diciembre de 2026.
6. Copernicus Data Space Ecosystem, Sentinel-2 L2A, tesela T29TPJ, 3, 8 y 10 de abril de 2026: capas, valores de `Spectral Explorer`. <https://browser.dataspace.copernicus.eu> — obtenido el 13 de diciembre de 2026. Contains modified Copernicus Sentinel data (2026).
