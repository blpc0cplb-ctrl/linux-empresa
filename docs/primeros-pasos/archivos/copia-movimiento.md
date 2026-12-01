# Copia, movimiento y renombrado de archivos y directorios

En los apartados anteriores creamos la estructura de trabajo de **Migration** y aprendimos a introducir y consultar información en nuestros documentos. Ahora vamos a **copiar archivos y carpetas, cambiar nombres y trasladar documentos entre directorios**, comprobando en cada caso qué ocurre con el original.

Estas operaciones son habituales en una empresa: permiten preparar versiones de trabajo, reorganizar documentación y conservar duplicados antes de introducir cambios. Para comprenderlas utilizaremos los archivos que ya existen en el laboratorio, sin empezar de cero.

!!! info "Entorno de prácticas"
    Trabajamos en **Debian GNU/Linux 13**, con el usuario `migration`, dentro de `/home/migration/migration-lab`. Los documentos y los datos de personal e inventario son **ficticios**. Partimos de `administracion/empleados.txt`, `informatica/inventario.csv` y `proyectos/2026/migracion-linux/documentacion/plan.md`, preparados en las prácticas anteriores.

## 1. Preparar el entorno y distinguir las operaciones

Antes de comenzar, accedemos a la carpeta principal del laboratorio:

```bash
cd ~/migration-lab
```

Aunque **copiar**, **mover** y **renombrar** pueden parecer operaciones similares, sus resultados son diferentes:

| Operación | Comando principal | ¿Qué ocurre con el archivo original? |
| --- | --- | --- |
| Copiar | `cp` | Permanece en su ubicación y se genera otro archivo. |
| Copiar un directorio | `cp -r` | Permanece el directorio original y se copia su contenido. |
| Renombrar | `mv` | El archivo sigue existiendo, pero con otro nombre. |
| Mover | `mv` | El archivo pasa a la ubicación de destino y deja de estar en la anterior. |

!!! tip "Cómo leer los ejemplos"
    Ejecutamos los comandos **desde `~/migration-lab`**, salvo que se indique lo contrario. Las rutas que empiezan por `administracion/`, `informatica/` o `copias-seguridad/` son **relativas** a ese directorio.

## 2. Copiar un archivo con `cp`

### 2.1. Crear una copia del registro de personal

Imaginemos que necesitamos conservar un duplicado del registro de empleados de Migration. Utilizamos el comando `cp` (*copy*):

```bash
cp administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

![Copia del registro de personal mediante cp](../../imagenes/archivos_linux/copiaArchivo.png)

*Figura 1. Creación de `empleados-respaldo.txt` a partir del documento de administración.*

Su estructura básica es `cp origen destino`:

- **`administracion/empleados.txt`:** archivo de origen que queremos copiar.
- **`copias-seguridad/empleados-respaldo.txt`:** ubicación y nombre de la copia que se creará.

En este caso, la copia recibe un **nombre diferente** del original. El comando termina sin mostrar ningún mensaje, algo habitual cuando se ejecuta correctamente.

### 2.2. Comprobar la existencia y el contenido

Para consultar ambos archivos ejecutamos:

```bash
ls -l administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

![Listado del archivo de origen y su copia](../../imagenes/archivos_linux/comprobacionArchivoYCopia.png)

*Figura 2. Comprobación de que el original y la copia existen y ocupan 443 bytes.*

En nuestro resultado, los dos archivos tienen **443 bytes**, pero muestran horas de modificación diferentes: **16:07** para el original y **16:47** para la copia. Esto se debe a que `cp`, por defecto, no conserva necesariamente las marcas temporales del archivo de origen.

Que ambos tengan el mismo tamaño es una buena señal, pero no demuestra por sí solo que su contenido sea idéntico. Para compararlo utilizamos `diff`:

```bash
diff administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

![Comparación del contenido original y copiado mediante diff](../../imagenes/archivos_linux/comparacionContenidoCopiaArchivo.png)

*Figura 3. `diff` no muestra diferencias entre `empleados.txt` y `empleados-respaldo.txt`.*

**`diff` compara el contenido de los archivos de texto**. Si son iguales, no muestra diferencias y vuelve al indicador de la terminal. Si encuentra cambios, muestra las líneas distintas. Esta comprobación se refiere al **contenido**, no a que tengan los mismos permisos o fechas.

!!! warning "Una copia en el mismo disco no es una estrategia completa de respaldo"
    En este laboratorio utilizamos `copias-seguridad/` para practicar. Sin embargo, tanto los originales como sus copias siguen dentro del mismo disco virtual. Una avería o pérdida de ese disco podría afectar a ambos. Una política real de copias de seguridad requiere también almacenamiento independiente y procedimientos de recuperación.

## 3. Copiar un directorio completo con `cp -r`

### 3.1. Copia recursiva de la documentación

Cuando necesitamos copiar una carpeta con su contenido, utilizamos la opción **`-r` (recursiva)**. Vamos a duplicar el directorio que contiene el plan de migración:

```bash
cp -r proyectos/2026/migracion-linux/documentacion copias-seguridad/documentacion-migracion
```

![Copia recursiva del directorio de documentación](../../imagenes/archivos_linux/copiaRecursivaDocumentacion.png)

*Figura 4. Copia de la carpeta `documentacion` dentro de `copias-seguridad`.*

La opción `-r` permite recorrer el directorio de origen y copiar los archivos y subdirectorios que contiene. Como `documentacion-migracion` no existía previamente, se crea con ese nombre en la ruta indicada.

### 3.2. Verificar la estructura copiada

Para comprobar el resultado, utilizamos `ls -R`, que muestra el contenido de los directorios de forma recursiva:

```bash
ls -R copias-seguridad
```

![Estructura del directorio de copias de seguridad](../../imagenes/archivos_linux/comprobacionResultadoCopiaSeg.png)

*Figura 5. El directorio `copias-seguridad` contiene el respaldo del personal y la carpeta de documentación, dentro de la cual aparece `plan.md`.*

La copia queda organizada de esta manera:

```text
copias-seguridad/
├── empleados-respaldo.txt
└── documentacion-migracion/
    └── plan.md
```

Además, comprobamos el contenido de los dos documentos `plan.md` mediante:

```bash
diff proyectos/2026/migracion-linux/documentacion/plan.md copias-seguridad/documentacion-migracion/plan.md
```

Como no se muestran diferencias, verificamos que el documento copiado contiene el mismo texto que el original.

!!! info "¿Cuándo necesitamos `-r`?"
    Para copiar **un archivo** basta con `cp`. Para copiar **un directorio y todo lo que contiene**, utilizamos `cp -r`. La opción afecta a la forma de recorrer el origen; no significa que se cree automáticamente una copia de seguridad fuera del disco actual.

## 4. Evitar sobrescrituras con `cp -i`

### 4.1. Solicitar confirmación antes de reemplazar

En las prácticas anteriores ya creamos `empleados-respaldo.txt`. ¿Qué ocurre si intentamos copiar de nuevo el archivo original sobre ese mismo destino?

Para controlar la operación, utilizamos la opción **`-i` (*interactive*)**:

```bash
cp -i administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

Como el archivo de destino ya existe, Debian solicita confirmación para sobrescribirlo. En nuestra práctica respondimos **`n`** para cancelar el reemplazo.

![Cancelación de una sobrescritura mediante cp interactivo](../../imagenes/archivos_linux/copiaInteractiva.png)

*Figura 6. `cp -i` pregunta si deseamos sobrescribir el respaldo y la respuesta `n` rechaza la operación.*

A continuación, comprobamos nuevamente la igualdad del contenido mediante `diff`. No aparecen diferencias, aunque **esta comprobación por sí sola no demostraría que no se sobrescribió**, puesto que los archivos ya eran idénticos antes del intento.

### 4.2. Verificar que la copia no se modificó

Por eso también consultamos las marcas de modificación:

```bash
ls -l administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

![Comprobación de las fechas tras rechazar la sobrescritura](../../imagenes/archivos_linux/confirmacionModificacionCopiaInteract.png)

*Figura 7. El respaldo conserva su hora de modificación anterior tras responder `n`.*

En la captura, `empleados-respaldo.txt` mantiene las **16:47** como hora de modificación. La confirmación negativa ha evitado reemplazarlo.

!!! tip "Uso de `cp -i`"
    `cp -i` pide confirmación **si el destino ya existe**. No impide todas las pérdidas de información: si respondemos afirmativamente, la sobrescritura se realizará. Por eso conviene revisar siempre el origen, el destino y el nombre del archivo.

## 5. Renombrar y mover archivos con `mv`

El comando `mv` (*move*) sirve tanto para **cambiar el nombre** de un archivo como para **trasladarlo a otro directorio**. Vamos a comprobar ambas posibilidades con el inventario informático.

### 5.1. Preparar una copia de trabajo

Para conservar intacto el inventario original, creamos primero un borrador:

```bash
cp informatica/inventario.csv informatica/inventario-borrador.csv
ls -l informatica
```

![Preparación y comprobación de la copia del inventario](../../imagenes/archivos_linux/copiaTrabajoyComprobacion.png)

*Figura 8. `informatica` contiene el inventario original, el borrador y el registro de incidencias.*

En nuestra práctica, tanto `inventario.csv` como `inventario-borrador.csv` ocupan **283 bytes**. El original permanecerá sin cambios durante las siguientes operaciones.

### 5.2. Renombrar un archivo

Imaginemos que hemos terminado la preparación del borrador y queremos identificarlo como inventario revisado. Ejecutamos:

```bash
mv informatica/inventario-borrador.csv informatica/inventario-revisado.csv
```

![Renombrado de inventario-borrador.csv con mv](../../imagenes/archivos_linux/renombrarArchivo.png)

*Figura 9. Renombrado del borrador sin trasladarlo a otro directorio.*

El archivo deja de llamarse `inventario-borrador.csv` y pasa a llamarse `inventario-revisado.csv`. **No se genera una segunda copia:** cambia el nombre con el que accedemos a ese archivo.

Comprobamos el contenido respecto al original:

```bash
diff informatica/inventario.csv informatica/inventario-revisado.csv
```

Al no aparecer diferencias, verificamos que el cambio de nombre no ha alterado el texto del inventario.

### 5.3. Mover el archivo a otro directorio

Ahora trasladamos el inventario revisado a la carpeta de documentación del proyecto:

```bash
mv informatica/inventario-revisado.csv proyectos/2026/migracion-linux/documentacion/
```

![Movimiento del inventario revisado a documentación](../../imagenes/archivos_linux/moverArchivo.png)

*Figura 10. Traslado de `inventario-revisado.csv` desde `informatica` al directorio de documentación.*

El destino termina en `/` porque estamos indicando **un directorio existente**. El archivo conserva el nombre `inventario-revisado.csv`, pero cambia de ubicación.

Para comprobarlo, consultamos el directorio de origen y comparamos el archivo movido con el inventario original:

```bash
ls -l informatica
diff informatica/inventario.csv proyectos/2026/migracion-linux/documentacion/inventario-revisado.csv
```

![Comprobación de la ubicación y el contenido del archivo movido](../../imagenes/archivos_linux/comprobacionMovimiento.png)

*Figura 11. El archivo revisado ya no aparece en `informatica`, mientras que `diff` confirma que se encuentra en su nueva ubicación con el mismo contenido.*

Así distinguimos las dos posibilidades de `mv`:

- Si indicamos **otra ruta con otro nombre**, podemos renombrar el archivo.
- Si indicamos **un directorio existente**, movemos el archivo a esa ubicación conservando su nombre.

!!! info "¿El movimiento cambia la fecha del archivo?"
    En nuestras capturas, el inventario revisado conserva su marca de modificación de las **17:09**. En un movimiento dentro del mismo sistema de archivos, `mv` normalmente cambia la ubicación o el nombre sin modificar el contenido. Si se mueve entre sistemas de archivos distintos, puede ser necesario copiarlo y eliminar después el origen.

## 6. Evitar sobrescrituras con `mv -i`

### 6.1. Preparar un archivo temporal

Igual que con `cp`, un movimiento puede reemplazar un archivo de destino existente. Para demostrar cómo prevenirlo, creamos una copia temporal:

```bash
cp administracion/empleados.txt informatica/empleados-temporal.txt
```

Después intentamos moverla sobre un respaldo que ya existe, utilizando la opción **`-i`**:

```bash
mv -i informatica/empleados-temporal.txt copias-seguridad/empleados-respaldo.txt
```

Al aparecer la pregunta de confirmación, respondimos **`n`**.

![Rechazo de sobrescritura al utilizar mv interactivo](../../imagenes/archivos_linux/rechazoSobreescritura.png)

*Figura 12. `mv -i` solicita confirmación y la respuesta negativa cancela el movimiento.*

### 6.2. Comprobar que ambos archivos permanecen

Consultamos la existencia de los archivos y comparamos su contenido:

```bash
ls -l informatica/empleados-temporal.txt copias-seguridad/empleados-respaldo.txt
diff informatica/empleados-temporal.txt copias-seguridad/empleados-respaldo.txt
```

![Comprobación posterior al rechazo del movimiento](../../imagenes/archivos_linux/comprobacionArchivossinReemplazo.png)

*Figura 13. Ambos archivos siguen existiendo y tienen el mismo contenido, sin haber reemplazado el respaldo.*

El resultado muestra que **los dos archivos conservan sus 443 bytes** y que el respaldo mantiene su hora de modificación anterior. El archivo temporal también continúa en `informatica`: no se ha trasladado porque rechazamos la operación.

Para terminar, eliminamos únicamente ese archivo de prueba:

```bash
rm informatica/empleados-temporal.txt
```

`rm` no muestra ningún mensaje cuando finaliza normalmente. Aquí lo utilizamos solo para **limpiar el laboratorio**; estudiaremos el borrado de archivos y directorios, y sus precauciones, en el apartado de [**Eliminación de archivos y directorios**](eliminacion.md).

!!! warning "Precaución al sobrescribir"
    Tanto `cp` como `mv` pueden sustituir archivos de destino existentes. Las opciones `cp -i` y `mv -i` permiten solicitar confirmación en ese caso, pero siempre debemos comprobar cuidadosamente las rutas antes de responder.

## 7. Resultado de las prácticas

Después de las operaciones, los archivos utilizados en este apartado quedan organizados de la siguiente manera:

```text
migration-lab/
├── administracion/
│   └── empleados.txt
├── informatica/
│   ├── incidencias.log
│   └── inventario.csv
├── proyectos/
│   └── 2026/
│       └── migracion-linux/
│           └── documentacion/
│               ├── inventario-revisado.csv
│               └── plan.md
└── copias-seguridad/
    ├── documentacion-migracion/
    │   └── plan.md
    └── empleados-respaldo.txt
```

| Comando | Función practicada | Precaución principal |
| --- | --- | --- |
| `cp origen destino` | Duplicar un archivo. | Puede sobrescribir un destino existente. |
| `cp -r origen destino` | Copiar un directorio y su contenido. | Revisar dónde quedará la carpeta copiada. |
| `cp -i origen destino` | Copiar solicitando confirmación si existe el destino. | Leer la pregunta antes de responder. |
| `mv origen destino` | Renombrar o mover un archivo o directorio. | No conserva necesariamente el elemento en su ruta anterior. |
| `mv -i origen destino` | Mover solicitando confirmación si existe el destino. | Rechazar si no queremos reemplazarlo. |
| `diff archivo1 archivo2` | Comparar el contenido de dos archivos de texto. | No compara todos sus metadatos. |

Hemos practicado las operaciones con documentos reales de nuestro **laboratorio ficticio**, conservando los originales y comprobando los resultados en cada fase. En el siguiente apartado, [**Búsqueda de archivos y contenido**](busqueda.md), aprenderemos a localizar estos documentos y encontrar información dentro de ellos.