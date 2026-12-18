---
title: "3.1 Luz, longitud de onda, reflectancia"
---

> **Ruta de la investigación.** Etapa 3 de 8: qué mide el satélite. El lugar y el relieve están descritos. Hoy vemos cómo reflejan la luz la hoja, el carbón, el suelo y el agua. En esta física se apoyan tanto el mapa de la zona quemada como la diferencia entre hierba y matorral.

## Dónde estamos

Hasta ahora hemos trabajado con la forma del terreno: el perímetro de la zona quemada, los parches según el último incendio, las altitudes, la pendiente y la orientación. Entendemos un ráster como una malla de medidas en la que cada celda tiene un número; en el modelo del relieve, ese número es la altitud. En una imagen de satélite las celdas también tienen números, pero ya no son altitudes, sino la fracción de la luz solar que la superficie ha reflejado hacia el satélite. Al principio del libro vimos la zona quemada de Bustantigo en una imagen Sentinel-2: en pantalla, lo quemado sale pardo oscuro y la vegetación viva, verde. ¿Por qué? Para leer las imágenes en lugar de adivinar, necesitamos física. La pregunta de hoy: ¿por qué una hoja, la zona quemada, el suelo y el agua dan al satélite números distintos?

## Qué tendremos al final

- `data/usgs_splib07_<date>/`: la biblioteca espectral del USGS, con curvas de reflectancia medidas de cientos de materiales. En el resto del libro, «la biblioteca del USGS».
- `work/spectra_usgs.xlsx`: un libro de Excel con seis curvas de la biblioteca en la hoja `Sheet1` y su gráfico en la hoja `spectra_chart`. En el resto del libro, «las curvas del USGS».
- Una tabla: la reflectancia de seis superficies en tres puntos del espectro donde mide Sentinel-2.
- Saber construir y leer una curva espectral y distinguir la luz reflejada de la emitida.

## Preparación

- Una hoja de cálculo: Microsoft Excel (macOS, Windows) o LibreOffice Calc, que es gratuita (macOS, Windows, Linux).
- Un editor de texto sencillo: en macOS, TextEdit; en Windows, Notepad; en Linux, Text Editor.
- Una calculadora.

## Investigación

**Para qué lo necesita el proyecto.** Las cuatro preguntas de la investigación —dónde está la zona quemada, si ha vuelto el matorral, si se mantiene el pasto, si ha quedado suelo desnudo— se reducen a una: qué cubre la ladera en esta celda. El satélite solo nos da números: la reflectancia en unas pocas longitudes de onda. Si el arbusto, la hierba, el suelo y la zona quemada tienen reflectancias distintas, podemos distinguirlos. Si se parecen, ningún método los separará de forma fiable. Hoy miramos dónde se separan las reflectancias de las superficies y dónde se parecen.

**Las palabras que usamos en todo el libro.** Para la luz usamos cuatro verbos y una magnitud, sin sinónimos.

- Una superficie **refleja** la luz, la **absorbe** o la **transmite** (la deja pasar) [CC]. Además, todo cuerpo **emite** luz por sí mismo, con más intensidad y en ondas más cortas cuanto más caliente está.
- La **reflectancia** es la fracción de la luz incidente que la superficie refleja: de 0 (lo absorbe todo) a 1 (lo refleja todo).
- La **longitud de onda** es lo que distingue una luz de otra. La medimos en micrómetros, µm (la milésima parte de un milímetro).
- A las regiones del espectro las llamamos por su nombre en inglés, siempre con su intervalo:

| Nombre | Intervalo | Qué es |
|---|---|---|
| `visible` | 0,4–0,7 µm | la luz que ve el ojo [CC]; incluye `blue` (0,446–0,500 µm), `green` (0,500–0,578 µm) y `red` (0,620–0,7 µm) [CC] |
| `NIR` | 0,7–1,3 µm | infrarrojo cercano; lo trae el Sol y la superficie lo refleja |
| `SWIR` | 1,3–3 µm | infrarrojo de onda corta; también solar, también reflejado |
| `TIR` | 3–100 µm | infrarrojo térmico; lo emite la propia superficie [CC] |

El límite entre `NIR` y `SWIR` en 1,3 µm es convencional: es donde lo ponemos en este libro. A toda la región de 0,7 a 3 µm se la llama también infrarrojo reflejado, y a la de 3 a 100 µm, infrarrojo térmico [CC].

Una longitud de onda concreta la escribimos así: el nombre de la región y el número, por ejemplo `red`, 0,665 µm; `NIR`, 0,833 µm; `SWIR`, 2,203 µm. La **curva espectral** es la reflectancia de una superficie en todas las longitudes de onda seguidas.

**Qué se sabe de nuestras superficies.**

- **Hoja.** La clorofila absorbe el `blue` y el `red` y refleja el `green` [CC]. Las células de una hoja sana reflejan el `NIR` [CC]. El agua de la hoja absorbe en el `SWIR`, hacia 1,45 y 1,94 µm; cuando la hoja pierde agua, su reflectancia aumenta, sobre todo en esas longitudes de onda [3].
- **Agua.** El agua absorbe el `red` y el `NIR` más que el `blue` [CC].
- **Zona quemada.** Después de un incendio, la reflectancia en el `NIR` es baja y en el `SWIR`, alta [4].

**Reflejado y emitido.** La longitud de onda en la que un cuerpo emite con más intensidad es ≈ 2898 / T µm, donde T es la temperatura en kelvin (ley de Wien) [5]. El Sol (5772 K [6]) emite con más intensidad en el `visible`, hacia 0,50 µm. El suelo de la ladera a 15 °C (288 K), en el `TIR`, hacia 10 µm. El fuego de un incendio forestal (600–1000 K [7]), hacia 2,9–4,8 µm. Las bandas de Sentinel-2 están en el `visible`, el `NIR` y el `SWIR`, de 0,44 a 2,2 µm: ahí el satélite mide la luz solar reflejada, no el calor de la superficie.

![Reflejado y emitido: curvas de emisión del Sol (5772 K), del fuego de un incendio forestal (1000 K) y del suelo (288 K), cada una escalada a su propio pico. El Sol emite con más intensidad hacia 0,5 µm (visible), el fuego hacia 2,9 µm y el suelo hacia 10 µm (TIR). Las bandas de Sentinel-2 están entre 0,44 y 2,2 µm](../../images/ch03-01-sun-and-earth.svg)

**Qué opciones hay.** Necesitamos curvas de reflectancia reales de nuestras superficies.

1. **Una figura ya hecha de un libro o un artículo.** Se ve la forma de la curva, pero no hay números y no hay nada que comprobar.
2. **Medirlas nosotros con un espectrómetro de campo.** Sería lo mejor para nuestra ladera, pero no tenemos espectrómetro.
3. **Una biblioteca espectral abierta:** curvas medidas con espectrómetro, con la descripción de las muestras. Hay dos grandes: la biblioteca del USGS, versión 7 [1, 2], y la biblioteca ECOSTRESS de la NASA [8].

**Nuestra elección y por qué.** La biblioteca del USGS. Es de dominio público (CC0 1.0), está en archivos de texto sencillos y tiene una curva de superficie quemada; ECOSTRESS no tiene un grupo aparte para zonas quemadas. Las seis curvas que necesitamos están medidas con espectrómetros del mismo tipo (ASD) y sobre la misma malla: 2151 valores de 0,35 a 2,5 µm, uno cada 0,001 µm [1]. Las curvas las construiremos nosotros en la hoja de cálculo: cada número del gráfico saldrá de un archivo de la biblioteca.

Tomamos seis curvas. Ninguna es de Asturias: son muestras de Estados Unidos.

| En nuestra ladera | Muestra de la biblioteca del USGS | Dónde se midió |
|---|---|---|
| hoja | hoja fresca de roble | en laboratorio |
| matorral | arbusto de chamise, un matorral perennifolio de California | en campo |
| hierba seca del pasto | hierba seca dorada | en laboratorio |
| suelo desnudo | limo seco de un lago desértico | en campo |
| zona quemada | superficie quemada | en campo |
| agua | agua de marisma | en campo |

**Qué nos puede engañar (y cómo nos daremos cuenta).**

- **No son nuestras plantas ni nuestro suelo.** Nosotros tenemos tojo, brezo y nuestros suelos, no matorral californiano ni limo del desierto. La forma de la curva —dónde están los valles y las subidas— la fijan la clorofila, las células de la hoja y el agua; eso es física y es igual en todas partes. Los números exactos, no. Comprobación: en las conclusiones comparamos la forma y el orden de las superficies, no las centésimas.
- **Laboratorio y campo.** En el laboratorio el espectrómetro mide una sola hoja; en el campo, el arbusto entero, con las sombras entre las ramas y el suelo de debajo. Comprobación: compararemos la hoja y el arbusto en el `NIR`, 0,833 µm.
- **Bandas eliminadas.** En las curvas de campo, una parte de los valores está sustituida por el número −1,23·10³⁴: así marca la biblioteca las bandas en las que los gases del aire absorbieron la luz en su camino hacia el espectrómetro [1]. Si no las quitamos, el gráfico se rompe. Comprobación: Excel dirá cuántas celdas ha vaciado; deben ser 980.
- **Unidades.** La longitud de onda va en µm y la reflectancia es una fracción de 0 a 1, no nanómetros ni porcentajes. Comprobación: la primera longitud de onda es 0,350 y la última, 2,500; la reflectancia no pasa de 1.
- **Un número pegado como texto.** Entonces no se puede ni calcular ni representar. Comprobación: Excel muestra `Count` en la parte inferior de la ventana, y los números quedan alineados a la derecha de la celda.

## Cómo se hace

### Paso 1. Descargamos la biblioteca

**Para qué.** Tener las curvas como números que se pueden comprobar.

**Data**

- USGS Spectral Library Version 7, archivo `ASCIIdata_splib07a.zip`: las curvas medidas, en formato de texto, 20,8 MB.
- Licencia: CC0 1.0, dominio público [2]. Atribución: Kokaly, R. F. et al., 2017, USGS Spectral Library Version 7 Data, https://doi.org/10.5066/F7RR1WDJ.

1. Abrimos en el navegador la página <https://www.sciencebase.gov/catalog/item/586e8c88e4b0f5ce109fccae> — `Spectra of materials in ASCII format`.
2. En la lista `Attached Files` hacemos clic en el nombre `ASCIIdata_splib07a.zip` (con la leyenda `“measured spectra”`, 20.8 MB). El archivo se guarda en la carpeta de descargas.
3. En la carpeta `bustantigo/data/` creamos la carpeta `usgs_splib07_<date>` con la fecha de hoy, por ejemplo `usgs_splib07_2026-12-10`.
4. Movemos `ASCIIdata_splib07a.zip` de descargas a esa carpeta: en macOS, lo arrastramos en Finder desde `Downloads`. Windows: en el Explorador seleccionamos el archivo en `Downloads`, `Ctrl+X`, abrimos la carpeta nueva, `Ctrl+V`. Linux: igual, en el gestor de archivos.
5. Lo descomprimimos: en macOS, doble clic en el archivo comprimido. Windows: clic derecho en el archivo → `Extract All…` → `Extract`. Linux: clic derecho → `Extract Here`.

**Comprobación.** Junto al archivo comprimido ha aparecido la carpeta `ASCIIdata_splib07a`. Dentro están las carpetas de los capítulos (`ChapterV_Vegetation`, `ChapterS_SoilsAndMixtures` y otras) y los archivos de longitudes de onda, entre ellos `splib07a_Wavelengths_ASD_0.35-2.5_microns_2151_ch.txt`.

### Paso 2. La columna de longitudes de onda

**Para qué.** En la biblioteca, las longitudes de onda están en un archivo aparte: uno para todas las curvas del espectrómetro ASD. Es el eje X de nuestro gráfico.

**Data**

- `ASCIIdata_splib07a/splib07a_Wavelengths_ASD_0.35-2.5_microns_2151_ch.txt`: la primera línea es el encabezado y luego vienen 2151 números, uno por línea. La notación `3.4999999e-001` significa 3,4999999 · 10⁻¹, es decir, 0,35 µm.

1. Abrimos el archivo en el editor de texto: en macOS, clic derecho en el archivo → `Open With` → `TextEdit`. Windows: clic derecho → `Open with` → `Notepad`. Linux: clic derecho → `Open With` → `Text Editor`.
2. `Edit` → `Select All` y luego `Edit` → `Copy` (macOS: `Cmd+A`, `Cmd+C`; Windows y Linux: `Ctrl+A`, `Ctrl+C`).
3. En Excel: `File` → `New` (`Cmd+N`; Windows: `Ctrl+N`). Si Excel muestra la galería de plantillas, elegimos `Blank Workbook` → `Create`.
4. Hacemos clic en la celda `A1` y pegamos: `Cmd+V` (Windows: `Ctrl+V`). En LibreOffice Calc, al pegar se abre la ventana `Text Import`: pulsamos `OK`.
5. Hacemos clic en `A1`, escribimos `wavelength_um` y pulsamos `Return` (Windows y Linux: `Enter`). El nombre sustituye al largo encabezado de la biblioteca.

![El archivo de longitudes de onda de la biblioteca del USGS en TextEdit: la primera línea es el encabezado y después viene un número por línea](../../images/ch03-01-textedit-wavelengths.jpg)

**Comprobación.** Hacemos clic en `A2`: en la barra de fórmulas, sobre la tabla, aparece `0.34999999`. Los números de la columna quedan alineados a la derecha de las celdas: Excel los ha entendido como números.

### Paso 3. Seis curvas

**Para qué.** Poner las seis superficies una al lado de otra, sobre el mismo eje de longitudes de onda. Cada archivo tiene las mismas 2151 líneas que el de longitudes de onda, en el mismo orden, así que las filas de la tabla coinciden solas.

**Data**

- Seis archivos de la carpeta `ASCIIdata_splib07a` (las rutas, abajo). En cada uno, la primera línea es el nombre de la muestra y luego vienen 2151 valores de reflectancia.

Con cada archivo hacemos lo mismo: lo abrimos en el editor de texto, como en el paso 2; `Edit` → `Select All`, `Edit` → `Copy`; en Excel hacemos clic en la primera celda de la columna, `Cmd+V` (`Ctrl+V`); hacemos clic en esa misma celda, escribimos el nombre corto y `Return` (`Enter`).

1. `ChapterV_Vegetation/splib07a_Oak_Oak-Leaf-1_fresh_ASDFRa_AREF.txt` → celda `B1`, nombre `oak_leaf_fresh`.
2. `ChapterV_Vegetation/splib07a_Chamise_CA01-ADFA-1_bush_1_ASDFRa_AREF.txt` → celda `C1`, nombre `chamise_bush`.
3. `ChapterV_Vegetation/splib07a_Grass_Golden_Dry_GDS480_ASDFRa_AREF.txt` → celda `D1`, nombre `dry_grass`.
4. `ChapterS_SoilsAndMixtures/splib07a_Stonewall_Playa_Dry_Mud_2001_ASDFRa_AREF.txt` → celda `E1`, nombre `dry_mud`.
5. `ChapterS_SoilsAndMixtures/splib07a_BurnArea_TopSurface_WRF00-02_ASDFRb_AREF.txt` → celda `F1`, nombre `burned_surface`.
6. `ChapterV_Vegetation/splib07a_MarshWater_CRMS121v69-NoGlnt_ASDFRa_AREF.txt` → celda `G1`, nombre `marsh_water`.

**Comprobación.** Hacemos clic en la letra de la columna `A`, encima de la tabla, y luego, con `Shift` pulsada, en la letra `G`: quedan seleccionadas siete columnas. En la parte inferior de la ventana, Excel muestra `Count: 15064`: siete columnas de 2152 celdas (el nombre y 2151 números).

### Paso 4. Los números en el formato de siempre

**Para qué.** Excel muestra los números como `3.50E-01`. Con tres decimales se leen mejor: 0.350.

1. Las columnas `A`–`G` están seleccionadas (como en la comprobación del paso 3).
2. `Format` → `Cells…`. En la ventana `Format Cells`, pestaña `Number`, en la lista `Category` elegimos `Number`.
3. `Decimal places`: `3`.
4. `OK`.

![La ventana Format Cells: categoría Number, tres decimales](../../images/ch03-01-format-cells.jpg)

**Comprobación.** En `A2` se ve `0.350`. Las columnas `C`, `F` y `G` se han vuelto muy anchas: contienen los números enormes de las bandas eliminadas. Los quitaremos en el paso siguiente.

En LibreOffice: `Format` → `Cells…` → pestaña `Numbers` → `Category`: `Number`, `Decimal places`: `3` → `OK`.

### Paso 5. Quitamos las bandas eliminadas

**Para qué.** En tres curvas de campo —las del arbusto, la zona quemada y el agua— una parte de las bandas está marcada con el número −1,23·10³⁴. No es una reflectancia, sino una marca de «aquí no se ha medido». Dejamos esas celdas vacías, y en el gráfico habrá un hueco.

1. En el cuadro `Name Box`, a la izquierda de la barra de fórmulas, escribimos `B2:G2152` y `Return` (`Enter`): queda seleccionada toda la tabla de reflectancias.
2. `Edit` → `Find` → `Replace…`. Se abre la ventana `Find & Replace` en la pestaña `Replace`. En Excel para Windows: `Ctrl+H`; en LibreOffice: `Edit` → `Find & Replace…`.
3. `Find what`: `-1.23E+34`. `Replace with`: lo dejamos vacío.
4. Pulsamos `Options` y marcamos la casilla `Find entire cells only` (en Excel para Windows, `Match entire cell contents`; en LibreOffice, `Entire cells`). Sin ella, la sustitución podría tocar una parte de otro número.
5. `Replace All`. Excel responde: `All finished. We made 980 replacements.` Pulsamos `OK` y luego `Close`.
6. Seleccionamos las columnas `A`–`G`, como en la comprobación del paso 3, y elegimos `Format` → `Column` → `AutoFit Selection`: el ancho de las columnas se ajusta al contenido.

![La ventana Find & Replace: buscar −1.23E+34, reemplazar por nada, casilla Find entire cells only marcada](../../images/ch03-01-replace.jpg)

![Mensaje de Excel: 980 sustituciones hechas](../../images/ch03-01-replace-980.jpg)

**Comprobación.** 980 sustituciones: arbusto, 295; zona quemada, 276; agua, 409; la hoja, la hierba y el limo no tienen bandas eliminadas. Con las columnas `A`–`G` seleccionadas, abajo en la ventana: `Count: 14084` (15 064 − 980).

### Paso 6. Fijamos la fila de nombres

**Para qué.** La tabla es larga: 2152 filas. Queremos que los nombres de las columnas estén siempre arriba, vayamos donde vayamos.

1. En `Name Box` escribimos `A1` y `Return`: la tabla vuelve al principio. Esto es importante: Excel fija la fila que en ese momento se ve en primer lugar.
2. Pestaña `View` de la cinta → `Freeze Panes` → `Freeze Top Row`.

En LibreOffice: `View` → `Freeze Cells` → `Freeze First Row`.

![La tabla de las seis curvas: longitud de onda en µm y reflectancia de seis superficies, con tres decimales](../../images/ch03-01-table.jpg)

**Comprobación.** Nos desplazamos hacia abajo por la tabla: la fila 1, con los nombres de las columnas, se queda arriba.

### Paso 7. El gráfico

**Para qué.** Ver las curvas enteras y comparar su forma.

1. En `Name Box` escribimos `A1:G2152`, `Return`.
2. `Insert` → `Chart` → `X Y (Scatter)`. Excel inserta un gráfico de dispersión.
3. Con el gráfico seleccionado, en la cinta aparece la pestaña `Chart Design`. `Chart Design` → `Change Chart Type` → `X Y (Scatter)` → en la segunda fila de imágenes, la segunda: `Scatter with Straight Lines`. Los puntos se unen con líneas finas.
4. `Chart Design` → `Move Chart` → `New sheet`, nombre `spectra_chart` → `OK`. El gráfico ocupa una hoja propia, a pantalla completa.
5. Clic derecho en los números del eje horizontal → `Format Axis…`. A la derecha se abre el panel `Format Axis`, sección `Axis Options` → `Bounds`: `Minimum`, `0.3`; `Maximum`, `2.5`; `Units`: `Major`, `0.2`. Confirmamos cada número con `Return`. Cerramos el panel con la cruz.
6. `Chart Design` → `Add Chart Element` → `Axis Titles` → `Primary Horizontal`. Otra vez: `Add Chart Element` → `Axis Titles` → `Primary Vertical`.
7. Rótulos. Hacemos clic en el rótulo del eje horizontal, `Axis Title`, y luego en la barra de fórmulas, sobre la hoja; escribimos `wavelength, um` y `Return`. Lo mismo con el rótulo del eje vertical, `reflectance (0-1)`, y con el título del gráfico, `Chart Title`: `USGS Spectral Library v7: six surfaces`.

Tiene que ser un gráfico de dispersión (`X Y (Scatter)`): así, en el eje X van las longitudes de onda de la columna `A` y no los números de fila.

En Excel para Windows: pestaña `Insert` → icono `Insert Scatter (X, Y) or Bubble Chart` → `Scatter with Straight Lines`. En LibreOffice: `Insert` → `Chart…` → `XY (Scatter)` → `Lines Only` → `Finish`; los límites del eje, con doble clic en el eje → pestaña `Scale`.

![El panel Format Axis: límites del eje horizontal 0.3 y 2.5, intervalo 0.2](../../images/ch03-01-format-axis.jpg)

![Nuestro gráfico en Excel: seis curvas de la biblioteca del USGS de 0,35 a 2,5 µm. Los huecos son las bandas eliminadas de las curvas de campo](../../images/ch03-01-chart.jpg)

**Comprobación.** En el eje X, la longitud de onda en µm; en el eje Y, la reflectancia, la fracción de la luz incidente, de 0 a 1 (0,85 significa que la superficie refleja el 85 % de la luz). Seis líneas, con los nombres en la leyenda, bajo el gráfico. La línea `oak_leaf_fresh` sube bruscamente hacia 0,7 µm. `chamise_bush`, `burned_surface` y `marsh_water` tienen los huecos más anchos hacia 1,4 y 1,9 µm; también hay huecos estrechos, por ejemplo hacia 0,76 µm en el arbusto y el agua, y un corte después de 2,4 µm. Los colores de las líneas en tu Excel pueden ser otros: los elige el programa.

### Paso 8. Guardamos

1. `File` → `Save As…`. Si Excel propone guardar en OneDrive, pulsamos `On My Mac`.
2. `Save As`: `spectra_usgs`; carpeta: `bustantigo/work/`; `File Format`: `Excel Workbook (.xlsx)`.
3. `Save`.

En LibreOffice, en el campo `File type` elegimos `Excel 2007-365 (.xlsx)`.

**Comprobación.** En la carpeta `bustantigo/work/` está `spectra_usgs.xlsx`, con dos hojas: `spectra_chart` y `Sheet1`.

### Paso 9. Leemos la curva de la hoja

**Para qué.** Aprender a leer una curva espectral por partes, con la más expresiva: la hoja fresca. Los números los sacamos de nuestra tabla.

La malla de la biblioteca avanza de 0,001 en 0,001 µm desde 0,350, y la primera fila de la tabla son los nombres. Por eso el número de fila de una longitud de onda es: fila = 1000 × (longitud de onda − 0,35) + 2. Por ejemplo, 0,665 µm está en la fila 1000 × 0,315 + 2 = 317.

En la hoja `Sheet1` escribimos la dirección en `Name Box` y `Return`, y miramos la columna `B` (`oak_leaf_fresh`):

1. `A207`: 0,555 µm; en `B207`, 0,176. **Pico verde:** la clorofila casi no absorbe el `green` y la hoja lo refleja. Por eso vemos la hoja verde.
2. `A317`: 0,665 µm; en `B317`, 0,099. **Valle en el `red`:** aquí es donde más absorbe la clorofila.
3. `A485`: 0,833 µm; en `B485`, 0,847. **Meseta en el `NIR`:** las células de la hoja reflejan el 85 % de la luz, 8,5 veces más que en el `red`, 0,665 µm. La subida brusca de la reflectancia entre 0,68 y 0,75 µm se llama **borde rojo**.
4. `A1102`: 1,45 µm; en `B1102`, 0,241. **Valle en el `SWIR`:** absorbe el agua de la hoja.
5. `A1592`: 1,94 µm; en `B1592`, 0,107. **Segundo valle en el `SWIR`:** el agua de la hoja absorbe todavía más.
6. `A1855`: 2,203 µm; en `B1855`, 0,248. En el `SWIR` la reflectancia de la hoja es baja: también aquí absorbe el agua de la hoja.

![La fila 485 de nuestra tabla: 0,833 µm (NIR). La hoja refleja 0,847; el arbusto, 0,254; la hierba seca, 0,308; el limo seco, 0,533; la zona quemada, 0,039; el agua, 0,025](../../images/ch03-01-row-485.jpg)

![Cómo leer la curva de la hoja: 1, pico verde (0,18); 2, valle en el red (0,10); 3, borde rojo; 4, meseta en el NIR (0,85); 5 y 6, valles en el SWIR, donde absorbe el agua de la hoja (0,24 y 0,11). Curvas: USGS Spectral Library v7 (Kokaly et al. 2017)](../../images/ch03-01-read-a-curve.svg)

**Comprobación.** Buscamos los mismos puntos en nuestro gráfico: la subida hacia 0,7 µm, la meseta hacia 0,85 y los valles en 1,45 y 1,94 µm.

### Paso 10. Tres puntos del espectro para las seis

**Para qué.** Reducir las curvas a los números que nos dará el satélite. Sentinel-2 mide en tramos estrechos y separados del espectro: las bandas. Tres de ellas están en torno a `red`, 0,665 µm; `NIR`, 0,833 µm, y `SWIR`, 2,203 µm [9]. Cómo funciona el sensor y qué bandas tiene lo veremos aparte; de momento tomamos el valor de la curva en el centro de la banda.

1. En `Name Box` escribimos `B317:G317`, `Return`: la reflectancia de las seis superficies en el `red`, 0,665 µm.
2. `B485:G485`: en el `NIR`, 0,833 µm.
3. `B1855:G1855`: en el `SWIR`, 2,203 µm.

Redondeamos a centésimas:

| Superficie | `red`, 0,665 µm | `NIR`, 0,833 µm | `SWIR`, 2,203 µm |
|---|---|---|---|
| hoja fresca de roble | 0,10 | 0,85 | 0,25 |
| arbusto de chamise | 0,07 | 0,25 | 0,10 |
| hierba seca | 0,23 | 0,31 | 0,25 |
| limo seco (suelo desnudo) | 0,49 | 0,53 | 0,48 |
| superficie quemada | 0,03 | 0,04 | 0,16 |
| agua de marisma | 0,03 | 0,02 | 0,01 |

![La fila 1855 de nuestra tabla: 2,203 µm (SWIR). La zona quemada refleja 0,156, más que en el NIR, 0,833 µm (0,039)](../../images/ch03-01-row-1855.jpg)

**Comprobación.** Cada número de la tabla está en su celda, y en el gráfico la curva pasa por ese valor en su longitud de onda.

### Paso 11. ¿Reflejado o emitido?

**Para qué.** Comprobar con nuestras propias cuentas dónde emiten el Sol, el suelo y el fuego de un incendio forestal.

**Data**

- Ley de Wien: la longitud de onda en la que un cuerpo emite con más intensidad es ≈ 2898 / T µm [5].
- Temperaturas: el Sol, 5772 K [6]; el suelo de la ladera a 15 °C, 288 K; el fuego de un incendio forestal, 600–1000 K [7].

1. Sol: 2898 / 5772 = 0,50 µm, `visible`.
2. Suelo: 2898 / 288 = 10,06 µm, `TIR`.
3. Fuego de un incendio forestal: 2898 / 1000 = 2,90 µm y 2898 / 600 = 4,83 µm.

**Comprobación.** Tus números coinciden con los picos del esquema de emisión de la sección «Investigación»: 0,5, 2,9 y 10,1 µm.

### Paso 12. Lo apuntamos

Abrimos `bustantigo/log.txt` y añadimos al final:

```
## Light, wavelength, reflectance — <today's date>
- USGS Spectral Library v7 ASCIIdata_splib07a.zip (CC0) -> data/usgs_splib07_<date>/
- work/spectra_usgs.xlsx: Sheet1 = wavelength_um + 6 curves (2151 rows, 0.350-2.500 um); spectra_chart = chart
- deleted channels -1.23E+34 cleared: 980 replacements
- red 0.665 / NIR 0.833 / SWIR 2.203: leaf 0.10/0.85/0.25; bush 0.07/0.25/0.10; dry grass 0.23/0.31/0.25;
  dry mud 0.49/0.53/0.48; burned surface 0.03/0.04/0.16; water 0.03/0.02/0.01
- only the burned surface reflects more in SWIR 2.203 than in NIR 0.833
- Wien: Sun 0.50 um, ground 10.06 um, flame 2.90-4.83 um
```

Guardamos `log.txt`.

## Qué ha salido y qué significa

Las seis superficies reflejan de forma distinta, y donde más se diferencian no es en el `visible`, sino en el `NIR` y el `SWIR`.

- **La vegetación viva** refleja poco en el `red`, 0,665 µm, y mucho en el `NIR`, 0,833 µm. En la hoja, la reflectancia en el `NIR` es 8,5 veces mayor que en el `red`; en el arbusto, 3,9 veces.
- **La hierba seca y el suelo desnudo** no tienen borde rojo: del `red` al `NIR` su reflectancia solo crece 1,3 y 1,1 veces. Las formas de sus curvas se parecen; se distinguen sobre todo por el nivel de reflectancia. Es el primer aviso para las preguntas sobre el pasto y el suelo desnudo: al satélite le cuesta distinguir la hierba seca del suelo, y para ellos el plan de investigación se apoya también en las fotografías aéreas de 25 cm.
- **La zona quemada** refleja poco en el `visible` y en el `NIR` (0,03–0,04) y algo más solo en el `SWIR` (0,16 a 2,203 µm). Es la única de las seis superficies cuya reflectancia en el `SWIR` es mayor que en el `NIR`: cuatro veces mayor. Por eso en una imagen `SWIR` la zona quemada se ve tan bien. Más adelante convertiremos esta diferencia en una fórmula.
- **El agua** es la que menos refleja, y en el `NIR` y el `SWIR`, casi nada: absorbe.
- **El arbusto refleja menos que la hoja.** En el `NIR`, el arbusto en el campo refleja 0,25, y la hoja en el laboratorio, 0,85. En el campo el espectrómetro mide también las sombras entre las ramas, los tallos y el suelo bajo el arbusto; además, son plantas distintas. Una celda del satélite en la ladera es una mezcla todavía mayor.

Y lo principal para todo el libro: todo esto es luz solar reflejada. Estas curvas no dicen nada de la temperatura de la superficie; el calor, la superficie lo emite en el `TIR`.

**Límites del resultado.** Las muestras son de Estados Unidos, no de Asturias: nuestros arbustos, hierbas y suelos darán las mismas formas de curva, pero otros números. Cada superficie es una sola curva de una sola muestra, sin variabilidad entre muestras. Entre el satélite y el suelo está además el aire, que todavía no hemos tenido en cuenta.

## Tres preguntas

1. ¿Por qué vemos la hoja verde, si donde más refleja no es en el `green`, sino en el `NIR`?

   :::{dropdown} Respuesta
   El ojo solo ve el `visible`, 0,4–0,7 µm. Dentro de él, lo que más refleja la hoja es el `green` (0,18 a 0,555 µm), porque la clorofila absorbe el `blue` y el `red`. Pero en el `NIR` las células de la hoja reflejan 0,85, más que en cualquier color del `visible`. El ojo no ve el `NIR`; el satélite lo mide.
   :::

2. ¿Por qué de noche Sentinel-2 no ve el suelo y un satélite con una banda en el `TIR` hacia 10 µm sí lo ve?

   :::{dropdown} Respuesta
   Las bandas de Sentinel-2 están en el `visible`, el `NIR` y el `SWIR`: ahí el satélite mide luz solar reflejada, y de noche no hay nada que reflejar. En el `TIR`, hacia 10 µm, emite el propio suelo (2898 / 288 ≈ 10 µm), de día y de noche.
   :::

3. ¿Por qué el arbusto en el campo refleja en el `NIR` tres veces menos que la hoja en el laboratorio?

   :::{dropdown} Respuesta
   En el laboratorio el espectrómetro mide una sola hoja. En el campo, el arbusto entero: las sombras entre las ramas, los tallos, el suelo de debajo. Todo eso refleja menos, y la curva del arbusto es una mezcla. Además, son plantas distintas.
   :::

## Por qué podemos fiarnos

- **La fuente.** Las curvas las midió y describió el laboratorio de espectroscopía del USGS, y los métodos están publicados [1]; los datos son abiertos (CC0), y cada archivo tiene su número de registro en la biblioteca.
- **La tabla se montó sin pérdidas.** `Count` con siete columnas seleccionadas: 15 064 (7 × 2152) antes de la limpieza y 14 084 después; Excel informó de exactamente 980 sustituciones.
- **Fila y longitud de onda coinciden.** Compruébalo: 1000 × (2,203 − 0,35) + 2 = 1855; en `A1855` pone 2.203.
- **La aritmética, a mano.** 0,85 / 0,10 ≈ 8,5; 0,16 / 0,04 = 4; la ley de Wien la has calculado en el paso 11.
- **Concuerda con las obras de referencia.** El pico verde, el valle en el `red` y la alta reflectancia de la hoja en el `NIR` coinciden con lo que se sabe de la hoja [CC]; la baja reflectancia de la zona quemada en el `NIR` y la alta en el `SWIR`, con la descripción del USGS [4]; los valles donde absorbe el agua de la hoja, con los experimentos con hojas [3].
- **Qué no se ha comprobado.** Las descripciones detalladas de las muestras están en un archivo comprimido de la biblioteca de 1,35 GB, y no lo hemos abierto. De la muestra de zona quemada solo sabemos su nombre: superficie superior de una zona quemada, medida en campo. No sabemos de qué incendio era ni cuánto tiempo había pasado desde él.

## Dato curioso

Los huecos más anchos de las curvas de campo, hacia 1,4 y 1,9 µm, están donde el vapor de agua del aire absorbe casi toda la luz solar [1]. Ahí el satélite no ve el suelo. Los diseñadores de Sentinel-2 lo aprovecharon: una de las bandas del satélite está justo en una de esas franjas, hacia 1,374 µm. La luz reflejada por el suelo no llega hasta allí, así que, si en esa banda algo refleja mucho, es una nube alta, por encima del vapor de agua: un cirro (cirrus) [10].

## Trucos de programador

- **Cómo es un archivo del USGS.** La primera línea es el nombre de la muestra y luego viene un número por línea. Las longitudes de onda están en un archivo aparte, uno para todas las curvas del mismo espectrómetro.
- **`Count`, abajo en la ventana, es una comprobación rápida.** Seleccionas unas columnas y Excel te dice al momento cuántas celdas llenas tienen. Sin fórmulas y sin contar a ojo.
- **`Name Box` en lugar de desplazarse.** Para seleccionar 2151 filas o saltar a la fila 1855, escribimos la dirección en `Name Box`.
- **La fila a partir de la longitud de onda.** Si la malla es regular, el número de fila se calcula con una fórmula en vez de buscarlo a ojo: fila = (longitud de onda − inicio) / paso + número de filas de encabezado + 1.
- **La marca de «no medido» se busca como celda entera.** Si no, la sustitución tocará trozos parecidos de otros números.
- **Los rótulos del gráfico se cambian desde la barra de fórmulas.** Clic en el rótulo, clic en la barra de fórmulas, escribimos y `Return`.
- **Los originales no se tocan.** Los archivos de texto de la biblioteca solo los leemos; trabajamos en nuestra propia tabla, en `work/`.

## Términos nuevos

| Término | Qué es |
|---|---|
| Longitud de onda (wavelength) | lo que distingue una luz de otra; en el libro, en µm |
| Micrómetro, µm (micrometre) | la milésima parte de un milímetro |
| Refleja, absorbe, transmite (reflects, absorbs, transmits) | los tres caminos de la luz incidente: de vuelta, hacia el interior de la superficie, a través de ella |
| Emite (emits) | el cuerpo produce luz por sí mismo; cuanto más caliente, más corta es la onda del pico |
| Reflectancia (reflectance) | fracción de la luz incidente que la superficie refleja, de 0 a 1 |
| `visible` | 0,4–0,7 µm; la luz que ve el ojo; incluye `blue`, `green` y `red` |
| `NIR` (near infrared) | 0,7–1,3 µm; solar, reflejado; la hoja lo refleja mucho |
| `SWIR` (short-wave infrared) | 1,3–3 µm; solar, reflejado; aquí absorbe el agua y destaca la zona quemada |
| `TIR` (thermal infrared) | 3–100 µm; lo emite la propia superficie |
| Curva espectral (spectral curve) | reflectancia de una superficie en todas las longitudes de onda seguidas |
| Biblioteca espectral (spectral library) | colección de curvas espectrales medidas, con la descripción de las muestras |
| Borde rojo (red edge) | subida brusca de la reflectancia de la hoja viva entre 0,68 y 0,75 µm |
| Banda eliminada (deleted channel) | valor que la biblioteca marca como no medido (−1,23·10³⁴) |
| Ley de Wien (Wien's law) | longitud de onda del pico de emisión ≈ 2898 / T µm; T, en kelvin |

## Errores posibles

**Los números están alineados a la izquierda y `Count` es menor de lo esperado.** Los números se pegaron como texto. Selecciona la columna (clic en la letra de la columna) → `Data` → `Text to Columns…` → `Finish`.

**La celda `A2` está vacía y en `A1` está el nombre.** El nombre se escribió con un salto de línea y borró el primer número. `Edit` → `Undo` y escribe el nombre de nuevo, sin un `Return` de más dentro del texto.

**Todas las líneas se amontonan abajo en el gráfico y el eje baja hasta números negativos enormes.** Las bandas eliminadas siguen en la tabla. Repite el paso 5.

**En el eje X aparecen números del 1 al 2151.** No se eligió el gráfico de dispersión. Borra el gráfico y vuelve a crearlo como `X Y (Scatter)`.

**Los huecos están unidos con rectas.** Excel une las celdas vacías. Clic derecho en el gráfico → `Select Data…` → `Hidden and Empty Cells` → `Show empty cells as`: `Gaps`.

**La fila fijada no es la 1, sino otra.** Antes de `Freeze Top Row` la tabla no estaba al principio. `Freeze Panes` → `Unfreeze Panes`, luego `A1` en `Name Box` y otra vez `Freeze Top Row`.

**El rótulo del eje ha quedado en dos líneas.** El texto se escribió dentro del rótulo antiguo. Selecciona el rótulo y sustitúyelo desde la barra de fórmulas (paso 7, punto 7).

## Pruébalo con tus datos

La biblioteca del USGS tiene cientos de curvas. Busca en la carpeta `ChapterV_Vegetation` algo más parecido a tu zona —por ejemplo, acículas de pino (`Lodgepole-Pine_LP-Needles`) o un liquen (`Lichen`)— y añádelo en la columna `H` igual que en el paso 3. ¿Tiene la curva borde rojo? ¿Dónde están los valles en los que absorbe el agua? ¿Refleja más en el `NIR` o en el `SWIR`?

## Tres ejercicios

1. Añade en la columna `H` la hoja de roble seca: `ChapterV_Vegetation/splib07a_Oak_Oak-Leaf-2_dried_ASDFRa_AREF.txt`, nombre `oak_leaf_dried`. Quita sus bandas eliminadas como en el paso 5, seleccionando `H2:H2152`. ¿Cómo ha cambiado la reflectancia en las filas 485 (`NIR`, 0,833 µm) y 1855 (`SWIR`, 2,203 µm) respecto a la hoja fresca?

   :::{dropdown} Respuesta
   En el `NIR` la reflectancia ha bajado de 0,85 a 0,68, y en el `SWIR` ha subido de 0,25 a 0,36. La hoja tiene menos agua, así que absorbe menos en el `SWIR`; las células de la hoja seca reflejan menos `NIR`. En el paso 5 habrá 64 sustituciones: las bandas eliminadas de esta hoja van de 0,941 a 1,004 µm.
   :::

2. Una celda de la imagen es un cuadrado sobre el terreno, y en él puede haber varias superficies. Supongamos que media celda es zona quemada y la otra media, hierba seca. Estima a grandes rasgos la reflectancia de la celda en el `NIR`, 0,833 µm, si la mezcla refleja en proporción a las superficies que ocupa cada parte.

   :::{dropdown} Respuesta
   La mitad de 0,04 más la mitad de 0,31: 0,02 + 0,155 ≈ 0,17. Es la mitad que la hierba sola. La mezcla proporcional es una simplificación, pero da el orden de magnitud correcto.
   :::

3. Cuando hicimos el sombreado del relieve, la ladera orientada al sol salía clara y la orientada al lado contrario, oscura. ¿Por qué importa esto para la reflectancia que mide el satélite?

   :::{dropdown} Respuesta
   La reflectancia es una fracción de la luz incidente. Sobre una ladera de espaldas al sol cae menos luz, y refleja menos hacia el satélite, aunque tenga el mismo matorral. Por eso la misma vegetación en una ladera norte y en una sur dará números distintos, y el plan de investigación tiene en cuenta la iluminación de la ladera en cada punto.
   :::

## Lo que ya sabemos hacer

- Tomar curvas de una biblioteca espectral abierta y representarlas juntas en un gráfico de la hoja de cálculo.
- Leer una curva espectral: pico verde, valle en el `red`, borde rojo, meseta en el `NIR` y valles en el `SWIR`, donde absorbe el agua.
- Distinguir la luz solar reflejada (`visible`, `NIR`, `SWIR`) de la luz que emite la propia superficie (`TIR`), y calcular el pico de emisión con la ley de Wien.
- Explicar por qué el arbusto, la hierba, el suelo desnudo, la zona quemada y el agua reflejan de forma distinta, y por qué lo más difícil es distinguir la hierba seca del suelo.

## Qué hemos guardado

| Archivo | Dónde |
|---|---|
| `ASCIIdata_splib07a.zip` y la carpeta `ASCIIdata_splib07a`: la biblioteca del USGS | `bustantigo/data/usgs_splib07_<date>/` |
| `spectra_usgs.xlsx`: la tabla de las seis curvas y el gráfico | `bustantigo/work/` |
| la anotación de hoy | `bustantigo/log.txt` |

## Fuentes

Lectura de apoyo [CC]: Natural Resources Canada, Canada Centre for Mapping and Earth Observation. Tutorial: Fundamentals of Remote Sensing, 1.3 The Electromagnetic Spectrum y 1.5 Radiation – Target Interactions. <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/electromagnetic-spectrum> y <https://natural-resources.canada.ca/maps-tools-publications/satellite-elevation-air-photos/radiation-target-interactions> — consultado el 10 de diciembre de 2026.

1. Kokaly, R. F., Clark, R. N., Swayze, G. A., Livo, K. E., Hoefen, T. M., Pearson, N. C., Wise, R. A., Benzel, W. M., Lowers, H. A., Driscoll, R. L., Klein, A. J. (2017). USGS Spectral Library Version 7. U.S. Geological Survey Data Series 1035. https://doi.org/10.3133/ds1035
2. Kokaly, R. F. et al. (2017). USGS Spectral Library Version 7 Data. U.S. Geological Survey data release, CC0 1.0. https://doi.org/10.5066/F7RR1WDJ — archivo `ASCIIdata_splib07a.zip`: <https://www.sciencebase.gov/catalog/item/586e8c88e4b0f5ce109fccae> — consultado el 10 de diciembre de 2026.
3. Carter, G. A. (1991). Primary and secondary effects of water content on the spectral reflectance of leaves. *American Journal of Botany* 78(7): 916–924. https://doi.org/10.1002/j.1537-2197.1991.tb14495.x
4. USGS, Burned Area Emergency Response imagery support. FAQs. <https://burnseverity.cr.usgs.gov/baer/faqs> — consultado el 10 de diciembre de 2026.
5. NIST. CODATA Value: Wien wavelength displacement law constant, b = 2.897 771 955… × 10⁻³ m K. <https://physics.nist.gov/cgi-bin/cuu/Value?bwien> — consultado el 10 de diciembre de 2026.
6. Prša, A. et al. (2016). Nominal values for selected solar and planetary quantities: IAU 2015 Resolution B3. *The Astronomical Journal* 152(2): 41. https://doi.org/10.3847/0004-6256/152/2/41
7. EUMeTrain. Forest Fires, print version, sección 5 (fig. 5.5: el Sol, la superficie terrestre y los incendios forestales, 600–1000 K). <https://resources.eumetrain.org/data/3/30/print_5.htm> — consultado el 10 de diciembre de 2026.
8. Meerdink, S. K., Hook, S. J., Roberts, D. A., Abbott, E. A. (2019). The ECOSTRESS spectral library version 1.0. *Remote Sensing of Environment* 230: 111196. https://doi.org/10.1016/j.rse.2019.05.015 — biblioteca: <https://speclib.jpl.nasa.gov> — consultado el 10 de diciembre de 2026.
9. ESA, Copernicus SentiWiki. Sentinel-2 Mission: MSI band specifications (longitudes de onda centrales de las bandas). <https://sentiwiki.copernicus.eu/web/s2-mission> — consultado el 10 de diciembre de 2026. Los valores 0,665, 0,833 y 2,203 µm son los centros de las bandas B4, B8 y B12 según el archivo de longitudes de onda de Sentinel-2 de la biblioteca del USGS [2].
10. ESA, Copernicus SentiWiki. Sentinel-2 Mission (las bandas de 60 m sirven para nubes y atmósfera; B10, hacia 1374 nm, para los cirros). <https://sentiwiki.copernicus.eu/web/s2-mission> — consultado el 10 de diciembre de 2026.
