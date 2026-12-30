---
title: "1.2 Un incendio en las fuentes abiertas"
---

> **Ruta de la investigación.** Etapa 1 de 8: el lugar y la pregunta. El proyecto de trabajo está listo. Hoy tomamos el contorno oficial del incendio de 2026 y lo medimos. Con ese contorno compararemos nuestro mapa de la zona quemada cuando comprobemos el método.

## Dónde estamos

Tenemos la carpeta del proyecto `bustantigo`, un proyecto de QGIS en el sistema de coordenadas EPSG:32629 y un mapa base en el que se ve nuestra ladera. Datos del incendio en el proyecto todavía no hay ni uno. Hoy llegan los primeros: el perímetro de la zona quemada del sistema europeo EFFIS y su ficha. Y con ellos, la pregunta de la lección: ¿qué significa de verdad el «700 hectáreas» oficial?

## Qué tendremos al final

- El fichero `work/effis_294223.gpkg`: el perímetro del incendio del 6 de abril de 2026 en nuestro sistema de coordenadas.
- Una anotación en el diario: qué número de superficie, quién lo obtuvo, cómo y cuándo; la primera línea de nuestra futura respuesta a «cuánto se ha quemado».
- Saber coger datos abiertos, leer su ficha, elegir un objeto de una capa grande y medir su superficie de dos maneras.

## Investigación

**Para qué lo necesita el proyecto.** Todo el proyecto se apoya en dónde y cuándo ardió. Empezamos por lo más sencillo y lo más conocido: el perímetro oficial del incendio de 2026. Más adelante dibujaremos nosotros la zona quemada, con imágenes, y la compararemos con él. Y para comparar, primero hay que entender qué es este perímetro, de dónde ha salido y qué no sabe hacer.

**Qué se sabe.** Cualquier número sobre un incendio tiene tres preguntas sin cuya respuesta no vale nada: **quién** lo obtuvo, **cómo** (con qué datos y de qué manera) y **cuándo**, a qué fecha. El número «700 hectáreas» lo dio el sistema europeo EFFIS (European Forest Fire Information System). Lo lleva el Centro Común de Investigación de la Comisión Europea, dentro del programa Copernicus. Cada día el sistema busca en las imágenes de satélite nuevas zonas quemadas y dibuja sus perímetros [1].

Cómo lo hace lo describe el propio EFFIS. Primero un programa localiza la zona quemada de forma automática: con umbrales en las bandas de las imágenes y con datos auxiliares, como el mapa de cobertura del suelo CORINE, los puntos de fuego activo y las noticias sobre incendios. Después una persona la revisa a ojo y corrige el perímetro con imágenes [1]. Las imágenes son de dos tipos. MODIS es un instrumento a bordo de dos satélites estadounidenses: toma imágenes cada día, pero con un píxel de 250 m. Sentinel-2 son satélites europeos con un píxel de 20 m; EFFIS los usa desde 2018 para encontrar incendios pequeños y afinar los perímetros [1].

Y EFFIS hace, con honestidad, tres advertencias sobre sus propios datos [1]:

1. Las zonas sin quemar y las quemadas más pequeñas que un píxel de la imagen no entran en el mapa: dentro del perímetro pueden quedar islas verdes que EFFIS no recorta.
2. La fecha de inicio y la de la última actualización pueden no coincidir con el momento en que el incendio empezó y en que se apagó.
3. EFFIS aconseja comparar con prudencia con números obtenidos de otra manera.

**Qué opciones hay.** El perímetro se puede coger por tres caminos. Mirarlo en el mapa de EFFIS en el navegador, pero así no se puede medir ni guardar. Conectarse al servicio web de EFFIS, que envía los perímetros directamente al programa. O descargar toda la base de zonas quemadas en un fichero.

**Nuestra elección y por qué.** Descargamos el fichero. Con el fichero en la mano tenemos la ficha de los datos (`readme.txt`), todos los campos del registro del incendio y la fecha exacta de nuestra copia. La base se actualiza cada día, y solo una copia propia con fecha permite, dentro de un mes, obtener los mismos números o explicar por qué han cambiado.

**Qué nos puede engañar.**

- **Nuestra copia y la de otro.** Una base descargada otro día puede ser distinta: el perímetro puede haberse afinado.
- **El tipo de campo.** En la base de EFFIS hasta el número y la superficie están escritos como texto, y las expresiones hay que escribirlas de otra forma que para los números.
- **La superficie del perímetro y la superficie quemada.** No son lo mismo: el perímetro puede incluir de más y dejarse parte de la zona quemada.
- **La forma de calcular la superficie.** En el plano de la proyección y sobre el modelo de toda la Tierra, la superficie sale un poco distinta. Por eso medimos de dos maneras y comparamos.

## Cómo se hace

### Paso 1. Descargamos la base de zonas quemadas

**Para qué.** Tener nuestra propia copia de los datos oficiales, con fecha.

**Data**

- Página de EFFIS «Data and services»: <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> [2]
- Fichero `effis_layer.zip`: la base de zonas quemadas en formato shapefile; se actualiza a diario [2]. En nuestra copia del 2 de diciembre de 2026 hay incendios desde febrero de 2016 hasta 2026.
- Licencia: CC BY 4.0, es decir, se puede usar citando la fuente e indicando los cambios [3].

1. Abrimos la página «Data and services» y buscamos el enlace al shapefile en el apartado de zonas quemadas (burnt areas). Dirección directa del fichero: <https://forest-fire.emergency.copernicus.eu/downloads/data.request.form/effis_layer.zip>
2. El fichero es grande: el 2 de diciembre de 2026 a nosotros nos pesaba 263 MB (262 684 120 bytes), y descomprimido, 524 MB.
3. Dentro de la carpeta `bustantigo/data/` creamos la carpeta `effis_2026-12-02`, con la fecha de descarga en el nombre. Dejamos ahí el archivo descargado y lo descomprimimos en el mismo sitio: en macOS, doble clic en el archivo en Finder. Windows: botón derecho en el archivo → `Extract All…`. Linux: botón derecho → `Extract Here`.

Por qué la fecha en el nombre de la carpeta. La base se actualiza cada día: mañana puede aparecer en ella un incendio nuevo o cambiar el perímetro de uno antiguo. Si dentro de un mes sale otro número, lo primero que miramos es de qué día es nuestra copia.

**Comprobación.** En la carpeta `effis_2026-12-02/effis_layer/` hay seis ficheros: `modis.ba.poly` con las extensiones `.shp`, `.shx`, `.dbf`, `.prj`, `.cpg`, y `readme.txt`.

![La base de EFFIS descomprimida en la carpeta effis_2026-12-02: cinco ficheros de la capa modis.ba.poly y readme.txt](../../images/ch01-02-effis-folder.jpg)

### Paso 2. Leemos la ficha

**Para qué.** Saber qué no pueden hacer los datos antes de sacar conclusiones de ellos.

Abrimos `readme.txt` con cualquier editor de texto. Es la ficha de los datos: quién los ha hecho, cómo y con qué limitaciones.

Lo principal para nosotros:

- fuente: base de datos de EFFIS, © Unión Europea;
- las zonas quemadas se localizan con imágenes MODIS de píxel de 250 m; se cartografían incendios a partir de unas 30 hectáreas, aunque en la base los hay más pequeños;
- para cada zona quemada se calcula qué proporción corresponde a cada tipo de cobertura del suelo, según el mapa CORINE Land Cover;
- las mismas advertencias que en la web: las islas pequeñas dentro de la zona quemada no se recortan, las fechas pueden no coincidir con las reales y hay que comparar con otros datos con prudencia.

**Comprobación.** Ahora podemos responder a partir de qué tamaño cartografía EFFIS los incendios y con qué imágenes.

### Paso 3. Abrimos la base en QGIS

**Para qué.** Ver los perímetros sobre nuestra ladera.

1. Abrimos nuestro proyecto `bustantigo.qgz`.
2. Menú `Layer` → `Add Layer` → `Add Vector Layer…`
3. En el campo `Source` pulsamos `…` y elegimos el fichero `modis.ba.poly.shp`. Pulsamos `Add` y después `Close`.

La capa se llama `modis.ba.poly`. Son todas las zonas quemadas de la base, de Portugal a Turquía: en nuestra copia hay 109 555. Esperamos unos segundos: QGIS las dibuja todas.

Fijémonos: QGIS no ha preguntado en qué sistema de coordenadas está la capa. Lo ha leído del fichero `.prj`: es WGS 84, con coordenadas en grados. El proyecto sigue en EPSG:32629, y QGIS recalcula los perímetros al vuelo para que encajen sobre el mapa base.

**Comprobación.** Sobre el mapa base, en nuestra ladera, ha aparecido un perímetro. Si no se ve, hacemos clic con el botón derecho en la capa → `Zoom to Layer(s)` y después volvemos a la ladera: escribimos `688473,4801954` en el campo `Coordinate` de la parte inferior de la ventana y pulsamos Enter.

### Paso 4. Localizamos nuestro incendio

**Para qué.** En la base hay cien mil objetos y necesitamos uno. Lo buscamos por su número.

1. En el panel `Layers` seleccionamos la capa `modis.ba.poly`.
2. Menú `Edit` → `Select` → `Select Features by Expression…`
3. En el cuadro de la izquierda escribimos:

```
"id" = '294223'
```

4. Pulsamos `Select Features` y después `Close`.

![Ventana Select by Expression con la expresión "id" = '294223'](../../images/ch01-02-select-by-expression.jpg)

Desmontamos la expresión por partes, porque en QGIS todo se escribe así:

- `"id"` entre comillas **dobles**: el nombre del campo, es decir, de la columna de la tabla;
- `=`: «igual a»;
- `'294223'` entre comillas **simples**: el valor, un texto.

¿Por qué el número va entre comillas, como texto? Porque en esta base todos los campos se guardan como texto, incluso el número y la superficie. Lo comprobamos: botón derecho en la capa → `Properties…` → pestaña `Fields`. En la columna `Type` todos los campos tienen `String`. Si el campo es de tipo texto, el valor con el que lo comparamos también se escribe como texto.

**Comprobación.** Nuestro perímetro se ha vuelto amarillo en el mapa: está seleccionado. En la parte inferior de la ventana de QGIS pone que hay 1 objeto seleccionado.

![La zona quemada 294223 seleccionada en amarillo entre otros perímetros de la base de EFFIS; solo se ve una parte: el resto lo tapan los perímetros de incendios anteriores, sobre todo el gran perímetro del incendio del 20 de abril de 2017, al suroeste. Perímetros © European Union, EFFIS; mapa base © colaboradores de OpenStreetMap.](../../images/ch01-02-selected-294223.jpg)

Miramos el mapa con más atención: lo amarillo es solo una parte de nuestra zona quemada. En la base de EFFIS los perímetros se superponen, y QGIS los dibuja en el orden en que están escritos en el fichero. Nuestro perímetro está escrito antes que sus vecinos, así que los vecinos quedan encima y lo tapan. El gran perímetro verde oscuro del suroeste es el incendio del 20 de abril de 2017: tapa casi la mitad de nuestra zona quemada. La fecha está en el campo `FIREDATE` de ese perímetro; cómo se leen los campos lo veremos en nuestro propio perímetro. Veremos nuestro perímetro entero cuando lo guardemos en un fichero aparte. De momento nos quedamos con lo principal: esta parte de la ladera ardió también en 2017. Es la primera prueba de que la ladera no arde por primera vez.

### Paso 5. Lo guardamos en un fichero aparte

**Para qué.** Tener cien mil zonas quemadas en el proyecto por una sola es incómodo: cada movimiento del mapa irá lento. Guardamos nuestro perímetro en su propio fichero y, de paso, lo pasamos al sistema de coordenadas del proyecto.

1. Botón derecho en la capa `modis.ba.poly` → `Export` → `Save Selected Features As…`
2. `Format`: `GeoPackage`.
3. `File name`: pulsamos `…`, elegimos la carpeta `bustantigo/work/` y el nombre `effis_294223`.
4. `Layer name`: `effis_294223`.
5. `CRS`: pulsamos el icono de selección del sistema y buscamos `EPSG:32629 - WGS 84 / UTM zone 29N`.
6. Comprobamos que está marcada la casilla `Save only selected features`.
7. `OK`.

![Ventana Save Vector Layer As: GeoPackage, carpeta work, sistema EPSG:32629, casilla Save only selected features marcada](../../images/ch01-02-save-selected.jpg)

En el proyecto ha aparecido la capa `effis_294223`. La capa grande `modis.ba.poly` ya se puede quitar del proyecto: botón derecho → `Remove Layer…`. El fichero sigue en el disco, en `data/`: no lo hemos cambiado y no lo borramos.

GeoPackage es un solo fichero que contiene la geometría, la tabla y el sistema de coordenadas. El shapefile que hemos descargado son cinco ficheros que solo funcionan juntos: si se pierde el `.prj`, el programa no sabrá en qué coordenadas está el perímetro. Por eso nuestros resultados los guardamos en GeoPackage. Es un estándar abierto del OGC [4].

**Comprobación.** Hacemos clic con el botón derecho en la capa `effis_294223` → `Properties…` → pestaña `Information`. En el apartado `Coordinate Reference System (CRS)` tiene que poner `EPSG:32629 - WGS 84 / UTM zone 29N`, y en la línea `Feature count`, `1`. En la línea `Geometry type` pone `Polygon (MultiPolygon)`: el «multipolígono» es un tipo que puede guardar varias partes separadas; nuestro incendio tiene una sola.

### Paso 6. Leemos el registro

**Para qué.** Saber qué sabe EFFIS del incendio, además del perímetro.

Botón derecho en la capa `effis_294223` → `Open Attribute Table`. Una fila: diecinueve columnas de EFFIS y una primera columna `fid`, que ha añadido el propio GeoPackage y que es solo el número de orden del objeto en el fichero. Esto es lo que hay en las columnas de EFFIS y cómo se lee:

| Campo | Valor | Qué es |
|---|---|---|
| `id` | 294223 | número de la zona quemada en la base de EFFIS |
| `FIREDATE` | 2026-04-06 01:30:00 | inicio del incendio según EFFIS |
| `FINALDATE` | 2026-04-07 04:04:00 | fin del incendio según EFFIS |
| `LASTUPDATE` | 2026-04-09 10:03:40 | cuándo se modificó el perímetro por última vez |
| `PROVINCE` | Asturias | provincia |
| `COMMUNE` | Allande | municipio |
| `AREA_HA` | 700 | superficie en hectáreas, en número entero |
| `BROADLEA` | 1.13… | proporción de bosque de frondosas, % |
| `OTHERNATLC` | 98.865… | proporción de «otras tierras naturales», % |

Los demás campos de proporciones de cobertura (bosque de coníferas, bosque mixto, tierras agrícolas y otros) valen cero.

Tres observaciones.

**Las fechas.** Según EFFIS, el incendio duró algo más de un día. Pero el propio EFFIS advierte que estas fechas pueden no coincidir con el inicio y el fin reales. Son las fechas en que el sistema vio el incendio y en que dejó de verlo, no las de cuándo se prendió y cuándo se apagó.

**El municipio.** En el campo solo pone Allande, aunque el incendio fue en el límite con Tineo. El campo guarda un solo nombre, y por el registro no se sabe qué parte del perímetro está en cada municipio. Eso lo calcularemos nosotros cuando superpongamos a la zona quemada los límites municipales oficiales.

**La superficie.** 700 es un número entero. Es decir, la superficie real del perímetro está en algún punto entre 699,5 y 700,5 ha, y EFFIS no dice más. Es justo lo que vamos a comprobar.

**Comprobación.** En la tabla hay una fila; `id`, 294223; `AREA_HA`, 700.

### Paso 7. Medimos la superficie de dos maneras

**Para qué.** Comprobar el número de EFFIS con nuestra propia medición, y de dos maneras a la vez, para ver cuánto depende el resultado del método.

Primero, un ajuste:

1. Menú `Project` → `Properties…` → pestaña `General` → apartado `Measurements`.
2. `Ellipsoid`: tiene que poner `WGS 84`.
3. `Units for distance measurement`: `Kilometers`.
4. `Units for area measurement`: `Hectares`.
5. `OK`.

![Propiedades del proyecto, apartado Measurements: elipsoide WGS 84, distancias en kilómetros, superficies en hectáreas](../../images/ch01-02-measurements.jpg)

**Un vistazo rápido.** Activamos la herramienta `Identify Features`: el botón con la flecha y la letra «i» de la barra superior. Hacemos clic con ella en nuestro perímetro. A la derecha se abre el panel `Identify Results`. Desplegamos en él el apartado `(Derived)`: son valores que QGIS calcula él mismo, no los toma de la tabla.

Las etiquetas de la columna izquierda están cortadas. Arrastramos con el ratón hacia la derecha el borde entre las columnas `Feature` y `Value`, y aparecen los nombres completos. Hay dos superficies y dos perímetros:

- **Area (Ellipsoidal)**: la superficie sobre el elipsoide WGS 84, es decir, sobre el modelo de toda la Tierra;
- **Area (Cartesian)**: la superficie en el plano, en el sistema de coordenadas de la capa; en nuestro caso, en metros UTM 29N.

Ahí mismo se ve que el perímetro tiene una sola parte (`Parts`: 1) y 1213 vértices (`Vertices`).

![Panel Identify Results de la zona quemada 294223: apartado (Derived) con las superficies, los perímetros y el número de vértices. Mapa base © colaboradores de OpenStreetMap.](../../images/ch01-02-identify.jpg)

Fijémonos: el panel muestra «700 ha» y «16 km», sin décimas. Redondea los números al mostrarlos, y las dos superficies parecen iguales. Para ver en qué se diferencian hacen falta los valores exactos. Nos los da una expresión.

**El cálculo exacto.**

1. Botón derecho en la capa `effis_294223` → `Open Attribute Table`.
2. Menú `Layer` → `Toggle Editing`.
3. En la barra de la tabla pulsamos `Open Field Calculator` (el icono del ábaco).
4. Está marcado `Create a new field`. `Output field name`: `area_ell_ha`. `Output field type`: `Decimal number (real)`. En el cuadro de la expresión escribimos:

```
$area
```

`$area` es la superficie del objeto sobre el elipsoide, en las unidades que hemos elegido en los ajustes del proyecto, es decir, en hectáreas. La línea `Preview` de la parte inferior de la ventana muestra enseguida el resultado: `700.1759…`. Pulsamos `OK`.

![Field Calculator: nuevo campo area_ell_ha con la expresión $area; en la línea Preview, 700.1759…](../../images/ch01-02-field-calculator.jpg)

5. Otra vez `Open Field Calculator`. `Create a new field`. `Output field name`: `area_utm_ha`. `Output field type`: `Decimal number (real)`. Expresión:

```
area($geometry) / 10000
```

`$geometry` es la geometría del objeto; `area(...)`, su superficie en el plano, en las unidades del sistema de coordenadas de la capa, es decir, en metros cuadrados; dividimos entre 10 000 para tenerla en hectáreas. `OK`.

6. Guardamos: menú `Layer` → `Toggle Editing` → `Save`.

**Data**

- perímetro: `work/effis_294223.gpkg`, una parte, 1213 vértices, sin huecos;
- elipsoide: WGS 84; plano: EPSG:32629.

**Comprobación.** En la tabla hay dos columnas nuevas. A nosotros nos ha salido:

| Método | Superficie | Perímetro |
|---|---|---|
| sobre el elipsoide WGS 84 | 700,18 ha | 16,29 km |
| en el plano UTM 29N | 700,23 ha | 16,29 km |

El perímetro se calcula en la misma ventana `Open Field Calculator`: la expresión `$perimeter` da la longitud del borde sobre el elipsoide en kilómetros, `16.285…`, y `perimeter($geometry) / 1000`, en el plano, `16.2857…`. El resultado se ve en la línea `Preview`; no creamos un campo para él y cerramos la ventana con `Cancel`.

### Paso 8. Lo anotamos

**Para qué.** Un número sin respuesta a «quién, cómo, cuándo» no vale nada: anotamos las tres respuestas junto al número.

En `log.txt` añadimos:

```
## One fire in open sources — <today's date>
- EFFIS burnt areas, effis_layer.zip downloaded <date>, data/effis_<date>/
- Fire 294223: work/effis_294223.gpkg, EPSG:32629, 1 polygon, no holes
- 700 ha   | EFFIS | MODIS + Sentinel-2, band thresholds + visual check, whole hectares | record updated 2026-04-09
- 700.18 ha | us   | EFFIS outline, ellipsoid WGS 84 | <today's date>
- 700.23 ha | us   | EFFIS outline, plane UTM 29N    | <today's date>
- Perimeter 16.29 km; one 20 m pixel along the edge = 32.6 ha (about 5 %)
```

En lugar de `<date>` y `<today's date>` ponemos nuestras fechas. La última línea la explicamos más abajo.

## Qué ha salido y qué significa

**La superficie de EFFIS y la nuestra coinciden.** ¿Quiere decir que se quemaron 700 hectáreas? No: solo quiere decir que hemos medido bien **el perímetro de EFFIS**. Hasta qué punto ese perímetro se parece a la zona quemada real es otra pregunta.

**El método de cálculo casi no importa, aquí.** La diferencia entre la superficie sobre el elipsoide y en el plano es de 0,05 hectáreas, quinientos metros cuadrados. En una ladera de tres por cuatro kilómetros, dentro de su propio huso UTM, el método casi no importa. Pero no siempre es así: la proyección UTM deforma las superficies tanto más cuanto más lejos se está del centro del huso. Por eso la regla es sencilla: calculamos sobre el elipsoide y guardamos la superficie en el plano como comprobación.

**El borde del perímetro importa más.** Estimamos cuánto depende la superficie del borde. El borde de una zona quemada en una imagen nunca es nítido: el píxel del límite es medio negro y medio verde. Si desplazamos el perímetro hacia fuera solo un píxel de Sentinel-2, 20 metros, a lo largo de todo el borde, la superficie crece aproximadamente en

```
band_ha = perimeter_m × shift_m / 10000
```

`perimeter_m` es el perímetro en metros, y `shift_m`, el desplazamiento del borde en metros. Sustituimos el perímetro en el plano, redondeado al metro: `16286 × 20 / 10000 = 32.6` hectáreas. Es casi el 5 % de 700. No es un error de EFFIS, sino el orden de magnitud de la incertidumbre de cualquier perímetro de este tamaño y esta forma. Y es una estimación aproximada, no el error real: el error real lo mediremos cuando hagamos nuestro propio mapa de la zona quemada y lo comprobemos con una muestra al azar.

**Dentro del perímetro no todo es zona quemada.** En la imagen Sentinel-2 de después del incendio se ven islas verdes dentro de la zona quemada (la figura del prólogo). Pero el perímetro de EFFIS no tiene ni un hueco. Es decir, las 700 hectáreas incluyen también las islas sin quemar: EFFIS dice claramente que no recorta las islas pequeñas. Nuestro propio mapa de la zona quemada, hecho con imágenes Sentinel-2, las tendrá en cuenta.

**La ladera ya había ardido.** El perímetro del incendio de 2017 tapaba casi la mitad de nuestra zona quemada. Es lo primero que hemos sabido de su historia.

## Tres preguntas

1. La superficie de EFFIS y la nuestra coinciden hasta la hectárea. ¿Por qué eso todavía no quiere decir que se quemaran 700 hectáreas?

   :::{dropdown} Respuesta
   Hemos medido el perímetro que dibujó EFFIS y solo hemos comprobado que no nos hemos equivocado al medir. El propio perímetro puede haber incluido de más o haberse dejado parte de la zona quemada: no tiene huecos, aunque dentro se ven islas verdes, y su borde tiene una incertidumbre de alrededor de un píxel. Para saber cuánto se quemó hace falta un mapa propio y su comprobación.
   :::

2. ¿Por qué hemos descargado la base en un fichero en lugar de limitarnos a mirar el perímetro en el mapa de EFFIS?

   :::{dropdown} Respuesta
   Con el fichero tenemos la ficha de los datos, todos los campos del registro y la fecha exacta de la copia. El perímetro se puede medir, guardar y, dentro de un mes, volver a obtener los mismos números, o explicar por qué han cambiado.
   :::

3. ¿Por qué calculamos la superficie sobre el elipsoide y guardamos la plana como comprobación?

   :::{dropdown} Respuesta
   El elipsoide es un modelo de toda la Tierra, sin las deformaciones de la proyección. La superficie plana depende de en qué parte del huso UTM está la zona. Si los dos métodos coinciden, estamos tranquilos; si no, buscamos la causa.
   :::

## Por qué podemos fiarnos

- **Los datos.** El perímetro viene de la base oficial de EFFIS; la copia con fecha está en nuestra carpeta `data/` sin cambios, y hemos leído su ficha.
- **La medición.** La superficie se ha medido de dos maneras independientes, sobre el elipsoide y en el plano, y coinciden con una diferencia de 0,05 ha. Las dos coinciden con el número entero de EFFIS.
- **Qué no está comprobado.** No sabemos hasta qué punto el perímetro de EFFIS coincide con la zona quemada real. Es la pregunta principal que tendremos que resolver con nuestro propio mapa y su comprobación.

## Dato curioso

Dos textos oficiales del mismo sistema no coinciden en un número. En la web de EFFIS pone que las zonas quemadas que cartografía el sistema son alrededor del 95 % de toda la superficie quemada de la UE [1]. Y en el fichero `readme.txt`, que viene en el mismo archivo, que las zonas quemadas de ese tamaño suponen el 75–80 % [5]. Probablemente uno de los textos se escribió antes, cuando los incendios pequeños todavía no se cartografiaban con Sentinel-2; pero eso es una suposición nuestra, no lo que dice la fuente.

La lección es sencilla: incluso de la fuente más fiable conviene leer las dos descripciones y anotar en cuál te apoyas. A nuestro trabajo esta discrepancia no le afecta: de EFFIS cogemos un perímetro, no una proporción.

## Trucos de programador

- **Primero la ficha, después los datos.** `readme.txt`, metadatos, descripción de los campos. Cinco minutos de lectura y sabes qué no pueden hacer los datos antes de haber sacado conclusiones de ellos.
- **El tipo de campo lo decide todo.** En EFFIS hasta la superficie está guardada como texto. Sumar dos textos «700» y «86» no es lo mismo que sumar dos números. Antes de calcular, mira el tipo del campo: `Properties…` → `Fields`. Para convertir un texto en número dentro de una expresión está la función `to_real("AREA_HA")`.
- **Comillas dobles, campo; simples, valor.** Si ponemos el valor entre comillas dobles, `"294223"`, QGIS buscará un campo con ese nombre y avisará del error: `Field '294223' not found`. Si ponemos el campo entre comillas simples, `'id'`, QGIS comparará la palabra id con el texto 294223, no seleccionará nada y no avisará.
- **Una capa grande, solo para elegir.** Eliges lo que necesitas, lo guardas aparte y quitas la capa grande del proyecto. El mapa irá rápido y el proyecto será ligero.
- **La huella del fichero.** Para poder demostrar dentro de un mes que tienes el mismo fichero, anota su suma de comprobación. Terminal en macOS: `shasum -a 256 effis_layer.zip`. Windows, PowerShell: `Get-FileHash effis_layer.zip`. Linux: `sha256sum effis_layer.zip`. La suma de tu copia será distinta de la nuestra: la base se actualiza cada día.

## Términos nuevos

| Término | Qué es |
|---|---|
| EFFIS | el sistema europeo de información sobre incendios forestales; mantiene la base de perímetros de zonas quemadas |
| MODIS | instrumento a bordo de los satélites Terra y Aqua: toma imágenes cada día, con píxel de 250 m |
| Shapefile | formato antiguo de datos vectoriales: varios ficheros (`.shp`, `.shx`, `.dbf`, `.prj`) que solo funcionan juntos |
| GeoPackage (`.gpkg`) | formato abierto moderno: geometría, tabla y sistema de coordenadas en un solo fichero |
| Feature, objeto | un registro de la capa: una geometría y su fila en la tabla |
| Attribute table, tabla de atributos | la tabla con las propiedades de los objetos; una fila, un objeto |
| Field, campo | una columna de la tabla; cada campo tiene un tipo |
| String, tipo texto | campo que guarda texto, aunque parezca un número |
| Expression, expresión | una pequeña fórmula en el lenguaje de QGIS, por ejemplo `"id" = '294223'` |
| Ellipsoidal area, superficie sobre el elipsoide | superficie calculada sobre el modelo de la Tierra; la más exacta |
| Cartesian area, superficie en el plano | superficie calculada en la proyección; depende de las deformaciones de la proyección |
| Vertex, vértice | cada uno de los puntos que forman el borde del perímetro |
| Ficha de los datos (metadatos) | la descripción de los datos: quién los hizo, cómo, cuándo y con qué limitaciones |

## Errores posibles

**Hay 0 objetos seleccionados.** Revisa las comillas: `"id"`, dobles; `'294223'`, simples. Comprueba que la expresión se aplica a la capa `modis.ba.poly` y no al mapa base.

**Se ha guardado toda Europa.** No estaba marcada la casilla `Save only selected features`. Quita la capa del proyecto, mueve el fichero de `work/` a la carpeta `archive/` y repite el paso 5.

**La superficie sale diminuta, algo como 0,0008.** Has medido la capa en grados: la `modis.ba.poly` original está en WGS 84, y su superficie «en el plano» sale en grados cuadrados, números sin sentido. Mide la capa `effis_294223`, guardada en EPSG:32629.

**La superficie sale en metros cuadrados y no en hectáreas.** En los ajustes del proyecto no está elegido `Hectares` (paso 7). O en la expresión con `area($geometry)` falta dividir entre 10 000.

**No se ve el apartado `(Derived)`.** Está plegado: haz clic en el triángulo de su izquierda.

**En `Identify Results` las dos superficies ponen «700 ha».** El panel redondea los números al mostrarlos. No es un error: los valores exactos los da `Field Calculator` (paso 7).

**Te sale otra superficie de EFFIS u otra fecha de actualización.** Has descargado la base otro día, y EFFIS puede haber afinado el perímetro. Anota tu fecha y tus números: así tiene que ser.

## Pruébalo con tus datos

Busca tu incendio en la misma base. Si sabes el municipio y el mes, la expresión es esta:

```
"COMMUNE" = 'Tineo' AND "FIREDATE" LIKE '2023-03%'
```

`AND` significa las dos condiciones a la vez; `LIKE '2023-03%'`, que el texto empieza por `2023-03`, y el signo `%`, «y después cualquier cosa». Pon tu municipio y tu mes. Selecciona tu zona quemada, guárdala en tu sistema de coordenadas y compara su superficie en EFFIS con las dos superficies de QGIS.

## Tres ejercicios

1. En la misma base hay una segunda zona quemada en Allande con la misma hora de inicio, el 6 de abril de 2026 a las 01:30: la número 294226. Búscala y mide su superficie sobre el elipsoide y su perímetro. Calcula cuántas hectáreas da un desplazamiento de su borde de 20 m y qué proporción es de su superficie. Compáralo con nuestro incendio.

   :::{dropdown} Respuesta
   A nosotros nos han salido 85,74 ha sobre el elipsoide (EFFIS: 86 ha) y un perímetro de 9,76 km. Desplazamiento del borde de 20 m: `9764 × 20 / 10000 = 19.5` ha, es decir, alrededor del 23 % de la superficie. En nuestro incendio, alrededor del 5 %. Cuanto más pequeña es la zona quemada y más sinuoso su borde, mayor es la proporción de la superficie que supone la incertidumbre del borde.
   :::

2. (Sobre el puesto de trabajo.) EFFIS entrega la capa `modis.ba.poly` en WGS 84. ¿Qué código EPSG tiene ese sistema y por qué no hemos guardado nuestro perímetro en él?

   :::{dropdown} Respuesta
   WGS 84 en grados es `EPSG:4326`. En él las coordenadas son grados, y la superficie en el plano sale en grados cuadrados, sin sentido. Trabajamos en `EPSG:32629`, en metros: el mismo sistema que las imágenes Sentinel-2 de nuestra ladera.
   :::

3. (Sobre el puesto de trabajo.) Según la regla de las carpetas del proyecto, ¿dónde va el `effis_layer.zip` descargado y dónde `effis_294223.gpkg`? ¿Por qué así?

   :::{dropdown} Respuesta
   El archivo y sus ficheros descomprimidos, en `data/`, sin cambios: es lo que hemos descargado. `effis_294223.gpkg`, en `work/`: lo hemos hecho nosotros, eligiendo un objeto y reproyectándolo. Si se borra `work/`, el fichero se puede obtener de nuevo a partir de `data/` con los mismos pasos.
   :::

## Lo que ya sabemos hacer

- Hacer a cualquier número tres preguntas, quién lo obtuvo, cómo y cuándo, y anotar las respuestas junto al número.
- Leer la ficha de los datos antes que los propios datos y encontrar en ella las limitaciones.
- Elegir un objeto de una capa grande con una expresión: el campo, entre comillas dobles; el valor, entre simples.
- Guardar un objeto en GeoPackage directamente en el sistema de coordenadas del proyecto.
- Medir una superficie sobre el elipsoide y en el plano, y estimar cuánto depende del borde del perímetro.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `effis_layer.zip` y la carpeta descomprimida `effis_layer/` | `bustantigo/data/effis_<date>/` |
| `effis_294223.gpkg` con los campos `area_ell_ha` y `area_utm_ha` | `bustantigo/work/` |
| el proyecto con la nueva capa | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo: QGIS Documentation. User Manual, 9.1 Expressions. <https://docs.qgis.org/latest/en/docs/user_manual/expressions/expression.html> — consultado el 2 de diciembre de 2026.

1. EFFIS. Rapid Damage Assessment. <https://forest-fire.emergency.copernicus.eu/about-effis/technical-background/rapid-damage-assessment> — consultado el 2 de diciembre de 2026.
2. EFFIS. Data and services. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services> — consultado el 2 de diciembre de 2026.
3. EFFIS. Data license. <https://forest-fire.emergency.copernicus.eu/about-effis/data-license> — consultado el 2 de diciembre de 2026.
4. OGC GeoPackage Encoding Standard. <https://www.geopackage.org> — consultado el 2 de diciembre de 2026.
5. EFFIS. `readme.txt` del archivo `effis_layer.zip`, descargado el 2 de diciembre de 2026.
