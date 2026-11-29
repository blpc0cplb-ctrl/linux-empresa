# Explorar archivos y directorios con ls

El comando `ls` permite **consultar el contenido de un directorio**. Es una de las instrucciones más habituales al comenzar a trabajar con Linux, porque nos ayuda a conocer qué elementos existen antes de acceder a ellos o realizar operaciones.

En los ejemplos siguientes partimos del directorio personal `/home/migration`.

## Consultar los elementos visibles

Ejecutamos:

```bash
ls
```

En nuestro Debian encontramos las carpetas `Descargas`, `Documentos`, `Escritorio`, `Imágenes`, `Música`, `Plantillas`, `Público` y `Vídeos`.

![Contenido visible del directorio personal mediante ls](../../imagenes/terminal/terminal-ls.png)

*Figura 1. Listado básico de las carpetas del usuario `migration`.*

Por defecto, `ls` no muestra los elementos cuyos nombres comienzan por un punto. Esto no significa que no existan otros archivos o carpetas.

## Consultar un listado detallado

Para obtener más información utilizamos la opción `-l`:

```bash
ls -l
```

![Listado detallado de directorios mediante ls -l](../../imagenes/terminal/terminal-ls-l.png)

*Figura 2. Información adicional sobre los elementos mostrados por `ls -l`.*

Una de las líneas obtenidas es:

```text
drwxr-xr-x 2 migration migration 4096 nov 28 19:35 Documentos
```

La interpretamos de izquierda a derecha:

| Elemento | Interpretación |
|---|---|
| `d` | El elemento es un directorio. |
| `rwxr-xr-x` | Permisos asignados al propietario, al grupo y a los demás usuarios. |
| `2` | Número de enlaces físicos del directorio. |
| `migration` | Usuario propietario. |
| `migration` | Grupo propietario. |
| `4096` | Tamaño mostrado en bytes para esta entrada, **no** el tamaño total de los archivos que contiene. |
| `nov 28 19:35` | Fecha y hora de última modificación. |
| `Documentos` | Nombre del directorio. |

En el campo de permisos, `r` significa lectura, `w` escritura y `x` ejecución o acceso, según el tipo de elemento. Por ahora basta con reconocer su ubicación: la administración de permisos se estudiará más adelante.

!!! info "¿Qué indica total 32?"

    La línea `total 32` que aparece al comienzo de nuestra salida **no cuenta 32 archivos**. Resume los bloques de almacenamiento contabilizados para las entradas del listado; su valor depende del contenido y de las unidades utilizadas por `ls`.

## Mostrar archivos y carpetas ocultos

En Linux, es habitual que determinados archivos de configuración empiecen por un punto. Para incluirlos en el listado ejecutamos:

```bash
ls -a
```

La opción `-a` (*all*) muestra también esos elementos. Entre los que aparecen en nuestro directorio personal están:

| Elemento | Para qué se utiliza habitualmente |
|---|---|
| `.bashrc` | Configuración de Bash para sesiones interactivas. |
| `.bash_history` | Historial de comandos que Bash puede guardar. |
| `.config` | Configuraciones de distintas aplicaciones. |
| `.cache` | Datos de caché de aplicaciones. |
| `.ssh` | Archivos de configuración y claves relacionados con SSH. |

También aparecen las entradas `.` (directorio actual) y `..` (directorio padre). No son carpetas creadas por nosotros: forman parte de la forma de representar la navegación por directorios.

## Combinar opciones: ls -la

Podemos utilizar ambas opciones a la vez:

```bash
ls -la
```

- `-l` solicita un **listado detallado**.
- `-a` incluye los **elementos ocultos**.
- `-la` combina los dos comportamientos anteriores.

![Listado detallado que incluye elementos ocultos](../../imagenes/terminal/terminal-ls-la.png)

*Figura 3. Resultado real de `ls -la` en `/home/migration`.*

En esta captura podemos identificar tanto las carpetas habituales como archivos de configuración, y observar que la salida incluye permisos, propietarios, tamaños y fechas.

### Comparación rápida

| Comando | Resultado |
|---|---|
| `ls` | Elementos visibles del directorio. |
| `ls -l` | Elementos visibles en formato detallado. |
| `ls -a` | Elementos visibles y ocultos. |
| `ls -la` | Elementos visibles y ocultos en formato detallado. |

!!! tip "Antes de modificar archivos"

    Consultar primero el contenido de un directorio con `ls` es una buena práctica: ayuda a comprobar que estamos trabajando en la ubicación correcta. En este capítulo no modificamos ni eliminamos archivos.

[Continuar: navegar entre directorios](navegacion.md)