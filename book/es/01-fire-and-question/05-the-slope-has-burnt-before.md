---
title: "1.5 Esta ladera ya había ardido"
---

> **Ruta de la investigación.** Etapa 1 de 8: el lugar y la pregunta. Sabemos dónde está la zona quemada, de quién es la tierra y qué crecía en ella. Hoy reunimos, a partir de una base ya hecha, los incendios anteriores de la ladera. Es una historia provisional, solo desde 2016: la historia completa, desde 1985, la tomaremos más adelante de un conjunto ya hecho, ESFire30, y la comprobaremos en esta tierra.

## Dónde estamos

Tenemos la zona quemada del 6 de abril de 2026, `work/effis_294223.gpkg`, 700,18 ha. Sabemos en qué concejos está y qué crecía en la ladera, según el mapa forestal oficial, antes de la serie de incendios. Cuando elegimos nuestra zona quemada en la base de EFFIS, vimos que encima había perímetros de incendios anteriores: el de 2017 tapaba casi la mitad. Hoy nos ocupamos de ellos. La pregunta de la lección: ¿qué incendios han pasado ya por la ladera y cuándo ardió por última vez cada sitio de la zona quemada de 2026, y cuánto se puede saber de esto con los datos que ya tenemos?

## Qué tendremos al final

- La lista de incendios de EFFIS que, antes de 2026, entraron en nuestra ladera, con sus fechas.
- La zona quemada de 2026 dividida en clases «último incendio», `work/effis_294223_last_fire.gpkg`, y el mapa de esas clases.
- Entender por qué estas clases son un primer vistazo a la historia de la ladera, y no los grupos que vamos a comparar en la investigación.
- Saber seleccionar objetos por su posición y dividir una zona en partes con la cadena intersección – diferencia.

## Investigación

**Para qué lo necesita el proyecto.** Nuestras preguntas se apoyan en dos números para cada sitio de la ladera: **cuántos años han pasado desde el último incendio** (sin eso no se puede decir en cuántos años vuelve el matorral) y **cuántas veces ha ardido** (sin eso no se puede decir si se abre el suelo desnudo con cada nuevo incendio). La historia completa de incendios desde 1985 la tomaremos de un mapa de zonas quemadas ya hecho con imágenes Landsat, y la comprobaremos nosotros. Y para poder comprobar un mapa así, primero aprenderemos a encontrar lo quemado nosotros mismos. Lo que sí podemos mirar ya es con qué frecuencia arde la ladera, con los datos que tenemos en la mano. Es un primer vistazo: nos dirá si en la ladera hay siquiera sitios con historias distintas, y nos enseñará la lógica que necesitaremos para la historia de incendios de verdad.

**Qué se sabe.** La base de EFFIS que hemos descargado contiene las zonas quemadas que el sistema cartografió con imágenes MODIS de píxel de 250 m, a partir de unas 30 hectáreas; desde 2018, EFFIS busca incendios también con imágenes Sentinel-2 y ha empezado a encontrar los pequeños [1]. La zona quemada más antigua de nuestra copia del fichero es del 7 de febrero de 2016.

**Qué opciones hay: de dónde sacar los incendios anteriores.**

1. **El fichero de EFFIS descargado.** Ya lo tenemos, y los perímetros están hechos. Pero empieza en 2016.
2. **El archivo de EFFIS de años anteriores.** El sistema lo tiene, pero sus registros se hicieron en años distintos con «ojos» distintos: hasta 2018, solo con MODIS. Pegar una serie así es no poder distinguir dónde ardió más a menudo y dónde el sistema empezó a ver mejor.
3. **La estadística nacional de incendios, EGIF.** De cada incendio hay un parte con la fecha y la causa, pero no tiene perímetros [2].
4. **Un mapa de zonas quemadas ya hecho con imágenes Landsat** desde 1985, uno solo para toda España. Es el camino principal de la investigación, pero para fiarnos de él primero tenemos que aprender a comprobar mapas así.

**Nuestra elección y por qué.** Hoy cogemos el fichero de EFFIS descargado: ya lo tenemos y tiene perímetros. Lo cogemos como primer vistazo, diciendo con honestidad cuál es su límite: todo lo que averigüemos vale solo desde 2016. Los grupos de comparación de la investigación los construiremos con la historia de incendios comprobada, no con estas clases.

**Cómo encontrar el «último» incendio.** Se pueden superponer a la zona quemada todos los incendios anteriores a la vez con la herramienta `Union`, obtener trozos pequeños con todas las intersecciones y, para cada trozo, elegir la fecha más reciente. O se puede ir en cadena: de los incendios nuevos a los viejos, recortando en cada vuelta lo que ardió en ese periodo. Elegimos la cadena: en ella cada paso se ve y se comprueba, y solo tenemos dos periodos. Y en ella funcionan las herramientas que ya conocemos, más una nueva.

**Qué nos puede engañar y cómo nos daremos cuenta.**

- **El comienzo de los datos.** Un sitio que, según el fichero, «no ha ardido» pudo arder antes de 2016. Comprobación: ordenamos la tabla por fecha y llamamos a la clase por su nombre honesto: «sin incendios de EFFIS desde 2016».
- **Nuestro incendio entre los anteriores.** La zona quemada de 2026 está en la misma capa y se interseca consigo misma. Si entra en la herramienta, la intersección devolverá toda la zona quemada, y la diferencia, nada. Comprobación: antes de cada herramienta seleccionamos solo las zonas quemadas del periodo que toca y marcamos `Selected features only`.
- **El orden de la cadena.** Si empezamos por los incendios viejos, un sitio que ardió en 2017 y otra vez en 2022 caerá en la clase 2017. Comprobación: la suma de las clases es igual a la zona quemada entera; cada sitio ha caído exactamente en una clase.
- **Superficies ajenas.** La diferencia conserva todos los campos de la zona quemada de 2026, también sus superficies viejas. Comprobación: volvemos a calcular las superficies de todos los trozos.
- **Perímetros groseros e incendios que faltan.** Los perímetros de MODIS tienen errores de cientos de metros, y una quema pequeña puede que EFFIS no la cartografiara. Es un límite de los datos, y lo diremos en las conclusiones.

## Cómo se hace

### Paso 1. Volvemos a traer al proyecto la base de EFFIS

**Para qué.** Todas las zonas quemadas de EFFIS están en la capa `modis.ba.poly`, que descargamos junto con el perímetro de nuestro incendio. Entonces quitamos esa capa grande del proyecto, pero el fichero se quedó intacto en `data/`. La volvemos a coger de ahí.

**Data**

- Fichero: `data/effis_<date>/effis_layer/modis.ba.poly.shp`: la base de zonas quemadas de EFFIS [3].
- En nuestra copia del 2 de diciembre de 2026 hay 109 555 zonas quemadas. Sistema: WGS 84, EPSG:4326.
- Licencia: CC BY 4.0, © European Union, EFFIS [4].

1. Menú `Layer` → `Add Layer` → `Add Vector Layer…`
2. En el campo `Source` pulsamos `…` y elegimos `data/effis_<date>/effis_layer/modis.ba.poly.shp`. Pulsamos `Add` y después `Close`.

**Comprobación.** En el panel `Layers` ha aparecido la capa `modis.ba.poly`. Botón derecho → `Show Feature Count`: `[109555]`. El mapa puede tardar unos segundos en dibujarse: en la capa está toda Europa.

Ahora averiguamos en qué año empiezan los datos. Botón derecho en `modis.ba.poly` → `Open Attribute Table`. Hacemos clic en el encabezado de la columna `FIREDATE`: la tabla se ordena por fecha, con la más antigua arriba. A nosotros nos sale `2016-02-07`. **La base de EFFIS que se descarga empieza en 2016.** No tiene incendios anteriores a 2016, aunque los hubiera. Es el límite de nuestros datos, y nos acompañará durante toda la lección. Cerramos la tabla.

### Paso 2. Qué incendios tocaron la ladera

**Para qué.** Encontrar todas las zonas quemadas que entran, aunque sea un poco, en la zona quemada de 2026.

Para eso está la **selección por posición**: QGIS selecciona objetos de una capa según cómo están situados respecto a los objetos de otra.

1. Menú `Processing` → `Toolbox`. Con teclas: macOS, `Cmd+Alt+T`; Windows y Linux, `Ctrl+Alt+T`.
2. En el campo de búsqueda de la parte superior del panel `Processing Toolbox` escribimos `location`. En el grupo `Vector selection` abrimos con doble clic `Select by location`.
3. `Select features from`: `modis.ba.poly`.
4. `Where the features (geometric predicate)`: está marcado `intersect`. Lo dejamos.
5. `By comparing to the features from`: `effis_294223`.
6. `Modify current selection by`: `creating new selection`.
7. `Run` y después `Close`.

![Ventana Select by location: seleccionar de modis.ba.poly los objetos que intersecan effis_294223](../../images/ch01-05-select-by-location.jpg)

`intersect`, «interseca», significa que dos objetos tienen al menos un punto en común. Una zona quemada que entra en nuestra ladera aunque sea por el borde quedará seleccionada.

Miramos qué se ha seleccionado. Botón derecho en `modis.ba.poly` → `Open Attribute Table`. Abajo a la izquierda de la tabla está la lista `Show All Features`; elegimos en ella `Show Selected Features`. En la tabla quedan solo las zonas quemadas seleccionadas.

![Tabla de atributos de modis.ba.poly, con solo las zonas quemadas seleccionadas](../../images/ch01-05-selected-fires.jpg)

**Comprobación.** Hay 5 zonas quemadas seleccionadas. A nosotros nos ha salido así:

| `id` | `FIREDATE` | `AREA_HA` | `COMMUNE` |
|---|---|---|---|
| 10242 | 2017-04-20 | 758 | Allande |
| 11461 | 2017-10-15 | 46 | Tineo |
| 201504 | 2022-01-02 | 29 | Allande |
| 214237 | 2023-03-29 | 1178 | Allande |
| 294223 | 2026-04-06 | 700 | Allande |

La última fila es nuestro incendio de 2026: se interseca consigo mismo, claro. Es decir, desde 2016 han pasado por la ladera otros **cuatro** incendios de EFFIS: dos en 2017 y uno en 2022 y otro en 2023. En `FIREDATE`, EFFIS guarda también la hora, por ejemplo `2017-04-20 00:00:00`; a nosotros nos importa la fecha.

La superficie de `AREA_HA` es la de toda la zona quemada, no la de su parte en nuestra ladera. El incendio de 2023, de 1178 ha, tocó nuestra ladera solo por el borde. Cuánto de cada incendio ha caído en nuestra ladera lo calcularemos nosotros.

### Paso 3. Primera vuelta de la cadena: 2022–2023

**Para qué.** Separar los sitios cuyo último incendio antes de 2026 fue en 2022–2023 y obtener el resto para la siguiente vuelta.

Imaginemos que las zonas quemadas son capas de pintura y que cada incendio nuevo se pone encima de los viejos. Lo que se ve desde arriba en cada sitio es el último incendio. Por eso vamos de los incendios nuevos a los viejos. Cada vuelta son dos operaciones sobre el mismo «resto»:

- la **intersección** (`Intersection`): la parte del resto que ardió en ese periodo; es la clase;
- la **diferencia** (`Difference`, herramienta nueva): el resto menos lo que ardió en ese periodo; es el nuevo resto.

**Seleccionamos las zonas quemadas del periodo.**

1. En el panel `Layers` seleccionamos `modis.ba.poly`.
2. Menú `Edit` → `Select` → `Select Features by Expression…` En el cuadro de la izquierda escribimos:

```
"id" IN ('201504', '214237')
```

3. Pulsamos `Select Features` y después `Close`.

`IN` significa «uno de la lista»: la expresión selecciona las zonas quemadas con el número 201504 o 214237. Los números van entre comillas simples porque el campo `id` de EFFIS es de texto.

**La intersección: la clase.**

1. En el campo de búsqueda de `Processing Toolbox` escribimos `intersection`. En el grupo `Vector overlay` abrimos con doble clic `Intersection`.
2. `Input layer`: `effis_294223`.
3. `Input fields to keep`: pulsamos `…`, marcamos solo `id`, `OK`.
4. `Overlay layer`: `modis.ba.poly`, y debajo marcamos **`Selected features only`**.
5. `Overlay fields to keep`: pulsamos `…`, marcamos `id` y `FIREDATE`, `OK`.
6. `Intersection`: dejamos `[Create temporary layer]`.
7. `Run` y después `Close`.
8. En el panel `Layers` ha aparecido la capa `Intersection`. Botón derecho → `Rename Layer`, escribimos `last_2022_2023` y pulsamos `Enter`. Esto solo cambia el nombre de la capa en el proyecto.

En la tabla de la nueva capa hay dos campos con número: `id` es 294223, el número de la zona quemada de 2026, e `id_2`, el número del incendio anterior. El segundo `id` lo ha renombrado QGIS solo, porque en las dos capas los campos se llaman igual.

**La diferencia: el nuevo resto.**

1. En el campo de búsqueda de `Processing Toolbox` escribimos `difference`. En el grupo `Vector overlay` abrimos con doble clic `Difference`.
2. `Input layer`: `effis_294223`.
3. `Overlay layer`: `modis.ba.poly`, con **`Selected features only`** marcado.
4. `Difference`: dejamos `[Create temporary layer]`.
5. `Run` y después `Close`.
6. Renombramos la capa `Difference`: botón derecho → `Rename Layer`, escribimos `rest_1` y pulsamos `Enter`.

Aquí la casilla `Selected features only` es lo más importante. Sin ella, QGIS cogerá todas las zonas quemadas de `modis.ba.poly`, y entre ellas la propia zona quemada 294223. Entonces la intersección devolverá la zona quemada entera, y la diferencia, una capa vacía.

**Comprobación.** Botón derecho → `Show Feature Count`: `last_2022_2023` tiene 2 objetos (uno por cada zona quemada), y `rest_1`, 1 objeto.

### Paso 4. Segunda vuelta de la cadena: 2017

**Para qué.** De lo que no ardió en 2022–2023, separar los sitios cuyo último incendio fue en 2017. Ahora la entrada es el resto de la primera vuelta, `rest_1`, no toda la zona quemada.

**Seleccionamos las zonas quemadas del periodo.**

1. En el panel `Layers` seleccionamos `modis.ba.poly`.
2. Menú `Edit` → `Select` → `Select Features by Expression…` En el cuadro de la izquierda escribimos:

```
"id" IN ('10242', '11461')
```

3. Pulsamos `Select Features` y después `Close`.

**La intersección: la clase.**

1. En `Processing Toolbox` abrimos `Intersection`.
2. `Input layer`: `rest_1`.
3. `Input fields to keep`: pulsamos `…`, marcamos solo `id`, `OK`.
4. `Overlay layer`: `modis.ba.poly`, marcamos **`Selected features only`**.
5. `Overlay fields to keep`: pulsamos `…`, marcamos `id` y `FIREDATE`, `OK`.
6. `Intersection`: `[Create temporary layer]`.
7. `Run` y después `Close`.
8. Renombramos la capa `Intersection` como `last_2017`.

**La diferencia: lo que queda.**

1. En `Processing Toolbox` abrimos `Difference`.
2. `Input layer`: `rest_1`.
3. `Overlay layer`: `modis.ba.poly`, con **`Selected features only`** marcado.
4. `Difference`: `[Create temporary layer]`.
5. `Run` y después `Close`.
6. Renombramos la capa `Difference` como `no_fire_since_2016`.

![Ventana Difference en la segunda vuelta: Input layer, rest_1; Overlay layer, modis.ba.poly, solo los objetos seleccionados; salida, capa temporal](../../images/ch01-05-difference.jpg)

Las capas las renombramos enseguida: si no, en cinco minutos no sabremos cuál es cuál.

**Comprobación.** `Show Feature Count`: `last_2017` tiene 2 objetos, y `no_fire_since_2016`, 1.

### Paso 5. Juntamos las clases en una capa y volvemos a calcular las superficies

**Para qué.** Tener un solo fichero con las clases y la superficie real de cada trozo.

1. En el campo de búsqueda de `Processing Toolbox` escribimos `merge`. En el grupo `Vector general` abrimos con doble clic `Merge vector layers`.
2. `Input layers`: pulsamos `…`, marcamos `last_2022_2023`, `last_2017`, `no_fire_since_2016`, `OK`.
3. `Destination CRS` no lo tocamos.
4. `Merged`: pulsamos `…` → `Save to File…`, carpeta `work/`, nombre `effis_294223_last_fire.gpkg`.
5. `Run` y después `Close`.

![Ventana Merge vector layers: las tres capas de clases; salida, work/effis_294223_last_fire.gpkg](../../images/ch01-05-merge.jpg)

`Merge vector layers` junta los objetos de todas las capas en una y añade él solo el campo `layer`: el nombre de la capa de la que viene cada objeto. Por eso renombramos las capas: ahora el campo `layer` es la clase de último incendio.

Abrimos la tabla de `effis_294223_last_fire`. Hay muchas columnas: cada capa ha traído sus campos. La capa `no_fire_since_2016` ha salido de una diferencia, y la diferencia conserva todos los campos de la zona quemada de 2026. Por eso en su fila están `area_ell_ha` 700,18 y `area_utm_ha`: las superficies de la zona quemada **entera**. En las demás filas, esos campos están vacíos. Esos números no tienen nada que ver con los trozos. Volvemos a calcular los dos campos para todos los trozos.

Primero revisamos los ajustes del proyecto: menú `Project` → `Properties…` → pestaña `General` → apartado `Measurements`. Tiene que poner `Ellipsoid`: `WGS 84`; `Units for area measurement`: `Hectares`. `OK`.

1. Botón derecho en la capa `effis_294223_last_fire` → `Open Attribute Table`.
2. Activamos la edición: menú `Layer` → `Toggle Editing`.
3. En la barra de la tabla pulsamos `Open Field Calculator`. Arriba a la derecha marcamos **`Update existing field`**. Debajo hay una lista desplegable de campos: elegimos en ella `area_ell_ha`. En el cuadro de la expresión, a la izquierda, escribimos solo `$area` y nada más. Pulsamos `OK`.
4. Otra vez `Open Field Calculator`. Marcamos `Update existing field` y en la lista desplegable elegimos `area_utm_ha`. En el cuadro de la expresión escribimos `area($geometry) / 10000`. Pulsamos `OK`.
5. Guardamos: menú `Layer` → `Toggle Editing` → `Save`.

Qué campo se actualiza lo dice la lista desplegable, y con qué se rellena, el cuadro de la expresión. El campo no se escribe en el cuadro de la expresión: hacer doble clic en un campo de la lista central inserta su nombre en la expresión, no lo elige como campo donde escribir. `Update existing field` escribe el nuevo valor en un campo que ya existe. `$area` es la superficie sobre el elipsoide, la principal; `area($geometry) / 10000`, en el plano UTM 29N, la comprobación.

**Data**

- clases: `work/effis_294223_last_fire.gpkg`, 5 objetos, EPSG:32629;
- elipsoide: WGS 84; plano: UTM 29N;
- zona quemada entera: 700,18 ha sobre el elipsoide, 700,23 ha en el plano.

**Comprobación.** A nosotros nos ha salido:

| `layer` | Trozos (`id_2`), ha | Clase sobre el elipsoide, ha | En el plano UTM 29N, ha | Proporción de la zona quemada |
|---|---|---|---|---|
| `last_2022_2023` | 27,90 (201504) + 3,95 (214237) | 31,85 | 31,85 | 4,5 % |
| `last_2017` | 283,05 (10242) + 37,07 (11461) | 320,12 | 320,14 | 45,7 % |
| `no_fire_since_2016` | 348,21 | 348,21 | 348,23 | 49,7 % |
| suma | | 700,18 | 700,23 | 100 % |

`31.85 + 320.12 + 348.21 = 700.18`: toda la zona quemada; no se ha perdido nada ni se ha contado nada dos veces. Esta es la comprobación de que las vueltas fueron en el orden correcto: cada sitio ha caído exactamente en una clase.

Las capas temporales `last_2022_2023`, `rest_1`, `last_2017` y `no_fire_since_2016` ya no hacen falta: botón derecho en cada una → `Remove Layer…`. `modis.ba.poly` también la quitamos del proyecto; el fichero se queda en `data/`.

### Paso 6. Coloreamos las clases

**Para qué.** Ver cómo se reparten las clases por la ladera.

1. Botón derecho en `effis_294223_last_fire` → `Properties…` → pestaña `Symbology`.
2. En la lista de la parte superior de la ventana, en lugar de `Single Symbol`, elegimos `Categorized`.
3. `Value`: `layer`.
4. Pulsamos `Classify` y después `OK`.

![La zona quemada de 2026 coloreada según el último incendio: morado, 2017; azul, 2022–2023; verde, sin incendios de EFFIS desde 2016. Perímetros © European Union, EFFIS.](../../images/ch01-05-last-fire-map.jpg)

**Comprobación.** En el mapa hay tres colores, y en el panel `Layers`, debajo de la capa, una leyenda con tres clases.

### Paso 7. Lo anotamos

**Para qué.** Para saber dentro de un mes de dónde salen los números y desde qué año son válidos.

En `log.txt` añadimos:

```
## The slope has burnt before — <today's date>
- EFFIS burnt areas, data/effis_<date>/effis_layer/modis.ba.poly.shp: 109555 features, first FIREDATE 2016-02-07
- fires touching the 2026 burn: 10242 (2017-04-20), 11461 (2017-10-15), 201504 (2022-01-02), 214237 (2023-03-29)
- last fire classes (Intersection / Difference, newest first): work/effis_294223_last_fire.gpkg, 5 pieces
- 2022-2023: 31.85 ha (4.5 %) | 2017: 320.12 ha (45.7 %) | no EFFIS fire since 2016: 348.21 ha (49.7 %) | sum 700.18 ha
- screening only: valid from 2016; the study groups come from the ESFire30 fire history (1985-2025) and our 2026 burn map
```

En lugar de `<date>` y `<today's date>` ponemos nuestras fechas. Guardamos el proyecto: menú `Project` → `Save` (macOS, `Cmd+S`; Windows y Linux, `Ctrl+S`).

## Qué ha salido y qué significa

**La ladera arde a menudo.** La mitad de la zona quemada de 2026, el 50,3 %, ya había ardido antes, y eso solo en los últimos diez años. El 45,7 % ardió por última vez en 2017, ocho o nueve años antes del nuevo incendio; el 4,5 %, apenas tres o cuatro años antes. Y una parte de la ladera ardió en 2017 y otra vez en 2022–2023: en el mapa se ve que el trozo `last_2022_2023` está dentro de la zona quemada de 2017.

**Es una buena noticia para la investigación.** Una misma ladera, un mismo matorral en el mapa forestal, y sitios con distinto tiempo desde el último incendio y distinto número de incendios. Es decir, en la ladera hay qué comparar: cómo vuelve el matorral año a año y qué cambia con cada nuevo incendio. A una comparación así se le llama **experimento natural**: el experimento no lo ha montado el investigador, sino la propia vida de la ladera.

**Por qué estas clases no son los grupos de comparación.**

- **Solo desde 2016.** La clase `no_fire_since_2016` no significa «no ha ardido». Significa que en la base de EFFIS descargada no hay incendios aquí, y la base empieza en 2016.
- **Los ojos de EFFIS han cambiado.** Desde 2018 el sistema busca incendios también con Sentinel-2 y encuentra los pequeños, que antes no cartografiaba. El incendio de 2017 está dibujado con unas imágenes, y el de 2022, con otras.
- **Los perímetros son groseros.** Las zonas quemadas están cartografiadas con imágenes MODIS de píxel de 250 m; el límite de una clase puede equivocarse en cientos de metros.
- **Incendios que faltan.** EFFIS cartografía incendios a partir de unas 30 hectáreas; una quema pequeña dentro de la ladera puede no haber entrado en la base.

Por eso los grupos de comparación los construiremos con la historia de incendios comprobada desde 1985, y EFFIS será una de las comprobaciones. Las reglas con las que responderemos a las preguntas de la investigación están escritas antes de todos los cálculos; el mapa de hoy no las cambia. Lo que nos da es otra cosa: la seguridad de que en la ladera hay sitios con historias distintas, y la lógica de la cadena, que necesitaremos para la historia de incendios de verdad.

## Tres preguntas

1. ¿Por qué las vueltas de la cadena van de los incendios nuevos a los viejos?

   :::{dropdown} Respuesta
   Buscamos el último incendio. Si recortamos primero los incendios nuevos, cada sitio cae en la clase del incendio más reciente que hubo allí, y al resto solo pasa lo que no tuvo incendios nuevos. Si empezamos por los viejos, un sitio que ardió en 2017 y otra vez en 2022 caerá por error en la clase 2017.
   :::

2. ¿Qué significa la clase `no_fire_since_2016` y qué no significa?

   :::{dropdown} Respuesta
   Significa que en la base de EFFIS descargada no hay incendios que entren en ese sitio. No significa que no haya ardido: la base empieza en 2016, y los incendios pequeños, de menos de unas 30 ha, EFFIS puede no detectarlos.
   :::

3. ¿Por qué no se pueden usar las clases de último incendio de EFFIS como grupos de comparación en la investigación?

   :::{dropdown} Respuesta
   Solo valen desde 2016, los perímetros están dibujados con un píxel de 250 m, pueden faltar incendios pequeños, y el propio sistema ve mejor desde 2018: los incendios de años distintos están dibujados con «ojos» distintos. Los grupos de comparación hay que construirlos con una historia hecha con un solo método para todos los años. Esa historia existe: un mapa de zonas quemadas ya hecho con imágenes Landsat desde 1985, que comprobaremos nosotros.
   :::

## Por qué podemos fiarnos

- **Los datos.** Los perímetros vienen de la base oficial de EFFIS; la copia con fecha está en nuestra carpeta `data/` sin cambios. En qué año empieza lo hemos comprobado nosotros, en la tabla.
- **La suma.** Las clases suman exactamente la superficie de la zona quemada entera: cada sitio ha caído exactamente en una clase, y por tanto la cadena ha ido en el orden correcto.
- **Qué no está comprobado.** Por dónde pasaban de verdad los límites de los incendios anteriores, y si hubo incendios antes de 2016 o incendios pequeños después, no se puede saber con estos datos. Precisamente por eso este mapa es un primer vistazo, y no la base de las conclusiones.

## Dato curioso

Miramos los meses de la tabla de incendios: abril, octubre, enero, marzo, y abril de 2026. Cuatro de los cinco incendios cayeron entre enero y abril, cuando la hierba nueva todavía no ha salido y la del año anterior está seca. Nuestra ladera vive con el mismo calendario que toda Asturias: aquí la época principal de incendios va de enero a mediados de abril, cuando llueve poco y el viento es seco; un segundo pico, menor, va de julio a octubre [5].

## Trucos de programador

- **Averigua desde qué año son los datos.** Ordena la tabla por fecha: la primera fila te dirá dónde empieza la base. Sin comprobarlo, es fácil creer que antes no hubo incendios.
- **El orden de la cadena es lógica.** El «último» incendio se busca de los nuevos a los viejos; el «primero», al revés. Una suma de clases igual al total es la comprobación de que cada sitio ha caído exactamente en una clase.
- **`Selected features only`, el primer sospechoso.** Si una intersección o una diferencia dan un resultado raro, comprueba primero esta casilla y qué hay seleccionado en la capa.
- **Pon nombre a las capas temporales enseguida.** `Intersection`, `Difference`, `Difference (2)`: en cinco minutos no se distinguen. Y `Merge vector layers` escribirá los nombres de las capas en el campo `layer`, así que el nombre de la capa se convierte en un dato.
- **Las superficies ajenas, vuelve a calcularlas.** Cualquier campo de superficie que venga de otra capa se refiere a aquel objeto, no a tu trozo.

## Términos nuevos

| Término | Qué es |
|---|---|
| Select by location, selección por posición | selección de objetos de una capa según cómo están situados respecto a los objetos de otra |
| Predicado geométrico | regla de posición: interseca, contiene, está dentro de, etc. |
| Intersect, interseca | dos objetos tienen al menos un punto en común |
| Difference, diferencia | a los objetos de la capa de entrada se les recorta todo lo que cubren los objetos de otra capa |
| Union, unión | superposición de capas en la que quedan todos los trozos con todas las intersecciones |
| Selected features only | casilla de una herramienta: coger de la capa solo los objetos seleccionados |
| Rename Layer | renombrar una capa en el proyecto; el fichero no cambia |
| Merge vector layers | herramienta que junta los objetos de varias capas en una |
| Update existing field | en la calculadora de campos: escribir valores nuevos en un campo que ya existe |
| Categorized | coloreado de una capa según los valores de un campo, cada valor con su color |
| Clase «último incendio» | parte de la ladera cuyo último incendio antes de 2026 fue en un periodo dado |
| Experimento natural | comparación montada por la propia vida: sitios iguales con historias distintas |
| Primer vistazo (cribado) | estimación rápida con datos ya hechos para ver si merece la pena seguir buscando; no se sacan conclusiones de ella |

## Errores posibles

**En las listas de capas no está `modis.ba.poly`.** La capa no se ha vuelto a traer al proyecto. Haz el paso 1.

**La intersección ha devuelto toda la zona quemada, y la diferencia, una capa vacía.** No está marcada la casilla `Selected features only` de la `Overlay layer`, y QGIS ha cogido todas las zonas quemadas de `modis.ba.poly`, incluida la propia zona quemada 294223. Marca la casilla y repite la vuelta.

**`Select Features by Expression…` ha seleccionado 0 objetos.** En el panel `Layers` no está seleccionada `modis.ba.poly`, o los números están escritos sin comillas simples.

**En el campo `layer` pone `Intersection` y `Difference`.** No se renombraron las capas antes de `Merge vector layers`. Renómbralas y vuelve a juntarlas.

**La clase `no_fire_since_2016` tiene una superficie de 700,18 ha.** Es la superficie vieja de la zona quemada entera, que ha llegado con la diferencia. Vuelve a calcular los campos como en el paso 5.

**La suma de las clases es mayor que 700,18 ha.** La segunda vuelta no ha cogido como entrada `rest_1`, sino toda la zona quemada `effis_294223`. Entonces los sitios que ardieron dos veces caen en dos clases. Revisa la `Input layer` de la segunda vuelta.

**En la calculadora de campos aparece «Expression is invalid», con la expresión `"area_ell_ha" $area`.** El nombre del campo ha entrado en la expresión al hacer doble clic en la lista central. Borra la expresión, deja `$area` y elige el campo en la lista desplegable de debajo de `Update existing field`.

**Después de reiniciar QGIS no están las capas `rest_1` y `last_2017`.** Son capas temporales: viven hasta que se cierra el programa. El resultado está en `work/effis_294223_last_fire.gpkg`.

## Pruébalo con tus datos

Coge tu propia zona quemada de EFFIS y busca con la selección por posición todos los incendios que la tocaron. Ordénalos por `FIREDATE` de los nuevos a los viejos y divide tu zona quemada en clases de último incendio con la misma cadena: tantas vueltas como periodos. Compruébalo con la suma y no te olvides de decir cuál es el límite: la base que se descarga empieza en 2016.

## Tres ejercicios

1. Selecciona en `modis.ba.poly` la zona quemada `"id" = '10242'` (20 de abril de 2017) y ejecuta `Select by location`: `Select features from`, `effis_294223_last_fire`; `By comparing to the features from`, `modis.ba.poly` con la casilla `Selected features only`. ¿Qué trozos se seleccionan y por qué hay entre ellos un trozo `no_fire_since_2016`?

   :::{dropdown} Respuesta
   A nosotros se nos seleccionan tres trozos, uno de cada clase. El trozo `last_2017` con `id_2` 10242 es la propia parte de la zona quemada del 20 de abril de 2017 en nuestra ladera. Uno de los trozos `last_2022_2023` está dentro de la zona quemada de 2017: ese sitio ardió en 2017 y otra vez en 2022–2023. Y el trozo `no_fire_since_2016` solo linda con la zona quemada 10242. Un límite común son puntos en común, e `intersect` selecciona todo lo que tiene al menos un punto en común.
   :::

2. (Sobre la superficie de un trozo y la superficie de un campo ajeno.) En la tabla de incendios, el incendio de 2023 tiene un `AREA_HA` de 1178, y en nuestra clase `last_2022_2023` el trozo que le corresponde tiene menos de 4 ha. ¿Por qué?

   :::{dropdown} Respuesta
   `AREA_HA` es la superficie de toda la zona quemada de 2023 según EFFIS, y la intersección solo ha dejado la parte que está sobre la zona quemada de 2026. El incendio de 2023 tocó nuestra ladera por el borde. La superficie de cualquier trozo la calculamos siempre nosotros (`$area`), no la cogemos de los campos.
   :::

3. (Sobre los sistemas de coordenadas al superponer capas.) `modis.ba.poly` está en EPSG:4326, y la zona quemada de 2026, en EPSG:32629. ¿En qué sistema han salido las clases y por qué?

   :::{dropdown} Respuesta
   En EPSG:32629. El resultado de `Intersection` y de `Difference` sale en el sistema de la `Input layer`, y la entrada de cada vuelta era la zona quemada de 2026 o su resto, es decir, EPSG:32629. `Merge vector layers` ha juntado las capas en ese mismo sistema.
   :::

## Lo que ya sabemos hacer

- Volver a traer al proyecto datos descargados antes y comprobar en qué año empiezan.
- Seleccionar objetos por su posición: qué zonas quemadas tocan nuestra zona.
- Dividir una zona en clases con la cadena intersección – diferencia y comprobar las clases con la suma.
- Renombrar capas, juntar varias capas en una, volver a calcular campos ajenos y colorear una capa por categorías.
- Distinguir un primer vistazo con datos ya hechos de la base para sacar conclusiones.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `effis_294223_last_fire.gpkg`: las clases de último incendio, campos `layer`, `id_2`, `FIREDATE`, `area_ell_ha`, `area_utm_ha` | `bustantigo/work/` |
| el proyecto con las clases coloreadas | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo: QGIS Documentation. User Manual, Processing algorithms: Vector selection → Select by location; Vector overlay → Difference, Intersection, Union; Vector general → Merge vector layers. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/index.html> — consultado el 6 de diciembre de 2026.

1. EFFIS. Data and services: cómo se elabora la base de zonas quemadas (MODIS, Sentinel-2 desde 2018); `readme.txt` del archivo `effis_layer.zip`. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> — consultado el 2 de diciembre de 2026.
2. MITECO. Estadística General de Incendios Forestales (EGIF): estadísticas y datos. <https://www.miteco.gob.es/es/biodiversidad/temas/incendios-forestales/estadisticas-datos.html> — consultado el 6 de diciembre de 2026.
3. EFFIS. Burnt areas, `effis_layer.zip`. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> — descargado el 2 de diciembre de 2026.
4. EFFIS. Data license. <https://forest-fire.emergency.copernicus.eu/about-effis/data-license> — consultado el 6 de diciembre de 2026.
5. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (datos de 2024). <https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519> — consultado el 6 de diciembre de 2026.
