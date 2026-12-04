---
title: "1.3 De quién es esta tierra"
site:
  hide_footer_links: true
---

## Dónde estamos

Tenemos un proyecto de QGIS en el sistema de coordenadas EPSG:32629 y el perímetro de la zona quemada del 6 de abril de 2026 de EFFIS, `work/effis_294223.gpkg`, con una superficie de 700,18 ha. En el registro de EFFIS el incendio tiene un solo municipio: Allande. Pero el incendio fue en el límite entre dos municipios, y nuestra ladera es el lugar de toda la investigación. Antes de seguir midiendo nada en ella, hay que saber en qué tierra está. La pregunta de la lección: ¿qué parte de la zona quemada está en Allande y qué parte en Tineo?

## Qué tendremos al final

- Los límites oficiales de los 78 municipios de Asturias, guardados en nuestro proyecto con fecha: `data/ideas_<date>/ideas_concejos.gpkg`.
- La zona quemada cortada por el límite de los municipios, con la superficie de cada trozo: `work/effis_294223_by_concejo.gpkg`.
- La respuesta con un número: cuántas hectáreas de la zona quemada hay en Allande y cuántas en Tineo.
- Una habilidad: coger datos de un servicio web, intersecar dos capas y calcular bien las superficies de los trozos.

## Para qué lo necesita la investigación

En Asturias, el municipio se llama **concejo** (en asturiano, *conceyu*). Es lo primero que se pregunta de cualquier lugar de Asturias: el concejo figura en los registros de incendios (hasta EFFIS tiene ese campo), en las estadísticas y en cualquier conversación con la administración local sobre la ladera. Si nos fiamos del registro de EFFIS, atribuiremos todo el incendio a Allande, y todo lo que calculemos después «por municipios» estará mal.

Por eso hoy hacemos lo que hace un ingeniero con cualquier afirmación ajena: ponemos al lado una fuente oficial independiente y comprobamos. El plan es sencillo:

1. coger los límites oficiales de los concejos del Gobierno de Asturias;
2. guardarlos en nuestro proyecto;
3. cortar con ellos la zona quemada;
4. calcular la superficie de cada trozo y comprobar la suma.

## Paso 1. Qué es un servicio web de objetos

En la lección 1.1 ya cogimos datos de internet: el mapa base de OpenStreetMap a través de `XYZ Tiles`. El mapa base es una **imagen**. El servidor envía cuadraditos de imagen ya hechos y QGIS los junta en un mapa. Se puede mirar, pero no se puede calcular con él: una imagen no tiene objetos, ni tabla, ni superficies.

Hay servicios de otro tipo, que envían **los propios objetos**: perímetros con sus atributos, iguales que los de nuestro GeoPackage. El estándar más extendido para estos servicios es **WFS, Web Feature Service**, el «servicio de objetos» [1]. En QGIS, una capa de un servicio WFS se comporta como una capa vectorial normal: tiene tabla de atributos, se puede seleccionar con una expresión, medir, intersecar y guardar en un fichero propio.

| | Servicio de imágenes (XYZ, WMS) | Servicio de objetos (WFS) |
|---|---|---|
| qué envía el servidor | una imagen ya hecha | perímetros y sus atributos |
| tabla de atributos | no | sí |
| se puede medir e intersecar | no | sí |
| para qué lo usamos | mapa base | datos para calcular |

Los límites oficiales de los concejos los mantiene el Gobierno de Asturias. Los publica en su infraestructura de datos espaciales **IDEAS** (*Infraestructura de Datos Espaciales de Asturias*), entre otras cosas mediante el servicio WFS `UnidadesAdministrativas` (unidades administrativas) [2].

## Paso 2. Conectamos el servicio y cargamos los concejos

**Data**

- servicio: IDEAS, `UnidadesAdministrativas`, WFS;
- dirección: `https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer`
- licencia: CC BY 4.0; la fuente se cita con la fórmula «Unidades Administrativas 2026 CC-BY 4.0, Administración del Principado de Asturias» [3].

El servicio se conecta una sola vez, como conectamos `XYZ Tiles` en la lección 1.1: damos un nombre a la conexión y escribimos la dirección. Después QGIS la recuerda.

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

Ahora, sobre `EPSG:25830`. Es ETRS89 / UTM zone **30N**: no es nuestro huso 29. El Gobierno de Asturias tiene todos sus datos en el huso 30, aunque el límite entre husos, el meridiano 6° oeste, divide la región en dos y nuestra ladera está más al oeste, en el 29 (lección 1.1). No reproyectamos nada: QGIS superpone las capas al vuelo, igual que superponía el perímetro de EFFIS en grados con el proyecto en metros.

**Comprobación.** Activamos la capa: los límites grises de los concejos encajan sobre el mapa base y la línea de costa coincide. Seleccionamos la capa `effis_294223` y la ponemos por encima de la capa de concejos en el panel `Layers` (arrastrándola con el ratón). Ahora se ve lo principal: **el límite entre dos concejos pasa justo por la zona quemada**.

![Límites de concejos de IDEAS sobre la zona quemada 294223: el límite entre Allande y Tineo cruza la zona quemada. Límites: Unidades Administrativas 2026 CC-BY 4.0, Administración del Principado de Asturias; perímetro © European Union, EFFIS.](../../images/ch01-03-concejos-over-burn.jpg)

Abre la tabla de atributos de la capa: botón derecho → `Open Attribute Table`. Tiene seis campos:

| Campo | Qué contiene |
|---|---|
| `OBJECTID` | número interno del objeto en la base de datos de IDEAS |
| `CODIGO_INE` | código del municipio en el Instituto Nacional de Estadística (INE): Allande, `33001`; Tineo, `33073`; `33` es el código de la provincia de Asturias |
| `CONCEJO` | nombre en castellano, en mayúsculas: `ALLANDE`, `TINEO` |
| `CONCEYU` | nombre en asturiano: `ALLANDE`, `TINÉU` |
| `st_area_shape_` | superficie calculada en la base de datos de IDEAS, en metros cuadrados |
| `st_length_shape_` | longitud del límite, en metros |

El código INE es el campo más fiable para enlazar datos de fuentes distintas: los nombres se escriben de formas diferentes (Tineo, TINEO, Tinéu), pero el código es uno solo.

## Paso 3. Guardamos una copia propia

Una capa de un servicio vive en el servidor. Mañana el servidor puede no responder, o pueden actualizar los límites, y entonces nadie podrá repetir nuestro resultado. Por eso lo que el servicio nos ha dado hoy lo guardamos en `data/`, como cualquier dato descargado: sin cambios y con fecha.

1. Dentro de `bustantigo/data/` creamos la carpeta `ideas_<date>`, donde en lugar de `<date>` va la fecha de hoy, por ejemplo `ideas_2026-12-04`. Es el mismo acuerdo que con la base de EFFIS en la lección 1.2: la fecha en el nombre de la carpeta dice con qué versión de los datos se han obtenido nuestros números.
2. Botón derecho en la capa `UnidadesAdministrativas:Concejos` → `Export` → `Save Features As…`
3. `Format`: `GeoPackage`.
4. `File name`: `…`, carpeta `data/ideas_<date>/`, nombre `ideas_concejos`.
5. `Layer name`: `concejos`.
6. `CRS`: dejamos `EPSG:25830`. En `data/` está lo que hemos recibido, tal como lo hemos recibido; solo reproyectaremos nuestros propios resultados, en `work/`.
7. La casilla `Add saved file to map` está marcada. `OK`.

![Ventana Save Vector Layer As: GeoPackage, fichero data/ideas_2026-12-04/ideas_concejos.gpkg, capa concejos, sistema EPSG:25830](../../images/ch01-03-save-concejos.jpg)

En el proyecto ha aparecido la capa del fichero. En el panel `Layers` se llama `ideas_concejos — concejos`: primero el nombre del fichero y después el de la capa que contiene. La capa del servicio `UnidadesAdministrativas:Concejos` ya no hace falta: botón derecho → `Remove Layer…`. La conexión con el servicio se queda en `Data Source Manager`.

**Comprobación.** `Show Feature Count` de la capa `ideas_concejos — concejos`: `[78]`. Botón derecho → `Properties…` → pestaña `Information`: `EPSG:25830`, `Feature count`: `78`.

## Paso 4. Cortamos la zona quemada por los límites

Tenemos que cortar el perímetro de la zona quemada por los límites de los concejos de forma que cada trozo sepa en qué concejo está. Esta operación se llama **intersección** (*intersection*). Coge la parte común de los objetos de dos capas y da a cada trozo los atributos de las dos: de la zona quemada, su número; del concejo, su código y su nombre.

En papel sería así. Ponemos un papel de calco con el perímetro de la zona quemada sobre el mapa de municipios y volvemos a repasar la zona quemada, pero donde la cruza un límite, repasamos también el límite. Salen dos trozos, y en cada uno escribimos: «zona quemada 294223, Allande» y «zona quemada 294223, Tineo». Eso es exactamente lo que hace `Intersection`.

La intersección es una de las herramientas de procesamiento de QGIS. Todas están reunidas en un panel, `Processing Toolbox`.

1. Menú `Processing` → `Toolbox`. A la derecha se abre el panel `Processing Toolbox`. Con teclas: macOS, `Cmd+Alt+T`; Windows y Linux, `Ctrl+Alt+T`.
2. En el campo de búsqueda de la parte superior del panel escribimos `intersection`. En el grupo `Vector overlay` buscamos `Intersection` y lo abrimos con doble clic.
3. `Input layer`: `effis_294223 [EPSG:32629]`: lo que cortamos.
4. `Overlay layer`: `ideas_concejos — concejos [EPSG:25830]`: con lo que cortamos.
5. `Input fields to keep`: pulsamos `…`, marcamos solo `id`, `OK`. De la zona quemada solo necesitamos su número.
6. `Overlay fields to keep`: `…`, marcamos `CODIGO_INE` y `CONCEJO`, `OK`.
7. `Intersection` (es el nombre del fichero de salida): pulsamos `…` → `Save to File…`, carpeta `work/`, nombre `effis_294223_by_concejo.gpkg`.
8. `Run`. Cuando en la parte inferior de la ventana aparezca el mensaje de que ha terminado, `Close`.

![Ventana Intersection: Input layer, effis_294223; Overlay layer, concejos; de la zona quemada cogemos el campo id, y de los concejos, CODIGO_INE y CONCEJO; salida, work/effis_294223_by_concejo.gpkg](../../images/ch01-03-intersection.jpg)

¿Por qué de la zona quemada cogemos solo `id` y no los campos `area_ell_ha` y `area_utm_ha` de la lección 1.2? Porque `Intersection` corta **solo la geometría**. Los valores de los campos los copia tal cual en cada trozo [4]. La superficie de toda la zona quemada, 700,18 ha, acabaría en los dos trozos, y la tabla diría algo falso. Los campos que describen el tamaño de un objeto (superficie, longitud, perímetro) se vuelven a calcular después de cualquier corte. Es lo que hacemos en el paso siguiente.

Las capas están en sistemas de coordenadas distintos: la zona quemada, en el huso 29; los concejos, en el 30. QGIS lleva la segunda capa al sistema de la primera, así que el resultado queda en el sistema de la zona quemada, `EPSG:32629`. Es lo que necesitamos: todos nuestros resultados los tenemos en el sistema del proyecto.

**Comprobación.** En el proyecto ha aparecido la capa `effis_294223_by_concejo`. `Show Feature Count`: `[2]`. `Properties…` → `Information`: `EPSG:32629`. En la tabla de atributos hay dos filas: `ALLANDE` con el código `33001` y `TINEO` con el código `33073`; las dos con `id` `294223`.

Haz clic con la herramienta `Identify Features` en el trozo occidental, el de Allande, y despliega el apartado `(Derived)`. En la línea `Parts` pone 2. La segunda parte es un recorte diminuto, de unos 11 metros cuadrados: en un sitio, el límite de los concejos pasa casi por el borde de la zona quemada, y entre las dos líneas ha quedado una franja estrecha. Los límites de IDEAS y el perímetro de EFFIS los han dibujado personas distintas con datos distintos, así que estos recortes en la junta son normales. No afectan a la superficie: 0,001 ha.

![La zona quemada cortada en dos trozos por el límite de concejos: Allande al oeste, Tineo al este. Límites: Unidades Administrativas 2026 CC-BY 4.0, Administración del Principado de Asturias; perímetro © European Union, EFFIS.](../../images/ch01-03-by-concejo.jpg)

## Paso 5. Calculamos las superficies de los trozos

Calculamos la superficie igual que en la lección 1.2, de dos maneras: sobre el elipsoide (la principal) y en el plano UTM (la comprobación). Los ajustes del proyecto de aquella lección se han conservado: `Project` → `Properties…` → `General` → `Measurements`: `Ellipsoid`, `WGS 84`; superficies en `Hectares`. Comprueba que siga así.

1. Seleccionamos la capa `effis_294223_by_concejo` y abrimos su tabla de atributos: botón derecho → `Open Attribute Table`.
2. Activamos la edición: menú `Layer` → `Toggle Editing`.
3. En la barra de la tabla pulsamos `Open Field Calculator` (el icono del ábaco).
4. Está marcado `Create a new field`. `Output field name`: `area_ell_ha`. `Output field type`: `Decimal number (real)`. En el cuadro de la expresión:

```
$area
```

`$area` es la superficie del objeto sobre el elipsoide, en las unidades del proyecto, es decir, en hectáreas. `OK`.

5. Otra vez `Open Field Calculator`. `Output field name`: `area_utm_ha`, mismo tipo. Expresión:

```
area($geometry) / 10000
```

`$geometry` es la geometría del objeto; `area(...)`, su superficie en el plano, en las unidades del sistema de la capa, es decir, en metros cuadrados UTM 29N; dividimos entre 10 000 para tenerla en hectáreas. `OK`.

6. Guardamos: `Layer` → `Toggle Editing` → `Save`.

**Data**

- trozos: `work/effis_294223_by_concejo.gpkg`, 2 objetos, EPSG:32629;
- elipsoide: WGS 84; plano: UTM 29N;
- zona quemada entera (lección 1.2): 700,18 ha sobre el elipsoide, 700,23 ha en el plano.

Lo que nos ha salido:

| Concejo | Código INE | Sobre el elipsoide, ha | En el plano UTM 29N, ha | Proporción de la zona quemada |
|---|---|---|---|---|
| Allande | 33001 | 402,89 | 402,91 | 57,5 % |
| Tineo | 33073 | 297,29 | 297,31 | 42,5 % |
| suma | | 700,18 | 700,23 | 100 % |

![Tabla de atributos de effis_294223_by_concejo: Allande y Tineo, códigos INE, campos area_ell_ha y area_utm_ha](../../images/ch01-03-areas-table.jpg)

La proporción es la superficie del trozo dividida entre la superficie de toda la zona quemada: `402.89 / 700.18 = 0.575`, es decir, el 57,5 %.

**Comprobación con la suma.** La suma de los trozos es 700,18 ha, exactamente lo mismo que la zona quemada entera en la lección 1.2. Es decir, al cortar no se ha perdido nada ni se ha contado nada dos veces. Esta comprobación es la más importante de la lección: si los límites de los concejos se solaparan en algún sitio, la suma saldría mayor que el total; si entre ellos hubiera un hueco, menor.

## Paso 6. Qué significa esto para la investigación

El registro de EFFIS atribuye todo el incendio a Allande. En realidad, 297 hectáreas, más de dos quintos de la zona quemada, están en Tineo. De aquí salen tres cosas para nosotros:

- todo lo que calculemos en la ladera «por municipios» lo calculamos por dos concejos, no por uno;
- el campo `COMMUNE` de EFFIS sirve como pista de dónde buscar, pero no como respuesta;
- la capa `concejos` es la primera capa de nuestra área de estudio: sobre ella irá la historia de incendios de la ladera (lección 1.5), y de cada parcela sabremos en qué concejo está.

## Paso 7. Lo anotamos

En `log.txt` añadimos:

```
## 1.3 Whose land — <today's date>
- IDEAS WFS UnidadesAdministrativas, layer Concejos: 78 features, EPSG:25830
- saved as data/ideas_<date>/ideas_concejos.gpkg (layer concejos)
- Intersection effis_294223 x concejos: work/effis_294223_by_concejo.gpkg, EPSG:32629, 2 features
- Allande (INE 33001): 402.89 ha (57.5 %) | Tineo (INE 33073): 297.29 ha (42.5 %)
- sum 700.18 ha = whole burn (lesson 1.2); EFFIS COMMUNE says Allande only
```

En lugar de `<date>` y `<today's date>` ponemos nuestras fechas.

**Guardamos el proyecto**: `Project` → `Save` (macOS `Cmd+S`, Windows y Linux `Ctrl+S`).

## Dato curioso

Los límites de los concejos de IDEAS no están dibujados de nuevo: siguen la Base de Datos de Líneas Límite Jurisdiccionales de España (BDLJE), que mantiene el Instituto Geográfico Nacional. Hay una sola excepción, la línea de costa: IDEAS la ha tomado de su propio mapa de Asturias a escala 1:5000, más detallado que el nacional [5]. Así que el límite entre Allande y Tineo que hoy hemos trazado a través de la zona quemada es el mismo que el del registro oficial del país, y la costa del mapa es la más detallada que tiene la región.

## Trucos de programador

- **El número de objetos es la primera comprobación de todo lo que llega de un servicio.** `Show Feature Count` tarda un segundo y dice enseguida si ha llegado todo.
- **Un servicio no es un archivo.** Todo lo que cogemos de un servicio y con lo que calculamos lo guardamos en `data/` con fecha. Dentro de un año podrás repetir el cálculo con los mismos datos.
- **Lleva a la intersección solo los campos que necesitas.** `Input fields to keep` y `Overlay fields to keep`: una tabla corta, sin valores viejos que después del corte dirían algo falso.
- **La suma de las partes es igual al todo.** Después de cualquier corte (`Intersection`, `Clip`, `Split`), suma las superficies de los trozos y compáralas con la superficie del total.
- **Código, no nombre.** Enlaza los datos por el código INE, no por el nombre: `TINEO`, `Tineo` y `Tinéu` son para el ordenador tres palabras distintas.

## Términos nuevos

| Término | Qué es |
|---|---|
| Concejo (*conceyu*) | municipio de Asturias; hay 78 en total |
| INE, código INE | Instituto Nacional de Estadística; código de cinco cifras del municipio: dos de la provincia y tres del municipio |
| IDEAS | Infraestructura de Datos Espaciales de Asturias: la infraestructura de datos espaciales del Gobierno de Asturias |
| WFS, Web Feature Service | servicio web que envía los propios objetos con sus atributos |
| XYZ Tiles, WMS | servicios web que envían una imagen del mapa ya hecha |
| Data Source Manager | ventana de QGIS con la que se conectan ficheros, bases de datos y servicios web |
| Processing Toolbox | panel de QGIS con todas las herramientas de procesamiento |
| Intersection | intersección: la parte común de los objetos de dos capas; cada trozo recibe los atributos de las dos |
| Input layer / Overlay layer | la capa que cortamos / la capa con la que cortamos |
| Multipart, partes | objeto formado por varios trozos separados; el número de partes es la línea `Parts` de `Identify Results` |

## Errores posibles

**En la ventana `Data Source Manager`, después de `Connect`, la lista sale vacía o da un error.** Revisa la dirección: tiene que estar pegada entera, sin espacio al final. Comprueba la conexión a internet. Si el servidor del Gobierno de Asturias no responde, espera y vuelve a probar más tarde: pasa con cualquier servicio.

**La capa tiene menos de 78 concejos.** El servicio no ha enviado todos los objetos: pasa si la conexión se cortó a medias. Quita la capa y añádela de nuevo.

**`Intersection` ha dado una capa vacía.** Comprueba que en `Input layer` está la zona quemada y en `Overlay layer`, los concejos, y que las dos capas se ven en el mismo sitio del mapa.

**En la tabla de los trozos, los dos tienen una superficie de 700,18.** Dejaste todos los campos en `Input fields to keep`, y la superficie vieja de la zona quemada se ha copiado en los dos trozos. No es un error de la herramienta: funciona así. Calcula las superficies de nuevo (paso 5) en campos nuevos o repite la intersección cogiendo de la zona quemada solo `id`.

**La superficie sale en metros cuadrados y no en hectáreas.** En los ajustes del proyecto no está elegido `Hectares` (paso 5), o en la expresión con `area($geometry)` falta dividir entre 10 000.

**La suma de los trozos no es igual a la superficie de la zona quemada.** Compara métodos iguales: elipsoide con elipsoide (700,18), plano con plano (700,23).

## Pruébalo con tus datos

Coge tu propio perímetro (una zona quemada, una parcela, un cuartel forestal) y los límites municipales de tu región. En España, cada comunidad autónoma tiene su infraestructura de datos con servicios WFS; los límites de todo el país los tiene el Instituto Geográfico Nacional. Interseca el perímetro con los límites, calcula las superficies de los trozos sobre el elipsoide y comprueba que su suma es igual a la superficie del total.

## Tres preguntas

1. ¿Por qué no nos fiamos del campo `COMMUNE` del registro de EFFIS?

   :::{dropdown} Respuesta
   En el campo solo cabe un nombre, y una zona quemada puede estar en varios municipios. Es una afirmación que hay que comprobar con una fuente oficial independiente. La comprobamos con los límites de IDEAS: los concejos son dos, Allande y Tineo, y en Tineo están más de dos quintos de la zona quemada.
   :::

2. El mapa base de OpenStreetMap y los límites de IDEAS llegan los dos de internet. ¿Por qué con el mapa base no se puede calcular la superficie de un concejo y con la capa de IDEAS sí?

   :::{dropdown} Respuesta
   El mapa base es un servicio de imágenes: el servidor envía una imagen ya hecha, sin objetos ni tabla. El servicio WFS envía los propios objetos, perímetros con atributos, y QGIS trabaja con ellos como con una capa vectorial normal: los mide, los selecciona, los interseca.
   :::

3. ¿Por qué después de la intersección hemos calculado otra vez las superficies en lugar de coger el campo `area_ell_ha` de la lección 1.2?

   :::{dropdown} Respuesta
   `Intersection` solo corta la geometría y copia tal cual los valores de los campos en cada trozo. En el campo `area_ell_ha` estaría la superficie de toda la zona quemada, 700,18 ha, en los dos trozos. Los campos que describen el tamaño de un objeto se vuelven a calcular después de cualquier corte.
   :::

## Tres ejercicios

1. ¿Qué proporción de su territorio ha perdido en el fuego cada concejo? Calcula la superficie de Allande y de Tineo sobre el elipsoide (en la capa `ideas_concejos — concejos`: `Identify Features` → `(Derived)` → `Area (Ellipsoidal)`, o `Field Calculator` con `$area` en modo de vista previa, sin guardar) y divide entre ella la superficie quemada en ese concejo.

   :::{dropdown} Respuesta
   A nosotros nos sale Allande, 33 937,1 ha, y Tineo, 54 085,1 ha. Proporciones: `402.89 / 33937.1 = 0.0119`, es decir, alrededor del 1,2 % del territorio de Allande; `297.29 / 54085.1 = 0.0055`, alrededor del 0,55 % del territorio de Tineo. En hectáreas, Allande ha perdido más, y la proporción de su territorio también es mayor: más del doble.
   :::

2. (Sobre la lección 1.2.) En la tabla de la capa `ideas_concejos — concejos`, el campo `st_area_shape_` de Allande pone 339859611.6: son metros cuadrados, es decir, 33 986,0 ha, y sobre el elipsoide nos han salido 33 937,1 ha. ¿De dónde sale una diferencia de casi 49 hectáreas?

   :::{dropdown} Respuesta
   `st_area_shape_` es la superficie en el plano calculada en el sistema de IDEAS, `EPSG:25830`, es decir, en el huso UTM 30. Allande está al oeste de 6° W, fuera del huso 30, donde la proyección deforma más las superficies. La superficie sobre el elipsoide no depende del huso; por eso es la que usamos, y la plana la guardamos solo como comprobación: es la regla de la lección 1.2. (Si se usa el plano del huso 29, salen 33 938,7 ha, casi lo mismo que sobre el elipsoide.)
   :::

3. (Sobre la lección 1.1.) ¿En qué concejo está el centro de la zona quemada, el punto `688473, 4801954` en EPSG:32629? Búscalo en el mapa igual que en la lección 1.1, con el campo `Coordinate` de la parte inferior de la ventana, y haz clic con `Identify Features` en la capa `effis_294223_by_concejo`.

   :::{dropdown} Respuesta
   En Allande, código INE 33001. El límite con Tineo pasa más al este.
   :::

## Lo que ya sabemos hacer

- Distinguir un servicio de imágenes de un servicio de objetos y conectar un servicio WFS.
- Guardar en nuestro proyecto los datos de un servicio, con fecha, y comprobar que ha llegado todo.
- Cortar una capa con los límites de otra mediante `Intersection` y llevar al resultado solo los campos necesarios.
- Calcular de nuevo las superficies de los trozos y comprobarlas con la suma.
- Comprobar la afirmación de una fuente con una fuente oficial independiente.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `ideas_concejos.gpkg`, capa `concejos`: los 78 concejos de Asturias, IDEAS, EPSG:25830 | `bustantigo/data/ideas_<date>/` |
| `effis_294223_by_concejo.gpkg`: la zona quemada por concejos, campos `id`, `CODIGO_INE`, `CONCEJO`, `area_ell_ha`, `area_utm_ha` | `bustantigo/work/` |
| el proyecto con las capas `ideas_concejos — concejos` y `effis_294223_by_concejo` | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo: QGIS Documentation. Training Manual, Lesson: Web Feature Services. <https://docs.qgis.org/latest/en/docs/training_manual/online_resources/wfs.html> — consultado el 4 de diciembre de 2026.

1. Ibídem: WFS envía los propios objetos; WMS, una imagen ya hecha.
2. Principado de Asturias, IDEAS. Servicio WFS `UnidadesAdministrativas`, capa `Concejos`. <https://sig.asturias.es/servicios/services/UnidadesAdministrativas/MapServer/WFSServer> — obtenido el 4 de diciembre de 2026.
3. SITPA-IDEAS. Licencias y términos de uso. <https://ideas.asturias.es/licencias-terminos-uso> — consultado el 4 de diciembre de 2026.
4. QGIS Documentation. User Manual, Processing algorithms: Vector overlay → Intersection (aviso «Geometry modification only»). <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectoroverlay.html> — consultado el 4 de diciembre de 2026.
5. Principado de Asturias. Descripción de las capas del servicio `UnidadesAdministrativas`. <https://sig.asturias.es/servicios/rest/services/UnidadesAdministrativas/MapServer/layers> — consultado el 4 de diciembre de 2026.
