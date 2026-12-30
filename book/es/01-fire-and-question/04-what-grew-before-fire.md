---
title: "1.4 Qué crecía en la ladera antes del fuego"
---

> **Ruta de la investigación.** Etapa 1 de 8: el lugar y la pregunta. Tenemos el contorno y los límites. Hoy miramos qué crecía en la ladera según el mapa forestal oficial. Es el estado de partida de la ladera y el límite del terreno desarbolado, dentro del cual haremos toda la comparación.

## Dónde estamos

Tenemos el perímetro de la zona quemada del 6 de abril de 2026, `work/effis_294223.gpkg`, 700,18 ha, y sabemos que está en dos concejos, Allande y Tineo. Nuestra pregunta principal es qué hacen los incendios recurrentes con la ladera: si vuelve el matorral, si se queda el pasto o si se abre el suelo desnudo. Cada parte de esta pregunta es una comparación: solo se puede decir «ha vuelto» si se sabe qué había antes. La pregunta de la lección: ¿qué crecía en la ladera antes de los incendios según el mapa forestal oficial, y con qué detalle conoce ese mapa nuestra ladera?

## Qué tendremos al final

- El mapa forestal oficial de Asturias, descargado en nuestro proyecto con fecha: `data/mfe25_<date>/mfe_principadodeasturias/MFE_12.shp`.
- La zona quemada cortada por las teselas de ese mapa, con la superficie de cada trozo: `work/effis_294223_by_mfe25.gpkg`.
- La respuesta: qué dice el mapa oficial de la ladera (tipo de vegetación, proporciones de matorral, hierba y suelo sin vegetación), con imágenes de qué año y con qué detalle.
- Saber leer un mapa temático ajeno como un ingeniero, por su ficha, su fecha y el tamaño de sus teselas, y reparar las geometrías no válidas antes de una intersección.

## Investigación

**Para qué lo necesita el proyecto.** Nuestras tres preguntas sobre la ladera tienen la misma forma: cuánto matorral, cuánta hierba y cuánto suelo desnudo hay después de los incendios comparado con lo que había antes. Por tanto, lo primero que necesitamos es un punto de partida: qué crecía en la ladera antes de la serie de incendios. Y lo primero que hace un investigador es mirar qué sabe ya de esto el Estado.

**Qué se sabe.** La vegetación de toda España la describe el mapa forestal oficial, el **Mapa Forestal de España** (MFE). Lo mantiene el Ministerio para la Transición Ecológica y el Reto Demográfico (MITECO); es la base del Inventario Forestal Nacional (IFN). La generación actual del mapa es el **MFE25**, a escala 1:25 000 [1].

Se hace así. Un fotointérprete mira la ortofoto del PNOA, las fotografías aéreas de España, y divide el terreno en zonas de vegetación homogénea. Después, parte de esas zonas se comprueban en campo [1]. Cada zona se llama **tesela**. La tesela más pequeña es, por regla general, de 1 hectárea; para algunos tipos de cubierta hay excepciones [2]. No hay tesela más grande: si en decenas de kilómetros cuadrados el intérprete ve el mismo tipo de vegetación, puede ser una sola tesela. Para cada tesela anota el **tipo** de vegetación (*tipo estructural*): bosque, matorral, prado, pastizal, roquedo; y las **fracciones de cabida cubierta** (FCC): qué parte del suelo, vista desde arriba, cubren los árboles, el matorral y la hierba, en porcentaje [2].

De aquí salen enseguida dos cosas. **La fecha del mapa es la fecha de las imágenes**, no la de publicación ni la del fichero: el mapa muestra el terreno tal como era en la ortofoto. **El detalle del mapa es el tamaño de la tesela**: todo lo que hay dentro de una tesela es igual para el mapa.

**Qué opciones hay.**

1. **El mapa forestal MFE25.** Sus campos describen justo lo que preguntamos: las proporciones de matorral, de hierba y de vegetación en general, y la altura del matorral. Pero tiene una sola fecha.
2. **El SIOSE**, la base oficial de ocupación del suelo de España. Está hecha a la misma escala, 1:25 000, para los años 2005, 2009, 2011 y 2014, con una unidad mínima de 0,5–2 ha, y después la sustituyó una base nueva de alta resolución, el SIOSE AR [8]. Varias fechas: una tentación. Pero comparar ediciones hechas de formas distintas es medir a la vez el cambio de método y el cambio del terreno. Por la misma razón, tomamos una sola historia de incendios, hecha con un mismo método para todos los años, y no la pegamos a partir de bases distintas.
3. **CORINE Land Cover**, el mapa europeo de cobertura del suelo. Su unidad mínima es de 25 ha [7]: para una sola ladera es demasiado grosero.
4. **Nuestras propias mediciones**: la altura de la vegetación con escaneo láser e imágenes de satélite. Es el camino principal de nuestra investigación, pero para él hacen falta métodos que todavía no conocemos.

**Nuestra elección y por qué.** De momento cogemos el MFE25. Es un mapa oficial precisamente de vegetación, con las magnitudes que necesitamos y con palabras claras para ellas: así sabremos cómo llama y cómo mide el Estado el matorral, el pastizal y el suelo sin vegetación. Lo cogemos como punto de partida, sabiendo de antemano que su única fecha y el tamaño de la tesela limitarán lo que puede decirnos. El SIOSE no lo hemos comprobado en nuestra ladera; si hace falta, se puede hacer más adelante.

**Qué nos puede engañar y cómo nos daremos cuenta.**

- **Tres fechas.** El mapa tiene una fecha de las imágenes, una de publicación y una del fichero. Confundirlas es atribuir la vegetación a un año equivocado. Comprobación: buscamos en la ficha y en el catálogo de metadatos con qué imágenes se hizo el mapa.
- **Una media en lugar de una medición.** Si la ladera está dentro de una tesela grande, sus números son una media de toda la tesela, no de la ladera. Comprobación: medimos la superficie de la tesela y la comparamos con la zona quemada.
- **Ceros que no significan «no crece nada».** Las fracciones de cabida cubierta solo se anotan en terrenos forestales y de matorral. En las teselas agrícolas, por ejemplo los prados `Prados`, todos los campos FCC valen cero: sencillamente no se describieron [2]. Comprobación: leemos a qué uso está asignada la tesela antes de calcular el «suelo desnudo».
- **Las unidades.** El mapa da la altura del matorral en decímetros. Comprobación: la ficha.
- **La superficie plana.** La superficie de la tesela que viene en la tabla está calculada en el plano del sistema de la capa. Comprobación: medimos sobre el elipsoide, como siempre.
- **Geometrías no válidas.** En un mapa grande dibujado por personas hay polígonos con errores, y la intersección se detiene en ellos. Comprobación y remedio: la herramienta `Fix geometries` antes de la intersección.
- **Astillas en la junta** entre el perímetro de EFFIS y los límites de las teselas, dibujados por personas distintas con imágenes distintas. Comprobación: la suma de los trozos es igual a la zona quemada entera.

## Cómo se hace

### Paso 1. Descargamos el mapa y leemos la ficha

**Para qué.** Tener nuestra propia copia del mapa, con fecha, y saber qué significan sus campos y qué momento muestra, antes de sacar conclusiones de él.

**Data**

- Página del MITECO «MFE25, base cartográfica IFN4. Principado de Asturias»: <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> [3]
- Fichero: «Archivo Shapefile del MFE25, base cartográfica IFN4. Principado de Asturias»; en la página pone 84,8 MB; se descarga el archivo `mfe_principadodeasturias.zip`.
- Condiciones: se puede usar de forma libre y gratuita, citando al ministerio como autor y propietario de los datos con la leyenda «© Ministerio para la Transición Ecológica y el Reto Demográfico» [3]. En el catálogo de metadatos, este mapa tiene licencia CC BY 4.0 [4].

1. Abrimos la página del MITECO y pulsamos el enlace «Archivo Shapefile…». El navegador descarga el fichero.
2. Dentro de `bustantigo/data/` creamos la carpeta `mfe25_<date>`, donde en lugar de `<date>` va la fecha de hoy, por ejemplo `mfe25_2026-12-05`. Dejamos ahí el archivo y lo descomprimimos en el mismo sitio: en macOS, doble clic en el archivo en Finder. Windows: botón derecho en el archivo → `Extract All…`. Linux: botón derecho → `Extract Here`.

Si lo has descargado con Safari, puede que haya descomprimido él mismo el archivo en la carpeta `Downloads`. En ese caso movemos a `mfe25_<date>` la carpeta `mfe_principadodeasturias` entera.

**Comprobación.** En la carpeta `mfe25_<date>/mfe_principadodeasturias/` hay nueve ficheros, que a nosotros nos ocupan 292 MB en total: la capa `MFE_12` con las extensiones `.shp`, `.shx`, `.dbf`, `.prj`, `.CPG`, `.sbn`, `.sbx`, `.shp.xml` y la tabla `MaximaActualidadMFE25_50_Dic2021_dd.xlsx`.

La tabla `.xlsx` es la ficha de los datos, como el `readme.txt` de la base de EFFIS. La abrimos con cualquier programa de hojas de cálculo: Numbers o Excel en macOS, Excel en Windows, LibreOffice Calc en los tres sistemas. Lo principal para nosotros:

- hoja `Metadatos`: el fichero se montó en diciembre de 2021 como «Mapa Forestal de España. Máxima actualidad»: el mapa más reciente que hay para cada provincia;
- hoja `Publicación`: para el Principado de Asturias, el mapa más reciente es el MFE25, publicado en **2012**;
- hoja `Dicc_datos`: qué significa cada campo;
- hoja `TIPESTR25`: la lista de tipos de vegetación con sus definiciones.

Con qué imágenes se hizo el mapa de Asturias, la ficha no lo dice. Está en el catálogo oficial de metadatos de España: para el Principado de Asturias, ortofotos del PNOA de **2006–2007** [4]. Sobre nuestra ladera, de esos dos años solo hay imágenes del PNOA de 2006: se ve en el servicio de ortofotos históricas del IGN [5].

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
| `UsoIFN` | a qué uso está asignada la tesela: forestal, monte desarbolado con matorral, agrícola y otros |
| `Superficie` | superficie de la tesela en hectáreas, calculada en el plano del sistema de la capa |
| `FormArbust` | qué matorral es |
| `FCCARB` | proporción del suelo bajo las copas de los árboles, % |
| `FCCMAT` | proporción del suelo bajo matorral que no está bajo los árboles, % |
| `FCCHER` | proporción del suelo bajo hierba, % |
| `FCCTOT` | proporción del suelo forestal bajo vegetación en general: árboles, matorral e hierba juntos, % |
| `HMMAT` | altura media del matorral, en **decímetros** |

De `FCCTOT` sale un número más, el más importante para la pregunta del suelo desnudo: `100 − FCCTOT`, la proporción del suelo que ninguna vegetación cubre desde arriba: roca, suelo desnudo. Pero solo donde `FCCTOT` está anotado, es decir, en terrenos forestales y de matorral.

### Paso 2. Abrimos el mapa y leemos la tesela bajo la zona quemada

**Para qué.** Saber qué dice el mapa de nuestra ladera.

1. Abrimos el proyecto `bustantigo.qgz`.
2. Menú `Layer` → `Add Layer` → `Add Vector Layer…`
3. En el campo `Source` pulsamos `…` y elegimos el fichero `MFE_12.shp` de la carpeta `data/mfe25_<date>/mfe_principadodeasturias/`. Pulsamos `Add` y después `Close`.

En el proyecto ha aparecido la capa `MFE_12`. Su sistema de coordenadas es `EPSG:25830`, el huso UTM 30, como el de los límites de concejos. QGIS lo ha leído del fichero `.prj` y superpone la capa con el proyecto al vuelo.

**Comprobación.** Botón derecho en la capa `MFE_12` → `Show Feature Count`: 33 726 teselas para toda Asturias.

Las teselas lo tapan todo con rellenos de colores. Arrastramos con el ratón la capa `effis_294223`, en el panel `Layers`, por encima de la capa `MFE_12` para ver la zona quemada.

1. En el panel `Layers` seleccionamos la capa `MFE_12`.
2. Activamos la herramienta `Identify Features` y hacemos clic en el centro de la zona quemada.
3. En el panel `Identify Results` leemos los campos de la tesela.

![Panel Identify Results de la tesela 260372 bajo la zona quemada, desplazado dos veces. A la izquierda: Poligon 260372, Superficie 17651.08…, DesTipEstr Arbustedos, y en el apartado (Derived), la superficie sobre el elipsoide, 17627 ha. A la derecha: FCCMAT 65, HMMAT 12, FCCHER 20, FCCTOT 85. Datos © Ministerio para la Transición Ecológica y el Reto Demográfico.](../../images/ch01-04-identify-tesela.jpg)

A nosotros, bajo el centro de la zona quemada nos sale la tesela `260372`:

| Campo | Valor | Qué significa |
|---|---|---|
| `DesTipEstr` | `Arbustedos` | matorral |
| `UsoIFN` | `Monte desarbolado. Matorral` | terreno sin árboles cubierto de matorral |
| `FormArbust` | `Tojares mixtos (incluyendo tojo-brezales, …)` | tojo mezclado con brezo y otros matorrales |
| `FCCARB` | 0 | no hay árboles |
| `FCCMAT` | 65 | el matorral cubre el 65 % del suelo |
| `FCCHER` | 20 | la hierba, el 20 % |
| `FCCTOT` | 85 | la vegetación en conjunto, el 85 %; por tanto, el 15 % del suelo está sin vegetación |
| `HMMAT` | 12 | altura del matorral: 12 dm, es decir, 1,2 m |
| `Superficie` | 17651.08… | superficie de la tesela: **17 651 hectáreas** |

La última fila es la principal. Toda nuestra zona quemada son 700 hectáreas, y la tesela en la que está, más de diecisiete mil.

### Paso 3. Miramos la tesela entera y la medimos

**Para qué.** Comprobar si es una medición de nuestra ladera o una media de un territorio grande.

1. En el panel `Layers` seleccionamos la capa `MFE_12`. Menú `Edit` → `Select` → `Select Features by Expression…`
2. En el cuadro de la izquierda escribimos:

```
"Poligon" = 260372
```

3. Pulsamos `Select Features` y después `Close`.
4. Menú `View` → `Zoom to Selection`. Con teclas: macOS, `Cmd+J`; Windows y Linux, `Ctrl+J`.

Fijémonos: el número de la zona quemada en la base de EFFIS lo escribimos entre comillas simples, `'294223'`, porque allí todos los campos eran texto. Aquí `260372` va sin comillas: el campo `Poligon` es un número. Lo comprobamos: botón derecho en la capa → `Properties…` → pestaña `Fields`; en la columna `Type`, `Poligon` tiene `Integer64`, un número entero.

![La tesela 260372 seleccionada (amarilla) entera y la zona quemada 294223 (verde) dentro de ella. Datos © Ministerio para la Transición Ecológica y el Reto Demográfico; perímetro © European Union, EFFIS.](../../images/ch01-04-tesela-selected.jpg)

**Comprobación.** Hay una tesela seleccionada. Se extiende a lo largo de decenas de kilómetros, y nuestra zona quemada es una mancha pequeña dentro de ella.

Ahora la medimos igual que todo lo demás: sobre el elipsoide. Activamos `Identify Features`, hacemos clic en la tesela seleccionada y desplegamos en `Identify Results` el apartado `(Derived)`. En la línea `Area (Ellipsoidal)` a nosotros nos sale 17 627 ha. Dividimos: `17627 / 700.18 = 25.2`. La tesela es veinticinco veces mayor que la zona quemada.

Quitamos la selección: menú `Edit` → `Select` → `Deselect Features from All Layers`.

### Paso 4. Reparamos la geometría del mapa

**Para qué.** Preparar el mapa para la intersección: si no, `Intersection` se detendrá con un error.

Qué es una **geometría no válida**. Un polígono tiene reglas: el borde no se cruza consigo mismo, un hueco está dentro del borde exterior, etc. Imaginemos un perímetro dibujado como un ocho: ¿dónde está el «dentro» de esa figura? Su superficie no está definida, y no hay nada con lo que intersecarla. Cuántas teselas así hay en nuestro mapa lo dice la herramienta `Check validity`. Menú `Processing` → `Toolbox`; en el campo de búsqueda del panel `Processing Toolbox` escribimos `validity` y, en el grupo `Vector geometry`, abrimos con doble clic `Check validity`. `Input layer`: `MFE_12`. `Method`: `GEOS`. Lo demás no lo tocamos: las tres capas de salida quedan como temporales. `Run` y luego `Close`. En el panel `Layers` han aparecido tres capas; botón derecho sobre la capa `Invalid output` → `Show Feature Count`: `[15]`. Hay 15 teselas no válidas entre 33 726. Botón derecho sobre `Invalid output` → `Zoom to Layer(s)`: ninguna está sobre nuestra zona quemada. Pero `Intersection` revisa por defecto toda la capa y se detiene en el primer error, esté donde esté. Las tres capas de la comprobación ya no hacen falta: las quitamos con botón derecho → `Remove Layer…`.

El orden correcto de trabajo: primero reparar la geometría, después intersecar. Para eso QGIS tiene la herramienta `Fix geometries` [6].

1. Menú `Processing` → `Toolbox`. Con teclas: macOS, `Cmd+Alt+T`; Windows y Linux, `Ctrl+Alt+T`.
2. En el campo de búsqueda de la parte superior del panel `Processing Toolbox` escribimos `fix`. En el grupo `Vector geometry` abrimos con doble clic `Fix geometries`.
3. `Input layer`: `MFE_12 [EPSG:25830]`.
4. `Repair method`: dejamos `Structure`. Este método repara primero cada anillo del polígono y después reúne los bordes exteriores y resta los huecos [6]: para teselas de un mapa, que tienen un borde exterior y huecos, es lo que necesitamos.
5. `Fixed geometries`: dejamos `[Create temporary layer]`.
6. `Run`. A nosotros nos ha tardado unos 16 segundos. Después, `Close`.

La ayuda de la derecha de la ventana de la herramienta dice que las geometrías válidas las devuelve sin cambios: solo repara las no válidas.

![Ventana Fix geometries: Input layer, MFE_12; Repair method, Structure; Fixed geometries, capa temporal](../../images/ch01-04-fix-geometries.jpg)

Por qué una capa temporal. El mapa reparado es un paso intermedio: solo lo necesitamos para la intersección. Una capa temporal vive mientras QGIS está abierto y no ocupa espacio en el disco. Y el fichero original de `data/` se queda tal como lo descargamos.

**Comprobación.** En el proyecto ha aparecido la capa `Fixed geometries`. `Show Feature Count`: 33 726: las mismas teselas que había, no se ha perdido ninguna.

### Paso 5. Cortamos la zona quemada por las teselas

**Para qué.** Saber qué parte de la zona quemada está en cada tesela, sin perder sus campos.

Es la misma herramienta con la que cortamos la zona quemada por los límites de los concejos, solo que en lugar de concejos, teselas.

1. En el campo de búsqueda de `Processing Toolbox` escribimos `intersection`. En el grupo `Vector overlay` abrimos con doble clic `Intersection`.
2. `Input layer`: `effis_294223 [EPSG:32629]`: lo que cortamos.
3. `Overlay layer`: `Fixed geometries [EPSG:25830]`: con lo que cortamos. Precisamente la capa reparada, no `MFE_12`.
4. `Input fields to keep`: pulsamos `…`, marcamos solo `id`, `OK`.
5. `Overlay fields to keep`: pulsamos `…`, marcamos `Poligon`, `DesTipEstr`, `UsoIFN`, `Superficie`, `FormArbust`, `FCCARB`, `FCCMAT`, `FCCHER`, `FCCTOT`, `HMMAT`, `OK`.
6. `Intersection` es el nombre del fichero de salida: pulsamos `…` → `Save to File…`, carpeta `work/`, nombre `effis_294223_by_mfe25.gpkg`.
7. `Run`. Cuando en la parte inferior de la ventana aparezca el mensaje de que ha terminado, `Close`.

![Ventana Intersection: Input layer, effis_294223; Overlay layer, Fixed geometries; de la zona quemada, el campo id; del mapa, los campos de la tesela; salida, work/effis_294223_by_mfe25.gpkg](../../images/ch01-04-intersection.jpg)

El campo `Superficie` lo cogemos a propósito. Es la superficie de **la tesela entera**, no del trozo. Después de la intersección estará al lado de la superficie del trozo, y veremos enseguida qué parte de la tesela ocupa la zona quemada. Recordemos: es un valor viejo, copiado tal cual en el trozo; no se convierte en la superficie del trozo.

**Comprobación.** En el proyecto ha aparecido la capa `effis_294223_by_mfe25`. `Show Feature Count`: `[6]`. `Properties…` → `Information`: `EPSG:32629`; el resultado está en el sistema de la zona quemada, porque la zona quemada era la capa de entrada.

### Paso 6. Calculamos las superficies de los trozos y comprobamos con la suma

**Para qué.** Tener la respuesta en hectáreas y asegurarnos de que al cortar no se ha perdido nada.

Primero revisamos los ajustes del proyecto: menú `Project` → `Properties…` → pestaña `General` → apartado `Measurements`. Tiene que poner `Ellipsoid`: `WGS 84`; `Units for area measurement`: `Hectares`. `OK`.

1. Botón derecho en la capa `effis_294223_by_mfe25` → `Open Attribute Table`.
2. Activamos la edición: menú `Layer` → `Toggle Editing`.
3. En la barra de la tabla pulsamos `Open Field Calculator` (el icono del ábaco).
4. Está marcado `Create a new field`. `Output field name`: `area_ell_ha`. `Output field type`: `Decimal number (real)`. En el cuadro de la expresión escribimos:

```
$area
```

`$area` es la superficie del objeto sobre el elipsoide, en hectáreas, como está elegido en los ajustes del proyecto. Pulsamos `OK`.

5. Guardamos: menú `Layer` → `Toggle Editing` → `Save`.
6. Hacemos clic en el encabezado de la columna `area_ell_ha` hasta que el trozo más grande quede arriba.

**Data**

- trozos: `work/effis_294223_by_mfe25.gpkg`, 6 objetos, EPSG:32629;
- elipsoide: WGS 84;
- zona quemada entera: 700,18 ha.

**Comprobación.** A nosotros nos ha salido:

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

Sumamos a mano: `691.98 + 8.06 + 0.07 + 0.05 + 0.01 + 0.01 = 700.18`. Exactamente la superficie de la zona quemada entera: al cortar no se ha perdido nada.

Miramos los trozos `Prados` de la tabla: tienen ceros en todos los campos FCC, y en `UsoIFN`, `Agrícola`. No es suelo desnudo: en las teselas agrícolas, sencillamente, no se anotaron las fracciones de cabida cubierta.

### Paso 7. Lo anotamos

**Para qué.** Para saber dentro de un mes de dónde salen los números, qué momento describen y qué significan.

En `log.txt` añadimos:

```
## What grew before the fires — <today's date>
- MFE25 Asturias (MITECO), mfe_principadodeasturias.zip downloaded <date>, data/mfe25_<date>/
- layer MFE_12: 33726 teselas, EPSG:25830; orthophotos PNOA 2006-2007 (over the slope: 2006), published 2012, file Dec 2021
- 15 invalid geometries in MFE_12 -> Fix geometries (Structure), temporary layer
- Intersection effis_294223 x MFE25: work/effis_294223_by_mfe25.gpkg, EPSG:32629, 6 pieces
- Arbustedos (tesela 260372): 691.98 ha (98.8 %) | Bosque 8.11 ha | Prados 0.09 ha | sum 700.18 ha
- tesela 260372: 17627 ha on the ellipsoid, 25 times the burn
- tesela 260372: tojo-brezal, shrub 65 %, grass 20 %, no vegetation 15 %, shrub height 1.2 m (averages for the whole tesela)
```

En lugar de `<date>` y `<today's date>` ponemos nuestras fechas.

La capa `Fixed geometries` ya no hace falta: botón derecho → `Remove Layer…`.

Guardamos el proyecto: menú `Project` → `Save` (macOS, `Cmd+S`; Windows y Linux, `Ctrl+S`).

## Qué ha salido y qué significa

**Qué dice el mapa.** Antes de la serie de incendios, la ladera era matorral: tojo con brezo de alrededor de 1,2 m de altura. El matorral cubría unos dos tercios del suelo (65 %), la hierba, una quinta parte (20 %), y el 15 % del suelo estaba sin vegetación. Bosque, solo en el borde: 8 hectáreas en el borde de un robledal vecino. Es el primer punto de partida, el oficial, para las tres preguntas: cuánto matorral, cuánta hierba y cuánto suelo desnudo había en la ladera antes de la serie de incendios.

**Qué no puede decir el mapa.** Aquí hay dos límites, y ahora los vemos con nuestros propios ojos.

- **El tiempo.** El mapa muestra la ladera según las imágenes de 2006. Después, la ladera ardió, y no una vez: el incendio de 2017, que tapaba casi la mitad de nuestra zona quemada, ya lo vimos en la base de EFFIS. El mapa es el «antes de la serie de incendios», pero no el «justo antes del incendio de 2026».
- **El detalle.** Toda la zona quemada está dentro de una sola tesela, 25 veces mayor que ella. Los números 65, 20 y 15 son la estimación del intérprete para toda esa tesela enorme, no una medición de nuestra ladera. Dónde era más denso el matorral de la ladera y dónde más claro, el mapa no lo sabe. Y tampoco puede mostrar cómo cambió la ladera después de cada incendio.

**Qué se deduce.** El mapa oficial nos da las palabras (cómo llamar al matorral, al pastizal, al suelo sin vegetación) y un punto de partida aproximado. Con él no se puede responder a nuestras preguntas. Por eso, a partir de ahora mediremos nosotros mismos: la altura de la vegetación, con el escaneo láser desde avión; la hierba y el suelo desnudo, con imágenes de satélite. Esa es precisamente la razón por la que nuestra investigación hace falta: nadie tiene datos que respondan a estas preguntas para la ladera.

Y la capa `MFE_12` todavía nos servirá: según la ruta de la investigación, mostrará dónde está, en Allande y Tineo, el terreno desarbolado (matorral, pastizales, roquedo) en el que buscaremos los sitios para comparar.

## Tres preguntas

1. ¿Por qué los números del 65 % de matorral y el 20 % de hierba no se pueden tomar como una medición de nuestra ladera?

   :::{dropdown} Respuesta
   Son la estimación del intérprete para toda la tesela 260372, que es 25 veces mayor que la zona quemada: 17 627 ha sobre el elipsoide. Dentro de la tesela el mapa no distingue nada: no sabe dónde era más denso el matorral y dónde más claro. Es una media de un territorio enorme.
   :::

2. ¿Por qué hemos elegido el MFE25, si el SIOSE tiene varias fechas?

   :::{dropdown} Respuesta
   Los campos del MFE25 describen justo lo que preguntamos: las proporciones de matorral, de hierba y de vegetación, y la altura del matorral. Las varias fechas del SIOSE son tentadoras, pero sus ediciones están hechas de formas distintas, y comparar ediciones mediría a la vez el cambio de método y el cambio del terreno. Una sola fecha oficial, con sus límites dichos con honestidad, es mejor que una serie en la que no se puede separar una cosa de la otra.
   :::

3. ¿Para qué hemos reparado la geometría de todo el mapa si ninguna tesela no válida toca la zona quemada, y por qué la capa reparada es temporal?

   :::{dropdown} Respuesta
   `Intersection` revisa por defecto toda la capa y se detiene en la primera geometría no válida, esté donde esté. La capa reparada es un paso intermedio que solo hace falta para la intersección: el original se queda en `data/` sin cambios, el resultado de la intersección se guarda en `work/`, y lo intermedio no ocupa espacio en el disco.
   :::

## Por qué podemos fiarnos

- **Los datos.** El mapa es oficial, de la fuente original; la copia con fecha está en nuestra carpeta `data/` sin cambios. Qué significan los campos y qué momento muestra el mapa lo hemos sacado de su ficha y del catálogo de metadatos, no lo hemos adivinado.
- **La suma.** Los trozos suman exactamente la superficie de la zona quemada entera.
- **La geometría.** Las teselas no válidas están reparadas, y hay las mismas que había; ninguna de las 15 no válidas toca la zona quemada.
- **Qué no está comprobado.** No sabemos hasta qué punto acertó el intérprete al estimar las fracciones de cabida cubierta de nuestra ladera: el mapa no da la precisión de cada tesela. Y es una estimación con imágenes de 2006, no una observación de la ladera hoy. Estos números los comprobaremos con nuestras propias mediciones: el escaneo láser y las imágenes.

## Dato curioso

Cada tesela del MFE25 tiene un campo más, `ModeloComb`, el **modelo de combustible**: cómo avanzará el fuego por esa vegetación. Los modelos proceden del sistema de R. C. Rothermel, en la versión adoptada por el ministerio [2]. El modelo 5, en el diccionario de datos, es matorral verde denso de menos de un metro. Nuestra tesela 260372 tiene anotado `Parecido al modelo 5 pero con especies más inflamables o con restos de podasy pl de mayor talla`: parecido al modelo 5, pero con especies que arden con más facilidad, o con restos de poda y plantas más altas. Así que ya con las imágenes de 2006 el mapa del Estado describía esta ladera como un matorral que arde con especial facilidad.

## Trucos de programador

- **Primero la ficha, después los datos.** La tabla con la descripción de los campos responde a preguntas que, si no, habría que adivinar: en qué unidades está `HMMAT`, qué entra en `FCCTOT` y en qué terrenos se anota.
- **Los datos tienen tres fechas.** La fecha de las imágenes, la de publicación y la del fichero. Para la investigación importa la fecha de las imágenes: el momento que muestran los datos.
- **Mira el tamaño de la tesela.** Un campo de superficie (`Superficie`, `AREA_HA`, `st_area_shape_`) al lado de tu resultado te dice enseguida si es una medición de tu sitio o una media de un territorio grande.
- **Un cero no siempre es cero.** Antes de calcular, comprueba si el cero significa «no hay nada» o «no se describió».
- **Primero `Fix geometries`, después la intersección.** Un mapa ajeno se repara siempre antes de intersecarlo: es rápido, y si no, un error de geometría en cualquier rincón del mapa detendrá el trabajo.
- **Lo intermedio, a una capa temporal.** Los originales están en `data/` sin cambios, los resultados en `work/`, y todo lo que solo hace falta para un paso, en capas temporales.

## Términos nuevos

| Término | Qué es |
|---|---|
| MFE, MFE25 | Mapa Forestal de España: el mapa forestal oficial de España; el MFE25 es su generación a escala 1:25 000 |
| IFN | Inventario Forestal Nacional de España; el MFE es su base |
| SIOSE | Sistema de Información sobre Ocupación del Suelo de España: la base oficial de ocupación del suelo de España |
| Tesela | zona del mapa con vegetación homogénea; la más pequeña es, por regla general, de 1 ha |
| Fotointerpretación | dibujo de un mapa a partir de fotografías aéreas a ojo de un especialista, con comprobación en campo de una muestra |
| Tipo estructural (`DesTipEstr`) | tipo de vegetación de la tesela: bosque, matorral, prado, pastizal, roquedo… |
| Fracción de cabida cubierta (FCC) | proporción del suelo cubierta por la vegetación vista desde arriba, en porcentaje |
| Invalid geometry, geometría no válida | polígono que incumple las reglas: el borde se cruza consigo mismo, un hueco está fuera, etc. |
| Fix geometries | herramienta de QGIS que repara las geometrías no válidas |
| Temporary layer, capa temporal | capa que solo vive en QGIS abierto y no se escribe en el disco |
| Zoom to Selection | mostrar en el mapa enteros los objetos seleccionados |

## Errores posibles

**`Intersection` se detiene con el mensaje «Feature (1738) from “MFE_12” has invalid geometry. Please fix the geometry or change the “Invalid features filtering” option…».** En `Overlay layer` está elegida la capa original `MFE_12`, no la reparada. Haz el paso 4 y elige `Fixed geometries`.

**Después de `Zoom to Selection` el mapa no se ha movido.** No hay nada seleccionado: la expresión ha elegido 0 objetos. Comprueba el número de la tesela y que en el panel `Layers` está seleccionada la capa `MFE_12`.

**`Identify Results` muestra los campos de la zona quemada y no los de la tesela.** En el panel `Layers` está seleccionada la capa `effis_294223`. Selecciona `MFE_12` y vuelve a hacer clic.

**Después de reiniciar QGIS no está la capa `Fixed geometries`.** Así tiene que ser: es una capa temporal. El resultado de la intersección está guardado en `work/`, y si vuelves a necesitar el mapa reparado, el paso 4 lleva medio minuto.

**El matorral mide 12 metros.** El campo `HMMAT` está en decímetros: 12 dm = 1,2 m. Las unidades de cada campo están en la hoja `Dicc_datos` de la ficha.

**A un prado le sale «100 % de suelo desnudo».** En las teselas `Prados`, el campo `FCCTOT` vale cero porque en los terrenos agrícolas no se anotan las fracciones de cabida cubierta. La fórmula `100 − FCCTOT` solo funciona en teselas forestales y de matorral.

**En la carpeta no está `MFE_12.shp`, sino un solo `.zip`.** El archivo no está descomprimido. Descomprímelo en la misma carpeta (paso 1).

## Pruébalo con tus datos

El MFE25 existe para toda España: en la misma página del MITECO elige tu comunidad autónoma. Busca la tesela que hay bajo tu zona, mira su tipo, su uso, sus fracciones de cabida cubierta y su superficie sobre el elipsoide, y después busca en el catálogo de metadatos con imágenes de qué año se hizo el mapa de tu provincia. Fuera de España, busca el mapa forestal nacional o un mapa de vegetación; para toda Europa está CORINE Land Cover, pero su unidad mínima es de 25 ha [7], y para una sola ladera es todavía más grosero.

## Tres ejercicios

1. ¿Qué bosque entra en el borde de la zona quemada? Haz clic con la herramienta `Identify Features` en el trozo `Bosque` de 8 ha de la capa `MFE_12` (tesela 271236) y lee los campos `FormArbol`, `Especie1`, `Especie2` y `FCCARB`.

   :::{dropdown} Respuesta
   Es un robledal: `FormArbol`, `Robledales de Q. robur y/o Q. petraea`; la especie principal, el roble común (`Quercus robur`); la segunda, el haya (`Fagus sylvatica`). Las copas cubren el 80 % del suelo. Según EFFIS, el fuego de 2026 entró en su borde solo 8 hectáreas.
   :::

2. (Sobre la superficie sobre el elipsoide y en el plano.) En el campo `Superficie` de la tesela 260372 pone 17 651 ha, y sobre el elipsoide nos han salido 17 627 ha. ¿De dónde sale una diferencia de 24 hectáreas?

   :::{dropdown} Respuesta
   `Superficie` está calculada en el plano del sistema de la capa, `EPSG:25830`, es decir, en el huso UTM 30, y nuestra tesela está al oeste de 6° W, más allá del borde de ese huso, donde la proyección deforma más las superficies. La superficie sobre el elipsoide no depende del huso; por eso es la que usamos.
   :::

3. (Sobre la intersección de capas.) El mapa MFE25 está en el sistema `EPSG:25830`, y la zona quemada, en `EPSG:32629`. ¿En qué sistema ha quedado el resultado de la intersección y por qué?

   :::{dropdown} Respuesta
   En `EPSG:32629`, el sistema de la zona quemada. `Intersection` lleva la `Overlay layer` al sistema de la `Input layer`, y nuestra capa de entrada era la zona quemada. Así todos nuestros resultados se quedan en el sistema del proyecto.
   :::

## Lo que ya sabemos hacer

- Descargar un mapa temático oficial y leer su ficha: campos, unidades, en qué terrenos se anota cada campo, fechas.
- Distinguir la fecha de las imágenes de la fecha de publicación y de la del fichero.
- Encontrar la tesela del mapa que hay bajo nuestro sitio y, por su tamaño, juzgar con qué detalle conoce el mapa ese sitio.
- Reparar las geometrías no válidas con `Fix geometries` antes de una intersección.
- Cortar una zona por un mapa ajeno y comprobar las superficies con la suma.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| la carpeta `mfe_principadodeasturias/` (capa `MFE_12`, ficha `.xlsx`) y el archivo `mfe_principadodeasturias.zip`, si el navegador no lo descomprimió solo | `bustantigo/data/mfe25_<date>/` |
| `effis_294223_by_mfe25.gpkg`: la zona quemada por teselas del MFE25, campos `id`, `Poligon`, `DesTipEstr`, `UsoIFN`, `Superficie`, `FormArbust`, `FCCARB`, `FCCMAT`, `FCCHER`, `FCCTOT`, `HMMAT`, `area_ell_ha` | `bustantigo/work/` |
| el proyecto con las capas `MFE_12` y `effis_294223_by_mfe25` | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo: QGIS Documentation. User Manual, Processing algorithms: Vector geometry → Fix geometries; Vector overlay → Intersection. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> — consultado el 5 de diciembre de 2026.

1. MITECO. Mapa Forestal de España a escala 1:25.000 (MFE25). <https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/mapa-forestal-espana/mfe_25.html> — consultado el 5 de diciembre de 2026.
2. MITECO. Mapa Forestal de España. Máxima actualidad: diccionario de datos (`MaximaActualidadMFE25_50_Dic2021_dd.xlsx`, en el archivo con el mapa), hojas `Dicc_datos` (definiciones de FCC: «de la superficie forestal»), `TIPESTR25`, `Publicación`, `ModeloCombustibles`; tesela mínima: MITECO, Metodología del MFE25: <https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/mapa-forestal-espana/metodologia-mfe-25-.html> — consultado el 5 y el 7 de diciembre de 2026.
3. MITECO. MFE25, base cartográfica IFN4. Principado de Asturias (página de descarga, condiciones de uso). <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html> — consultado el 5 de diciembre de 2026.
4. IDEE, catálogo de metadatos. Mapa Forestal de España 1:25.000 (MFE25), Base Cartográfica del Cuarto Inventario Forestal Nacional (IFN4): fuentes por comunidades autónomas, licencia. <https://www.idee.es/csw-codsi-idee/srv/api/records/ac11b891-6c6c-4458-b89c-2b73f593d019> — consultado el 5 de diciembre de 2026.
5. Instituto Geográfico Nacional. PNOA, ortofotos por años (WMS «PNOA histórico»), <https://www.ign.es/wms/pnoa-historico> — consultado sobre la zona quemada el 3 de diciembre de 2026.
6. QGIS Documentation. Vector geometry → Fix geometries (Repair method: Linework, Structure). <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html> — consultado el 5 de diciembre de 2026.
7. Copernicus Land Monitoring Service. CORINE Land Cover (Minimum Mapping Unit 25 ha). <https://land.copernicus.eu/en/products/corine-land-cover> — consultado el 5 de diciembre de 2026.
8. Instituto Nacional de Estadística. Proyecto técnico de la Cuenta de los Ecosistemas: ficha SIOSE (ediciones 2005, 2009, 2011, 2014; escala 1:25.000; superficie mínima 0,5, 1 y 2 ha; sustituido por SIOSE AR). <https://ine.es/proyectos/proyecto_CEE_A.pdf> — consultado el 7 de diciembre de 2026.
