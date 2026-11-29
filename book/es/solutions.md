---
title: "Soluciones"
---

Respuestas a los ejercicios de cada lección.

## Lección 5.1

1. El nombre de la carpeta termina en `.SAFE`.
2. La banda B12 se toma con píxel de 20 m, así que el nombre debe terminar en `20m`, no en `10m`: `T29TPJ_20260403T112109_B12_20m.jp2`. En el producto no hay copias de B12 con píxel de 10 m.
3. La capa Scene classification asignó la mayor parte de lo quemado a la clase de sombras, porque lo quemado es oscuro. Una máscara hecha con esta capa recortaría lo quemado junto con las «sombras», y la superficie saldría mucho menor que la real.

## Lección 5.2

1. La ficha del producto, `MTD_MSIL2A.xml`, en la carpeta `.SAFE`.
2. Son 12 bandas, no 13. El satélite mide 13 bandas, pero B10 no entra en el producto L2A. En SNAP: B1–B9, B8A, B11 y B12.
3. Para comprobar las nubes solo donde importan: sobre lo quemado y en una franja de alrededor de 1 km a su alrededor, y no en toda la escena de 110 × 110 km. Si no, descartaríamos imágenes despejadas sobre lo quemado por culpa de nubes que están a decenas de kilómetros.

## Lección 5.3

1. TOA es *top of atmosphere*, la reflectancia en la cima de la atmósfera, nivel L1C. BOA es *bottom of atmosphere*, la reflectancia en la superficie, nivel L2A.
2. Es al revés. La que más se dispersa es la luz de onda corta, la azul, es decir, la banda B2. Las ondas largas, como las de B12, son las que menos se dispersan.
3. En color natural, tanto lo quemado como la sombra se ven como una mancha oscura sobre fondo verde, porque en la luz visible los dos reflejan poco. Las bandas infrarrojas ayudan a distinguirlos. En SWIR, lo quemado sale marrón rojizo y la sombra, casi negra.

## Lección 6.1

1. Porque una misma reflectancia, con distintos min y max, da un brillo distinto en pantalla. La diferencia de color puede ser una diferencia de ajustes, y no del terreno. En nuestro caso, la reflectancia de B12 en un punto fuera de lo quemado se diferenciaba en un 3 %, y la bombilla azul, 2,6 veces.
2. El brillo en pantalla depende del estiramiento. Para hablar de reflectancia hay que mirar los números en **Pixel Info** o en **Pin Manager**. O, antes, poner el mismo estiramiento en las dos imágenes.
3. En el L1C, la reflectancia del suelo lleva mezclada luz de la atmósfera, y cada día en una cantidad distinta. Entonces, parte de la diferencia entre fechas sería una diferencia de tiempo atmosférico. En el L2A esa aportación está eliminada.

## Lección 6.2

1. En una sola imagen solo se ve que ahora hay pocas plantas y mucho carbón o tierra desnuda. Puede ser una zona quemada antigua, una tierra arada o rocas. Una zona recién quemada es un sitio donde «antes» había una cosa y «después», otra. Hacen falta dos imágenes.
2. La mancha ya salía azul antes del incendio, el 3 de abril. Y entre las dos fechas su B8A se ha multiplicado por 4, cuando en un incendio B8A baja. Así que ardió antes del 3 de abril.
3. (2263 − 1000) / 10 000 = 0,1263. Desde 2022, a cada número del archivo se le suma un desplazamiento de 1000, y la reflectancia se multiplica por 10 000 para guardar números enteros. Nosotros restamos el desplazamiento y volvemos a dividir.

## Lección 6.3

1. El contorno está dibujado a mano, sobre una sola imagen y sin las islas sin quemar. Esta cifra no tiene estimación del error. La respuesta es una superficie con su intervalo de confianza, calculada con una muestra de puntos de control.
2. 1 hectárea tiene 10 000 m², no 10 m². 7 136 220 / 10 000 ≈ 713,6 ha.
3. El 43 % es la nubosidad de toda la escena, de 110 × 110 km. Las nubes estaban sobre el mar y la costa, y sobre lo quemado y el marco que lo rodea no había. Comprobamos las nubes donde trabajamos, no en toda la escena.
