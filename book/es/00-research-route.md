---
title: "Ruta de la investigación"
---

La investigación tiene una pregunta y ocho etapas. Cada lección del libro es un paso en una de ellas. Esta página muestra el camino entero de una vez: qué hacemos en cada etapa, con qué datos y con qué reglas juzgaremos el resultado. Así, en cualquier lección se entenderá dónde estamos y para qué damos el paso de hoy.

![Ruta de la investigación: la pregunta y el plan, y después ocho etapas, del lugar a las respuestas](../images/ch00-route.svg)

*Figura 1. Ruta de la investigación. Esquema de la autora.*

## Ocho etapas

| Etapa | Qué hacemos | Con qué datos | Qué obtenemos |
|---|---|---|---|
| 1. El lugar y la pregunta | encontramos el incendio de 2026 en fuentes abiertas y le superponemos los límites y el mapa forestal | la base de incendios EFFIS, los límites de los municipios, el Mapa Forestal de España | el área en la que trabajamos y lo que ya se sabe de ella |
| 2. El relieve | aprendemos a entender un ráster y calculamos la pendiente y la orientación de la ladera | un modelo del relieve con paso de 2 m | clases de ladera: solo se pueden comparar laderas parecidas |
| 3. Qué mide el satélite | entendemos la luz, las bandas, los sensores y la atmósfera | imágenes Sentinel-2 y Landsat, puntos de fuego activo VIIRS | entender qué hay detrás del número de un píxel |
| 4. Imágenes comparables | elegimos las imágenes de antes y de después del incendio y las ponemos en una sola malla | Sentinel-2, 3 y 10 de abril de 2026 | dos imágenes que se pueden restar |
| 5. Comprobación del método | calculamos un índice de quema, trazamos el límite de «quemado» y comprobamos el mapa en 225 lugares etiquetados de antemano | las mismas dos imágenes | el mapa del incendio de 2026 y cuánto nos equivocamos |
| 6. Calendario del fuego | tomamos un mapa ya hecho de las zonas quemadas de España y lo comprobamos en nuestra área | ESFire30, las zonas quemadas de cada año de 1985 a 2025 [1]; EFFIS, VIIRS, imágenes | cuántas veces y cuándo ardió cada sitio; el límite del área |
| 7. Calendario de la vegetación | medimos la altura de la vegetación con el escaneo láser y el verdor de la ladera con imágenes de primavera y de finales de verano | escaneo láser desde avión de 2012, 2020–21 y 2024–26 [2]; imágenes PlanetScope [3] | dónde hay matorral, árboles y vegetación baja en tres fechas; el verdor de la ladera en seis fechas |
| 8. Las respuestas | elaboramos el calendario del fuego de la ladera, comparamos los parches quemados con los no quemados, distinguimos en lo bajo el pasto del suelo desnudo y montamos la crónica de la ladera | los dos calendarios; fotografías aéreas de 1956–2024 | las respuestas a las tres preguntas y una película de cómo cambió la ladera |

## Cómo distinguir el matorral del pasto

El matorral lo reconocemos por su altura. El láser desde el avión mide la altura del terreno y de todo lo que crece en él, en cada punto de la ladera. Todo lo que mide de medio metro a cinco metros es matorral; lo que pasa de ahí, árboles.

Por debajo de medio metro, el láser no distingue la hierba del suelo desnudo. Ahí ayuda la luz: en primavera la hierba está verde, y el suelo desnudo y la roca, no. Se ve en las imágenes de satélite PlanetScope, con un detalle de unos 3 m. Dónde está el límite entre el pasto y el suelo desnudo lo ajustamos con sitios en los que la fotografía aérea de 2023 muestra con seguridad un prado, roca o matorral denso.

Los tres vuelos láser son distintos: en cada uno hay más puntos que en el anterior. El primero es demasiado ralo y no entra en la comparación; el tercero lo aclaramos hasta la densidad del segundo. Y antes de buscar cambios en las zonas quemadas, comparamos el segundo y el tercer vuelo en terreno no quemado. La diferencia que sale allí es el límite por debajo del cual no se puede distinguir un cambio.

## Cómo comparamos

Un sitio quemado lo comparamos solo con uno no quemado en una ladera igual: con la misma pendiente y la misma orientación. La gente no quema en cualquier parte, sino donde le resulta cómodo, y los sitios que han ardido muchas veces son distintos de los demás aunque no hubiera fuego. Donde un sitio está medido con láser antes y después del incendio, miramos cómo cambió al lado de cómo cambió, en esos mismos años, el terreno no quemado.

No contamos puntos, sino parches de incendio. Mil puntos dentro de un solo incendio son un solo incendio mirado con detalle.

El área la elegimos con una regla. Dentro de Allande y Tineo, y solo en terreno desarbolado a la altura de nuestra ladera, de 400 a 1200 m. Empezamos con un cuadrado de 10 × 10 km alrededor del incendio de 2026 y lo ampliamos hasta que en cada grupo —los que ardieron una, dos, tres veces o más— haya al menos ocho parches de incendio distintos. Con menos no se puede decir si la diferencia es casual.

## Reglas de respuesta

Están escritas de antemano:

- **El mapa del incendio de 2026 sirve** si ha encontrado al menos el 85 % de la zona quemada de verdad y si al menos el 85 % de lo que ha llamado zona quemada ardió de verdad.
- **El matorral ha vuelto** cuando su proporción en los parches quemados llega a la de los parches no quemados de la misma ladera, con una tolerancia de 10 puntos porcentuales. El tiempo que tarda es la respuesta a la primera pregunta.
- **El pasto se ha quedado para mucho tiempo** si a los seis años del incendio, y después, en los parches quemados hay más hierba que en los no quemados, y la diferencia no es casual.
- **Hay más suelo desnudo** si su proporción crece con el número de incendios, con el mismo tiempo desde el último.

Lo que esperamos también está escrito: que el matorral vuelva en un plazo de cuatro a quince años y que el fuego no deje pasto para mucho tiempo, como pasó en las montañas vecinas [4, 5]. Sobre el suelo desnudo los trabajos no están de acuerdo, así que ahí no esperamos nada.

## Qué no sabremos

El mapa ya hecho de las zonas quemadas omite parte de los incendios y no ve los de menos de 5 hectáreas. Por eso, el número de incendios de un sitio es un «no menos que», y los incendios de antes de 1985 seguirán siendo desconocidos. Dos quintas partes del terreno quemado están en trozos de menos de 5 hectáreas y no entran en las respuestas: mostraremos su superficie al lado de cada respuesta. El pasto y el suelo desnudo solo los distinguiremos en las imágenes PlanetScope de 2021 a 2026. Y el efecto del clima no se puede separar con una sola área.

## Cómo leer la ruta en una lección

Al principio de cada lección hay un bloque corto, «Ruta de la investigación». Dice tres cosas: en qué etapa estamos, qué está ya construido y qué construimos hoy. Si a mitad de la lección se pierde el hilo, vuelve a ese bloque y a esta página.

Las etapas van en orden estricto. Cada una se apoya en las anteriores: no se puede uno fiar de un mapa ajeno de incendios hasta haber aprendido a comprobar el propio, y no se puede comprobar el propio sin haber hecho comparables las imágenes.

## Fuentes

1. Ochoa C., Khairoun A., Rodado Coello J. A., Chuvieco E. 2026. ESFire30: unravelling four decades of wildfire burned area data in peninsular Spain. *International Journal of Wildland Fire* 35(9): WF26035. https://doi.org/10.1071/WF26035
2. Instituto Geográfico Nacional. PNOA-LiDAR. <https://pnoa.ign.es/>
3. Planet. PlanetScope: product documentation. <https://docs.planet.com/data/imagery/planetscope/>
4. Fernández C., Vega J. A. 2016. Effect of fuel treatments and backfiring on the recovery of an obligate seeder-dominated heathland. *Forest Systems* 25(3): eSC12. https://doi.org/10.5424/fs/2016253-09119
5. Mora J. L., Badía-Villas D., Gómez D. 2022. Fire does not transform shrublands of *Echinospartum horridum* (Vahl) Rothm. into grasslands in the Pyrenees: development of community structure and nutritive value after single prescribed burns. *Journal of Environmental Management* 315: 115125. https://doi.org/10.1016/j.jenvman.2022.115125
