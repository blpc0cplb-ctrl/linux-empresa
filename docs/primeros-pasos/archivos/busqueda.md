# Búsqueda de archivos y contenido

En un entorno de trabajo es habitual necesitar un documento sin recordar dónde se guardó o localizar información concreta entre numerosos archivos. La terminal de Linux permite realizar ambas tareas de forma rápida, sin abrir uno por uno los documentos.

En este apartado utilizaremos **`find` para localizar archivos y directorios** y **`grep` para buscar texto dentro de ellos**. Los ejemplos proceden del laboratorio de **Migration**, creado en Debian GNU/Linux 13 durante los apartados anteriores.

| Herramienta | ¿Qué busca? | Ejemplo de necesidad |
| --- | --- | --- |
| `find` | Elementos del sistema de archivos según su nombre, tipo u otras propiedades. | Encontrar dónde está guardado un inventario. |
| `grep` | Líneas cuyo contenido coincide con un patrón de búsqueda. | Localizar el estado de un equipo en un inventario. |

## 1. Preparación del entorno

Trabajaremos desde la carpeta que contiene los documentos del laboratorio:

```bash
cd ~/migration-lab
pwd
```

La segunda instrucción debe mostrar `/home/migration/migration-lab`. En las siguientes prácticas, el punto (`.`) representará **este directorio actual**, y la búsqueda podrá recorrer sus subdirectorios.

!!! info "Los ejemplos no modifican los documentos"
    Los comandos `find` y `grep` que vamos a utilizar **consultan** archivos y directorios. No cambian su contenido. Además, aprovecharemos documentos ya creados: `inventario.csv`, `plan.md` e `incidencias.log`.

## 2. Localizar archivos y directorios con `find`

### 2.1. Buscar un archivo por su nombre

Supongamos que un empleado necesita localizar el inventario informático y no conoce su ubicación. Ejecutamos:

```bash
find . -name "inventario.csv"
```

La salida obtenida en Debian es:

```text
./informatica/inventario.csv
```

![Localización de inventario.csv con find por nombre](../../imagenes/archivos_linux/localizacionNombre.png)

*Figura 1. Búsqueda del inventario por su nombre desde el directorio del laboratorio.*

| Elemento | Función |
| --- | --- |
| `find` | Inicia la búsqueda de archivos o directorios. |
| `.` | Establece el directorio actual como punto de partida. |
| `-name` | Compara el nombre de cada elemento con el patrón indicado; distingue mayúsculas y minúsculas. |
| `"inventario.csv"` | Especifica el nombre que queremos encontrar. |

El resultado comienza por `./` porque es una **ruta relativa** al directorio desde el que hemos iniciado la búsqueda.

### 2.2. Buscar por extensión

Si no conocemos el nombre exacto de un documento, podemos buscar todos los archivos de un mismo formato. En Migration necesitamos localizar los inventarios CSV:

```bash
find . -type f -name "*.csv"
```

El resultado incluye los dos documentos del laboratorio:

```text
./informatica/inventario.csv
./proyectos/2026/migracion-linux/documentacion/inventario-revisado.csv
```

![Búsqueda por extensión de archivos CSV](../../imagenes/archivos_linux/localizacionExtension.png)

*Figura 2. Localización de los archivos CSV, incluido el inventario revisado que trasladamos anteriormente.*

En esta instrucción, **`-type f`** limita los resultados a archivos regulares; **`*.csv`** coincide con nombres que terminan en `.csv`. El asterisco (`*`) representa cualquier secuencia de caracteres, incluida una vacía.

!!! tip "¿Por qué escribimos `"*.csv"` entre comillas?"
    Las comillas impiden que Bash expanda el comodín antes de ejecutar el comando. Así es `find` quien interpreta el patrón y lo aplica en los directorios que está recorriendo.

### 2.3. Buscar únicamente directorios

También podemos buscar carpetas. Por ejemplo, para localizar el directorio llamado `documentacion`:

```bash
find . -type d -name "documentacion"
```

```text
./proyectos/2026/migracion-linux/documentacion
```

![Localización de un directorio con find](../../imagenes/archivos_linux/busquedaDirectorNombre.png)

*Figura 3. Búsqueda restringida a directorios mediante `-type d`.*

La opción **`-type d`** busca directorios, mientras que **`-type f`** busca archivos regulares. La copia del directorio no aparece porque la llamamos `documentacion-migracion`, que no coincide exactamente con el nombre solicitado.

Podemos aplicar el mismo procedimiento a los documentos Markdown:

```bash
find . -type f -name "*.md"
```

En nuestra práctica aparecieron `plan.md` y su copia, guardada dentro de `copias-seguridad/documentacion-migracion/`. El orden de los resultados puede variar.

??? example "Resumen de las búsquedas con `find`"
    | Necesidad | Comando |
    | --- | --- |
    | Localizar un nombre concreto | `find . -name "inventario.csv"` |
    | Localizar archivos CSV | `find . -type f -name "*.csv"` |
    | Localizar una carpeta | `find . -type d -name "documentacion"` |
    | Localizar documentos Markdown | `find . -type f -name "*.md"` |

## 3. Buscar texto dentro de archivos con `grep`

`find` nos ayuda a localizar un archivo, pero no nos dice qué información contiene. Para buscar líneas de texto dentro de él utilizamos **`grep`**.

### 3.1. Buscar un departamento en el inventario

Queremos identificar los equipos del departamento de Informática:

```bash
grep "Informatica" informatica/inventario.csv
```

```text
EQ002,Portatil,Informatica,Operativo
EQ004,Servidor,Informatica,En pruebas
EQ006,Portatil,Informatica,En mantenimiento
```

![Búsqueda del departamento Informática con grep](../../imagenes/archivos_linux/filtrarTextoGrep.png)

*Figura 4. `grep` muestra las líneas completas del inventario que contienen el texto buscado.*

La estructura es `grep "patrón" archivo`. El resultado **no se limita a la palabra encontrada**: se muestra cada línea que contiene una coincidencia. De esta manera podemos ver el identificador, el tipo de equipo y su estado.

Si necesitamos un equipo concreto, buscamos su identificador:

```bash
grep "EQ005" informatica/inventario.csv
```

La salida identifica a `EQ005` como una impresora de Administración cuyo estado es `Pendiente revision`.

### 3.2. Mostrar el número de línea con `-n`

Para conocer la ubicación de las coincidencias dentro del documento añadimos `-n`:

```bash
grep -n "Informatica" informatica/inventario.csv
```

En nuestra práctica obtuvimos:

```text
4:EQ002,Portatil,Informatica,Operativo
6:EQ004,Servidor,Informatica,En pruebas
8:EQ006,Portatil,Informatica,En mantenimiento
```

![Búsqueda con números de línea](../../imagenes/archivos_linux/buscarNumLinea.png)

*Figura 5. Identificación de las coincidencias en las líneas 4, 6 y 8 del inventario utilizado.*

El número que aparece antes de cada línea indica su posición en el archivo. **También se cuentan las líneas vacías**, por lo que debemos tomar como referencia los resultados reales de nuestro documento.

### 3.3. Ignorar las mayúsculas y minúsculas con `-i`

De forma predeterminada, `grep` distingue entre mayúsculas y minúsculas. Si buscamos `informatica` en minúsculas, no aparecen resultados porque en el inventario figura `Informatica`.

```bash
grep "informatica" informatica/inventario.csv
grep -i "informatica" informatica/inventario.csv
```

Con **`-i`** obtenemos los tres equipos del departamento, aunque el texto buscado no tenga la misma combinación de mayúsculas y minúsculas.

![Comparación de grep con y sin la opción -i](../../imagenes/archivos_linux/distincionMayusMinus.png)

*Figura 6. Comparación de una búsqueda sensible a mayúsculas y otra que las ignora.*

Las opciones también pueden combinarse:

```bash
grep -in "informatica" informatica/inventario.csv
```

Aquí `-i` ignora las diferencias entre mayúsculas y minúsculas y `-n` muestra los números de línea. El resultado corresponde nuevamente a las líneas **4, 6 y 8**.

## 4. Buscar en varios archivos y filtrar los resultados

### 4.1. Búsqueda recursiva con `grep -r`

El identificador `EQ005` aparece en varios documentos del laboratorio. Para buscarlo en todos los archivos de una carpeta y sus subdirectorios utilizamos `-r` (*recursive*):

```bash
grep -rn "EQ005" informatica
```

En nuestra práctica se encontraron dos referencias: una en `incidencias.log`, línea 2, y otra en `inventario.csv`, línea 7.

![Búsqueda recursiva en el departamento de Informática](../../imagenes/archivos_linux/busquedaRecursiva.png)

*Figura 7. Localización de un mismo equipo en el registro de incidencias y el inventario.*

Para ampliar la consulta a los documentos del proyecto, indicamos ambos directorios:

```bash
grep -rn "EQ005" informatica proyectos/2026/migracion-linux/documentacion
```

La salida incorpora una tercera coincidencia en `inventario-revisado.csv`. Esto muestra cómo una misma incidencia puede estar relacionada con varios documentos empresariales.

### 4.2. Limitar la búsqueda a archivos CSV

Si solo nos interesan los inventarios, podemos excluir los demás formatos mediante `--include`:

```bash
grep -rn --include="*.csv" "EQ005" .
```

![Búsqueda recursiva limitada a archivos CSV](../../imagenes/archivos_linux/LimitacionBusqueda.png)

*Figura 8. El filtro por extensión devuelve los dos inventarios, pero no el registro `incidencias.log`.*

En este ejemplo, `--include="*.csv"` selecciona los archivos cuyo nombre termina en `.csv` durante la búsqueda recursiva. El resultado contiene dos coincidencias porque consultamos el inventario original y su versión revisada.

### 4.3. Mostrar solamente los archivos que contienen coincidencias

Cuando queremos conocer **qué documentos** contienen el texto, sin mostrar sus líneas, utilizamos `-l`:

```bash
grep -rl --include="*.csv" "EQ005" .
```

```text
./informatica/inventario.csv
./proyectos/2026/migracion-linux/documentacion/inventario-revisado.csv
```

![Localización de los archivos con coincidencias](../../imagenes/archivos_linux/busquedaArchCoincidentes.png)

*Figura 9. `grep -l` devuelve una sola vez la ruta de cada documento donde se ha encontrado el equipo.*

| Opción | Función |
| --- | --- |
| `-r` | Recorre directorios y subdirectorios. |
| `-n` | Añade el número de línea a cada resultado. |
| `-i` | Ignora mayúsculas y minúsculas. |
| `-l` | Muestra las rutas de los archivos con coincidencias, en lugar de las líneas. |
| `--include="*.csv"` | Limita los archivos examinados a los nombres que terminan en `.csv`. |

!!! note "Interpretar correctamente los resultados"
    Encontrar dos coincidencias en `inventario.csv` e `inventario-revisado.csv` **no significa necesariamente que haya dos equipos distintos**. En nuestro laboratorio se trata del mismo registro, presente en dos versiones del inventario.

## 5. Caso práctico: consulta de información en Migration

El departamento de Informática debe revisar algunas incidencias y consultar el plan de migración antes de continuar con el trabajo. Utilizaremos los archivos que ya hemos creado, sin realizar modificaciones.

### 5.1. Localizar el registro de incidencias

```bash
find . -type f -name "*.log"
```

El comando identifica `./informatica/incidencias.log`, el registro que utilizamos durante la práctica de monitorización con `tail -f`.

### 5.2. Consultar los avisos registrados

```bash
grep -rn "AVISO" informatica/
```

![Consulta de los avisos registrados](../../imagenes/archivos_linux/consultaAvisosRegistrados.png)

*Figura 10. El aviso del equipo `EQ005` aparece en la línea 2 de `incidencias.log`.*

Esta consulta permite localizar el aviso sin tener que abrir y leer todo el registro. En un entorno real, también podríamos aplicar filtros a otros términos, según la información que se necesitase investigar.

### 5.3. Identificar equipos en mantenimiento

```bash
grep -rn --include="*.csv" "En mantenimiento" .
```

![Localización de equipos en mantenimiento en los CSV](../../imagenes/archivos_linux/equiposMantenimiento.png)

*Figura 11. El equipo `EQ006` aparece en la línea 8 de los dos inventarios disponibles.*

Las dos líneas pertenecen al **mismo portátil de Informática**, registrado en el archivo original y en su copia revisada.

### 5.4. Consultar las referencias a Debian en el plan

```bash
grep -n "Debian" proyectos/2026/migracion-linux/documentacion/plan.md
```

![Búsqueda de referencias a Debian en el plan del proyecto](../../imagenes/archivos_linux/planifProyecto.png)

*Figura 12. Búsqueda de las tareas que mencionan Debian en las líneas 9 y 18 del plan de migración.*

La primera referencia corresponde a la preparación de equipos de prueba con Debian; la segunda, a la instalación del sistema operativo. El resultado nos permite localizar tareas relevantes sin revisar manualmente todo `plan.md`.

## 6. Resumen y aplicación práctica

| Si necesitamos… | Podemos utilizar… |
| --- | --- |
| Saber dónde se encuentra un documento | `find . -name "nombre"` |
| Localizar archivos de un formato | `find . -type f -name "*.csv"` |
| Encontrar carpetas concretas | `find . -type d -name "documentacion"` |
| Consultar líneas que contienen una palabra | `grep "texto" archivo` |
| Conocer el número de línea de una coincidencia | `grep -n "texto" archivo` |
| Buscar sin distinguir mayúsculas y minúsculas | `grep -i "texto" archivo` |
| Buscar dentro de varios directorios | `grep -rn "texto" directorio` |
| Conocer qué archivos contienen un dato | `grep -rl "texto" directorio` |

En estas prácticas hemos comprobado que **localizar un archivo** y **localizar información dentro de él** son problemas diferentes, aunque relacionados. `find` y `grep` permiten resolverlos de manera complementaria, algo especialmente útil cuando aumenta el número de documentos y registros de una organización.

**Continuación:** [Eliminación de archivos y directorios](eliminacion.md).