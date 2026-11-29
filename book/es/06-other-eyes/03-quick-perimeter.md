---
title: "6.3. Un contorno rápido de lo quemado"
---

## Dónde lo dejamos

Sabemos que lo quemado es lo que ha cambiado entre el 3 y el 10 de abril, y además con la banda del infrarrojo cercano bajando. La mancha del este resultó ser otro incendio, casi 3 km fuera de nuestro marco. Así que todo lo que sale azul dentro del marco en la imagen del 10 de abril, y que no estaba el 3 de abril, es nuestro incendio.

## Qué queremos saber

**La idea principal de esta lección: un contorno rápido es un borrador de trabajo, no una respuesta.** Es como el croquis (un plano esquemático a mano alzada) que se hace antes de un levantamiento: con él se planifica el trabajo de campo, pero su superficie no se pone en el informe. Lo necesitamos para repartir sobre él los puntos de la salida al campo.

**La pregunta:** ¿qué superficie da un contorno dibujado a mano sobre la imagen del 10 de abril, y cuánto se acerca a las cifras oficiales de 681 y 700 ha?

**Nuestra hipótesis antes de empezar:** la superficie saldrá un poco mayor que las cifras oficiales. Solo dibujamos el límite exterior y no recortamos las islas sin quemar del interior. Esperamos entre 681 y 770 ha.

**Cómo sabremos que nos hemos equivocado:** si la superficie sale menor de 613 ha o mayor de 770 ha.

De dónde salen estos límites. Tomamos un ±10 % de las cifras oficiales:

- el inferior: la cifra menor, 681, menos un 10 % = 681 × 0,9 ≈ **613 ha**;
- el superior: la cifra mayor, 700, más un 10 % = 700 × 1,1 = **770 ha**.

A mano, sobre una imagen con píxeles de 20 m, no se puede dibujar con más precisión, así que un 10 % es un margen honesto para un borrador.

**El plan, en tres pasos:**

1. Dibujamos el contorno en SNAP sobre la imagen del 10 de abril.
2. Lo guardamos en un archivo.
3. Abrimos el archivo en QGIS y calculamos la superficie de dos maneras.

## Datos de partida

| Magnitud | Valor | De dónde sale |
|---|---|---|
| Superficie según EFFIS | 700 ha | registro de EFFIS 294223, campo `AREA_HA` |
| Superficie según el servicio forestal | 681 ha | edu.forestry.es, ficha del incendio |
| Tamaño del píxel de B8A, B11, B12 | 20 m | nombres de los archivos de la carpeta `R20m` |
| Superficie de un píxel de 20 m | 20 × 20 = 400 m² = 0,04 ha | 1 ha = 10 000 m² |
| Sistema de coordenadas de la imagen | UTM, huso 29N (EPSG:32629) | ficha de la tesela `MTD_TL.xml` |

Para hacernos una idea de la escala: 700 ha / 0,04 ha = **17 500 píxeles**. Eso es nuestra zona quemada en la imagen.

## Paso 1. Dibujamos el contorno en SNAP

1. Abrimos la imagen del 10 de abril con la composición B8A–B11–B12 y el estiramiento común (el min y el max que ya escribimos para las dos imágenes).
2. Alejamos la imagen hasta que **toda la zona quemada, incluido su extremo sur, quepa en la ventana** con un poco de margen. Si el borde de lo quemado se sale de la ventana, el contorno no llegará hasta ahí.
3. En la barra de herramientas elegimos **Polygon drawing tool**. Al lado hay un icono parecido, **Polyline drawing tool**, que dibuja una línea, y una línea no tiene superficie. Si ponemos el ratón sobre el icono, SNAP muestra una ayuda con el nombre.
4. Hacemos clic en el borde de la mancha azul, punto a punto, rodeando lo quemado. Ponemos un punto más o menos cada 5–10 píxeles, es decir, cada 100–200 m. No hace falta bordear píxel a píxel.
5. **El último punto lo ponemos con doble clic.** El polígono se cierra y se rellena de color. Sin el doble clic, la figura no se guarda.

```{figure} ../../images/ch06-snap-quick-perimeter-2026-04-10.jpg
:label: es-fig-ch06-snap-quick-perimeter-2026-04-10
:alt: Contorno rápido dibujado en SNAP sobre la imagen del 10 de abril: el polígono cerrado se rellena de color.
:width: 100%

Contorno rápido dibujado en SNAP sobre la imagen del 10 de abril: el polígono cerrado se rellena de color. Contiene datos modificados de Copernicus Sentinel (2026).
```

**Qué rodeamos:** solo el límite exterior del azul. No recortamos las islas sin quemar del interior. La mancha del este no la tocamos.

**Comprobamos que nos ha salido un polígono.** SNAP guarda por sí mismo la figura en la capa vectorial `geometry`:

1. En **Product Explorer**, desplegamos el producto del 10 de abril → carpeta **Vector Data**.
2. Hacemos doble clic en `geometry`. Se abre una tabla.
3. En la columna `geometry`, la fila tiene que empezar por `POLYGON`. Si pone `LINESTRING`, hemos dibujado una línea.

Otra comprobación: clic derecho sobre la figura en la imagen → **WKT from Geometry**. SNAP muestra la figura como texto: el tipo y las coordenadas de todos los vértices. A nosotros nos sale:

`POLYGON ((-6.678362572607401 43.36268254719551, ...`

```{figure} ../../images/ch06-snap-wkt-from-geometry.jpg
:label: es-fig-ch06-snap-wkt-from-geometry
:alt: Ventana WKT from Geometry: el tipo POLYGON, las coordenadas de los vértices y, abajo, Geometry CRS: WGS84(DD).
:width: 100%

Ventana **WKT from Geometry**: el tipo `POLYGON`, las coordenadas de los vértices y, abajo, **Geometry CRS: WGS84(DD)**. Contiene datos modificados de Copernicus Sentinel (2026).
```

Abajo, en la ventana, pone **Geometry CRS: WGS84(DD)**. Eso significa que los vértices están en grados: longitud y latitud. El primer vértice está en la longitud −6,6784 y la latitud 43,3627; es el extremo noroeste de lo quemado.

## Paso 2. Guardamos el contorno en un archivo

1. En **Product Explorer**, seleccionamos `geometry` en la carpeta **Vector Data**. Justo ahí, y no en la carpeta Masks: desde Masks, la opción de exportar no está disponible.
2. **Vector → Export → Geometry as Shapefile**.
3. Abrimos la carpeta de trabajo del proyecto → `data`, y con el botón **New Folder** creamos la subcarpeta `vector`.
4. En el campo **Save As** escribimos `quick_perimeter.shp` y pulsamos **Save**.

```{figure} ../../images/ch06-snap-geometry-polygon-export.jpg
:label: es-fig-ch06-snap-geometry-polygon-export
:alt: Arriba, la tabla de la capa geometry con POLYGON; en el centro, la ventana de exportación Export Geometry as ESRI Shapefile.
:width: 100%

Arriba, la tabla de la capa `geometry` con `POLYGON`; en el centro, la ventana de exportación **Export Geometry as ESRI Shapefile**. Contiene datos modificados de Copernicus Sentinel (2026).
```

SNAP añade por sí mismo el tipo de figura al nombre. En la carpeta aparece `quick_perimeter_Polygon.shp`. Un shapefile no es un solo archivo, sino varios con el mismo nombre y distinta extensión (`.shp`, `.shx`, `.dbf`, `.prj`). Tienen que estar todos juntos.

## Paso 3. La superficie en QGIS, de dos maneras

1. Abrimos QGIS y arrastramos `quick_perimeter_Polygon.shp` desde la carpeta `data/vector` a la ventana del mapa.
2. Abrimos la tabla de atributos (clic derecho sobre la capa → **Open Attribute Table**) y activamos la edición (el icono del lápiz).
3. Abrimos **Field Calculator** (el icono del ábaco).

**Manera 1: sobre el elipsoide.** Creamos un campo nuevo:

- **Output field name:** `area_ell_h`
- **Output field type:** Decimal number (real), **Precision** 3
- **Expression:** `$area / 10000`

`$area` calcula la superficie sobre el elipsoide, la figura con la que se describe la Tierra. El resultado sale en metros cuadrados. Lo dividimos entre 10 000 porque 1 ha tiene 10 000 m².

**Manera 2: sobre el plano UTM.** Otro campo:

- **Output field name:** `area_utm_h`
- **Output field type:** Decimal number (real), **Precision** 3
- **Expression:** `area(transform($geometry, layer_property(@layer, 'crs'), 'EPSG:32629')) / 10000`

```{figure} ../../images/ch06-qgis-field-calculator-utm.jpg
:label: es-fig-ch06-qgis-field-calculator-utm
:alt: Field Calculator de QGIS con la expresión de la manera 2 (superficie en el plano UTM 29N); vista previa: 713,675 ha.
:width: 100%

**Field Calculator** de QGIS con la expresión de la manera 2 (superficie en el plano UTM 29N); vista previa: 713,675 ha.
```

Esta expresión primero pasa el contorno de grados WGS84 al sistema de coordenadas de la imagen, UTM 29N, y después calcula la superficie sobre el plano, en metros.

4. Pulsamos OK, guardamos los cambios (el icono del disquete) y desactivamos la edición.

**Qué esperamos de la comprobación.** Las dos maneras tienen que coincidir con una diferencia de fracciones de un tanto por ciento. Nuestra zona está cerca del meridiano central del huso UTM, y ahí la proyección plana casi no deforma las superficies. Si la diferencia pasa del 1 %, es que algo falla en el sistema de coordenadas del archivo.

## Qué ha salido

**La hipótesis se ha cumplido.** La superficie del contorno rápido es de **713,6 ha**. Está dentro del margen de 613 a 770 ha y, como esperábamos, es algo mayor que las dos cifras oficiales.

| Manera | Superficie |
|---|---|
| Sobre el elipsoide (`area_ell_h`) | 713,622 ha |
| Sobre el plano UTM (`area_utm_h`) | 713,675 ha |

```{figure} ../../images/ch06-qgis-area-table.jpg
:label: es-fig-ch06-qgis-area-table
:alt: Tabla de atributos del contorno con las dos superficies: 713,622 ha (elipsoide) y 713,675 ha (UTM).
:width: 100%

Tabla de atributos del contorno con las dos superficies: 713,622 ha (elipsoide) y 713,675 ha (UTM).
```

**Comprobación de las dos maneras.** La diferencia: 713,675 − 713,622 = 0,053 ha, es decir, 530 m². En porcentaje: 0,053 / 713,622 × 100 ≈ **0,007 %**. Es menos de dos píxeles de 400 m² en toda la zona quemada. **Las dos maneras dan la misma superficie, y nos podemos fiar del sistema de coordenadas del archivo.**

**Comparación con las cifras oficiales:**

- con EFFIS: 713,6 − 700 = 13,6 ha; 13,6 / 700 × 100 ≈ **+1,9 %**;
- con el servicio forestal: 713,6 − 681 = 32,6 ha; 32,6 / 681 × 100 ≈ **+4,8 %**.

En píxeles: 713,6 / 0,04 ≈ **17 840 píxeles**, frente a los 17 500 de EFFIS. Una diferencia de unos 340 píxeles.

**Por qué nuestro contorno es mayor.** Solo hemos rodeado el límite exterior. Dentro de lo quemado, en la imagen se ven islas claras: zonas sin quemar, caminos, rocas. No las hemos recortado, así que han entrado en la superficie. Además, una línea a mano alzada recorta las esquinas hacia fuera. Las dos causas dan «más», no «menos». Coincide con nuestra hipótesis.

**Qué significa esto para el proyecto.** El contorno rápido sirve para planificar la salida al campo: casi coincide con el tamaño oficial de lo quemado. Pero las 713,6 ha no son la respuesta a nuestra primera pregunta. Esta cifra no tiene estimación del error, y no tiene en cuenta las islas del interior. La respuesta la darán el mapa de lo quemado hecho con las bandas y una muestra de puntos de control.

## Si algo falla

1. **Lo dibujado ha desaparecido.** El polígono no se ha cerrado: el último punto hay que ponerlo con doble clic. No hace falta guardar la figura aparte: SNAP la guarda por sí mismo en la capa `geometry` de Vector Data.
2. **En la tabla `geometry` pone `LINESTRING`.** Hemos dibujado con la herramienta Polyline, no con Polygon. Seleccionamos la línea con **Select tool** (la flecha), la borramos con la tecla Delete y volvemos a dibujar con la herramienta Polygon.
3. **El contorno se corta en el borde de la ventana.** Lo quemado no cabía en la pantalla. Borramos la figura, alejamos la imagen y volvemos a dibujar.
4. **No ha aparecido la ventana New Vector Data Container.** Es normal: SNAP solo la muestra cuando el producto ya tiene varias capas vectoriales. La primera figura va directamente a `geometry`.
5. **En el menú Vector → Export, la opción está desactivada.** La capa `geometry` no está seleccionada en la carpeta Vector Data, sino en Masks, o no está seleccionada en absoluto.

:::{tip} Dato curioso
Las dos maneras de calcular la superficie se han diferenciado en un 0,007 %, y no es un error, sino una propiedad de la proyección. El mapa plano UTM estira un poquito el terreno, y más cuanto más lejos del meridiano central del huso. Nuestra zona quemada está a unos 2,3° al este del meridiano central del huso 29 (9° de longitud oeste), y ahí el estiramiento de las superficies ronda justo una centésima de tanto por ciento. En una zona quemada de 700 ha, eso son unas 0,05 ha, unos 500 m²: justo la diferencia que nos ha salido.
:::

:::{admonition} Tus datos
- Dibujamos el contorno en la imagen de «después» con el mismo estiramiento que la de «antes», para que el límite del azul se vea con honestidad.
- En la segunda manera de calcular la superficie, cambiamos `EPSG:32629` por el huso UTM de nuestra imagen. Aparece en la ficha de la tesela `MTD_TL.xml` y se ve en el nombre de la tesela: las dos primeras cifras, por ejemplo 29 o 30.
- El margen de la hipótesis lo sacamos de las cifras oficiales de nuestro propio incendio (EFFIS y el servicio regional).
:::

## Resumen

**Conceptos nuevos**

- **Contorno rápido**: el límite de lo quemado dibujado a mano sobre una imagen; un borrador para planificar el trabajo, no una respuesta. Ejemplo: 713,6 ha sobre la imagen del 10 de abril.
- **Shapefile**: un formato de capa vectorial formado por varios archivos con el mismo nombre (`.shp`, `.shx`, `.dbf`, `.prj`). Ejemplo: `quick_perimeter_Polygon.shp`.
- **WKT** (*Well-Known Text*): una forma de escribir una figura como texto normal: el tipo y las coordenadas de los vértices. Ejemplo: `POLYGON ((-6.6784 43.3627, ...`.
- **Superficie sobre el elipsoide y sobre el plano**: dos maneras de calcular la superficie, con la forma de la Tierra y con el mapa plano UTM. Ejemplo: 713,622 y 713,675 ha.

**Lo esencial**

- El contorno se cierra con doble clic; comprobamos que en la tabla `geometry` pone `POLYGON`.
- La superficie la calculamos de dos maneras: si coinciden con una diferencia de fracciones de un tanto por ciento, el sistema de coordenadas es correcto.
- El contorno rápido es un 2–5 % mayor que las cifras oficiales, porque incluye las islas sin quemar.
- El borrador sirve para planificar la salida al campo, pero no como respuesta a «cuánto ha ardido».

## Preguntas para un ingeniero

1. ¿Por qué no hemos recortado las islas sin quemar, si se ven?

:::{dropdown} Respuesta
El contorno rápido sirve para planificar la salida al campo, y para eso basta con el límite exterior. Las islas las tendrá en cuenta con honestidad el mapa hecho con las bandas, en el que cada píxel decide por sí mismo si ha ardido o no.
:::

2. SNAP ha guardado el contorno en grados (WGS84), y la superficie la queremos en metros. ¿Por qué QGIS nos ha dado igualmente la respuesta correcta?

:::{dropdown} Respuesta
`$area` calcula la superficie sobre el elipsoide y pasa por sí mismo los grados a metros. En la segunda manera pasamos expresamente el contorno a UTM, donde las coordenadas ya están en metros. Las dos maneras han coincidido.
:::

3. ¿Podemos elegir con el contorno rápido los puntos para comprobar el mapa?

:::{dropdown} Respuesta
Sí, usándolo como límite de trabajo: dentro, en el borde y fuera. Pero la comprobación del mapa se hará después con esos puntos, no con el contorno.
:::

## Ejercicios

1. **Entender:** ¿por qué la superficie del contorno rápido no se puede poner en el informe como respuesta a «cuánto ha ardido»?
2. **Corregir:** «La superficie en metros cuadrados es de 7 136 220, así que son 713 622 hectáreas». ¿Qué falla?
3. **Recordar:** la imagen del 10 de abril aparecía en el catálogo con una nubosidad del 43 %. ¿Por qué la cogimos igualmente?

Las respuestas están en la página [Soluciones](../solutions.md).

## La pregunta que queda abierta

Tenemos un borrador de lo quemado y su superficie. Pero en la imagen, las laderas están iluminadas de forma distinta: las norte, más oscuras; las sur, más claras, y lo quemado puede verse distinto en cada una. ¿Cuánto cambia la propia luz lo que ve el satélite en nuestras laderas?

---

## Notas y fuentes

- Imagen Sentinel-2 L2A del 10 de abril de 2026, tesela T29TPJ, órbita R037 (Copernicus Data Space Ecosystem), abierta en SNAP 14.
- Superficie de EFFIS: registro 294223, 700 ha. https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294223/ (consultado el 21/11/2026)
- Superficie del servicio forestal: edu.forestry.es, 681 ha (consultado el 9/11/2026).
- Ayuda de SNAP, página «Vector Data Management» (páginas de la versión 13; en SNAP 14 funciona igual): dibujo de un polígono (el doble clic cierra la figura), capa `geometry` por defecto. https://step.esa.int/main/wp-content/help/versions/13.0.0/snap/org.esa.snap.snap.help/desktop/VectorDataManagement.html
- QGIS 4.2, Field Calculator: funciones `$area`, `area`, `transform`.
