---
title: "3.2 Qué sensor para qué pregunta"
---

> **Ruta de la investigación.** Etapa 3 de 8: qué mide el satélite. Sabemos que el satélite mide la luz reflejada. Hoy comparamos sensores y decidimos cuál hace falta para cada pregunta. De aquí salen nuestros dos ojos: las fotografías aéreas, qué hay sobre el terreno; los satélites, la luz y los cambios.

## Dónde estamos

Ya sabemos por qué una hoja, la hierba seca, el suelo desnudo y la zona quemada dan al satélite números distintos. La hoja refleja mucho en el `NIR`; la zona quemada, más en el `SWIR` que en el `NIR`. Lo más difícil es distinguir la hierba seca del suelo. Pero el satélite no mide un punto, sino un cuadrado sobre el terreno, y no mide la curva entera, sino unos pocos trozos. Además, tenemos un segundo ojo: las fotografías aéreas del PNOA. Con fotografías así se dibujó el mapa oficial de la vegetación que ya hemos abierto. La pregunta de hoy: ¿en qué se diferencian los sensores y cuál necesitamos para cada una de nuestras preguntas?

## Qué tendremos al final

- La capa `PNOA 2023`: la ortofoto de 2023 sobre la zona quemada, desde el servicio del IGN.
- `work/grid_10m.gpkg` y `work/grid_30m.gpkg`: mallas de 10 y 30 m en una ventana de 300 × 300 m dentro de la zona quemada; así caen sobre la ladera los píxeles de Sentinel-2 y de Landsat.
- Una tabla: las cuatro resoluciones del PNOA, de Sentinel-2 y de Landsat.
- Saber comparar sensores por sus cuatro resoluciones y elegir el sensor según la pregunta.

## Preparación

- QGIS 4.4 y el proyecto `bustantigo/project_qgis/bustantigo.qgz`.
- Internet: la ortofoto la abrimos desde el servicio, sin descargarla.
- Una calculadora.

## Investigación

**Para qué lo necesita el proyecto.** Nuestras preguntas sobre la ladera son si vuelve el matorral, si se mantiene el pasto, si queda suelo desnudo y en cuántos años. Para responderlas tenemos que ver *qué* hay en el terreno, y verlo *muchas veces*: antes del incendio, justo después y cada año a partir de entonces. Ningún sensor da todo eso por sí solo. Hoy vemos qué aporta cada uno.

**Qué se sabe: cuatro resoluciones.** En este libro describimos un sensor con cuatro números [CC].

- **Resolución espacial:** el tamaño del cuadrado del terreno que el sensor mide como un todo. En la imagen es el paso de la malla de píxeles, como en el modelo del relieve, donde la celda mide 2 m. Pero el paso de malla del archivo y la resolución del sensor no siempre coinciden. Una imagen se puede remuestrear a cualquier malla, pero no por eso medirá más fino que el sensor [CC].
- **Resolución espectral:** cuántas bandas tiene el sensor, dónde caen en la curva espectral y qué anchura tienen. Cuanto más estrechas y numerosas son las bandas, con más detalle ve el sensor la curva [CC].
- **Resolución temporal:** cada cuánto vuelve el sensor a tomar imagen del mismo sitio [CC].
- **Resolución radiométrica:** cuántos niveles puede tomar el número que el sensor escribe en el píxel. Un sensor de 8 bits distingue 2⁸ = 256 niveles; uno de 12 bits, 2¹² = 4096 [CC].

**Nuestros tres sensores.**

| | PNOA 2023 | Sentinel-2 | Landsat 8 y 9 |
|---|---|---|---|
| Quién toma la imagen | avión, IGN | dos satélites de la ESA | dos satélites de la NASA y el USGS |
| Espacial | 25 cm [1] | 10, 20 y 60 m, según la banda [2] | 30 m; bandas térmicas, 100 m [3] |
| Espectral | en el servicio abierto, color natural, solo `visible` | 13 bandas de 0,44 a 2,2 µm [2] | 8 bandas de 0,43 a 2,29 µm (sin la pancromática) y 2 en el `TIR` [3] |
| Temporal | sobre nuestra ladera: 2006, 2009, 2011, 2014, 2017, 2020, 2023 [4] | 5 días con dos satélites, 10 días con uno [2] | 16 días con uno, 8 días con dos [3] |
| Radiométrica | — | 12 bits [2] | 12 bits Landsat 8, 14 bits Landsat 9 [3] |

Los años del PNOA sobre la ladera los hemos comprobado nosotros en el servicio del IGN: en 2021, 2022 y 2024 el servicio envía sobre la zona quemada una imagen en blanco, es decir, no hay ortofoto.

**Qué opciones hay.**

1. **Solo fotografías aéreas.** A 25 cm se ven arbustos sueltos, piedras, sendas. Pero hay una imagen cada tres años, de un solo día de verano, y solo en el `visible`. Y en el `visible` la zona quemada y la hierba seca se distinguen mal: su diferencia está en el `NIR` y el `SWIR`.
2. **Solo satélite.** Hay `NIR` y `SWIR`, y una imagen cada pocos días. Pero un cuadrado de 10 o 30 m es una mezcla de todo lo que hay dentro, y a ojo no se puede encontrar en él un arbusto.
3. **Los dos juntos.** La fotografía aérea dice *qué* hay en el cuadrado; el satélite, *con qué frecuencia* y *en qué partes del espectro* cambia.

**Nuestra elección y por qué.** La tercera. Así está planteado el plan de la investigación: la fotografía aérea muestra qué hay sobre el terreno, y el satélite, cómo cambia y qué se ve en la luz invisible para el ojo. Hoy lo comprobamos a ojo: pondremos sobre la ortofoto la malla de píxeles de Sentinel-2 y de Landsat y veremos qué cae dentro de un píxel.

**Dónde miramos.** Una ventana de 300 × 300 m: X de 688 600 a 688 900, Y de 4 801 800 a 4 802 100 (EPSG:32629). Está entera dentro de la zona quemada de 2026, casi toda en el parche que había ardido por última vez en 2017. En la ortofoto de 2023 se ven ahí matorral, hierba, manchas claras de roca y de suelo desnudo, sendas: todo lo que necesitamos distinguir.

**Qué nos puede engañar (y cómo nos daremos cuenta).**

- **La malla es un modelo, no la imagen.** Construimos los cuadrados de 10 y 30 m a partir de la esquina de la ventana. Dónde caen los píxeles reales de Sentinel-2 y Landsat lo decide su propia malla. El tamaño es el mismo; las esquinas pueden estar desplazadas. Comprobación: en las conclusiones hablamos solo del tamaño del píxel y de cuánto cabe en él, no de qué arbusto ha caído en qué píxel.
- **Lo que vemos en pantalla no son los píxeles originales.** El servicio WMS envía una imagen ajustada a la escala de la pantalla. A escala pequeña es una copia reducida y los 25 cm no se aprecian. Comprobación: miramos a escala 1:500; así se distinguen los arbustos uno a uno.
- **La descripción de la capa está incompleta.** En la descripción de la capa PNOA 2023 en QGIS aparecen Castilla y León, Madrid, Cantabria, País Vasco, La Rioja y el este de Galicia, pero no Asturias. El catálogo de datos abiertos de España cita expresamente el Principado de Asturias, con una resolución de 25 cm [1]. Comprobación: si en la ventana se ve una imagen y no un campo en blanco, la ortofoto existe.
- **Malla mal colocada.** Si nos equivocamos en una cifra de la extensión, la malla cae donde no debe. Comprobación: QGIS mostrará el número de cuadrados, y lo habremos calculado antes a mano.

## Cómo se hace

### Paso 1. Abrimos la ortofoto PNOA 2023

**Para qué.** Es la vista más detallada de nuestra ladera: 25 cm por píxel. En ella veremos qué cae dentro de un píxel del satélite.

**Data**

- PNOA 2023, servicio WMS «PNOA histórico» del Instituto Geográfico Nacional: `https://www.ign.es/wms/pnoa-historico`, capa `PNOA2023`.
- Licencia: CC BY 4.0. Atribución: «PNOA 2023 CC-BY 4.0 scne.es» [5].

1. Abrimos el proyecto `bustantigo.qgz`.
2. `Layer` → `Add Layer` → `Add WMS/WMTS Layer…`. Se abre la ventana `Data Source Manager | WMS/WMTS`.
3. Debajo de la lista desplegable de conexiones pulsamos `New`. En la ventana de la conexión rellenamos dos campos:
   - `Name`: `IGN PNOA historico`;
   - `URL`: `https://www.ign.es/wms/pnoa-historico`.

   El resto no lo tocamos y pulsamos `OK`.

![Conexión WMS nueva: nombre IGN PNOA historico y dirección del servicio](../../images/ch03-02-wms-connection.jpg)

4. En la lista de conexiones está seleccionada `IGN PNOA historico`. Pulsamos `Connect`. La tabla de capas se llena.
5. En el campo de búsqueda, sobre la tabla, escribimos `PNOA2023`. Queda la rama `Ortoimagenes` → `PNOA anual` → la fila con `Name` `PNOA2023` y `Title` `PNOA 2023`. Hacemos clic en esa fila.
6. Comprobamos en la parte inferior de la ventana:
   - `Image Encoding`: `JPEG`;
   - `Coordinate Reference System`: `EPSG:32629 - WGS 84 / UTM zone 29N`. Es el sistema de nuestro proyecto, y el servicio lo admite.
7. `Add` y luego `Close`.

![La capa PNOA2023 seleccionada; sistema de coordenadas EPSG:32629](../../images/ch03-02-wms-layer.jpg)

8. La capa nueva se ha colocado arriba en la lista de capas y tapa el perímetro de la zona quemada. Arrastramos `effis_294223` con el ratón por encima de `PNOA 2023`.

**Comprobación.** En el mapa, la ortofoto de la ladera en color natural: el verde oscuro del matorral, las manchas claras de roca y de suelo desnudo, las sendas. Encima, el perímetro de la zona quemada.

![Ortofoto PNOA 2023 y perímetro de la zona quemada de 2026, 1:40 000. PNOA 2023 CC-BY 4.0 scne.es; perímetro © European Union, EFFIS](../../images/ch03-02-pnoa-burn.jpg)

### Paso 2. Malla de 10 m: los píxeles de Sentinel-2

**Para qué.** Cuatro bandas de Sentinel-2 —`blue`, `green`, `red` y el `NIR` ancho— miden un cuadrado de 10 × 10 m [2]. Construyamos esos cuadrados en nuestra ventana.

**Data**

- Extensión de la ventana, EPSG:32629: X 688 600–688 900, Y 4 801 800–4 802 100.

Primero lo calculamos a mano. La ventana mide 300 m de ancho y 300 m de alto; 300 / 10 = 30 cuadrados por fila y 30 filas; 30 × 30 = **900** cuadrados.

1. `Vector` → `Research Tools` → `Create Grid…`. Se abre la ventana `Vector Creation - Create Grid`, pestaña `Parameters`.
2. `Grid type`: en la lista desplegable elegimos `Rectangle (Polygon)`. Por defecto aparece `Point`, y nosotros necesitamos cuadrados.
3. `Grid extent`: hacemos clic en el campo y escribimos:

   ```
   688600,688900,4801800,4802100 [EPSG:32629]
   ```

   El orden es este: X a la izquierda, X a la derecha, Y abajo, Y arriba; entre corchetes, el sistema de coordenadas.
4. `Horizontal spacing`: `10`, con las unidades de la derecha en `meters`.
5. `Vertical spacing`: `10`, `meters`.
6. `Horizontal overlay` y `Vertical overlay`: los dejamos en `0.000000`.
7. `Grid CRS`: `EPSG:32629 - WGS 84 / UTM zone 29N`, que viene del proyecto.

![Create Grid: cuadrados, extensión de la ventana, paso de 10 m, sin solape, EPSG:32629, archivo work/grid_10m.gpkg](../../images/ch03-02-create-grid.jpg)

8. `Grid`, en la sección `Outputs`: botón `…` a la derecha del campo → `Save to File…` → carpeta `bustantigo/work`, nombre `grid_10m.gpkg`. `Save`.
9. `Open output file after running algorithm`: la casilla está marcada. Pulsamos `Run`.

**Comprobación.** La ventana pasa a la pestaña `Log`; abajo, `Execution completed` y `Algorithm 'Create grid' finished`. En la lista de capas ha aparecido `grid_10m`.

### Paso 3. Malla de 30 m: los píxeles de Landsat

**Para qué.** Las bandas de Landsat, salvo la pancromática y las térmicas, miden un cuadrado de 30 × 30 m [3].

A mano: 300 / 30 = 10 por fila, 10 filas, 10 × 10 = **100** cuadrados.

1. En la misma ventana, abajo, pulsamos `Change Parameters`: volvemos a la pestaña `Parameters` con todos los campos guardados.
2. `Horizontal spacing`: `30`.
3. `Vertical spacing`: `30`.
4. `Grid`: `…` → `Save to File…` → carpeta `bustantigo/work`, nombre `grid_30m.gpkg`. `Save`.
5. `Run`. Cuando en `Log` aparezca `Algorithm 'Create grid' finished`, pulsamos `Close`.

![Create Grid por segunda vez: paso de 30 m, archivo work/grid_30m.gpkg](../../images/ch03-02-create-grid-30m.jpg)

**Comprobación.** En la lista de capas ha aparecido `grid_30m`. Las dos mallas forman un mismo cuadrado dentro del perímetro de la zona quemada.

![Las mallas en su sitio: un cuadrado de 300 × 300 m dentro de la zona quemada, 1:20 000. PNOA 2023 CC-BY 4.0 scne.es; perímetro © European Union, EFFIS](../../images/ch03-02-window-on-burn.jpg)

### Paso 4. Dibujamos las mallas solo con el contorno

**Para qué.** Los cuadrados rellenos tapan la imagen. Solo necesitamos sus bordes.

1. Doble clic en `grid_30m` en la lista de capas: se abre `Layer Properties`.
2. A la izquierda elegimos `Symbology`.
3. En la mitad inferior de la ventana, en la lista de símbolos `Favorites`, hacemos clic en `outline red`: contorno rojo sin relleno.
4. La línea de este símbolo es gruesa, de 0,96 mm, y tapa la imagen. En el árbol del símbolo, en la parte superior de la ventana, hacemos clic en la fila `Simple Line`, bajo `Fill`.
5. En el campo `Stroke width` escribimos `0.3`; las unidades de la derecha, `Millimeters`.
6. `OK`.
7. Doble clic en `grid_10m` → `Symbology` → en `Favorites`, clic en `outline blue` → fila `Simple Line` → `Stroke width`: `0.3`, `Millimeters` → `OK`.

![El símbolo outline red: contorno sin relleno](../../images/ch03-02-symbology.jpg)

**Comprobación.** Los cuadrados se han vuelto transparentes y solo se ven las líneas finas rojas y azules. Entre ellas se ve bien la imagen.

### Paso 5. Miramos qué cae dentro de un píxel

**Para qué.** Ver con nuestros propios ojos la diferencia entre 25 cm y 10–30 m, y calcularla.

1. Hacemos clic en `grid_30m` en la lista de capas y luego `View` → `Zoom to Layer(s)`. La ventana ocupa todo el mapa; la escala depende del tamaño de la pantalla: en la nuestra, unos 1:2000.

![La ventana entera, a unos 1:2000: cuadrados rojos de 30 m (Landsat) y azules de 10 m (Sentinel-2). PNOA 2023 CC-BY 4.0 scne.es](../../images/ch03-02-grids-2000.jpg)

2. Botón derecho en `grid_10m` → `Show Feature Count`. Lo mismo con `grid_30m`.
3. Abajo en la ventana de QGIS, en el campo `Scale`, escribimos `1:500` y pulsamos `Return` (Windows y Linux: `Enter`).

**Comprobación.** Junto a los nombres de las capas: `grid_10m [900]` y `grid_30m [100]`, como calculamos a mano. Dentro de cada cuadrado rojo hay exactamente 3 × 3 azules.

![1:500: en un cuadrado azul de 10 m hay arbusto, hierba y senda; junto a los nombres de las capas, el número de cuadrados. PNOA 2023 CC-BY 4.0 scne.es](../../images/ch03-02-grids-500.jpg)

4. En el campo `Scale` escribimos `1:250` y pulsamos `Return`. Ahora se ven los propios cuadraditos de la ortofoto: sus píxeles de 25 cm.

![1:250: los cuadraditos de la imagen son píxeles de 25 cm; en un cuadrado azul caben 40 × 40. PNOA 2023 CC-BY 4.0 scne.es](../../images/ch03-02-grids-250.jpg)

Ahora calculamos con la calculadora cuántos píxeles del PNOA caben en un píxel del satélite.

- Sentinel-2, 10 m: 10 / 0,25 = 40 píxeles del PNOA por lado; 40 × 40 = **1600**.
- Landsat, 30 m: 30 / 0,25 = 120; 120 × 120 = **14 400**.

Miramos el cuadrado azul en la pantalla. Dentro hay arbusto, hierba, una mancha de roca, un trozo de senda. El satélite escribirá para todo ese cuadrado un solo número en cada banda: la reflectancia de la mezcla.

### Paso 6. Las bandas: qué trozos de la curva miden los satélites

**Para qué.** Sabemos en qué partes de la curva se diferencian nuestras superficies. Ahora veremos si las bandas de los satélites caen ahí.

**Data**

- Sentinel-2A: centros y anchuras de las bandas [2]; Landsat 8 y 9: límites de las bandas [3].
- Curvas de la hoja fresca de roble y de la superficie quemada, de la biblioteca del USGS [6].

| Sentinel-2 | Centro, µm | Región | Píxel | Landsat 8 y 9 | Límites, µm |
|---|---|---|---|---|---|
| B1 | 0,443 | `visible` | 60 m | B1 | 0,43–0,45 |
| B2 | 0,493 | `blue` | 10 m | B2 | 0,45–0,51 |
| B3 | 0,560 | `green` | 10 m | B3 | 0,53–0,59 |
| B4 | 0,665 | `red` | 10 m | B4 | 0,64–0,67 |
| B5, B6, B7 | 0,704; 0,741; 0,783 | del borde rojo al `NIR` | 20 m | — | — |
| B8 | 0,833 | `NIR`, ancha | 10 m | B5 | 0,85–0,88 |
| B8A | 0,865 | `NIR`, estrecha | 20 m | — | — |
| B9 | 0,945 | `NIR` | 60 m | — | — |
| B10 | 1,374 | `SWIR` | 60 m | B9 | 1,36–1,38 |
| B11 | 1,614 | `SWIR` | 20 m | B6 | 1,57–1,65 |
| B12 | 2,202 | `SWIR` | 20 m | B7 | 2,11–2,29 |

En Landsat todas estas bandas son de 30 m. Además, Landsat tiene la banda pancromática B8 (0,50–0,68 µm, 15 m) y dos bandas en el `TIR`, B10 (10,6–11,19 µm) y B11 (11,50–12,51 µm), que se toman a 100 m [3]. Sentinel-2 no tiene bandas en el `TIR`. En los Landsat 5 y 7 anteriores, las mismas zonas del espectro tienen otros números: el `NIR` es la banda B4, y el `SWIR` hacia 2,2 µm, la banda B7 [7]. Nos hará falta cuando tomemos la historia de incendios ya hecha con imágenes Landsat desde 1985.

![Dónde miden Sentinel-2 (arriba) y Landsat 8–9 (abajo) sobre las curvas de la hoja fresca de roble y de la superficie quemada. El color de cada franja indica el tamaño de píxel de la banda. Curvas: USGS Spectral Library v7 (Kokaly et al. 2017)](../../images/ch03-02-bands.svg)

1. Buscamos en la tabla los tres puntos del espectro donde comparamos las superficies: `red`, 0,665 µm; `NIR`, 0,833 µm; `SWIR`, 2,203 µm.
2. En el esquema miramos en cuál de estas tres bandas están más separadas la curva de la hoja y la de la zona quemada.

**Comprobación.** Nuestras tres longitudes de onda son los centros de las bandas B4, B8 y B12 de Sentinel-2; en Landsat les corresponden B4, B5 y B7. Donde más separadas están la hoja y la zona quemada es en el `NIR`: la hoja refleja 0,85, y la zona quemada, 0,04. En el `red` las dos reflejan poco (0,10 y 0,03), y en el `SWIR`, hacia 2,2 µm, 0,25 y 0,16. Solo en el `SWIR` la zona quemada refleja más que en el `NIR`.

### Paso 7. Cada cuánto y cuántos niveles

**Para qué.** Calcular qué significan la resolución temporal y la radiométrica para nuestra ladera.

**Temporal.** Sentinel-2, con dos satélites, toma imagen de la ladera cada 5 días [2]: 365 / 5 = 73 veces al año. Landsat 8 y 9 juntos, cada 8 días [3]: 365 / 8 ≈ 46 veces. El PNOA sobre la ladera, cada 2–3 años [4]. Cuántas imágenes de satélite saldrán sin nubes sobre la ladera es otra cuestión; la resolveremos cuando elijamos las imágenes.

**Radiométrica.** Con la calculadora: en macOS, `View` → `Scientific`, botón `xʸ`. Windows: modo `Scientific`, botón `xʸ`. Linux: modo `Advanced`, botón `xʸ`. Calculamos:

- 2¹² = **4096** niveles: Sentinel-2 [2] y Landsat 8 [3];
- 2¹⁴ = **16 384** niveles: Landsat 9 [3].

**Comprobación.** 2¹⁴ / 2¹² = 4: Landsat 9 distingue matices cuatro veces más finos que Landsat 8.

### Paso 8. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Which sensor for which question — <today's date>
- PNOA 2023 (WMS https://www.ign.es/wms/pnoa-historico, layer PNOA2023), 25 cm, EPSG:32629
- PNOA years over the burn: 2006, 2009, 2011, 2014, 2017, 2020, 2023
- window 688600-688900, 4801800-4802100 (EPSG:32629), 300 x 300 m, inside the 2026 burn
- work/grid_10m.gpkg: 900 squares (Sentinel-2, 10 m); work/grid_30m.gpkg: 100 squares (Landsat, 30 m)
- PNOA pixels in one satellite pixel: 10 m -> 1600; 30 m -> 14400
- red 0.665 / NIR 0.833 / SWIR 2.203 = Sentinel-2 B4 / B8 / B12 = Landsat B4 / B5 / B7
- revisit: Sentinel-2 5 days, Landsat 8+9 8 days, PNOA 2-3 years; bits: 12 (S2, L8), 14 (L9)
```

Guardamos `log.txt`. Guardamos el proyecto de QGIS: `Project` → `Save`.

## Qué ha salido y qué significa

Cada sensor es fuerte en lo suyo.

- **El PNOA ve qué hay en el terreno.** En un píxel de Sentinel-2 caben 1600 píxeles de la ortofoto, y en uno de Landsat, 14 400. En la imagen de 25 cm, el arbusto, la piedra y la senda son manchas separadas. Pero la imagen solo está en el `visible` y solo hay una cada 2–3 años.
- **Los satélites ven cómo cambia el espectro.** Tienen `NIR` y `SWIR`, justo donde la hoja, la hierba seca, el suelo y la zona quemada reflejan de forma distinta. Y toman imagen cada 5–8 días. Pero el píxel es una mezcla de todo lo que hay dentro.
- **Sentinel-2 es más detallado que Landsat** tanto en el espacio (10 m frente a 30 m) como en el espectro: tiene tres bandas estrechas en el borde rojo, y Landsat no tiene ninguna. A cambio, Landsat tiene bandas térmicas.

Para toda la zona quemada queda así: 700,23 ha en el plano UTM son 7 002 300 m². En píxeles de Sentinel-2 de 100 m², son unos 70 000 píxeles; en píxeles de Landsat de 900 m², unos 7800; en píxeles del PNOA de 0,0625 m², unos 112 millones.

De aquí sale la regla del plan de la investigación: cada instrumento, para lo suyo. La fotografía aérea, para ver qué hay sobre el terreno y elegir sitios de referencia. El satélite, para la luz y los cambios: Sentinel-2 para el mapa de la zona quemada, y las imágenes PlanetScope, con píxel de 3 m, para distinguir la hierba del suelo desnudo. La altura del matorral la dará el láser desde avión. De PlanetScope y del láser hablaremos más adelante, de cada uno en su lección.

**Límites del resultado.** Nuestra malla es un modelo de los píxeles, no los píxeles reales de la imagen: el tamaño es el mismo, pero la posición de las esquinas puede ser otra. De cómo mezcla el píxel las superficies, de momento solo hablamos con palabras; los números de la mezcla los calcularemos cuando abramos la imagen.

## Tres preguntas

1. ¿Por qué no bastan las fotografías aéreas de 25 cm para responder a nuestras preguntas sobre la ladera?

   :::{dropdown} Respuesta
   Están en el `visible`, y la zona quemada, la hierba seca y el suelo desnudo se distinguen en el `NIR` y el `SWIR`. Y hay una imagen cada 2–3 años: con ellas no se puede ver en qué mes y en qué año volvió el verde.
   :::

2. Si el píxel de Landsat mide 30 m, ¿se puede ver en una imagen Landsat una senda de 1 m de ancho?

   :::{dropdown} Respuesta
   Como objeto separado, no: la senda ocupa una fracción pequeña del cuadrado de 30 × 30 m, y el píxel refleja la mezcla. Hay una excepción: si un objeto pequeño refleja mucho más que todo lo que lo rodea, puede subir de forma apreciable el número del píxel [CC].
   :::

3. ¿Qué importa más para la pregunta «en cuántos años vuelve el matorral»: la resolución espacial o la temporal?

   :::{dropdown} Respuesta
   Hacen falta las dos, pero para cosas distintas. La temporal, para ver la evolución año tras año. La espacial, para que el píxel sea más pequeño que las manchas de matorral y de hierba de la ladera. Por eso el plan usa un satélite de píxel pequeño e imágenes de años distintos.
   :::

## Por qué podemos fiarnos

- **Los números de los sensores vienen de las fuentes originales:** la ESA para Sentinel-2 [2], el USGS para Landsat [3] y el catálogo de datos abiertos de España para el PNOA 2023 [1].
- **Los años del PNOA sobre la ladera están comprobados en el servicio:** en los años sin ortofoto, el servicio envía sobre la ventana una imagen en blanco [4].
- **Las mallas están comprobadas dos veces.** A mano: 30 × 30 = 900 y 10 × 10 = 100. En QGIS: `Show Feature Count` muestra 900 y 100. Dentro de cada cuadrado de 30 m hay exactamente 3 × 3 cuadrados de 10 m.
- **Las bandas coinciden con el trabajo anterior.** Los centros de B4, B8 y B12 (0,665, 0,833 y 2,202 µm) son los puntos donde comparamos las curvas. La pequeña diferencia en B12 (2,202 frente a 2,203) se debe al redondeo; en Sentinel-2B y Sentinel-2C el centro de B12 es algo distinto: 2,186 y 2,191 µm [2].
- **La aritmética, con calculadora:** 10 / 0,25 = 40, 40² = 1600; 2¹² = 4096.
- **Qué no se ha comprobado.** Dónde caen exactamente sobre nuestra ventana los píxeles de una imagen real de Sentinel-2 y de Landsat, y qué día del verano se tomó el PNOA 2023.

## Dato curioso

En el mismo servicio del IGN, además de las ortofotos anuales del PNOA, está la ortofoto del vuelo americano de 1956–1957: el Army Map Service de Estados Unidos fotografió entonces una parte de España [4]. Sobre nuestra ventana hay imagen de ese vuelo. Su resolución en Asturias es de 1 m, cuatro veces más gruesa que la del PNOA, pero en ella se ve la ladera hace casi 70 años, mucho antes de los primeros satélites Landsat.

## Trucos de programador

- **La extensión, como texto.** En el campo `Grid extent` se puede escribir `xmin,xmax,ymin,ymax [EPSG:…]`. Es más preciso que arrastrar un rectángulo con el ratón y se repite al pie de la letra.
- **Primero calculamos a mano y luego miramos en QGIS.** `Show Feature Count` muestra al momento el número de objetos de la capa: una comprobación rápida, sin tablas.
- **`Change Parameters` después de ejecutar.** Se conservan todos los campos; cambiamos solo lo que es distinto y volvemos a ejecutar.
- **El servicio en lugar de la descarga.** Para mirar, basta con el WMS; descargar la imagen solo hace falta cuando vayamos a medir sobre ella.
- **Una imagen en blanco también es una respuesta.** Si el servicio envía blanco sobre nuestra ventana, ese año no hay ortofoto allí.

## Términos nuevos

| Término | Qué es |
|---|---|
| Sensor (sensor) | instrumento que mide la luz: la cámara de un avión, el escáner de un satélite |
| Resolución espacial (spatial resolution) | tamaño del cuadrado del terreno que el sensor mide como un todo |
| Resolución espectral (spectral resolution) | cuántas bandas hay, dónde caen en la curva y qué anchura tienen |
| Resolución temporal (temporal resolution) | cada cuánto toma el sensor imagen del mismo sitio |
| Resolución radiométrica (radiometric resolution) | cuántos niveles puede tomar el número del píxel; con 12 bits, 4096 |
| Banda (band) | tramo del espectro que el sensor mide con un solo número |
| Fotografía aérea, ortofoto (orthophoto) | imagen tomada desde un avión y llevada a la geometría del mapa |
| WMS (Web Map Service) | servicio que envía una imagen del mapa ajustada a nuestra pantalla |

## Errores posibles

**Sobre la ventana aparece una imagen en blanco en lugar de la ortofoto.** Se ha elegido la capa de un año en que no se voló sobre la ladera (por ejemplo, `PNOA2022`), o la extensión no está donde debe. Comprueba el nombre de la capa: `PNOA2023`.

**En `Vertical overlay` o en otro campo aparece de pronto −1 u otro número.** La rueda del ratón sobre un campo numérico cambia su valor. Desplázate por la ventana con la barra de desplazamiento de la derecha o desde una zona vacía, no sobre un campo. Antes de `Run`, comprueba que los solapes están en `0.000000`.

**Salen puntos en lugar de cuadrados.** En `Grid type` se ha quedado `Point`. `Change Parameters` → `Rectangle (Polygon)` → `Run`.

**No hay 900 cuadrados y la malla no está sobre la zona quemada.** Hay un error en una cifra de la extensión o se ha invertido el orden de X e Y. Compara el campo `Grid extent` con el texto del paso 2, carácter por carácter.

**A escala 1:500 la imagen se ve borrosa.** El servicio todavía está cargando la imagen: espera unos segundos. Si tarda mucho, comprueba la conexión a internet.

## Pruébalo con tus datos

Construye una malla de 10 m sobre 300 × 300 m en un sitio cuyo terreno conozcas: un campo, el borde de un bosque, un patio. Toma la extensión en el sistema de coordenadas de tu proyecto, en múltiplos de 10 m. ¿Cuántas superficies distintas caen en un cuadrado? ¿Sería «puro» ahí un píxel de Sentinel-2?

## Tres ejercicios

1. Construye una malla de 20 m en la misma ventana y guárdala como `work/grid_20m.gpkg`. Calcula antes cuántos cuadrados habrá y cuántos píxeles del PNOA caben en un cuadrado.

   :::{dropdown} Respuesta
   300 / 20 = 15; 15 × 15 = 225 cuadrados. 20 / 0,25 = 80; 80 × 80 = 6400 píxeles del PNOA. Ese es el tamaño de píxel de las bandas de Sentinel-2 del borde rojo, del `NIR` estrecho y del `SWIR`.
   :::

2. El modelo del relieve con el que calculamos la pendiente es una malla de 2 m. ¿Cuántas de sus celdas caben en un píxel de Sentinel-2 y en uno de Landsat?

   :::{dropdown} Respuesta
   10 / 2 = 5, 5 × 5 = 25 celdas; 30 / 2 = 15, 15 × 15 = 225 celdas. La pendiente y la orientación bajo un píxel del satélite se pueden promediar sobre esas celdas.
   :::

3. Con el esquema de bandas y la tabla de reflectancias de las seis superficies: ¿cuál de las bandas B4, B8 y B12 de Sentinel-2 distingue mejor la hoja viva de la zona quemada, y cuál peor? ¿Qué bandas de Landsat les corresponden?

   :::{dropdown} Respuesta
   La mejor es B8 (`NIR`, 0,833 µm): la hoja refleja 0,85 y la zona quemada, 0,04; la diferencia es 0,81. La peor es B4 (`red`, 0,665 µm): 0,10 y 0,03, una diferencia de 0,07; en B12 (`SWIR`, 2,202 µm), 0,25 y 0,16, una diferencia de 0,09. En Landsat les corresponden B5, B4 y B7.
   :::

## Lo que ya sabemos hacer

- Describir un sensor con sus cuatro resoluciones: espacial, espectral, temporal y radiométrica.
- Abrir en QGIS las ortofotos del PNOA de cada año desde el servicio WMS del IGN.
- Construir una malla de cuadrados de un tamaño dado a partir de una extensión escrita como texto, y comprobarla con el número de objetos.
- Encontrar qué bandas de Sentinel-2 y de Landsat miden los puntos de la curva espectral que necesitamos.
- Explicar por qué la investigación necesita dos ojos: la fotografía aérea y el satélite.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| `grid_10m.gpkg`: 900 cuadrados de 10 m | `bustantigo/work/` |
| `grid_30m.gpkg`: 100 cuadrados de 30 m | `bustantigo/work/` |
| `grid_20m.gpkg`: 225 cuadrados de 20 m (ejercicio 1) | `bustantigo/work/` |
| la capa `PNOA 2023` (servicio WMS) y los estilos de las mallas | `bustantigo/project_qgis/bustantigo.qgz` |
| la anotación de hoy | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [CC]: Natural Resources Canada, Canada Centre for Mapping and Earth Observation. Tutorial: Fundamentals of Remote Sensing, 2.3 Spatial Resolution, Pixel Size, and Scale; 2.4 Spectral Resolution; 2.5 Radiometric Resolution; 2.6 Temporal Resolution. <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/spatial-resolution-pixel-size-scale> — consultado el 10 de diciembre de 2026.

1. datos.gob.es. Ortofotos PNOA Anual de 2023 (IGN/CNIG): Castilla y León, Principado de Asturias, Comunidad Foral de Navarra y Comunidad de Madrid, 25 cm. <https://datos.gob.es/es/catalogo/e0dat0002-ortofotos-pnoa-anual-de-2023> — consultado el 10 de diciembre de 2026.
2. ESA, Copernicus SentiWiki. Sentinel-2 Mission: MSI band specifications (centros y anchuras de las bandas de Sentinel-2A, 2B y 2C; píxel de 10/20/60 m; 12 bits; revisita de 5 días con dos satélites y de 10 días con uno). <https://sentiwiki.copernicus.eu/web/s2-mission> — consultado el 10 de diciembre de 2026.
3. USGS. What are the band designations for the Landsat satellites? <https://www.usgs.gov/faqs/what-are-band-designations-landsat-satellites>; USGS. Landsat 9 (14 bits en OLI-2; 16 días cada satélite y 8 días junto con Landsat 8). <https://www.usgs.gov/landsat-missions/landsat-9> — consultado el 10 de diciembre de 2026.
4. Instituto Geográfico Nacional. WMS «Ortofotos históricas de España y PNOA anual», <https://www.ign.es/wms/pnoa-historico> — lista de capas (`GetCapabilities`) y peticiones de imagen sobre la ventana 688600–688900, 4801800–4802100 (EPSG:32629) para cada año; descripción de la capa `AMS_1956-1957` — consultado el 10 de diciembre de 2026.
5. Instituto Geográfico Nacional. Condiciones de uso de los productos y servicios del IGN (CC BY 4.0, Orden FOM/2807/2015; fórmula de atribución «<producto> <fecha> CC-BY 4.0 <productor>»). <https://www.ign.es/resources/licencia/Condiciones_licenciaUso_IGN.pdf> — consultado el 10 de diciembre de 2026.
6. Kokaly, R. F. et al. (2017). USGS Spectral Library Version 7 Data. U.S. Geological Survey data release, CC0 1.0. https://doi.org/10.5066/F7RR1WDJ
7. U.S. Geological Survey. What are the band designations for the Landsat satellites? Landsat 4–5 TM y Landsat 7 ETM+: `NIR`, banda 4; `SWIR` 2, banda 7. <https://www.usgs.gov/faqs/what-are-band-designations-landsat-satellites> — consultado el 16 de diciembre de 2026.
