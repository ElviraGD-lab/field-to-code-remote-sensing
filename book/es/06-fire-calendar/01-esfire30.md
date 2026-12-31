---
title: "6.1 ESFire30: un historial de incendios ya hecho"
---

> **Ruta de la investigación.** Etapa 6 de 8: calendario del fuego. El método está comprobado: el mapa del incendio de 2026 ha encontrado toda la zona quemada entre los puntos de comprobación, y de lo que ha llamado zona quemada, el 98,5 % ardió de verdad. Hoy tomamos un mapa ya hecho de las zonas quemadas de España de 1985 a 2025, ESFire30, y lo comprobamos en nuestra tierra, en Allande y Tineo. El paso siguiente es contar cuántas veces y cuándo ardió cada sitio.

## Dónde estamos

Sabemos encontrar una zona quemada con dos imágenes y sabemos cuánto nos equivocamos al hacerlo. Pero nuestra pregunta es sobre los incendios repetidos. Para responderla hace falta la historia del fuego de muchos años: dónde ardió en 1989, dónde en 2005, dónde en 2017.

Hacer esa historia nosotros mismos supondría repetir toda la comprobación del método para cada año desde 1985: elegir las imágenes Landsat, ponerlas en una malla, calcular el índice, trazar el umbral, comprobar. Son cuarenta mapas. Ese trabajo ya está hecho y publicado: el conjunto ESFire30, las zonas quemadas de la España peninsular año por año [1, 2]. Nuestra tarea hoy no es creérnoslo sin más, sino comprobar cómo ve nuestra tierra.

## Para qué sirve a la investigación

Las tres respuestas de la investigación se apoyan en la historia del fuego. Para entender si vuelve el matorral, hay que saber cuántos años han pasado desde el incendio. Para comparar un sitio que ardió una vez con otro que ardió tres, hay que saber cuántas veces ardió cada sitio.

Si la historia miente, mienten también las respuestas. Un sitio con un incendio omitido caerá entre los que «ardieron una vez» en lugar de entre los de «dos», y la diferencia entre los grupos se difuminará. Por eso, antes de contar, tenemos que saber qué omite la historia, qué se inventa y con qué frecuencia.

## Qué tendremos al final

- El fichero `work/esfire30_search.gpkg`: todos los incendios de ESFire30 de 1985–2025 que tocan Allande y Tineo, con el campo `year`. Sobre él se apoya todo el recuento posterior.
- Los ficheros de la comprobación: `effis_search.gpkg`, `effis_x_esfire.gpkg`, `effis_missed.gpkg`, `viirs_search.gpkg` y `viirs_far.gpkg`.
- La respuesta a qué proporción de las zonas quemadas de EFFIS de 2016–2025 ha encontrado ESFire30 con el mismo año y en el mismo sitio.
- La lista de las zonas quemadas de EFFIS que no están en ESFire30, y las más grandes de ellas, en las imágenes.
- Los puntos de fuego VIIRS alrededor de los cuales no hay en ESFire30 ninguna zona quemada en todos los años.
- La decisión sobre cómo usar la historia a partir de aquí.
- Una anotación en el diario del proyecto.

Lo que aprendemos a hacer: tomar un conjunto de datos ya hecho, leerlo, juntarlo en una sola capa y comprobarlo con fuentes independientes: otra base, los puntos de fuego y las imágenes.

## Preparación

- QGIS con el proyecto `bustantigo/project_qgis/bustantigo.qgz`. En el proyecto tienen que estar las capas `modis.ba.poly`, `ideas_concejos — concejos` y `viirs_spain`.
- Una cuenta de Copernicus Browser (ya la tenemos).
- Unos 50 MB de espacio en el disco.
- Tiempo: dos horas.

## Investigación

### Qué es ESFire30

ESFire30 lo hicieron en la Universidad de Alcalá [1]. Es un mapa de las zonas quemadas de toda la España peninsular hecho con imágenes Landsat de 30 m de píxel, por separado para cada año de 1985 a 2025.

Cómo se obtuvo, a grandes rasgos. Para cada píxel se toma, dentro del año, la imagen sin nubes en la que NBR es más bajo: el momento en que el sitio parece más «quemado». Con esas imágenes se monta una composición anual. Un programa entrenado con los incendios de 2017 marca en ella los píxeles quemados. Los píxeles quemados vecinos con fechas que no se separan más de 16 días se juntan en una sola mancha: un incendio. Las manchas de menos de 5 ha se descartan [1].

El principio ya lo conocemos: es el mismo NBR y la misma regla de «la zona quemada se busca por la caída», solo que en cuarenta años y con un único método para todos los años. Esto último es lo más importante. Si la historia de cada año se hubiera hecho con un método distinto, no podríamos distinguir un cambio real en los incendios de un cambio en el método.

### Qué se sabe ya de él

Los autores comprobaron el mapa en tres áreas de España en cinco años: 1985, 1994, 2002, 2017 y 2022 [1]. Una de las áreas está en Galicia, vecina de Asturias, con incendios de pasto igual de pequeños. Allí el mapa omitió el 24 % de la superficie quemada y dibujó de más un 1,2 %. En las tres áreas juntas: omitió el 29 %, y de más, un 0,6 %.

De ahí lo principal: casi todo lo que está dibujado son zonas quemadas de verdad, pero una parte apreciable de las zonas quemadas no está dibujada. En Galicia, donde peor coincidió el mapa con la verdad fue en 1985 y 2002, y donde mejor, en 2017 y 2022 [1].

Los autores también advierten con honestidad: todavía no han comprobado cada incendio por separado [1]. Es decir, no se sabe cómo ve ESFire30 los incendios de nuestras laderas en concreto. Eso es lo que vamos a comprobar.

### Con qué comprobarlo

Aquí no podemos comprobarlo con nuestras propias etiquetas, como el mapa de 2026: cuarenta años no se etiquetan a mano. Hay tres fuentes independientes, y cada una tiene su fuerza.

1. **Los perímetros de EFFIS.** La base europea de zonas quemadas, hecha con otros satélites y de otra manera. Nuestro fichero de EFFIS empieza en febrero de 2016. Es decir, podemos comparar los años 2016–2025: dónde ve EFFIS zona quemada y ESFire30 no, y al revés.
2. **Los puntos de fuego VIIRS**, desde 2012. No son zonas quemadas, sino fuego ardiendo en el momento del paso del satélite. Si VIIRS vio fuego donde ESFire30 no ha dibujado ninguna zona quemada en cuarenta años, es motivo para mirar con atención.
3. **Las imágenes.** Donde las fuentes no se ponen de acuerdo, juzgan las imágenes Sentinel-2 de antes y de después.

Ni EFFIS ni VIIRS son la verdad absoluta. EFFIS tiene sus omisiones y sus errores de perímetro; un punto VIIRS es el centro de un píxel de 375 m. Por eso un desacuerdo no es una sentencia contra ESFire30, sino un sitio al que hay que mirar.

### Cómo comparar con EFFIS con honestidad

Tres reglas.

- **El mismo terreno.** Las dos capas las recortamos por el límite de Allande y Tineo. Si no, un incendio que está a medias en el concejo vecino no se compararía entero.
- **El mismo año.** Nuestras laderas arden una y otra vez. Si una zona quemada de EFFIS de 2021 está en un sitio donde ESFire30 ha dibujado una zona quemada de 2020, no es el mismo incendio. Solo contamos como coincidencia el mismo año.
- **La misma medida.** La superficie de la zona quemada de EFFIS que han cubierto las zonas quemadas de ESFire30 del mismo año la dividimos entre toda la superficie de las zonas quemadas de EFFIS. Es la proporción que ESFire30 confirma.

Hay una cosa que conviene tener presente desde el principio. El perímetro de EFFIS es un límite trazado alrededor del incendio, con los islotes no quemados de dentro incluidos. ESFire30 cuenta cada píxel de 30 m. Por eso, ni siquiera un ESFire30 perfecto cubriría EFFIS al cien por cien.

### Qué hacer con los desacuerdos que encontremos

No redibujar nada. Los desacuerdos los apuntamos y los tenemos en cuenta en las conclusiones, pero la historia la tomamos tal como está.

¿Por qué no completar ESFire30 con los perímetros de EFFIS allí donde haya omitido algo? Porque solo se pueden completar los años desde 2016. Entonces la historia de los últimos diez años quedaría más completa que la de los primeros treinta, y en los años recientes veríamos «más incendios» solo porque habríamos mirado mejor. Una misma vara de medir para todos los años importa más.

### Qué nos puede engañar

- **Ficheros distintos, estructura distinta.** Un conjunto ya hecho se reúne durante años, y los ficheros pueden ser diferentes. Hay que verlo antes de juntarlos, no después.
- **El año del incendio.** Un incendio de finales de diciembre o principios de enero puede caer en el año equivocado: la composición anual toma la imagen más «quemada» del año.
- **Los incendios pequeños.** Las manchas de menos de 5 ha no están en ESFire30 por definición.
- **El perímetro de EFFIS también es el mapa de alguien.** Sus errores los podemos atribuir por error a ESFire30. Por eso los casos dudosos los miramos en las imágenes.

## Todo el camino de la lección en un relato

Antes de pulsar ningún botón, recorramos el camino entero con palabras. Después, en cada paso se entenderá en qué punto de ese camino estamos.

**Primero lo descargamos y lo leemos.** Descargamos ESFire30 y, antes que nada, miramos cómo está hecho. Son cuarenta y un ficheros, uno por año. Resulta que los ficheros no son iguales: los años antiguos están en metros de un sistema de coordenadas, los dos últimos, en grados, y el campo de la superficie tiene tres nombres distintos. Si no lo hubiéramos visto, podríamos, por ejemplo, haber sumado superficies de campos distintos y obtener un error silencioso. Una lección para siempre: los datos ajenos primero se leen y después se calculan.

**Después los juntamos en una sola capa.** Cuarenta y un ficheros son incómodos de comparar por separado, así que los juntamos en una sola capa y la pasamos enseguida a los metros de nuestro proyecto. Del nombre del fichero (`BA_1997`) sacamos un campo numérico con el año: es el eje de toda la historia. Nos quedamos solo con los incendios que tocan Allande y Tineo: según el plan de la investigación, el área de estudio la elegiremos dentro de esos dos concejos. Un incendio que sale del límite lo tomamos entero, porque es un solo incendio.

**La primera comprobación, con EFFIS.** EFFIS es otra base de zonas quemadas, hecha de otra manera, y existe desde 2016. Para que la comparación sea honesta, las dos bases tienen que estar en el mismo terreno (recortamos EFFIS por el límite de Allande y Tineo), en las mismas unidades (pasamos EFFIS a metros) y compararse en el mismo año (nuestras laderas arden una y otra vez, y una zona quemada de otro año en el mismo sitio es otro incendio). Cortamos cada zona quemada de EFFIS con las zonas quemadas de ESFire30. Cada trozo conoce los dos años: el año según EFFIS y el año según ESFire30. Nos quedamos con los trozos en los que los años coinciden y sumamos su superficie. La dividimos entre toda la superficie de las zonas quemadas de EFFIS y obtenemos la proporción que ESFire30 confirma: el 73,5 %.

¿Por qué no el cien por cien? En parte, porque el perímetro de EFFIS rodea el incendio con los islotes no quemados incluidos, y ESFire30 solo dibuja los píxeles quemados. En parte, porque ESFire30 de verdad omite algo: los propios autores calcularon en Galicia un 24 % de superficie omitida. Nuestra proporción sin cubrir, el 26,5 %, es del mismo orden.

**Después buscamos los incendios omitidos enteros.** La proporción de superficie no dice si se han omitido los bordes de los incendios grandes o incendios enteros. Por eso hacemos la lista de las zonas quemadas de EFFIS que ESFire30 ha encontrado aunque sea con un trocito, la aplicamos a todas las zonas quemadas de EFFIS y miramos lo que no ha encajado. Son 59 de 210, pero su superficie es solo el 2,2 %: son sobre todo zonas quemadas pequeñas, muchas de menos de 5 hectáreas, y esas ESFire30 no las dibuja por su propia regla.

**La segunda comprobación, con los puntos de fuego VIIRS.** EFFIS empieza en 2016, y VIIRS, en 2012, así que los puntos de fuego comprueban cuatro años más. Buscamos fuego donde en ESFire30, en todos los cuarenta años, no hay ninguna zona quemada a menos de 375 metros. Esos puntos son 25 de 2922, y más de la mitad, de los días de la gran ola de incendios de marzo de 2023. Es decir, ESFire30 rara vez omite sitios enteros con fuego.

**La tercera comprobación, las imágenes.** Donde las bases no se ponen de acuerdo, deciden las imágenes de antes y de después. Miramos tres casos dudosos y obtenemos tres respuestas distintas. El incendio de 2016 que no está en EFFIS sí está en las imágenes: tiene razón ESFire30. La zona quemada de abril de 2021 está en las imágenes, pero no en ESFire30: ESFire30 la ha omitido. En la zona quemada de febrero de 2019, el perímetro de EFFIS no está dibujado sobre terreno quemado, y el fuego estuvo al lado: se ha equivocado EFFIS. Es decir, ninguna base es la verdad absoluta, y no se puede arreglar una con la otra.

**La decisión.** La historia de ESFire30 la tomamos tal como está, la misma para los cuarenta años, y no redibujamos nada. El número de incendios de cada sitio lo llamaremos «al menos». Este error solo actúa en un sentido: solo puede suavizar la diferencia entre los sitios que ardieron una vez y los que ardieron muchas, pero no inventarla. Si encontramos una diferencia, es real. Con este fichero, `esfire30_search`, contaremos después cuántas veces y cuándo ardió cada sitio.

## Cómo se hace

### Paso 1. Descargamos ESFire30

**Qué hacemos y para qué.** Tomamos el conjunto de la fuente original: la página de los autores en el archivo Zenodo. No una copia de una web ajena: solo los autores tienen con seguridad la última versión y la licencia correcta. La versión y la fecha las apuntaremos en el diario, para que dentro de un año cualquiera pueda tomar exactamente los mismos datos.

**Datos**

- ESFire30, versión 3, del 26 de mayo de 2026; Ochoa, Khairoun, Rodado Coello y Chuvieco (Universidad de Alcalá). Licencia CC BY 4.0: se puede usar y publicar trabajos derivados citando la fuente [2].

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | navegador | abrir https://doi.org/10.5281/zenodo.20257001 | la página del conjunto ESFire30, versión v3 |
| 2 | página, apartado `Files` | en el fichero `ESFire30_1985_2025.zip`, pulsar `Download` | descargado un fichero de 22,7 MB |
| 3 | gestor de archivos (en macOS, Finder; en Windows, el Explorador de archivos; en Linux, el gestor de archivos) | crear la carpeta `bustantigo/data/esfire30_<date>/`, donde `<date>` es la fecha de hoy con la forma `2026-12-25` | una carpeta vacía |
| 4 | gestor de archivos | mover allí `ESFire30_1985_2025.zip` | el archivo, en la carpeta |
| 5 | gestor de archivos | descomprimir el archivo: en macOS, doble clic; en Windows, botón derecho → `Extract All…`; en Linux, botón derecho → `Extract Here` | junto al archivo, la carpeta `ESFire30_1985_2025` |

El segundo fichero de la misma página, `ESFire30_2001_2025.zip`, son las mismas zonas quemadas con fechas del satélite MODIS. Nos basta con el año, así que no lo necesitamos.

**Qué vimos.** En la carpeta `ESFire30_1985_2025`, cada año tiene varios ficheros con el mismo nombre: `BA_1985.shp`, `BA_1985.dbf`, `BA_1985.shx` y otros. Es el formato shapefile: una capa son varios ficheros juntos, y solo funcionan juntos. Los años van de `BA_1985` a `BA_2025`: cuarenta y uno. Es decir, la historia no llega en una sola capa, sino en cuarenta y una, y tendremos que juntarlas en una.

### Paso 2. Un proyecto nuevo vacío y cuarenta y una capas

**Qué hacemos y para qué.** Juntaremos las capas con la herramienta `Merge vector layers`, que ya conocemos. En su ventana hay que marcar cada capa con una casilla. Nuestro proyecto tiene decenas de capas, y buscar entre ellas cuarenta y una lleva tiempo y es fácil equivocarse. Por eso abrimos un proyecto nuevo vacío: una mesa de trabajo limpia para una sola operación. En él solo estarán las capas de ESFire30, y se pueden marcar con un solo botón. El resultado lo guardaremos en un fichero y volveremos a nuestro proyecto.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Project` | `Save` | el proyecto `bustantigo`, guardado |
| 2 | menú `Project` | `New` | un proyecto vacío, sin capas |
| 3 | panel `Browser` (si no está: `View` → `Panels` → `Browser`) | llegar hasta la carpeta `bustantigo/data/esfire30_<date>/ESFire30_1985_2025` y desplegarla con la flecha | la lista de capas `BA_1985`, `BA_1986`… `BA_2025` |
| 4 | panel `Browser` | clic en `BA_1985` y después, con `Shift` pulsado, en `BA_2025` | seleccionadas las cuarenta y una capas |
| 5 | panel `Browser` | botón derecho en la selección → `Add Selected Layers to Project` | en el panel `Layers`, cuarenta y una capas |
| 6 | si aparece la ventana para elegir la transformación de coordenadas | `OK` | la ventana se ha cerrado |

**Qué vimos.** En el panel `Layers` hay exactamente cuarenta y una capas con los nombres `BA_<year>`, y nada más. El panel `Browser` muestra un shapefile en una sola línea, aunque en el disco sean varios ficheros; por eso es más cómodo seleccionar aquí que en el gestor de archivos.

![Figura 1. Un proyecto nuevo de QGIS: en el panel Layers, las capas BA_1985 … BA_2025; en el mapa, las zonas quemadas de ESFire30 en toda España](../../images/ch06-01-forty-one-layers.jpg)

*Figura 1. Cuarenta y un años de incendios de España en un proyecto vacío. Captura de pantalla de la autora, QGIS. Datos: ESFire30 (Ochoa et al. 2026).*

### Paso 3. Leemos el conjunto antes de juntarlo

**Qué hacemos y para qué.** Antes de juntar ficheros ajenos, miramos si están hechos igual: en qué sistema de coordenadas están y qué campos tienen. Basta con abrir el primer año, el último y el penúltimo. Si los ficheros son distintos, lo sabremos ahora, y no por unos números extraños al final del trabajo.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `BA_1985` → `Properties…` → pestaña `Information` | la información de la capa |
| 2 | pestaña `Information` | buscar el sistema de coordenadas y el número de objetos | `EPSG:25830`; `12672` objetos |
| 3 | la misma pestaña, apartado de los campos | leer los campos | un solo campo, `area_ha`: la superficie del incendio en hectáreas |
| 4 | ventana | `OK` | la ventana, cerrada |
| 5 | panel `Layers` | botón derecho en `BA_2025` → `Properties…` → pestaña `Information` | la información de la capa |
| 6 | pestaña `Information` | sistema de coordenadas, número de objetos y campos | `EPSG:4326`; `2428` objetos; un solo campo, `value1` |
| 7 | ventana | `OK` | la ventana, cerrada |
| 8 | panel `Layers` | lo mismo con `BA_2024` | `EPSG:4326`; campo `area_ha1` |

**Qué vimos y qué significa.** Los ficheros de 1985–2023 están en `EPSG:25830`, metros del huso UTM 30, y los de 2024 y 2025, en grados, `EPSG:4326`. El campo de la superficie tiene tres nombres: `area_ha`, `area_ha1` y `value1`.

¿Qué hacemos con esto? Los distintos sistemas de coordenadas no son un problema: al juntarlas fijaremos uno, y QGIS pasará a él todas las capas. Y los campos de superficie ajenos, simplemente, no los usaremos: las superficies las calculamos siempre nosotros, en un solo sistema y con una sola fórmula. Si hubiéramos sumado superficies de `area_ha` y de `value1` sin saber que son lo mismo, el error habría pasado en silencio: es precisamente de esos errores de lo que protege leer los datos antes de trabajar.

### Paso 4. Juntamos los cuarenta y un años

**Qué hacemos y para qué.** Juntamos todos los años en una sola capa. Fijamos enseguida el sistema de coordenadas de nuestro proyecto, `EPSG:32629`: metros del huso UTM 29, en el que están todas nuestras capas. Así las superficies y las distancias estarán en metros, y ESFire30 caerá en el mapa justo donde EFFIS, los puntos VIIRS y nuestra zona quemada de 2026. La herramienta añadirá sola el campo `layer` con el nombre del fichero: de él sacaremos después el año.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Processing` | `Toolbox` (en macOS, `Cmd+Alt+T`; en Windows y Linux, `Ctrl+Alt+T`) | el panel `Processing Toolbox` |
| 2 | cuadro de búsqueda del panel | escribir `merge`; en el grupo `Vector general`, doble clic en `Merge vector layers` | la ventana `Merge Vector Layers` |
| 3 | `Input layers`, botón `…` | `Select All` | marcadas las cuarenta y una capas |
| 4 | la misma ventana | `OK` | en el campo, `41 input(s) selected` |
| 5 | `Destination CRS`, icono para elegir el sistema, a la derecha | buscar `EPSG:32629 - WGS 84 / UTM zone 29N` → `OK` | en el campo, `EPSG:32629` |
| 6 | `Add source layer information (layer name and path)` | está marcada; dejarla así | |
| 7 | `Merged` | dejar `[Create temporary layer]` | |
| 8 | ventana | `Run`; esperar el mensaje de que ha terminado, abajo en la ventana (de unos segundos a un minuto), y después `Close` | una capa temporal, `Merged` |
| 9 | panel `Layers` | botón derecho en `Merged` → `Show Feature Count` | `[128685]` |

La capa `Merged` la dejamos temporal: es toda España, y no tenemos por qué guardarla. De ella vamos a recortar ahora nuestra tierra, y lo que guardaremos en un fichero será eso.

**Qué vimos.** 128 685 incendios en toda España en cuarenta y un años. En la tabla de la capa `Merged`, los campos `area_ha`, `area_ha1`, `value1`, `layer` y `path`. La herramienta ha puesto juntos los tres campos de superficie, y en cada incendio solo está relleno el campo de su año. El campo `layer` guarda el nombre del fichero: `BA_1985`… `BA_2025`. Ahora cada incendio tiene su año, de momento como texto.

![Figura 2. La ventana Merge Vector Layers: Input layers — 41 input(s) selected; Destination CRS EPSG:32629 - WGS 84 / UTM zone 29N; la casilla Add source layer information (layer name and path) marcada; Merged — [Create temporary layer]](../../images/ch06-01-merge.jpg)

*Figura 2. Juntamos las cuarenta y una capas en una. Captura de pantalla de la autora, QGIS.*

### Paso 5. El límite de búsqueda: Allande y Tineo

**Qué hacemos y para qué.** No necesitamos toda España. Según el plan de la investigación, el área para las respuestas se elige dentro de Allande y Tineo, así que la historia la tomamos de estos dos concejos enteros. Para que la herramienta tome solo esos dos, los seleccionamos en la capa de límites de los concejos, igual que antes seleccionábamos objetos con una expresión.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Browser` | llegar hasta `bustantigo/data/ideas_<date>/ideas_concejos.gpkg`, desplegarlo, botón derecho en `concejos` → `Add Layer to Project` | la capa `concejos` (puede llamarse `ideas_concejos — concejos`) |
| 2 | panel `Layers` | seleccionar la capa de concejos | |
| 3 | menú `Edit` → `Select` | `Select Features by Expression…` | la ventana de expresiones |
| 4 | cuadro izquierdo de la ventana | escribir `"CONCEJO" IN ('ALLANDE', 'TINEO')` | |
| 5 | ventana | `Select Features` y después `Close` | en el mapa, seleccionados los dos concejos |

`IN` significa «uno de los de la lista»: se seleccionan los concejos que en el campo `CONCEJO` tienen `ALLANDE` o `TINEO`. En ese campo los nombres están en mayúsculas, así que nosotros también los escribimos en mayúsculas.

**Qué vimos.** Botón derecho en la capa de concejos → `Open Attribute Table`: en el título, `Selected: 2`. El límite de búsqueda está listo.

![Figura 3. La ventana Select by Expression de la capa concejos: la expresión "CONCEJO" IN ('ALLANDE', 'TINEO')](../../images/ch06-01-select-concejos.jpg)

*Figura 3. Seleccionamos Allande y Tineo. Captura de pantalla de la autora, QGIS.*

![Figura 4. La tabla de la capa concejos: en el título, Selected: 2; seleccionadas las filas ALLANDE y TINEO](../../images/ch06-01-two-concejos.jpg)

*Figura 4. Hay dos concejos seleccionados. Captura de pantalla de la autora, QGIS.*

### Paso 6. Los incendios que tocan Allande y Tineo

**Qué hacemos y para qué.** De todos los incendios de España tomamos los que están, aunque sea por un borde, en Allande o en Tineo. Los tomamos enteros, sin recortarlos por el límite: un incendio que entra en el concejo vecino sigue siendo un solo incendio, y su superficie y su forma nos servirán. Esta capa es el resultado principal de la lección, así que la guardamos enseguida en un fichero.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `extract by location`; en el grupo `Vector selection`, doble clic en `Extract by location` | la ventana `Extract by Location` |
| 2 | `Extract features from` | `Merged` | |
| 3 | `Where the features (geometric predicate)` | marcar solo `intersect` | |
| 4 | `By comparing to the features from` | la capa de concejos; debajo, marcar `Selected features only` | se tomarán solo Allande y Tineo |
| 5 | `Extracted (location)`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `esfire30_search`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 6 | ventana | `Run` y después `Close` | una capa nueva, `esfire30_search` |
| 7 | panel `Layers` | botón derecho en `esfire30_search` → `Show Feature Count` | `[2669]` |

`intersect` significa «se cruza»: un incendio entra en la selección si tiene con Allande o con Tineo al menos un punto en común.

**Qué vimos.** 2669 incendios de los 128 685 de toda España tocan nuestra tierra. La capa está en `EPSG:32629`: botón derecho → `Properties…` → `Information`. Esta es la historia del fuego de Allande y Tineo en cuarenta y un años, de momento sin comprobar.

![Figura 5. La ventana Extract by Location: Extract features from Merged; solo marcada la casilla intersect; By comparing to the features from ideas_concejos — concejos, con la casilla Selected features only; Extracted (location) — esfire30_search.gpkg en la carpeta bustantigo/work](../../images/ch06-01-extract-by-location.jpg)

*Figura 5. Tomamos los incendios que tocan nuestro terreno. Captura de pantalla de la autora, QGIS.*

### Paso 7. Volvemos a nuestro proyecto

**Qué hacemos y para qué.** La mesa de trabajo ya no hace falta: la historia está guardada en un fichero. La cerramos sin guardar y abrimos nuestro proyecto, donde están EFFIS, los puntos VIIRS y todo lo demás con lo que vamos a cotejar.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | menú `Project` | `Close`; cuando pregunte si guardar, `Discard` | la ventana de QGIS vacía; el fichero `esfire30_search.gpkg` sigue en el disco |
| 2 | menú `Project` → `Open Recent` | `bustantigo.qgz` | nuestro proyecto, con todas sus capas |
| 3 | panel `Browser` | llegar hasta `bustantigo/work/esfire30_search.gpkg`, botón derecho en la capa que hay dentro → `Add Layer to Project` | la capa `esfire30_search`, en el proyecto |

**Qué vimos.** La capa temporal `Merged` ha desaparecido junto con el proyecto de trabajo, y así está pensado: no necesitamos toda España, y los ficheros de partida siguen intactos en `data/`. Nuestro proyecto tiene ahora la historia del fuego.

### Paso 8. El campo del año

**Qué hacemos y para qué.** El año del incendio está ahora escondido en el texto `BA_1997`. Con un texto no se puede comparar «mayor o menor», ni comprobar si coincide con el año de EFFIS. Lo convertimos en un número, en un campo aparte, `year`. Es el eje de toda la historia: con él compararemos hoy las bases, y después calcularemos cuántos años han pasado desde el incendio.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `esfire30_search` → `Open Attribute Table` | la tabla de la capa |
| 2 | menú `Layer` | `Toggle Editing` | el icono del lápiz, pulsado |
| 3 | barra de la tabla | `Open Field Calculator` (el icono del ábaco) | la ventana de la calculadora de campos |
| 4 | ventana | marcado `Create a new field`; `Output field name`: `year`; `Output field type`: `Whole Number (integer)`, la primera línea de la lista | |
| 5 | cuadro de la expresión | escribir `to_int(right("layer", 4))` | la línea `Preview`, abajo, muestra el año de la primera fila |
| 6 | ventana | `OK` | en la tabla, un campo nuevo, `year` |
| 7 | menú `Layer` | `Toggle Editing` → `Save` | los cambios, guardados |
| 8 | tabla | clic en el encabezado `year`, y otra vez | arriba, `1985`; tras el segundo clic, arriba, `2025` |

`right("layer", 4)` toma los cuatro últimos caracteres del texto: de `BA_1997` sale `1997`. Eso todavía es texto, así que `to_int(...)` lo convierte en un número. El tipo del campo es entero, `Whole Number (integer)`: en él va un año, no una lista ni un decimal.

**Qué vimos.** No hay valores vacíos en `year`; el año más antiguo es 1985, y el más reciente, 2025. Ahora cada incendio tiene su año como número, y la historia se puede comprobar.

![Figura 6. La tabla de esfire30_search: 2669 filas ordenadas por year, arriba 2025; campos area_ha, area_ha1, value1, layer, path, year](../../images/ch06-01-year-field.jpg)

*Figura 6. Cada incendio tiene su año como número. Captura de pantalla de la autora, QGIS.*

### Paso 9. Las zonas quemadas de EFFIS de 2016–2025 en el mismo terreno

**Qué hacemos y para qué.** Empezamos la primera comprobación. De EFFIS tomamos las zonas quemadas de los años en que existen las dos bases: de 2016 a 2025. Las recortamos por el mismo límite de Allande y Tineo: hay que comparar el mismo terreno, porque si no, un incendio que está a medias en el concejo vecino no se compararía entero. Y las pasamos a metros: el fichero de EFFIS está en grados, y una superficie en grados no tiene sentido. El resultado lo guardamos en un fichero: sobre él se apoya toda la comprobación, y hará falta si alguien quiere repetirla.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | seleccionar `modis.ba.poly`; menú `Edit` → `Select` → `Select Features by Expression…` | la ventana de expresiones |
| 2 | cuadro izquierdo | escribir `"COUNTRY" = 'ES' AND to_int(left("FIREDATE", 4)) >= 2016 AND to_int(left("FIREDATE", 4)) <= 2025` | |
| 3 | ventana | `Select Features` y después `Close` | seleccionadas 7365 zonas quemadas (se ve en el título de la tabla de la capa) |
| 4 | panel `Layers` | seleccionar `ideas_concejos — concejos`; `Edit` → `Select` → `Select Features by Expression…` | la ventana de expresiones |
| 5 | cuadro izquierdo | escribir `"CONCEJO" IN ('ALLANDE', 'TINEO')`; `Select Features`, `Close` | seleccionados los dos concejos |
| 6 | `Processing Toolbox`, cuadro de búsqueda | escribir `clip`; en el grupo `Vector overlay`, doble clic en `Clip` | la ventana `Clip` |
| 7 | `Input layer` | `modis.ba.poly`; marcar `Selected features only` | |
| 8 | `Overlay layer` | `ideas_concejos — concejos`; marcar `Selected features only` | |
| 9 | `Clipped` | dejar `[Create temporary layer]`; `Run`, `Close` | una capa temporal, `Clipped`, `[210]` con `Show Feature Count` |
| 10 | `Processing Toolbox`, cuadro de búsqueda | escribir `reproject`; en el grupo `Vector general`, doble clic en `Reproject layer` | la ventana `Reproject Layer` |
| 11 | `Input layer` | `Clipped` | |
| 12 | `Target CRS` | icono para elegir el sistema → `EPSG:32629 - WGS 84 / UTM zone 29N` → `OK` | |
| 13 | `Reprojected`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `effis_search`, tipo `GPKG files (*.gpkg)` → `Save`; `Run`, `Close` | la capa `effis_search`, con 210 objetos |
| 14 | panel `Layers` | botón derecho en `Clipped` → `Remove Layer…` | la capa temporal, quitada |
| 15 | menú `Edit` → `Select` | `Deselect Features from All Layers` | quitada la selección de todas las capas |

La expresión de la fila 2 se lee así: el país es España, y el año —los cuatro primeros caracteres de la fecha `FIREDATE`— no es menor que 2016 ni mayor que 2025. `Clip` recorta las zonas quemadas por el límite y deja solo lo que queda dentro. `Clipped` la dejamos temporal: es un paso intermedio en grados, y lo que guardamos es ya el resultado en metros.

**Qué vimos.** De las 7365 zonas quemadas de EFFIS en España en esos años, en Allande y Tineo han caído 210. Ahora tenemos dos bases en el mismo terreno y en los mismos metros: se pueden comparar.

![Figura 7. La ventana Clip: Input layer modis.ba.poly, con la casilla Selected features only; Overlay layer ideas_concejos — concejos, con la casilla Selected features only; Clipped — [Create temporary layer]](../../images/ch06-01-clip.jpg)

*Figura 7. Recortamos las zonas quemadas de EFFIS con el mismo límite. Captura de pantalla de la autora, QGIS. Datos: EFFIS © European Union.*

### Paso 10. El año y la superficie de las zonas quemadas de EFFIS

**Qué hacemos y para qué.** Para comparar cada zona quemada de EFFIS hacen falta dos números: el año, para comparar con ESFire30 solo el mismo año, y la superficie, para calcular después la proporción. La superficie la calculamos nosotros, sobre el plano de `EPSG:32629`, con la misma fórmula con la que después calcularemos los trozos de ESFire30. Una misma vara de medir para las dos bases: si no, la proporción sería una comparación entre reglas distintas.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | botón derecho en `effis_search` → `Open Attribute Table`; menú `Layer` → `Toggle Editing` | |
| 2 | barra de la tabla | `Open Field Calculator`; `Create a new field`; `Output field name`: `eff_year`; `Output field type`: `Whole Number (integer)`, la primera línea de la lista | |
| 3 | cuadro de la expresión | `to_int(left("FIREDATE", 4))` → `OK` | el campo `eff_year`: años de 2017 a 2025 |
| 4 | barra de la tabla | `Open Field Calculator`; `Create a new field`; `Output field name`: `eff_ha`; `Output field type`: `Decimal Number (real)` | |
| 5 | cuadro de la expresión | `area($geometry) / 10000` → `OK` | el campo `eff_ha` |
| 6 | menú `Layer` | `Toggle Editing` → `Save` | |

`left("FIREDATE", 4)` son los cuatro primeros caracteres de la fecha, es decir, el año; `to_int(...)` lo convierte en número. `area($geometry)` es la superficie sobre el plano de la proyección en metros cuadrados; la dividimos entre 10 000 y obtenemos hectáreas. El campo del año lo llamamos `eff_year`, y no `year`, para que al unirlo con ESFire30 no se confundan los dos años: ESFire30 tiene su propio campo `year`. El campo de la superficie lo llamamos `eff_ha`, y no `area_ha`, por otra razón. En la tabla de EFFIS ya hay un campo `AREA_HA`: la superficie que apuntó el propio EFFIS, como texto. GeoPackage no distingue mayúsculas de minúsculas en los nombres de los campos, y para él `area_ha` y `AREA_HA` son el mismo nombre. No admitirá un segundo campo con el mismo nombre, y la superficie no se guardará.

**Qué vimos.** En `eff_year` no hay ningún 2016. En 2016, EFFIS no registró en Allande y Tineo ninguna zona quemada. Tengámoslo presente: si ESFire30 ha dibujado algo en 2016, no se puede cotejar con EFFIS, solo con las imágenes.

### Paso 11. Dónde se superponen las zonas quemadas de EFFIS y de ESFire30 del mismo año

**Qué hacemos y para qué.** Este es el corazón de la comprobación. Cortamos cada zona quemada de EFFIS con las zonas quemadas de ESFire30 con la herramienta `Intersection`. Saldrán trozos: los sitios donde una zona quemada de EFFIS y una de ESFire30 se superponen. Cada trozo conoce los dos años: `eff_year`, de EFFIS, y `year`, de ESFire30. Después nos quedaremos solo con los trozos en los que los años coinciden: esos son los sitios en los que las dos bases ven el mismo incendio. Los trozos con años distintos son incendios repetidos en el mismo sitio, no una coincidencia. El fichero lo guardamos: de él saldrá el número principal de la comprobación.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `intersection`; en el grupo `Vector overlay`, doble clic en `Intersection` | la ventana `Intersection` |
| 2 | `Input layer` | `effis_search` | |
| 3 | `Overlay layer` | `esfire30_search` | |
| 4 | `Input fields to keep`, botón `…` | marcar `id`, `COUNTRY` y `eff_year` → `OK` | tres campos elegidos |
| 5 | `Overlay fields to keep`, botón `…` | marcar `year` → `OK` | un campo elegido |
| 6 | `Overlay fields prefix` | dejarlo vacío | |
| 7 | `Intersection`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `effis_x_esfire`, tipo `GPKG files (*.gpkg)` → `Save`; `Run`, `Close` | la capa `effis_x_esfire`, `[2301]` |
| 8 | panel `Layers` | `effis_x_esfire` → `Open Attribute Table`; `Layer` → `Toggle Editing` | |
| 9 | barra de la tabla | `Open Field Calculator`; `Create a new field`; `Output field name`: `area_ha`; `Output field type`: `Decimal Number (real)`; expresión `area($geometry) / 10000` → `OK` | el campo `area_ha` |
| 10 | menú `Layer` | `Toggle Editing` → `Save` | |
| 11 | menú `Edit` → `Select` | `Select Features by Expression…`; expresión `"year" = "eff_year"` → `Select Features`, `Close` | en el título de la tabla, `Selected: 180` |

Los campos que conservamos no están elegidos al azar. `id` es el número de la zona quemada de EFFIS: con él encontraremos después las zonas quemadas omitidas. `eff_year` y `year` son los dos años que comparamos. `COUNTRY` es igual en todas las filas, `ES`: nos hará falta en el paso siguiente para sumarlo todo en una sola fila. En la expresión `"year" = "eff_year"`, los nombres de los campos van entre comillas dobles: así QGIS entiende que tiene que comparar los valores de los campos, y no dos palabras.

**Qué vimos y qué significa.** Hay 2301 trozos, aunque las zonas quemadas de EFFIS son solo 210. Pasa porque una zona quemada de EFFIS la cubren zonas quemadas de ESFire30 de muchos años distintos: en la misma ladera ardió una y otra vez. Con el mismo año solo coinciden 180 trozos. Si hubiéramos contado los 2301 como coincidencia, ESFire30 parecería mucho más completo de lo que es en realidad. La regla del «mismo año» trabaja aquí a fondo.

![Figura 8. La ventana Intersection: Input layer effis_search, Overlay layer esfire30_search, Input fields to keep id, COUNTRY, eff_year; Overlay fields to keep year](../../images/ch06-01-intersection.jpg)

*Figura 8. Cortamos las zonas quemadas de EFFIS con las de ESFire30. Captura de pantalla de la autora, QGIS. Datos: EFFIS © European Union; ESFire30 (Ochoa et al. 2026).*

![Figura 9. La tabla de effis_x_esfire: en el título, Features Total: 2301, Selected: 180; campos id, COUNTRY, eff_year, year, area_ha](../../images/ch06-01-same-year-pieces.jpg)

*Figura 9. De 2301 trozos, en 180 coinciden los años de EFFIS y ESFire30. Captura de pantalla de la autora, QGIS. Datos: EFFIS © European Union; ESFire30 (Ochoa et al. 2026).*

### Paso 12. Qué proporción de las zonas quemadas de EFFIS confirma ESFire30

**Qué hacemos y para qué.** Sumamos dos superficies: toda la superficie de las zonas quemadas de EFFIS y la parte de ella que han cubierto las zonas quemadas de ESFire30 del mismo año. Su cociente es la proporción que confirma ESFire30. Sumaremos con la herramienta `Statistics by categories`, que ya conocemos: si se toma como «categoría» un campo que es igual en todas las filas (`COUNTRY`), suma toda la capa en una sola fila.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox`, cuadro de búsqueda | escribir `statistics by categories`; en el grupo `Vector analysis`, doble clic en `Statistics by categories` | la ventana `Statistics by Categories` |
| 2 | `Input layer` | `effis_search` | |
| 3 | `Field to calculate statistics on` | `eff_ha` | |
| 4 | `Field(s) with categories`, botón `…` | marcar `COUNTRY` → `OK` | |
| 5 | `Statistics by category` | dejar `[Create temporary layer]`; `Run`, `Close` | la tabla `Statistics by category` |
| 6 | panel `Layers` | cambiar el nombre de la tabla a `effis_total`; abrirla | una fila: `count` 210, `sum` cerca de 18362,0 |
| 7 | `Processing Toolbox` | otra vez doble clic en `Statistics by categories` | la ventana `Statistics by Categories` |
| 8 | `Input layer` | `effis_x_esfire`; marcar `Selected features only` | se sumarán solo los 180 trozos del mismo año |
| 9 | `Field to calculate statistics on` | `area_ha` | |
| 10 | `Field(s) with categories`, botón `…` | marcar `COUNTRY` → `OK` | |
| 11 | `Statistics by category` | dejar `[Create temporary layer]`; `Run`, `Close` | una segunda tabla |
| 12 | panel `Layers` | cambiarle el nombre a `covered_total`; abrirla | una fila: `count` 180, `sum` cerca de 13503,3 |
| 13 | calculadora | 13503,3 / 18362,0 | 0,735 |

Las dos tablas las dejamos temporales: cada una tiene una sola fila, sus números los apuntaremos en el diario, y se pueden recalcular en un minuto a partir de los ficheros guardados.

**Qué vimos y qué significa.** ESFire30 confirma el 73,5 % de la superficie de las zonas quemadas de EFFIS de 2016–2025 en Allande y Tineo. Queda sin cubrir el 26,5 %. Eso no significa que ESFire30 haya omitido la cuarta parte de todos los incendios. Parte de la diferencia son los islotes no quemados dentro de los perímetros de EFFIS: el perímetro rodea el incendio entero, y ESFire30 solo dibuja los píxeles quemados. Lo demás son omisiones de verdad. Los autores encontraron en Galicia un 24 % de superficie omitida, y nuestro número es del mismo orden. Es decir, en nuestras laderas ESFire30 funciona igual que como lo comprobaron los autores, ni mejor ni peor.

### Paso 13. Qué zonas quemadas de EFFIS no ha encontrado ESFire30 en absoluto

**Qué hacemos y para qué.** La proporción de superficie no dice qué es exactamente lo omitido: los bordes de los incendios grandes o incendios enteros. Para nuestra pregunta son cosas distintas. Un borde omitido casi no cambia el número de incendios de un sitio, pero un incendio entero omitido sí: un sitio que ardió dos veces aparecerá como «quemado una vez». Por eso buscamos las zonas quemadas de EFFIS que no tienen ningún trozo de ESFire30 del mismo año.

La lógica, en dos movimientos. Primero hacemos la lista de las encontradas: una fila por cada zona quemada de EFFIS que tiene al menos un trozo coincidente. Después aplicamos esa lista a todas las zonas quemadas de EFFIS por el número `id`. Las que no encajen con ella son las omitidas. Para el segundo movimiento hace falta una herramienta nueva, `Join attributes by field value`. Une dos capas por el mismo valor de un campo, igual que `Join attributes by location` unía por la ubicación. Y tiene una segunda salida, donde pone aparte lo que no se ha podido unir. Esa segunda salida es la que necesitamos.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | `Processing Toolbox` | doble clic en `Statistics by categories` | la ventana `Statistics by Categories` |
| 2 | `Input layer` | `effis_x_esfire`; marcar `Selected features only` (los 180 trozos siguen seleccionados) | |
| 3 | `Field to calculate statistics on` | dejarlo vacío | solo habrá recuento |
| 4 | `Field(s) with categories`, botón `…` | marcar `id` → `OK` | |
| 5 | `Statistics by category` | `[Create temporary layer]`; `Run`, `Close` | una tabla |
| 6 | panel `Layers` | cambiarle el nombre a `found_fires`; `Show Feature Count` | `[151]` |
| 7 | `Processing Toolbox`, cuadro de búsqueda | escribir `join attributes by field`; en el grupo `Vector general`, doble clic en `Join attributes by field value` | la ventana `Join Attributes by Field Value` |
| 8 | `Input layer` | `effis_search` | |
| 9 | `Table field` | `id` | |
| 10 | `Input layer 2` | `found_fires` | |
| 11 | `Table field 2` | `id` | |
| 12 | `Join type` | `Take attributes of the first matching feature only (one-to-one)` | |
| 13 | `Discard records which could not be joined` | marcarla | |
| 14 | `Joined layer` | dejarlo como está | |
| 15 | `Unjoinable features from first layer`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `effis_missed`, tipo `GPKG files (*.gpkg)` → `Save` | |
| 16 | ventana | `Run` y después `Close` | dos capas nuevas: `Joined layer` y `effis_missed` |
| 17 | panel `Layers` | `Joined layer` → `Remove Layer…` | |
| 18 | panel `Layers` | `effis_missed` → `Show Feature Count` | `[59]` |
| 19 | `Processing Toolbox` | `Statistics by categories`: `Input layer`, `effis_missed`; campo, `eff_ha`; categoría, `COUNTRY`; `Run`, `Close` | una fila: `count` 59, `sum` cerca de 402,2 |
| 20 | panel `Layers` | `effis_missed` → `Open Attribute Table`; doble clic en el encabezado `eff_ha` | las más grandes, arriba |

¿Por qué 151 y no 180? Una zona quemada de EFFIS puede coincidir con ESFire30 en varios trozos. En la tabla `found_fires`, cada zona quemada aparece una sola vez, tenga los trozos que tenga. `Joined layer` son las zonas quemadas que sí se han encontrado; esas ya las conocemos, así que quitamos la capa. La tabla `found_fires` la dejamos temporal: su contenido ya está en `effis_missed`, solo que al revés.

**Qué vimos y qué significa.** 151 encontradas + 59 omitidas = 210: están todas las zonas quemadas de EFFIS. Arriba de la tabla `effis_missed`:

| `id` | `FIREDATE` | `eff_ha` |
|---|---|---|
| 16377 | 2019-02-25 | 73,0 |
| 48938 | 2021-04-22 | 33,4 |
| 49102 | 2021-04-15 | 25,5 |
| 196770 | 2022-04-07 | 24,6 |

La superficie de la primera es solo la parte que está en Allande y Tineo: recortamos los perímetros por el límite. Se han omitido 59 zonas quemadas de 210, pero su superficie es 402,2 ha de 18 362,0: solo el 2,2 %. Es decir, las que ESFire30 omite enteras son sobre todo zonas quemadas pequeñas. Los incendios grandes los encuentra, y lo que omite son sus bordes. Para el número de incendios de cada sitio es una buena noticia: un borde omitido lo cambia poco.

![Figura 10. La tabla found_fires: en el título, Features Total: 151; campos id y count](../../images/ch06-01-found-fires.jpg)

*Figura 10. Las 151 zonas quemadas de EFFIS que ESFire30 encontró. Captura de pantalla de la autora, QGIS. Datos: EFFIS © European Union; ESFire30 (Ochoa et al. 2026).*

![Figura 11. La pestaña Log de la ventana Join Attributes by Field Value: 151 feature(s) from input layer were successfully matched; en rojo, 59 feature(s) from input layer could not be matched](../../images/ch06-01-join-log.jpg)

*Figura 11. 151 zonas quemadas encontradas, 59 no. Captura de pantalla de la autora, QGIS.*

### Paso 14. Fuego alrededor del cual no hay zonas quemadas en ESFire30

**Qué hacemos y para qué.** La segunda comprobación, con los puntos de fuego VIIRS. EFFIS empieza en 2016, y los puntos VIIRS, en 2012: comprueban cuatro años más, y de una manera completamente distinta. Un punto VIIRS es fuego que el satélite vio en el momento de pasar. Si hubo fuego y en ESFire30 no hay cerca ninguna zona quemada en los cuarenta años, ESFire30 pudo omitir ese incendio. «Cerca» es a menos de 375 m, el tamaño del píxel de VIIRS: el punto es el centro del píxel, y el fuego pudo arder en su borde.

El orden es este. Tomamos los puntos de dentro de Allande y Tineo y los guardamos en un fichero. Seleccionamos los que están a menos de 375 m de cualquier zona quemada de ESFire30 e invertimos la selección: quedan los lejanos. De los lejanos nos quedamos solo con el fuego de vegetación hasta 2025 y los guardamos en un fichero aparte.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | seleccionar `ideas_concejos — concejos`; `Edit` → `Select` → `Select Features by Expression…`; `"CONCEJO" IN ('ALLANDE', 'TINEO')` → `Select Features`, `Close` | seleccionados los dos concejos |
| 2 | `Processing Toolbox` | doble clic en `Extract by location` (grupo `Vector selection`) | la ventana `Extract by Location` |
| 3 | `Extract features from` | `viirs_spain` | |
| 4 | `Where the features (geometric predicate)` | marcar solo `are within` | |
| 5 | `By comparing to the features from` | `ideas_concejos — concejos`; marcar `Selected features only` | |
| 6 | `Extracted (location)`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `viirs_search`, tipo `GPKG files (*.gpkg)` → `Save`; `Run`, `Close` | la capa `viirs_search` |
| 7 | panel `Layers` | `viirs_search` → `Show Feature Count` | `[2922]` |
| 8 | `Processing Toolbox`, cuadro de búsqueda | escribir `within distance`; en el grupo `Vector selection`, doble clic en `Select within distance` | la ventana `Select Within Distance` |
| 9 | `Select features from` | `viirs_search` | |
| 10 | `By comparing to the features from` | `esfire30_search` | |
| 11 | `Where the features are within` | `375`, unidades, `meters` | |
| 12 | `Modify current selection by` | `creating new selection`; `Run`, `Close` | seleccionados 2893 puntos |
| 13 | panel `Layers` | seleccionar `viirs_search`; menú `Edit` → `Select` → `Invert Feature Selection` | seleccionados 29 puntos: a más de 375 m de cualquier zona quemada de ESFire30 |
| 14 | menú `Edit` → `Select` | `Select Features by Expression…`; expresión `"TYPE" = 0 AND year("ACQ_DATE") <= 2025` | |
| 15 | ventana de expresiones | la flecha junto a `Select Features` → `Filter Current Selection`; `Close` | seleccionados 25 puntos |
| 16 | `Processing Toolbox`, cuadro de búsqueda | escribir `extract selected`; en el grupo `Vector selection`, doble clic en `Extract selected features` | la ventana `Extract Selected Features` |
| 17 | `Input layer` | `viirs_search` | |
| 18 | `Selected features`, botón `…` | `Save to File…` → carpeta `bustantigo/work/`, nombre `viirs_far`, tipo `GPKG files (*.gpkg)` → `Save`; `Run`, `Close` | la capa `viirs_far`, `[25]` |
| 19 | `Processing Toolbox` | `Statistics by categories`: `Input layer`, `viirs_far`; campo para la estadística, vacío; categoría, `ACQ_DATE`; `Run`, `Close` | una tabla de fechas |
| 20 | tabla de fechas | abrirla, doble clic en el encabezado `count` | arriba, 2023-03-30, 10; 2023-03-31, 4 |

`are within` significa «está dentro»: un punto se toma solo si está dentro de Allande o de Tineo. `Invert Feature Selection` intercambia lo seleccionado y lo no seleccionado: de los puntos cercanos obtenemos los lejanos. `Filter Current Selection` no selecciona de nuevo, sino que deja, de lo ya seleccionado, solo lo que cumple la expresión. `"TYPE" = 0` es fuego de vegetación: así marca VIIRS el fuego que no está ligado a fábricas ni a volcanes. `year(...) <= 2025`, porque ESFire30 termina en 2025, y no tiene sentido buscar en él el fuego de 2026.

**Qué vimos y qué significa.** De 2922 puntos de fuego en Allande y Tineo, solo 25 puntos de fuego de vegetación están a más de 375 m de cualquier zona quemada de ESFire30. Más de la mitad son del 30 y el 31 de marzo de 2023, los días de la gran ola de incendios. Son fuegos pequeños en los bordes de zonas quemadas grandes, o incendios pequeños que no están en ESFire30 por su regla de las cinco hectáreas. Es decir, ESFire30 casi nunca omite enteros los sitios donde hubo fuego: ni desde 2016 ni antes, desde 2012.

![Figura 12. La ventana Extract by Location: Extract features from viirs_spain; solo marcada la casilla are within; By comparing to the features from ideas_concejos — concejos, con la casilla Selected features only](../../images/ch06-01-viirs-within.jpg)

*Figura 12. Los puntos VIIRS dentro de Allande y Tineo. Captura de pantalla de la autora, QGIS.*

![Figura 13. La ventana Select Within Distance: Select features from viirs_search, By comparing to the features from esfire30_search, Where the features are within 375 meters, Modify current selection by creating new selection](../../images/ch06-01-within-375m.jpg)

*Figura 13. Los puntos a menos de 375 m de las zonas quemadas de ESFire30. Captura de pantalla de la autora, QGIS.*

![Figura 14. La tabla de fechas: 13 fechas, del 20/03/2012 al 31/03/2023; el 30/03/2023 tiene 10 puntos, el 31/03/2023 tiene 4 y las demás, uno cada una](../../images/ch06-01-viirs-dates.jpg)

*Figura 14. Los 25 puntos de fuego lejanos, por fechas. Captura de pantalla de la autora, QGIS.*

### Paso 15. Los sitios dudosos, en las imágenes

**Qué hacemos y para qué.** La tercera comprobación. Ni EFFIS ni VIIRS son la verdad absoluta, así que donde las bases no se ponen de acuerdo, juzgan las imágenes de antes y de después del incendio. Tomamos los tres desacuerdos más claros. El primero, el incendio más grande de ESFire30 en 2016: ese año EFFIS está vacío en Allande y Tineo, así que no hay otra cosa con la que confirmarlo. El segundo y el tercero, las dos zonas quemadas de EFFIS más grandes de la lista de omitidas. Miramos en `SWIR`: ahí una zona quemada reciente es pardo rojiza, y una ladera viva, verde.

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | `esfire30_search` → `Open Attribute Table`; `Edit` → `Select` → `Select Features by Expression…`; `"year" = 2016` → `Select Features`, `Close` | 27 incendios de 2016 seleccionados |
| 2 | tabla | abajo a la izquierda, `Show Selected Features`; doble clic en el encabezado `area_ha` | arriba, un incendio de 282,06 ha |
| 3 | tabla | botón derecho en esa fila → `Zoom to Feature` | en el mapa, el incendio de 2016 |
| 4 | navegador | abrir <https://browser.dataspace.copernicus.eu> e iniciar sesión | Copernicus Browser |
| 5 | cuadro de búsqueda de lugares, arriba a la derecha | escribir `43.249, -6.369` (la latitud y la longitud del centro de ese incendio) | el mapa, junto al centro del incendio |
| 6 | pestaña `VISUALISE` | `DATA COLLECTIONS` → `Sentinel-2` → `Sentinel-2 L2A`; nubosidad, `100%`; capa `SWIR` | |
| 7 | `DATE` | `2015-10-23` | la imagen de antes del incendio |
| 8 | `DATE` | `2016-04-30` | la imagen de después |
| 9 | cuadro de búsqueda de lugares | `43.4406, -6.5768`: el centro de la zona quemada de EFFIS 48938 | |
| 10 | `DATE` | `2021-04-14` y después `2021-04-24` | antes y después |
| 11 | cuadro de búsqueda de lugares | `43.3508, -6.3032`: el centro de la zona quemada de EFFIS 16377 | |
| 12 | `DATE` | `2019-02-24` y después `2019-03-11` | antes y después |

Si el cuadro de búsqueda no acepta los números, busca el sitio por el nombre del pueblo más cercano: en QGIS, activa la capa `OSM Standard`, acerca el mapa al incendio y lee el nombre. Aquí, `area_ha` es la superficie que apuntaron los propios autores de ESFire30: para un solo año podemos usarla, porque todos los incendios de 2016 tienen el mismo campo.

**Qué vimos.**

**El incendio de ESFire30 de 2016.** El 23 de octubre de 2015, la ladera es de un color uniforme. El 30 de abril de 2016, alrededor del punto hay una gran mancha pardo rojiza de zona quemada reciente. ESFire30 tiene razón, y EFFIS no registró este incendio.

**La zona quemada de EFFIS 48938, abril de 2021.** El 14 de abril, la ladera tiene su color habitual; el 24 de abril, en su sitio hay una mancha oscura pardo rojiza. La zona quemada es real, de unas 33 ha —más de cinco hectáreas—, y ESFire30 la ha omitido. Es la omisión de la que avisaban los autores.

**La zona quemada de EFFIS 16377, febrero de 2019.** Aquí es más interesante. En el centro del perímetro de EFFIS, entre el 24 de febrero y el 11 de marzo, el color casi no ha cambiado. Y a algo más de un kilómetro hacia el noroeste ha aparecido una mancha parda reciente: allí está una pequeña zona quemada de ESFire30 de 2019, y alrededor hay muchas otras zonas quemadas recientes de aquella primavera. Hubo fuego, pero el perímetro de EFFIS no está dibujado sobre terreno quemado. No se ha equivocado ESFire30, sino EFFIS.

**Qué significa.** Tres casos, tres respuestas distintas: ESFire30 tiene razón, ESFire30 ha omitido, EFFIS se ha equivocado. Si hubiéramos «arreglado» ESFire30 con EFFIS, en el tercer caso habríamos añadido a la historia un incendio donde el terreno no ardió. Por eso no corregimos una base con la otra, sino que apuntamos los desacuerdos y los tenemos en cuenta en las conclusiones.

![Figura 15. La tabla de esfire30_search: Filtered: 27, Selected: 27 — los incendios de 2016, ordenados por area_ha, arriba 282.06](../../images/ch06-01-fires-2016.jpg)

*Figura 15. Los incendios de ESFire30 de 2016, el mayor arriba. Captura de pantalla de la autora, QGIS.*

![Figura 16. El mapa de QGIS: las zonas quemadas de ESFire30 en rojo oscuro, los incendios de 2016 seleccionados en amarillo](../../images/ch06-01-fires-2016-map.jpg)

*Figura 16. Los incendios de 2016 entre todas las zonas quemadas de ESFire30. Captura de pantalla de la autora, QGIS. Datos: ESFire30 (Ochoa et al. 2026).*

![Figura 17. Copernicus Browser, Sentinel-2 L2A, 23 de octubre de 2015, junto al centro del mayor incendio de ESFire30 de 2016 (43.249, -6.369)](../../images/ch06-01-fire-2016-before.jpg)

*Figura 17. El lugar del incendio de ESFire30 de 2016 antes del fuego, el 23 de octubre de 2015. Captura de pantalla de la autora, Copernicus Browser. Contains modified Copernicus Sentinel data (2015).*

![Figura 18. El mismo lugar el 30 de abril de 2016: las nubes tapan parte de la imagen; en los claros, junto al centro, una zona quemada reciente de color pardo rojizo](../../images/ch06-01-fire-2016-after.jpg)

*Figura 18. El mismo lugar después del fuego, el 30 de abril de 2016. Captura de pantalla de la autora, Copernicus Browser. Contains modified Copernicus Sentinel data (2016).*

![Figura 19. Copernicus Browser, Sentinel-2 L2A, 14 de abril de 2021, junto al centro de la zona quemada EFFIS 48938 (43.4406, -6.5768)](../../images/ch06-01-effis-48938-before.jpg)

*Figura 19. La zona quemada EFFIS 48938 antes del incendio, el 14 de abril de 2021. Captura de pantalla de la autora, Copernicus Browser. Contains modified Copernicus Sentinel data (2021).*

![Figura 20. El mismo lugar el 24 de abril de 2021](../../images/ch06-01-effis-48938-after.jpg)

*Figura 20. La zona quemada EFFIS 48938 después del incendio, el 24 de abril de 2021. Captura de pantalla de la autora, Copernicus Browser. Contains modified Copernicus Sentinel data (2021).*

![Figura 21. Copernicus Browser, Sentinel-2 L2A, 24 de febrero de 2019, junto al centro de la zona quemada EFFIS 16377 (43.3508, -6.3032)](../../images/ch06-01-effis-16377-before.jpg)

*Figura 21. La zona quemada EFFIS 16377: el 24 de febrero de 2019. Captura de pantalla de la autora, Copernicus Browser. Contains modified Copernicus Sentinel data (2019).*

![Figura 22. El mismo lugar el 11 de marzo de 2019, con nubes en algunas partes](../../images/ch06-01-effis-16377-after.jpg)

*Figura 22. La zona quemada EFFIS 16377: el 11 de marzo de 2019. Captura de pantalla de la autora, Copernicus Browser. Contains modified Copernicus Sentinel data (2019).*

### Paso 16. Lo apuntamos en el diario y guardamos

**Qué hacemos y para qué.** El diario es la memoria del proyecto. En él apuntamos de dónde hemos sacado los datos, qué hemos hecho con ellos, qué hemos obtenido y qué decisión hemos tomado. Dentro de un mes no recordaremos ninguno de estos números, y el artículo y las respuestas de la investigación se apoyarán precisamente en ellos.

Abrimos `bustantigo/log.txt` y añadimos al final la fecha y nuestros números en lugar de `...`:

```
## Fire history: ESFire30 checked on Allande and Tineo — <date>
- ESFire30 version 3 (Zenodo 10.5281/zenodo.20257001, CC BY 4.0): data/esfire30_<date>/ESFire30_1985_2025.zip, 41 yearly shapefiles BA_1985 ... BA_2025
- files differ: 1985-2023 EPSG:25830, field area_ha; 2024 EPSG:4326, area_ha1; 2025 EPSG:4326, value1; their area fields are not used
- Merge vector layers (41 layers, EPSG:32629): ... polygons; Extract by location (intersect, Allande and Tineo): work/esfire30_search.gpkg, ... polygons; field year = to_int(right("layer", 4)), 1985-2025
- EFFIS 2016-2025, clipped to Allande and Tineo, EPSG:32629: work/effis_search.gpkg, ... outlines, ... ha (no outline in 2016)
- Intersection with esfire30_search: work/effis_x_esfire.gpkg, ... pieces, ... of the same year, ... ha; share covered ...
- EFFIS outlines with no ESFire30 polygon of the same year: work/effis_missed.gpkg, ... of ..., ... ha
- VIIRS points in Allande and Tineo: work/viirs_search.gpkg, ...; farther than 375 m from any ESFire30 polygon: ...; of them TYPE 0 up to 2025: work/viirs_far.gpkg, ... (dates: ...)
- images (Copernicus Browser, Sentinel-2 L2A, SWIR): ESFire30 2016 polygon 282 ha, 2015-10-23 / 2016-04-30: ...; EFFIS 48938, 2021-04-14 / 2021-04-24: ...; EFFIS 16377, 2019-02-24 / 2019-03-11: ...
- decision: the history is taken as published; differences are reported, nothing is redrawn; number of fires per place is a lower bound
```

| N.º | Dónde | Qué hacer | Qué debe salir |
|---|---|---|---|
| 1 | panel `Layers` | quitar las tablas temporales `effis_total`, `covered_total`, `found_fires` y las dos `Statistics by category`: botón derecho → `Remove Layer…` | en el proyecto, solo capas guardadas en ficheros |
| 2 | menú `Project` | `Save` | el proyecto, guardado |

**Qué vimos.** En el proyecto solo han quedado las capas que están en ficheros: `esfire30_search`, `effis_search`, `effis_x_esfire`, `effis_missed`, `viirs_search` y `viirs_far`. La próxima vez que se abra el proyecto, todo estará en su sitio. Una capa temporal solo vive en la memoria de QGIS y desaparece cuando se cierra el proyecto; por eso todo lo que podía hacer falta lo hemos guardado en ficheros en el momento de crearlo.

## Qué ha salido y qué significa

| Comprobación | Qué ha salido |
|---|---|
| Incendios de ESFire30 que tocan Allande y Tineo, 1985–2025 | 2669 |
| Superficie de las zonas quemadas de EFFIS de 2016–2025 confirmada por ESFire30 del mismo año | 73,5 % |
| Zonas quemadas de EFFIS que ESFire30 no ha encontrado en absoluto | 59 de 210; 402,2 ha de 18 362,0 (2,2 %) |
| Puntos de fuego de vegetación a más de 375 m de cualquier zona quemada de ESFire30 | 25 de 2922 puntos VIIRS |
| Sitios dudosos en las imágenes | ESFire30 tiene razón, 1; ESFire30 ha omitido, 1; error del perímetro de EFFIS, 1 |

**Lo que ESFire30 dibuja es de fiar.** El incendio de 2016 que no está en EFFIS sí está en las imágenes. Casi todos los puntos de fuego VIIRS están junto a zonas quemadas de ESFire30.

**Algo omite.** No ha cubierto una cuarta parte de la superficie de las zonas quemadas de EFFIS. Parte de esa diferencia son los islotes no quemados dentro de los perímetros de EFFIS. Lo demás son omisiones de verdad: desde bordes de zonas quemadas grandes hasta incendios enteros, como el de abril de 2021. Nuestra proporción, un 26,5 % sin cubrir, es del mismo orden que el 24 % omitido que los autores encontraron en Galicia.

**Incendios enteros omite pocos, y sobre todo pequeños.** De las 59 zonas quemadas de EFFIS omitidas, en superficie es solo un 2,2 %.

**Qué se deduce de esto para la investigación.**

1. La historia la tomamos tal como está, la misma para los cuarenta años. No redibujamos nada.
2. El número de incendios de un sitio es un «al menos». Un sitio en el que contemos dos incendios pudo arder tres veces.
3. Este error actúa en un solo sentido: parte de los que «ardieron una vez» ardieron en realidad más veces. Si esos sitios se parecen a los que «ardieron muchas veces», la diferencia entre los grupos en nuestros datos saldrá menor que la real, no mayor. Es decir, si encontramos una diferencia, no la han inventado las omisiones.

**Límites.** Hemos comprobado los años 2016–2025 con EFFIS y 2012–2025 con los puntos VIIRS. Cómo ve ESFire30 nuestras laderas en 1985–2011 solo lo podemos juzgar por la comprobación de los autores. Los incendios de menos de 5 ha y los de antes de 1985 seguirán siendo desconocidos.

## Tres preguntas

1. ¿Por qué comparamos las zonas quemadas de EFFIS y de ESFire30 solo del mismo año?

   :::{dropdown} Respuesta
   Nuestras laderas arden una y otra vez. Una zona quemada de otro año en el mismo sitio es otro incendio. Si la contáramos como coincidencia, ESFire30 parecería más completo de lo que es: había 2301 trozos, y con el mismo año solo coincidieron 180.
   :::

2. ¿Por qué no completar ESFire30 con las zonas quemadas de EFFIS que ha omitido?

   :::{dropdown} Respuesta
   EFFIS solo existe desde 2016. La historia completada de los últimos diez años quedaría más completa que la de los primeros treinta, y veríamos un «aumento de los incendios» donde solo ha aumentado lo completos que están los datos. Y con la zona quemada 16377, además, habríamos añadido un incendio donde el terreno no ardió.
   :::

3. Una zona quemada está en EFFIS, pero no en ESFire30. ¿Significa eso que ESFire30 se ha equivocado?

   :::{dropdown} Respuesta
   No necesariamente. También pudo equivocarse EFFIS: en la zona quemada 16377, el perímetro no está dibujado sobre terreno quemado. La discusión la resuelven las imágenes de antes y de después.
   :::

## Por qué podemos fiarnos

- **La fuente original.** El conjunto está descargado de la página de los autores, y la versión y la licencia están apuntadas.
- **El conjunto se ha leído antes de trabajar.** Los distintos sistemas de coordenadas y campos los encontramos antes de juntar las capas, no por unos números extraños al final.
- **Las cuentas cuadran.** 151 zonas quemadas encontradas + 59 omitidas = 210 zonas quemadas de EFFIS. 2893 puntos cercanos + 29 lejanos = 2922.
- **La comparación es honesta:** el mismo terreno, el mismo año y la misma vara de medir la superficie para las dos bases.
- **Los sitios dudosos están comprobados en las imágenes**, y la comprobación ha dado respuestas distintas: es decir, comprueba algo, y no confirma algo sabido de antemano.
- **Todo está guardado en ficheros**, y la comprobación se puede repetir.
- **Qué no se ha comprobado.** Los años anteriores a 2012, solo con la comprobación de los autores.

## Dato curioso

La mayor parte de la historia de ESFire30, de 1985 a 2011, la dibujó el satélite Landsat 5. Lo lanzaron el 1 de marzo de 1984 y se esperaba que trabajara tres años [5]. Tomó imágenes de la Tierra durante casi 29 años y se apagó el 5 de junio de 2013. En 2013, el Libro Guinness de los Récords lo registró como el satélite de observación de la Tierra que más tiempo había funcionado [6]. Los cuarenta años de historia de los incendios de nuestra ladera son, en buena parte, mérito de un satélite muy terco.

## Trucos de programador

- **Un proyecto vacío como mesa de trabajo.** Cuando una herramienta necesita marcar muchas capas y el proyecto ya tiene decenas, es más sencillo abrir un proyecto nuevo, hacer una sola operación, guardar el resultado en un fichero y volver.
- **Muchas capas desde `Browser` de una vez.** Clic en la primera, `Shift` y clic en la última, botón derecho → `Add Selected Layers to Project`.
- **Una capa temporal vive hasta que se cierra el proyecto.** Todo lo que pueda hacer falta, guárdalo enseguida en un fichero: `Save to File…` en la ventana de la herramienta. Si la capa ya está creada como temporal, botón derecho → `Make Permanent…`.
- **En GeoPackage, los nombres de los campos no distinguen mayúsculas de minúsculas.** Para él, `area_ha` y `AREA_HA` son el mismo nombre. Si en la tabla ya hay un campo parecido, da otro nombre al nuevo.
- **El tipo de campo, según el sentido.** El año, `Whole Number (integer)`; la superficie, `Decimal Number (real)`. Un tipo con la palabra `List` guarda en una celda una lista entera y no sirve para un solo número.
- **La suma de toda la capa.** `Statistics by categories` con un campo igual en todas las filas (aquí, `COUNTRY`) da una sola fila: la suma de toda la capa.
- **Lo que no se ha unido.** `Join attributes by field value` tiene una segunda salida, `Unjoinable features from first layer`. Es la respuesta ya hecha a la pregunta «qué falta en la segunda lista».
- **Una selección dentro de otra.** En la ventana de expresiones, `Filter Current Selection` deja, de lo ya seleccionado, solo lo que cumple la expresión.

## Términos nuevos

| Término | Qué es |
|---|---|
| ESFire30 | un mapa ya hecho de las zonas quemadas de la España peninsular año por año, 1985–2025, con imágenes Landsat de 30 m |
| composición anual | una imagen montada, píxel a píxel, con las mejores imágenes de un año para una tarea |
| proporción confirmada | la proporción de la superficie de las zonas quemadas de una fuente que han cubierto las zonas quemadas de otra del mismo año |
| cota inferior | un número por debajo del cual el real no puede estar, pero por encima sí |
| capa temporal | una capa que solo vive en la memoria de QGIS y desaparece al cerrar el proyecto |
| `Join attributes by field value` | herramienta de QGIS: une dos capas por el mismo valor de un campo |
| `Reproject layer` | herramienta de QGIS: pasa una capa a otro sistema de coordenadas |
| `Extract selected features` | herramienta de QGIS: guarda los objetos seleccionados de una capa en una capa nueva |
| `Add Selected Layers to Project` | orden del panel `Browser`: añadir al proyecto todas las capas seleccionadas |
| `Filter Current Selection` | orden de la ventana de expresiones: dejar, de lo seleccionado, lo que cumple la expresión |

## Errores posibles

- **En `Merged` hay más de 128 685 objetos, o hay campos ajenos.** En el proyecto de trabajo había alguna otra capa antes de juntar. Quita la capa sobrante y repite el paso 4.
- **En `Extract by location` han salido más de 2669.** No está marcada la casilla `Selected features only` de la capa de concejos, y se ha tomado toda Asturias. Repite el paso 6.
- **`Clip` ha dado 0 objetos.** Se ha quitado la selección en `modis.ba.poly` o en los concejos. Repite las filas 1–5 del paso 9.
- **La superficie no se guarda, y QGIS da un error del campo.** Al campo nuevo le has puesto `area_ha`, y en la tabla de EFFIS ya está `AREA_HA`. Borra el campo nuevo con el botón `Delete Field` y créalo de nuevo con el nombre `eff_ha`.
- **En el campo del año no hay nada (`NULL`).** Se ha elegido otro tipo de campo, por ejemplo uno con la palabra `List`. Borra el campo con el botón `Delete Field` de la barra de la tabla (en modo de edición) y créalo de nuevo con el tipo `Whole Number (integer)`.
- **Las superficies de `eff_ha` o de `area_ha` son diminutas, como 0,0001.** La superficie se ha calculado en una capa en grados: falta `Reproject layer`. Repite el paso 9 desde la fila 10.
- **En `effis_x_esfire` no está el campo `year`.** En `Overlay fields to keep` no está marcado `year`. Repite el paso 11.
- **Salen seleccionados 2301 trozos en lugar de 180.** La expresión está escrita con comillas simples: `'year' = 'eff_year'` compara dos palabras, no dos campos. Hacen falta comillas dobles: `"year" = "eff_year"`.
- **Después de `Filter Current Selection` hay 0 puntos seleccionados.** En su lugar se ha pulsado `Select Features`, y la selección se ha sustituido. Repite el paso 14 desde la fila 8.

## Ejercicio

¿Cuántas de las 59 zonas quemadas de EFFIS omitidas tienen menos de 5 ha en Allande y Tineo, es decir, menos que la mancha más pequeña que puede haber en ESFire30?

:::{dropdown} Respuesta
En `effis_missed`, la expresión `"eff_ha" < 5` selecciona 35 zonas quemadas de 59. Más de la mitad de las omitidas, ESFire30 no podía dibujarlas por su propia regla. Las zonas quemadas omitidas de al menos 5 ha son 24.
:::

## Lo que ya sabemos hacer

- Descargar un conjunto ya hecho de la fuente original y leer cómo está hecho antes de trabajar.
- Juntar muchas capas en una y sacar el año del nombre de la capa.
- Comparar dos bases con honestidad: en el mismo terreno, en el mismo año y con la misma vara de medir.
- Encontrar lo que falta en la segunda base con una unión por el valor de un campo.
- Resolver la discusión entre dos bases con las imágenes de antes y de después.
- Guardar en ficheros todo lo que vaya a hacer falta, y dejar lo temporal solo para los pasos intermedios.

## Qué hemos guardado

| Fichero | Dónde |
|---|---|
| `ESFire30_1985_2025.zip` y la carpeta descomprimida `ESFire30_1985_2025/` | `bustantigo/data/esfire30_<date>/` |
| `esfire30_search.gpkg`: incendios de ESFire30 de 1985–2025 que tocan Allande y Tineo, campo `year`, EPSG:32629 | `bustantigo/work/` |
| `effis_search.gpkg`: zonas quemadas de EFFIS de 2016–2025, recortadas por Allande y Tineo, campos `eff_year` y `eff_ha` | `bustantigo/work/` |
| `effis_x_esfire.gpkg`: trozos de superposición de las zonas quemadas de EFFIS y de ESFire30, campos `id`, `COUNTRY`, `eff_year`, `year` y `area_ha` | `bustantigo/work/` |
| `effis_missed.gpkg`: zonas quemadas de EFFIS sin zona quemada de ESFire30 del mismo año | `bustantigo/work/` |
| `viirs_search.gpkg`: puntos VIIRS en Allande y Tineo | `bustantigo/work/` |
| `viirs_far.gpkg`: puntos de fuego de vegetación hasta 2025 a más de 375 m de las zonas quemadas de ESFire30 | `bustantigo/work/` |
| el proyecto con todas estas capas | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de la lección | `bustantigo/log.txt` |

## Fuentes

1. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. 2026. ESFire30: unravelling four decades of wildfire burned area data in peninsular Spain. *International Journal of Wildland Fire* 35(9): WF26035. https://doi.org/10.1071/WF26035
2. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. ESFire30, version 3 (26 May 2026). Zenodo. CC BY 4.0. https://doi.org/10.5281/zenodo.20257001
3. European Forest Fire Information System (EFFIS). Burnt areas database. © European Union, 1995–2026. <https://forest-fire.emergency.copernicus.eu/>
4. NASA FIRMS. VIIRS 375 m active fire product. <https://firms.modaps.eosdis.nasa.gov/>
5. NASA. Landsat 5. <https://science.nasa.gov/mission/landsat-5/>
6. U.S. Geological Survey. February 11, 2013 — Landsat 5 sets Guinness World Record. <https://www.usgs.gov/landsat-missions/february-11-2013-landsat-5-sets-guinness-world-record>

Imágenes Sentinel-2: Contains modified Copernicus Sentinel data (2015, 2016, 2019, 2021).
