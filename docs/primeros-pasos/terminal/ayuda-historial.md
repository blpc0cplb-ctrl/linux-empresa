# Consultar ayuda e historial en Bash

Linux dispone de herramientas que permiten **consultar la documentación de los comandos desde la propia terminal**. Saber utilizarlas es especialmente importante en un entorno profesional: no necesitamos memorizar todas las opciones, pero sí saber encontrar una explicación fiable cuando la necesitemos.

En nuestro laboratorio de Migration hemos probado cuatro formas de obtener información: `man`, `--help`, `help` e `history`.

## Consultar páginas de manual: man

Ejecutamos:

```bash
man ls
```

Se abre el manual de `ls`, que en nuestro Debian aparece en español.

![Manual del comando ls abierto en Debian](../../imagenes/terminal/terminal-man-ls.png)

*Figura 1. Página inicial del manual consultado mediante `man ls`.*

En la captura se distinguen apartados relevantes:

| Apartado | Información que ofrece |
|---|---|
| **NOMBRE** | Identificación del comando y descripción breve. |
| **SINOPSIS** | Forma general de utilizarlo. |
| **DESCRIPCIÓN** | Funcionamiento y opciones disponibles. |

Por ejemplo, la sinopsis muestra una estructura similar a `ls [OPCIÓN]... [ARCHIVO]...`. Los corchetes indican partes opcionales y los puntos suspensivos que puede admitirse más de un elemento.

Cuando el manual está abierto, puedes desplazarte mediante las flechas, avanzar una pantalla con la barra espaciadora, buscar con `/palabra` y salir con la tecla `q`.

## Obtener ayuda rápida: --help

Muchos programas incorporan una opción para consultar su uso:

```bash
ls --help
```

En nuestra prueba aparecen una descripción del comando y sus numerosas opciones. Por ejemplo, `-a` y `--all` expresan la misma opción en formato corto y largo.

![Ayuda disponible mediante ls --help](../../imagenes/terminal/terminal-ls-help.png)

*Figura 2. Opciones de `ls` mostradas directamente en la terminal.*

La diferencia práctica es que `man` abre una página de manual navegable, mientras que `--help` escribe la ayuda directamente en la salida de la terminal. **No todos los programas admiten exactamente las mismas opciones**, de modo que conviene consultar su documentación.

## Consultar órdenes internas: help

Algunas instrucciones, como `cd`, son **órdenes internas de Bash**. Para consultar su ayuda utilizamos:

```bash
help cd
```

![Ayuda interna de Bash para el comando cd](../../imagenes/terminal/terminal-help-cd.png)

*Figura 3. Explicación de `cd` proporcionada por Bash.*

En la captura encontramos la descripción *Change the shell working directory* y la referencia a `$OLDPWD`, variable relacionada con `cd -`.

!!! info "¿Por qué hay ayudas en distintos idiomas?"

    En nuestro laboratorio, `man ls` aparece en español y `help cd` en inglés. Las traducciones disponibles pueden variar entre programas, documentación y componentes del sistema.

## Recuperar instrucciones anteriores: history

Bash dispone de un historial que permite consultar instrucciones introducidas anteriormente:

```bash
history 10
```

El argumento `10` solicita las diez últimas entradas del historial disponible. Nuestra captura muestra, entre otras, las instrucciones `pwd`, `cd /etc`, `cd -`, `man ls`, `ls --help` y `help cd`.

![Historial reciente de órdenes en Bash](../../imagenes/terminal/terminal-history.png)

*Figura 4. Consulta de las últimas diez entradas mediante `history 10`.*

Las cifras que preceden a las instrucciones son números de entrada del historial; **no representan necesariamente solo los comandos de la sesión actual**. También podemos recuperar instrucciones anteriores mediante las flechas arriba y abajo.

!!! warning "Cuidado con los datos sensibles"

    Evita introducir contraseñas, tokens u otros secretos como argumentos de comandos. Pueden quedar registrados en el historial y, en determinados entornos, resultar visibles para otras herramientas o usuarios autorizados.

## Aplicación práctica integrada

Las operaciones que hemos realizado durante este capítulo pueden combinarse en un recorrido de consulta y navegación:

```bash
cd ~
pwd
cd Documentos
ls -la
cd /etc
cd -
pwd
history 5
```

Esta secuencia permite volver al directorio personal, entrar en `Documentos`, revisar su contenido, visitar `/etc`, recuperar la ubicación anterior y consultar el historial reciente. **No es una práctica nueva que debamos repetir**: reúne las comprobaciones que ya hicimos en Debian y sirve como ejemplo de referencia.

### Qué herramienta elegir

| Necesidad | Herramienta |
|---|---|
| Leer un manual completo | `man comando` |
| Consultar rápidamente opciones disponibles | `comando --help`, si está admitido |
| Consultar una orden interna de Bash | `help comando` |
| Revisar comandos anteriores | `history` |

Para ampliar información, puede consultarse la [documentación oficial de GNU Bash](https://www.gnu.org/software/bash/manual/), que también recogeremos en las referencias generales del proyecto.

## Continuar el aprendizaje

Conocemos ya los comandos básicos de consulta, navegación y ayuda. El siguiente paso es aprender a **crear, copiar, mover, editar y eliminar archivos y directorios**, operaciones para las que conviene saber siempre en qué ubicación estamos trabajando.

[Continuar con Gestión de archivos y directorios](../archivos-directorios.md)