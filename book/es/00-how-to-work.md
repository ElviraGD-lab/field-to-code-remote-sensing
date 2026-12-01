---
title: "Cómo trabajar con este libro"
---

## Qué te da el libro

Al llegar a la última lección tendrás tres cosas.

**Comprensión.** Qué es de verdad una imagen de satélite: no una foto, sino una tabla de mediciones de luz reflejada. Qué mide cada banda, de dónde salen los números del fichero, qué les hace la atmósfera y por qué una misma ladera se ve distinta en dos imágenes.

**Práctica.** Encontrar la imagen que hace falta y explicar por qué se ha elegido esa. Calcular un índice, hacer un mapa, comprobarlo con datos independientes y dar la superficie junto con su margen de error. Comparar varios años y separar el cambio real del ruido.

**Un proyecto terminado.** El mapa de la zona quemada de 2026 junto a Bustantigo, el mapa de los incendios anteriores de la ladera y la respuesta a la pregunta del prólogo. Todo eso se puede enseñar: ficheros, mapas, números y el camino por el que se han obtenido.

Y una cosa más, que no se ve en el índice: la costumbre de trabajar de forma que el resultado se pueda defender. Primero la pregunta, después los datos; primero el criterio, después el cálculo; cada número, con su fuente.

## Qué no te da el libro

- **Programación.** Aquí todo se hace a mano en programas ya hechos. Es a propósito: primero hay que entender qué le pasa a la imagen, y solo después encargárselo al código. El mismo camino con código está en el libro *Cloud Native*.
- **Toda la teledetección.** Las imágenes de radar, las bandas térmicas, las imágenes hiperespectrales y las redes neuronales quedan fuera del libro. Nos quedamos con una base sólida y con lo que necesita el proyecto.
- **Un curso de estadística.** La muestra y el intervalo de confianza los aplicamos y los explicamos lo justo para entender cada paso. Con detalle, en el libro *Spatial Statistics*.
- **Una receta de «pulsa aquí».** Si necesitas un mapa de zona quemada en diez minutos, en la red hay instrucciones ya hechas. Este libro es para quien quiere entender por qué el mapa ha salido así y si se puede confiar en él.

## Qué hay que saber de antemano

Manejar un ordenador: carpetas, ficheros, navegador, instalación de programas. Matemáticas de instituto: porcentajes, fracciones, la gráfica de una función. Inglés, al nivel de los nombres de los botones.

La experiencia con mapas ayuda, pero no es obligatoria. La física, los términos y los programas los explicamos desde cero en el momento en que hacen falta.

## Qué hay que tener

| Qué | Para qué | Precio |
|---|---|---|
| Un ordenador con Windows, macOS o Linux | todo el trabajo | — |
| Unos 20 GB de espacio libre | una imagen ocupa aproximadamente 1 GB y a lo largo del proyecto se juntan unas quince; es una estimación | — |
| QGIS 4.4 o posterior | mapas, relieve, índices, superficies, muestra | gratis |
| SNAP | un solo paso: la clasificación de la imagen | gratis |
| Un navegador y una cuenta de Copernicus Data Space | buscar, ver y descargar imágenes | gratis |

El libro está escrito en un MacBook con procesador Intel. Donde un paso es distinto en Windows o Linux, se dice en la propia lección, en una línea «Windows / Linux».

De momento no hay que instalar nada. La instalación de los programas, las carpetas del proyecto y la forma de guardar el trabajo son la primera lección.

## Cómo es una lección

Una lección, un tema, tratado entero. Cada lección se puede leer por separado: todo lo que hace falta para sus pasos se explica en ella, aunque ya haya salido antes. Repetimos a propósito: así se recuerda.

Todas las lecciones tienen las mismas partes:

- **Dónde estamos**: qué hay ya en el proyecto y qué hacemos ahora.
- **Qué tendremos al final**: un resultado: un fichero, un mapa, una tabla o un número.
- **Parte principal**: paso a paso. Antes de cada cálculo se anotan los datos que entran en él. Después del paso, una comprobación: qué tiene que salir.
- **Dato curioso**: una historia o un hecho sobre el tema.
- **Trucos de programador**: recursos que ahorran tiempo y evitan perder el trabajo.
- **Términos nuevos**: cada palabra con una explicación sencilla.
- **Errores posibles**: qué suele fallar y cómo arreglarlo.
- **Pruébalo con tus datos**: dónde poner en esa lección tu incendio y tu imagen.
- **Tres preguntas**: para pensar, sobre lo más importante de la lección.
- **Tres ejercicios**: uno sobre el tema de la lección y dos sobre las anteriores, para que no se olviden.
- **Fuentes**: todo lo que hemos usado, con enlaces.

Las respuestas a las preguntas y a los ejercicios están ocultas bajo un botón. Primero inténtalo tú.

## Cómo estudiar para que salga

**Haz, no leas.** Abre el programa y repite cada paso. Una lección leída se olvida en una semana; una lección hecha se queda.

**Comprueba los números.** Después de cada paso damos un número o una imagen para comprobar. Si te sale otra cosa, no sigas: mira en «Errores posibles». Una diferencia casi siempre significa una de tres cosas: otro fichero, otro sistema de coordenadas o un paso que se ha saltado.

**Guarda como en la lección.** Los nombres de nuestros ficheros y carpetas no son casuales: dentro de diez lecciones encontrarás la capa que buscas en un segundo.

**Después, coge tu propio incendio.** La mejor forma de comprobar que lo has entendido es recorrer el mismo camino en otro lugar. En cada lección se dice qué hay que cambiar para ello.

**No tengas miedo a los errores.** En el libro hemos dejado los nuestros. Un error cuya causa encuentras tú enseña más que tres pasos que salen bien.

## Qué puedes coger del repositorio

El libro y todos los materiales del proyecto están en abierto: <https://github.com/ElviraGD-lab/field-to-code-remote-sensing>

| Carpeta | Qué contiene |
|---|---|
| `research/analysis-plan.md` | las preguntas del proyecto, los métodos y los criterios, escritos antes de los cálculos; todos los cambios con fecha y motivo |
| `research/decisions.md` | el registro de decisiones y hallazgos |
| `research/data-register.md` | la lista de todos los ficheros de partida con sus sumas de comprobación: con ella se pueden descargar exactamente las mismas imágenes |
| `research/validation-protocol.md` | cómo se comprueba el mapa |
| `research/code/`, `research/results/` | los cálculos y las tablas de los números publicados; se van completando a lo largo del libro |

Las imágenes no están en el repositorio: son demasiado grandes. En las lecciones se muestra cómo descargarlas de la fuente original.

El texto y las figuras del libro se pueden usar con licencia CC BY 4.0; el código, con licencia Apache 2.0. Es decir: cógelos, cámbialos, enseña con ellos, citando a la autora.

## Si encuentras un error

Escríbenos: <https://github.com/ElviraGD-lab/field-to-code-remote-sensing/issues/new>

Para que lo resolvamos rápido, indica la lección y el idioma, cita el lugar del error y, si lo que falla es un paso, qué has hecho, el texto completo del mensaje de error, tu sistema y la versión del programa. Cada corrección ayuda a todos los que vengan después de ti.
