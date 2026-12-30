---
title: "Cómo trabajar con este libro"
---

## Qué te da el libro

Al llegar a la última lección tendrás tres cosas.

**Comprensión.** Qué es de verdad una imagen de satélite: no una foto, sino una tabla de mediciones de luz reflejada. Qué mide cada banda, de dónde salen los números del fichero, qué les hace la atmósfera y por qué una misma ladera se ve distinta en dos imágenes. Por qué el satélite ve de forma distinta la zona quemada, la hierba, el matorral y el suelo desnudo, y dónde los confunde.

**Práctica.** Encontrar la imagen que hace falta y explicar por qué se ha elegido esa. Calcular un índice, hacer un mapa, comprobarlo con un etiquetado de referencia y dar la superficie junto con su margen de error. Comprobar en tu zona datos ya hechos por otros. Obtener la altura de la vegetación a partir de un vuelo láser y distinguir el pasto del suelo desnudo en una imagen. Comparar fechas distintas y separar el cambio real del ruido.

**Una investigación terminada.** El mapa comprobado del incendio de 2026 junto a Bustantigo, la historia de incendios del área de estudio desde 1985, dónde hay matorral en cada lugar del área según dos vuelos láser, y dónde hay pasto y suelo desnudo según imágenes de tres años, la crónica de la ladera y las respuestas a las preguntas del prólogo: si vuelve el matorral, si se queda el pasto, si se abre el suelo desnudo y en cuántos años. Todo eso se puede enseñar: ficheros, mapas, números y el camino por el que se han obtenido.

Y una cosa más, que no se ve en el índice: la costumbre de trabajar de forma que el resultado se pueda defender. Primero la pregunta, después los datos; primero el criterio, después el cálculo; cada número, con su fuente.

## Qué no te da el libro

- **Programación.** Aquí todo se hace a mano en programas ya hechos. Es a propósito: primero hay que entender qué le pasa a la imagen, y solo después encargárselo al código. Las mismas habilidades con código estarán en uno de los próximos libros de la serie.
- **Toda la teledetección.** Las imágenes de radar, la teledetección térmica de la superficie, las imágenes hiperespectrales y las redes neuronales quedan fuera del libro; de los datos térmicos solo usamos los puntos de fuego activo ya elaborados. Nos quedamos con una base sólida y con lo que necesita el proyecto.
- **Un curso de estadística.** La muestra y el intervalo de confianza los aplicamos y los explicamos lo justo para entender cada paso.
- **Una receta de «pulsa aquí».** Si necesitas un mapa de zona quemada en diez minutos, en la red hay instrucciones ya hechas. Este libro es para quien quiere entender por qué el mapa ha salido así y si se puede confiar en él.

## Qué hay que saber de antemano

Manejar un ordenador: carpetas, ficheros, navegador, instalación de programas. Matemáticas de instituto: porcentajes, fracciones, la gráfica de una función. Inglés, al nivel de los nombres de los botones.

La experiencia con mapas ayuda, pero no es obligatoria. La física, los términos y los programas los explicamos desde cero en el momento en que hacen falta.

## Qué hay que tener

| Qué | Para qué | Precio |
|---|---|---|
| Un ordenador con Windows, macOS o Linux | todo el trabajo | — |
| Unos 40 GB de espacio libre | una imagen Sentinel-2 ocupa aproximadamente 1 GB, y para el mapa de la zona quemada hacen falta pocas; también ocuparán sitio las hojas del vuelo láser y las imágenes PlanetScope; es una estimación, la afinaremos cuando las descarguemos | — |
| QGIS 4.4 o posterior | mapas, relieve, superficies, muestra de puntos, marcado, nubes de puntos láser, índices | gratis |
| SNAP | procesado de imágenes Sentinel-2: una misma malla, máscaras, índices | gratis |
| Un navegador y una cuenta de Copernicus Data Space | buscar, ver y descargar imágenes Sentinel-2 | gratis |
| Una cuenta de Planet del programa Education and Research | imágenes PlanetScope para el pasto y el suelo desnudo | gratis para estudiantes e investigadores universitarios, con solicitud desde un correo de la universidad |
| Un programa de hojas de cálculo: Excel o LibreOffice Calc | tablas, gráficos, comprobar sumas | LibreOffice Calc, gratis |

El libro está escrito en un MacBook con procesador Intel. Donde un paso es distinto en Windows o Linux, se dice en la propia lección, en una línea «Windows / Linux».

De momento no hay que instalar nada. La instalación de los programas, las carpetas del proyecto y la forma de guardar el trabajo son la primera lección.

## Cómo es una lección

Una lección, un tema, tratado entero. Cada lección se puede leer por separado: todo lo que hace falta para sus pasos se explica en ella, aunque ya haya salido antes. Repetimos a propósito: así se recuerda.

Cada lección es un trozo de la investigación, no el manual de un programa. Por eso primero viene el razonamiento, después el trabajo con las manos y al final la conclusión:

- **Ruta de la investigación**: un bloque corto al principio: en qué etapa de la investigación estamos, qué está ya construido y qué construimos hoy. El camino completo está en la página «Ruta de la investigación».
- **Dónde estamos**: qué hay ya en el proyecto y qué pregunta resolvemos ahora.
- **Qué tendremos al final**: el resultado: un fichero, un mapa, una tabla o un número.
- **Investigación**: para qué necesita el proyecto este paso, qué se sabe ya de él, qué formas hay de hacerlo, cuál elegimos y por qué, y qué nos puede engañar.
- **Cómo se hace**: instrucciones detalladas, paso a paso, sin saltos. Antes de cada cálculo se anotan los datos que entran en él. Después de cada paso, una comprobación: qué tiene que salir.
- **Qué ha salido y qué significa**: el resultado, qué dice de nuestra pregunta y dónde están sus límites.
- **Tres preguntas**: justo después del resultado, mientras lo tenemos delante: por qué lo hemos hecho así y qué habría pasado de otra manera.
- **Por qué podemos fiarnos**: de dónde salen los datos, con qué hemos comprobado el resultado y qué falta por comprobar.
- **Dato curioso**: una historia o un hecho sobre el tema.
- **Trucos de programador**: recursos que ahorran tiempo y evitan perder el trabajo.
- **Términos nuevos**: cada palabra con una explicación sencilla.
- **Errores posibles**: qué suele fallar y cómo arreglarlo.
- **Pruébalo con tus datos** y **Tres ejercicios**, en las lecciones anteriores a la comprobación del método: dónde poner tu incendio y tu imagen, y ejercicios sobre el tema de la lección y sobre las anteriores, para que no se olviden.
- **Ejercicio**, a partir de la comprobación del método: uno solo, la destreza principal de la lección con tus propios datos.
- **Lo que ya sabemos hacer**, **Qué hemos guardado**, **Fuentes**.

Las respuestas a las preguntas y a los ejercicios están ocultas bajo un botón. Primero inténtalo tú.

Merece la pena volver a la ruta del estudio: con cada lección se entiende mejor.

## Cómo estudiar para que salga

**Haz, no leas.** Abre el programa y repite cada paso. Una lección leída se olvida en una semana; una lección hecha se queda.

**Comprueba los números.** Después de cada paso damos un número o una imagen para comprobar. Si te sale otra cosa, no sigas: mira en «Errores posibles». Una diferencia casi siempre significa una de tres cosas: otro fichero, otro sistema de coordenadas o un paso que se ha saltado.

**Guarda como en la lección.** Los nombres de nuestros ficheros y carpetas no son casuales: dentro de diez lecciones encontrarás la capa que buscas en un segundo.

**Después, coge tu propio incendio.** La mejor forma de comprobar que lo has entendido es recorrer el mismo camino en otro lugar. En cada lección se dice qué hay que cambiar para ello.

**No tengas miedo a los errores.** Donde un paso es fácil de hacer mal, lo decimos en «Errores posibles» y mostramos cómo darse cuenta. Un error cuya causa encuentras tú enseña más que tres pasos que salen bien.

## Qué puedes coger del repositorio

El libro y todos los materiales del proyecto están en abierto: <https://github.com/ElviraGD-lab/field-to-code-remote-sensing>

| Carpeta | Qué contiene |
|---|---|
| `research/analysis-plan.md` | el plan de la investigación: problema, preguntas, área, datos, métodos y criterios, escritos antes de los cálculos; los cambios, con fecha y motivo |
| `research/decisions.md` | por qué el proyecto está organizado así |
| `research/data-register.md` | la lista de todos los ficheros de partida con sus sumas de comprobación: con ella se pueden descargar exactamente las mismas imágenes |
| `research/validation-protocol.md` | cómo se comprueba el mapa |

Las imágenes no están en el repositorio: son demasiado grandes. En las lecciones se muestra cómo descargarlas de la fuente original.

El texto y las figuras del libro se pueden usar con licencia CC BY 4.0; el código, con licencia Apache 2.0. Es decir: cógelos, cámbialos, enseña con ellos, citando a la autora.

## Si encuentras un error

Escríbenos: <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/issues/new>

Para que lo resolvamos rápido, indica la lección y el idioma, cita el lugar del error y, si lo que falla es un paso, qué has hecho, el texto completo del mensaje de error, tu sistema y la versión del programa. Cada corrección ayuda a todos los que vengan después de ti.
