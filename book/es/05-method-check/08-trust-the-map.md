---
title: "5.8 ¿Podemos fiarnos del mapa?"
---

> **Ruta de la investigación.** Etapa 5 de 8: comprobación del método. Tenemos dos mapas «quemado / no quemado», dNBR y RBR, y 225 puntos con etiquetas apuntadas antes de cualquier índice. Hoy ponemos por primera vez los mapas sobre las etiquetas: calculamos cuánta razón tiene cada mapa, elegimos uno y obtenemos la superficie de la zona quemada con su «entre tanto y tanto». Es el último paso de la comprobación del método.

## Dónde estamos

Tenemos todo lo necesario para la comprobación:

- dos mapas: `burn_dnbr` (quemado donde dNBR es al menos 0,06) y `burn_rbr` (donde RBR es al menos 0,04). Los umbrales están apuntados en el diario desde antes de abrir las etiquetas;
- los 225 puntos de la muestra en tres estratos —**dentro**, **borde** y **fuera**—, 75 en cada uno (`check_points`);
- las etiquetas finales de esos puntos: 109 «quemado», 110 «no quemado» y 6 «dudoso» (`ref_units`, campo `label_final`);
- las superficies de los estratos en el área de comprobación: dentro, 609,40 ha de 2165,22 ha; borde, 181,61 ha; fuera, 1374,21 ha (2165,22 es la suma de los tres estratos; la superficie del área de una pieza es 2165,23 ha, la diferencia es de redondeo);
- la regla: nos fiamos del mapa si la exactitud del usuario y la exactitud del productor para la zona quemada son, cada una, de al menos el 85 %.

## Para qué sirve a la investigación

Todo lo que viene después en la investigación se apoya en dónde y cuándo ardió. Ahora vamos a saber cómo de bien sabemos encontrar la zona quemada en las imágenes, y obtenemos números, no una impresión. Si el mapa pasa la comprobación, sabremos que el método funciona en nuestras laderas y cuánto se equivoca. Si no la pasa, sabremos exactamente dónde y por qué.

Y otra cosa. El mapa ya hecho de zonas quemadas con el que montaremos el calendario del fuego también habrá que comprobarlo. Hoy aprendemos a hacerlo con honestidad: con puntos aleatorios y con una regla escrita de antemano.

## Qué tendremos al final

- La capa `work/check_maps.gpkg`: 225 puntos, cada uno con su estrato, su etiqueta y la respuesta de los dos mapas.
- Dos tablas de recuento: cuántos puntos de cada estrato ha clasificado bien y mal el mapa.
- La exactitud del usuario, la exactitud del productor y la exactitud global de cada mapa.
- La elección del mapa con la regla escrita de antemano.
- La superficie que ha cartografiado cada mapa.
- La superficie de la zona quemada estimada a partir de la muestra, con su intervalo «entre tanto y tanto», en dos variantes: contando lo «dudoso» como zona quemada y contándolo como no quemado.
- Una anotación en el diario del proyecto.

Lo que aprendemos a hacer: comprobar un mapa con una muestra aleatoria estratificada, calcular las exactitudes con los pesos de los estratos y dar la superficie junto con su error.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el proyecto están las capas `check_points`, `ref_units`, `burn_dnbr` y `burn_rbr`.
- Una calculadora.
- Tiempo: alrededor de una hora.

## Investigación

### Qué significa «poner el mapa sobre las etiquetas»

En cada uno de los 225 puntos tenemos ahora dos respuestas. La etiqueta: lo que hay allí de verdad, hasta donde hemos podido verlo en las imágenes. El mapa: lo que ha dicho nuestro índice con su umbral. Si coinciden, el mapa tiene razón en ese punto. Si no coinciden, se ha equivocado, y entonces importa cómo: ha llamado zona quemada a lo no quemado (quemado de más) o ha pasado por alto lo quemado (quemado no detectado).

La exactitud del usuario y la del productor ya las conocemos:

- **exactitud del usuario**: qué proporción de lo que el mapa ha llamado zona quemada ardió de verdad;
- **exactitud del productor**: qué proporción de la zona quemada de verdad ha encontrado el mapa.

### Por qué no se pueden contar los puntos sin más

La primera idea: de 225 puntos han coincidido tantos, y esa es la exactitud. Pero nuestros puntos no están repartidos según la superficie. En cada estrato hay 75, y los estratos son distintos: el borde ocupa 181,61 ha, y fuera, 1374,21 ha, siete veces y media más. Un punto del borde responde de un trozo pequeño de terreno; un punto de fuera, de uno grande.

Imaginemos una encuesta en una ciudad donde en un barrio viven 10 000 personas y en otro 1000, y en cada uno hemos preguntado a 100. No se pueden sumar las respuestas tal cual: el barrio pequeño saldría tan importante como el grande. Lo honesto es calcular la proporción en cada barrio por separado y después sumar esas proporciones con pesos según el número de habitantes.

Con el mapa pasa lo mismo. En cada estrato calculamos la proporción, y después sumamos las proporciones con pesos: **las proporciones de superficie de los estratos**:

- dentro: 609,40 / 2165,22 = **0,2814**;
- borde: 181,61 / 2165,22 = **0,0839**;
- fuera: 1374,21 / 2165,22 = **0,6347**.

Comprobación: 0,2814 + 0,0839 + 0,6347 = 1,0000.

Así recomiendan calcularlo Olofsson y sus coautores [1], y, para el caso en que los estratos de la muestra no coinciden con las clases del mapa, como el nuestro, Stehman [2]. Nuestros estratos están construidos con el perímetro de EFFIS, no con nuestros mapas, así que los mismos puntos comprueban con honestidad los dos mapas.

### Cómo calcular las exactitudes con pesos

Supongamos que en un estrato de 73 puntos hay 71 que ardieron y que el mapa ha llamado zona quemada. La proporción de esos puntos en el estrato es 71 / 73 = 0,9726. La multiplicamos por el peso del estrato: 0,9726 × 0,2814 = 0,2737. Es la proporción de toda el área de comprobación en la que el mapa ha dicho «zona quemada» y ha acertado, según lo que se ve en ese estrato. Hacemos lo mismo en cada estrato y sumamos.

Lo demás es como en el experimento mental con los dos mapas, solo que en lugar de hectáreas, con proporciones del área:

- exactitud del usuario = (proporción «mapa: zona quemada, etiqueta: zona quemada») / (proporción «mapa: zona quemada»);
- exactitud del productor = (proporción «mapa: zona quemada, etiqueta: zona quemada») / (proporción «etiqueta: zona quemada»);
- exactitud global = la proporción de todas las coincidencias.

### Qué hacer con lo «dudoso»

Hay seis puntos que no hemos podido decidir: en las imágenes no se ve si ardieron o no. No se pueden apuntar como acierto ni como error del mapa: nosotros mismos no sabemos la verdad. Por eso no los contamos en las exactitudes y decimos cuántos son. Y la superficie, como está escrito en el protocolo de comprobación [3], la calculamos dos veces: una, con lo «dudoso» como zona quemada; otra, como no quemado. La superficie real está en algún punto entre las dos.

### Cómo elegir el mapa

La regla está escrita antes del cotejo [4]. Cada mapa tiene que aprobar: la exactitud del usuario y la del productor para la zona quemada, al menos del 85 %. De los dos mapas se queda aquel cuya menor exactitud de las dos sea más alta. Si los mapas se diferencian en menos que su error, se queda RBR: está pensado para sitios donde antes del incendio había poca vegetación, y es justo ahí donde se repiten los incendios [5].

### La superficie de la zona quemada: por qué la dan las etiquetas y no el mapa

Se pueden contar los píxeles «quemado» del mapa y multiplicarlos por 400 m². Esa es la superficie que **ha cartografiado el mapa**. Pero el mapa se equivoca, y cuánto exactamente es lo que estamos averiguando ahora.

Es más honesto preguntar a las etiquetas. En cada estrato sabemos qué proporción de puntos ardió. La multiplicamos por el peso del estrato, sumamos, y obtenemos la proporción del área que ardió; multiplicándola por 2165,22 ha, la superficie. Es una estimación a partir de la muestra, y tiene su error.

Fijémonos: en esta estimación el mapa no interviene para nada. Los estratos están construidos con EFFIS, y las etiquetas son nuestras. Por eso la superficie estimada a partir de la muestra es la misma para los dos mapas. La superficie que ha cartografiado el mapa la pondremos al lado, para comparar.

### El error y el intervalo «entre tanto y tanto»

Del error ya hablamos cuando calculamos el tamaño de la muestra: si volviéramos a lanzar los puntos muchas veces, la respuesta saldría cada vez un poco distinta. El error estándar dice cuánto, normalmente. Con una probabilidad del 95 %, la respuesta se separa de la verdad no más de 1,96 errores estándar, casi dos. De ahí el intervalo: la estimación menos 1,96 errores estándar, «desde»; más 1,96 errores estándar, «hasta».

Para calcular el error estándar de la proporción en un estrato, ya lo tenemos todo.

1. **La variabilidad del estrato**: la raíz de *p* × (1 − *p*), donde *p* es la proporción de puntos quemados en el estrato. Es la misma fórmula que usamos para el tamaño de la muestra, solo que entonces *p* era una suposición, y ahora, una medición.
2. **El error estándar de la proporción en el estrato**: la variabilidad dividida entre la raíz del número de puntos. Los estadísticos no dividen entre la raíz de 75, sino de 74: la proporción la hemos calculado con esos mismos puntos, y en eso se ha ido un «grado de libertad». Con 75 puntos la diferencia es pequeña, pero así es lo correcto.
3. **La contribución del estrato**: el error estándar de la proporción multiplicado por el peso del estrato.
4. **El error estándar de toda la proporción**: las contribuciones de los estratos no se suman como números, sino como los lados de un triángulo rectángulo: cada una se eleva al cuadrado, se suman y se saca la raíz. Así se suman los errores que no dependen unos de otros: en un estrato pudimos equivocarnos hacia arriba, y en otro, hacia abajo.

Fuera, los 75 puntos no ardieron: *p* = 0, variabilidad 0, contribución 0. Este estrato no hace temblar la superficie.

### Qué nos puede engañar

- **Las etiquetas y los mapas salen del mismo satélite.** Las etiquetas las pusimos con imágenes Sentinel-2, y los mapas están hechos con Sentinel-2. Es decir, comprobamos si el índice coincide con lo que se ve a ojo en las mismas imágenes, no con lo que había sobre el terreno. Así está escrito en el protocolo [3]: el resultado es la concordancia con el mismo satélite.
- **Los puntos dudosos.** Si los seis resultaran ser de la misma clase, la superficie se desplazaría. Por eso calculamos las dos variantes.
- **El borde.** Un píxel de 20 m en el borde de la zona quemada a menudo ha ardido a medias. Aquí se equivocan tanto el mapa como la vista. El estrato «borde» está precisamente para medirlo.

## Cómo se hace

### Paso 1. Las etiquetas, a los puntos de la muestra

**Para qué.** En `check_points`, cada punto tiene su estrato (campo `layer`), pero la etiqueta está en los cuadros de `ref_units`. Los unimos: a cada punto, la etiqueta del cuadro en el que está.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `join attributes by location`; en el grupo `Vector general`, doble clic en `Join attributes by location` | la ventana `Join Attributes by Location` |
| 2 | `Join to features in` | `check_points` | |
| 3 | `Features they (geometric predicate)` | marcar solo `intersect` | |
| 4 | `By comparing to` | `ref_units` | |
| 5 | `Fields to add`, botón `…` | marcar solo `label_final`; volver con la flecha `<` | un campo elegido |
| 6 | `Join type` | `Take attributes of the first matching feature only (one-to-one)` | |
| 7 | `Discard records which could not be joined` | no marcarla | |
| 8 | `Joined layer` | dejar `[Create temporary layer]` | |
| 9 | ventana | `Run` | en la pestaña `Log`, una línea que dice que se han unido 225 objetos |
| 10 | ventana | `Close` | en `Layers`, una capa temporal nueva, `Joined layer` |

**Comprobación.** Botón derecho en `Joined layer` → `Open Attribute Table`: 225 filas, con los campos `layer` y `label_final`, y ninguna etiqueta vacía.

![Figura 1. La ventana Join Attributes by Location: Join to features in check_points; solo marcada la casilla intersect; By comparing to ref_units; Fields to add label_final; Join type Take attributes of the first matching feature only (one-to-one); Discard records which could not be joined sin marcar; Joined layer — temporal](../../images/ch05-08-join-labels.jpg)

*Figura 1. Las etiquetas de los cuadros, a los puntos de la muestra. Captura de pantalla de la autora, QGIS.*

![Figura 2. La pestaña Log de la ventana Join Attributes by Location: Execution completed, JOINED_COUNT: 225](../../images/ch05-08-join-log.jpg)

*Figura 2. Se han unido los 225 puntos. Captura de pantalla de la autora, QGIS.*

### Paso 2. Las respuestas de los dos mapas, a los puntos

**Para qué.** Tomar en cada punto el valor del mapa: 1, «quemado»; 0, «no quemado».

Primero, el mapa dNBR:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `sample raster`; en el grupo `Raster analysis`, doble clic en `Sample raster values` | la ventana `Sample Raster Values` |
| 2 | `Input layer` | `Joined layer` | |
| 3 | `Raster layer` | `burn_dnbr` | |
| 4 | `Output column prefix` | borrar lo que haya y escribir `dnbr_` | |
| 5 | `Sampled` | dejar `[Create temporary layer]` | |
| 6 | ventana | `Run` y después `Close` | una capa temporal nueva, `Sampled` |

Ahora, el mapa RBR, sobre esa capa nueva:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Sample raster values` (grupo `Raster analysis`) | la ventana `Sample Raster Values` |
| 2 | `Input layer` | `Sampled`, la capa de la ejecución anterior | |
| 3 | `Raster layer` | `burn_rbr` | |
| 4 | `Output column prefix` | borrar y escribir `rbr_` | |
| 5 | `Sampled` → botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `check_maps`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 6 | ventana | `Run` y después `Close` | una capa nueva, `check_maps` |
| 7 | panel `Layers` | botón derecho en las capas temporales `Sampled` y `Joined layer` → `Remove Layer…` | queda `check_maps` |

**Comprobación.** La tabla de `check_maps`: 225 filas y, al final, los campos `label_final`, `dnbr_1` y `rbr_1`. En los campos de los mapas solo hay 0 y 1. QGIS ha añadido al nombre del campo el número de la banda, `1`.

![Figura 3. La ventana Sample Raster Values: Input layer Joined layer, Raster layer burn_dnbr, Output column prefix dnbr_, Sampled — temporal](../../images/ch05-08-sample-dnbr.jpg)

*Figura 3. La respuesta del mapa dNBR en cada punto. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

### Paso 3. El recuento por estratos

**Para qué.** Contar cuántos puntos de cada estrato han caído en cada combinación «etiqueta — respuesta del mapa».

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `statistics by categories`; en el grupo `Vector analysis`, doble clic en `Statistics by categories` | la ventana `Statistics by Categories` |
| 2 | `Input layer` | `check_maps` | |
| 3 | `Field to calculate statistics on` | dejarlo vacío | solo habrá recuento |
| 4 | `Field(s) with categories`, botón `…` | marcar `layer`, `label_final` y `dnbr_1`; volver con la flecha `<` | tres campos elegidos |
| 5 | `Statistics by category` | dejar `[Create temporary layer]` | |
| 6 | ventana | `Run` y después `Close` | una tabla nueva, `Statistics by category` |
| 7 | panel `Layers` | botón derecho en ella → `Rename Layer`, escribir `count_dnbr`, `Return` | |
| 8 | panel `Layers` | botón derecho en `count_dnbr` → `Open Attribute Table`; clic en el encabezado `layer` para ordenar | ocho filas: estrato, etiqueta, respuesta del mapa y `count` |

El mismo recuento para RBR:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Statistics by categories` (grupo `Vector analysis`) | la ventana `Statistics by Categories` |
| 2 | `Input layer` | `check_maps` | |
| 3 | `Field to calculate statistics on` | dejarlo vacío | |
| 4 | `Field(s) with categories`, botón `…` | marcar `layer`, `label_final` y `rbr_1`; flecha `<` | |
| 5 | `Statistics by category` | dejar `[Create temporary layer]` | |
| 6 | ventana | `Run` y después `Close` | una tabla nueva |
| 7 | panel `Layers` | botón derecho → `Rename Layer`, escribir `count_rbr`, `Return` | |
| 8 | panel `Layers` | `count_rbr` → `Open Attribute Table`, ordenar por `layer` | ocho filas |

Tiene que salir así, tanto para dNBR como para RBR:

| estrato | etiqueta | mapa | puntos |
|---|---|---|---|
| `points_edge` | burnt | 1 | 38 |
| `points_edge` | unburnt | 0 | 29 |
| `points_edge` | unburnt | 1 | 4 |
| `points_edge` | unclear | 1 | 4 |
| `points_inside` | burnt | 1 | 71 |
| `points_inside` | unburnt | 0 | 2 |
| `points_inside` | unclear | 1 | 2 |
| `points_outside` | unburnt | 0 | 75 |

**Comprobación.** La suma de la columna es 225, y en cada estrato, 75.

Las dos tablas han coincidido fila por fila: en cada uno de los 225 puntos, los mapas dNBR y RBR han dicho lo mismo. Los umbrales los elegimos por separado para cada índice, pero en los puntos de la muestra la diferencia entre los mapas no se ha notado.

![Figura 4. La ventana Statistics by Categories: Input layer check_maps, Field to calculate statistics on vacío, Field(s) with categories layer, label_final, dnbr_1](../../images/ch05-08-count-settings.jpg)

*Figura 4. El recuento de puntos por estrato, etiqueta y respuesta del mapa. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

![Figura 5. La tabla count_dnbr: ocho filas — layer, label_final, dnbr_1, count; points_edge burnt 1 — 38, unburnt 0 — 29, unburnt 1 — 4, unclear 1 — 4; points_inside burnt 1 — 71, unburnt 0 — 2, unclear 1 — 2; points_outside unburnt 0 — 75](../../images/ch05-08-count-dnbr.jpg)

*Figura 5. El recuento para el mapa dNBR. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

![Figura 6. La tabla count_rbr: las mismas ocho filas con los mismos números, en la columna rbr_1](../../images/ch05-08-count-rbr.jpg)

*Figura 6. El recuento para el mapa RBR: el mismo, fila por fila. Captura de pantalla de la autora, QGIS. Datos: contains modified Copernicus Sentinel data (2026).*

### Paso 4. Resumimos el recuento sin lo «dudoso»

**Para qué.** Obtener la tabla de errores por estratos. Decir si el mapa acierta o no solo lo puede hacer un punto con una etiqueta clara, así que dejamos aparte los seis puntos dudosos.

Quitamos los seis puntos dudosos y repartimos los demás por estratos:

| estrato | puntos sin «dudoso» | mapa: zona quemada, etiqueta: zona quemada | mapa: zona quemada, etiqueta: no quemado | mapa: no quemado, etiqueta: zona quemada | mapa: no quemado, etiqueta: no quemado |
|---|---|---|---|---|---|
| dentro | 73 | 71 | 0 | 0 | 2 |
| borde | 71 | 38 | 4 | 0 | 29 |
| fuera | 75 | 0 | 0 | 0 | 75 |

No hay quemado no detectado en ningún estrato: la columna «mapa: no quemado, etiqueta: zona quemada» está vacía. Quemado de más: cuatro puntos en el borde. Y las dos manchas no quemadas dentro de la zona quemada, el mapa las ha visto bien.

### Paso 5. Proporciones con pesos

**Para qué.** Pasar el recuento de puntos a proporciones de superficie. En cada estrato hay 75 puntos, pero las superficies de los estratos son distintas, así que la proporción de cada estrato se multiplica por su peso.

Para cada estrato calculamos las proporciones y las multiplicamos por el peso. Con la calculadora:

| N.º | Qué calculamos | Operación | Resultado |
|---|---|---|---|
| 1 | dentro: proporción «mapa: zona quemada» | 71 / 73 = 0,9726; × 0,2814 | 0,2737 |
| 2 | dentro: proporción «mapa: zona quemada, etiqueta: zona quemada» | lo mismo: 71 / 73 = 0,9726; × 0,2814 | 0,2737 |
| 3 | borde: proporción «mapa: zona quemada» | (38 + 4) / 71 = 0,5915; × 0,0839 | 0,0496 |
| 4 | borde: proporción «mapa: zona quemada, etiqueta: zona quemada» | 38 / 71 = 0,5352; × 0,0839 | 0,0449 |
| 5 | fuera: proporciones «mapa: zona quemada» | 0 / 75 = 0 | 0 |
| 6 | toda el área: «mapa: zona quemada» | 0,2737 + 0,0496 + 0 | 0,3233 |
| 7 | toda el área: «mapa: zona quemada, etiqueta: zona quemada» | 0,2737 + 0,0449 + 0 | 0,3186 |
| 8 | toda el área: «etiqueta: zona quemada» | dentro, 71 / 73 × 0,2814 = 0,2737; borde, 38 / 71 × 0,0839 = 0,0449; fuera, 0; suma | 0,3186 |

### Paso 6. Tres exactitudes

**Para qué.** Sacar de las proporciones con pesos las tres exactitudes del mapa: los números con los que la regla decide si el mapa sirve.

| N.º | Exactitud | Operación | Resultado |
|---|---|---|---|
| 1 | del usuario | 0,3186 / 0,3233 | 0,9855 → **98,5 %** |
| 2 | del productor | 0,3186 / 0,3186 | 1,0000 → **100 %** |
| 3 | global | dentro, 73 / 73 × 0,2814 = 0,2814; borde, (38 + 29) / 71 = 0,9437, × 0,0839 = 0,0792; fuera, 75 / 75 × 0,6347 = 0,6347; suma | 0,9953 → **99,5 %** |

Para RBR, las cuentas son las mismas, y los números también: las tablas han coincidido.

### Paso 7. Elegimos el mapa

**Para qué.** Aplicar la regla escrita antes del cotejo. Elegir el mapa a ojo después de ver el resultado no se puede: así la comprobación empezaría a ajustarse a la respuesta.

| N.º | Pregunta | Respuesta |
|---|---|---|
| 1 | ¿Ha aprobado dNBR? (las dos exactitudes ≥ 85 %) | sí: 98,5 % y 100 % |
| 2 | ¿Ha aprobado RBR? | sí: 98,5 % y 100 % |
| 3 | la menor de las dos exactitudes | dNBR, 98,5 %; RBR, 98,5 % |
| 4 | diferencia | 0: menor que cualquier error |
| 5 | qué mapa se queda según la regla | **RBR** |

### Paso 8. La superficie que ha cartografiado el mapa

**Para qué.** Poner al lado de la estimación a partir de la muestra lo que ha cartografiado el mapa: cuántos de sus píxeles «quemado» hay en el área de comprobación. Un píxel del mapa mide 20 × 20 m = 400 m² = 0,04 ha.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Zonal statistics` (grupo `Raster analysis`) | la ventana `Zonal statistics` |
| 2 | `Input layer` | `check_area_1km` | |
| 3 | `Raster layer` | `burn_dnbr` | |
| 4 | `Raster band` | `Band 1 (Gray)` | |
| 5 | `Output column prefix` | borrar `_` y escribir `bd_` | |
| 6 | `Statistics to calculate`, botón `…` | marcar solo `Count` y `Sum`; flecha `<` | |
| 7 | `Outputs` → `Zonal Statistics` | dejar `[Create temporary layer]` | |
| 8 | ventana | `Run` y después `Close` | una capa temporal, `Zonal Statistics` |

Ahora lo mismo para el mapa RBR, sobre esa capa temporal:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Zonal statistics` (grupo `Raster analysis`) | la ventana `Zonal statistics` |
| 2 | `Input layer` | `Zonal Statistics`, la capa temporal de la ejecución anterior | |
| 3 | `Raster layer` | `burn_rbr` | |
| 4 | `Raster band` | `Band 1 (Gray)` | |
| 5 | `Output column prefix` | borrar y escribir `br_` | |
| 6 | `Statistics to calculate`, botón `…` | marcar solo `Count` y `Sum`; flecha `<` | |
| 7 | `Outputs` → `Zonal Statistics` | dejar `[Create temporary layer]` | |
| 8 | ventana | `Run` y después `Close` | una segunda capa temporal, `Zonal Statistics` |
| 9 | panel `Layers` | botón derecho en la segunda `Zonal Statistics` → `Open Attribute Table`, desplazarse a la derecha | `bd_count` 54141, `bd_sum` 17632, `br_count` 54141, `br_sum` 17697 |
| 10 | calculadora | 17632 × 0,04 y 17697 × 0,04 | dNBR, **705,3 ha**; RBR, **707,9 ha** |
| 11 | panel `Layers` | quitar las dos capas temporales `Zonal Statistics` (`Remove Layer…`) | |

**Comprobación.** 54141 píxeles × 0,04 = 2165,6 ha: casi exactamente la superficie del área de comprobación, 2165,22 ha; un píxel cuenta entero si su centro está dentro del área, así que en el borde la cuenta se aparta un poco de la superficie.

![Figura 7. La ventana Zonal statistics: Input layer check_area_1km, Raster layer burn_dnbr, Raster band Band 1 (Gray), Output column prefix bd_, Statistics to calculate Count, Sum](../../images/ch05-08-map-area.jpg)

*Figura 7. Cuántos píxeles «quemado» hay en el área de comprobación. Captura de pantalla de la autora, QGIS.*

### Paso 9. La superficie de la zona quemada a partir de la muestra y su «entre tanto y tanto»

**Para qué.** Calcular la superficie de la zona quemada con las etiquetas —que no depende de los errores del mapa— y su «entre tanto y tanto»: cuánto podría moverse esta estimación con otra muestra aleatoria de puntos.

Primero, la variante «lo dudoso es zona quemada». Entonces, puntos quemados: dentro, 71 + 2 = 73 de 75; en el borde, 38 + 4 = 42 de 75; fuera, 0 de 75.

| N.º | Qué calculamos | Operación | Resultado |
|---|---|---|---|
| 1 | proporción de zona quemada dentro | 73 / 75 | 0,9733 |
| 2 | proporción de zona quemada en el borde | 42 / 75 | 0,5600 |
| 3 | proporción de zona quemada en el área | 0,9733 × 0,2814 + 0,5600 × 0,0839 = 0,2739 + 0,0470 | 0,3209 |
| 4 | superficie | 0,3209 × 2165,22 | **694,8 ha** |
| 5 | variabilidad dentro | raíz de 0,9733 × 0,0267 | 0,1612 |
| 6 | variabilidad en el borde | raíz de 0,5600 × 0,4400 | 0,4964 |
| 7 | error estándar de la proporción dentro | 0,1612 / raíz de 74 (8,6023) | 0,0187 |
| 8 | error estándar de la proporción en el borde | 0,4964 / 8,6023 | 0,0577 |
| 9 | contribuciones de los estratos | 0,0187 × 0,2814 = 0,00526; 0,0577 × 0,0839 = 0,00484 | |
| 10 | error estándar de la proporción en el área | raíz de (0,00526² + 0,00484²) | 0,00715 |
| 11 | semiamplitud del intervalo | 1,96 × 0,00715 × 2165,22 | 30,3 ha |
| 12 | intervalo | 694,8 − 30,3 … 694,8 + 30,3 | **664,5 … 725,1 ha** |

Ahora, la variante «lo dudoso no es zona quemada»: dentro, 71 de 75; en el borde, 38 de 75.

| N.º | Qué calculamos | Operación | Resultado |
|---|---|---|---|
| 1 | proporción de zona quemada dentro | 71 / 75 | 0,9467 |
| 2 | proporción de zona quemada en el borde | 38 / 75 | 0,5067 |
| 3 | proporción de zona quemada en el área | 0,9467 × 0,2814 + 0,5067 × 0,0839 = 0,2664 + 0,0425 | 0,3089 |
| 4 | superficie | 0,3089 × 2165,22 | **668,8 ha** |
| 5 | variabilidad dentro | raíz de 0,9467 × 0,0533 | 0,2246 |
| 6 | variabilidad en el borde | raíz de 0,5067 × 0,4933 | 0,5000 |
| 7 | error estándar de la proporción dentro | 0,2246 / 8,6023 | 0,0261 |
| 8 | error estándar de la proporción en el borde | 0,5000 / 8,6023 | 0,0581 |
| 9 | contribuciones de los estratos | 0,0261 × 0,2814 = 0,00734; 0,0581 × 0,0839 = 0,00487 | |
| 10 | error estándar de la proporción en el área | raíz de (0,00734² + 0,00487²) | 0,00881 |
| 11 | semiamplitud del intervalo | 1,96 × 0,00881 × 2165,22 | 37,4 ha |
| 12 | intervalo | 668,8 − 37,4 … 668,8 + 37,4 | **631,4 … 706,2 ha** |

### Paso 10. Lo apuntamos en el diario

**Para qué.** Apuntar las exactitudes, la elección del mapa y las dos superficies. Sobre estos números se apoya la respuesta a la pregunta de si podemos fiarnos del método.

Abrimos `bustantigo/log.txt` y añadimos al final la fecha y nuestros números en lugar de `...`:

```
## Check of the burn maps against the labels — <date>
- labels joined to check_points (Join attributes by location, label_final); map values by Sample raster values; file work/check_maps.gpkg (225 points)
- counts by layer, label, map (Statistics by categories): dNBR and RBR identical at all 225 points: ...
- unclear units: ... (left out of the accuracies)
- weights: inside 0.2814, edge 0.0839, outside 0.6347
- dNBR: user's accuracy ..., producer's accuracy ..., overall ...
- RBR: user's accuracy ..., producer's accuracy ..., overall ...
- both pass (>= 0.85); kept: ... (rule written 25 December 2026, before the comparison)
- area mapped in the check area (Zonal statistics on check_area_1km, sum x 0.04 ha): dNBR ... ha, RBR ... ha
- burnt area from the sample: unclear as burnt ... ha (95 % interval ... to ...); unclear as unburnt ... ha (... to ...)
```

Guardamos el proyecto:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Project` | `Save` | el proyecto, guardado con la capa `check_maps` |

## Qué ha salido y qué significa

| | dNBR | RBR |
|---|---|---|
| Exactitud del usuario para la zona quemada | 98,5 % | 98,5 % |
| Exactitud del productor para la zona quemada | 100 % | 100 % |
| Exactitud global | 99,5 % | 99,5 % |
| Ha aprobado (las dos ≥ 85 %) | sí | sí |

**Los dos mapas han aprobado, y con margen.** De todo lo que el mapa ha llamado zona quemada, el 98,5 % ardió de verdad. Entre los puntos no hay nada de quemado no detectado. Los únicos errores son cuatro puntos del borde, donde el mapa ha dicho «zona quemada» y nosotros, por la imagen, decidimos «no quemado». En el borde, un píxel muchas veces ha ardido a medias, y es el sitio esperado para las dudas.

**¿Y si los puntos dudosos no ardieron?** El mapa ha llamado zona quemada a los seis puntos dudosos. En las exactitudes están apartados, como pide el protocolo. Comprobamos el peor caso para el mapa: contamos los seis como no quemados. Entonces el quemado de más no son cuatro puntos, sino diez, y la exactitud del usuario es del 94,9 % (error estándar de 1,9 puntos porcentuales); la exactitud del productor sigue en el 100 %. El criterio del 85 % se cumple también así. Esta comprobación la hemos añadido después del cotejo y no estaba en el protocolo; el número está apuntado en la tabla de resultados del repositorio del proyecto.

**El mapa RBR.** Los mapas han coincidido en los 225 puntos, así que, según la regla escrita antes del cotejo, se queda RBR.

**La superficie de la zona quemada.** A partir de la muestra, 694,8 ha si los puntos dudosos ardieron (con una probabilidad del 95 %, entre 664,5 y 725,1 ha), y 668,8 ha si no (entre 631,4 y 706,2 ha). El cálculo sin redondear los pasos intermedios da 694,9 y 668,9 ha; esos números están apuntados en el repositorio del proyecto. EFFIS registró este incendio con 700 ha: ese número está dentro de los dos intervalos.

El mapa RBR ha cartografiado 707,9 ha, algo más que la estimación a partir de la muestra. Así tiene que ser con sus errores: hay poco quemado de más (exactitud del usuario del 98,5 %) y nada de quemado no detectado. Si quitamos de lo cartografiado lo que sobra, 707,9 × 0,985 = 697 ha: cerca de la variante alta de la estimación y dentro de los dos intervalos.

Las exactitudes también tienen su error estándar: 0,7 puntos porcentuales la del usuario y 0,2 la global (el cálculo está en la tabla de resultados del repositorio del proyecto, `research/results/burn_map_check_2026.csv`). ¿Por qué entonces el intervalo de la superficie es tan ancho, si las exactitudes son altas? Casi toda la incertidumbre la da el borde: allí ardió la mitad de los puntos, la variabilidad es la mayor, y 75 puntos para 181 hectáreas no son muchos.

**Qué significa esto para el método.** El principio «la zona quemada es una fuerte caída de NBR entre dos imágenes» funciona en nuestras laderas: el mapa casi no deja zona quemada sin detectar y casi no se inventa zona quemada de más. Ahora sabemos hacer un mapa de la zona quemada, comprobarlo y dar su superficie con su «entre tanto y tanto», y podemos comprobar igual un mapa ajeno de zonas quemadas ya hecho.

**Límites.** Hemos comprobado el acuerdo del índice con lo que la vista ve en las mismas imágenes Sentinel-2. No es lo mismo que la verdad sobre el terreno: si la vista y el índice se equivocaran igual, no lo notaríamos. Una comprobación con la ortofoto de 2026, tomada unos meses después del incendio, sería independiente; cuando se publique, se podrá repetir en los mismos puntos.

## Tres preguntas

1. ¿Por qué no se pueden sumar sin más los puntos de estratos distintos?

   :::{dropdown} Respuesta
   En cada estrato hay 75 puntos, pero las superficies de los estratos son distintas. Un punto de fuera responde de un trozo siete veces y media mayor que un punto del borde. Por eso las proporciones se calculan en cada estrato y se suman con pesos: las proporciones de superficie.
   :::

2. ¿Por qué la superficie estimada a partir de la muestra es la misma para los dos mapas?

   :::{dropdown} Respuesta
   Se calcula con las etiquetas, en estratos construidos con el perímetro de EFFIS. El mapa no interviene en esta estimación. El mapa sirve para saber cuánta razón tiene.
   :::

3. ¿Por qué la contribución del estrato «fuera» al error de la superficie es cero?

   :::{dropdown} Respuesta
   Allí los 75 puntos no ardieron; la proporción es 0, y la variabilidad, la raíz de 0 × 1 = 0. Un estrato en el que todo es igual no añade incertidumbre. Pero eso no quiere decir que allí no haya ni un píxel quemado: 75 puntos pudieron no dar con él.
   :::

## Por qué podemos fiarnos

- **Las reglas están escritas antes del cotejo.** Los umbrales, antes de abrir las etiquetas. Cómo elegir el mapa, qué hacer con lo «dudoso» y cómo calcular la superficie, también antes del cotejo [4].
- **Las etiquetas se pusieron antes que los índices**, en dos rondas y en orden aleatorio.
- **Las cuentas cuadran:** 225 puntos, 75 por estrato; los pesos de los estratos suman 1.
- **Cada número está calculado a mano** a partir de las ocho filas de la tabla de recuento.
- **Qué no se ha comprobado.** El acuerdo con el terreno, no con el mismo satélite: eso solo lo dirá una imagen independiente.

## Dato curioso

Pesar las respuestas según el tamaño del estrato se inventó mucho antes que los satélites, para las encuestas. Esta historia ya la conocemos de cuando repartimos la muestra; ahora se ve qué es lo principal en ella. En 1936, la revista *Literary Digest* envió unos diez millones de cuestionarios antes de las elecciones presidenciales de Estados Unidos y recibió más de dos millones de respuestas. El pronóstico fracasó: los encuestados no se parecían al conjunto de los votantes. Ese mismo año, George Gallup, con una muestra mucho más pequeña, elegida de forma que los grupos entraran en ella en las proporciones correctas, acertó el ganador [6]. La moraleja es la misma que la nuestra: lo que importa no es cuántos puntos hay, sino si representan con honestidad cada parte del todo.

## Trucos de programador

- **Unión por ubicación.** `Join attributes by location` pasa campos de una capa a otra allí donde los objetos se cruzan. Un punto dentro de un cuadro recibe su etiqueta.
- **El valor de un ráster en un punto.** `Sample raster values` añade a la tabla de puntos el valor del ráster que hay debajo de cada punto. Al prefijo, QGIS le añade el número de la banda: `dnbr_1`.
- **Recuentos sin tablas.** `Statistics by categories` sin campo para la estadística simplemente cuenta cuántos registros hay en cada combinación de categorías. Es ya la tabla de errores por estratos.

## Términos nuevos

| Término | Qué es |
|---|---|
| peso del estrato | la proporción de superficie del estrato en el área de comprobación |
| estimación a partir de la muestra | un número para toda el área, calculado con puntos aleatorios |
| intervalo (95 %) | de «la estimación menos 1,96 errores estándar» a «la estimación más 1,96 errores estándar»; con una probabilidad del 95 %, la verdad está dentro |
| concordancia con el mismo satélite | una comprobación con etiquetas del mismo satélite que el mapa |
| `Join attributes by location` | herramienta de QGIS: pasa campos entre capas según su ubicación |
| `Sample raster values` | herramienta de QGIS: el valor de un ráster en cada punto |
| `Statistics by categories` | herramienta de QGIS: recuento y estadísticas por combinaciones de categorías |
| superficie cartografiada | la superficie de los píxeles «quemado» del mapa, sin corregir sus errores |

## Errores posibles

- **En `Joined layer` hay más de 225 filas.** En `Join type` está elegido `one-to-many`. Repite el paso 1 con `one-to-one`.
- **Parte de los puntos tienen `label_final` vacío.** En `Features they` no está `intersect`. Repite el paso 1.
- **En `check_maps`, los campos se llaman `SAMPLE_1`.** No se ha cambiado el prefijo. Repite el paso 2 con `dnbr_` y `rbr_`.
- **En la tabla de recuento no está el campo `layer`.** En el paso 3 no se ha marcado el campo `layer`. Repítelo con los tres campos.
- **La suma de los pesos no es 1.** No se ha dividido entre 2165,22. Vuelve a calcularlo.

## Ejercicio

Calcula la exactitud del usuario, la exactitud del productor y la superficie de la zona quemada como si sumáramos los puntos sin pesos, simplemente los 225 puntos juntos. Compáralas con el resultado de la lección.

:::{dropdown} Respuesta
Sin lo «dudoso» quedan 219 puntos; el mapa ha llamado zona quemada a 71 + 42 = 113, y de ellos acertó en 109. Exactitud del usuario, 109 / 113 = 96,5 %; del productor, 109 / 109 = 100 %. La proporción de zona quemada por puntos es 109 / 219 = 0,498, y la superficie, 0,498 × 2165,22 = 1078 ha: una vez y media más que con los estratos. La razón: en el borde y dentro hay tantos puntos como fuera, aunque fuera está casi dos tercios de la superficie. Sin pesos, la muestra «cree» que alrededor hay mucha más zona quemada de la que hay.
:::

## Lo que ya sabemos hacer

- Unir capas por ubicación y tomar el valor de un ráster en unos puntos.
- Calcular la tabla de errores por estratos de la muestra.
- Calcular las exactitudes de un mapa con los pesos de los estratos.
- Estimar una superficie a partir de la muestra y darla con su intervalo «entre tanto y tanto».
- Elegir un mapa con una regla escrita de antemano.

## Qué hemos guardado

- `bustantigo/work/check_maps.gpkg`: 225 puntos con la etiqueta y las respuestas de los dos mapas;
- el proyecto `bustantigo.qgz`, con la capa `check_maps` (las tablas `count_dnbr` y `count_rbr` son temporales: sus números están apuntados en el diario);
- `bustantigo/log.txt`: las exactitudes, la elección del mapa y la superficie con su intervalo.

## Fuentes

1. Olofsson P., Foody G. M., Herold M., Stehman S. V., Woodcock C. E., Wulder M. A. 2014. Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148: 42–57. https://doi.org/10.1016/j.rse.2014.02.015. Manuscrito abierto: <https://nottingham-repository.worktribe.com/output/728216>
2. Stehman S. V. 2014. Estimating area and map accuracy for stratified random sampling when the strata are different from the map classes. *International Journal of Remote Sensing* 35: 4923–4939. https://doi.org/10.1080/01431161.2014.930207
3. Repositorio del proyecto: protocolo de comprobación del mapa, `research/validation-protocol.md`.
4. Repositorio del proyecto: decisiones, `research/decisions.md`, 24 y 25 de diciembre de 2026.
5. Parks S. A., Dillon G. K., Miller C. 2014. A new metric for quantifying burn severity: the relativized burn ratio. *Remote Sensing* 6(3): 1827–1844. https://doi.org/10.3390/rs6031827
6. Squire P. 1988. Why the 1936 Literary Digest poll failed. *Public Opinion Quarterly* 52(1): 125–133. https://doi.org/10.1086/269085
