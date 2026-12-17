---
title: "Prólogo. La ladera que vuelve a arder"
---

## Una noche de abril

En la madrugada del 6 de abril de 2026, en las montañas del occidente de Asturias, junto al pueblo de Bustantigo, entre los municipios de Allande y Tineo, se prendió una ladera. El servicio europeo de seguimiento de incendios forestales, EFFIS, registró el incendio con el número 294223: inicio a las 01:30, unas 700 hectáreas [1]. Casi no ardió bosque: según el registro de EFFIS, el 99 % de la zona quemada son «otras tierras naturales» [1]. Según el mapa forestal oficial de España, es matorral: tojo mezclado con brezo [9].

![La zona quemada de Bustantigo en la imagen Sentinel-2 del 10 de abril de 2026, vista SWIR: lo quemado, marrón oscuro; la vegetación viva, verde. La mancha oscura de la derecha, junto a La Cebedal, es otra zona quemada, anterior. Contiene datos modificados de Copernicus Sentinel (2026); nombres de lugares © colaboradores de OpenStreetMap.](../images/ch00-prologue-swir-2026-04-10.jpg)

Y no era la primera vez que ardía esta ladera. En el mapa de EFFIS se ve que el fuego ya había pasado por los mismos sitios en años anteriores. Cuántas veces y dónde exactamente lo averiguaremos nosotros: es parte del trabajo.

## Por qué arden las laderas

En primavera, en Asturias no arde por el calor. Aquí el fuego es, sobre todo, obra de las personas. Las brigadas que investigan los incendios en Asturias analizaron 86 casos en 2024. Según sus datos, el 79 % de esos incendios fueron intencionados. Los más frecuentes fueron las quemas agrícolas que se dejaron arder sin control (34 % de los incendios investigados) y las quemas de pastores y ganaderos para que en la ladera saliera hierba nueva para el ganado (29 %) [2]. En el plan, estos porcentajes figuran como partes de la superficie quemada, pero cada uno es un número entero de los 86 casos (el 1,16 % es 1 caso de 86), así que los leemos como partes de los incendios. La época principal de incendios va de enero a mediados de abril, cuando llueve poco y el viento es seco; un segundo pico, menor, va de julio a octubre [2].

Es una práctica muy antigua: el fuego y el pastoreo llevan unos mil años dando forma a las montañas del norte de España [3]. En 2017, la ley de Asturias dejó de exigir que se cerraran al pastoreo las laderas quemadas: la prohibición se mantuvo solo para los montes arbolados [4].

En torno a las quemas hay debate. Unos ven el fuego como una forma barata y de toda la vida de mantener abierto el pasto para que el matorral no se coma la ladera. Otros, como la causa de que las laderas se empobrezcan: después de cada incendio el suelo se queda desnudo una temporada y la lluvia arrastra la tierra pendiente abajo. Los científicos que lo han estudiado en las montañas vecinas tampoco han llegado a una sola respuesta [5–7].

## Qué queremos saber

> **¿Qué hacen los incendios recurrentes con una ladera de montaña de Asturias: vuelve el matorral, se queda el pasto o se abre el suelo desnudo, y en cuántos años?**

Dicho de forma sencilla, son tres preguntas:

1. **¿Vuelve el matorral, y en cuántos años?** Es el tiempo que tarda la ladera en cerrarse de nuevo y en estar otra vez lista para arder.
2. **¿Da el fuego pasto para mucho tiempo?** Para eso se quema. Queremos comprobar si de verdad, donde había matorral, se queda la hierba.
3. **¿Hay más suelo desnudo con cada incendio?** El suelo desnudo en una ladera empinada deja la puerta abierta a la erosión.

Y antes de ellas, una cuarta pregunta, de trabajo: **¿con qué precisión sabemos encontrar lo quemado en las imágenes?** Sin eso no podemos fiarnos de nada más. Lo comprobaremos con el incendio de 2026, y la historia de los incendios anteriores la comprobaremos aparte.

## Por qué no basta con subir a mirar

Podemos subir hoy a la ladera y ver qué crece hoy. Pero necesitamos otra cosa: qué crecía aquí antes de cada incendio a lo largo de veinte años, qué salió después y cómo fue cambiando año a año. Al pasado no se puede ir. Y la ladera es grande: recorrer y describir cientos de hectáreas, y además las laderas vecinas para comparar, es trabajo de años.

Aquí es donde hace falta la **teledetección** (en inglés, remote sensing): medir la Tierra a distancia, sin tocarla. Sobre nuestra ladera vuelan, desde hace tiempo y con regularidad:

- **aviones** que fotografían toda España cada pocos años. En esas fotografías se ve cada mata; están archivadas desde los años cincuenta;
- **satélites** que toman imágenes de la misma ladera cada pocos días. No ven solo lo que ve el ojo: con una luz invisible para nosotros, las hojas vivas, la hierba seca, la zona quemada y el suelo desnudo se ven completamente distintos. Así es como el satélite detecta la zona quemada;
- **aviones con láser**, que miden la altura del terreno y de todo lo que crece en él.

Todo esto es un archivo abierto, gratuito para cualquiera. En el fondo, es una máquina del tiempo: podemos mirar nuestra ladera en 2006, en 2011, en 2017, y compararla.

## Sí, ahora parece difícil

Índices, sensores, clasificación, muestra, margen de error: ahora mismo, seguramente, estas palabras no te dicen nada. A nosotros tampoco nos decían mucho cuando empezamos. Es normal.

No vamos a aprenderlo todo de golpe ni separado del trabajo. Hacemos **un proyecto real** y estudiamos cada método cuando hace falta: qué es, por qué funciona, cómo hacerlo con nuestras propias manos y cómo comprobar que el resultado es correcto. Cada paso se apoya solo en lo que ya hemos visto. Al final del libro, esos pasos formarán una investigación completa, y sabrás repetirla en cualquier otra ladera.

## Para qué sirve y a quién

- **A quienes responden de los incendios y de los montes de Asturias**: números para decidir: cuántos años tarda una ladera, después de una quema, en volver a ser combustible, si el fuego da pasto, dónde empieza a degradarse la ladera y dónde hace falta protegerla de la erosión.
- **A los ganaderos**: un argumento con hechos: qué dio el fuego en esta ladera y qué quedaba a los diez años.
- **A los científicos**: una medición para el brezal de montaña de Asturias que se puede poner al lado de los trabajos de las regiones vecinas.
- **A quienes están aprendiendo**: una investigación completa, de la pregunta a la respuesta comprobada, que se puede repetir por cuenta propia.

## Qué no hacemos

- No buscamos quién prendió el fuego. Medimos qué le hizo el fuego a la ladera.
- No medimos el suelo ni el pastoreo: en la ladera no hay parcelas de campo, y no sabemos cuánto ganado pastaba en cada zona. Es el principal límite de la respuesta sobre el pasto.
- No sacamos una ley para toda Asturias de una sola ladera. Una ladera es un caso. Pero el método se puede repetir en cualquier sitio.

## Cómo trabajamos

Seguimos unas reglas con las que cualquier persona ajena puede comprobar nuestro trabajo:

- qué vamos a comparar, cómo, y qué significará cada resultado lo anotamos **antes** de los cálculos, con fecha, en el repositorio abierto del proyecto;
- cada número tiene una fuente o un cálculo que se puede repetir;
- los datos son solo abiertos y oficiales;
- un resultado que no confirma lo que esperábamos se publica igual que uno que lo confirma;
- las conclusiones las sacan los datos, no nuestros deseos.

Todos los programas son gratuitos, y no hace falta programar.

## Primero, la especificación técnica

Todo proyecto de ingeniería empieza no por el trabajo, sino por la especificación técnica: qué hacemos exactamente, para quién, con qué datos, con qué métodos y cómo sabremos que el resultado es correcto.

La redactamos de antemano, después de estudiar cómo hacen otros este tipo de investigaciones: artículos científicos sobre incendios y recuperación de la vegetación, guías para comprobar mapas de satélite, descripciones de datos abiertos. Lo decimos con honestidad: muchos de los métodos de esta especificación los conocemos, de momento, solo de nombre; cómo funcionan y cómo nos ayudarán a responder a nuestra pregunta es algo que todavía tenemos que descubrir. La especificación es el mapa de la ruta. La seguiremos paso a paso, y cada método lo estudiaremos sobre el terreno, cuando lleguemos a él.

Después de la página sobre cómo trabajar con el libro viene la especificación completa. No hace falta entenderla de entrada. Merece la pena volver a ella: con cada paso que demos se entenderá mejor.

## De la autora

Quiero a Asturias, y estoy en contra de estas quemas. A mí me parece que aquí el clima se ha vuelto más seco y más cálido. Las series de las estaciones meteorológicas confirman el calor: la temperatura media de Asturias ha subido unos 1,5 °C en los últimos 50 años; en las precipitaciones, por ahora, no muestran una tendencia clara [8]. Y sé que el fuego en una ladera empinada es erosión. Pero en este libro las conclusiones no las saco yo, sino los datos. Si resulta que el fuego da pasto para mucho tiempo, así lo escribiremos.

## Fuentes

1. EFFIS — European Forest Fire Information System. Registro de la zona quemada 294223. <https://forest-fire.emergency.copernicus.eu/applications/data-and-services>
2. Principado de Asturias. Plan anual de prevención, vigilancia y extinción de incendios forestales, campaña 2025–2026 (datos de 2024). <https://www.asturias.es/documents/4911212/4919383/Plan+anual+de+prevencion+vigilancia+extincion+25-26.pdf/d9f28045-072d-ddcb-17c7-6be7e2c17519>
3. Morales-Molino C. et al. 2022. Millennial land use explains modern high-elevation vegetation in the submediterranean mountains of Southern Europe. *Journal of Biogeography* 49(10): 1779–1792. https://doi.org/10.1111/jbi.14472
4. Tribunal Constitucional, Sentencia 147/2017 sobre la Ley del Principado de Asturias 2/2017. <https://hj.tribunalconstitucional.es/HJ/fr/Resolucion/GetDocumentResolucion/25534> ; se remite a la Sentencia 132/2017, de 14 de noviembre de 2017, sobre la misma ley. <https://hj.tribunalconstitucional.es/es/Resolucion/GetDocumentResolucion/25498>
5. Mora J. L., Badía-Villas D., Gómez D. 2022. Fire does not transform shrublands of *Echinospartum horridum* (Vahl) Rothm. into grasslands in the Pyrenees: development of community structure and nutritive value after single prescribed burns. *Journal of Environmental Management* 315: 115125. https://doi.org/10.1016/j.jenvman.2022.115125
6. García-Redondo C., Díaz-Raviña M., Regos A. 2024. Long-term cumulative effects of wildfires on soil-vegetation dynamics in the "Baixa Limia–Serra do Xurés" Natural Park. *Spanish Journal of Soil Science* 14: 13103. https://doi.org/10.3389/sjss.2024.13103
7. Fernández C. 2023. Soil fire severity is more relevant than fire frequency in explaining soil, carbon and nitrogen losses and vegetation recovery after wildfire in NW Spain. *Journal of Environmental Management* 327: 116876. https://doi.org/10.1016/j.jenvman.2022.116876
8. González Taboada F. (CSIC), Herrera García S. (IFCA-CSIC); Cátedra de Cambio Climático, Universidad de Oviedo. Artículo en The Conversation, reproducido en El Debate el 21 de mayo de 2025. <https://www.eldebate.com/sociedad/sociedad-medio-ambiente/20250521/asturias-dirige-hacia-escenario-climatico-precedentes_299375.html>
9. MITECO. Mapa Forestal de España a escala 1:25.000 (MFE25), Principado de Asturias: la tesela bajo la zona quemada, «Tojares mixtos (incluyendo tojo-brezales, …)». <https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/mfe_asturias.html>
