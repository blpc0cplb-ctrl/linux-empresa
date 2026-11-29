# Primeros pasos con la terminal de Linux

La **terminal** es una de las herramientas fundamentales para trabajar con Linux. Aunque Debian dispone de un entorno gráfico, muchas tareas de consulta, mantenimiento y administración también pueden realizarse escribiendo comandos.

En **Migration**, utilizaremos este capítulo para familiarizarnos con la terminal de Debian GNU/Linux y aprender a movernos por el sistema de archivos. No es necesario memorizar todas las instrucciones: lo importante es **comprender qué hace cada comando, interpretar su resultado y saber dónde consultar ayuda**.

Los ejemplos proceden de nuestro entorno de prácticas, con el usuario `migration` y el equipo `mkdocs`.

## ¿Qué aprenderemos?

Al finalizar el recorrido podrás:

- Reconocer la diferencia entre una terminal y el intérprete de comandos Bash.
- Interpretar el indicador `migration@mkdocs:~$` y la estructura de una instrucción.
- Consultar el usuario, el nombre del equipo y el directorio de trabajo.
- Examinar el contenido de directorios, incluidos los archivos ocultos.
- Desplazarte mediante rutas absolutas y relativas.
- Consultar manuales, opciones y el historial de comandos.

## Organización del capítulo

<div class="grid cards" markdown>

- **1. Fundamentos y primeros comandos**

    ---

    Terminal y shell, indicador de Bash, sintaxis y comandos `whoami`, `hostname` y `pwd`.

    [Comenzar con los fundamentos](fundamentos.md)

- **2. Explorar archivos y directorios**

    ---

    Uso de `ls`, listados detallados, archivos ocultos y lectura de los resultados.

    [Aprender a utilizar ls](exploracion.md)

- **3. Navegar entre directorios**

    ---

    Diferencias entre rutas, desplazamientos mediante `cd` y principales variantes.

    [Practicar la navegación](navegacion.md)

- **4. Ayuda e historial**

    ---

    Consulta de `man`, `--help`, `help` e `history`, con un ejemplo integrado.

    [Consultar las herramientas de ayuda](ayuda-historial.md)

</div>

## Cómo utilizar la guía

Las instrucciones se presentan en bloques de código para que puedas identificarlas y copiarlas. Debajo de los ejemplos más representativos encontrarás **capturas realizadas en nuestro Debian** e interpretaciones de los resultados.

!!! tip "Antes de ejecutar una instrucción"

    Comprueba en qué directorio estás trabajando y lee el comando completo, especialmente cuando más adelante aprendamos a modificar o eliminar archivos. En este capítulo utilizaremos únicamente comandos de consulta y navegación.

No abordaremos todavía la creación, copia o eliminación de archivos: esas operaciones forman parte del siguiente capítulo, **Gestión de archivos y directorios**.

[Empezar: fundamentos y primeros comandos](fundamentos.md)