---
title: "5.1 Cómo se comprueba un mapa"
---

> **Ruta de la investigación.** Etapa 5 de 8: comprobación del método. Las imágenes «antes» y «después» están en una sola malla, y sabemos con qué bandas buscar la zona quemada. Hoy apuntamos la regla con la que decidiremos si nos podemos fiar de nuestro mapa de la zona quemada. Saber comprobar un mapa de zonas quemadas nos hará falta también después: el calendario del fuego lo montaremos a partir de un mapa de zonas quemadas ya hecho, y también hay que comprobarlo.

## Dónde estamos

Elegimos un par de imágenes Sentinel-2, del 3 y del 10 de abril, las llevamos a una sola malla de 20 m y miramos qué le hizo el fuego a la reflectancia. En el punto de la zona quemada, el `NIR` bajó cinco veces, `B12` casi no cambió y la ladera no quemada de al lado siguió como estaba. La zona quemada hay que buscarla por el cambio entre fechas.

Dentro de unos pasos tendremos el mapa del incendio de 2026: cada píxel de 20 m recibirá una respuesta, «quemado» o «no quemado». Pero ese mapa no lo necesitamos por la superficie de un incendio. Es la comprobación del método: si sabemos encontrar lo quemado por el cambio entre imágenes y cuánto nos equivocamos. El mismo principio está en la base del mapa de zonas quemadas ya hecho con el que montaremos el calendario del fuego, y en él se apoya toda la respuesta de la investigación. El calendario tendrá además su propia comprobación.

La regla de «qué se considera un buen mapa» hay que apuntarla antes de que exista el mapa. Si no, a cualquier mapa es fácil llamarlo bueno.

La pregunta de hoy: **¿qué significa que un mapa es exacto, y por qué no nos basta con la proporción total de sitios acertados?**

## Qué tendremos al final

- La capa `check_area_1km`: el área dentro de la cual comprobaremos el mapa.
- Dos matrices de error, calculadas con nuestras propias manos, para dos mapas imaginarios.
- El criterio con el que aceptaremos o no el método, apuntado en el diario antes del mapa.
- Saber leer una matriz de error y calcular con ella tres medidas de exactitud.

## Preparación

- QGIS con el proyecto `bustantigo.qgz`, que tiene la capa `effis_294223`.
- `Project` → `Properties…` → `General` → `Measurements`: `Ellipsoid`, `WGS 84`; `Units for area measurement`, `Hectares`.
- Una calculadora y el fichero `bustantigo/log.txt`.

## Investigación

**Para qué lo necesita el proyecto.** El método que comprobamos dibujará la zona quemada de 2026, y saber comprobar un mapa de zonas quemadas nos hará falta también después: el calendario del fuego lo montaremos a partir de un mapa ya hecho, y también hay que comprobarlo. Los errores que veamos aquí indicarán dónde puede equivocarse también el calendario del fuego y, de ahí, las respuestas. Se puede equivocar de dos maneras, y cada una hace un daño distinto.

- **Omitir zona quemada.** El sitio ardió, y en el mapa no aparece. En el calendario tendrá menos incendios de los que hubo. Peor aún: puede acabar entre los sitios no quemados con los que comparamos.
- **Añadir zona quemada por error.** El sitio no ardió, y el mapa dice que sí. El calendario le atribuirá un incendio que no existió.

Necesitamos una regla que detecte los dos errores.

**Qué se sabe ya.** Un mapa se comprueba así [1]. Tomamos sitios en los que conocemos la verdad: miramos las imágenes a ojo y decidimos si el sitio ardió o no. Son los **datos de referencia**. Después ponemos al lado lo que dice el mapa y lo que dicen los datos de referencia. Sale una **matriz de error**.

| | en realidad, zona quemada | en realidad, no quemada |
|---|---|---|
| **mapa: zona quemada** | acierto | zona quemada añadida por error |
| **mapa: no quemada** | zona quemada omitida | acierto |

Con ella se calculan tres números [1]:

- **Exactitud global**: la proporción de sitios acertados, es decir, las dos casillas de «acierto» divididas entre el total.
- **Exactitud del usuario** para la zona quemada: qué proporción de lo que el mapa llamó zona quemada ardió de verdad. Una persona toma el mapa, va a un sitio marcado como quemado y quiere saber con qué frecuencia encontrará allí zona quemada. Cuanta más zona quemada añadida por error, más baja es.
- **Exactitud del productor** para la zona quemada: qué proporción de la zona quemada real ha encontrado el mapa. Cuanta más zona quemada omitida, más baja es.

**Opciones para el criterio.**

1. **Exactitud global de al menos el 85 %.** Un solo número, fácil de explicar. Su punto débil: mezcla los dos errores y no dice cuál de ellos hay.
2. **Exactitud del usuario y exactitud del productor para la zona quemada, cada una de al menos el 85 %.** Dos números, y cada uno responde de un error.
3. **Kappa.** Aparece a menudo en artículos antiguos. Olofsson y sus coautores aconsejan no usarla: no dice ni la superficie ni qué errores tiene el mapa [1].

**Nuestra elección y por qué.** La segunda opción. Está escrita en el protocolo de comprobación y en el plan de la investigación desde antes de que existiera un solo mapa o un solo punto [2, 3]. La exactitud global también la calcularemos y la mostraremos, pero no decidiremos con ella. Por qué, lo veremos hoy con números.

¿Por qué el 85 %, y no el 80 o el 90? Es un acuerdo, no una ley de la naturaleza. La cifra viene de la clasificación estadounidense de usos del suelo de 1976 para mapas hechos con imágenes. Allí hay dos condiciones: una exactitud de al menos el 85 % y una exactitud parecida en las distintas clases [4]. La segunda condición es la que cumplimos al mirar por separado la clase «zona quemada».

**Cómo lo comprobaremos hoy.** Todavía no tenemos ni el mapa real ni los datos de referencia. Por eso haremos un experimento mental. Supondremos que el perímetro de EFFIS es la verdad. Es un supuesto solo para hoy: sabemos que el borde del perímetro no es exacto. A cambio, con él podemos medir en QGIS todas las casillas de la matriz de error. Y construiremos dos mapas imaginarios que se equivocan de forma distinta:

- **el ancho**: con el borde desplazado 120 m hacia fuera, seis píxeles de 20 m;
- **el estrecho**: con el borde metido otros 120 m hacia dentro.

Los dos se equivocan en el borde, y no por casualidad. El borde es el punto más débil de cualquier mapa de zona quemada: un píxel del límite está medio quemado y medio no.

**Qué nos puede engañar.**

- **Tomar el experimento mental por una comprobación.** Los números de hoy no dicen nada de si el perímetro de EFFIS o nuestro método son buenos. Solo muestran cómo se comportan las tres medidas de exactitud.
- **El área de comprobación decide cuánta tierra «fácil» hay en la matriz.** Cuanto más ancha es la franja alrededor de la zona quemada, más sitios no quemados hay, y cualquier mapa los acierta. La exactitud global sube, aunque el mapa no haya mejorado. Por eso el área la tomamos del protocolo: el perímetro de EFFIS y 1 km alrededor [3]. No la elegimos nosotros.

## Cómo se hace

### Paso 1. El área de comprobación: el perímetro y 1 km alrededor

**Para qué.** El método puede dibujar zona quemada también fuera del perímetro, así que comprobamos en un área más amplia. La herramienta `Buffer` construye alrededor de un objeto una franja del ancho que le digamos y devuelve un polígono nuevo que incluye el propio objeto.

**Data:** `work/effis_294223.gpkg`, WGS 84 / UTM zona 29 (`EPSG:32629`), unidades en metros; ancho de la franja, 1000 m [3].

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | menú `Processing` → `Toolbox` | — | a la derecha, el panel `Processing Toolbox` |
| 2 | campo de búsqueda del panel | `Buffer`; doble clic en `Buffer`, bajo `Vector geometry` | la ventana `Buffer` |
| 3 | `Input layer` | `effis_294223`; `Selected features only`, sin marcar | |
| 4 | `Distance` | `1000`, unidades `meters` | |
| 5 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2`, como vienen al abrir | |
| 6 | `Dissolve result` | sin marcar | |
| 7 | `Buffered` → botón `…` → `Save to File…` | carpeta `bustantigo/work/`, nombre `check_area_1km`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 8 | `Open output file after running algorithm` | marcada | |
| 9 | `Run` y después `Close` | — | la capa `check_area_1km` en el panel de capas |

**Comprobación.** En el mapa, un polígono grande repite la forma de la zona quemada y se separa de su borde por todos los lados.

### Paso 2. La superficie del área de comprobación

**Para qué.** Con superficies montaremos la matriz de error. La primera es la superficie de toda el área.

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | botón derecho en `check_area_1km` | `Open Attribute Table` | la tabla de la capa |
| 2 | menú `Layer` | `Toggle Editing` | modo de edición |
| 3 | barra de la tabla | `Open Field Calculator` | la ventana de la calculadora |
| 4 | `Create a new field` | marcado | |
| 5 | `Output field name` | `buffer_area_ha` | |
| 6 | `Output field type` | `Decimal number (real)` | |
| 7 | cuadro de la expresión | `$area` | `Preview` muestra la superficie |
| 8 | `OK`; menú `Layer` → `Toggle Editing` → `Save` | — | columna nueva guardada |

El nombre del campo es largo a propósito. En la tabla ya está el campo `AREA_HA` de la base de EFFIS, y GeoPackage no distingue mayúsculas de minúsculas: no aceptará el nombre `area_ha`.

**Comprobación.** En la columna `buffer_area_ha` pone `2165.226`. En la columna `area_ell_ha` sigue estando 700.18: es la superficie del propio perímetro. Cerramos la tabla y la volvemos a abrir: la columna `buffer_area_ha` sigue ahí, así que el cambio está guardado en el fichero.

![Figura 1. Tabla de la capa check_area_1km: a la derecha, la columna nueva buffer_area_ha con la superficie del área de comprobación, 2165,23 ha; al lado, area_ell_ha, la superficie del propio perímetro, 700,18 ha.](../../images/ch05-01-check-area-table.jpg)

*Figura 1. La superficie del área de comprobación en la tabla de la capa. Captura de pantalla de la autora, QGIS.*

De aquí salen los primeros números. La zona quemada según el perímetro de EFFIS: 700,18 ha. El área de comprobación: 2165,23 ha. La parte no quemada: 2165,23 − 700,18 = 1465,05 ha. La zona quemada ocupa 700,18 / 2165,23 = 32,3 % del área, y el resto, el 67,7 %.

### Paso 3. El mapa ancho: el borde 120 m hacia fuera

**Para qué.** Construir un mapa imaginario que dibuja la zona quemada con margen de sobra, y medirlo.

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Buffer` | la ventana `Buffer` |
| 2 | `Input layer` | `effis_294223` | |
| 3 | `Distance` | `120`, unidades `meters` | |
| 4 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2` | |
| 5 | `Dissolve result` | sin marcar | |
| 6 | `Buffered` | dejar `[Create temporary layer]` | |
| 7 | `Run` y después `Close` | — | la capa `Buffered` |
| 8 | botón derecho en `Buffered` → `Rename Layer` | `map_wide` y después `Return` (Windows, Linux: `Enter`) | la capa `map_wide` |
| 9 | botón derecho en `map_wide` | `Open Attribute Table`; menú `Layer` → `Toggle Editing` | modo de edición |
| 10 | `Open Field Calculator` | `Create a new field`; nombre `buffer_area_ha`; tipo `Decimal number (real)`; expresión `$area` | |
| 11 | `OK`; menú `Layer` → `Toggle Editing` → `Save` | — | columna guardada |

**Comprobación.** `buffer_area_ha`: `872.092` (cerramos y abrimos la tabla: la columna sigue ahí). En el mapa, `map_wide` sobresale del borde de `effis_294223` con una franja estrecha por todos los lados.

### Paso 4. El mapa estrecho: el borde 120 m hacia dentro

**Para qué.** Construir un mapa que dibuja la zona quemada muy ajustada y pierde el borde. Si el ancho de la franja es negativo, `Buffer` mete el borde hacia dentro.

| N.º | Dónde | Qué poner | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Buffer` | la ventana `Buffer` |
| 2 | `Input layer` | `effis_294223` | |
| 3 | `Distance` | `-120`, unidades `meters`; el signo menos es obligatorio | |
| 4 | `Segments`, `End cap style`, `Join style`, `Miter limit` | `5`, `Round`, `Round`, `2` | |
| 5 | `Dissolve result` | sin marcar | |
| 6 | `Buffered` | dejar `[Create temporary layer]` | |
| 7 | `Run` y después `Close` | — | la capa `Buffered` |
| 8 | botón derecho en `Buffered` → `Rename Layer` | `map_narrow` y después `Return` (`Enter`) | la capa `map_narrow` |
| 9 | botón derecho en `map_narrow` | `Open Attribute Table`; menú `Layer` → `Toggle Editing` | modo de edición |
| 10 | `Open Field Calculator` | `Create a new field`; nombre `buffer_area_ha`; tipo `Decimal number (real)`; expresión `$area` | |
| 11 | `OK`; menú `Layer` → `Toggle Editing` → `Save` | — | columna guardada |

**Comprobación.** `buffer_area_ha`: `533.824` (cerramos y abrimos la tabla: la columna sigue ahí). Hacemos clic en `map_narrow` con la herramienta `Identify Features` y desplegamos `(Derived)`: `Parts`, 2. El perímetro era de una sola pieza, y el mapa estrecho se ha partido en dos. En algún sitio la zona quemada tiene menos de 240 m de ancho, y al meter el borde por los dos lados se ha cortado.

![Figura 2. El área de comprobación (marrón), el mapa ancho, el perímetro de EFFIS (línea azul) y el mapa estrecho (rojo) sobre la imagen; a la derecha, la ventana Identify Results del mapa estrecho: superficie de 534 ha, Parts 2.](../../images/ch05-01-three-outlines.jpg)

*Figura 2. El área de comprobación y los dos mapas imaginarios alrededor del perímetro de EFFIS. Captura de pantalla de la autora, QGIS. Perímetro © European Union, EFFIS; fondo: contains modified Copernicus Sentinel data (2026).*

### Paso 5. Dos matrices de error

**Para qué.** Poner las superficies en matrices y calcular las tres medidas para cada mapa. Calculamos con la calculadora: lo importante es ver de dónde sale cada número.

**Data** (con dos decimales): área, 2165,23 ha; zona quemada, 700,18 ha; no quemada, 1465,05 ha; mapa ancho, 872,09 ha; mapa estrecho, 533,82 ha.

**El mapa ancho** cubre todo el perímetro. Lo que sobra es la franja de fuera: 872,09 − 700,18 = 171,91 ha. Lo bien clasificado como no quemado: 1465,05 − 171,91 = 1293,14 ha.

| ancho, ha | en realidad, zona quemada | en realidad, no quemada | total |
|---|---|---|---|
| **mapa: zona quemada** | 700,18 | 171,91 | 872,09 |
| **mapa: no quemada** | 0 | 1293,14 | 1293,14 |
| **total** | 700,18 | 1465,05 | 2165,23 |

- exactitud del usuario = 700,18 / 872,09 = 80,3 %;
- exactitud del productor = 700,18 / 700,18 = 100 %;
- exactitud global = (700,18 + 1293,14) / 2165,23 = 92,1 %.

**El mapa estrecho** está entero dentro del perímetro: no tiene nada de sobra. Lo omitido: 700,18 − 533,82 = 166,36 ha.

| estrecho, ha | en realidad, zona quemada | en realidad, no quemada | total |
|---|---|---|---|
| **mapa: zona quemada** | 533,82 | 0 | 533,82 |
| **mapa: no quemada** | 166,36 | 1465,05 | 1631,41 |
| **total** | 700,18 | 1465,05 | 2165,23 |

- exactitud del usuario = 533,82 / 533,82 = 100 %;
- exactitud del productor = 533,82 / 700,18 = 76,2 %;
- exactitud global = (533,82 + 1465,05) / 2165,23 = 92,3 %.

**Comprobación.** En cada matriz, la fila «total» y la columna «total» suman la superficie del área: 872,09 + 1293,14 = 2165,23 y 533,82 + 1631,41 = 2165,23.

### Paso 6. Un mapa que no ve nada

**Para qué.** Llevar el razonamiento al extremo. ¿Qué dirá la exactitud global de un mapa sin ninguna zona quemada? No hace falta construirlo.

Si el mapa dice «no quemada» en todas partes, acierta en toda la parte no quemada y falla en toda la zona quemada:

- exactitud global = 1465,05 / 2165,23 = 67,7 %;
- exactitud del productor = 0 / 700,18 = 0 %;
- la exactitud del usuario no se puede calcular: el mapa no ha llamado zona quemada a ningún sitio.

**Comprobación.** La exactitud global del mapa vacío es igual a la proporción de tierra no quemada del segundo paso, el 67,7 %.

### Paso 7. Lo apuntamos

Al final de `bustantigo/log.txt`:

```
## How a map is checked — <today's date>
- area checked (validation protocol, section 1): EFFIS 294223 + 1 km = work/check_area_1km.gpkg, ... ha (ellipsoid WGS 84)
- burnt by EFFIS outline ... ha (...%), unburnt ... ha (...%)
- thought experiment (EFFIS outline taken as truth, edge moved by 120 m = 6 pixels):
  wide map ... ha: user's ...%, producer's 100%, overall ...%
  narrow map ... ha: user's 100%, producer's ...%, overall ...%
  empty map: overall ...%, producer's 0%
- criterion: burnt class user's >= 85% and producer's >= 85%; overall accuracy reported, not used for the decision
- written before any burn map, sample or label
```

En lugar de `...` escribimos nuestros números. Las capas `map_wide` y `map_narrow` son temporales: al cerrar QGIS, avisará de que se perderán. Ya no nos hacen falta. La capa `check_area_1km` está en un fichero y se queda.

## Qué ha salido y qué significa

| mapa | exactitud del usuario | exactitud del productor | exactitud global |
|---|---|---|---|
| ancho, +120 m | 80,3 % | 100 % | 92,1 % |
| estrecho, −120 m | 100 % | 76,2 % | 92,3 % |
| vacío | — | 0 % | 67,7 % |

Los dos mapas se equivocan en sentidos opuestos, y su exactitud global es casi la misma: 92,1 % y 92,3 %. Con la regla antigua, «exactitud global de al menos el 85 %», los dos pasarían. Con la nuestra no pasa ninguno: el ancho tiene una exactitud del usuario del 80,3 %, y el estrecho, una exactitud del productor del 76,2 %.

Además, la exactitud global no deja ver qué error tiene el mapa. Y para el calendario del fuego esa es la pregunta principal: el mapa ancho atribuye a los sitios incendios de más, y el estrecho esconde lo quemado entre lo no quemado.

El mapa vacío ha sacado un 67,7 % sin dibujar nada. La exactitud global se alimenta de la tierra no quemada que rodea la zona quemada.

**Para la investigación.** Tenemos el área de comprobación y un criterio apuntado antes del mapa. El paso siguiente es lanzar puntos aleatorios en esta área y conocer la verdad en cada uno.

**Límite del resultado.** Es un experimento mental. El perímetro de EFFIS lo hemos tomado por la verdad solo por hoy. De la exactitud real del método, estos números no dicen nada.

## Tres preguntas

1. ¿Por qué el mapa ancho tiene una exactitud del productor del 100 %, si es un mal mapa?

   :::{dropdown} Respuesta
   Porque ha cubierto toda la zona quemada real: no omite nada. Su error es otro, la zona quemada añadida por error, y ese lo muestra la exactitud del usuario.
   :::

2. ¿Qué le pasará a la exactitud global del mapa vacío si ampliamos el área de comprobación de 1 km a 5 km?

   :::{dropdown} Respuesta
   Subirá. Habrá mucha más tierra no quemada, y la zona quemada seguirá siendo la misma. Pero el mapa no habrá mejorado.
   :::

3. ¿Por qué el criterio hay que apuntarlo antes del mapa, y no después?

   :::{dropdown} Respuesta
   Porque después es fácil elegir una regla con la que el mapa obtenido parezca bueno. Una regla escrita de antemano no se puede elegir a medida.
   :::

## Por qué podemos fiarnos

- **Los datos.** El perímetro es el registro 294223 de EFFIS, el mismo que medimos antes. La superficie sobre el elipsoide coincide con la anterior: 700,18 ha.
- **Comprobaciones sobre la marcha.** Las sumas de las dos matrices coinciden con la superficie del área. La exactitud global del mapa vacío coincide con la proporción de tierra no quemada.
- **Qué no se ha comprobado.** Cuánto se parece el propio perímetro de EFFIS a la zona quemada real. Eso lo mostrará la comprobación con puntos.

## Dato curioso

La cifra del 85 % es casi cuarenta años más antigua que los satélites Sentinel. En 1976, el Servicio Geológico de Estados Unidos publicó un sistema de clasificación de usos del suelo para imágenes. Entre sus condiciones, la primera es una exactitud de reconocimiento de al menos el 85 %, y la segunda, una exactitud parecida en las distintas categorías [4]. Entonces se trataba de fotografías aéreas y de los primeros satélites Landsat. La cifra arraigó y todavía sirve de umbral en muchos trabajos, aunque la segunda mitad de la regla se recuerda menos.

## Términos nuevos

| Término | Qué es |
|---|---|
| datos de referencia (reference data) | sitios en los que la verdad se conoce por una fuente más fiable que el mapa |
| matriz de error (error matrix) | tabla de «lo que dice el mapa» frente a «lo que hay en realidad» |
| exactitud global (overall accuracy) | proporción de sitios acertados en toda el área |
| exactitud del usuario (user's accuracy) | proporción de verdad en lo que el mapa ha llamado una clase |
| exactitud del productor (producer's accuracy) | proporción de una clase que el mapa ha encontrado |
| búfer (buffer) | franja de un ancho dado alrededor de un objeto; con signo menos, hacia dentro |

## Errores posibles

- **`Buffer` ha dado un polígono enorme que ocupa medio mapa.** En `Distance` no hay `meters`, sino grados: se ha elegido una capa en grados. Hace falta `effis_294223` en UTM.
- **El mapa estrecho ha salido más grande que el perímetro.** Se les ha olvidado el signo menos delante de `120`.
- **La calculadora de campos dice que ese campo ya existe.** El nombre `area_ha` coincide con `AREA_HA`. Llámalo `buffer_area_ha`.

## Ejercicio

Construye los mismos dos mapas con un error de borde de 60 m, tres píxeles, en lugar de 120. Calcula para cada uno la exactitud del usuario, la del productor y la global. ¿Cumplen nuestro criterio?

:::{dropdown} Respuesta
El mapa ancho, 791,01 ha; exactitud del usuario, 700,18 / 791,01 = 88,5 %; global, 95,8 %. El estrecho, 609,40 ha; exactitud del productor, 609,40 / 700,18 = 87,0 %; global, 95,8 %. Los dos lo cumplen, pero por poco. El criterio tolera un error de borde de unos tres píxeles, y no tolera uno de seis.
:::

## Lo que ya sabemos hacer

- Construir una franja alrededor de un objeto, y hacia dentro, con la herramienta `Buffer`.
- Montar una matriz de error a partir de superficies.
- Calcular la exactitud del usuario, la exactitud del productor y la exactitud global.
- Explicar por qué la exactitud global no sirve como único criterio.

## Qué hemos guardado

- `work/check_area_1km.gpkg`: el área de comprobación.
- La anotación en `log.txt`, con los números del experimento mental y el criterio.

## Fuentes

Lectura de apoyo: QGIS Documentation. User Manual, Processing algorithms: Vector geometry → Buffer; Vector overlay → Difference; Working with the Attribute Table → Field Calculator. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> — consultado el 20 de diciembre de 2026.

1. Olofsson P. et al. 2014. Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment* 148: 42–57. DOI 10.1016/j.rse.2014.02.015. Manuscrito abierto: <https://nottingham-repository.worktribe.com/output/728216>
2. Repositorio del proyecto: plan de la investigación, `research/analysis-plan.md`.
3. Repositorio del proyecto: protocolo de comprobación del mapa de la zona quemada, `research/validation-protocol.md`.
4. Anderson J. R. et al. 1976. A Land Use and Land Cover Classification System for Use with Remote Sensor Data. U.S. Geological Survey Professional Paper 964. <https://pubs.usgs.gov/pp/0964/report.pdf> (consultado el 18 de diciembre de 2026)
