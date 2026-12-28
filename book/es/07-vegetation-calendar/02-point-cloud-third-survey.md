---
title: "7.2 La nube de puntos del tercer vuelo"
site:
  hide_footer_links: true
---

> **Ruta de la investigación.** Etapa 7 de 8: calendario de la vegetación. Tenemos la altura de la vegetación de dos vuelos láser, los de 2012 y 2020–21, y sabemos que no se pueden comparar directamente: el primero casi no ve la vegetación baja. Hoy tomamos el tercer vuelo. De él no hay un mapa de alturas ya hecho: hay los propios puntos. Calculamos la altura nosotros, y lo hacemos de modo que el tercer vuelo se pueda poner honradamente junto al segundo.

## Dónde estamos

En la lección anterior tomamos los rásteres ya hechos de la altura de la vegetación y encontramos lo principal: en el terreno del estudio, el primer vuelo encontró algo por encima del suelo en el 7,7 % de la superficie; el segundo, en el 60,8 %. Decidimos que la respuesta sobre la vuelta del matorral se apoyará en el segundo y el tercer vuelo.

El tercer vuelo se hizo sobre Asturias de mayo de 2024 a febrero de 2026. Es cinco veces más denso que el segundo: cinco puntos por metro cuadrado en lugar de uno. Pero todavía no hay un ráster ya hecho de la altura de la vegetación. El IGN ha publicado aquello con lo que se hacen esos rásteres: la nube de puntos.

La pregunta de la lección: **¿cómo sacamos nosotros la altura de la vegetación de una nube de puntos, y cómo hacemos que un vuelo de cinco puntos por metro sea comparable con uno de un punto?**

## Para qué sirve a la investigación

Necesitamos el matorral en la tercera fecha, lo más cerca posible del incendio de 2026. Es lo último que el avión vio en la ladera antes del fuego.

Pero la lección anterior nos enseñó a ser prudentes: cuanto más denso es el vuelo, más vegetación baja encuentra. Si calculamos sin más el matorral con cinco puntos por metro y lo comparamos con el segundo vuelo, volveremos a tomar la diferencia entre aparatos por crecimiento. Por eso en el plan está escrito de antemano: los puntos del tercer vuelo primero se aclaran hasta la densidad del segundo, un punto por metro cuadrado, y solo después se calcula la altura [1].

## Qué tendremos al final

- Trece hojas de la nube de puntos del tercer vuelo en la carpeta `data/lidar3_<date>/`. En la lección trabajamos con una: `PNOA_2024_AST_688-4802_H29_NPC01.LAZ`, que contiene el centro de la zona quemada.
- `work/pc3_crs.laz`: la misma hoja con el sistema de coordenadas anotado.
- `work/pc3_thin.laz`: la hoja aclarada hasta un punto por metro cuadrado.
- `work/pc3_hag.laz`: la hoja aclarada en la que cada punto lleva, en lugar de la altura sobre el mar, la altura sobre el terreno.
- `work/n_veg_2024.tif`, `work/n_h05_2024.tif`, `work/n_h5_2024.tif`: tres rásteres contadores en la malla de 2,5 m: cuántos puntos de vegetación hay en la celda, cuántos de ellos están a 0,5 m o más y cuántos a 5 m o más.
- `work/veg_class_2024.tif`: la clase de cada celda: sin vegetación, bajo, matorral, árboles.
- La fecha del vuelo sobre nuestra hoja, leída en los propios puntos.

Qué aprendemos: a leer una nube de puntos, a calcular la altura sobre el terreno, a aclarar un vuelo y a convertir los puntos en un ráster de modo que caiga en la malla de nuestros rásteres anteriores.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el proyecto tienen que estar las capas de la lección anterior: `veg_height_2021`, `shrub_2021` y también `square_10km`, `land_10km` y el contorno de la zona quemada, `effis_294223`.
- El fichero `work/effis_294223_wgs84.geojson`: el contorno de la zona quemada en grados, para buscar en la página del CNIG.
- Unos 1,5 GB de espacio en el disco: 0,9 GB las hojas y otro tanto los ficheros de trabajo.
- Una calculadora.
- Tiempo: dos horas y media. De ellas, media hora de descarga y unos veinte minutos en los que el ordenador calcula solo.

## Investigación

### Qué es una nube de puntos

En la lección anterior vimos cómo mide la altura un láser desde un avión: destello, retorno, tiempo de viaje. Cada retorno da un punto con tres coordenadas. Todos los puntos juntos son la nube de puntos (point cloud).

El ráster de altura con el que trabajamos es un resultado ya elaborado: alguien decidió qué puntos son vegetación y anotó en cada celda un solo número. En la nube nadie ha decidido nada por nosotros. Allí están los propios puntos, millones, y cada uno lleva anotadas, además de las coordenadas, varias propiedades. Nos hacen falta tres:

| Propiedad | Qué es |
|---|---|
| `Z` | altura del punto sobre el mar, en metros |
| `Classification` | clase del punto: a qué lo atribuyó el programa (suelo, vegetación, edificio) |
| `GpsTime` | el instante en que el aparato recogió el retorno. Con él se puede saber el día del vuelo |

### Las clases de los puntos

La clase es un número. Qué significa cada número está escrito en las especificaciones del IGN para el tercer vuelo [2]:

| Clase | Nombre | Qué entra en ella |
|---|---|---|
| 1 | sin clasificar | lo que el programa no pudo atribuir con seguridad a ninguna clase |
| 2 | suelo | puntos de la superficie del terreno, también bajo la vegetación |
| 3 | vegetación baja | menos de 1 m sobre el suelo |
| 4 | vegetación media | de 1 m a menos de 3 m |
| 5 | vegetación alta | de 3 m en adelante |
| 6 | construcciones | edificios |
| 7 | ruido | puntos que no pueden existir: muy por debajo del suelo o muy arriba en el aire |

Dos detalles que nos importan.

El primero: los puntos a menos de 15 cm del suelo no cuentan como vegetación [2]. Una hierba de un palmo, para el láser, es suelo. Ya vimos la huella de esta regla: en los rásteres de la lección anterior, la altura más pequeña era 0,1 m, no cero.

El segundo: los límites de las clases del IGN, 1 m y 3 m, no coinciden con los nuestros, 0,5 m y 5 m. Por eso no se pueden usar las clases 3, 4 y 5 ya hechas como «bajo, matorral, árbol». De ellas tomamos una sola cosa: «esto es vegetación». Y la altura de cada punto la calculamos nosotros.

### Qué significa NPC01 en el nombre del fichero

Nuestro fichero se llama `PNOA_2024_AST_688-4802_H29_NPC01.LAZ`. `NPC01` es la primera clasificación de la nube, automática. El IGN la llama provisional: está hecha deprisa, por un programa, y sirve de base para la definitiva [3]. Para Asturias todavía no hay definitiva.

Es una limitación, y la apuntamos: las clases de nuestro fichero las puso un programa; ninguna persona las ha revisado.

### La altura sobre el terreno

En la nube, cada punto lleva la altura sobre el mar. Un punto en la rama de un arbusto de la ladera es, por ejemplo, 912,4 m. Necesitamos otro número: cuánto más alto está ese punto que el suelo que tiene debajo.

Se hace así. El programa toma solo los puntos de la clase 2, el suelo, y tiende sobre ellos una superficie de triángulos: cada tres puntos de suelo vecinos son los vértices de un triángulo. Sale un modelo del suelo sin vegetación. Después, para cada punto de la nube, el programa mira sobre qué triángulo está y resta la altura del triángulo en ese lugar de la altura del punto.

Un ejemplo. Punto del arbusto: 912,4 m sobre el mar. Suelo debajo, según el triángulo: 911,1 m. Altura sobre el terreno: 912,4 − 911,1 = 1,3 m.

A esta magnitud la llaman height above ground, HAG para abreviar.

### Para qué aclarar

El segundo vuelo tiene un punto por metro cuadrado. El tercero, cinco. Un arbusto de medio metro de ancho puede quedar sin tocar en el segundo vuelo, y el tercero lo tocará casi seguro. Si los comparamos tal cual, en el tercero saldrá más matorral aunque en la ladera no haya cambiado nada.

Para que los dos vuelos vean la ladera con la misma agudeza, dejamos del tercero uno de cada cinco puntos. Había cinco puntos por metro; quedará uno.

El orden importa. Primero aclaramos y después calculamos la altura sobre el terreno. Así el suelo y la vegetación se construyen con los mismos puntos escasos, como ocurriría en un vuelo de un punto por metro.

### Cómo sacar de los puntos la clase de la celda

En el plan de la investigación está escrito: la altura de la celda es la altura del punto de vegetación más alto que hay en ella [1]. Después, según la altura, se pone la clase: menos de 0,5 m, bajo; de 0,5 a 5 m, matorral; de 5 m en adelante, árboles.

Fijémonos en una cosa sencilla. «El punto más alto de la celda no baja de 0,5 m» es lo mismo que «en la celda hay al menos un punto que no baja de 0,5 m». Así que no hace falta buscar la altura máxima. Basta con contar puntos. Para cada celda de 2,5 × 2,5 m contamos tres números:

| Contador | Qué calculamos |
|---|---|
| `n_veg` | cuántos puntos de vegetación hay en la celda, de cualquier altura |
| `n_h05` | cuántos de ellos están a 0,5 m o más |
| `n_h5` | cuántos de ellos están a 5 m o más |

Y leemos la clase:

| `n_veg` | `n_h05` | `n_h5` | Clase | Qué es |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | no hay puntos de vegetación |
| más de 0 | 0 | 0 | 1 | hay vegetación, toda por debajo de 0,5 m: bajo |
| más de 0 | más de 0 | 0 | 2 | el punto más alto está entre 0,5 y 5 m: matorral |
| más de 0 | más de 0 | más de 0 | 3 | hay un punto a 5 m o más: árboles |

Miremos la última columna de números. La clase es sencillamente la cantidad de contadores que son mayores que cero: ninguno, clase 0; uno, clase 1; dos, clase 2; tres, clase 3. Lo aprovecharemos en la calculadora ráster.

La clase 0 es aquí lo mismo que la celda vacía en los rásteres de la lección anterior: el láser no encontró nada a más de 15 cm del suelo.

### Una sola malla con los rásteres anteriores

El ráster nuevo tiene que caer en la malla de los rásteres `veg_height_2012` y `veg_height_2021`: celda sobre celda. Si no, no se pueden comparar celda a celda.

Las líneas de la malla de nuestros rásteres pasan por coordenadas múltiplos de 2,5 m. Lo comprobamos: el borde oeste del ráster `veg_height_2021` es 683467,5. Dividimos por 2,5: 683467,5 / 2,5 = 273387, un número entero. Las hojas de la nube de puntos están cortadas por kilómetros enteros: nuestra hoja empieza en x = 688000. 688000 / 2,5 = 275200, también entero. Así que, si empezamos la malla nueva en la esquina de la hoja, sus líneas coincidirán con las de los rásteres anteriores. En el paso 9 se lo diremos a la herramienta con un número.

### Qué nos puede engañar

- **Las clases las puso un programa.** NPC01 es una clasificación provisional. Una piedra o un poste puede atribuirlos a la vegetación, y un arbusto bajo, al suelo.
- **Aclarar no convierte el tercer vuelo en el segundo.** Igualamos el número de puntos, pero los aparatos son distintos: otro láser, otra altura de vuelo, otro año. Aclarar quita la causa principal de las diferencias, pero no todas.
- **La época del año.** Nuestra hoja se voló en verano; lo leeremos en los puntos. El helecho está alto en verano y en invierno no está. En qué mes se hizo el segundo vuelo sobre nuestra hoja, no lo sabemos.
- **Una hoja no es la respuesta.** Trabajamos con un kilómetro cuadrado para aprender. La respuesta de la investigación se calcula con todos los parches de la zona.

## Todo el camino de la lección en un relato

El orden es el mismo que en la lección anterior: descargar, cargar, comprobar, trabajar.

1. **Descargamos** las hojas de la nube de puntos del tercer vuelo que toca el contorno de la zona quemada: son trece.
2. **Cargamos** en el proyecto una hoja, la del centro de la zona quemada, y damos a la capa un nombre corto.
3. **La comprobamos**: cuántos puntos, qué bordes, qué sistema de coordenadas, qué clases.
4. **Anotamos el sistema de coordenadas**: en el fichero no estaba.
5. **Miramos** la nube: las clases en el mapa, la ladera en corte y el día del vuelo.
6. **Aclaramos**: dejamos uno de cada cinco puntos.
7. **Calculamos la altura sobre el terreno** de cada punto.
8. **Hacemos el índice** de la nube: hace falta para que el ráster caiga en nuestra malla.
9. **Contamos los puntos en las celdas**: tres rásteres contadores.
10. **Sumamos los contadores en la clase** de cada celda.
11. **Calculamos las superficies** de las clases en la hoja.
12. **Apuntamos** lo hecho en el diario.

Cómo se llaman las capas en esta lección:

| Nombre corto de la capa | Qué es |
|---|---|
| `pc3_688_4802` | la hoja de la nube de puntos tal como se descargó. `pc3`: point cloud, tercer vuelo; `688_4802`: número de la hoja |
| `pc3_crs` | la misma hoja con el sistema de coordenadas anotado |
| `pc3_thin` | la hoja aclarada hasta un punto por metro cuadrado |
| `pc3_hag` | la hoja aclarada, con la altura sobre el terreno en lugar de la altura sobre el mar |
| `pc3_hag_vpc` | el índice de `pc3_hag` |
| `n_veg_2024` | cuántos puntos de vegetación hay en la celda |
| `n_h05_2024` | cuántos de ellos están a 0,5 m o más |
| `n_h5_2024` | cuántos de ellos están a 5 m o más |
| `veg_class_2024` | clase de la celda: 0, 1, 2 o 3 |

En los nombres pone 2024: nuestra hoja se voló en julio de 2024; lo veremos en el paso 5.

## Cómo se hace

Todas las herramientas están en QGIS, en el panel `Processing Toolbox`. Si no se ve: menú `Processing` → `Toolbox`.

Una regla para toda la lección. Cuando guardamos una nube de puntos en un fichero, en la ventana de guardar elegimos siempre el tipo de fichero con la extensión `.laz`, no `.copc.laz`. La razón la explicamos en el paso 6.

### Paso 1. Descargamos las hojas de la nube de puntos

**Qué hacemos y para qué.** Tomamos la nube de puntos de la fuente original, el mismo Centro de Descargas del CNIG. El camino es conocido: subimos el contorno de la zona quemada, elegimos el producto y la página muestra las hojas que toca el contorno.

**Datos**

- **Nube de puntos PNOA-LiDAR, tercera cobertura.** Puntos de vuelo láser con clases. Densidad de 5 puntos por metro cuadrado. La clasificación NPC01 es automática y provisional [2, 3].
- **De dónde:** Centro de Descargas del CNIG, búsqueda por mapa; el producto es la nube de puntos LiDAR de la tercera cobertura.
- **Cuándo se descargó en el libro:** el 27 de diciembre de 2026.
- **La hoja** es un cuadrado de 1 × 1 km. Formato LAZ: es el formato LAS comprimido, el habitual para nubes de puntos.
- **Dónde está en nuestro disco:** `bustantigo/data/lidar3_<date>/`, por ejemplo `lidar3_2026-12-27`.
- **Cuánto:** trece hojas, unos 0,9 GB en total.
- **Licencia:** CC BY 4.0, en las condiciones del CNIG. La atribución exacta de este producto la tomamos de su página en el sitio del CNIG.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | navegador | abrir <https://centrodedescargas.cnig.es/CentroDescargas/buscar-mapa> | la página de búsqueda por mapa; a la izquierda, el panel `Ámbito geográfico` |
| 2 | panel `Ámbito geográfico` | pulsar el icono con el rótulo `Cargar fichero` → `Examinar` → elegir el fichero `bustantigo/work/effis_294223_wgs84.geojson` | en el mapa, el contorno de la zona quemada |
| 3 | lista `Producto` | en el grupo `Modelos Digitales de Elevaciones`, elegir la línea `LiDAR - 3ª Cobertura (2022-2025)` | producto elegido |
| 4 | el mismo panel | pulsar `Ver en mapa` | la página `LiDAR - 3ª Cobertura (2022-2025): 13 ficheros`: una tabla con las columnas `Nombre`, `Formato`, `Fecha`, `Densidad`, `MB`, `Acciones`, `Descarga`; en la columna `Fecha`, `2024`; en la columna `Densidad`, `5 ptos/m2` |
| 5 | lista de ficheros, columna `Descarga` | pulsar, uno tras otro, la flecha `Descargar` de cada uno de los trece ficheros | trece ficheros en la carpeta de descargas |
| 6 | Finder (Windows: Explorador; Linux: el gestor de archivos) | en la carpeta `bustantigo/data/`, crear la carpeta `lidar3_<date>`, por ejemplo `lidar3_2026-12-27`; pasar a ella los trece ficheros | los ficheros en su sitio |

En la página los nombres están escritos con guiones, por ejemplo `PNOA-2024-AST-688-4802-H29-NPC01.LAZ`; los ficheros descargados se llaman igual, pero con guion bajo. El tamaño de la columna `MB` de la página es un poco menor que el de nuestra tabla: la página cuenta megabytes de 1024 × 1024 bytes, y Finder, de un millón.

Estos son los trece ficheros:

| N.º | Fichero | Tamaño, MB |
|---|---|---|
| 1 | `PNOA_2024_AST_687-4801_H29_NPC01.LAZ` | 52,5 |
| 2 | `PNOA_2024_AST_687-4802_H29_NPC01.LAZ` | 40,0 |
| 3 | `PNOA_2024_AST_687-4803_H29_NPC01.LAZ` | 107,9 |
| 4 | `PNOA_2024_AST_687-4804_H29_NPC01.LAZ` | 107,1 |
| 5 | `PNOA_2024_AST_688-4800_H29_NPC01.LAZ` | 44,6 |
| 6 | `PNOA_2024_AST_688-4801_H29_NPC01.LAZ` | 55,0 |
| 7 | `PNOA_2024_AST_688-4802_H29_NPC01.LAZ` | 29,4 |
| 8 | `PNOA_2024_AST_688-4803_H29_NPC01.LAZ` | 83,3 |
| 9 | `PNOA_2024_AST_688-4804_H29_NPC01.LAZ` | 82,1 |
| 10 | `PNOA_2024_AST_689-4801_H29_NPC01.LAZ` | 102,7 |
| 11 | `PNOA_2024_AST_689-4802_H29_NPC01.LAZ` | 53,4 |
| 12 | `PNOA_2024_AST_689-4803_H29_NPC01.LAZ` | 85,5 |
| 13 | `PNOA_2024_AST_689-4804_H29_NPC01.LAZ` | 62,8 |

Cómo se lee el nombre del fichero:

| Parte del nombre | Qué significa |
|---|---|
| `PNOA_2024` | el proyecto PNOA y el año; nuestra hoja se voló en 2024, lo comprobaremos en el paso 5 |
| `AST` | Asturias |
| `688-4802` | número de la hoja: el borde oeste de la hoja es x = 688 km; el borde norte, y = 4802 km. La hoja va de 688000 a 689000 en x y de 4801000 a 4802000 en y |
| `H29` | huso UTM 29 |
| `NPC01` | la primera clasificación de los puntos, automática |

El centro de la zona quemada de 2026 es el punto 688474, 4801954. En x está entre 688000 y 689000; en y, entre 4801000 y 4802000. Así que cae en la hoja `688-4802`. Con ella trabajamos.

Los ficheros tienen tamaños distintos, aunque las hojas tienen la misma superficie. No es un error: el número de puntos de cada hoja es distinto. En el bosque, un destello da varios retornos —de ramas a distinta altura y del suelo—, y salen más puntos. Nuestra hoja es la más pequeña de las trece.

**Comprobación.** En la carpeta `data/lidar3_<date>/` hay trece ficheros `.LAZ`; entre ellos, `PNOA_2024_AST_688-4802_H29_NPC01.LAZ`, de unos 29 MB.

**Qué vimos y qué significa.** El tercer vuelo sobre nuestra ladera existe y está publicado. Las trece hojas cubren la zona quemada de 2026 y una franja alrededor, no todo el cuadrado de 10 × 10 km: la página mostró solo las hojas que toca el contorno de la zona quemada.

![Figura 1. La página del CNIG: LiDAR - 3ª Cobertura (2022-2025), 13 ficheros; la tabla de ficheros con el año 2024 y la densidad de 5 ptos/m2.](../../images/ch07-02-01-cnig-list.jpg)

*Figura 1. Las trece hojas del tercer vuelo que toca el contorno de la zona quemada. Captura de pantalla de la autora, Centro de Descargas del CNIG.*

### Paso 2. Cargamos la hoja en el proyecto y le damos un nombre corto

**Qué hacemos y para qué.** En la lección trabajamos con una hoja, así que cargamos un fichero. Los otros doce se quedan en la carpeta. Como en la lección anterior, damos enseguida a la capa un nombre corto; el fichero del disco conserva el suyo.

Primero preparamos el lugar de trabajo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | QGIS | abrir el proyecto `bustantigo/project_qgis/bustantigo.qgz` | el proyecto abierto |
| 2 | menú `View` | `Hide All Layers` | el mapa vacío; las capas siguen en su sitio, sin marca |
| 3 | panel `Layers` | marcar la capa `effis_294223` | en el mapa, el contorno de la zona quemada |
| 4 | panel `Layers` | botón derecho en `effis_294223` → `Zoom to Layer(s)` | el contorno de la zona quemada a toda pantalla |

Ahora, el fichero:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Layer` → `Add Layer` | `Add Point Cloud Layer…` | la ventana `Data Source Manager` en la pestaña `Point Cloud` |
| 2 | campo `Point cloud dataset(s)`, botón `…` | abrir la carpeta `bustantigo/data/lidar3_<date>/` y elegir un solo fichero, `PNOA_2024_AST_688-4802_H29_NPC01.LAZ` → `Open` | en el campo, la ruta a ese fichero |
| 3 | ventana | `Add` y después `Close` | en el panel `Layers`, una capa nueva: `PNOA_2024_AST_688-4802_H29_NPC01`; abajo, en la ventana de QGIS, avanza una barra de progreso |
| 4 | ventana de QGIS | esperar a que la barra llegue al final | la capa dibujada con puntos |
| 5 | panel `Layers` | botón derecho en esa capa → `Rename Layer`, escribir `pc3_688_4802`, `Return` (Windows y Linux: `Enter`) | la capa se llama `pc3_688_4802` |

| Fichero en `data/lidar3_<date>/` | Nombre de la capa en el proyecto |
|---|---|
| `PNOA_2024_AST_688-4802_H29_NPC01.LAZ` | `pc3_688_4802` |

Qué era esa barra. El fichero LAZ está escrito como una lista seguida de puntos, en el orden del vuelo. Para dibujar deprisa millones de puntos, QGIS los reparte una vez por celdas y guarda junto a nuestro fichero una copia terminada en `.copc.laz`. Nuestro fichero no cambia. La copia no la tocamos: sin ella, QGIS tendría que repartir los puntos de nuevo la próxima vez.

Junto al nombre de la capa puede haber un icono con un signo de interrogación, y la capa puede caer no sobre la zona quemada, sino a un lado. No es un error de carga, sino el primer hallazgo: el fichero no lleva anotado el sistema de coordenadas. Lo resolvemos en los dos pasos siguientes.

**Comprobación.** Llevamos el ratón a la capa `pc3_688_4802` y lo dejamos quieto un segundo: en el rótulo está la ruta del fichero, que termina en `688-4802_H29_NPC01.LAZ`.

**Qué vimos y qué significa.** Una nube de puntos es una capa como un ráster o un vector, solo que está dibujada con puntos sueltos. El cuadrado se parece a una fotografía aérea, y no es casualidad: cada punto lleva anotado el color que la cámara del avión tomó en el mismo vuelo, y QGIS pinta los puntos con ese color. Lo claro es hierba y suelo desnudo; lo verde oscuro y azulado, arbustos y sombra.

![Figura 2. La capa pc3_688_4802 dentro del contorno de la zona quemada: un cuadrado de 1 × 1 km dibujado con puntos en el color de la cámara.](../../images/ch07-02-02-sheet-loaded.jpg)

*Figura 2. La hoja de la nube de puntos en el proyecto. La línea azul es el contorno de la zona quemada de 2026. Captura de pantalla de la autora, QGIS. Datos: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 3. Comprobamos la hoja: la ficha de la nube

**Qué hacemos y para qué.** Como con un ráster, primero leemos qué hay en el fichero. De una nube de puntos necesitamos cuatro cosas:

- **cuántos puntos tiene**: de ello depende la densidad;
- **los bordes de la hoja**: si de verdad es nuestro kilómetro cuadrado;
- **el sistema de coordenadas**;
- **qué clases hay y cuántos puntos tiene cada una**.

Las tres primeras las da la herramienta `Point cloud information`:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `point cloud information`; doble clic en `Point cloud information` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `pc3_688_4802` | |
| 3 | `Layer information` | dejar `[Save to temporary file]` | es una consulta para una sola vez; no hace falta guardarla |
| 4 | ventana | `Run` y después `Close` | a la derecha se abre el panel `Results Viewer`, con la línea `Layer information` |
| 5 | panel `Results Viewer` | clic en la línea `Layer information` | se abre la página con la ficha |

En la página leemos:

| Línea | Qué pone | Qué significa |
|---|---|---|
| primera línea | `LAS 1.4` | versión del formato |
| `count` | `5343324` | la hoja tiene 5 343 324 puntos |
| `extent` | `688000 4801000 714.048` y `688999.99 4801999.99 1081.733` | el punto más al suroeste y el punto más al noreste: x de 688000 a 689000, y de 4801000 a 4802000, altura de 714 a 1082 m sobre el mar |
| `crs` | `(unknown)` | el fichero no lleva anotado el sistema de coordenadas |
| `Attributes` | la lista de propiedades; entre ellas, `Z`, `Classification`, `GpsTime` | lo que está anotado en cada punto |

Ahora, las clases. Las muestra la ventana de propiedades de la capa:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `pc3_688_4802` → `Properties…` | la ventana `Layer Properties` |
| 2 | ventana, lista de la izquierda | pestaña `Statistics` | arriba, la tabla `Attribute Statistics`; debajo, la tabla `Classification Statistics` |
| 3 | tabla `Classification Statistics` | leer las columnas `Count` y `%` | los números de la tabla de abajo |
| 4 | ventana | `Cancel` | la ventana cerrada |

| Clase | Cómo se llama en la ventana | `Count` | `%` |
|---|---|---|---|
| 1 | `Unclassified` | 89753 | 9,2 |
| 2 | `Ground` | 501507 | 51,6 |
| 3 | `Low Vegetation` | 368844 | 38,0 |
| 4 | `Medium Vegetation` | 8704 | 0,9 |
| 5 | `High Vegetation` | 155 | 0,02 |
| 7 | `Low Point (Noise)` | 2250 | 0,2 |

Debajo de la tabla hay una línea pequeña: `Note: The displayed statistics are estimated based on sampling data from the dataset and it is not guaranteed to be accurate!` Es importante. QGIS no contó las clases con los 5,3 millones de puntos, sino con una parte: la que apartó para dibujar deprisa; en la columna `Count` la suma no llega al millón. Por eso es una estimación. Las partes las da de forma aproximada, y el número exacto de puntos de cada clase no lo da. El recuento exacto de los puntos de vegetación lo sacaremos nosotros en el paso 9.

**Comprobación con cuentas.** La hoja es un cuadrado de 1000 × 1000 m, es decir, 1 000 000 m². Puntos: 5 343 324. Densidad: 5 343 324 / 1 000 000 = 5,3 puntos por metro cuadrado. Se prometían cinco: cuadra.

**Qué vimos y qué significa.** Tres cosas.

La hoja es la nuestra: sus bordes coinciden con lo que leímos en el nombre del fichero.

El fichero no tiene sistema de coordenadas. Lo sabemos por el nombre: `H29` es el huso UTM 29, y los datos españoles están en el sistema ETRS89. Es `EPSG:25829`, el mismo que el de los rásteres de la lección anterior. Lo anotamos en el paso siguiente.

Y las clases. Cerca de la mitad de los puntos son suelo; más de un tercio, vegetación baja de menos de un metro. La vegetación media y la alta suman alrededor del uno por ciento. Ya con esta tabla se ve qué ladera era antes del incendio de 2026: casi todo lo que crecía en ella medía menos de un metro.

![Figura 3. La ventana Layer Properties, pestaña Statistics: las tablas Attribute Statistics y Classification Statistics; abajo, la línea que avisa de que los números son una estimación por muestreo.](../../images/ch07-02-03-statistics.jpg)

*Figura 3. Las clases de los puntos según la estimación de QGIS. La línea de abajo de la ventana avisa: los números se han calculado con una parte de los puntos. Captura de pantalla de la autora, QGIS. Datos: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 4. Anotamos el sistema de coordenadas

**Qué hacemos y para qué.** Los puntos están en las coordenadas correctas, pero el fichero no dice en qué sistema están esas coordenadas. Por eso QGIS no sabe dónde poner la capa, y los rásteres que hagamos con ella también se quedarían sin sistema.

La herramienta `Assign projection` no recalcula nada. No mueve los puntos: solo añade al fichero el nombre del sistema, como la nota «metros, ETRS89, huso 29» en el margen de un plano. El resultado lo guardamos en un fichero nuevo en `work/`: el fichero descargado se queda como llegó.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `assign projection`; en la lista, bajo el título de las nubes de puntos, doble clic en `Assign projection` | la ventana `Assign Projection` con el campo `Desired CRS` |
| 2 | `Input layer` | elegir `pc3_688_4802` | |
| 3 | `Desired CRS`, icono para elegir el sistema, a la derecha | en la búsqueda, escribir `25829`; elegir `ETRS89 / UTM zone 29N`, `EPSG:25829` → `OK` | en el campo, `EPSG:25829 - ETRS89 / UTM zone 29N` |
| 4 | `Output layer`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `pc3_crs`, tipo de fichero con la extensión `.laz` (no `.copc.laz`) → `Save` | en el campo, la ruta a `work/pc3_crs.laz` |
| 5 | ventana | `Run`, esperar cerca de un minuto y después `Close` | en el panel `Layers`, una capa nueva: `pc3_crs` |
| 6 | panel `Layers` | quitar la marca de `pc3_688_4802` | en el mapa queda `pc3_crs` |

En QGIS hay dos herramientas con el nombre `Assign projection`: una para rásteres y otra para nubes de puntos. Hace falta la que tiene en su ventana el campo `Desired CRS` y cuyo `Input layer` admite la capa `pc3_688_4802`. Si en la lista de `Input layer` no hay nubes de puntos, se ha abierto la otra herramienta.

**Comprobación.** Botón derecho en `pc3_crs` → `Properties…` → pestaña `Information`: en el apartado del sistema de coordenadas pone `EPSG:25829 - ETRS89 / UTM zone 29N`. `Cancel`. En el mapa, la capa es un cuadrado sobre el contorno de la zona quemada: en el campo `Coordinate` escribimos `688474,4801954`, `Return`; el centro de la zona quemada queda dentro del cuadrado, cerca de su borde norte.

**Qué vimos y qué significa.** La misma hoja, los mismos puntos, pero ahora el propio fichero dice dónde está. En adelante trabajamos solo con `pc3_crs`.

![Figura 4. La capa pc3_crs sobre el contorno de la zona quemada; el punto amarillo, el centro de la zona quemada, junto al borde norte de la hoja.](../../images/ch07-02-04-crs.jpg)

*Figura 4. La hoja con el sistema de coordenadas anotado. El centro de la zona quemada es el punto amarillo, junto al borde norte. Captura de pantalla de la autora, QGIS. Datos: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 5. Miramos la nube: las clases, el corte y el día del vuelo

**Qué hacemos y para qué.** Antes de calcular, miramos los puntos de tres maneras. Desde arriba: dónde hay suelo y dónde vegetación. De lado: cómo quedan los puntos sobre la ladera. Y leemos la hora de un punto para saber cuándo voló el avión justo sobre nuestra hoja.

Vista desde arriba:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `pc3_crs` → `Properties…` → pestaña `Symbology` | arriba, la lista de modos de dibujo; ahora está elegido `RGB`: el color de la cámara |
| 2 | la lista de arriba de la pestaña | elegir `Classification` → `OK` | los puntos, coloreados por clases |
| 3 | panel `Layers` | clic en la flecha a la izquierda de `pc3_crs` para desplegar la leyenda | la lista de clases con sus colores: `Ground`, `Low Vegetation`, `Medium Vegetation`, `High Vegetation` y otras |
| 4 | línea inferior de la ventana de QGIS, campo `Coordinate` | escribir `688474,4801954`, `Return` | el centro de la zona quemada en el centro del mapa |
| 5 | línea inferior, campo `Scale` | escribir `1:500`, `Return` | se ven los puntos uno a uno |

Vista de lado:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `View` | `Elevation Profile` | abajo, en la ventana, se abre el panel `Elevation Profile` |
| 2 | panel `Elevation Profile`, lista de capas de la izquierda | marcar solo `pc3_crs` | |
| 3 | panel `Elevation Profile`, botones de arriba | pulsar `Capture Curve` | el cursor sobre el mapa pasa a ser una cruz |
| 4 | mapa | clic a la izquierda del centro del mapa y después más a la derecha, a unos cincuenta metros; terminar con el botón derecho del ratón | en el mapa, una línea; en el panel, el corte de la ladera por esa línea |

La hora del vuelo:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | clic en `pc3_crs` para que quede seleccionada | |
| 2 | barra de herramientas | activar `Identify Features` (el icono con la flecha y la letra «i») | |
| 3 | mapa | clic en cualquier punto cerca del centro del mapa | en el panel `Identify Results`, las propiedades de ese punto |
| 4 | panel `Identify Results` | buscar las dos líneas `GpsTime` | en la primera, fecha y hora: `2024-07-22T16:54:…Z`; en la segunda, un número cercano a `405702442` |

QGIS ya ha pasado la hora del punto a fecha: 22 de julio de 2024, 16:54 en tiempo universal. En la línea de debajo está la misma hora como número, tal como está escrita en el fichero. Comprobamos el paso nosotros para entender qué número es.

Qué número es. Los aparatos de vuelo láser cuentan el tiempo en segundos según los relojes de los satélites GPS. La cuenta empieza en la medianoche del 6 de enero de 1980 y, para que los números sean más cortos, se les ha restado mil millones [4]. Devolvemos los mil millones y pasamos los segundos a años:

| N.º | Qué calculamos | Operación | Resultado |
|---|---|---|---|
| 1 | segundos desde el 6 de enero de 1980 | 405 702 443 + 1 000 000 000 | 1 405 702 443 |
| 2 | días (un día tiene 86 400 segundos) | 1 405 702 443 / 86 400 | 16 269,7 |
| 3 | años (un año tiene de media 365,25 días) | 16 269,7 / 365,25 | 44,54 |
| 4 | año | 1980,01 + 44,54 | 2024,55 |

2024,55 es la mitad de 2024 más otra vigésima parte de año: la segunda mitad de julio. La cuenta exacta por el calendario da el 22 de julio de 2024.

Añadimos a `bustantigo/log.txt`:

```
## Third laser survey: flight date of sheet 688-4802 — <date>
- GpsTime of points near 688474, 4801954: about 405702442 (adjusted standard GPS time); Identify Results shows 2024-07-22T16:54Z
- 405702443 + 1000000000 s from 6 January 1980 = 22 July 2024
- the date is written before any vegetation height of this survey is read
```

**Qué vimos y qué significa.**

Desde arriba: casi toda la hoja son dos colores mezclados, suelo y vegetación baja. La vegetación media y la alta son puntos sueltos y grupos pequeños.

De lado: abajo hay una franja densa de puntos, el suelo; va inclinada: es la ladera. Encima, muy cerca, puntos de vegetación desperdigados. Casi no hay puntos altos. Así ve el láser la ladera que hasta ahora solo habíamos mirado desde arriba.

El día del vuelo: 22 de julio de 2024. Es verano, con la vegetación en pleno desarrollo. Y es un año y ocho meses antes del incendio del 6 de abril de 2026. El tercer vuelo es la última mirada a la ladera antes del fuego, pero no la víspera: en ese tiempo la vegetación siguió creciendo.

![Figura 5. Arriba, el mapa con la línea del corte; a la derecha, Identify Results con la línea GpsTime 2024-07-22T16:54; abajo, el panel Elevation Profile: una franja inclinada de puntos, la ladera.](../../images/ch07-02-05-profile-gpstime.jpg)

*Figura 5. El corte de la ladera y la hora de un punto. Abajo, la ladera de lado: una franja densa de puntos sube de izquierda a derecha. A la derecha, las propiedades de un punto: clase `2 (Ground)` y hora `2024-07-22T16:54`. Captura de pantalla de la autora, QGIS. Datos: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 6. Aclaramos: uno de cada cinco puntos

**Qué hacemos y para qué.** Igualamos el tercer vuelo con el segundo en número de puntos: había 5,3 puntos por metro cuadrado; dejamos uno. La herramienta `Thin (by skipping points)` recorre el fichero en orden y toma uno de cada cinco puntos; los demás los salta.

Por qué uno de cada cinco y no «un 20 % al azar». Un fichero normal de nube guarda los puntos en el orden en que los anotó el vuelo. Uno de cada cinco puntos en ese orden es un vuelo aclarado de manera uniforme, más o menos como si el aparato hubiera destellado cinco veces menos. Y esa selección se repite: quien tome el mismo fichero obtendrá los mismos puntos.

Y aquí está la razón de la regla del `.laz`. Un fichero `.laz` normal guarda los puntos en el orden del vuelo. Un fichero `.copc.laz` los reparte por celdas para dibujarlos deprisa, y el orden sale un poco distinto cada vez que se guarda. «Uno de cada cinco» de un fichero así son cada vez puntos distintos, y los números de la lección dejan de repetirse. Lo comprobamos: con un fichero `.laz`, el aclarado dio tres veces lo mismo; con `.copc.laz`, dos resultados distintos.

Y una advertencia honrada. Incluso con el fichero `.laz`, los números de distintas personas pueden separarse un poco: la capa `pc3_crs` sale de una capa que QGIS, al cargarla, ya había repartido a su manera. A nosotros, dos pasadas de la lección nos dieron 12,0 % y 12,1 % de matorral. Si tus números de los pasos 9–11 se apartan de los nuestros en décimas de punto porcentual, no es un error: es una propiedad del método «uno de cada cinco». La apuntaremos en los límites del resultado.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `thin`; doble clic en `Thin (by skipping points)` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `pc3_crs` | |
| 3 | `Number of points to skip` | borrar `1` y escribir `5` | tomamos uno de cada cinco puntos |
| 4 | `Filter expression` | dejarlo vacío | aclaramos todos los puntos, el suelo y la vegetación |
| 5 | `Cropping extent` | dejarlo vacío | toda la hoja |
| 6 | `Thinned (by decimation)`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `pc3_thin`, tipo de fichero con la extensión `.laz` (no `.copc.laz`) → `Save` | en el campo, la ruta a `work/pc3_thin.laz` |
| 7 | ventana | `Run`, esperar y después `Close` | en el panel `Layers`, una capa nueva: `pc3_thin` |

Si los parámetros `Filter expression` y `Cropping extent` no se ven en la ventana, están escondidos en el apartado `Advanced Parameters`. No hace falta abrirlo: por defecto están vacíos.

**Comprobación.** Lanzamos `Point cloud information` para la capa `pc3_thin`, como en el paso 3. En la línea `count`: `1068665`. Lo calculamos nosotros: 5 343 324 / 5 = 1 068 664,8. Uno de cada cinco puntos, redondeado hacia arriba: cuadra. Densidad: 1 068 665 / 1 000 000 = 1,07 puntos por metro cuadrado.

**Qué vimos y qué significa.** Encendemos por turno `pc3_crs` y `pc3_thin` a escala `1:500`: la misma ladera, pero los puntos están claramente más separados. Así la vería un vuelo de un punto por metro. Por una malla tan rala, un arbusto pequeño se cuela con facilidad: pronto lo veremos con un número.

![Figura 6. La capa pc3_thin de cerca: la misma hoja, con los puntos más separados.](../../images/ch07-02-06-thinned.jpg)

*Figura 6. La hoja aclarada: un punto por metro cuadrado. Captura de pantalla de la autora, QGIS. Datos: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 7. La altura sobre el terreno

**Qué hacemos y para qué.** Cambiamos, en cada punto, la altura sobre el mar por la altura sobre el terreno. La herramienta `Height above ground (using triangulation)` hace lo que vimos al principio: construye triángulos con los puntos de suelo y resta la altura del suelo de la altura de cada punto.

A la entrada le damos la nube aclarada. El suelo también está aclarado, como en un vuelo de un punto por metro.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `height above ground`; doble clic en `Height above ground (using triangulation)` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `pc3_thin` | |
| 3 | `Replace Z values with height above ground` | está marcado; dejarlo | en el campo `Z` de cada punto quedará la altura sobre el terreno |
| 4 | `Number of ground neighbors for terrain construction` | dejar `10` | cuántos puntos de suelo cercanos toma la herramienta para construir el triángulo que queda bajo el punto |
| 5 | `Height above ground`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `pc3_hag`, tipo de fichero con la extensión `.laz` (no `.copc.laz`) → `Save` | en el campo, la ruta a `work/pc3_hag.laz` |
| 6 | ventana | `Run`, esperar y después `Close` | en el panel `Layers`, una capa nueva: `pc3_hag` |

En la lista hay otra herramienta de nombre parecido, `Height above ground` a secas. Toma la altura de los puntos de suelo más cercanos, sin triángulos. Nosotros tomamos la que lleva entre paréntesis `using triangulation`: en una ladera es más exacta, porque tiene en cuenta la inclinación del suelo entre los puntos.

**Comprobación.** `Point cloud information` para la capa `pc3_hag`. En la línea `count`, los mismos `1068665`: no se ha perdido ningún punto. En la línea `extent`, el tercer número ya no es 714 y 1082, sino cerca de `-1.8` y `162.3`: ya no es la altura sobre el mar, sino la altura sobre el terreno, la menor y la mayor.

Lo comprobamos en un punto. `Identify Features`, con la capa `pc3_hag` seleccionada, clic en un punto cerca del centro de la zona quemada: `Z` es un número pequeño, de cero a unas décimas. La clase del punto está en la línea `Classification`: en los puntos de suelo (`2`), `Z` es casi cero.

**Qué vimos y qué significa.** Los puntos de suelo tienen una altura cercana a cero, como debe ser: el suelo no está más alto que él mismo.

Dos números extraños de la ficha piden explicación. Menos 1,8 m: un punto por debajo del suelo. Más 162 m: un punto muy arriba en el aire. No son arbustos ni árboles. Son puntos de la clase 7, ruido, y retornos casuales: de un pájaro, del polvo, de un error del aparato. No nos estorban: en adelante tomamos solo los puntos de las clases 3, 4 y 5, la vegetación.

![Figura 7. La capa pc3_hag y el panel Identify Results: un punto de la clase 2 (Ground) con Z igual a 0.](../../images/ch07-02-07-hag-identify.jpg)

*Figura 7. La altura sobre el terreno. En un punto de suelo, `Z` es cero. Captura de pantalla de la autora, QGIS. Datos: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 8. El índice de la nube

**Qué hacemos y para qué.** Es un paso de preparación, y hace falta por la malla.

La herramienta que cuenta puntos en las celdas se comporta de dos maneras. Si le damos un solo fichero, empieza la malla en el primer punto que encuentra, por ejemplo en x = 687999,8. Una malla así no coincide con nuestros rásteres anteriores. Si le damos un índice —una nube de puntos virtual—, corta el trabajo en cuadrados y empieza la malla donde le digamos.

La nube de puntos virtual (virtual point cloud, VPC) es la misma idea que el ráster virtual: un fichero pequeño que recuerda dónde están las hojas. En nuestro índice hay una hoja. Cuando las hojas son trece, entran todas en el índice, y la herramienta las trata como una sola nube.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `virtual point cloud`; doble clic en `Build virtual point cloud (VPC)` | la ventana de la herramienta |
| 2 | `Input layers`, botón `…` | marcar solo `pc3_hag` → `OK` | `1 input(s) selected` |
| 3 | `Calculate boundary polygons` | no marcar la casilla | |
| 4 | `Calculate statistics` | no marcar la casilla | |
| 5 | `Build overview point cloud` | no marcar la casilla | |
| 6 | `Convert individual files to COPC format` | no marcar la casilla | nuestro fichero queda como está |
| 7 | `Virtual point cloud`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `pc3_hag_vpc`, tipo `VPC files (*.vpc)` → `Save` | en el campo, la ruta a `work/pc3_hag_vpc.vpc` |
| 8 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `pc3_hag_vpc` |

En el registro de la herramienta pueden aparecer líneas rojas con las palabras `not recognized as being in a supported file format` o `Unable to load mesh`. Si la capa `pc3_hag_vpc` ha aparecido, todo está bien: es QGIS, que prueba a abrir el fichero como ráster y como malla antes de entender que es una nube de puntos.

**Comprobación.** En la carpeta `bustantigo/work/` ha aparecido el fichero `pc3_hag_vpc.vpc`, de unos pocos kilobytes.

**Qué vimos y qué significa.** En el mapa no ha cambiado nada: el índice muestra los mismos puntos. Cambiará el paso siguiente: el ráster caerá en la malla que hace falta.

### Paso 9. Contamos los puntos en las celdas

**Qué hacemos y para qué.** Hacemos los tres rásteres contadores que ideamos al principio de la lección: `n_veg`, `n_h05`, `n_h5`. La herramienta `Point cloud density` cuenta cuántos puntos han caído en cada celda. Qué puntos contar lo dice la condición del campo `Filter expression`.

Cuatro parámetros son iguales en los tres lanzamientos:

| Parámetro | Valor | Por qué |
|---|---|---|
| `Resolution of the density raster` | `2.5` | celda de 2,5 m, como en los rásteres de la lección anterior |
| `Tile size for parallel runs` | `1000` | la herramienta calcula por cuadrados de 1000 m; nuestra hoja es justo uno de esos cuadrados |
| `X origin of a tile for parallel runs` | `688000` | el borde oeste de la hoja; el número es múltiplo de 2,5: las líneas de la malla coincidirán con las de los rásteres anteriores |
| `Y origin of a tile for parallel runs` | `4801000` | el borde sur de la hoja; también es múltiplo de 2,5 |

Solo cambian la condición y el nombre del fichero:

| Ráster | Condición en `Filter expression` | Qué cuenta |
|---|---|---|
| `n_veg_2024` | `Classification >= 3 AND Classification <= 5` | todos los puntos de vegetación |
| `n_h05_2024` | `Classification >= 3 AND Classification <= 5 AND Z >= 0.5` | puntos de vegetación a 0,5 m o más |
| `n_h5_2024` | `Classification >= 3 AND Classification <= 5 AND Z >= 5` | puntos de vegetación a 5 m o más |

`Z` es aquí ya la altura sobre el terreno: la cambiamos en el paso 7.

Si los parámetros `Tile size…`, `Filter expression`, `X origin…`, `Y origin…` no se ven en la ventana, abrimos el apartado `Advanced Parameters`.

Primer ráster: todos los puntos de vegetación:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `density`; doble clic en `Point cloud density` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `pc3_hag_vpc` | el índice, no `pc3_hag` |
| 3 | `Resolution of the density raster` | borrar `1` y escribir `2.5` | |
| 4 | `Tile size for parallel runs` | dejar `1000` | |
| 5 | `Filter expression` | escribir `Classification >= 3 AND Classification <= 5` | |
| 6 | `Cropping extent` | dejarlo vacío | |
| 7 | `X origin of a tile for parallel runs` | escribir `688000` | |
| 8 | `Y origin of a tile for parallel runs` | escribir `4801000` | |
| 9 | `Density`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `n_veg_2024`, tipo `TIF files (*.tif)` → `Save` | en el campo, la ruta a `work/n_veg_2024.tif` |
| 10 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `n_veg_2024` |

Segundo ráster: puntos a 0,5 m o más:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | doble clic en `Point cloud density` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `pc3_hag_vpc` | |
| 3 | `Resolution of the density raster` | escribir `2.5` | |
| 4 | `Tile size for parallel runs` | dejar `1000` | |
| 5 | `Filter expression` | escribir `Classification >= 3 AND Classification <= 5 AND Z >= 0.5` | |
| 6 | `Cropping extent` | dejarlo vacío | |
| 7 | `X origin of a tile for parallel runs` | escribir `688000` | |
| 8 | `Y origin of a tile for parallel runs` | escribir `4801000` | |
| 9 | `Density`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `n_h05_2024`, tipo `TIF files (*.tif)` → `Save` | en el campo, la ruta a `work/n_h05_2024.tif` |
| 10 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `n_h05_2024` |

Tercer ráster: puntos a 5 m o más:

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Processing Toolbox` | doble clic en `Point cloud density` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `pc3_hag_vpc` | |
| 3 | `Resolution of the density raster` | escribir `2.5` | |
| 4 | `Tile size for parallel runs` | dejar `1000` | |
| 5 | `Filter expression` | escribir `Classification >= 3 AND Classification <= 5 AND Z >= 5` | |
| 6 | `Cropping extent` | dejarlo vacío | |
| 7 | `X origin of a tile for parallel runs` | escribir `688000` | |
| 8 | `Y origin of a tile for parallel runs` | escribir `4801000` | |
| 9 | `Density`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `n_h5_2024`, tipo `TIF files (*.tif)` → `Save` | en el campo, la ruta a `work/n_h5_2024.tif` |
| 10 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `n_h5_2024` |

**Comprobación de la malla.** Botón derecho en `n_veg_2024` → `Properties…` → pestaña `Information`: `Width`, `400`; `Height`, `400`; `Pixel Size`, `2.5,-2.5`; `Extent`, `688000…, 4801000… : 689000…, 4802000…`; sistema, `EPSG:25829`. `Cancel`. Calculamos: 1000 m / 2,5 m = 400 celdas. Los bordes son justo los de la hoja. En los otros dos rásteres, lo mismo.

Si `Width` ha salido `401` y los bordes son números con decimales como 687999,8, es que en `Input layer` se eligió `pc3_hag` y no `pc3_hag_vpc`. Repetimos el lanzamiento con el índice y aceptamos reemplazar el fichero.

**Comprobación en las celdas.** Miramos dos celdas. En el panel `Identify Results`, abajo, en la lista `Mode`, elegimos `Top Down` para que un solo clic muestre las tres capas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | campo `Coordinate` | escribir `688668.75,4801603.75`, `Return`; en el campo `Scale`, `1:200`, `Return` | una celda en el centro de la hoja |
| 2 | mapa, `Identify Features` | clic en el centro del mapa | `n_veg_2024` — `4`; `n_h05_2024` — `1`; `n_h5_2024` — `0` |
| 3 | campo `Coordinate` | escribir `688474,4801954`, `Return` | el centro de la zona quemada |
| 4 | mapa, `Identify Features` | clic en el centro del mapa | `n_veg_2024` — `2`; `n_h05_2024` — `0`; `n_h5_2024` — `0` |

**Qué vimos y qué significa.** En la primera celda hay cuatro puntos de vegetación, y uno de ellos está a medio metro o más: el punto más alto no baja de 0,5 m y no llega a 5 m; es matorral. En el centro de la zona quemada hay dos puntos de vegetación, los dos por debajo de medio metro: bajo.

Recordemos la lección anterior: en esta misma celda del centro de la zona quemada, ninguno de los dos vuelos anteriores encontró nada. Ahora hay dos puntos de vegetación baja. Lo guardamos para el apartado «Qué ha salido».

En el mapa, los tres rásteres son casi negros, y eso no quiere decir que estén vacíos. QGIS reparte los tonos entre el número más pequeño y el más grande, y el más grande son decenas de puntos en unas pocas celdas. Las celdas corrientes, con dos a cinco puntos, a su lado parecen negras. Por eso los números se leen con la herramienta `Identify Features`, no a ojo.

En el ráster `n_veg_2024` se ven franjas finas y claras de norte a sur. Lo más probable es que sean huellas del vuelo: donde se solapan pasadas vecinas hay más puntos.

![Figura 8. La capa n_veg_2024: un cuadrado casi negro con franjas finas y claras de norte a sur.](../../images/ch07-02-08-n-veg.jpg)

*Figura 8. El contador de puntos de vegetación. El ráster es casi negro: la mayoría de las celdas tienen unos pocos puntos, y la escala llega hasta decenas. Las franjas claras son lugares con más puntos. Captura de pantalla de la autora, QGIS. Datos: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 10. Sumamos los contadores en la clase

**Qué hacemos y para qué.** De los tres contadores hacemos un solo ráster de clases. Ya lo notamos: la clase es la cantidad de contadores mayores que cero. En la calculadora ráster, una comparación da 1 si es cierta y 0 si no. Así que las tres comparaciones se pueden sumar sin más.

Lo comprobamos a mano en nuestras dos celdas y en otras dos:

| Celda | `n_veg` > 0 | `n_h05` > 0 | `n_h5` > 0 | Suma | Clase |
|---|---|---|---|---|---|
| 4, 1, 0 | 1 | 1 | 0 | 2 | matorral |
| 2, 0, 0 | 1 | 0 | 0 | 1 | bajo |
| 0, 0, 0 | 0 | 0 | 0 | 0 | no hay puntos de vegetación |
| 9, 6, 2 | 1 | 1 | 1 | 3 | árboles |

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `raster calculator`; en el grupo `Raster analysis`, doble clic en `Raster calculator` | la ventana `Raster calculator` |
| 2 | `Input layers`, botón `…` a la derecha | marcar tres capas: `n_veg_2024`, `n_h05_2024`, `n_h5_2024` → `OK` | `3 input(s) selected` |
| 3 | `Expression` | escribir `("n_veg_2024@1" > 0) + ("n_h05_2024@1" > 0) + ("n_h5_2024@1" > 0)` | |
| 4 | `Calculated`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `veg_class_2024`, tipo `TIF files (*.tif)` → `Save` | en el campo, la ruta a `work/veg_class_2024.tif` |
| 5 | ventana | `Run` y después `Close` | en el panel `Layers`, una capa nueva: `veg_class_2024` |

**Comprobación.** `Identify Features` en la capa `veg_class_2024`: en la celda `688668.75,4801603.75`, `2`; en el centro de la zona quemada, `688474,4801954`, `1`. Cuadra con la tabla.

**Qué vimos y qué significa.** Un ráster de cuatro tonos de gris, del negro (0) al blanco (3). Para leerlo con los ojos es más cómodo colorearlo. Botón derecho en `veg_class_2024` → `Properties…` → pestaña `Symbology` → en la lista `Render type`, elegir `Paletted/Unique values` → botón `Classify` → en la lista aparecen los valores `0`, `1`, `2`, `3` → con doble clic en el color de cada uno, elegir el suyo: para `0`, gris; para `1`, amarillo claro; para `2`, naranja; para `3`, verde oscuro → `OK`.

Ahora el mapa se lee de un vistazo. Lo que más hay en la hoja es amarillo claro: bajo. Sobre él van manchas y franjas naranjas de matorral. Lo gris está en manchas grandes, sobre todo en el centro de la hoja. Las manchas grises son lugares donde el láser no encontró nada a más de 15 cm: puede haber un camino, piedra, suelo desnudo o hierba de menos de un palmo. Verde oscuro casi no se encuentra.

Encendemos debajo `shrub_2021`, de la lección anterior, y comparamos con los ojos, quitando y poniendo por turno la marca de `veg_class_2024`. Mira si los lugares de matorral coinciden en los dos vuelos. Con números los compararemos en la lección siguiente, en las tres fechas a la vez.

![Figura 9. La capa veg_class_2024 en cuatro colores: gris, sin puntos de vegetación; amarillo, bajo; naranja, matorral.](../../images/ch07-02-09-veg-class.jpg)

*Figura 9. La clase de cada celda de la hoja, 22 de julio de 2024. Lo gris no tiene puntos de vegetación; lo amarillo es bajo; lo naranja, matorral. Captura de pantalla de la autora, QGIS. Datos: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

![Figura 10. La capa veg_class_2024 sobre shrub_2021: alrededor de la hoja, el ráster en blanco y negro del segundo vuelo.](../../images/ch07-02-10-class-over-shrub-2021.jpg)

*Figura 10. La misma hoja sobre el ráster de matorral del segundo vuelo. Alrededor: lo blanco es matorral de 2020–21; lo negro, otra altura. Datos del segundo vuelo: MDSnVegetación2,5 2015-2021 CC-BY 4.0 scne.es. Captura de pantalla de la autora, QGIS. Datos: LiDAR 3ª Cobertura 2022-2025 CC-BY 4.0 scne.es; mapa de fondo © OpenStreetMap contributors.*

### Paso 11. Calculamos las superficies de las clases

**Qué hacemos y para qué.** Contamos cuántas celdas hay en cada clase. En la lección anterior contamos dentro de los polígonos del terreno del estudio. Aquí es más sencillo: contamos en toda la hoja, y para eso hay una herramienta hecha, `Raster layer unique values report`. Enumera todos los valores del ráster y dice cuántas celdas tiene cada uno.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `unique values report`; en el grupo `Raster analysis`, doble clic en `Raster layer unique values report` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `veg_class_2024` | |
| 3 | `Band number` | dejar `Band 1` | |
| 4 | `Unique values report` | dejar `[Save to temporary file]` | |
| 5 | `Unique values table` | dejar `[Skip output]` | |
| 6 | ventana | `Run` y después `Close` | en el panel `Results Viewer`, la línea `Unique values report` |
| 7 | panel `Results Viewer` | clic en la línea `Unique values report` | la página con la tabla |

En la página:

| Qué pone | Qué significa |
|---|---|
| `Width in pixels: 400`, `Height in pixels: 400` | un ráster de 400 × 400 celdas |
| `Total pixel count: 160000` | 160 000 celdas en total |
| `NoData pixel count: 0` | no hay celdas vacías: todas tienen clase |

| `Value` | `Pixel count` | `Area (m2)` |
|---|---|---|
| 0 | 40085 | 250531.25 |
| 1 | 100657 | 629106.25 |
| 2 | 19240 | 120250 |
| 3 | 18 | 112.5 |

Pasamos a hectáreas y a partes. La hoja mide 1 km², es decir, 100 ha; una hectárea tiene 10 000 m².

| N.º | Clase | Hectáreas: superficie / 10 000 | Parte: celdas / 160 000 |
|---|---|---|---|
| 1 | 0: no hay puntos de vegetación | 250 531,25 / 10 000 = 25,1 | 40 085 / 160 000 = 0,251 → 25,1 % |
| 2 | 1: bajo, menos de 0,5 m | 629 106,25 / 10 000 = 62,9 | 100 657 / 160 000 = 0,629 → 62,9 % |
| 3 | 2: matorral, de 0,5 a 5 m | 120 250 / 10 000 = 12,0 | 19 240 / 160 000 = 0,120 → 12,0 % |
| 4 | 3: árboles, de 5 m en adelante | 112,5 / 10 000 = 0,01 | 18 / 160 000 = 0,0001 → 0,01 % |

**Comprobación.** Celdas: 40 085 + 100 657 + 19 240 + 18 = 160 000. Partes: 25,1 + 62,9 + 12,0 + 0,01 = 100,0 %. Cuadra. Superficie de una celda: 250 531,25 / 40 085 = 6,25 m², es decir, 2,5 × 2,5.

**Qué vimos y qué significa.** Lo analizamos en el apartado siguiente.

![Figura 11. La página Unique values report: 160000 celdas, los valores 0, 1, 2, 3 y el número de celdas de cada uno.](../../images/ch07-02-11-report.jpg)

*Figura 11. El informe de los valores del ráster `veg_class_2024`. Captura de pantalla de la autora, QGIS.*

### Paso 12. Lo apuntamos en el diario y guardamos

**Qué hacemos y para qué.** Apuntamos los datos, las operaciones y los números.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | editor de texto | abrir `bustantigo/log.txt` | el diario del proyecto |
| 2 | final del fichero | añadir el bloque que está más abajo; en lugar de `<date>`, las fechas; en lugar de `...`, tus números | una anotación nueva |
| 3 | editor | guardar el fichero | |
| 4 | QGIS, menú `Project` | `Save` | proyecto guardado |

```
## Third laser survey: vegetation classes from the point cloud, sheet 688-4802 — <date>
- PNOA-LiDAR third coverage, point cloud NPC01 (CNIG, CC BY 4.0): data/lidar3_<date>/, 13 sheets of 1 km x 1 km; used here: PNOA_2024_AST_688-4802_H29_NPC01.LAZ
- sheet 688-4802: ... points (... per m2), no CRS in the file; classes: 1 ..., 2 ..., 3 ..., 4 ..., 5 ..., 7 ...
- Assign projection EPSG:25829: work/pc3_crs.laz
- Thin (by skipping points), every 5th point, input in .laz order: work/pc3_thin.laz, ... points
- Height above ground (using triangulation), Z replaced: work/pc3_hag.laz
- Build virtual point cloud: work/pc3_hag_vpc.vpc
- Point cloud density, 2.5 m, tile origin 688000 / 4801000, classes 3-5: work/n_veg_2024.tif; with Z >= 0.5: work/n_h05_2024.tif; with Z >= 5: work/n_h5_2024.tif; 400 x 400 cells
- class = (n_veg > 0) + (n_h05 > 0) + (n_h5 > 0): work/veg_class_2024.tif
- cells by class: 0 ..., 1 ..., 2 ..., 3 ...; shares ... %, ... %, ... %, ... %
- limits: NPC01 is an automatic, provisional classification; one sheet only
```

## Qué ha salido y qué significa

Un kilómetro cuadrado alrededor del centro de la zona quemada, el 22 de julio de 2024, con el vuelo aclarado hasta un punto por metro cuadrado:

| Clase | Superficie | Parte de la hoja |
|---|---|---|
| no hay puntos de vegetación | 25,1 ha | 25,1 % |
| bajo, menos de 0,5 m | 62,9 ha | 62,9 % |
| matorral, de 0,5 a 5 m | 12,0 ha | 12,0 % |
| árboles, de 5 m en adelante | 0,01 ha | 0,01 % |

**Un año y ocho meses antes del incendio era una ladera baja.** Casi dos tercios de la hoja son vegetación de menos de medio metro. El matorral de más de medio metro ocupa una octava parte. No hay árboles: dieciocho celdas en cien hectáreas.

**El láser ve tres cuartas partes de la hoja.** En tres celdas de cada cuatro apareció al menos un punto de vegetación. Recordemos la lección anterior: en el centro de la zona quemada, ninguno de los dos vuelos anteriores encontró nada, y aquí hay dos puntos de vegetación baja en la celda. La ladera no estaba desnuda. Era baja.

**Todavía no es una comparación con el segundo vuelo.** Tenemos una hoja y una clase en una fecha. Cuánto matorral había en esta misma hoja en el segundo vuelo y cuánto en el primero lo calcularemos en la lección siguiente: con un mismo método en las tres fechas y, primero, en terreno que no ardió.

**Qué aporta a la investigación.** Tenemos un método comprobado en una hoja y escrito paso a paso: sistema de coordenadas, aclarado, altura sobre el terreno, recuento de puntos en la malla común, clase. Con el mismo método y los mismos números en las ventanas se calculan todas las demás hojas de la zona. Cambia una cosa: en el índice entran todas las hojas a la vez.

**Límites.**

- Las clases de los puntos las puso un programa: NPC01 es una clasificación provisional. Cuando el IGN publique la definitiva, habrá que repetir el cálculo.
- Los puntos a menos de 15 cm del suelo no cuentan como vegetación. «No hay puntos de vegetación» quiere decir «nada a más de 15 cm», no «suelo desnudo».
- El aclarado iguala el número de puntos, pero no los aparatos.
- «Uno de cada cinco puntos» depende del orden de los puntos. Dos pasadas dieron 12,0 % y 12,1 % de matorral: una décima de punto porcentual es la precisión del método; diferencias menores no las leemos.
- El vuelo es de verano. La estación del segundo vuelo sobre esta hoja no se conoce.
- El límite del matorral, 0,5 m, queda cerca de lo que el láser distingue con seguridad: según las exigencias del tercer vuelo, el error de altura de un punto llega a 10 cm. Un arbusto de 45 cm y uno de 55 cm el láser los distingue mal.

## Tres preguntas

1. ¿Para qué aclaramos el vuelo? Con más puntos, el resultado es más exacto.

   :::{dropdown} Respuesta
   Más exacto, pero no comparable. Tenemos que poner el tercer vuelo junto al segundo, y el segundo tiene un punto por metro cuadrado. Un vuelo denso encuentra un arbusto bajo donde uno ralo lo deja pasar, y la diferencia de densidades parecería crecimiento del matorral. Igualamos el número de puntos para que los dos vuelos vean la ladera con la misma agudeza.
   :::

2. ¿Por qué no se pueden tomar las clases 3, 4 y 5 ya hechas como «bajo, matorral, árbol»?

   :::{dropdown} Respuesta
   Los límites del IGN son otros, 1 m y 3 m, y los de nuestro plan, 0,5 m y 5 m. Un arbusto de 70 cm es para el IGN «vegetación baja», y para nosotros, matorral. Por eso de las clases tomamos solo «esto es vegetación», y la altura de cada punto la calculamos nosotros.
   :::

3. En una celda hay cuatro puntos de vegetación, a 0,2 m, 0,3 m, 0,3 m y 0,8 m de altura. ¿Qué clase tiene y por qué ha bastado con contar puntos?

   :::{dropdown} Respuesta
   Matorral. El punto más alto está a 0,8 m, entre 0,5 y 5 m. Contadores: `n_veg` = 4, `n_h05` = 1, `n_h5` = 0; dos contadores mayores que cero: clase 2. No ha hecho falta buscar la altura máxima: «el punto más alto no baja de 0,5 m» y «hay al menos un punto que no baja de 0,5 m» son lo mismo.
   :::

## Por qué podemos fiarnos

- **Datos de la fuente original:** las hojas se descargaron de la página del CNIG, y los nombres de los ficheros están apuntados.
- **La ficha se leyó antes del cálculo:** número de puntos, bordes de la hoja, sistema de coordenadas, clases. La densidad cuadró con la prometida.
- **El día del vuelo se leyó en los propios puntos** y se apuntó en el diario antes de calcular la altura.
- **La regla del aclarado estaba escrita en el plan de antemano** [1], antes de ver los datos.
- **Se comprobó si el aclarado se repite:** dos pasadas independientes de la lección dieron 12,0 % y 12,1 % de matorral.
- **La malla se comprobó con números:** 400 × 400 celdas; los bordes son los de la hoja; las líneas son múltiplos de 2,5 m, como en los rásteres anteriores.
- **La regla de la clase se comprobó a mano** en cuatro celdas y en dos celdas de la hoja.
- **Los números cuadran:** las celdas de las clases suman 160 000.
- **Qué no está comprobado.** Hasta qué punto son correctas las clases NPC01 en nuestra ladera. Lo dirá el cotejo con la ortofoto.

## Dato curioso

El reloj del aparato láser va con el tiempo de los satélites GPS, que no coincide con el corriente. El tiempo corriente se corrige de vez en cuando en un segundo para que no se separe del giro de la Tierra. El tiempo GPS no se corrige nunca. Desde 1980 se han acumulado dieciocho de esas correcciones, y el reloj GPS se ha adelantado dieciocho segundos. Para nuestra cuenta del día no importa. Pero hagamos la cuenta: si el avión vuela a sesenta metros por segundo, en dieciocho segundos recorre más de un kilómetro. Por eso, en el propio vuelo, la hora de los puntos y la posición del avión se miden con un mismo reloj.

## Trucos de programador

- **El orden de los puntos en el fichero también es un dato.** «Uno de cada cinco puntos» depende del orden en que están escritos los puntos. Un formato que recoloca los puntos para dibujarlos deprisa cambia el resultado. Antes de tomar «uno de cada N», nos preguntamos qué hay detrás del orden.
- **Contar en lugar de buscar el máximo.** La pregunta «¿el máximo no baja del umbral?» se cambia por «¿hay al menos uno que no baje del umbral?». Contar es más sencillo y no tiene la dificultad de las celdas vacías.
- **La suma de comparaciones es la clase.** Cuando los umbrales van en orden creciente, el número de la clase es la cantidad de umbrales superados. Una expresión corta en lugar de condiciones anidadas.
- **El índice fija la malla.** La herramienta que recibe un fichero empieza la malla en los datos. La que recibe un índice, en el número que le damos. Así todas las hojas caen en una sola malla, sin costuras.

## Términos nuevos

| Término | Qué es |
|---|---|
| LAS, LAZ | el formato de los ficheros de nubes de puntos y su variante comprimida |
| COPC | variante de LAZ en la que los puntos están repartidos por celdas para dibujarlos deprisa |
| clase del punto (classification) | el número con el que el programa marcó qué es el punto: suelo, vegetación, edificio |
| NPC01 | la primera clasificación de la nube del tercer vuelo, automática; provisional |
| altura sobre el terreno (height above ground, HAG) | altura del punto menos altura del suelo que tiene debajo |
| triangulación | superficie de triángulos tendida sobre los puntos de suelo |
| aclarado (thinning) | reducir el número de puntos; aquí, uno de cada cinco |
| nube de puntos virtual (VPC) | un índice: el fichero que recuerda dónde están las hojas de la nube |
| tiempo GPS (GpsTime) | el instante del retorno, en segundos, según los relojes de los satélites GPS |

## Errores posibles

- **La capa `pc3_688_4802` no ha caído sobre la zona quemada, o tiene al lado un signo de interrogación.** El fichero no tiene sistema de coordenadas. Lo arregla el paso 4; después trabajamos con la capa `pc3_crs`.
- **En la ventana `Assign projection`, la lista `Input layer` no tiene nubes de puntos.** Se ha abierto la herramienta para rásteres. Hace falta la que tiene el campo `Desired CRS`.
- **Después del aclarado, `count` no es `1068665`.** En `Number of points to skip` no pone `5`, o la entrada no es `pc3_crs`.
- **Los números de los pasos 9–11 se apartan de los nuestros en décimas de punto porcentual.** No es un error: «uno de cada cinco puntos» depende del orden de los puntos en el fichero. Si la diferencia pasa del uno por ciento, miramos la carpeta `work/`: los ficheros de trabajo tienen que llamarse `pc3_crs.laz` y `pc3_thin.laz`; si QGIS guardó solo `.copc.laz`, repetimos los pasos 4 y 6 con el tipo `.laz` y después los pasos 7–11.
- **El ráster contador ha salido de 401 × 401, con bordes con decimales.** En `Input layer` se eligió `pc3_hag` y no el índice `pc3_hag_vpc`. Repetimos el paso 9.
- **El ráster `n_h05_2024` es igual que `n_veg_2024`.** En la condición falta la parte `AND Z >= 0.5`, o la entrada es una nube sin el paso 7, en la que `Z` todavía es la altura sobre el mar: entonces todos los puntos están «a más de medio metro».
- **En la calculadora ráster hay un error en la expresión.** Los nombres de las capas entre comillas tienen que coincidir con los del panel `Layers` y terminar en `@1`.
- **El ordenador tarda mucho.** La altura sobre el terreno y el aclarado llevan uno o dos minutos por hoja. Si pasan de diez minutos, miramos el registro en la ventana de la herramienta: pestaña `Log`.

## Ejercicio

Mide tú cuánto matorral «esconde» un vuelo ralo. Repite los pasos 7–11 sin aclarar: en el paso 7, en `Input layer`, elige `pc3_crs` en lugar de `pc3_thin`. Pon estos nombres: `pc3_full_hag`, `pc3_full_hag_vpc`, `n_veg_full`, `n_h05_full`, `n_h5_full`, `veg_class_full`. Compara las partes de las clases con las del vuelo aclarado. ¿Qué ha cambiado y qué dice eso de la conclusión de la lección anterior?

:::{dropdown} Respuesta
Con todos los puntos, 5,3 por metro cuadrado, sale esto.
:::

| Clase | Un punto por m² | Todos los puntos, 5,3 por m² |
|---|---|---|
| no hay puntos de vegetación | 40 085 celdas — 25,1 % | 12 947 celdas — 8,1 % |
| bajo | 100 657 — 62,9 % | 112 116 — 70,1 % |
| matorral | 19 240 — 12,0 % | 34 915 — 21,8 % |
| árboles | 18 — 0,01 % | 22 — 0,01 % |

Es la misma ladera, el mismo vuelo, el mismo día. Solo cambia el número de puntos. Y el matorral pasa a ser casi el doble: 21,8 % frente a 12,0 %. Y los lugares donde «no hay nada», la tercera parte: 8,1 % frente a 25,1 %.

Este es el precio de la densidad, medido directamente. En la lección anterior solo supusimos que un vuelo ralo se deja vegetación baja; ahora lo vemos con un número. Y es la respuesta a la pregunta de para qué aclarar: sin aclarar, el tercer vuelo muestra casi el doble de matorral que él mismo con un punto por metro, en la misma ladera y el mismo día.

A los árboles la densidad casi no les afecta: 18 y 22 celdas. Un objeto grande lo ve cualquier vuelo.

## Lo que ya sabemos hacer

- Leer una nube de puntos: número de puntos, densidad, clases, sistema de coordenadas.
- Anotar en un fichero el sistema de coordenadas si no lo lleva.
- Saber el día del vuelo por la hora de los puntos.
- Aclarar un vuelo y comprobar si el resultado se repite.
- Calcular la altura de los puntos sobre el terreno.
- Convertir puntos en un ráster en una malla dada.
- Poner la clase de una celda contando puntos.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| trece hojas de la nube de puntos `PNOA_2024_AST_…_H29_NPC01.LAZ` (la lista está en el paso 1) | `bustantigo/data/lidar3_<date>/` |
| `pc3_crs.laz`: la hoja 688-4802 con el sistema de coordenadas | `bustantigo/work/` |
| `pc3_thin.laz`: la hoja aclarada | `bustantigo/work/` |
| `pc3_hag.laz`: la hoja aclarada con la altura sobre el terreno | `bustantigo/work/` |
| `pc3_hag_vpc.vpc`: el índice | `bustantigo/work/` |
| `n_veg_2024.tif`, `n_h05_2024.tif`, `n_h5_2024.tif`: los rásteres contadores | `bustantigo/work/` |
| `veg_class_2024.tif`: clase de la celda | `bustantigo/work/` |
| el proyecto con todas las capas | `bustantigo/project_qgis/bustantigo.qgz` |
| el día del vuelo y la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

1. Repositorio del proyecto: plan de la investigación, `research/analysis-plan.md`, apartado 8.3, puntos 2 y 4.
2. Instituto Geográfico Nacional. Especificaciones técnicas de la clasificación de datos LiDAR 3ª cobertura, Anexo A2: definición de clases. <https://pnoa.ign.es/resources/archivos/EspTec/Definicion_Clases_241004-LID3-SPC-LID-00122-IGN_Ed_2.0_NP.pdf> — comprobado el 27 de diciembre de 2026.
3. Instituto Geográfico Nacional. Especificaciones técnicas de la clasificación datos LiDAR 3ª cobertura (NPC01: nube de puntos clasificada automática inicial). <https://pnoa.ign.es/resources/archivos/EspTec/Especificaciones_tecnicas_clasificacion-LID3.pdf> ; estado de la tercera cobertura: <https://pnoa.ign.es/web/portal/pnoa-lidar/tercera-cobertura> — comprobado el 27 de diciembre de 2026.
4. American Society for Photogrammetry and Remote Sensing (ASPRS). LAS Specification 1.4, revision R15 (2019): la hora del punto es Adjusted Standard GPS Time, el tiempo GPS menos 10⁹ segundos. Página del estándar: <https://asprs.org/?p=650> — comprobado el 28 de diciembre de 2026.
