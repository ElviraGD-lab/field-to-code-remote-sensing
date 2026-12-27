---
title: "1.3 De quién es esta tierra"
---

> **Ruta de la investigación.** Etapa 1 de 8: el lugar y la pregunta. Tenemos el proyecto y el contorno del incendio. Hoy averiguamos de quién es la tierra quemada y la repartimos entre Allande y Tineo. Dentro de esos dos municipios buscaremos la historia de incendios.

## Dónde estamos

Tenemos un proyecto de QGIS en el sistema de coordenadas EPSG:32629 y el perímetro de la zona quemada del 6 de abril de 2026 de EFFIS, `work/effis_294223.gpkg`. Su superficie la hemos medido nosotros: 700,18 ha sobre el elipsoide. En el registro de EFFIS el incendio tiene un solo municipio, Allande. Pero el incendio recorrió el límite entre dos municipios, y según la ruta de la investigación todo el trabajo se hace dentro de esos dos municipios, Allande y Tineo. Antes de seguir construyendo nada sobre esta tierra, hay que saber dónde termina y por dónde pasa el límite entre ellos. La pregunta de la lección: ¿qué parte de la zona quemada está en Allande y qué parte en Tineo, y cuánto depende esta respuesta de que el límite esté bien dibujado?

## Qué tendremos al final

- Los límites oficiales de los 78 municipios de Asturias, guardados en nuestro proyecto con fecha: `data/ideas_<date>/ideas_concejos.gpkg`.
- La zona quemada cortada por el límite de los municipios, con la superficie de cada trozo: `work/effis_294223_by_concejo.gpkg`.
- La respuesta con un número: cuántas hectáreas de la zona quemada hay en Allande y cuántas en Tineo, y cuántas hectáreas pasan de un municipio a otro si el límite se desplaza un metro.
- Saber coger objetos de un servicio web, cortar una capa con los límites de otra y comprobar el resultado: con la suma y con la sensibilidad a la línea límite.

## Investigación

**Para qué lo necesita el proyecto.** En Asturias, el municipio se llama **concejo** (en asturiano, *conceyu*). Los límites de los dos concejos son para nosotros el marco exterior de la investigación: en la ruta de la investigación está escrito que los sitios para comparar los buscamos solo dentro de Allande y Tineo. Por tanto, necesitamos límites exactos y oficiales, y estarán en el proyecto hasta el final del trabajo. La segunda razón es la comprobación. El registro de EFFIS atribuye todo el incendio a Allande. En el campo `COMMUNE` cabe un solo nombre, y por él no se sabe si la zona quemada está en un concejo o en dos. Es una afirmación, y la comprobaremos como comprueba un ingeniero cualquier afirmación ajena: poniendo al lado una fuente oficial independiente.

**Qué se sabe.** Los límites oficiales de los municipios de España los guarda el Instituto Geográfico Nacional (IGN) en la Base de Datos de Límites Jurisdiccionales de España (BDLJE). Esta base tiene dos advertencias honestas. La primera: la precisión de las líneas corresponde, en el mejor de los casos, a la escala 1:25 000, salvo en los tramos que se han vuelto a deslindar sobre el terreno. La segunda: algunas líneas son «provisionales», sin validez jurídica: las partes no se han puesto de acuerdo sobre por dónde pasa exactamente el límite [6]. El Gobierno de Asturias publica sus límites de concejos en la infraestructura de datos espaciales IDEAS (*Infraestructura de Datos Espaciales de Asturias*). Dentro de la región, esas líneas reproducen la BDLJE; lo único propio de IDEAS es la línea de costa, tomada de un mapa regional detallado a escala 1:5000 [5].

**Qué opciones hay: de dónde sacar los límites.**

1. **La base nacional del IGN.** Se puede descargar como shapefile en el Centro de Descargas del CNIG o recibir a través de un servicio web [6]. Es la fuente original, pero contiene toda España, y nosotros necesitamos dos concejos.
2. **La capa regional de IDEAS**, a través de un servicio web. Dentro de Asturias, las líneas son las mismas que las de la BDLJE; la capa tiene solo los 78 concejos, y al nombre en castellano se añaden el nombre en asturiano y el código del municipio.
3. **OpenStreetMap.** Tiene límites, pero no es una fuente oficial, y no vamos a apoyarnos en ella en la investigación.

**Fichero o servicio.** Ya hemos cogido datos de internet: el mapa base de OpenStreetMap a través de `XYZ Tiles`. El mapa base es una imagen. El servidor envía cuadraditos de imagen ya hechos y QGIS los junta en un mapa. Se puede mirar, pero no se puede calcular con él: una imagen no tiene objetos, ni tabla, ni superficies. Hay servicios de otro tipo, que envían los propios objetos: perímetros con sus atributos, iguales que los de nuestro GeoPackage. El estándar más extendido para estos servicios es **WFS, Web Feature Service**, el «servicio de objetos» [1]. En QGIS, una capa de un servicio WFS se comporta como una capa vectorial normal: tiene tabla, se puede seleccionar con una expresión, medir, intersecar y guardar en un fichero propio.

| | Servicio de imágenes (XYZ, WMS) | Servicio de objetos (WFS) |
|---|---|---|
| qué envía el servidor | una imagen ya hecha | perímetros y sus atributos |
| tabla de atributos | no | sí |
| se puede medir e intersecar | no | sí |
| para qué lo usamos | mapa base | datos para calcular |

**Nuestra elección y por qué.** Cogemos la capa de IDEAS a través de su servicio WFS `UnidadesAdministrativas` [2]. Para nuestro límite entre Allande y Tineo da la misma línea que la base nacional, así que en la respuesta no perdemos nada. A cambio, tenemos justo lo que necesitamos: los 78 concejos, el código del municipio y la misma capa que usa la propia administración de Asturias. Digamos también lo otro con honestidad: elegir el IGN habría dado la misma respuesta. Decide la comodidad, no la precisión.

**Cómo cortar la zona quemada.** QGIS tiene tres herramientas parecidas, y es importante elegir la correcta:

- `Select by Location` dirá qué concejos toca la zona quemada, pero no cuántas hectáreas hay en cada uno;
- `Clip` cortará la zona quemada por los límites, pero los trozos conservarán solo los atributos de la zona quemada: no sabremos qué trozo está en qué concejo [4];
- `Intersection` cortará la zona quemada y dará a cada trozo los atributos de las dos capas: el número de la zona quemada y el nombre del concejo [4].

Necesitamos la tercera.

**Qué nos puede engañar y cómo nos daremos cuenta.**

- **El servicio no lo ha enviado todo.** La conexión se puede cortar a medias. Comprobación: contamos los objetos; tienen que ser 78.
- **El servicio ha cambiado.** Mañana pueden actualizar los límites del servidor. Por eso guardamos una copia propia, con la fecha en el nombre de la carpeta.
- **Valores viejos en los trozos nuevos.** `Intersection` corta solo la geometría y copia tal cual los valores de los campos en cada trozo [4]. La superficie de toda la zona quemada acabaría en los dos trozos. Por eso, después de cortar, calculamos las superficies de nuevo.
- **Huecos y solapes.** Si los límites de los concejos se solaparan en algún sitio, la suma de los trozos saldría mayor que el total; si entre ellos hubiera un hueco, menor. Comprobación: la suma de los trozos es igual a la superficie de la zona quemada entera.
- **Un límite impreciso o en disputa.** La línea puede estar dibujada con una precisión de metros o no tener validez jurídica. Comprobación: mediremos cuántas hectáreas pasan de un concejo a otro al desplazar el límite, y miraremos qué estado tiene esta línea en la base nacional.

## Cómo se hace

### Paso 1. Conectamos el servicio y cargamos los concejos

**Para qué.** Tener los límites oficiales de los concejos como objetos con los que se puede calcular.

**Data**

- servicio: IDEAS, `UnidadesAdministrativas`, WFS;
- dirección: `https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer`
- licencia: CC BY 4.0; la fuente se cita como piden las condiciones de IDEAS: «Origen de los datos: Administración del Principado de Asturias» [3]. El titular de los propios límites de los concejos, según la descripción de la capa, es el Instituto Geográfico Nacional (IGN), así que en los pies de los límites lo citamos también.

El servicio se conecta una sola vez, como el mapa base de `XYZ Tiles`: damos un nombre a la conexión y escribimos la dirección. Después QGIS la recuerda.

1. Abrimos el proyecto `bustantigo.qgz`.
2. Menú `Layer` → `Data Source Manager`. Con teclas: macOS, `Cmd+L`; Windows y Linux, `Ctrl+L`.
3. En la columna izquierda de la ventana elegimos la pestaña `WFS / OGC API - Features`.
4. En el apartado `Server Connections` pulsamos `New`. Se abre la ventana de la nueva conexión. En ella necesitamos dos campos; los demás los dejamos como están:
   - `Name`: `IDEAS Unidades Administrativas`;
   - `URL`: la dirección del servicio del bloque **Data** de arriba.
5. `OK`. La conexión aparece en la lista `Server Connections`.

![Ventana de nueva conexión WFS: Name, IDEAS Unidades Administrativas; URL, la dirección del servicio; los demás campos, por defecto](../../images/ch01-03-wfs-new-connection.jpg)

6. Pulsamos `Connect`. QGIS pregunta al servicio qué capas tiene y muestra la lista. Son tres: `Asturias` (el límite de la región), `Concejos` (los municipios) y `Localidades` (las poblaciones).
7. Elegimos la línea `Concejos`: `UnidadesAdministrativas:Concejos`.
8. Debajo, en el campo `Coordinate Reference System`, pone `EPSG:25830`. No lo cambiamos.
9. `Add` y después `Close`.

![Ventana Data Source Manager, pestaña WFS / OGC API - Features: conexión IDEAS Unidades Administrativas, capa Concejos seleccionada, sistema EPSG:25830](../../images/ch01-03-wfs-concejos.jpg)

En la parte inferior de la ventana hay una casilla, `Only request features overlapping the view extent`. No la tocamos. Solo afecta al dibujo: QGIS carga para el mapa lo que se ve en pantalla y carga el resto cuando movemos el mapa. Con capas enormes, ahorra tiempo. El recuento de objetos y el guardado en un fichero no dependen de ella: QGIS pide igualmente todos los objetos al servicio. Hemos probado las dos posiciones de la casilla: en los dos casos llegan 78 concejos, y al fichero van los 78.

**Comprobación.** Botón derecho en la capa `UnidadesAdministrativas:Concejos` del panel `Layers` → `Show Feature Count`. Junto al nombre de la capa aparece un número entre corchetes: `[78]`. Asturias tiene 78 concejos: han llegado todos.

### Paso 2. Miramos qué ha llegado

**Para qué.** Antes de calcular, entender en qué sistema de coordenadas está la capa y qué hay en su tabla.

**El sistema de coordenadas.** La capa ha llegado en `EPSG:25830`: ETRS89 / UTM zone **30N**. Es uno de los tres sistemas que analizamos al elegir el sistema del proyecto. IDEAS entrega la capa en el huso 30, aunque nuestra ladera está al oeste del meridiano 6° W, en el 29. No hace falta reproyectar nada: QGIS superpone las capas al vuelo, igual que superponía el perímetro de EFFIS en grados con el proyecto en metros.

**Comprobación.** Activamos la capa: los límites de los concejos encajan sobre el mapa y la línea de costa coincide. Seleccionamos la capa `effis_294223` y la arrastramos con el ratón, en el panel `Layers`, por encima de la capa de concejos. Ahora se ve lo principal: **el límite entre dos concejos pasa justo por la zona quemada**.

![Límites de concejos de IDEAS sobre la zona quemada 294223: el límite entre Allande y Tineo cruza la zona quemada. Límites: Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Unidades Administrativas, 2026); límites municipales: Instituto Geográfico Nacional (IGN); perímetro © European Union, EFFIS.](../../images/ch01-03-concejos-over-burn.jpg)

**La tabla.** Botón derecho en la capa de concejos → `Open Attribute Table`. La tabla tiene seis campos:

| Campo | Qué contiene |
|---|---|
| `OBJECTID` | número interno del objeto en la base de datos de IDEAS |
| `CODIGO_INE` | código del municipio en el Instituto Nacional de Estadística (INE): Allande, `33001`; Tineo, `33073`; `33` es el código de la provincia de Asturias |
| `CONCEJO` | nombre en castellano, en mayúsculas: `ALLANDE`, `TINEO` |
| `CONCEYU` | nombre en asturiano: `ALLANDE`, `TINÉU` |
| `st_area_shape_` | superficie calculada en la base de datos de IDEAS, en metros cuadrados |
| `st_length_shape_` | longitud del límite, en metros |

El código INE es el campo más fiable para enlazar datos de fuentes distintas: los nombres se escriben de formas diferentes (Tineo, TINEO, Tinéu), pero el código es uno solo.

### Paso 3. Guardamos una copia propia

**Para qué.** Una capa de un servicio vive en el servidor. Mañana el servidor puede no responder, o pueden actualizar los límites, y nadie podrá repetir nuestro resultado. Por eso lo que el servicio nos ha dado hoy lo guardamos en `data/`, como cualquier dato descargado: sin cambios y con fecha.

1. Dentro de `bustantigo/data/` creamos la carpeta `ideas_<date>`, donde en lugar de `<date>` va la fecha de hoy, por ejemplo `ideas_2026-12-04`. El acuerdo es el mismo que con la base de EFFIS: la fecha en el nombre de la carpeta dice con qué versión de los datos se han obtenido nuestros números.
2. Botón derecho en la capa `UnidadesAdministrativas:Concejos` → `Export` → `Save Features As…`
3. `Format`: `GeoPackage`.
4. `File name`: pulsamos `…`, elegimos la carpeta `data/ideas_<date>/` y el nombre `ideas_concejos`.
5. `Layer name`: `concejos`.
6. `CRS`: dejamos `EPSG:25830`. En `data/` está lo que hemos recibido, tal como lo hemos recibido; solo reproyectamos nuestros propios resultados, en `work/`.
7. La casilla `Add saved file to map` está marcada. `OK`.

![Ventana Save Vector Layer As: GeoPackage, fichero data/ideas_2026-12-04/ideas_concejos.gpkg, capa concejos, sistema EPSG:25830](../../images/ch01-03-save-concejos.jpg)

En el proyecto ha aparecido la capa del fichero. En el panel `Layers` se llama `ideas_concejos — concejos`: primero el nombre del fichero y después el de la capa que contiene. La capa del servicio `UnidadesAdministrativas:Concejos` ya no hace falta: botón derecho → `Remove Layer…`. La conexión con el servicio se queda en `Data Source Manager`.

**Comprobación.** Botón derecho en la capa `ideas_concejos — concejos` → `Show Feature Count`: `[78]`. Botón derecho → `Properties…` → pestaña `Information`: en el apartado `Coordinate Reference System (CRS)`, `EPSG:25830`; en la línea `Feature count`, `78`.

### Paso 4. Cortamos la zona quemada por los límites

**Para qué.** Tener trozos de la zona quemada que sepan, cada uno, en qué concejo están.

En papel sería así. Ponemos un papel de calco con el perímetro de la zona quemada sobre el mapa de municipios y volvemos a repasar la zona quemada, y donde la cruza un límite, repasamos también el límite. Salen dos trozos, y en cada uno escribimos: «zona quemada 294223, Allande» y «zona quemada 294223, Tineo». Eso es exactamente lo que hace `Intersection`.

La intersección es una de las herramientas de procesamiento de QGIS. Todas están reunidas en un panel, `Processing Toolbox`.

1. Menú `Processing` → `Toolbox`. A la derecha se abre el panel `Processing Toolbox`. Con teclas: macOS, `Cmd+Alt+T`; Windows y Linux, `Ctrl+Alt+T`.
2. En el campo de búsqueda de la parte superior del panel escribimos `intersection`. En el grupo `Vector overlay` buscamos `Intersection` y lo abrimos con doble clic.
3. `Input layer`: `effis_294223 [EPSG:32629]`: lo que cortamos.
4. `Overlay layer`: `ideas_concejos — concejos [EPSG:25830]`: con lo que cortamos.
5. `Input fields to keep`: pulsamos `…`, marcamos solo `id`, `OK`. De la zona quemada solo necesitamos su número.
6. `Overlay fields to keep`: pulsamos `…`, marcamos `CODIGO_INE` y `CONCEJO`, `OK`.
7. `Intersection` es el nombre del fichero de salida: pulsamos `…` → `Save to File…`, carpeta `work/`, nombre `effis_294223_by_concejo.gpkg`.
8. `Run`. Cuando en la parte inferior de la ventana aparezca el mensaje de que ha terminado, `Close`.

![Ventana Intersection: Input layer, effis_294223; Overlay layer, concejos; de la zona quemada cogemos el campo id, y de los concejos, CODIGO_INE y CONCEJO; salida, work/effis_294223_by_concejo.gpkg](../../images/ch01-03-intersection.jpg)

¿Por qué de la zona quemada cogemos solo `id` y no los campos `area_ell_ha` y `area_utm_ha` que calculamos antes? Porque `Intersection` corta solo la geometría y copia tal cual los valores de los campos en cada trozo [4]. La superficie de toda la zona quemada, 700,18 ha, acabaría en los dos trozos, y la tabla diría algo falso. Los campos que describen el tamaño de un objeto (superficie, longitud, perímetro) se vuelven a calcular después de cualquier corte.

Nuestras capas están en sistemas de coordenadas distintos: la zona quemada, en el huso 29; los concejos, en el 30. QGIS lleva la segunda capa al sistema de la primera, así que el resultado queda en el sistema de la zona quemada, `EPSG:32629`. Es lo que necesitamos: todos nuestros resultados los tenemos en el sistema del proyecto.

**Comprobación.** En el proyecto ha aparecido la capa `effis_294223_by_concejo`. `Show Feature Count`: `[2]`. `Properties…` → `Information`: `EPSG:32629`. En la tabla de atributos hay dos filas: `ALLANDE` con el código `33001` y `TINEO` con el código `33073`; las dos con `id` `294223`.

Hacemos clic con la herramienta `Identify Features` en el trozo occidental, el de Allande, y desplegamos el apartado `(Derived)`. En la línea `Parts` pone 2. La segunda parte es una astilla diminuta, de unos 11 metros cuadrados: en un sitio, el límite de los concejos pasa casi por el borde de la zona quemada, y entre las dos líneas ha quedado una franja estrecha. Los límites de IDEAS y el perímetro de EFFIS los han dibujado personas distintas con datos distintos, así que estas astillas en la junta son normales. No afecta a la superficie: 0,001 ha.

![La zona quemada cortada en dos trozos por el límite de concejos: Allande al oeste, Tineo al este. Límites: Origen de los datos: Administración del Principado de Asturias, CC BY 4.0 (Unidades Administrativas, 2026); límites municipales: Instituto Geográfico Nacional (IGN); perímetro © European Union, EFFIS.](../../images/ch01-03-by-concejo.jpg)

### Paso 5. Calculamos las superficies de los trozos y comprobamos con la suma

**Para qué.** Tener la respuesta en hectáreas y asegurarnos de que al cortar no se ha perdido nada ni se ha contado nada dos veces.

Calculamos la superficie igual que la de la zona quemada entera, de dos maneras: sobre el elipsoide (la principal) y en el plano UTM (la comprobación). Primero revisamos los ajustes del proyecto: menú `Project` → `Properties…` → pestaña `General` → apartado `Measurements`. Tiene que poner `Ellipsoid`: `WGS 84`; `Units for area measurement`: `Hectares`. `OK`.

1. Botón derecho en la capa `effis_294223_by_concejo` → `Open Attribute Table`.
2. Activamos la edición: menú `Layer` → `Toggle Editing`.
3. En la barra de la tabla pulsamos `Open Field Calculator` (el icono del ábaco).
4. Está marcado `Create a new field`. `Output field name`: `area_ell_ha`. `Output field type`: `Decimal number (real)`. En el cuadro de la expresión escribimos:

```
$area
```

`$area` es la superficie del objeto sobre el elipsoide, en las unidades elegidas en los ajustes del proyecto, es decir, en hectáreas. Pulsamos `OK`.

5. Otra vez `Open Field Calculator`. Está marcado `Create a new field`. `Output field name`: `area_utm_ha`. `Output field type`: `Decimal number (real)`. En el cuadro de la expresión:

```
area($geometry) / 10000
```

`$geometry` es la geometría del objeto; `area(...)`, su superficie en el plano, en las unidades del sistema de coordenadas de la capa, es decir, en metros cuadrados UTM 29N; dividimos entre 10 000 para tenerla en hectáreas. Pulsamos `OK`.

6. Guardamos: menú `Layer` → `Toggle Editing` → `Save`.

**Data**

- trozos: `work/effis_294223_by_concejo.gpkg`, 2 objetos, EPSG:32629;
- elipsoide: WGS 84; plano: UTM 29N;
- zona quemada entera: 700,18 ha sobre el elipsoide, 700,23 ha en el plano.

**Comprobación.** En la tabla hay dos columnas nuevas. A nosotros nos ha salido:

| Concejo | Código INE | Sobre el elipsoide, ha | En el plano UTM 29N, ha | Proporción de la zona quemada |
|---|---|---|---|---|
| Allande | 33001 | 402,89 | 402,91 | 57,5 % |
| Tineo | 33073 | 297,29 | 297,31 | 42,5 % |
| suma | | 700,18 | 700,23 | 100 % |

![Tabla de atributos de effis_294223_by_concejo: Allande y Tineo, códigos INE, campos area_ell_ha y area_utm_ha](../../images/ch01-03-areas-table.jpg)

La proporción es la superficie del trozo dividida entre la superficie de toda la zona quemada: `402.89 / 700.18 = 0.575`, es decir, el 57,5 %.

La suma de los trozos es 700,18 ha sobre el elipsoide y 700,23 en el plano, exactamente lo mismo que la zona quemada entera. Es decir, no hay huecos ni solapes. Comparamos métodos iguales: elipsoide con elipsoide, plano con plano. (Si sumas las superficies planas redondeadas a centésimas, sale 700,22: esa centésima es el redondeo, no una pérdida.)

### Paso 6. Medimos cuánto límite pasa por la zona quemada

**Para qué.** Saber cuánto depende la respuesta de la precisión del propio límite. Para eso necesitamos la longitud del límite dentro de la zona quemada: cada metro que se desplaza el límite pasa de un concejo a otro una franja tan larga como toda esa línea y de un metro de ancho.

La longitud se puede medir sin dibujar la línea. El perímetro de cada trozo tiene dos partes: su tramo del borde de la zona quemada y el límite entre concejos. Si sumamos los perímetros de los dos trozos, todo el borde de la zona quemada entra en la suma una vez, y el límite, dos veces, una por cada trozo. Por tanto:

```
border_m = (perimeter_allande + perimeter_tineo - perimeter_whole) / 2
```

`border_m` es la longitud del límite dentro de la zona quemada, en metros; `perimeter_allande` y `perimeter_tineo`, los perímetros de los trozos; `perimeter_whole`, el perímetro de la zona quemada entera.

**Los perímetros de los trozos.**

1. En la tabla de atributos de la capa `effis_294223_by_concejo` activamos la edición: menú `Layer` → `Toggle Editing`.
2. `Open Field Calculator`. Está marcado `Create a new field`. `Output field name`: `perim_m`. `Output field type`: `Decimal number (real)`. En el cuadro de la expresión:

```
perimeter($geometry)
```

`perimeter(...)` es el perímetro en el plano, en las unidades del sistema de coordenadas de la capa, es decir, en metros UTM 29N [9]. Usamos esta función y no `$perimeter` porque `$perimeter` da el perímetro en las unidades del proyecto, y las hemos puesto en kilómetros; en el plano y sobre el elipsoide, el perímetro difiere aquí menos de un metro. Pulsamos `OK`.

3. Guardamos: `Layer` → `Toggle Editing` → `Save`.

**El perímetro de la zona quemada entera.** No hace falta guardarlo en un campo: basta con mirarlo.

1. Botón derecho en la capa `effis_294223` → `Open Attribute Table`.
2. `Open Field Calculator`. En el cuadro de la expresión escribimos `perimeter($geometry)`.
3. Leemos la línea `Preview` debajo del cuadro de la expresión: `16285.70…`. Pulsamos `Cancel`: no se crea el campo y el fichero no cambia.

**Data**
- perímetros de los trozos: campo `perim_m` de `work/effis_294223_by_concejo.gpkg`;
- perímetro de la zona quemada entera: `work/effis_294223.gpkg`, UTM 29N.

**Comprobación.** A nosotros nos ha salido: Allande, 12 842,0 m; Tineo, 12 122,8 m; zona quemada entera, 16 285,7 m. Sustituimos:

```
(12842.0 + 12122.8 - 16285.7) / 2 = 4339.6
```

El límite recorre la zona quemada a lo largo de 4,34 km. Desplazarlo un metro pasa `4339.6 × 1 / 10000 = 0.43` hectáreas de un lado a otro.

### Paso 7. Lo anotamos

**Para qué.** Para saber dentro de un mes de dónde salen los números y con qué versión de los datos se han obtenido.

En `log.txt` añadimos:

```
## Whose land — <today's date>
- IDEAS WFS UnidadesAdministrativas, layer Concejos: 78 features, EPSG:25830
- saved as data/ideas_<date>/ideas_concejos.gpkg (layer concejos)
- Intersection effis_294223 x concejos: work/effis_294223_by_concejo.gpkg, EPSG:32629, 2 features
- Allande (INE 33001): 402.89 ha (57.5 %) | Tineo (INE 33073): 297.29 ha (42.5 %)
- sum 700.18 ha = whole burn; EFFIS COMMUNE says Allande only
- border inside the burn 4339.6 m: 1 m of shift moves 0.43 ha between concejos
```

En lugar de `<date>` y `<today's date>` ponemos nuestras fechas.

Guardamos el proyecto: menú `Project` → `Save` (macOS, `Cmd+S`; Windows y Linux, `Ctrl+S`).

## Qué ha salido y qué significa

**La zona quemada está en dos concejos.** 402,89 ha (57,5 %) en Allande y 297,29 ha (42,5 %) en Tineo. El registro de EFFIS atribuye todo el incendio a Allande, y en realidad más de dos quintos de la zona quemada están en Tineo. El campo `COMMUNE` sirve como pista de dónde buscar, pero no como respuesta.

**La respuesta casi no depende de la precisión del límite.** Cada metro que se desplaza el límite pasa 0,43 ha de un concejo a otro. Aunque la línea sobre el terreno pasara 10 metros más allá, serían 4,3 ha, el 0,6 % de la zona quemada, y cada proporción cambiaría menos de un punto. Comparémoslo con el borde de la propia zona quemada con el mismo desplazamiento, un píxel de Sentinel-2, 20 m: el límite pasaría `4339.6 × 20 / 10000 = 8.7` ha, y la superficie de la zona quemada cambiaría unas 33 ha. La incertidumbre del perímetro de la zona quemada es unas cuatro veces mayor que la del límite.

**La astilla de 11 m²** de la junta no es un error, sino la huella de que las dos líneas las dibujaron personas distintas con datos distintos. No afecta a la superficie, pero hay que tener en cuenta estas astillas: aparecen dondequiera que se juntan capas de fuentes distintas, y volveremos a encontrarlas cuando superpongamos nuestros perímetros a los de otros.

**Para la investigación.** La capa `concejos` es ahora el marco exterior del área de estudio. Los sitios para comparar los buscaremos solo dentro de Allande y Tineo, y de cada parche quemado sabremos en qué concejo está, por el código INE, no por el nombre.

## Tres preguntas

1. ¿Por qué no nos fiamos del campo `COMMUNE` del registro de EFFIS?

   :::{dropdown} Respuesta
   En el campo solo cabe un nombre, y una zona quemada puede estar en varios municipios. Es una afirmación que hay que comprobar con una fuente oficial independiente. La comprobamos con los límites de IDEAS: los concejos son dos, Allande y Tineo, y en Tineo están más de dos quintos de la zona quemada.
   :::

2. ¿Por qué hemos cortado la zona quemada con la herramienta `Intersection` y no con `Clip`?

   :::{dropdown} Respuesta
   `Clip` también habría cortado la zona quemada por los límites, pero los trozos habrían conservado solo los atributos de la zona quemada, y no sabríamos qué trozo está en qué concejo. `Intersection` da a cada trozo los atributos de las dos capas: el número de la zona quemada y el código y el nombre del concejo.
   :::

3. ¿Para qué hemos medido la longitud del límite dentro de la zona quemada, si las superficies ya estaban calculadas?

   :::{dropdown} Respuesta
   Para saber cuánto depende la respuesta de la precisión del propio límite. La línea está dibujada con una precisión de metros y podría estar en disputa. Una longitud de 4,34 km significa que un metro de desplazamiento pasa 0,43 ha de un lado a otro, y 10 m, el 0,6 % de la zona quemada. La respuesta es estable, y ahora lo sabemos, no lo suponemos.
   :::

## Por qué podemos fiarnos

- **Los datos.** Los límites vienen de la capa oficial del Gobierno de Asturias. La copia con fecha está en nuestra carpeta `data/` sin cambios; han llegado los 78 concejos.
- **La propia línea.** Dentro de la región, IDEAS reproduce la base nacional BDLJE [5]. Lo hemos comprobado en nuestro límite (el cálculo está en el repositorio del proyecto, `research/code/border_allande_tineo.py`): los vértices de la línea de IDEAS dentro de la zona quemada están a no más de 6 cm de la línea de la base nacional del IGN. En esa base, el tramo del límite Allande–Tineo junto a la zona quemada está marcado como línea acordada, es decir, no provisional [7].
- **La suma.** La suma de los trozos es igual a la superficie de la zona quemada entera, tanto sobre el elipsoide como en el plano.
- **La sensibilidad.** La respuesta aguanta un desplazamiento del límite: un metro de desplazamiento, 0,43 ha.
- **Qué no está comprobado.** No sabemos por dónde pasa el límite sobre el terreno: la precisión de su dibujo es, en el mejor de los casos, de escala 1:25 000 [6]. Y seguimos repartiendo el perímetro de EFFIS, no la zona quemada real: hasta qué punto coinciden lo mostrará nuestro propio mapa de la zona quemada.

## Dato curioso

El límite con el que hoy hemos cortado la zona quemada no es solo una línea en un mapa. Desde 1870, cuando se fundó el Instituto Geográfico Nacional, hasta mediados del siglo XX, sus topógrafos levantaron las actas de deslinde de los municipios, y con ellas trazaron los límites en el mapa topográfico nacional [8]. Las líneas digitales llegaron después, al digitalizar los mapas impresos; por eso su precisión está limitada a la escala 1:25 000 [6]. Y donde los municipios vecinos nunca llegaron a un acuerdo, la línea sigue marcada en la base como provisional [6]. Así que detrás del estado «acordada» de nuestro límite está el acuerdo de las dos partes.

## Trucos de programador

- **El número de objetos es la primera comprobación de todo lo que llega de un servicio.** `Show Feature Count` tarda un segundo y dice enseguida si ha llegado todo.
- **Un servicio no es un archivo.** Todo lo que cogemos de un servicio y con lo que calculamos lo guardamos en `data/` con fecha. Dentro de un año se podrá repetir el cálculo con los mismos datos.
- **Lleva a la intersección solo los campos que necesitas.** `Input fields to keep` y `Overlay fields to keep` dan una tabla corta, sin valores viejos que después del corte dirían algo falso.
- **La suma de las partes es igual al todo.** Después de cualquier corte (`Intersection`, `Clip`, `Split with lines`), suma las superficies de los trozos y compáralas con la superficie del total.
- **La longitud del límite común, con los perímetros.** La suma de los perímetros de los trozos menos el perímetro del total, dividida entre dos. No hace falta dibujar la línea.
- **Código, no nombre.** Enlaza los datos por el código INE, no por el nombre: `TINEO`, `Tineo` y `Tinéu` son para el ordenador tres palabras distintas.

## Términos nuevos

| Término | Qué es |
|---|---|
| Concejo (*conceyu*) | municipio de Asturias; hay 78 en total |
| INE, código INE | Instituto Nacional de Estadística; código de cinco cifras del municipio: dos de la provincia y tres del municipio |
| IDEAS | Infraestructura de Datos Espaciales de Asturias: la infraestructura de datos espaciales del Gobierno de Asturias |
| BDLJE | Base de Datos de Límites Jurisdiccionales de España: la base nacional de límites de municipios, provincias y comunidades autónomas; la mantiene el IGN |
| Línea provisional (*provisional*) | tramo de límite sin validez jurídica: los vecinos no se han puesto de acuerdo sobre por dónde pasa |
| WFS, Web Feature Service | servicio web que envía los propios objetos con sus atributos |
| XYZ Tiles, WMS | servicios web que envían una imagen del mapa ya hecha |
| Data Source Manager | ventana de QGIS con la que se conectan ficheros, bases de datos y servicios web |
| Processing Toolbox | panel de QGIS con todas las herramientas de procesamiento |
| Intersection | intersección: la parte común de los objetos de dos capas; cada trozo recibe los atributos de las dos |
| Clip | recorte: corta una capa con los límites de otra, pero solo conserva los atributos de la primera |
| Input layer / Overlay layer | la capa que cortamos / la capa con la que cortamos |
| Multipart, partes | objeto formado por varios trozos separados; el número de partes es la línea `Parts` de `Identify Results` |
| Astilla (*sliver*) | trozo diminuto en la junta de dos líneas dibujadas con datos distintos |

## Errores posibles

**En la ventana `Data Source Manager`, después de `Connect`, la lista sale vacía o da un error.** Revisa la dirección: tiene que estar pegada entera, sin espacio al final. Comprueba la conexión a internet. Si el servidor del Gobierno de Asturias no responde, espera y vuelve a probar más tarde: pasa con cualquier servicio.

**La capa tiene menos de 78 concejos.** El servicio no ha enviado todos los objetos: pasa si la conexión se cortó a medias. Quita la capa y añádela de nuevo.

**`Intersection` ha dado una capa vacía.** Comprueba que en `Input layer` está la zona quemada y en `Overlay layer`, los concejos, y que las dos capas están en el mismo sitio del mapa.

**En la tabla de los trozos, los dos tienen una superficie de 700,18.** Dejaste todos los campos en `Input fields to keep`, y la superficie vieja de la zona quemada se ha copiado en los dos trozos. No es un error de la herramienta: funciona así. Calcula las superficies de nuevo (paso 5) en campos nuevos o repite la intersección cogiendo de la zona quemada solo `id`.

**La superficie sale en metros cuadrados y no en hectáreas.** En los ajustes del proyecto no está elegido `Hectares` (paso 5), o en la expresión con `area($geometry)` falta dividir entre 10 000.

**El perímetro sale un número como 12,84.** Has escrito `$perimeter` en lugar de `perimeter($geometry)`: es el perímetro en kilómetros, las unidades del proyecto. Vuelve a calcular el campo con `perimeter($geometry)`.

**La suma de los trozos no es igual a la superficie de la zona quemada.** Compara métodos iguales: elipsoide con elipsoide (700,18), plano con plano (700,23).

## Pruébalo con tus datos

Coge tu propio perímetro (una zona quemada, una parcela, un cuartel forestal) y los límites municipales de tu región. En España, cada comunidad autónoma tiene su infraestructura de datos con servicios WFS; los límites de todo el país los tiene el Instituto Geográfico Nacional. Interseca el perímetro con los límites, calcula las superficies de los trozos sobre el elipsoide y comprueba que su suma es igual a la superficie del total. Después mide, con los perímetros, la longitud del límite dentro del perímetro y calcula cuántas hectáreas pasa de un lado a otro un desplazamiento del límite de 10 m.

## Tres ejercicios

1. ¿Qué proporción de su territorio ha perdido en el fuego cada concejo? Calcula la superficie de Allande y de Tineo sobre el elipsoide: en la capa `ideas_concejos — concejos`, elige el concejo con la herramienta `Identify Features` y lee en el apartado `(Derived)` la línea `Area (Ellipsoidal)`, o abre `Field Calculator`, escribe `$area` y lee `Preview`, sin guardar el campo. Divide entre esa superficie la superficie quemada en el concejo.

   :::{dropdown} Respuesta
   A nosotros nos sale Allande, 33 937,1 ha, y Tineo, 54 085,1 ha. Proporciones: `402.89 / 33937.1 = 0.0119`, es decir, alrededor del 1,2 % del territorio de Allande; `297.29 / 54085.1 = 0.0055`, alrededor del 0,55 % del territorio de Tineo. En hectáreas, Allande ha perdido más, y la proporción de su territorio también es mayor: más del doble.
   :::

2. (Sobre la superficie sobre el elipsoide y en el plano.) En la tabla de la capa `ideas_concejos — concejos`, el campo `st_area_shape_` de Allande pone 339859611.6: son metros cuadrados, es decir, 33 986,0 ha, y sobre el elipsoide nos han salido 33 937,1 ha. ¿De dónde sale una diferencia de casi 49 hectáreas?

   :::{dropdown} Respuesta
   `st_area_shape_` es la superficie en el plano calculada en el sistema de IDEAS, `EPSG:25830`, es decir, en el huso UTM 30. Allande está al oeste de 6° W, fuera del huso 30, donde la proyección deforma más las superficies. La superficie sobre el elipsoide no depende del huso; por eso es la que usamos, y la plana la guardamos solo como comprobación. Si se usa el plano del huso 29, salen 33 938,7 ha (el cálculo está en el repositorio del proyecto, `research/code/area_by_concejo_294223.py`), casi lo mismo que sobre el elipsoide.
   :::

3. (Sobre las coordenadas del proyecto.) ¿En qué concejo está el centro de la zona quemada, el punto `688473, 4801954` en EPSG:32629? Búscalo en el mapa con el campo `Coordinate` de la parte inferior de la ventana y haz clic con la herramienta `Identify Features` en la capa `effis_294223_by_concejo`.

   :::{dropdown} Respuesta
   En Allande, código INE 33001. El límite con Tineo pasa más al este.
   :::

## Lo que ya sabemos hacer

- Distinguir un servicio de imágenes de un servicio de objetos y conectar un servicio WFS.
- Guardar en nuestro proyecto los datos de un servicio, con fecha, y comprobar que ha llegado todo.
- Elegir entre `Select by Location`, `Clip` e `Intersection`, y cortar una capa con los límites de otra quedándonos solo con los campos necesarios.
- Volver a calcular las superficies de los trozos y comprobarlas con la suma.
- Medir la longitud de un límite común con los perímetros y estimar cuánto depende la respuesta del límite.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `ideas_concejos.gpkg`, capa `concejos`: los 78 concejos de Asturias, IDEAS, EPSG:25830 | `bustantigo/data/ideas_<date>/` |
| `effis_294223_by_concejo.gpkg`: la zona quemada por concejos, campos `id`, `CODIGO_INE`, `CONCEJO`, `area_ell_ha`, `area_utm_ha`, `perim_m` | `bustantigo/work/` |
| el proyecto con las capas `ideas_concejos — concejos` y `effis_294223_by_concejo` | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo: QGIS Documentation. Training Manual, Lesson: Web Feature Services. <https://docs.qgis.org/latest/en/docs/training_manual/online_resources/wfs.html> — consultado el 4 de diciembre de 2026.

1. Ibídem: WFS envía los propios objetos; WMS, una imagen ya hecha.
2. Principado de Asturias, IDEAS. Servicio WFS `UnidadesAdministrativas`, capa `Concejos`. <https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer> — obtenido el 4 de diciembre de 2026.
3. SITPA-IDEAS. Licencias y términos de uso. <https://ideas.asturias.es/licencias-terminos-uso> — consultado el 4 de diciembre de 2026.
4. QGIS Documentation. User Manual, Processing algorithms: Vector overlay → Clip, Intersection (aviso «Geometry modification only»). <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectoroverlay.html> — consultado el 4 de diciembre de 2026.
5. Principado de Asturias. Descripción de las capas del servicio `UnidadesAdministrativas`. <https://sig.asturias.es/servicios/rest/services/UnidadesAdministrativas/MapServer/layers> — consultado el 4 de diciembre de 2026.
6. Instituto Geográfico Nacional. Divisiones Administrativas de España (BDLJE): descripción, precisión, líneas provisionales, formatos. <https://datos.gob.es/es/catalogo/e00125901-spaignllm> — consultado el 7 de diciembre de 2026.
7. Instituto Geográfico Nacional. Servicio WFS INSPIRE `unidades-administrativas`, capa `au:AdministrativeBoundary`, línea Allande–Tineo (`M34033333001M34033333073`), campo `legalStatus`: `agreed`. <https://www.ign.es/wfs-inspire/unidades-administrativas> — obtenido el 7 de diciembre de 2026. Licencia: «BDLJE CC-BY 4.0 ign.es».
8. Instituto Geográfico Nacional. La hoja registral (Jornadas Ibéricas de Infraestructuras de Datos Espaciales, 2015): historia de las actas de deslinde de los municipios desde 1870. <https://idee.es/resources/presentaciones/JIIDE15/20151104/8_La_hoja_registral_JIIDE.pdf> — consultado el 7 de diciembre de 2026.
9. QGIS Documentation. User Manual, List of functions: Geometry functions → `perimeter`, `$perimeter`. <https://docs.qgis.org/latest/en/docs/user_manual/expressions/functions_list.html> — consultado el 7 de diciembre de 2026.
