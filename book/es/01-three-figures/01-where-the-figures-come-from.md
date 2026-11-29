---
title: "1.1. De dónde salen las cifras"
---

## Dónde lo dejamos

El incendio de Bustantigo tiene dos superficies publicadas: 700 ha según EFFIS y 681 ha en el catálogo edu.forestry.es. Ninguna de las dos lleva incertidumbre.

## Qué queremos saber

**La idea principal de esta lección: la superficie quemada medida por satélite es una medida hecha con un instrumento que tiene un paso. Dos cifras que se diferencian en un solo paso no se pueden distinguir.** Es como medir dos veces la misma línea con una cinta graduada en centímetros: si las dos medidas se diferencian en un centímetro, no sabemos cuál es más precisa.

**La pregunta:** la diferencia entre 700 y 681 ha, ¿es mucha o poca para un instrumento así?

**Nuestra hipótesis antes del cálculo:** 19 ha es más o menos lo que cambia la superficie si desplazamos el perímetro de la zona quemada un paso del instrumento.

**Cómo sabremos que nos hemos equivocado:** si desplazar el perímetro un paso cambia la superficie menos de la mitad de esa diferencia, es decir, menos de 9,5 ha. Entonces, las 19 ha serían una discrepancia real, y habría que explicarla.

**El plan, en tres pasos:**

1. Vemos qué mide exactamente el satélite y cuál es su paso.
2. Abrimos las propias fuentes de las dos cifras.
3. Calculamos cuánto cambia la superficie al desplazar el perímetro un paso.

## Datos de partida

| Magnitud | Símbolo | Valor | De dónde sale |
|---|---|---|---|
| Superficie según EFFIS | A | 700 ha | registro de EFFIS 294223, campo `area_ha`[^1] |
| Superficie según el catálogo | — | 681 ha | edu.forestry.es, ficha del incendio de Allande[^2] |
| Paso del instrumento en las bandas con las que se busca la zona quemada | d | 20 m | Copernicus SentiWiki[^3] |
| Metros cuadrados que tiene una hectárea | — | 10 000 | 100 m × 100 m |

## Paso 1. Qué mide el satélite

**La teledetección es medir sin tocar.** No recorremos la ladera con una cinta métrica, sino que la medimos desde lejos: desde un avión, un dron o un satélite.

Lo más parecido que ya conocemos es la fotografía aérea. Pero el satélite Sentinel-2 tiene tres diferencias:

1. **Mide, no fotografía.** En cada punto de la imagen hay guardado un número: qué fracción de la luz del sol ha reflejado la superficie.
2. **Ve más que el ojo.** El ojo distingue tres colores. Sentinel-2 mide la luz en 13 franjas estrechas del espectro, que se llaman bandas. Algunas bandas el ojo no las ve: son luz infrarroja[^3].
3. **No emite nada por sí mismo.** El instrumento solo recibe la luz del sol que refleja la tierra. Un instrumento así se llama pasivo[^3]. Por tanto, depende del sol: donde hay poca luz, la medida es peor.

La imagen está dividida en celdas, los píxeles. En cada píxel hay un número. Sentinel-2 tiene cuatro bandas con píxel de 10 m, seis con píxel de 20 m y tres con píxel de 60 m[^3]. Las bandas infrarrojas con las que se busca la zona quemada tienen píxel de 20 m.

**Ese es el paso de nuestro instrumento: d = 20 m. El perímetro de la zona quemada no se puede trazar con más precisión que un píxel.**

## Paso 2. Abrimos las fuentes

**La cifra de 700.** EFFIS guarda cada zona quemada como un registro con su número. Abrimos en el navegador el registro de nuestro incendio:

`https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294223/`

La página es un texto formado por parejas de «nombre: valor». Casi toda la página la ocupa una larga lista de coordenadas del perímetro. Los campos que necesitamos están al final del todo, después de esa lista. Bajamos por la página o pulsamos `Ctrl+F` (en Mac, `Cmd+F`) y buscamos uno a uno:

- `commune`: el municipio, Allande;
- `firedate`: el inicio del incendio, 2026-04-06T01:30;
- `area_ha`: la superficie en hectáreas, 700;
- `broadlea`: la proporción de bosque de frondosas, 1,13 %;
- `othernatlc`: la proporción de otra vegetación natural, 98,87 %;
- `lastupdate`: cuándo se actualizó el registro, 2026-04-09.

```{figure} ../../images/ch01-effis-record-294223.jpg
:label: es-fig-ch01-effis-record
:alt: Registro 294223 de EFFIS: los campos del final de la página. Fuente: EFFIS.
:width: 70%

Registro 294223 de EFFIS: los campos del final de la página. Fuente: EFFIS.
```

Cómo obtiene EFFIS el perímetro: un programa marca por sí mismo en las imágenes las zonas que han cambiado, y después una persona revisa y corrige el resultado. Para ello se usan imágenes de Sentinel-2 con píxel de 20 m[^4].

**La cifra de 681.** Abrimos `https://edu.forestry.es/p/gif2026.html` y buscamos en la página `Allande`. En la ficha del incendio pone:

- lugar: Allande–Tineo, Asturias;
- inicio: 06/04/2026;
- superficie: 681 ha;
- fuente: perímetro dibujado sobre una imagen de Sentinel-2 del 08/04/2026.

Debajo de la ficha hay tres mapas con el perímetro. En ellos se ve que el autor ha recortado las islas sin quemar del interior de la zona quemada: están rodeadas por separado y no entran en la superficie. Arriba en la página hay un aviso general: los perímetros pueden desviarse cientos de metros[^2].

**La tercera cifra: 786.** En las primeras notas del proyecto aparecía otra cifra: «786 ha según EFFIS». En el registro 294223 no está. Hemos comprobado de dónde podía salir.

EFFIS tiene en Allande una segunda zona quemada con el mismo inicio, el 6 de abril a la 01:30. Abrimos su registro:

`https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294226/`

En él, `area_ha` vale 86. Sumamos: 700 + 86 = 786.

Pero es otro lugar. Al principio de cada registro está el campo `centroid`: el centro de la zona quemada, primero la longitud y después la latitud. En la segunda zona quemada, la latitud del centro es 43,2112°. En la nuestra, 43,3468°. La diferencia: 43,3468 − 43,2112 = 0,1356°. Un grado de latitud son unos 111 km, así que 0,1356 × 111 ≈ 15 km.

**Lo más probable es que la cifra de 786 sea la suma de dos zonas quemadas distintas de un mismo municipio, a 15 km la una de la otra. La superficie quemada de nuestro incendio según EFFIS es de 700 ha.**

## Paso 3. Qué supone desplazar el perímetro un píxel

Todavía no tenemos la longitud del perímetro real. Pero podemos calcular el perímetro más corto posible para una superficie así. De todas las figuras con la misma superficie, la que tiene el perímetro más corto es el círculo. El perímetro de una zona quemada real es sinuoso y más largo.

**Fórmula 1. Radio de un círculo de superficie A:**

r = √(A / π)

- r: radio del círculo, en m;
- A: superficie, en m²;
- π ≈ 3,1416.

Pasamos la superficie a metros cuadrados: 700 ha × 10 000 = 7 000 000 m².

r = √(7 000 000 / 3,1416) = √2 228 164 ≈ 1493 m

**Fórmula 2. Longitud de la circunferencia:**

L = 2 × π × r

- L: longitud del perímetro, en m.

L = 2 × 3,1416 × 1493 ≈ 9381 m

**Fórmula 3. Superficie de una franja de un píxel de ancho a lo largo del perímetro:**

ΔA = L × d

- ΔA: cuánto cambia la superficie, en m²;
- d: ancho de la franja, un píxel: 20 m.

ΔA = 9381 × 20 = 187 620 m² = 18,8 ha

**Comprobación de una segunda manera.** Calculamos la superficie de un círculo con un radio 20 m mayor y le restamos la inicial:

π × 1513² − π × 1493² = 3,1416 × (2 289 169 − 2 229 049) = 3,1416 × 60 120 ≈ 188 873 m² = 18,9 ha

Las dos maneras dan 18,8 y 18,9 ha. Coinciden.

## Qué ha salido

**La hipótesis se ha cumplido.** Desplazar el perímetro un píxel cambia la superficie al menos 18,8 ha. La diferencia entre las dos fuentes es de 19 ha. Es la misma magnitud.

Y las 18,8 ha son una estimación por lo bajo: están calculadas para un círculo. El perímetro real es más largo, y desplazarlo un píxel dará más.

**Así que con estas dos cifras no se puede decir cuál es más precisa. Coinciden dentro de un paso del instrumento.**

Además del paso, hay otras causas de la discrepancia:

- imágenes y fechas distintas;
- una forma de trabajar distinta: perímetro a mano o programa revisado por una persona;
- una idea distinta de qué es «quemado»: el catálogo recorta las islas sin quemar del interior del perímetro, y qué hace EFFIS con ellas no se ve en el registro.

**Por eso nuestra tarea no es elegir una de las dos cifras, sino obtener la nuestra: con su incertidumbre y con una explicación de cómo la hemos conseguido.**

## Si algo falla

1. **La página del registro de EFFIS es un texto seguido, sin saltos de línea.** Algunos navegadores muestran así los datos. La búsqueda con `Ctrl+F` funciona también en ese formato.
2. **No se ven los campos que necesitamos en la página del registro.** Están al final del todo: casi toda la página la ocupa el campo `shape`, con las coordenadas del perímetro.

:::{tip} Dato curioso
De todas las figuras con la misma superficie, la que tiene el perímetro más corto es el círculo. Por eso el cálculo con un círculo siempre da una estimación por lo bajo: el perímetro real de una zona quemada no puede ser más corto.
:::

:::{admonition} Tus datos
- Nuestra zona quemada la buscamos en EFFIS por el número de registro; en la dirección solo cambiamos el número del final.
- En la fórmula 1 ponemos la superficie de nuestra zona quemada en metros cuadrados.
- Si en un mismo municipio hay varias zonas quemadas con la misma fecha, comparamos el campo `centroid`: puede ser otro lugar.
:::

## Resumen

**Conceptos nuevos**

- **Teledetección**: medir la superficie terrestre sin tocarla, desde un avión, un dron o un satélite. Ejemplo: la superficie quemada medida en una imagen de Sentinel-2.
- **Banda**: una franja estrecha de luz en la que el instrumento mide por separado. Ejemplo: Sentinel-2 tiene 13.
- **Píxel**: una celda de la imagen con un único número medido. Ejemplo: 20 × 20 m en las bandas con las que se busca la zona quemada.
- **Instrumento pasivo**: un instrumento que recibe la luz del sol reflejada y no emite nada por sí mismo.

**Lo esencial**

- El satélite es un instrumento de medida, y tiene un paso: 20 m.
- Desplazar el perímetro de la zona quemada un píxel cambia la superficie al menos 18,8 ha.
- Las 700 y las 681 ha se diferencian en 19 ha, es decir, en un paso del instrumento. Con ellas no se puede decir qué cifra es más precisa.
- Las cifras se comprueban en el propio registro de la fuente: las 786 ha resultaron ser la suma de dos zonas quemadas distintas.

## Preguntas para un ingeniero

1. **¿Por qué el cálculo con un círculo da precisamente una estimación por lo bajo?**

:::{dropdown} Respuesta
Porque, para una superficie dada, el círculo es la figura con el perímetro más corto. El perímetro real es más largo, así que una franja de un píxel de ancho a lo largo de él ocupa más de 18,8 ha.
:::

2. **Dos fuentes dan 700 y 681 ha. ¿Se puede decir cuál se ha equivocado?**

:::{dropdown} Respuesta
No. La diferencia de 19 ha es igual a lo que supone desplazar el perímetro un píxel. Sin la incertidumbre de las dos estimaciones no se puede saber.
:::

3. **¿Cómo hemos sabido que las 786 ha no son la superficie quemada de nuestro incendio?**

:::{dropdown} Respuesta
Abrimos los registros de EFFIS. En el registro de nuestra zona quemada pone 700 ha. La segunda zona quemada, de 86 ha, está 15 km al sur: su centro está en la latitud 43,2112°, no en la 43,3468°.
:::

## Ejercicios

1. **Entender:** ¿qué supone para nuestro trabajo que Sentinel-2 sea un instrumento pasivo?

2. **Corregir:** «Hemos desplazado el perímetro de la zona quemada un píxel, así que la superficie ha cambiado 20 m²». ¿Qué falla?

3. **Recordar:** ¿qué proporción de las zonas quemadas de Asturias entre enero y octubre de 2026 correspondió a febrero, marzo y abril, y cómo la calculamos?

Las respuestas están en la página [Soluciones](../solutions.md).

## La pregunta que queda abierta

Ya hemos aclarado las cifras, pero todavía no hemos visto ni una vez el propio incendio. ¿Cómo se ve una zona quemada en una imagen? ¿Se ve igual de bien en color natural que en las bandas infrarrojas?

## Notas y fuentes

[^1]: EFFIS, servicio de datos de zonas quemadas (burnt areas API), registros 294223 y 294226. <https://api.effis.emergency.copernicus.eu/rest/2/burntareas/current/294223/> (consultado el 29/11/2026)
[^2]: edu.forestry.es, «Grandes Incendios Forestales 2026 en España». <https://edu.forestry.es/p/gif2026.html> (consultado el 29/11/2026)
[^3]: Copernicus SentiWiki, «Sentinel-2 Mission». <https://sentiwiki.copernicus.eu/web/s2-mission> (consultado el 29/11/2026)
[^4]: EFFIS, «Rapid Damage Assessment». <https://forest-fire.emergency.copernicus.eu/about-effis/technical-background/rapid-damage-assessment> (consultado el 29/11/2026)
