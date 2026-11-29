# Fundamentos y primeros comandos

Antes de navegar por Linux, conviene entender qué herramienta estamos utilizando y cómo interpretar las instrucciones escritas en ella. Esto nos permitirá trabajar con mayor autonomía y comprender las capturas que aparecen en la documentación de **Migration**.

## Terminal, shell y Bash

Aunque a menudo se utilizan como sinónimos, **terminal** y **shell** designan componentes diferentes:

| Concepto | ¿Qué hace? |
|---|---|
| **Terminal** | Aplicación que permite escribir instrucciones y consultar sus resultados. |
| **Shell** | Intérprete que procesa las instrucciones y permite ejecutar programas u operaciones propias. |
| **Bash** | Shell (*Bourne Again Shell*) que utilizaremos en nuestro laboratorio Debian. |

Por ejemplo, en GNOME abrimos una aplicación de terminal y, dentro de ella, Bash recibe los comandos que introducimos.

!!! info "Utilidad en entornos empresariales"

    La terminal permite consultar información, administrar servicios y trabajar en sistemas sin entorno gráfico. También puede utilizarse de forma remota, por ejemplo mediante SSH, aunque la conexión remota se estudiará en otro apartado.

## El indicador de Bash

Al abrir nuestra terminal aparece un indicador parecido a este:

```text
migration@mkdocs:~$
```

Se denomina **prompt** y señala que Bash está preparado para recibir instrucciones. Cada parte aporta información:

| Elemento | Significado |
|---|---|
| `migration` | Usuario que ha iniciado sesión. |
| `@` | Separador entre el usuario y el nombre del equipo. |
| `mkdocs` | Nombre del equipo (*hostname*). |
| `:` | Separador incluido en este formato de indicador. |
| `~` | Directorio personal del usuario: `/home/migration`. |
| `$` | Símbolo habitual de una sesión sin privilegios de superusuario. |

Si entramos en la carpeta `Documentos`, el indicador puede cambiar a `migration@mkdocs:~/Documentos$`.

!!! note "El indicador no es parte del comando"

    Cuando copies un ejemplo de esta guía, escribe solamente la instrucción: **no tienes que escribir** `migration@mkdocs:~$`. Su aspecto también puede variar según la configuración de Bash.

## Cómo se escribe un comando

Muchos programas siguen una estructura como esta:

```text
comando [opciones] [argumentos]
```

Los corchetes de este esquema representan partes que pueden ser opcionales; normalmente **no se escriben literalmente**.

Por ejemplo:

```bash
ls -l Documentos
```

| Parte | Función en este ejemplo |
|---|---|
| `ls` | Comando que muestra el contenido de un directorio. |
| `-l` | Opción que solicita un listado detallado. |
| `Documentos` | Argumento que identifica el directorio que queremos consultar. |

Las opciones suelen comenzar por `-` o `--`. En algunos programas se pueden combinar varias opciones cortas, como veremos con `ls -la`.

## Identificar la sesión y la ubicación

Antes de realizar operaciones, podemos comprobar quién ha iniciado sesión, cómo se llama el equipo y dónde nos encontramos.

### Usuario y nombre del equipo

```bash
whoami
hostname
```

En nuestro laboratorio, los resultados son `migration` y `mkdocs`, respectivamente. Esto confirma la identidad del usuario y el nombre asignado al sistema durante la instalación de Debian.

### Directorio de trabajo: pwd

```bash
pwd
```

El comando `pwd` (*Print Working Directory*) muestra la **ruta absoluta** del directorio actual. Al abrir inicialmente la terminal en nuestro caso, devuelve:

```text
/home/migration
```

![Resultado de pwd en el laboratorio de Migration](../../imagenes/terminal/terminal-pwd.png)

*Figura 1. Consulta del directorio de trabajo actual mediante `pwd`.*

El símbolo `~` del prompt representa ese directorio personal, pero `pwd` permite ver su ruta completa. Esta comprobación será útil cuando empecemos a desplazarnos por diferentes carpetas.

!!! tip "Tres comprobaciones rápidas"

    Cuando tengas dudas sobre tu sesión, recuerda `whoami` (quién soy), `hostname` (en qué equipo estoy) y `pwd` (en qué directorio estoy).

[Continuar: explorar archivos y directorios](exploracion.md)