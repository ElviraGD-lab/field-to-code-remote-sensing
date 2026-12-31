---
title: "7.4 PlanetScope: primavera y final del verano"
---

> **Ruta de la investigación.** Etapa 7 de 8: calendario de la vegetación. Con el vuelo láser determinamos la altura de la vegetación en cada celda y repartimos las celdas en clases: árboles, matorral y vegetación baja. La altura no permite dividir más esta última clase: la hierba y el suelo desnudo son igual de bajos. En esta lección incorporamos una segunda fuente de datos, las imágenes de satélite, y calculamos con ellas el índice de vegetación NDVI para la primavera y para el final del verano.

## Dónde estamos

Hasta aquí, cada celda del terreno del estudio recibió una clase de altura en las tres fechas del vuelo láser. En el terreno no quemado, casi la mitad de las celdas pertenecen a la clase «vegetación baja», y otra cuarta parte, a la clase «sin puntos de vegetación».

Qué hay en esas celdas, pasto o suelo desnudo, no se puede determinar con el vuelo láser. Y, sin embargo, de eso tratan dos preguntas de nuestra investigación: si después del incendio se queda el pasto y si aumenta la proporción de suelo desnudo.

La pregunta de hoy: **¿qué imágenes hacen falta para distinguir una superficie verde de una que no lo es, y qué es el índice de vegetación NDVI?**

## Para qué sirve a la investigación

Los pastores queman la ladera para que, donde había matorral, crezca hierba para el ganado. Unos años después del incendio caben dos desenlaces. Si donde había matorral crece hierba, la ladera se ha convertido en pasto, como esperaban los pastores. Si allí han quedado piedra y suelo desnudo, la ladera está perdiendo suelo.

Por la altura de la vegetación, estos dos desenlaces no se distinguen. Los distingue la composición espectral de la luz reflejada, es decir, cómo refleja la superficie la luz de distintas longitudes de onda. Eso es lo que vamos a medir.

## Qué tendremos al final

- Siete imágenes PlanetScope con sus máscaras de datos utilizables en la carpeta `data/planet_<date>/`. Cubren seis fechas: la primavera y el final del verano de 2021, 2024 y 2026.
- Seis rasters de NDVI en la malla del estudio, con celda de 2,5 m: `work/ndvi_2021_spring.tif`, `ndvi_2021_summer.tif`, `ndvi_2024_spring.tif`, `ndvi_2024_summer.tif`, `ndvi_2026_spring.tif` y `ndvi_2026_summer.tif`.
- La capa de zonas `work/ndvi_zones_fixed.gpkg`, con dos objetos: todo el terreno del estudio y el terreno no quemado.
- Seis capas `work/zonal_ndvi_<year>_<season>.gpkg` con tablas: el número de celdas con valor y la mediana del NDVI en todo el terreno del estudio y en el terreno no quemado para cada fecha.
- Una tabla de selección: qué día se ha tomado en cada ventana y por qué motivo se han descartado los demás.

Lo que aprendemos a hacer: elegir una imagen con una regla escrita antes de buscar; calcular un índice de vegetación; excluir las nubes con una máscara; llevar un raster a la malla del estudio; ejecutar una misma operación sobre varios rasters mediante procesamiento por lotes.

En esta lección solo medimos. Cada celda recibirá un valor de NDVI, pero todavía no la llamaremos hierba ni suelo desnudo. Para eso hace falta un valor umbral: el valor de NDVI por debajo del cual la superficie se asigna al suelo desnudo, y por encima, a la hierba. El umbral no se puede fijar a capricho. Se determina con áreas de referencia, es decir, con lugares en los que se sabe qué hay sobre el terreno: un camino, una roca, un prado. De eso nos ocuparemos más adelante, y el umbral se apuntará antes de calcular las respuestas a las preguntas de la investigación.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el proyecto deben estar las capas `square_10km`, `land_10km`, `unburnt_land_10km` y `veg_height_2021`.
- El fichero `work/square_10km_wgs84.geojson`: el cuadrado del estudio en coordenadas geográficas.
- Acceso a las imágenes de Planet. La empresa lo da gratis con el programa Education and Research, pero solo a una dirección de correo universitaria y solo para trabajo no comercial [2]. Quien no tenga ese acceso puede seguir la lección con imágenes Sentinel-2: la secuencia de pasos es la misma, con una resolución espacial de 10 m en lugar de 3 m. La búsqueda y la descarga de imágenes Sentinel-2 ya las vimos cuando preparamos las imágenes del incendio.
- Alrededor de 1 GB de espacio libre en el disco.

## Investigación

### Por qué hace falta otro satélite

El mapa del incendio lo construimos con imágenes Sentinel-2. Su resolución espacial es de 10 m: un píxel describe un trozo de terreno de 10 × 10 m, es decir, cien metros cuadrados. La malla del estudio es dieciséis veces más detallada: su celda mide 2,5 × 2,5 m. Las manchas de suelo desnudo de la ladera a menudo miden menos de diez metros de lado a lado. En una imagen Sentinel-2, una mancha así cae en un mismo píxel junto con la hierba y los arbustos que la rodean, y no se puede distinguir.

Por eso, para medir el verdor usamos las imágenes PlanetScope. Su resolución espacial es de unos 3 m, próxima a la celda de nuestra malla, y el mismo lugar se vuelve a fotografiar casi todos los días [3]. PlanetScope no es un solo satélite, sino una constelación de un gran número de satélites pequeños.

Unas imágenes tan detalladas y tan frecuentes tienen sus limitaciones. El producto que vamos a pedir tiene cuatro bandas espectrales, mientras que Sentinel-2 tiene trece. Además, las imágenes de fechas distintas las toman satélites distintos y con distinta altura del Sol, así que una misma superficie puede tener en ellas un brillo algo distinto. Para nuestra tarea, estos datos bastan: necesitamos dos bandas, la roja y la del infrarrojo cercano, y un índice. La diferencia de brillo entre imágenes la tendremos en cuenta más adelante, cuando fijemos los valores umbral por separado para cada imagen.

### Qué es el NDVI

Cuando estudiamos la luz y la reflectancia, examinamos la firma espectral de una hoja verde con la biblioteca espectral del USGS. En el rojo, a 0,665 µm de longitud de onda, la hoja reflejaba 0,099 de la luz incidente: la clorofila absorbe la luz roja más que ninguna otra. En el infrarrojo cercano, a 0,833 µm, la misma hoja reflejaba 0,847: esa radiación la dispersan las células de la hoja. En una hoja viva, la reflectancia en los dos intervalos difiere en ocho veces y media.

En una superficie sin vegetación verde no hay esa diferencia. El suelo desnudo y la piedra reflejan la luz roja y la del infrarrojo cercano casi por igual.

En esa diferencia se basa el índice de vegetación NDVI (Normalized Difference Vegetation Index, índice de vegetación de diferencia normalizada):

NDVI = (NIR − Red) / (NIR + Red)

En la fórmula, `Red` es la reflectancia en la banda roja, y `NIR`, la reflectancia en la banda del infrarrojo cercano. El numerador es la diferencia entre las dos bandas: cuanta más vegetación verde, mayor es. El denominador es la suma de las mismas bandas. A la división entre la suma se la llama normalización. Atenúa el efecto de la iluminación general: la misma hierba refleja una cantidad de luz distinta en una ladera iluminada y en una en sombra, pero la razón entre la diferencia y la suma se mantiene próxima. El valor del NDVI está siempre entre −1 y 1.

Calculemos el NDVI de las superficies cuya reflectancia ya tomamos de la biblioteca espectral del USGS.

| Superficie | Red, 0,665 µm | NIR, 0,833 µm | NIR − Red | NIR + Red | NDVI |
|---|---|---|---|---|---|
| hoja fresca de roble | 0,10 | 0,85 | 0,75 | 0,95 | 0,79 |
| arbusto de chamise | 0,07 | 0,25 | 0,18 | 0,32 | 0,56 |
| hierba seca | 0,23 | 0,31 | 0,08 | 0,54 | 0,15 |
| limo seco (suelo desnudo) | 0,49 | 0,53 | 0,04 | 1,02 | 0,04 |

Comprobemos la primera fila: 0,85 − 0,10 = 0,75; 0,85 + 0,10 = 0,95; 0,75 / 0,95 = 0,79.

De la tabla se siguen tres conclusiones. En primer lugar, la hoja verde y el arbusto vivo tienen un NDVI alto: 0,79 y 0,56. En segundo lugar, la hierba seca lo tiene bajo, 0,15, aunque también es una planta: no tiene clorofila, y refleja la luz roja casi igual que la del infrarrojo cercano. En tercer lugar, el suelo desnudo tiene un NDVI próximo a cero. Por tanto, el NDVI no caracteriza la presencia de plantas en general, sino la cantidad de vegetación verde, fotosintética.

Las muestras de la biblioteca no proceden de nuestra ladera, así que los valores en las imágenes serán otros. La relación entre las superficies se mantendrá.

Por su estructura, la fórmula del NDVI coincide con la del índice de quema NBR: en los dos casos, la diferencia entre dos bandas se divide entre su suma. Cambian las bandas y la tarea. El NBR indica si la vegetación ha ardido. El NDVI indica cuánta vegetación verde hay en el píxel.

### Por qué hacen falta dos imágenes al año

El valor del NDVI describe el estado de la superficie el día de la toma. Un solo día no basta para distinguir la hierba del matorral perennifolio: en primavera los dos están verdes, y sus valores de NDVI son próximos.

La diferencia aparece si se compara un mismo lugar en dos estaciones. La hierba de la ladera amarillea hacia el final del verano, y su NDVI baja. La aulaga y el brezo mantienen el verde todo el año, y su NDVI casi no cambia. El suelo desnudo tiene un NDVI bajo en cualquier estación.

| Qué hay en la celda | NDVI en primavera | NDVI al final del verano |
|---|---|---|
| hierba | alto | bastante más bajo |
| matorral perennifolio | alto | alto |
| suelo desnudo, piedra | bajo | bajo |

Por eso, en el plan de la investigación están escritas dos imágenes al año: una de primavera, de abril a junio, y una de final del verano, de agosto o septiembre [4]. Los años también los fija el plan: son los años de los vuelos láser a partir de 2021, es decir, 2021 y 2024, y 2026, después del incendio. En total salen seis fechas.

### La regla de selección de la imagen

La constelación PlanetScope fotografía la ladera casi todos los días, así que en cada una de las seis ventanas temporales hay decenas de imágenes. Necesitamos una.

Al elegir a ojo aparece un error sistemático conocido en cualquier campo de la ciencia: el investigador, sin darse cuenta, prefiere los datos que concuerdan con lo que espera. Nosotros, por ejemplo, esperamos que la hierba amarillee hacia el final del verano, y de dos imágenes de agosto tenderíamos a elegir aquella en la que la ladera se ve más amarilla. Para evitar ese error, la regla de selección está escrita en el plan de la investigación desde antes de consultar el catálogo [4]. La regla tiene tres condiciones, que se aplican por orden.

1. **La imagen cubre entero el cuadrado de 10 × 10 km.** Si una imagen no cubre el cuadrado, se toman dos imágenes del mismo día y del mismo satélite: las condiciones de iluminación y el instrumento son los mismos.
2. **Sobre el cuadrado no hay nubes, bruma ni sombras de nubes.** Esta condición la comprobamos nosotros mismos en la imagen de vista previa. La proporción de nubes que da el catálogo está calculada para toda la imagen, y la imagen es bastante más grande que nuestro cuadrado: con poca nubosidad total, una nube puede estar justo sobre la ladera.
3. **De los días que cumplen las dos primeras condiciones, se toma el más próximo al centro de la ventana:** al 15 de mayo para la primavera y al 31 de agosto para el final del verano. Así, las imágenes de años distintos caen en días próximos de la estación.

### La máscara de datos utilizables

Incluso en una imagen buena hay zonas que no sirven para medir: una nube pequeña, su sombra, bruma. Sobre ellas se puede calcular el NDVI, pero el valor obtenido describirá la nube, no la superficie del terreno.

Para estos casos, Planet acompaña cada imagen de un segundo fichero: la máscara de datos utilizables UDM2 (Usable Data Mask). La máscara es un raster con la misma malla que la imagen. En sus píxeles no hay mediciones, sino información sobre la calidad. En la primera banda de la máscara, el valor 1 significa que el píxel de la imagen está limpio: no tiene nube, bruma, sombra de nube ni nieve. El valor 0 significa que hay al menos uno de estos estorbos [5].

Calculamos el NDVI solo en los píxeles en los que la primera banda de la máscara vale 1. A los demás píxeles no se les asigna valor. Un píxel sin valor dice directamente que no hay datos, mientras que un número calculado sobre una nube parecería una medición real.

### Qué nos puede engañar

- **La diferencia de brillo entre imágenes.** De una imagen a otra cambian el satélite, la altura del Sol sobre el horizonte y el estado de la atmósfera. Por eso, una misma superficie tiene en dos imágenes un NDVI algo distinto, aunque ella misma no haya cambiado. De aquí sale una regla para más adelante: el valor umbral se determina para cada imagen por separado.
- **Las sombras del relieve.** La máscara excluye las sombras de las nubes, pero no las de las montañas. Con el Sol bajo, las laderas norte están peor iluminadas que las sur, y las mediciones en ellas son menos fiables.
- **El tiempo de cada año.** En un verano seco, toda la ladera está menos verde que en uno húmedo. Ese cambio no tiene que ver con los incendios. Ayuda a distinguirlo el terreno no quemado: el tiempo le afecta igual que al quemado.
- **Los píxeles mixtos.** En un píxel de 3 m caen a la vez un arbusto y la piedra de al lado, y el NDVI de ese píxel sale intermedio. Cuanto más pequeñas son las manchas de suelo desnudo, peor se distinguen.
- **Las condiciones de la licencia.** Las imágenes se dan para trabajo científico no comercial. Los ficheros de las imágenes no los pasamos a otras personas ni los ponemos en un repositorio abierto. Se permite publicar las figuras, los números y las tablas obtenidos con las imágenes [2].

## Todo el camino de la lección en un relato

1. **Buscamos** en el catálogo de Planet, con la regla de selección, un día en cada una de las seis ventanas.
2. **Pedimos** todas las imágenes encontradas en un solo pedido, recortadas al cuadrado del estudio.
3. **Cargamos** en el proyecto todas las imágenes y todas las máscaras y damos nombres cortos a las capas.
4. **Comprobamos** una imagen y su máscara: leemos las propiedades del raster y miramos qué marca la máscara.
5. **Calculamos el NDVI** de las siete imágenes por lotes.
6. **Unimos** los dos rasters de NDVI del 5 de septiembre de 2026 en uno.
7. **Llevamos** los seis rasters de NDVI a la malla del estudio, también por lotes.
8. **Preparamos las zonas:** una capa de dos polígonos, todo el terreno del estudio y el terreno no quemado.
9. **Calculamos** para cada fecha y cada zona el número de celdas con valor y la mediana del NDVI, por lotes, y apuntamos el resultado en el diario.

Nombres de las capas en el proyecto:

| Nombre de la capa | Contenido |
|---|---|
| `ps_2021_spring` … `ps_2026_summer_b` | siete imágenes, de cuatro bandas espectrales cada una |
| `udm_2021_spring` … `udm_2026_summer_b` | siete máscaras de datos utilizables |
| `ndvi3m_ps_2021_spring` … `ndvi3m_ps_2026_summer` | NDVI en la malla de la imagen, con píxel de 3 m |
| `ndvi_2021_spring` … `ndvi_2026_summer` | seis rasters de NDVI en la malla del estudio, con celda de 2,5 m |
| `land_10km_one` | el terreno del estudio, como un solo objeto |
| `ndvi_zones` | dos objetos: todo el terreno del estudio y el terreno no quemado |
| `ndvi_zones_fixed` | los mismos dos objetos con la geometría arreglada; con esta capa calculamos las estadísticas |
| `zonal_ndvi_2021_spring` … `zonal_ndvi_2026_summer` | los mismos dos objetos con las estadísticas de NDVI de una fecha |

Cada nombre de capa debe aparecer una sola vez en el proyecto. En esta regla se apoya el procesamiento por lotes: con los nombres de las capas de entrada, QGIS compone los nombres de los resultados.

## Cómo se hace

### Paso 1. Buscamos las imágenes

**Qué hacemos y para qué.** La búsqueda la hacemos en Planet Explorer. Es la aplicación web de la empresa Planet en la que se pueden buscar imágenes de un territorio y un periodo dados, verlas en tamaño reducido y hacer el pedido [6]. En este paso aplicamos la regla de selección a cada una de las seis ventanas y apuntamos qué día se ha elegido y qué días se han descartado.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | navegador | abrir <https://www.planet.com/explorer/> e iniciar sesión | el mapa y el panel de búsqueda a la izquierda |
| 2 | área de interés | cargar el fichero `bustantigo/work/square_10km_wgs84.geojson` (la aplicación acepta ficheros GeoJSON, Shapefile y KML [6]) | en el mapa se ve el cuadrado del estudio |
| 3 | filtros | elegir el tipo de imágenes PlanetScope y limitar la nubosidad al 20 % | la lista de imágenes se ha reducido |
| 4 | fechas | fijar la primera ventana: del 1 de abril al 30 de junio de 2021 | la lista de días con imágenes |
| 5 | lista | revisar los días empezando por el más próximo al 15 de mayo, alternando hacia uno y otro lado; en cada día, activar la vista previa y examinar el cuadrado | se ve si hay nubes y bruma sobre el cuadrado |
| 6 | el primer día que cumple las tres condiciones | añadir la imagen al pedido; apuntar la fecha y el identificador de la imagen | la imagen, en el pedido |
| 7 | fechas | repetir los pasos 4–6 con las otras cinco ventanas | en el pedido, seis fechas |

El resultado de la selección está en la tabla. En la última columna figuran los días que están más cerca del centro de la ventana que el elegido, y el motivo por el que cada uno no cumple la segunda condición.

| Ventana | Día elegido | Días desde el centro de la ventana | Estado sobre el cuadrado | Días descartados |
|---|---|---|---|---|
| primavera de 2021 | 20 de mayo de 2021 | 5 | sin nubes | — |
| final del verano de 2021 | 25 de agosto de 2021 | 6 | sin nubes | 31 de agosto: una franja de bruma dentro del cuadrado; 28 de agosto: contraste reducido en todo el cuadrado; 26 de agosto: bruma; 30 de agosto, 3 y 4 de septiembre: nubes dentro del cuadrado; 29 de agosto: una franja de nube o bruma en el este del cuadrado; 27 de agosto y 5 de septiembre: el cuadrado no está cubierto por completo (35 % y 77 %); 1 y 2 de septiembre: no hay imágenes |
| primavera de 2024 | 1 de junio de 2024 | 17 | una nube pequeña con su sombra junto al borde este | 9 de mayo: nubosidad; 29 de abril: nubes dentro del cuadrado |
| final del verano de 2024 | 26 de agosto de 2024 | 5 | sin nubes | 27 de agosto: nubes dispersas |
| primavera de 2026 | 20 de mayo de 2026 | 5 | sin nubes | — |
| final del verano de 2026 | 5 de septiembre de 2026 | 5 | sin nubes; cubren el cuadrado dos imágenes de una misma pasada | 31 de agosto: nubes |

Los identificadores de las imágenes están apuntados en el registro de datos de la investigación [7].

**Qué vimos y qué significa.** En cinco ventanas de seis ha aparecido un día que cumple las tres condiciones. En la primavera de 2024 no hubo ningún día sin nubes que cubriera entero el cuadrado: abril y mayo fueron nubosos sobre Asturias. Elegimos un día con una nube pequeña, que excluirá la máscara. Es una excepción a la segunda condición, y está apuntada en el plan de la investigación [4].

La ventana de primavera de 2026 empieza el 10 de abril, no el 1. El incendio fue el 6 de abril, y necesitamos el estado de la ladera después del incendio.

### Paso 2. Hacemos el pedido

**Qué hacemos y para qué.** Las imágenes encontradas hay que obtenerlas como ficheros. En el pedido se fijan tres parámetros: el producto, el formato y el área. De ellos depende que las seis fechas sean comparables entre sí y cuánto volumen se descuenta de la cuota de la cuenta.

**Datos**

- **Imágenes PlanetScope, producto «reflectancia de superficie», cuatro bandas:** azul, verde, roja e infrarrojo cercano. Tamaño de píxel de 3 m. Cada imagen va acompañada de la máscara de datos utilizables UDM2 [3, 5].
- **De dónde:** catálogo de la empresa Planet, aplicación Planet Explorer.
- **Cuándo se descargó en el libro:** el 28 de diciembre de 2026.
- **Cuánto:** siete imágenes recortadas al cuadrado de 10 × 10 km; cuatro ficheros por imagen.
- **Dónde lo tenemos:** `bustantigo/data/planet_<date>/`, por ejemplo, `planet_2026-12-28`.
- **Licencia:** programa Education and Research, solo trabajo científico no comercial; los ficheros de las imágenes no se pasan a nadie ni se publican [2]. Cita bajo las figuras: «Image © <year> Planet Labs PBC».

| N.º | Dónde | Qué hacer | Para qué |
|---|---|---|---|
| 1 | panel de búsqueda, abajo | pulsar `Order Scenes` | se abre la ventana del pedido |
| 2 | modo de entrega | elegir `Direct download`, formato `GeoTIFF` | los ficheros se guardarán en nuestro ordenador |
| 3 | producto | elegir la reflectancia de superficie de cuatro bandas, `Surface Reflectance - 4 band`, junto con la máscara UDM2 | la banda roja y la del infrarrojo cercano están en el producto de cuatro bandas de todos los satélites PlanetScope, así que todas las fechas serán homogéneas |
| 4 | herramientas | activar el recorte por el área de interés, `Clip` | sin recorte se entrega la imagen entera, de 300 a 600 km²; con recorte, solo el cuadrado, de 100 km² |
| 5 | ventana del pedido | comprobar el volumen que se descontará de la cuota y pulsar `Order` | el pedido tarda unos minutos en prepararse |
| 6 | página de pedidos | descargar los ficheros en la carpeta `bustantigo/data/planet_<date>/` | cuatro ficheros por imagen |

Ficheros de una imagen:

| Fichero | Contenido |
|---|---|
| `…_3B_AnalyticMS_SR_clip.tif` | la imagen: reflectancia de superficie, cuatro bandas |
| `…_3B_udm2_clip.tif` | la máscara de datos utilizables, ocho bandas |
| `…_metadata.json` | metadatos: hora de la toma, satélite, altura del Sol |
| `…_3B_AnalyticMS_metadata_clip.xml` | los mismos metadatos, en forma ampliada |

**Comprobación.** En la carpeta hay siete imágenes y 28 ficheros. Las fechas son seis y las imágenes, siete: el 5 de septiembre de 2026, una sola imagen no cubre entero el cuadrado, y, según la primera condición de la regla, se han tomado dos imágenes de una misma pasada.

### Paso 3. Cargamos todas las imágenes y máscaras

**Qué hacemos y para qué.** Antes de calcular nada, cargamos en el proyecto los catorce rasters y sustituimos los nombres largos de los ficheros por nombres cortos de capa. Los nombres cortos hacen falta por dos razones: en ellos se ven enseguida el año y la estación, y con ellos QGIS compondrá automáticamente, en los pasos siguientes, los nombres de los resultados.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | QGIS | abrir el proyecto; menú `View` → `Hide All Layers`; activar la capa `square_10km` | en el mapa, el cuadrado del estudio |
| 2 | menú `Layer` → `Add Layer` → `Add Raster Layer…` | botón `…` de la línea `Raster dataset(s)`; en la carpeta `bustantigo/data/planet_<date>/`, seleccionar los catorce ficheros `.tif` → `Open` → `Add` → `Close` | en el panel `Layers`, catorce capas nuevas |
| 3 | panel `Layers` | cambiar el nombre de cada capa según la tabla de abajo: clic derecho → `Rename Layer` | catorce capas con nombres cortos |
| 4 | panel `Layers` | desmarcar todas las capas `udm_…` | las máscaras, cargadas pero ocultas |

| Inicio del nombre del fichero | Fecha de la toma | Capa de la imagen (`…AnalyticMS_SR_clip`) | Capa de la máscara (`…udm2_clip`) |
|---|---|---|---|
| `20210520_111905_49_2401` | 20 de mayo de 2021 | `ps_2021_spring` | `udm_2021_spring` |
| `20210825_103018_41_2434` | 25 de agosto de 2021 | `ps_2021_summer` | `udm_2021_summer` |
| `20240601_103324_08_24c3` | 1 de junio de 2024 | `ps_2024_spring` | `udm_2024_spring` |
| `20240826_113221_40_2523` | 26 de agosto de 2024 | `ps_2024_summer` | `udm_2024_summer` |
| `20260520_120242_18_24f7` | 20 de mayo de 2026 | `ps_2026_spring` | `udm_2026_spring` |
| `20260905_111901_43_255f` | 5 de septiembre de 2026 | `ps_2026_summer_a` | `udm_2026_summer_a` |
| `20260905_111903_78_255f` | 5 de septiembre de 2026 | `ps_2026_summer_b` | `udm_2026_summer_b` |

Los ocho primeros caracteres del nombre del fichero son la fecha de la toma, en la forma año, mes, día.

**Comprobación.** En el panel `Layers` hay siete capas `ps_…` y siete capas `udm_…`. Cada capa `ps_…` está dentro del cuadrado `square_10km`. Las capas `ps_2026_summer_a` y `ps_2026_summer_b` solo cubren el cuadrado entre las dos.

### Paso 4. Comprobamos una imagen y su máscara

**Qué hacemos y para qué.** Antes del cálculo hay que asegurarse de que entendemos bien el contenido de los ficheros: cuántas bandas tiene la imagen, en qué orden están, cuál es la malla del raster y qué marca la máscara. La comprobación la hacemos con la imagen de la primavera de 2024. La hemos elegido a propósito: tiene una nube, y en ella se ve cómo funciona la máscara.

Abrimos las propiedades del raster: clic derecho en la capa `ps_2024_spring` → `Properties…` → pestaña `Information`.

| Propiedad | Valor | Explicación |
|---|---|---|
| `Width`, `Height` | 3334, 3335 | 10 km con un píxel de 3 m: unos 3333 píxeles |
| `Pixel Size` | 3, −3 | tamaño de píxel de 3 m |
| `CRS` | EPSG:32629 | WGS 84 / UTM, zona 29; el sistema del estudio es EPSG:25829, y la diferencia entre los dos es menor de un metro |
| `Data type` | UInt16 | números enteros sin signo |
| bandas | `blue`, `green`, `red`, `nir` | la banda roja es la tercera, y la del infrarrojo cercano, la cuarta |

En las bandas está escrita la reflectancia de superficie (surface reflectance): la proporción de la luz incidente que refleja la superficie del terreno, después de la corrección atmosférica, es decir, después de eliminar el efecto de la atmósfera. Los valores no se guardan en fracciones de la unidad, sino como números enteros: la proporción está multiplicada por un factor constante, el mismo para todas las bandas. En el NDVI, ese factor no influye. Está a la vez en el numerador y en el denominador de la fórmula, y al dividir se simplifica.

Después examinamos la máscara. Marcamos la capa `udm_2024_spring`; en las propiedades de la capa, en la pestaña `Symbology`, elegimos `Render type`: `Singleband gray` y `Gray band`: `Band 1`. Los píxeles con valor 1 se muestran en blanco, y los de valor 0, en negro.

**Qué vimos y qué significa.** Junto al borde este del cuadrado, en la imagen se ven una nube blanca y, a su lado, una sombra oscura. En la máscara, en ese sitio, hay grandes manchas negras que corresponden a la nube y a la sombra. Además, la máscara ha marcado varias manchas pequeñas en otros puntos del cuadrado: el algoritmo las ha asignado a nube, sombra o bruma. El resto de la máscara es blanco. La máscara marca las zonas que vemos en la imagen y añade sitios dudosos, así que se le puede confiar la selección de los píxeles. Todos los píxeles marcados los excluimos, sin analizar cada caso por separado.

![Figura 1. La capa udm_2024_spring, primera banda: el cuadrado es casi todo blanco, con unas cuantas manchas negras junto al borde este y en el centro.](../../images/ch07-04-01-mask.jpg)

*Figura 1. La máscara de datos utilizables de la imagen del 1 de junio de 2024, primera banda. Los píxeles blancos están limpios; los negros, excluidos: la nube y su sombra junto al borde este y varias manchas pequeñas. Captura de pantalla de la autora, QGIS. Máscara UDM2 de la imagen PlanetScope, © 2024 Planet Labs PBC.*

Después de la comprobación, desmarcamos la capa `udm_2024_spring`.

### Cómo es la ventana de procesamiento por lotes

Los tres cálculos siguientes se hacen mediante procesamiento por lotes, con el que trabajamos al procesar las hojas del vuelo láser. Antes de rellenar las tablas, recordemos cómo es la ventana y señalemos dos particularidades suyas: por ellas es fácil meter en la tabla un error del que el programa no avisará.

La ventana de procesamiento por lotes se abre con el botón `Run as Batch Process…` de la ventana de la herramienta [1]. Contiene una tabla: cada fila describe una ejecución de la herramienta, y cada columna, uno de sus parámetros. Al principio, la tabla tiene una sola fila.

A la izquierda, las filas están numeradas. El número 1 corresponde a la fila con los botones `Autofill…`, así que la primera fila con datos tiene en la ventana el número 2. En esta lección contamos solo las filas con datos: primera, segunda, etcétera.

- **El botón `Autofill…`** está debajo del nombre de cada columna. Abre un menú. La opción `Fill Down` copia el valor de la primera fila en todas las filas de debajo. La opción `Select from Open Layers…` solo está en las columnas en las que se elige una capa. Abre la ventana `Multiple selection`, con la lista de las capas del proyecto por orden alfabético. Las capas marcadas se escriben en la columna de arriba abajo, empezando por la primera celda vacía; si no hay filas suficientes, QGIS las añade solo.
- **Los iconos de encima de la tabla.** Al pasar el puntero por un icono aparece una indicación con su nombre: `Add row` añade una fila; `Remove row(s)` borra las filas seleccionadas; `Toggle advanced mode` muestra las columnas de los parámetros avanzados. Este último icono solo aparece en las herramientas que tienen esos parámetros.
- **La última columna es el fichero de resultado.** El botón `…` de su celda abre un menú, y la opción `Select File/Folder…`, la ventana para guardar el fichero. Después del botón `Save` aparece la ventana `Autofill settings`. El modo `Do not autofill` escribe el nombre solo en esa celda. El modo `Fill with parameter values` rellena toda la columna: al principio del nombre que hemos escrito se añade, en cada fila, el valor del parámetro elegido en esa misma fila, por ejemplo, el nombre de la capa de entrada.
- **La casilla `Load layers on completion`**, debajo de la tabla: los resultados de todas las filas se añaden al proyecto.

La primera particularidad. En una columna donde la capa es obligatoria, la primera celda no está vacía: QGIS pone de antemano una de las capas del proyecto, y casi nunca es la que necesitamos. Por eso, en la primera fila elegimos nosotros mismos la capa necesaria en la lista de la celda, y las demás capas las añadimos con `Select from Open Layers…`: ocuparán las filas a partir de la segunda.

La segunda particularidad. El modo `Fill with parameter values` solo toma el nombre de la capa cuando es único en el proyecto. Si hay dos capas con el mismo nombre, en lugar del nombre entra en el nombre del fichero un largo identificador interno de la capa. Por eso, antes de cada ejecución por lotes comprobamos en el panel `Layers` que los nombres de las capas no se repiten.

Antes de pulsar `Run`, hay que leer la tabla rellenada fila por fila y compararla con la tabla de control del paso. Una capa equivocada en una celda no provoca ningún mensaje de error: el cálculo se ejecuta, pero corresponde a otra fecha.

### Paso 5. Calculamos el NDVI de todas las imágenes

**Qué hacemos y para qué.** Para cada una de las siete imágenes hay que hacer el mismo cálculo: aplicar la fórmula del NDVI donde la máscara permite medir y dejar el píxel sin valor donde no lo permite. Son siete ejecuciones iguales de una misma herramienta, así que las hacemos por lotes.

En QGIS hay varias herramientas llamadas `Raster calculator`. La que necesitamos está en el grupo `GDAL`. En ella, los rasters se designan con las letras `A`, `B` y `C`, y para cada letra se indica el número de banda. Gracias a ello, la fórmula es la misma en todas las filas, y solo cambian las capas de entrada.

| Letra | Capa | Banda | Contenido |
|---|---|---|---|
| `A` | imagen `ps_…` | 4 | banda del infrarrojo cercano |
| `B` | la misma imagen `ps_…` | 3 | banda roja |
| `C` | máscara `udm_…` del mismo año y estación | 1 | indicador de píxel limpio |

La fórmula:

```
where((C==1)&(B>0),(A.astype(float)-B)/(A.astype(float)+B),-9999)
```

Veámosla por partes. La función `where` recibe tres partes separadas por comas: una condición, el valor para los píxeles donde se cumple la condición y el valor para los demás píxeles. La condición se comprueba en cada píxel por separado. La condición `(C==1)&(B>0)` tiene dos requisitos unidos por el signo `&`, «y»: en la máscara hay un 1, y en la banda roja hay un número mayor que cero. Con un cero se indica en la imagen la ausencia de datos. Si se cumple la condición, el píxel recibe el valor `(A-B)/(A+B)`, es decir, el NDVI. La expresión `A.astype(float)` convierte los números enteros en decimales: sin ella, la diferencia entre dos enteros sin signo se calcula mal cuando `A` es menor que `B`. Si no se cumple la condición, el píxel recibe el número −9999. Declararemos este número como valor «sin datos», y QGIS considerará vacíos esos píxeles.

Comprobemos la fórmula a mano con la primera fila de la tabla de la biblioteca espectral: hoja de roble, `A` = 0,85, `B` = 0,10, y un 1 en la máscara. La condición se cumple, y el valor es (0,85 − 0,10) / (0,85 + 0,10) = 0,79. Si en la máscara hubiera un 0, el píxel recibiría −9999, es decir, se quedaría sin valor.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | comprobar que en el proyecto hay una capa con cada uno de los nombres `ps_2021_spring`, `ps_2021_summer`, `ps_2024_spring`, `ps_2024_summer`, `ps_2026_spring`, `ps_2026_summer_a` y `ps_2026_summer_b`, y una capa con las mismas terminaciones y el inicio `udm_` | catorce capas, sin nombres repetidos |
| 2 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `raster calculator`; en el grupo `GDAL` → `Raster miscellaneous`, abrir con doble clic `Raster calculator` | la ventana `Raster calculator`, con los campos `Input layer A` … `Input layer F` |
| 3 | ventana, abajo a la izquierda | pulsar `Run as Batch Process…` | la ventana de procesamiento por lotes `Raster Miscellaneous - Raster Calculator`; en la tabla, una fila |
| 4 | columna `Input layer A`, celda de la primera fila | en la lista de la celda, elegir `ps_2021_spring` | en la primera fila, `ps_2021_spring` |
| 5 | la misma columna, botón `Autofill…` debajo del nombre de la columna | `Select from Open Layers…` → en la ventana `Multiple selection`, marcar seis capas: `ps_2021_summer`, `ps_2024_spring`, `ps_2024_summer`, `ps_2026_spring`, `ps_2026_summer_a` y `ps_2026_summer_b` → `OK` | en la tabla, siete filas; en la columna `Input layer A`, las siete imágenes por orden |
| 6 | columna `Number of raster band for A`, celda de la primera fila | elegir la cuarta banda, la línea `Band 4: nir`; después, botón `Autofill…` debajo del nombre de esta columna → `Fill Down` | `Band 4: nir` en las siete filas |
| 7 | columna `Input layer B`, botón `Autofill…` | `Select from Open Layers…` → marcar las siete capas `ps_…` → `OK` | en la columna `Input layer B`, las mismas siete imágenes que en la columna `Input layer A`, fila por fila |
| 8 | columna `Number of raster band for B`, celda de la primera fila | elegir la tercera banda, la línea `Band 3: red (Red)`; `Autofill…` → `Fill Down` | `Band 3: red (Red)` en las siete filas |
| 9 | columna `Input layer C`, botón `Autofill…` | `Select from Open Layers…` → marcar las siete capas `udm_2021_spring`, `udm_2021_summer`, `udm_2024_spring`, `udm_2024_summer`, `udm_2026_spring`, `udm_2026_summer_a` y `udm_2026_summer_b` → `OK` | en cada fila, la máscara del mismo año y estación que la imagen |
| 10 | columna `Number of raster band for C`, celda de la primera fila | elegir la primera banda, la línea `Band 1: clear (Red)`; `Autofill…` → `Fill Down` | `Band 1: clear (Red)` en las siete filas |
| 11 | columnas `Input layer D`, `Input layer E` e `Input layer F` y los números de sus bandas | no rellenarlas | celdas vacías |
| 12 | columna `Calculation in gdalnumeric syntax using +-/* or any numpy array functions (i.e. logical_and())`, celda de la primera fila | borrar `A*2`, pegar la fórmula entera y pulsar `Enter`; `Autofill…` → `Fill Down` | la fórmula, en las siete filas |
| 13 | columna `Set output NoData value`, celda de la primera fila | escribir `-9999` y pulsar `Enter`; `Autofill…` → `Fill Down` | `-9999` en las siete filas |
| 14 | columnas `Handling of extent differences` y `Output extent` | no cambiarlas | `Ignore` y una celda vacía |
| 15 | columna `Output raster type` | comprobar el valor | `Float32` en todas las filas: los valores serán decimales |
| 16 | columna `Calculated`, celda de la primera fila, botón `…` | `Select File/Folder…` → abrir la carpeta `bustantigo/work/`; en el campo del nombre del fichero, escribir `ndvi3m_`, sin la extensión; tipo de fichero `GTIFF - tif files (*.tif)` → `Save` | la ventana `Autofill settings` |
| 17 | ventana `Autofill settings` | en la lista `Autofill mode`, elegir `Fill with parameter values`; en la lista `Parameter to use`, elegir `Input layer A` → `OK` | en la columna `Calculated`, siete rutas, con nombres de fichero de `ndvi3m_ps_2021_spring.tif` a `ndvi3m_ps_2026_summer_b.tif` |
| 18 | tabla | leer cada fila y compararla con la tabla de control de abajo | coinciden las siete filas |
| 19 | debajo de la tabla | comprobar que la casilla `Load layers on completion` está marcada; pulsar `Run`; esperar a que termine el cálculo; pulsar `Close` | en el panel `Layers`, siete capas nuevas `ndvi3m_ps_…` |

Tabla de control. En las columnas de los números de banda, en todas las filas pone `Band 4: nir` para `A`, `Band 3: red (Red)` para `B` y `Band 1: clear (Red)` para `C`. La palabra entre paréntesis es el color con el que QGIS muestra la banda en pantalla; no tiene que ver con el contenido de la banda.

| Fila | `Input layer A` | `Input layer B` | `Input layer C` | Nombre del fichero en la columna `Calculated` |
|---|---|---|---|---|
| 1 | `ps_2021_spring` | `ps_2021_spring` | `udm_2021_spring` | `ndvi3m_ps_2021_spring.tif` |
| 2 | `ps_2021_summer` | `ps_2021_summer` | `udm_2021_summer` | `ndvi3m_ps_2021_summer.tif` |
| 3 | `ps_2024_spring` | `ps_2024_spring` | `udm_2024_spring` | `ndvi3m_ps_2024_spring.tif` |
| 4 | `ps_2024_summer` | `ps_2024_summer` | `udm_2024_summer` | `ndvi3m_ps_2024_summer.tif` |
| 5 | `ps_2026_spring` | `ps_2026_spring` | `udm_2026_spring` | `ndvi3m_ps_2026_spring.tif` |
| 6 | `ps_2026_summer_a` | `ps_2026_summer_a` | `udm_2026_summer_a` | `ndvi3m_ps_2026_summer_a.tif` |
| 7 | `ps_2026_summer_b` | `ps_2026_summer_b` | `udm_2026_summer_b` | `ndvi3m_ps_2026_summer_b.tif` |

![Figura 2. La ventana de procesamiento por lotes Raster Miscellaneous - Raster Calculator: siete filas; en las columnas Input layer A e Input layer B, las mismas imágenes; en la columna Input layer C, las máscaras.](../../images/ch07-04-02-batch-table.jpg)

*Figura 2. La tabla del lote rellenada: siete filas, una por imagen. Debajo del nombre de cada columna está el botón `Autofill…`. Captura de pantalla de la autora, QGIS.*

Si una fila está mal rellenada, la capa de la celda se puede volver a elegir en su lista. Una fila sobrante se borra así: se hace clic en su número, a la izquierda, y se pulsa el icono `Remove row(s)`.

En el registro de la ejecución aparece la línea `RuntimeWarning: invalid value encountered in divide`. No es un error. Se refiere a los píxeles sin datos, donde las dos bandas valen cero y la división no tiene sentido; a esos píxeles la fórmula les asigna de todos modos −9999.

**Comprobación.** Comprobamos un resultado con la herramienta que calcula las estadísticas de un raster.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `raster layer statistics`; en el grupo `Raster analysis`, abrir con doble clic `Raster layer statistics` | la ventana de la herramienta |
| 2 | `Input layer` | elegir `ndvi3m_ps_2024_spring` | |
| 3 | `Band number` | dejar `Band 1 (Gray)` | |
| 4 | ventana | pulsar `Run`; leer los resultados en la pestaña `Log`; pulsar `Close` | `MIN` 0,073; `MAX` 0,980; `MEAN` 0,745; `COUNT` 11 004 010 |

Los valores mínimo y máximo están entre −1 y 1, como debe ocurrir con el NDVI. `COUNT` es el número de píxeles con valor. En total, el raster tiene 3334 × 3335 = 11 118 890 píxeles. Proporción de píxeles con valor: 11 004 010 / 11 118 890 = 0,990. La máscara ha excluido el 1,0 % de los píxeles.

**Qué vimos y qué significa.** Damos a la capa `ndvi3m_ps_2024_spring` una escala de colores: clic derecho en la capa → `Properties…` → pestaña `Symbology` → `Render type`: `Singleband pseudocolor`; `Color ramp`: `Spectral`; `Min`, 0,2; `Max`, 0,9 → `OK`. En esta escala, los valores bajos son rojos; los medios, amarillos y verdes, y los altos, azules. El bosque de los valles es azul: su NDVI ronda 0,9. Las laderas abiertas son verdes y amarillas. Los caminos, los afloramientos rocosos y las zonas de vegetación rala se ven como líneas y manchas naranjas y rojas. En el sitio de la nube y de su sombra hay píxeles sin valor: a través de ellos se ve la capa de debajo.

![Figura 3. La capa ndvi3m_ps_2024_spring con la escala Spectral: los valles, azules; las laderas, verdes y amarillas; algunas manchas, rojas; junto al borde este, dos manchas vacías en el sitio de la nube y de la sombra.](../../images/ch07-04-03-ndvi-2024-spring.jpg)

*Figura 3. NDVI del 1 de junio de 2024 en la malla de la imagen. El azul es un NDVI alto, y el rojo, uno bajo. Captura de pantalla de la autora, QGIS. Calculado con la imagen PlanetScope, Image © 2024 Planet Labs PBC; mapa de fondo © OpenStreetMap contributors.*

### Paso 6. Unimos los dos rasters del 5 de septiembre de 2026

**Qué hacemos y para qué.** Del 5 de septiembre de 2026 tenemos dos rasters de NDVI, y cada uno cubre una parte del cuadrado. Para seguir trabajando hace falta un raster por fecha, así que los unimos con la herramienta `Merge` del grupo `GDAL`. Es una sola ejecución; aquí no hace falta el procesamiento por lotes. En QGIS hay una herramienta de nombre parecido, `Merge vector layers`; trabaja con capas vectoriales y nos hará falta más adelante.

Los dos valores «sin datos» están en el apartado de parámetros avanzados, que en la ventana está plegado. Hay que darlos obligatoriamente: sin ellos, los píxeles vacíos de un raster, es decir, el número −9999, taparían los valores reales del otro allí donde los rasters se solapan.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `merge`; en el grupo `GDAL` → `Raster miscellaneous`, abrir con doble clic `Merge` | la ventana `Merge` |
| 2 | `Input layers`, botón `…` | en la ventana `Multiple selection`, marcar `ndvi3m_ps_2026_summer_a` y `ndvi3m_ps_2026_summer_b` → `OK` | en el campo pone que hay dos capas elegidas |
| 3 | casillas `Grab pseudocolor table from first layer` y `Place each input file into a separate band` | dejarlas desmarcadas | |
| 4 | encabezado `Advanced Parameters` | hacer clic para desplegar el apartado | se ven los campos de los parámetros avanzados |
| 5 | `Input pixel value to treat as NoData` | escribir `-9999` | |
| 6 | `Assign specified NoData value to output` | escribir `-9999` | |
| 7 | `Output data type` | comprobar el valor | `Float32` |
| 8 | `Merged`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `ndvi3m_ps_2026_summer`, tipo de fichero `GTIFF - tif files (*.tif)` → `Save` | en el campo, la ruta al fichero `ndvi3m_ps_2026_summer.tif` |
| 9 | ventana | comprobar que la casilla `Open output file after running algorithm` está marcada; `Run` y después `Close` | la capa `ndvi3m_ps_2026_summer` |

**Comprobación.** La capa `ndvi3m_ps_2026_summer` cubre entero el cuadrado `square_10km`. Le damos la misma escala de colores que en el paso anterior: no se ve la costura entre las dos partes, ni hay ninguna franja vacía dentro del cuadrado.

**Qué vimos y qué significa.** Ahora, a cada una de las seis fechas le corresponde un raster de NDVI en la malla de la imagen. Las capas `ndvi3m_ps_2026_summer_a` y `ndvi3m_ps_2026_summer_b` han cumplido su función; en los pasos siguientes no intervienen.

### Paso 7. Llevamos los rasters a la malla del estudio

**Qué hacemos y para qué.** Los rasters de NDVI están por ahora en la malla de las imágenes: tamaño de píxel de 3 m, sistema de coordenadas EPSG:32629. Los rasters de clases de altura están en la malla del estudio: celda de 2,5 m, sistema de coordenadas EPSG:25829. Más adelante compararemos, en cada celda, la clase de altura y el NDVI, y para eso las celdas de los dos rasters tienen que coincidir en posición y tamaño. Una tarea así la resolvimos cuando llevamos las bandas de Sentinel-2 a una sola malla.

Llevar un raster a otra malla se llama remuestreo. Usamos el método del vecino más próximo: la celda de la malla nueva recibe el valor del píxel del raster original cuyo centro está más cerca de ella. Los valores no se promedian ni se modifican.

La malla la definen tres parámetros: el sistema de coordenadas, el tamaño de la celda y los límites del raster. Los límites de la malla del estudio son los de la capa `veg_height_2021`: de 683467,5 a 693470,0 m en el eje X y de 4796950,0 a 4806952,5 m en el eje Y. Los comprobamos con aritmética: (693470,0 − 683467,5) / 2,5 = 4001 y (4806952,5 − 4796950,0) / 2,5 = 4001. Un raster con estos límites y una celda de 2,5 m tiene 4001 × 4001 celdas, como los rasters de altura.

Si no se dan los límites, la herramienta los elige sola, según el contorno de la imagen. Las celdas saldrán del mismo tamaño, pero desplazadas respecto a la malla del estudio, y no se podrán comparar con las celdas de los rasters de altura. En la ventana de procesamiento por lotes, la columna de los límites pertenece a los parámetros avanzados y al principio está oculta. Por eso, lo primero que hacemos es activar la vista de las columnas avanzadas.

La herramienta es `Warp (reproject)`, del grupo `GDAL`, con seis filas, una por fecha.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | comprobar que en el proyecto hay una capa con cada uno de los nombres `ndvi3m_ps_2021_spring`, `ndvi3m_ps_2021_summer`, `ndvi3m_ps_2024_spring`, `ndvi3m_ps_2024_summer`, `ndvi3m_ps_2026_spring` y `ndvi3m_ps_2026_summer` | seis capas, sin nombres repetidos |
| 2 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `warp`; en el grupo `GDAL` → `Raster projections`, abrir con doble clic `Warp (reproject)` | la ventana `Warp (reproject)` |
| 3 | ventana, abajo a la izquierda | pulsar `Run as Batch Process…` | la ventana de procesamiento por lotes; en la tabla, una fila |
| 4 | iconos de encima de la tabla | pulsar el icono con la indicación `Toggle advanced mode` | en la tabla han aparecido columnas nuevas, entre ellas `Georeferenced extents of output file to be created` |
| 5 | columna `Input layer`, celda de la primera fila | en la lista de la celda, elegir `ndvi3m_ps_2021_spring` | en la primera fila, `ndvi3m_ps_2021_spring` |
| 6 | la misma columna, botón `Autofill…` debajo del nombre de la columna | `Select from Open Layers…` → en la ventana `Multiple selection`, marcar cinco capas: `ndvi3m_ps_2021_summer`, `ndvi3m_ps_2024_spring`, `ndvi3m_ps_2024_summer`, `ndvi3m_ps_2026_spring` y `ndvi3m_ps_2026_summer` → `OK`. Las capas `ndvi3m_ps_2026_summer_a` y `ndvi3m_ps_2026_summer_b` no se marcan | en la tabla, seis filas |
| 7 | columna `Source CRS` | no rellenarla | el sistema de coordenadas se toma del propio raster |
| 8 | columna `Target CRS`, celda de la primera fila | elegir `EPSG:25829 - ETRS89 / UTM zone 29N`; `Autofill…` → `Fill Down` | `EPSG:25829` en las seis filas |
| 9 | columna `Resampling method to use` | comprobar el valor | `Nearest Neighbour` en todas las filas |
| 10 | columna `Nodata value for output bands`, celda de la primera fila | escribir `-9999` y pulsar `Enter`; `Autofill…` → `Fill Down` | `-9999` en las seis filas |
| 11 | columna `Output file resolution in target georeferenced units`, celda de la primera fila | escribir `2.5` y pulsar `Enter`; `Autofill…` → `Fill Down` | `2.5` en las seis filas |
| 12 | columna `Output data type` | no cambiarla | `Use Input Layer Data Type` |
| 13 | columna `Georeferenced extents of output file to be created`, celda de la primera fila | escribir en el campo de la celda `683467.5,693470.0,4796950.0,4806952.5 [EPSG:25829]` y pulsar `Enter`; `Autofill…` → `Fill Down` | los mismos límites en las seis filas |
| 14 | columna `CRS of the target raster extent` y las demás columnas nuevas | no rellenarlas | |
| 15 | columna `Reprojected`, celda de la primera fila, botón `…` | `Select File/Folder…` → carpeta `bustantigo/work/`, nombre `ndvi_2021_spring`, tipo de fichero `GTIFF - tif files (*.tif)` → `Save` → en la ventana `Autofill settings`, dejar `Do not autofill` → `OK` | en la primera fila, la ruta al fichero `ndvi_2021_spring.tif` |
| 16 | la misma columna, segunda fila, botón `…` | `Select File/Folder…` → nombre `ndvi_2021_summer` → `Save` → `Do not autofill` → `OK` | `ndvi_2021_summer.tif` |
| 17 | la misma columna, tercera fila, botón `…` | `Select File/Folder…` → nombre `ndvi_2024_spring` → `Save` → `Do not autofill` → `OK` | `ndvi_2024_spring.tif` |
| 18 | la misma columna, cuarta fila, botón `…` | `Select File/Folder…` → nombre `ndvi_2024_summer` → `Save` → `Do not autofill` → `OK` | `ndvi_2024_summer.tif` |
| 19 | la misma columna, quinta fila, botón `…` | `Select File/Folder…` → nombre `ndvi_2026_spring` → `Save` → `Do not autofill` → `OK` | `ndvi_2026_spring.tif` |
| 20 | la misma columna, sexta fila, botón `…` | `Select File/Folder…` → nombre `ndvi_2026_summer` → `Save` → `Do not autofill` → `OK` | `ndvi_2026_summer.tif` |
| 21 | tabla | leer cada fila y compararla con la tabla de control de abajo | coinciden las seis filas |
| 22 | debajo de la tabla | comprobar que la casilla `Load layers on completion` está marcada; pulsar `Run`; esperar a que termine el cálculo; pulsar `Close` | en el panel `Layers`, seis capas nuevas `ndvi_…` |

Los nombres de los resultados los damos aquí en cada fila por separado. El relleno automático daría nombres del tipo `ndvi_ndvi3m_ps_2021_spring`, y nosotros necesitamos nombres cortos en los que solo queden el año y la estación. El nombre del fichero lo escribimos sin la extensión y sin espacios.

Tabla de control. En las seis filas son iguales: `Target CRS`, `EPSG:25829`; método, `Nearest Neighbour`; valor «sin datos», `-9999`; resolución, `2.5`; límites, `683467.5,693470.0,4796950.0,4806952.5`.

| Fila | `Input layer` | Nombre del fichero en la columna `Reprojected` |
|---|---|---|
| 1 | `ndvi3m_ps_2021_spring` | `ndvi_2021_spring.tif` |
| 2 | `ndvi3m_ps_2021_summer` | `ndvi_2021_summer.tif` |
| 3 | `ndvi3m_ps_2024_spring` | `ndvi_2024_spring.tif` |
| 4 | `ndvi3m_ps_2024_summer` | `ndvi_2024_summer.tif` |
| 5 | `ndvi3m_ps_2026_spring` | `ndvi_2026_spring.tif` |
| 6 | `ndvi3m_ps_2026_summer` | `ndvi_2026_summer.tif` |

**Comprobación.** Clic derecho en la capa `ndvi_2021_spring` → `Properties…` → pestaña `Information`. Leemos cuatro propiedades y lo repetimos con las otras cinco capas `ndvi_…`.

| Propiedad | Valor |
|---|---|
| `CRS` | EPSG:25829 |
| `Extent` | 683467.5, 4796950.0 : 693470.0, 4806952.5 (QGIS muestra estos números con una larga serie de ceros detrás del punto) |
| `Width`, `Height` | 4001, 4001 |
| `Pixel Size` | 2.5, −2.5 |

Los mismos valores figuran en las propiedades de la capa `veg_height_2021`. Si `Height` vale 4002 o los números de la línea `Extent` son otros, los límites no han entrado en la tabla: el raster no está en la malla del estudio. Esa capa la quitamos del proyecto (clic derecho en la capa → `Remove Layer…`) y repetimos el paso desde la acción 2 con el mismo nombre de fichero: la herramienta volverá a escribir el fichero.

**Qué vimos y qué significa.** La imagen no ha cambiado; ha cambiado la malla: ahora a cada celda del raster de clases de altura le corresponde una celda de NDVI. El detalle de los datos no ha aumentado. La medición sigue correspondiendo a un píxel de 3 m; su valor solo se ha escrito en celdas de 2,5 m.

### Paso 8. Preparamos las zonas: todo el terreno del estudio y el terreno no quemado

**Qué hacemos y para qué.** Los seis rasters hay que evaluarlos en conjunto antes de usarlos. Para cada fecha nos interesan dos indicadores: cuántas celdas han recibido valor y cuál es la mediana del NDVI. Los dos indicadores hacen falta dos veces: en todo el terreno del estudio y, por separado, en el terreno no quemado.

Un cálculo así se llama estadística zonal: los valores del raster se resumen dentro de un polígono, una zona. La herramienta da una fila de resultado por cada objeto de la capa de zonas. Por tanto, necesitamos una capa de exactamente dos objetos.

La capa `unburnt_land_10km` ya es un solo objeto. La capa `land_10km` tiene 34 objetos, así que primero los fundimos en uno con la herramienta `Dissolve`, y después reunimos las dos zonas en una sola capa con la herramienta `Merge vector layers`.

Después hace falta otra herramienta, `Fix geometries`, que conocemos de cuando construimos el historial de incendios. El terreno no quemado es un objeto complejo: está formado por varios cientos de polígonos separados. En la capa de partida, su geometría pasa la comprobación de QGIS. En la capa unida, la comprobación encuentra en ese mismo objeto una autointersección del límite. La causa no la hemos establecido; para trabajar basta con saber que, con esa geometría, la herramienta de estadística zonal se para y dice: `Feature (2) from “ndvi_zones” has invalid geometry. Please fix the geometry or change the “Invalid features filtering” option…` Elegimos el primero de los dos caminos propuestos y arreglamos la geometría. El segundo camino, desactivar la comprobación, ocultaría el error, pero no lo eliminaría.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `dissolve`; en el grupo `Vector geometry`, abrir con doble clic `Dissolve` | la ventana `Dissolve` |
| 2 | `Input layer` | elegir `land_10km` | |
| 3 | `Dissolve field(s)` | dejarlo vacío | se funden todos los objetos de la capa |
| 4 | `Dissolved`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `land_10km_one`, tipo de fichero `GPKG files (*.gpkg)` → `Save` | en el campo, la ruta al fichero `land_10km_one.gpkg` |
| 5 | ventana | comprobar que la casilla `Open output file after running algorithm` está marcada; `Run` y después `Close` | la capa `land_10km_one` |
| 6 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `merge vector`; en el grupo `Vector general`, abrir con doble clic `Merge vector layers` | la ventana `Merge vector layers` |
| 7 | `Input layers`, botón `…` | en la ventana `Multiple selection`, marcar `land_10km_one` y `unburnt_land_10km` → `OK` | en el campo pone que hay dos capas elegidas |
| 8 | `Destination CRS` | elegir `EPSG:25829 - ETRS89 / UTM zone 29N` | |
| 9 | casilla `Add source layer information (layer name and path)` | dejarla marcada | en la tabla del resultado habrá un campo `layer` con el nombre de la capa de partida |
| 10 | `Merged`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `ndvi_zones`, tipo de fichero `GPKG files (*.gpkg)` → `Save` | en el campo, la ruta al fichero `ndvi_zones.gpkg` |
| 11 | ventana | `Run` y después `Close` | la capa `ndvi_zones` |
| 12 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `fix geometries`; en el grupo `Vector geometry`, abrir con doble clic `Fix geometries` | la ventana `Fix geometries` |
| 13 | `Input layer` | elegir `ndvi_zones` | |
| 14 | `Repair method` | comprobar el valor | `Structure` |
| 15 | `Fixed geometries`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `ndvi_zones_fixed`, tipo de fichero `GPKG files (*.gpkg)` → `Save` | en el campo, la ruta al fichero `ndvi_zones_fixed.gpkg` |
| 16 | ventana | `Run` y después `Close` | la capa `ndvi_zones_fixed` |

**Comprobación.** Clic derecho en la capa `ndvi_zones_fixed` → `Open Attribute Table`. La tabla tiene dos filas. En el campo `layer`, en una fila pone `land_10km_one`, y en la otra, `unburnt_land_10km`. En el mapa, el primer objeto cubre todo el terreno del estudio, y el segundo, su parte no quemada.

![Figura 4. La capa ndvi_zones_fixed en el mapa: el terreno del estudio de un solo color, con huecos en el sitio del bosque y de los pueblos.](../../images/ch07-04-04-zones.jpg)

*Figura 4. La capa de zonas `ndvi_zones_fixed`. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

**Qué vimos y qué significa.** La capa de zonas está lista. Por el campo `layer` sabremos a qué zona pertenece cada fila de las estadísticas: `land_10km_one`, todo el terreno del estudio; `unburnt_land_10km`, el terreno no quemado. Si el arreglo de la geometría ha cambiado la propia zona, lo mostrará el paso siguiente: el número de celdas dentro del terreno no quemado lo conocemos de antemano.

### Paso 9. El número de celdas y la mediana en las seis fechas

**Qué hacemos y para qué.** Calculamos dos indicadores. El primero es el número de celdas con valor: con él se ve cuántas celdas ha excluido la máscara. El segundo es la mediana del NDVI, es decir, el valor por debajo del cual está la mitad de las celdas y por encima del cual está la otra mitad. La mediana muestra el nivel general de verdor de la fecha.

La herramienta `Zonal statistics` crea una capa nueva: una copia de la capa de zonas a cuya tabla se añaden columnas con las estadísticas de un raster. Los rasters son seis, así que ejecutamos la herramienta por lotes, con seis filas. Saldrán seis capas, y la tabla de cada una tendrá dos filas: todo el terreno del estudio y el terreno no quemado.

En esta ventana hay dos columnas con capas, y es fácil confundirlas. `Input layer` es la capa vectorial de zonas, la misma en todas las filas: `ndvi_zones_fixed`. `Raster layer` es el raster de NDVI, uno distinto en cada fila.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | comprobar que en el proyecto hay una capa con cada uno de los nombres `ndvi_2021_spring`, `ndvi_2021_summer`, `ndvi_2024_spring`, `ndvi_2024_summer`, `ndvi_2026_spring` y `ndvi_2026_summer` | seis capas, sin nombres repetidos |
| 2 | cuadro de búsqueda del panel `Processing Toolbox` | escribir `zonal statistics`; en el grupo `Raster analysis`, abrir con doble clic `Zonal statistics` | la ventana `Zonal statistics` |
| 3 | ventana, abajo a la izquierda | pulsar `Run as Batch Process…` | la ventana de procesamiento por lotes; en la tabla, una fila |
| 4 | columna `Raster layer`, celda de la primera fila | en la lista de la celda, elegir `ndvi_2021_spring` | en la primera fila, `ndvi_2021_spring` |
| 5 | la misma columna, botón `Autofill…` debajo del nombre de la columna | `Select from Open Layers…` → en la ventana `Multiple selection`, marcar cinco capas: `ndvi_2021_summer`, `ndvi_2024_spring`, `ndvi_2024_summer`, `ndvi_2026_spring` y `ndvi_2026_summer` → `OK` | en la tabla, seis filas |
| 6 | columna `Input layer`, celda de la primera fila | en la lista de la celda, elegir `ndvi_zones_fixed`; después, botón `Autofill…` debajo del nombre de esta columna → `Fill Down` | `ndvi_zones_fixed` en las seis filas |
| 7 | columna `Raster band`, celda de la primera fila | dejar `Band 1 (Gray)`; `Autofill…` → `Fill Down` | `Band 1 (Gray)` en las seis filas |
| 8 | columna `Output column prefix`, celda de la primera fila | borrar el signo `_`, escribir `ndvi_` y pulsar `Enter`; `Autofill…` → `Fill Down` | `ndvi_` en las seis filas |
| 9 | columna `Statistics to calculate`, celda de la primera fila, botón `…` | en la ventana `Multiple selection`, dejar marcado `Count`, desmarcar `Sum` y `Mean` y marcar `Median` → `OK`; después, `Autofill…` → `Fill Down` | dos indicadores en las seis filas |
| 10 | columna `Zonal Statistics`, celda de la primera fila, botón `…` | `Select File/Folder…` → carpeta `bustantigo/work/`; en el campo del nombre del fichero, escribir `zonal_`, sin la extensión; tipo de fichero `GPKG files (*.gpkg)` → `Save` | la ventana `Autofill settings` |
| 11 | ventana `Autofill settings` | en la lista `Autofill mode`, elegir `Fill with parameter values`; en la lista `Parameter to use`, elegir `Raster layer` → `OK` | en la columna `Zonal Statistics`, seis rutas, con nombres de fichero de `zonal_ndvi_2021_spring.gpkg` a `zonal_ndvi_2026_summer.gpkg` |
| 12 | tabla | leer cada fila y compararla con la tabla de control de abajo | coinciden las seis filas |
| 13 | debajo de la tabla | comprobar que la casilla `Load layers on completion` está marcada; pulsar `Run`; esperar a que termine el cálculo; pulsar `Close` | en el panel `Layers`, seis capas nuevas `zonal_ndvi_…` |
| 14 | panel `Layers` | clic derecho en la capa `zonal_ndvi_2021_spring` → `Open Attribute Table`; apuntar los valores de las columnas `ndvi_count` y `ndvi_median` de las dos filas; repetirlo con las capas `zonal_ndvi_2021_summer`, `zonal_ndvi_2024_spring`, `zonal_ndvi_2024_summer`, `zonal_ndvi_2026_spring` y `zonal_ndvi_2026_summer` | doce pares de números |

Tabla de control. En las seis filas son iguales: `Input layer`, `ndvi_zones_fixed`; `Raster band`, `Band 1 (Gray)`; `Output column prefix`, `ndvi_`; indicadores, `Count` y `Median`.

| Fila | `Raster layer` | Nombre del fichero en la columna `Zonal Statistics` |
|---|---|---|
| 1 | `ndvi_2021_spring` | `zonal_ndvi_2021_spring.gpkg` |
| 2 | `ndvi_2021_summer` | `zonal_ndvi_2021_summer.gpkg` |
| 3 | `ndvi_2024_spring` | `zonal_ndvi_2024_spring.gpkg` |
| 4 | `ndvi_2024_summer` | `zonal_ndvi_2024_summer.gpkg` |
| 5 | `ndvi_2026_spring` | `zonal_ndvi_2026_spring.gpkg` |
| 6 | `ndvi_2026_summer` | `zonal_ndvi_2026_summer.gpkg` |

![Figura 5. La capa zonal_ndvi_2021_spring en el mapa, con el perímetro azul del área quemada de 2026 dentro; en el panel Layers, seis capas zonal_ndvi.](../../images/ch07-04-05-zonal-layer.jpg)

*Figura 5. El resultado del lote: seis capas `zonal_ndvi_…` en el panel `Layers`. En el mapa, la capa `zonal_ndvi_2021_spring` y el perímetro del área quemada de 2026. Captura de pantalla de la autora, QGIS; mapa de fondo © OpenStreetMap contributors.*

En cada tabla de atributos nos interesan tres columnas. La columna `layer` indica la zona: `land_10km_one`, todo el terreno del estudio; `unburnt_land_10km`, el terreno no quemado. La columna `ndvi_count` contiene el número de celdas con valor, y la columna `ndvi_median`, la mediana del NDVI.

Los valores de las tablas de atributos:

| Fecha | Capa | Celdas con valor, todo el terreno | Mediana, todo el terreno | Celdas con valor, terreno no quemado | Mediana, terreno no quemado |
|---|---|---|---|---|---|
| 20 de mayo de 2021 | `zonal_ndvi_2021_spring` | 9 073 295 | 0,683 | 1 881 450 | 0,687 |
| 25 de agosto de 2021 | `zonal_ndvi_2021_summer` | 9 009 307 | 0,731 | 1 872 564 | 0,731 |
| 1 de junio de 2024 | `zonal_ndvi_2024_spring` | 8 993 712 | 0,729 | 1 848 481 | 0,731 |
| 26 de agosto de 2024 | `zonal_ndvi_2024_summer` | 8 992 524 | 0,739 | 1 873 584 | 0,736 |
| 20 de mayo de 2026 | `zonal_ndvi_2026_spring` | 8 893 906 | 0,698 | 1 861 092 | 0,704 |
| 5 de septiembre de 2026 | `zonal_ndvi_2026_summer` | 9 051 582 | 0,640 | 1 873 626 | 0,646 |

Queda pasar el número de celdas a proporción. La superficie del terreno del estudio es de 5670,9 ha, es decir, 56 709 000 m². La superficie de una celda es 2,5 × 2,5 = 6,25 m². Por tanto, en el terreno del estudio hay 56 709 000 / 6,25 = 9 073 440 celdas. Dividimos el número de celdas con valor entre este número. La altura del Sol en el momento de la toma la tomamos del fichero de metadatos `…_metadata.json`, campo `sun_elevation`.

| Fecha | Altura del Sol | Proporción de celdas del terreno del estudio con valor | Mediana del NDVI, todo el terreno del estudio | Mediana del NDVI, terreno no quemado |
|---|---|---|---|---|
| 20 de mayo de 2021 | 63° | 100,0 % | 0,683 | 0,687 |
| 25 de agosto de 2021 | 48° | 99,3 % | 0,731 | 0,731 |
| 1 de junio de 2024 | 59° | 99,1 % | 0,729 | 0,731 |
| 26 de agosto de 2024 | 55° | 99,1 % | 0,739 | 0,736 |
| 20 de mayo de 2026 | 66° | 98,0 % | 0,698 | 0,704 |
| 5 de septiembre de 2026 | 51° | 99,8 % | 0,640 | 0,646 |

**Comprobación.** Recalculamos una fila. 1 de junio de 2024: 8 993 712 / 9 073 440 = 0,991, es decir, el 99,1 %.

La segunda comprobación se refiere a las zonas. El terreno no quemado ocupa en la malla del estudio 1 881 466 celdas: este número lo obtuvimos al calcular las clases de altura en el terreno no quemado. El 20 de mayo de 2021, en una imagen sin nubes, recibieron valor 1 881 450 celdas de esta zona. La diferencia es de 16 celdas de 1,9 millones. Por tanto, la zona ha seguido siendo la misma después de arreglar la geometría, y el raster de NDVI está en la malla del estudio.

**Qué vimos y qué significa.** Para cada fecha tenemos cuatro números, y todos se han tomado de las tablas de atributos.

Apuntamos la lección en el diario. Abrimos el fichero `bustantigo/log.txt` en un editor de texto y añadimos al final el bloque de abajo, con la fecha del trabajo en lugar de `<date>`. Después guardamos el proyecto: menú `Project` → `Save`.

```
## PlanetScope images for spring and late summer of 2021, 2024, 2026 — <date>
- source: Planet, Education and Research programme (personal research licence; image files stay in data/ and work/, never in the public repository)
- rule written before the search (analysis plan, Changes, 28 Dec evening): one day per window, whole 10 km square covered, clear over the square by eye, closest to 15 May / 31 August
- product: PlanetScope ortho scene, surface reflectance, 4 bands (blue, green, red, nir), UInt16, 3 m, EPSG:32629, clipped to square_10km, with usable data mask (udm2); order f488e06d-0463-4f12-9f95-4d9e54c21c19; data/planet_2026-12-28/
- spring 2021: 20210520_111905_49_2401 (20 May 2021 11:19 UTC, PSB.SD, sun elevation 63.3)
- late summer 2021: 20210825_103018_41_2434 (25 Aug 2021 10:30 UTC, PSB.SD, 48.2); 31 Aug haze inside the square, 28 Aug pale Dove Classic scenes, 26 Aug haze in one of two passes
- spring 2024: 20240601_103324_08_24c3 (1 June 2024 10:33 UTC, PSB.SD, 59.1); no fully clear day with full coverage in the window (9 May cloudy, 29 Apr and 22 Apr clouds inside, 10 Apr haze): the day with one small cloud at the east edge is taken, cloud and shadow masked
- late summer 2024: 20240826_113221_40_2523 (26 Aug 2024 11:32 UTC, PSB.SD, 54.8)
- spring 2026: 20260520_120242_18_24f7 (20 May 2026 12:02 UTC, PSB.SD, 66.2), 44 days after the fire
- late summer 2026: 20260905_111903_78_255f + 20260905_111901_43_255f (5 Sep 2026 11:19 UTC, PSB.SD, 50.7), two scenes of one pass
- layers in the project: ps_<year>_<season> and udm_<year>_<season> (seven scenes; 5 Sep 2026: _a = 20260905_111901_43_255f, _b = 20260905_111903_78_255f)
- NDVI = (nir - red) / (nir + red), only where udm2 band 1 (clear) = 1 and red > 0; GDAL Raster calculator, batch, formula where((C==1)&(B>0),(A.astype(float)-B)/(A.astype(float)+B),-9999), A = band 4, B = band 3, C = udm2 band 1, NoData -9999, Float32: work/ndvi3m_ps_<year>_<season>.tif (seven rasters, 3 m, EPSG:32629)
- Merge of the two rasters of 5 Sep 2026: work/ndvi3m_ps_2026_summer.tif
- Warp (reproject), batch: EPSG:25829, nearest neighbour, 2.5 m, extent of veg_height_2021 (683467.5, 693470.0, 4796950.0, 4806952.5), NoData -9999: work/ndvi_2021_spring.tif, ndvi_2021_summer.tif, ndvi_2024_spring.tif, ndvi_2024_summer.tif, ndvi_2026_spring.tif, ndvi_2026_summer.tif (4001 x 4001)
- zones: land_10km dissolved to one feature (work/land_10km_one.gpkg); Merge vector layers with unburnt_land_10km (EPSG:25829, source fields kept): work/ndvi_zones.gpkg, 2 features; the unburnt feature fails the validity check after the merge (self-intersection); Fix geometries (Structure): work/ndvi_zones_fixed.gpkg
- Zonal statistics, batch of six rows on ndvi_zones_fixed, band 1, prefix ndvi_, Count and Median: work/zonal_ndvi_2021_spring.gpkg, zonal_ndvi_2021_summer.gpkg, zonal_ndvi_2024_spring.gpkg, zonal_ndvi_2024_summer.gpkg, zonal_ndvi_2026_spring.gpkg, zonal_ndvi_2026_summer.gpkg (fields layer, ndvi_count, ndvi_median)
- check of one raster (Raster layer statistics, ndvi3m_ps_2024_spring): MIN 0.073, MAX 0.980, MEAN 0.745, COUNT 11004010 of 11118890 pixels (99.0 %)
- check of the grid: Width 4001, Height 4001, extent 683467.5, 4796950.0 : 693470.0, 4806952.5 for all six rasters; unburnt land 1881450 cells with a value on 20 May 2021 against 1881466 cells of the zone
- cells with a value on the land of the study (9073440 cells = 5670.9 ha / 6.25 m2): 9073295, 9009307, 8993712, 8992524, 8893906, 9051582 (100.0, 99.3, 99.1, 99.1, 98.0, 99.8 %); on unburnt land: 1881450, 1872564, 1848481, 1873584, 1861092, 1873626
- median NDVI on the land of the study: 0.683, 0.731, 0.729, 0.739, 0.698, 0.640; on unburnt land: 0.687, 0.731, 0.731, 0.736, 0.704, 0.646
- quality_category in the scene metadata: test for 20240826_113221_40_2523, standard for the other six
- no threshold and no class of grass or bare ground is set yet
```

## Qué ha salido y qué significa

**Tenemos las seis fechas, y la máscara ha excluido una proporción pequeña de las celdas.** Tienen valor entre el 98,0 y el 100,0 % de las celdas del terreno del estudio.

**En conjunto, la ladera está cubierta de vegetación verde.** La mediana del NDVI está entre 0,68 y 0,74 en cinco fechas, y en la sexta vale 0,64. Recordemos que, en la biblioteca espectral, el suelo desnudo tenía un NDVI de 0,04, y la hierba seca, de 0,15. Así que el suelo desnudo, si lo hay, ocupa menos de la mitad de la superficie: si no, la mediana sería baja.

**Hacia el final del verano, la ladera en su conjunto no pierde verdor.** En 2021 y 2024, la mediana del NDVI a finales de agosto no es menor que la de primavera, sino algo mayor. Esperábamos lo contrario. Una explicación posible es que la mayor parte de la superficie la ocupan plantas que conservan el verde en agosto, mientras que la hierba que amarillea ocupa una parte menor y no influye en la mediana de todo el terreno. Esto solo se puede comprobar celda a celda, en la clase «vegetación baja», y de ello nos ocuparemos más adelante. Desde ahora está claro que la diferencia entre la primavera y el final del verano puede resultar débil.

**El 5 de septiembre de 2026, el NDVI es más bajo que en las demás fechas, también en el terreno no quemado.** La mediana en el terreno no quemado es de 0,646, mientras que a finales del verano de 2021 y 2024 era de 0,731 y 0,736. Como la bajada se observa también donde no hubo incendio, su causa no es el incendio, sino el tiempo de ese año o las particularidades de la propia imagen. Esta observación confirma la regla: los valores umbral hay que determinarlos para cada imagen por separado.

**Qué aporta esto a la investigación.** Cada celda de la malla del estudio tiene ahora seis valores de NDVI, dos por cada uno de los tres años. Junto con la clase de altura, estos datos bastan para dividir, más adelante, la clase «vegetación baja» en hierba y suelo desnudo.

**Limitaciones.**

- En la primavera de 2024 no hubo ningún día sin nubes. Se ha tomado un día con una nube, que ha excluido la máscara.
- Las imágenes de primavera son del 20 de mayo, del 1 de junio y del 20 de mayo: la diferencia de estación llega a doce días.
- La imagen del 26 de agosto de 2024 tiene en los metadatos la categoría de calidad `test`, y las otras seis, `standard`.
- La máscara no excluye las sombras del relieve.
- El brillo de las imágenes difiere, así que los valores de NDVI de fechas distintas no se pueden comparar directamente, celda con celda.
- No todo el mundo tiene acceso a las imágenes PlanetScope.

## Tres preguntas

1. ¿Para qué hace falta una regla de selección, si se puede tomar la imagen que se ve mejor que las demás?

   :::{dropdown} Respuesta
   La que nos parece mejor es la imagen que corresponde a lo que esperamos. Una regla escrita antes de buscar no depende de lo que esperamos.
   :::

2. ¿Por qué a los píxeles bajo una nube se les asigna el valor «sin datos» y no cero?

   :::{dropdown} Respuesta
   El cero es un valor admisible del NDVI; valores próximos a él los tienen el agua y la piedra desnuda. Si se escribiera un cero bajo la nube, esos píxeles no se podrían distinguir de la piedra. El valor «sin datos» dice exactamente que en ese píxel no hay medición.
   :::

3. La mediana del NDVI de todo el terreno en agosto no es menor que en mayo. ¿Se deduce de ello que en la ladera no hay hierba?

   :::{dropdown} Respuesta
   No se deduce. La mediana es un solo número para millones de celdas, y la determina la mayoría de las celdas. La hierba puede ocupar, por ejemplo, la quinta parte de la superficie sin cambiar la mediana.
   :::

## Por qué podemos fiarnos

- **La regla de selección está escrita antes de buscar** y publicada [4]; la excepción es una, y está nombrada.
- **Cada día descartado está apuntado** junto con su motivo.
- **Las siete imágenes las han tomado instrumentos del mismo tipo,** `PSB.SD` (campo `instrument` de los ficheros de metadatos), y pertenecen a un mismo producto: reflectancia de superficie, cuatro bandas.
- **Las nubes las ha excluido la máscara,** no una selección a ojo; la proporción de celdas excluidas está calculada.
- **Cada tabla del procesamiento por lotes se ha cotejado con la tabla de control** antes de ejecutarla: en cada fila, a la imagen le corresponde la máscara del mismo día.
- **La malla se ha comprobado dos veces:** con las propiedades de los rasters, 4001 × 4001 celdas con los mismos límites que los rasters de altura, y con el número de celdas del terreno no quemado, que ha diferido del conocido en 16 de 1 881 466.
- **La geometría de las zonas se ha arreglado, no se ha ocultado:** no hemos desactivado la comprobación de la geometría.
- **Los números finales se han tomado de las tablas de atributos** de las capas `zonal_ndvi_…`, y una fila se ha recalculado a mano.
- **Qué no se ha comprobado.** Cómo de precisa es la máscara con bruma fina. Qué significa para los valores del NDVI la categoría de calidad `test` de la imagen del 26 de agosto de 2024. Cuánto difiere el brillo de las imágenes: lo mostrarán más adelante las áreas de referencia.

## Dato curioso

Los satélites PlanetScope son mucho más pequeños que el satélite Sentinel-2, y la imagen de cada uno tiene menos bandas espectrales que la de Sentinel-2. La ventaja de la constelación está en otra cosa: entre todos, los satélites fotografían cada lugar casi a diario [3]. Cuanto más frecuentes son las tomas, más probable es que en una ventana dada haya un día sin nubes.

## Trucos de programador

- **La regla se escribe antes que los datos.** Un criterio de selección fijado de antemano es una parte del método igual que la fórmula.
- **Es mejor no tener valor que tener un valor equivocado.** A una celda de la que no hay medición no se le asigna ningún número.
- **Un factor común no hace falta quitarlo si se simplifica.** El NDVI es el mismo tanto si se calcula con proporciones como con números enteros con un factor común.
- **Primero el cálculo, después el cambio de malla.** El NDVI se ha calculado en la malla original de la imagen, y a la malla del estudio solo se ha llevado el resultado.
- **Una misma fórmula para todas las filas del lote.** Las letras con las que se designan los rasters permiten cambiar solo las capas de entrada sin reescribir la expresión.
- **Los nombres de las capas son parte del método.** Unos nombres cortos y sin repeticiones permiten que el programa componga solo los nombres de los resultados, y que nosotros comprobemos la tabla del lote de un vistazo.
- **Un mensaje de error de geometría se arregla, no se desactiva.** Una comprobación desactivada deja de proteger también todos los cálculos siguientes.

## Términos nuevos

| Término | Significado |
|---|---|
| PlanetScope | constelación de satélites pequeños de la empresa Planet: resolución espacial de unos 3 m, tomas casi diarias |
| índice de vegetación NDVI | indicador de la cantidad de vegetación verde: (NIR − Red) / (NIR + Red), con valores de −1 a 1 |
| reflectancia de superficie (surface reflectance) | la proporción de la luz incidente que refleja la superficie del terreno, después de la corrección atmosférica |
| corrección atmosférica | la eliminación del efecto de la atmósfera sobre la reflectancia medida |
| máscara de datos utilizables (UDM2) | un raster que acompaña a la imagen: en él están marcados los píxeles limpios y los que tienen nube, bruma o sombra |
| remuestreo | llevar los valores de un raster a otra malla |
| método del vecino más próximo | manera de remuestrear en la que la celda recibe el valor del píxel original más próximo, sin promediar |
| estadística zonal | el resumen de los valores de un raster dentro de un polígono |
| mediana | el valor por debajo del cual está la mitad de las celdas y por encima del cual está la otra mitad |
| valor umbral | el valor de un indicador con el que las celdas se dividen en dos clases |

## Errores posibles

- **Al hacer el pedido se descuentan varios miles de kilómetros cuadrados.** No está activado el recorte `Clip`. Ese pedido no se debe confirmar.
- **El NDVI es mayor que 1 o menor que −1.** En las columnas de los números de banda están intercambiados `4` y `3`, o en la fórmula faltan paréntesis.
- **El raster de NDVI está vacío entero.** En la columna `Number of raster band for C` no está la primera banda, o en la columna `Input layer C` se ha elegido una imagen en lugar de una máscara.
- **En el sitio de la nube hay valores.** En la columna `Input layer C` se ha elegido la máscara de otra fecha.
- **En la columna `Input layer A` hay ocho filas, y en la primera hay una capa ajena.** Las siete imágenes se han añadido con `Select from Open Layers…`, y en la primera fila se ha quedado la capa que puso QGIS. Hay que hacer clic en el número de la primera fila, a la izquierda, y pulsar el icono `Remove row(s)`.
- **En la columna del resultado, en lugar de nombres cortos, hay nombres con una larga serie de letras y números.** En el proyecto hay dos capas con el mismo nombre, y QGIS ha puesto el identificador interno de la capa. Hay que cerrar la ventana, cambiar el nombre de la capa sobrante o quitarla y rellenar la tabla de nuevo.
- **En la ventana de procesamiento por lotes de `Warp (reproject)` no está la columna `Georeferenced extents of output file to be created`.** No se ha pulsado el icono `Toggle advanced mode`.
- **Después de `Warp (reproject)`, el raster no mide 4001 × 4001.** Los límites no se han dado, o no se han dado en todas las filas, o la resolución es distinta de `2.5`.
- **`Zonal statistics` se para con el mensaje `has invalid geometry`.** En la columna `Input layer` se ha elegido la capa `ndvi_zones` en lugar de `ndvi_zones_fixed`.
- **En la tabla de la capa `zonal_ndvi_…` hay más de dos filas.** En la columna `Input layer` se ha elegido la capa `land_10km`.
- **En la tabla de la capa `zonal_ndvi_…` están las columnas `ndvi_sum` y `ndvi_mean`, y no está la columna `ndvi_median`.** En la columna `Statistics to calculate` se han quedado los indicadores marcados por defecto.
- **El nombre del fichero tiene una extensión doble, por ejemplo `.tiff.tif`.** La extensión se ha escrito a mano. En el campo del nombre escribimos solo el nombre; la extensión la añade QGIS según el tipo de fichero elegido.

## Ejercicio

Examinamos el área quemada de 2026. Damos a las capas `ndvi_2024_spring` y `ndvi_2026_spring` la misma escala de colores, `Spectral`, con los mismos `Min` y `Max`; activamos el perímetro `effis_294223` y desmarcamos y volvemos a marcar varias veces la capa de arriba de las dos. ¿En qué se diferencian las dos imágenes dentro del perímetro? Todavía no apuntamos valores numéricos del área quemada: los umbrales aún no están determinados.

:::{dropdown} Respuesta
En la primavera de 2024, el terreno de la futura área quemada no se distingue de las laderas vecinas. En la primavera de 2026, mes y medio después del incendio, destaca como una zona de NDVI bajo dentro del perímetro: la vegetación verde del área quemada todavía no se ha recuperado.
:::

## Lo que ya sabemos hacer

- Elegir imágenes con una regla escrita de antemano.
- Pedir imágenes PlanetScope recortadas por el área de interés.
- Calcular el NDVI y excluir las nubes con una máscara.
- Hacer un cálculo para varios rasters por lotes con una sola fórmula, y cotejar la tabla del lote antes de ejecutarla.
- Llevar un raster a la malla del estudio con el método del vecino más próximo.
- Preparar una capa de zonas, arreglar su geometría, calcular estadísticas zonales y entender qué no muestra la mediana.

## Qué hemos guardado

| Fichero | Carpeta |
|---|---|
| siete imágenes PlanetScope con sus máscaras y metadatos | `bustantigo/data/planet_<date>/` |
| `ndvi3m_ps_…tif`: ocho rasters de NDVI en la malla de las imágenes | `bustantigo/work/` |
| `ndvi_2021_spring.tif` … `ndvi_2026_summer.tif`: seis rasters de NDVI en la malla del estudio | `bustantigo/work/` |
| `land_10km_one.gpkg`, `ndvi_zones.gpkg`, `ndvi_zones_fixed.gpkg`: las zonas | `bustantigo/work/` |
| `zonal_ndvi_2021_spring.gpkg` … `zonal_ndvi_2026_summer.gpkg`: seis capas con estadísticas | `bustantigo/work/` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

1. Lectura de apoyo: documentación de QGIS, apartado «The batch processing interface»: <https://docs.qgis.org/latest/en/docs/user_manual/processing/batch.html> (consultado el 29 de diciembre de 2026); los nombres de las columnas, los botones y las opciones de menú se han cotejado en QGIS 4.4.0.
2. Planet. Terms of Service for the Education and Research Program (versión del 10 de mayo de 2023), <https://assets.planet.com/docs/E&R_Basic_ToS_Revised_May_2023.pdf> ; normas de publicación: support.planet.com, «Dataset Sharing Guidelines for the Education and Research Basic Program» — consultado el 27 de diciembre de 2026.
3. Planet. PlanetScope: documentación del producto, <https://docs.planet.com/data/imagery/planetscope/> — consultado el 28 de diciembre de 2026.
4. Repositorio del proyecto: plan de la investigación, `research/analysis-plan.md`, apartado 8.4 y *Changes* del 28 de diciembre de 2026.
5. Planet. Usable Data Mask, <https://docs.planet.com/data/imagery/udm/> — consultado el 28 de diciembre de 2026.
6. Planet. Search and Preview Imagery; Order Imagery, <https://docs.planet.com/platform/get-started/access-data/search-and-preview/> , <https://docs.planet.com/platform/get-started/access-data/order-imagery/> — consultado el 28 de diciembre de 2026.
7. Repositorio del proyecto: registro de datos, `research/data-register.md`, apartado de las imágenes PlanetScope.
