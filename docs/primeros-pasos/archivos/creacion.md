# Creación de archivos y directorios

Para organizar la documentación de una empresa es necesario disponer de carpetas en las que clasificar la información y de archivos donde almacenarla. En Linux podemos crear ambos elementos directamente desde la terminal, sin utilizar el gestor gráfico de archivos.

En esta práctica prepararemos un pequeño entorno de trabajo para **Migration**. Lo utilizaremos también en los apartados siguientes, de manera que cada operación tenga continuidad y podamos comprobar sus resultados sobre una misma estructura.

!!! info "Antes de comenzar"
    Trabajaremos en **Debian GNU/Linux 13**, con el usuario `migration` y el nombre de equipo `mkdocs`. Todos los ejemplos se realizan dentro del directorio personal del usuario, sin modificar archivos del sistema ni necesitar privilegios de administrador.

## 1. Preparar el entorno de trabajo

### 1.1. Comprobar el directorio personal

Primero accedemos a nuestro directorio personal y comprobamos dónde estamos situados:

```bash
cd ~
pwd
```

El comando `cd ~` nos lleva al directorio personal del usuario actual. A continuación, `pwd` (*Print Working Directory*) muestra su ruta completa. En nuestro laboratorio obtenemos:

```text
/home/migration
```

![Comprobación del directorio personal del usuario migration](../../imagenes/archivos_linux/directPersonal.png)

*Figura 1. Acceso al directorio personal y comprobación de su ruta con `pwd`.*

### 1.2. Crear la carpeta principal del laboratorio

A continuación, creamos un directorio para reunir las prácticas del capítulo:

```bash
mkdir migration-lab
```

`mkdir` (*make directory*) crea un directorio con el nombre indicado. Si la operación se realiza correctamente, normalmente no muestra ningún mensaje.

Entramos en la nueva carpeta y comprobamos su ubicación y contenido:

```bash
cd migration-lab
pwd
ls -la
```

La ruta obtenida es `/home/migration/migration-lab`. Por su parte, `ls -la` muestra un listado detallado que incluye las entradas ocultas. Como todavía no hemos creado nada dentro, aparecen únicamente `.` (directorio actual) y `..` (directorio padre).

![Comprobación de la carpeta migration-lab recién creada](../../imagenes/archivos_linux/comprobacionCarpetaLaboratorio.png)

*Figura 2. Verificación de la ubicación y del contenido inicial de `migration-lab`.*

## 2. Crear varios directorios con `mkdir`

Imaginemos que Migration necesita separar la documentación administrativa, los recursos informáticos, los proyectos y las copias de seguridad. Podemos crear esas cuatro carpetas mediante una sola instrucción:

```bash
mkdir administracion informatica proyectos copias-seguridad
```

Los nombres se escriben separados por espacios. En este caso, `mkdir` crea **cuatro directorios diferentes** dentro de `migration-lab`.

Para comprobarlo, ejecutamos:

```bash
ls -l
```

![Listado de los cuatro directorios creados](../../imagenes/archivos_linux/listadoDirectorios.png)

*Figura 3. Directorios de los departamentos de Migration mostrados con `ls -l`.*

En la salida aparecen `administracion`, `copias-seguridad`, `informatica` y `proyectos`. La letra `d` al comienzo de sus permisos indica que son directorios; los demás datos informan, entre otras cosas, del propietario, grupo y fecha de modificación.

!!! tip "¿Qué ocurre si un directorio ya existe?"
    Si intentamos crear otra vez un directorio existente mediante `mkdir` sin opciones, el comando muestra un error. En el siguiente apartado veremos cómo `mkdir -p` permite trabajar con rutas que incluyen directorios ya creados.

## 3. Crear directorios anidados con `mkdir -p`

En el departamento de proyectos necesitamos una carpeta para la documentación de la migración a Linux correspondiente al año 2026.

Podríamos crear los subdirectorios uno por uno, pero la opción `-p` permite generar en una sola operación los **directorios intermedios que falten**:

```bash
mkdir -p proyectos/2026/migracion-linux/documentacion
```

En nuestro caso, `proyectos` ya existe. El comando crea dentro de él `2026`, `migracion-linux` y `documentacion`.

![Creación de directorios anidados mediante mkdir -p](../../imagenes/archivos_linux/directAnidadosProyectos.png)

*Figura 4. Creación de una estructura anidada con la opción `-p`.*

Comprobamos la estructura con:

```bash
ls -R proyectos
```

La opción `-R` muestra recursivamente el contenido de un directorio, incluidos sus subdirectorios.

![Resultado del listado recursivo de la carpeta proyectos](../../imagenes/archivos_linux/comprobacionEstructura.png)

*Figura 5. Comprobación de la estructura creada mediante `ls -R proyectos`.*

El resultado confirma que la ruta termina en `documentacion`, que todavía no contiene archivos. Además, si volvemos a ejecutar `mkdir -p` con esa misma ruta, no se producirá un error por el simple hecho de que los directorios ya existan.

## 4. Crear archivos vacíos con `touch`

Una vez organizadas las carpetas, crearemos varios archivos relacionados con el trabajo de Migration. Para ello utilizamos `touch`:

```bash
touch administracion/empleados.txt informatica/inventario.csv proyectos/2026/migracion-linux/documentacion/plan.md
```

Esta instrucción crea **tres archivos**, cada uno en su ubicación correspondiente:

| Archivo | Utilidad prevista |
| --- | --- |
| `administracion/empleados.txt` | Relación de empleados. |
| `informatica/inventario.csv` | Inventario de equipos informáticos. |
| `proyectos/2026/migracion-linux/documentacion/plan.md` | Plan de trabajo del proyecto de migración. |

Las extensiones `.txt`, `.csv` y `.md` nos ayudan a reconocer el tipo de información que almacenaremos, pero `touch` **no escribe contenido** en los archivos.

Lo comprobamos con:

```bash
ls -l administracion informatica proyectos/2026/migracion-linux/documentacion/
```

![Comprobación de los tres archivos vacíos creados en los departamentos](../../imagenes/archivos_linux/comprobarExistenciaArchVacios.png)

*Figura 6. Listado de los archivos creados, todos ellos con un tamaño inicial de 0 bytes.*

En la captura se observa que los tres archivos existen y tienen tamaño `0`. También aparecen con un guion (`-`) al comienzo del campo de permisos, que identifica un archivo ordinario, a diferencia de la `d` que vimos en los directorios.

## 5. Consultar y actualizar las marcas de tiempo con `stat`

`touch` no solo sirve para crear archivos vacíos. **Si un archivo ya existe, actualiza normalmente sus marcas de acceso y modificación sin cambiar su contenido.** Vamos a comprobarlo con `empleados.txt`.

### 5.1. Consultar la información inicial

Ejecutamos:

```bash
stat administracion/empleados.txt
```

El comando `stat` proporciona información detallada sobre un archivo: tamaño, permisos, propietario, grupo y distintas marcas de tiempo.

![Información inicial del archivo empleados.txt mediante stat](../../imagenes/archivos_linux/infoDetalladaStat.png)

*Figura 7. Información del archivo antes de volver a ejecutar `touch`.*

En nuestra captura inicial, el archivo ocupa **0 bytes** y las marcas de acceso, modificación, cambio y creación coinciden aproximadamente a las **13:46:31** del 30 de noviembre de 2026.

### 5.2. Actualizar las marcas temporales

Sin modificar el contenido, volvemos a ejecutar `touch` sobre el mismo archivo y consultamos de nuevo sus datos:

```bash
touch administracion/empleados.txt
stat administracion/empleados.txt
```

![Comparación de las marcas de tiempo tras ejecutar touch de nuevo](../../imagenes/archivos_linux/comprobacionInfoArchivoExistente.png)

*Figura 8. Actualización de las marcas de tiempo del archivo existente y comprobación con `stat`.*

Ahora observamos que las marcas de **acceso**, **modificación** y **cambio** muestran aproximadamente las **13:50:40**, mientras que la de **creación** continúa indicando las **13:46:31**. El tamaño permanece en **0 bytes**.

Para interpretar correctamente estos datos conviene distinguir los siguientes campos:

| Campo de `stat` | Qué representa |
| --- | --- |
| **Acceso** (*atime*) | Última marca de acceso registrada. Su actualización durante las lecturas depende de la configuración del sistema de archivos. |
| **Modificación** (*mtime*) | Última modificación del contenido o actualización explícita de esta marca. |
| **Cambio** (*ctime*) | Último cambio de estado del archivo, por ejemplo, en sus metadatos o marcas temporales. **No equivale a la fecha de creación**. |
| **Creación** (*birth time*) | Fecha de creación, cuando el sistema de archivos dispone de ese dato. |

!!! info "¿Qué demuestra esta comprobación?"
    Ejecutar `touch` sobre un archivo existente no significa que se haya añadido información. En nuestro ejemplo cambian determinadas marcas de tiempo, pero **el contenido sigue vacío** y la fecha de creación se mantiene.

## 6. Resultado de la práctica

Al terminar, disponemos de una estructura de trabajo que servirá de punto de partida para los siguientes apartados:

```text
migration-lab/
├── administracion/
│   └── empleados.txt
├── informatica/
│   └── inventario.csv
├── proyectos/
│   └── 2026/
│       └── migracion-linux/
│           └── documentacion/
│               └── plan.md
└── copias-seguridad/
```

Hemos utilizado `mkdir` y `mkdir -p` para crear directorios, `touch` para generar archivos vacíos y actualizar marcas temporales, y `pwd`, `ls` y `stat` para comprobar los resultados.

En el siguiente apartado, [**Consulta y edición de archivos**](consulta-edicion.md), empezaremos a introducir y leer información en los documentos que acabamos de preparar, sin necesidad de crear un entorno nuevo.