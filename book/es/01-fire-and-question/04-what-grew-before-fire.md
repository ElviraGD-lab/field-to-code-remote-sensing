---
title: "1.4 Qué crecía en la ladera antes del fuego"
site:
  hide_footer_links: true
---

## Dónde estamos

Tenemos el perímetro de la zona quemada del 6 de abril de 2026, `work/effis_294223.gpkg`, 700,18 ha, y sabemos que está en dos concejos, Allande y Tineo. Nuestra pregunta principal es qué hacen los incendios repetidos con la ladera: si vuelve el matorral, si se queda el pasto o si se abre el suelo desnudo. Para decir «ha vuelto», hay que saber qué había antes. La pregunta de la lección: ¿qué crecía en la ladera antes de los incendios según el mapa forestal oficial, y con qué detalle conoce ese mapa nuestra ladera?

## Qué tendremos al final

- El mapa forestal oficial de Asturias, descargado en nuestro proyecto con fecha: `data/mfe25_<date>/mfe_principadodeasturias/MFE_12.shp`.
- La zona quemada cortada por las teselas de ese mapa, con la superficie de cada trozo: `work/effis_294223_by_mfe25.gpkg`.
- La respuesta: qué dice el mapa oficial de la ladera (tipo de vegetación, proporciones de matorral, hierba y suelo sin vegetación), con imágenes de qué año y con qué detalle.
- Una habilidad: leer un mapa temático ajeno como un ingeniero, por su ficha, su fecha y el tamaño de sus teselas, y reparar la geometría incorrecta antes de una intersección.

## Para qué lo necesita la investigación

Nuestras tres preguntas sobre la ladera son una comparación con lo que había antes:

- **P2**, si vuelve el matorral: hay que saber cuánto matorral había;
- **P3**, si se queda el pasto: cuánta hierba había;
- **P4**, si se abre el suelo desnudo: cuánto suelo sin vegetación había.

Lo primero que hace un investigador es mirar qué sabe ya de esto el Estado. En España, la vegetación de todo el país la describe el mapa forestal oficial. Hoy lo cogemos, lo ponemos sobre nuestra ladera y miramos con honestidad qué nos puede decir y qué no.

El plan:

1. entender cómo está hecho este mapa;
2. descargarlo y leer su ficha;
3. abrirlo en QGIS y encontrar la tesela que hay bajo la zona quemada;
4. reparar la geometría del mapa;
5. cortar la zona quemada por las teselas del mapa;
6. calcular las superficies y entender qué significa esto para la investigación.

## Paso 1. Cómo está hecho el mapa forestal

El **Mapa Forestal de España** (MFE) es el mapa forestal de España. Lo mantiene el Ministerio para la Transición Ecológica y el Reto Demográfico (MITECO); es la base del Inventario Forestal Nacional (IFN). La generación actual del mapa es el **MFE25**, a escala 1:25 000 [1].

Cómo se hace. Un fotointérprete mira la ortofoto del PNOA (las mismas fotografías aéreas que vimos en el prólogo) y divide el terreno en zonas de vegetación homogénea. Después, parte de esas zonas se comprueban en campo [1]. Cada zona se llama **tesela**. La tesela más pequeña es, por lo general, de 1 hectárea; para algunos tipos de cubierta hay excepciones [2]. No hay tesela más grande: si en decenas de kilómetros cuadrados el intérprete ve el mismo tipo de vegetación, puede ser una sola tesela.

Para cada tesela, el intérprete anota en la tabla:

- el **tipo** de vegetación (*tipo estructural*): bosque, matorral, prado, pastizal, roquedo, etc.;
- las **fracciones de cabida cubierta** (FCC): qué parte del suelo, vista desde arriba, cubren los árboles, el matorral y la hierba, en porcentaje.

De aquí salen enseguida dos cosas que nos importan.

**La fecha del mapa es la fecha de las imágenes**, no la de publicación ni la del fichero. El mapa muestra el terreno tal como era en la ortofoto.

**El detalle del mapa es el tamaño de la tesela.** Todo lo que hay dentro de una tesela es igual para el mapa. Si nuestra ladera resulta estar dentro de una tesela grande, el mapa solo dirá de ella lo que es cierto de media para toda esa tesela.

Hoy comprobamos las dos cosas.

## Paso 2. Descargamos el mapa y leemos la ficha

**Data**

- Página del MITECO «MFE25, base cartográfica IFN4. Principado de Asturias»: <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> [3]
- Fichero: «Archivo Shapefile del MFE25, base cartográfica IFN4. Principado de Asturias»; en la página pone 84,8 MB; se descarga el archivo `mfe_principadodeasturias.zip`.
- Condiciones: se puede usar de forma libre y gratuita, citando al ministerio como autor y propietario de los datos con la leyenda «© Ministerio para la Transición Ecológica y el Reto Demográfico» [3]. En el catálogo de metadatos, este mapa tiene licencia CC BY 4.0 [4].

1. Abrimos la página del MITECO y pulsamos el enlace «Archivo Shapefile…». El navegador descarga el fichero.
2. Dentro de `bustantigo/data/` creamos la carpeta `mfe25_<date>`, donde en lugar de `<date>` va la fecha de hoy, por ejemplo `mfe25_2026-12-05`. Dejamos ahí el archivo y lo descomprimimos en el mismo sitio: doble clic en el archivo en Finder. Windows: botón derecho en el archivo → `Extract All…`. Linux: botón derecho → `Extract Here`.

Si lo has descargado con Safari, puede que haya descomprimido él mismo el archivo en la carpeta `Downloads`. En ese caso movemos a `mfe25_<date>` la carpeta `mfe_principadodeasturias` entera.

**Comprobación.** En la carpeta `mfe25_<date>/mfe_principadodeasturias/` hay nueve ficheros, que a nosotros nos ocupan 292 MB en total: la capa `MFE_12` con las extensiones `.shp`, `.shx`, `.dbf`, `.prj`, `.CPG`, `.sbn`, `.sbx`, `.shp.xml` y la tabla `MaximaActualidadMFE25_50_Dic2021_dd.xlsx`.

La tabla `.xlsx` es la ficha de los datos, como el `readme.txt` de EFFIS en la lección 1.2. La abrimos con cualquier programa de hojas de cálculo: Numbers o Excel en macOS, Excel en Windows, LibreOffice Calc en los tres sistemas. Lo principal para nosotros:

- hoja `Metadatos`: el fichero se montó en diciembre de 2021 como «Mapa Forestal de España. Máxima actualidad»: el mapa más reciente que hay para cada provincia;
- hoja `Publicación`: para el Principado de Asturias, el mapa más reciente es el MFE25, publicado en **2012**;
- hoja `Dicc_datos`: qué significa cada campo;
- hoja `TIPESTR25`: la lista de tipos de vegetación con sus definiciones.

Con qué imágenes se hizo el mapa de Asturias, la ficha no lo dice. Está en el catálogo oficial de metadatos de España: para el Principado de Asturias, ortofotos del PNOA de **2006–2007** [4]. Sobre nuestra ladera, de esos dos años solo hay imágenes del PNOA de 2006: lo comprobamos con el servicio de ortofotos históricas del IGN cuando escribíamos el prólogo [5].

Salen tres fechas distintas, y para la investigación solo importa una:

| Fecha | Qué es |
|---|---|
| 2006–2007 | las imágenes con las que se dibujó el mapa: **el momento que muestra** |
| 2012 | la publicación del mapa de Asturias |
| diciembre de 2021 | el montaje del fichero que hemos descargado |

Los campos que vamos a necesitar (definiciones de la hoja `Dicc_datos`):

| Campo | Qué contiene |
|---|---|
| `Poligon` | número de la tesela; según el diccionario de datos puede repetirse: puede haber varias filas con el mismo número |
| `DesTipEstr` | tipo de vegetación: `Bosque` (bosque), `Arbustedos` (matorral), `Herbazal-Pastizal` (pastizal natural), `Prados` (prados) y otros |
| `Superficie` | superficie de la tesela en hectáreas, calculada en el plano del sistema de la capa |
| `FormArbust` | qué matorral es |
| `FCCARB` | proporción del suelo bajo las copas de los árboles, % |
| `FCCMAT` | proporción del suelo bajo matorral que no está bajo los árboles, % |
| `FCCHER` | proporción del suelo bajo hierba, % |
| `FCCTOT` | proporción del suelo bajo vegetación en general: árboles, matorral e hierba juntos, % |
| `HMMAT` | altura media del matorral, en **decímetros** |

De `FCCTOT` sale un número más, el más importante para la pregunta P4: `100 − FCCTOT`, la proporción del suelo que ninguna vegetación cubre desde arriba: roca, suelo desnudo.

## Paso 3. Abrimos el mapa y encontramos la tesela bajo la zona quemada

1. Abrimos el proyecto `bustantigo.qgz`.
2. Menú `Layer` → `Add Layer` → `Add Vector Layer…`
3. En el campo `Source` pulsamos `…` y elegimos el fichero `MFE_12.shp` de la carpeta `data/mfe25_<date>/mfe_principadodeasturias/`. `Add` y después `Close`.

En el proyecto ha aparecido la capa `MFE_12`: 33 726 teselas para toda Asturias. El sistema de coordenadas es `EPSG:25830`, el huso UTM 30, como el de los límites de concejos de la lección 1.3. QGIS lo ha leído del fichero `.prj` y superpone la capa con el proyecto al vuelo.

**Comprobación.** `Show Feature Count` de la capa `MFE_12`: 33 726.

Las teselas lo tapan todo con rellenos de colores. Ponemos la capa `effis_294223` por encima de la capa `MFE_12` en el panel `Layers` (arrastrándola con el ratón) para ver la zona quemada.

Ahora miramos qué dice el mapa de nuestra ladera.

1. En el panel `Layers` seleccionamos la capa `MFE_12`.
2. Activamos `Identify Features` y hacemos clic en el centro de la zona quemada.
3. En el panel `Identify Results` leemos los campos de la tesela.

![Panel Identify Results de la tesela 260372 bajo la zona quemada, desplazado dos veces. A la izquierda: Poligon 260372, Superficie 17651.08…, DesTipEstr Arbustedos, y en el apartado (Derived), la superficie sobre el elipsoide, 17627 ha. A la derecha: FCCMAT 65, HMMAT 12, FCCHER 20, FCCTOT 85. Datos © Ministerio para la Transición Ecológica y el Reto Demográfico.](../../images/ch01-04-identify-tesela.jpg)

A nosotros, bajo el centro de la zona quemada nos sale la tesela `260372`:

| Campo | Valor | Qué significa |
|---|---|---|
| `DesTipEstr` | `Arbustedos` | matorral |
| `FormArbust` | `Tojares mixtos (incluyendo tojo-brezales, …)` | tojo mezclado con brezo y otros matorrales |
| `FCCARB` | 0 | no hay árboles |
| `FCCMAT` | 65 | el matorral cubre el 65 % del suelo |
| `FCCHER` | 20 | la hierba, el 20 % |
| `FCCTOT` | 85 | la vegetación en conjunto, el 85 %; por tanto, el 15 % del suelo está sin vegetación |
| `HMMAT` | 12 | altura del matorral: 12 dm, es decir, 1,2 m |
| `Superficie` | 17651.08… | superficie de la tesela: **17 651 hectáreas** |

La última fila es la principal. Toda nuestra zona quemada son 700 hectáreas. La tesela en la que está es veinticinco veces mayor. La miramos entera.

1. Menú `Edit` → `Select` → `Select Features by Expression…` (con la capa `MFE_12` seleccionada).
2. En el cuadro de la izquierda escribimos:

```
"Poligon" = 260372
```

3. `Select Features` y después `Close`.
4. Menú `View` → `Zoom to Selection`. Con teclas: macOS, `Cmd+J`; Windows y Linux, `Ctrl+J`.

Fíjate: en la lección 1.2 escribimos el número de la zona quemada entre comillas simples, `'294223'`, porque allí todos los campos eran texto. Aquí `260372` va sin comillas: el campo `Poligon` es un número. Compruébalo: botón derecho en la capa → `Properties…` → pestaña `Fields`; en la columna `Type`, `Poligon` tiene `Integer64`, un número entero.

![La tesela 260372 seleccionada (amarilla) entera y la zona quemada 294223 (verde) dentro de ella. Datos © Ministerio para la Transición Ecológica y el Reto Demográfico; perímetro © European Union, EFFIS.](../../images/ch01-04-tesela-selected.jpg)

**Comprobación.** Hay una tesela seleccionada. Cabe en un rectángulo de 22 kilómetros de oeste a este y 28 de norte a sur, y nuestra zona quemada es una mancha pequeña dentro de ella.

Quitamos la selección: `Edit` → `Select` → `Deselect Features from All Layers`.

## Paso 4. Reparamos la geometría del mapa

Ahora hay que cortar la zona quemada por las teselas, como en la lección 1.3 la cortamos por los concejos. Pero con este mapa `Intersection` no funciona a la primera: se detiene con un error que dice que uno de los objetos tiene una geometría incorrecta.

Qué es una **geometría incorrecta**. Un polígono tiene reglas: el borde no se cruza consigo mismo, un hueco está dentro del borde exterior, etc. Imagina un perímetro dibujado como un ocho: ¿dónde está el «dentro» de esa figura? Su superficie no está definida, y no hay nada con lo que intersecarla. En un mapa grande dibujado por personas, estos errores son inevitables. En la capa `MFE_12` hay 15 entre 33 726 teselas. Ninguno toca nuestra zona quemada (lo hemos comprobado), pero `Intersection` revisa por defecto toda la capa y se detiene en el primer error.

El orden correcto de trabajo: primero reparar la geometría, después intersecar. Para eso QGIS tiene la herramienta `Fix geometries` [6].

1. `Processing` → `Toolbox` (macOS `Cmd+Alt+T`; Windows y Linux `Ctrl+Alt+T`).
2. En el campo de búsqueda escribimos `fix`. En el grupo `Vector geometry` abrimos `Fix geometries`.
3. `Input layer`: `MFE_12 [EPSG:25830]`.
4. `Repair method`: dejamos `Structure`. Este método repara primero cada anillo del polígono y después reúne los bordes exteriores y resta los huecos [6]: para teselas de un mapa, que tienen un borde exterior y huecos, es lo que necesitamos.
5. `Fixed geometries`: dejamos `[Create temporary layer]`.
6. `Run`. A nosotros nos ha tardado unos 16 segundos. Después, `Close`.

La ayuda de la derecha de la ventana de la herramienta dice que las geometrías correctas las devuelve sin cambios: solo repara las incorrectas.

![Ventana Fix geometries: Input layer, MFE_12; Repair method, Structure; Fixed geometries, capa temporal](../../images/ch01-04-fix-geometries.jpg)

Por qué una capa temporal. El mapa reparado es un paso intermedio: solo lo necesitamos para la intersección. Una capa temporal vive mientras QGIS está abierto y no ocupa espacio en el disco. Y el fichero original de `data/` se queda tal como lo descargamos: es la regla que seguimos desde la lección 1.2.

**Comprobación.** En el proyecto ha aparecido la capa `Fixed geometries`. `Show Feature Count`: 33 726: las mismas teselas que había, no se ha perdido ninguna.

## Paso 5. Cortamos la zona quemada por las teselas

Todo igual que en la lección 1.3, solo que en lugar de concejos, teselas.

1. En `Processing Toolbox` buscamos `intersection` y en el grupo `Vector overlay` abrimos `Intersection`.
2. `Input layer`: `effis_294223 [EPSG:32629]`.
3. `Overlay layer`: `Fixed geometries [EPSG:25830]`.
4. `Input fields to keep`: `…`, marcamos solo `id`, `OK`.
5. `Overlay fields to keep`: `…`, marcamos `Poligon`, `DesTipEstr`, `Superficie`, `FormArbust`, `FCCARB`, `FCCMAT`, `FCCHER`, `FCCTOT`, `HMMAT`, `OK`.
6. `Intersection`: `…` → `Save to File…`, carpeta `work/`, nombre `effis_294223_by_mfe25.gpkg`.
7. `Run` y después `Close`.

![Ventana Intersection: Input layer, effis_294223; Overlay layer, Fixed geometries; de la zona quemada, el campo id; del mapa, nueve campos; salida, work/effis_294223_by_mfe25.gpkg](../../images/ch01-04-intersection.jpg)

El campo `Superficie` lo cogemos a propósito. Es la superficie de **la tesela entera**, no del trozo. Después de la intersección estará al lado de la superficie del trozo, y veremos enseguida qué parte de la tesela ocupa la zona quemada.

**Comprobación.** Capa `effis_294223_by_mfe25`: `Show Feature Count`, `[6]`; `Properties…` → `Information`: `EPSG:32629`, el sistema de la zona quemada, como en la lección 1.3.

## Paso 6. Calculamos las superficies de los trozos

Los ajustes del proyecto de la lección 1.2 siguen en su sitio: `Project` → `Properties…` → `General` → `Measurements`, `Ellipsoid`: `WGS 84`; superficies en `Hectares`.

1. Botón derecho en la capa `effis_294223_by_mfe25` → `Open Attribute Table`.
2. `Layer` → `Toggle Editing`.
3. `Open Field Calculator`. `Create a new field`; `Output field name`: `area_ell_ha`; `Output field type`: `Decimal number (real)`. Expresión:

```
$area
```

4. `OK` y después `Layer` → `Toggle Editing` → `Save`.
5. Hacemos clic en el encabezado de la columna `area_ell_ha` hasta que el trozo más grande quede arriba.

**Data**

- trozos: `work/effis_294223_by_mfe25.gpkg`, 6 objetos, EPSG:32629;
- elipsoide: WGS 84;
- zona quemada entera (lección 1.2): 700,18 ha.

Lo que nos ha salido:

| `Poligon` | `DesTipEstr` | Trozo, ha | Proporción de la zona quemada | Tesela entera (`Superficie`), ha |
|---|---|---|---|---|
| 260372 | Arbustedos | 691,98 | 98,8 % | 17 651 |
| 271236 | Bosque | 8,06 | 1,2 % | 585 |
| 261898 | Prados con setos | 0,07 | | 4 |
| 266859 | Bosque | 0,05 | | 670 |
| 261894 | Prados | 0,01 | | 4 |
| 261836 | Prados | 0,01 | | 7 |
| suma | | 700,18 | 100 % | |

![Tabla de atributos de effis_294223_by_mfe25: seis trozos; el más grande, Arbustedos, 691.98 ha](../../images/ch01-04-areas-table.jpg)

**Comprobación con la suma.** Sumamos a mano: `691.98 + 8.06 + 0.07 + 0.05 + 0.01 + 0.01 = 700.18`. Exactamente la superficie de la zona quemada entera: al cortar no se ha perdido nada.

Los cuatro trozos de menos de una décima de hectárea son franjas estrechas en el borde de la zona quemada, como el recorte en el límite de concejos de la lección 1.3: el perímetro de EFFIS y los límites de las teselas los han dibujado personas distintas con imágenes distintas, y en la junta quedan retales. El trozo de bosque de 8 hectáreas es real: es el borde de una tesela de bosque vecina en la que entra el perímetro de la zona quemada.

## Paso 7. Qué significa esto para la investigación

**Qué dice el mapa.** Antes de la serie de incendios, la ladera era matorral: tojo con brezo de alrededor de 1,2 m de altura. El matorral cubría unos dos tercios del suelo (65 %), la hierba, una quinta parte (20 %), y el 15 % del suelo estaba sin vegetación. Bosque, solo en el borde. Es el primer punto de partida, el oficial, para las tres preguntas: cuánto matorral (P2), cuánta hierba (P3) y cuánto suelo sin vegetación (P4) había en la ladera antes de la serie de incendios.

**Qué no puede decir el mapa.** Aquí hay dos límites, y ahora los vemos con nuestros propios ojos.

- **El tiempo.** El mapa muestra la ladera según las imágenes de 2006–2007. Después, la ladera ardió en 2012, 2017, 2022–2023 y 2026; en la lección 1.5 superpondremos esos incendios. El mapa es el «antes de la serie de incendios», pero no el «justo antes del incendio de 2026».
- **El detalle.** Toda la zona quemada está dentro de una sola tesela de 17 651 hectáreas. Los números 65, 20 y 15 son la estimación del intérprete para toda esa tesela enorme, no una medición de nuestra ladera. Dónde era más denso el matorral de la ladera y dónde más claro, el mapa no lo sabe. Del mismo modo, no puede mostrar cómo cambió la ladera después de cada incendio.

**Qué se deduce.** El mapa oficial nos da las palabras (cómo llamar al matorral, al pastizal, al suelo sin vegetación) y un punto de partida aproximado. Pero con él no se puede responder a P2–P4. Por eso, en el resto del libro miraremos nosotros mismos: en las fotografías aéreas del PNOA en puntos de la ladera y en las imágenes de satélite por años (parte 7). Esa es precisamente la razón por la que nuestra investigación hace falta: nadie tiene datos que respondan a estas preguntas para la ladera.

Y la capa `MFE_12` todavía nos servirá: en la lección 1.5 nos ayudará a limitar el área de estudio a las tierras naturales (matorral, pastizales, roquedo), sin cultivos ni bosque.

## Paso 8. Lo anotamos

En `log.txt` añadimos:

```
## 1.4 What grew before the fires — <today's date>
- MFE25 Asturias (MITECO), mfe_principadodeasturias.zip downloaded <date>, data/mfe25_<date>/
- layer MFE_12: 33726 teselas, EPSG:25830; published 2012, orthophotos PNOA 2006-2007
- 15 invalid geometries in MFE_12 -> Fix geometries (Structure), temporary layer
- Intersection effis_294223 x MFE25: work/effis_294223_by_mfe25.gpkg, EPSG:32629, 6 pieces
- Arbustedos (tesela 260372, 17651 ha): 691.98 ha (98.8 %) | Bosque 8.11 ha | Prados 0.09 ha | sum 700.18 ha
- tesela 260372: tojo-brezal, shrub 65 %, grass 20 %, no vegetation 15 %, shrub height 1.2 m (averages for the whole tesela)
```

En lugar de `<date>` y `<today's date>` ponemos nuestras fechas.

La capa `Fixed geometries` ya no hace falta: botón derecho → `Remove Layer…`.

**Guardamos el proyecto**: `Project` → `Save` (macOS `Cmd+S`, Windows y Linux `Ctrl+S`).

## Dato curioso

Cada tesela del MFE25 tiene un campo más, `ModeloComb`, el **modelo de combustible**: cómo avanzará el fuego por esa vegetación. Los modelos proceden del sistema de R. C. Rothermel, en la versión adoptada por el ministerio [2]. El modelo 5, en el diccionario de datos, es matorral verde denso de menos de un metro. Nuestra tesela 260372 tiene anotado `Parecido al modelo 5 pero con especies más inflamables o con restos de podasy pl de mayor talla`: parecido al modelo 5, pero con especies que arden con más facilidad o plantas más altas. Así que ya con las imágenes de 2006 el mapa del Estado describía esta ladera como un matorral que arde con especial facilidad.

## Trucos de programador

- **Primero la ficha, después los datos.** La tabla con la descripción de los campos responde a preguntas que, si no, habría que adivinar: en qué unidades está `HMMAT`, qué entra en `FCCTOT`.
- **Los datos tienen tres fechas.** La fecha de las imágenes, la de publicación y la del fichero. Para la investigación importa la fecha de las imágenes: el momento que muestran los datos.
- **Mira el tamaño de la tesela.** Un campo de superficie (`Superficie`, `AREA_HA`, `st_area_shape_`) al lado de tu resultado por trozos te dice enseguida si es una medición de tu sitio o una media de un territorio grande.
- **Primero `Fix geometries`, después la intersección.** Un mapa ajeno se repara siempre antes de intersecarlo: es rápido, y si no, un error de geometría en cualquier rincón del mapa detendrá el trabajo.
- **Lo intermedio, a una capa temporal.** Los originales están en `data/` sin cambios, los resultados en `work/`, y todo lo que solo hace falta para un paso, en capas temporales.

## Términos nuevos

| Término | Qué es |
|---|---|
| MFE, MFE25 | Mapa Forestal de España: el mapa forestal oficial de España; el MFE25 es su generación a escala 1:25 000 |
| IFN | Inventario Forestal Nacional de España; el MFE es su base |
| Tesela | zona del mapa con vegetación homogénea; la más pequeña es, por lo general, de 1 ha |
| Fotointerpretación | dibujo de un mapa a partir de fotografías aéreas a ojo de un especialista, con comprobación en campo de una muestra |
| Tipo estructural (`DesTipEstr`) | tipo de vegetación de la tesela: bosque, matorral, prado, pastizal, roquedo… |
| Fracción de cabida cubierta (FCC) | proporción del suelo cubierta por la vegetación vista desde arriba, en porcentaje |
| Invalid geometry, geometría incorrecta | polígono que incumple las reglas: el borde se cruza consigo mismo, un hueco está fuera, etc. |
| Fix geometries | herramienta de QGIS que repara la geometría incorrecta |
| Temporary layer, capa temporal | capa que solo vive en QGIS abierto y no se escribe en el disco |
| Zoom to Selection | mostrar en el mapa enteros los objetos seleccionados |

## Errores posibles

**`Intersection` se detiene con el mensaje «Feature (1738) from “MFE_12” has invalid geometry. Please fix the geometry or change the “Invalid features filtering” option…».** En `Overlay layer` está elegida la capa original `MFE_12`, no la reparada. Haz el paso 4 y elige `Fixed geometries`.

**Después de `Zoom to Selection` el mapa no se ha movido.** No hay nada seleccionado: la expresión ha elegido 0 objetos. Comprueba el número de la tesela y que en el panel `Layers` está seleccionada la capa `MFE_12`.

**`Identify Results` muestra los campos de la zona quemada y no los de la tesela.** En el panel `Layers` está seleccionada la capa `effis_294223`. Selecciona `MFE_12` y vuelve a hacer clic.

**Después de reiniciar QGIS no está la capa `Fixed geometries`.** Así tiene que ser: es una capa temporal. El resultado de la intersección está guardado en `work/`, y si vuelves a necesitar el mapa reparado, el paso 4 lleva medio minuto.

**El matorral mide 12 metros.** El campo `HMMAT` está en decímetros: 12 dm = 1,2 m. Las unidades de cada campo están en la hoja `Dicc_datos` de la ficha.

**En la carpeta no está `MFE_12.shp`, sino un solo `.zip`.** El archivo no está descomprimido. Descomprímelo en la misma carpeta (paso 2).

## Pruébalo con tus datos

El MFE25 existe para toda España: en la misma página del MITECO elige tu comunidad autónoma. Busca la tesela que hay bajo tu zona, mira su tipo, sus fracciones de cabida cubierta y su superficie, y después busca en la ficha con imágenes de qué año se hizo el mapa de tu provincia. Fuera de España, busca el mapa forestal nacional o un mapa de vegetación; para toda Europa está CORINE Land Cover, pero su unidad mínima es de 25 ha [7], y para una sola ladera es todavía más grosero.

## Tres preguntas

1. ¿Por qué los números del 65 % de matorral y el 20 % de hierba no se pueden tomar como una medición de nuestra ladera?

   :::{dropdown} Respuesta
   Son la estimación del intérprete para toda la tesela 260372, que es 25 veces mayor que la zona quemada: 17 651 ha. Dentro de la tesela el mapa no distingue nada: no sabe dónde era más denso el matorral y dónde más claro. Es una media de un territorio enorme.
   :::

2. ¿Qué año muestra el mapa forestal de Asturias y por qué nos importa?

   :::{dropdown} Respuesta
   El mapa se dibujó con ortofotos del PNOA de 2006–2007 (sobre nuestra ladera, de 2006), se publicó en 2012 y el fichero se montó en 2021. Muestra los años 2006–2007, es decir, la ladera antes de los incendios de 2012, 2017, 2022–2023 y 2026. Es el «antes de la serie de incendios», pero no el estado justo antes del incendio de 2026.
   :::

3. ¿Para qué hemos reparado la geometría de todo el mapa si ninguna tesela incorrecta toca la zona quemada, y por qué la capa reparada es temporal?

   :::{dropdown} Respuesta
   `Intersection` revisa por defecto toda la capa y se detiene en la primera geometría incorrecta, esté donde esté. La capa reparada es un paso intermedio que solo hace falta para la intersección: el original se queda en `data/` sin cambios, el resultado de la intersección se guarda en `work/`, y lo intermedio no ocupa espacio en el disco.
   :::

## Tres ejercicios

1. ¿Qué parte de la tesela 260372 ocupa nuestra zona quemada? Selecciona la tesela (paso 3), haz clic en ella con `Identify Features` y coge del apartado `(Derived)` la superficie sobre el elipsoide, `Area (Ellipsoidal)`. Divide entre ella la superficie del trozo `Arbustedos`.

   :::{dropdown} Respuesta
   A nosotros, la superficie de la tesela sobre el elipsoide nos sale 17 627 ha. `691.98 / 17627 = 0.039`, es decir, alrededor del 3,9 %. La zona quemada de 2026 ocupó menos de una vigésima parte de la tesela con la que el mapa describe nuestra ladera.
   :::

2. (Sobre la lección 1.2.) En el campo `Superficie` de la tesela 260372 pone 17 651 ha, y sobre el elipsoide nos han salido 17 627 ha. ¿De dónde sale una diferencia de 24 hectáreas?

   :::{dropdown} Respuesta
   `Superficie` está calculada en el plano del sistema de la capa, `EPSG:25830`, es decir, en el huso UTM 30, y nuestra tesela está al oeste de 6° W, más allá del borde de ese huso, donde la proyección deforma más las superficies. La superficie sobre el elipsoide no depende del huso; por eso es la que usamos: es la regla de la lección 1.2.
   :::

3. (Sobre la lección 1.3.) El mapa MFE25 está en el sistema `EPSG:25830`, y la zona quemada, en `EPSG:32629`. ¿En qué sistema ha quedado el resultado de la intersección y por qué?

   :::{dropdown} Respuesta
   En `EPSG:32629`, el sistema de la zona quemada. `Intersection` lleva la `Overlay layer` al sistema de la `Input layer`, y nuestra capa de entrada era la zona quemada. Así todos nuestros resultados se quedan en el sistema del proyecto.
   :::

## Lo que ya sabemos hacer

- Descargar un mapa temático oficial y leer su ficha: campos, unidades, fechas.
- Distinguir la fecha de las imágenes de la fecha de publicación y de la del fichero.
- Encontrar la tesela del mapa que hay bajo nuestro sitio y, por su tamaño, juzgar con qué detalle conoce el mapa ese sitio.
- Reparar la geometría incorrecta con `Fix geometries` antes de una intersección.
- Cortar una zona por un mapa ajeno y comprobar las superficies con la suma.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| la carpeta `mfe_principadodeasturias/` (capa `MFE_12`, ficha `.xlsx`) y el archivo `mfe_principadodeasturias.zip`, si el navegador no lo descomprimió solo | `bustantigo/data/mfe25_<date>/` |
| `effis_294223_by_mfe25.gpkg`: la zona quemada por teselas del MFE25, campos `id`, `Poligon`, `DesTipEstr`, `Superficie`, `FormArbust`, `FCCARB`, `FCCMAT`, `FCCHER`, `FCCTOT`, `HMMAT`, `area_ell_ha` | `bustantigo/work/` |
| el proyecto con las capas `MFE_12` y `effis_294223_by_mfe25` | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo: QGIS Documentation. User Manual, Processing algorithms: Vector geometry → Fix geometries; Vector overlay → Intersection. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> — consultado el 5 de diciembre de 2026.

1. MITECO. Mapa Forestal de España a escala 1:25.000 (MFE25). <https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/mapa-forestal-espana/mfe_25.html> — consultado el 5 de diciembre de 2026.
2. MITECO. Mapa Forestal de España. Máxima actualidad: diccionario de datos (`MaximaActualidadMFE25_50_Dic2021_dd.xlsx`, en el archivo con el mapa), hojas `Dicc_datos`, `TIPESTR25`, `Publicación`; tesela mínima: MITECO, Metodología del MFE25: <https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/mapa-forestal-espana/metodologia-mfe-25-.html> — consultado el 5 de diciembre de 2026.
3. MITECO. MFE25, base cartográfica IFN4. Principado de Asturias (página de descarga, condiciones de uso). <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> — consultado el 5 de diciembre de 2026.
4. IDEE, catálogo de metadatos. Mapa Forestal de España 1:25.000 (MFE25), Base Cartográfica del Cuarto Inventario Forestal Nacional (IFN4): fuentes por comunidades autónomas, licencia. <https://www.idee.es/csw-codsi-idee/srv/api/records/ac11b891-6c6c-4458-b89c-2b73f593d019> — consultado el 5 de diciembre de 2026.
5. Instituto Geográfico Nacional. PNOA, ortofotos por años (WMS «PNOA histórico»), <https://www.ign.es/wms/pnoa-historico> — consultado sobre la zona quemada el 3 de diciembre de 2026.
6. QGIS Documentation. Vector geometry → Fix geometries (Repair method: Linework, Structure). <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> — consultado el 5 de diciembre de 2026.
7. Copernicus Land Monitoring Service. CORINE Land Cover (Minimum Mapping Unit 25 ha). <https://land.copernicus.eu/en/products/corine-land-cover> — consultado el 5 de diciembre de 2026.
