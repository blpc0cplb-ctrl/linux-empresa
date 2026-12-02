# Eliminación de archivos y directorios

Durante el trabajo diario de **Migration** podemos necesitar retirar borradores, archivos temporales o carpetas que ya no se utilizan. Desde la terminal de Linux es posible realizar estas operaciones con rapidez, pero también es importante comprender **qué elimina cada comando y cómo comprobar el resultado**.

En este apartado practicaremos con archivos creados expresamente para su eliminación. De esta manera, aprenderemos a utilizar `rm`, `rmdir` y sus opciones sin poner en riesgo el inventario, el registro de empleados ni la documentación de la empresa.

!!! info "Entorno de prácticas"
    Continuamos en **Debian GNU/Linux 13**, con el usuario `migration`, dentro de `/home/migration/migration-lab`. Los documentos empresariales son ficticios. Todas las rutas de los ejemplos son **relativas a `~/migration-lab`**, salvo indicación contraria; no es necesario utilizar `sudo`.

!!! warning "Antes de eliminar, comprueba la ruta"
    El comando `rm` no envía normalmente los archivos a la papelera del escritorio. Su eliminación no se puede deshacer desde la terminal con un simple comando. Por eso, antes de borrar, conviene identificar el directorio actual mediante `pwd` y revisar el contenido de la ruta con `ls`.

## 1. Preparar un entorno de eliminación seguro

### 1.1. Crear las carpetas y los archivos de prueba

Primero nos situamos en el laboratorio:

```bash
cd ~/migration-lab
pwd
```

La ruta de trabajo debe ser `/home/migration/migration-lab`. Ahora creamos una estructura independiente de los documentos que queremos conservar:

```bash
mkdir -p pruebas-eliminacion/vacia pruebas-eliminacion/documentos/antiguos
```

La opción `-p` de `mkdir`, estudiada en el apartado de [creación de archivos y directorios](creacion.md), permite generar los directorios intermedios que falten. Después creamos tres archivos vacíos:

```bash
touch pruebas-eliminacion/nota-temporal.txt \
      pruebas-eliminacion/documentos/informe-prueba.txt \
      pruebas-eliminacion/documentos/antiguos/registro-antiguo.log
```

Comprobamos la estructura con `ls -R`:

```bash
ls -R pruebas-eliminacion
```

![Estructura inicial de las carpetas y archivos de prueba](../../imagenes/archivos_linux/eliminacion/comprobacionEstructura.png)

*Figura 1. Estructura inicial del directorio `pruebas-eliminacion`, con una carpeta vacía y otra que contiene archivos y subdirectorios.*

La distribución de partida es la siguiente:

```text
pruebas-eliminacion/
├── nota-temporal.txt
├── vacia/
└── documentos/
    ├── informe-prueba.txt
    └── antiguos/
        └── registro-antiguo.log
```

Esta carpeta servirá para observar las diferencias entre borrar **un archivo**, **un directorio vacío** y **un directorio con contenido**.

## 2. Eliminar un archivo con `rm`

### 2.1. Borrar un archivo temporal

Supongamos que la nota temporal ya no es necesaria. La eliminamos con `rm` (*remove*):

```bash
rm pruebas-eliminacion/nota-temporal.txt
```

![Eliminación de nota-temporal.txt mediante rm](../../imagenes/archivos_linux/eliminacion/eliminarArchivo.png)

*Figura 2. Ejecución de `rm` para eliminar únicamente `nota-temporal.txt`.*

La estructura básica es **`rm ruta_del_archivo`**. En este ejemplo, la ruta identifica un archivo concreto dentro del directorio de pruebas. Si el comando se ejecuta correctamente, normalmente vuelve al indicador de la terminal **sin mostrar un mensaje**.

### 2.2. Confirmar que el archivo ya no existe

Consultamos el contenido del directorio y, después, intentamos localizar expresamente el archivo eliminado:

```bash
ls -l pruebas-eliminacion
ls pruebas-eliminacion/nota-temporal.txt
```

![Comprobación de que la nota temporal ya no existe](../../imagenes/archivos_linux/eliminacion/comprobarEliminacion.png)

*Figura 3. En el listado permanecen los directorios; el segundo `ls` indica que `nota-temporal.txt` ya no existe.*

El mensaje «No existe el fichero o el directorio» aparece porque hemos intentado consultar un elemento que acabamos de borrar. **En este contexto, es el resultado esperado**, no un fallo de la práctica.

## 3. Eliminar directorios vacíos con `rmdir`

### 3.1. Borrar una carpeta sin contenido

Para eliminar el directorio `vacia`, que no contiene ningún archivo, utilizamos `rmdir` (*remove directory*):

```bash
rmdir pruebas-eliminacion/vacia
ls -l pruebas-eliminacion
```

![Comprobación de la eliminación del directorio vacío](../../imagenes/archivos_linux/eliminacion/comprobarEliminDirect.png)

*Figura 4. Tras ejecutar `rmdir`, únicamente permanece la carpeta `documentos` dentro de `pruebas-eliminacion`.*

A diferencia de `rm` aplicado a un archivo, `rmdir` está pensado para **eliminar directorios que se encuentran vacíos**.

### 3.2. ¿Qué ocurre si el directorio contiene archivos?

Intentamos ahora eliminar `documentos`, que todavía contiene `informe-prueba.txt` y el subdirectorio `antiguos`:

```bash
rmdir pruebas-eliminacion/documentos
```

![Error al intentar eliminar un directorio con contenido mediante rmdir](../../imagenes/archivos_linux/eliminacion/intentoEliminDirectorioNoVacio.png)

*Figura 5. `rmdir` rechaza la operación e informa de que el directorio no está vacío.*

Esto demuestra que `rmdir` **no borra automáticamente el contenido de una carpeta**. Si queremos eliminar un directorio con archivos, necesitaremos otra operación, que veremos más adelante.

!!! tip "Elegir entre `rm` y `rmdir`"
    Para un **archivo**, utilizamos `rm`. Para un **directorio vacío**, podemos utilizar `rmdir`. El hecho de que `rmdir` rechace los directorios con contenido nos permite detectar que aún hay elementos dentro antes de eliminarlos.

## 4. Confirmar o rechazar una eliminación con `rm -i`

### 4.1. Crear un archivo descartable

En un entorno de trabajo conviene evitar eliminaciones accidentales. Para practicar una confirmación interactiva, creamos un archivo vacío:

```bash
touch pruebas-eliminacion/documento-descartable.txt
ls -l pruebas-eliminacion
```

En nuestra captura, `documento-descartable.txt` aparece con **0 bytes** junto al directorio `documentos`.

### 4.2. Rechazar la eliminación

La opción **`-i` (*interactive*)** pide confirmación antes de cada archivo que `rm` vaya a eliminar. Ejecutamos:

```bash
rm -i pruebas-eliminacion/documento-descartable.txt
```

Cuando aparece la pregunta, respondemos **`n`** para no borrar el archivo.

![Rechazo de la eliminación mediante rm -i](../../imagenes/archivos_linux/eliminacion/intentoElimArchTemporal.png)

*Figura 6. El sistema solicita confirmación y la respuesta `n` cancela la eliminación.*

Comprobamos que sigue existiendo:

```bash
ls -l pruebas-eliminacion/documento-descartable.txt
```

![Comprobación de que el archivo sigue existiendo tras rechazar rm -i](../../imagenes/archivos_linux/eliminacion/comprobacionArchTemporalTrasIntento.png)

*Figura 7. El archivo temporal permanece en su ubicación después de rechazar el borrado.*

### 4.3. Aceptar la eliminación

Repetimos el comando, pero esta vez respondemos **`s`** cuando se solicita confirmación:

```bash
rm -i pruebas-eliminacion/documento-descartable.txt
```

![Confirmación positiva de eliminación con rm -i](../../imagenes/archivos_linux/eliminacion/eliminacionArchTemporal.png)

*Figura 8. La respuesta `s` autoriza la eliminación del archivo descartable.*

Para verificarla, ejecutamos:

```bash
ls pruebas-eliminacion/documento-descartable.txt
```

El resultado indica que el archivo ya no existe. Hemos comprobado así los **dos comportamientos** de `rm -i`: la respuesta negativa conserva el archivo, mientras que la afirmativa permite borrarlo.

!!! note "Las confirmaciones dependen del idioma del sistema"
    En nuestro Debian aparecen las respuestas `(s/n)` porque la consulta se presenta en español. En otros entornos puede aparecer `(y/n)` (*yes/no*). Lo importante es **leer la pregunta antes de responder**, sin asumir que todos los sistemas emplean las mismas letras.

## 5. Eliminar un directorio con contenido mediante `rm -r`

### 5.1. Revisar la carpeta antes de eliminarla

Hasta ahora conservamos `pruebas-eliminacion/documentos/antiguos`, con el archivo `registro-antiguo.log`. Consultamos su contenido:

```bash
ls -R pruebas-eliminacion/documentos/antiguos
```

![Contenido del directorio antiguos antes de eliminarlo](../../imagenes/archivos_linux/eliminacion/consultaContenidoCarpeta.png)

*Figura 9. Antes de borrar la carpeta `antiguos`, comprobamos que contiene el archivo de prueba `registro-antiguo.log`.*

### 5.2. Realizar la eliminación recursiva

La opción **`-r` (*recursive*)** permite eliminar un directorio, sus archivos y sus subdirectorios:

```bash
rm -r pruebas-eliminacion/documentos/antiguos
```

![Eliminación recursiva de antiguos mediante rm -r](../../imagenes/archivos_linux/eliminacion/eliminacionRecursiva.png)

*Figura 10. Eliminación del directorio `antiguos` junto con su archivo de registro.*

Comprobamos qué elementos permanecen:

```bash
ls -R pruebas-eliminacion/documentos
```

![Comprobación del contenido conservado tras rm -r](../../imagenes/archivos_linux/eliminacion/comprobacionEliminRecursiva.png)

*Figura 11. `documentos` sigue existiendo y conserva `informe-prueba.txt`, mientras que `antiguos` ya no aparece.*

La ruta indicada es decisiva: eliminamos **únicamente `antiguos` y su contenido**, no el directorio superior `documentos`.

!!! danger "Atención a las eliminaciones recursivas"
    `rm -r` puede eliminar una carpeta completa y todos sus elementos **sin pedir confirmación por cada archivo**. La variante `rm -rf` añade además la opción de forzar la operación y suprimir determinadas preguntas o errores, por lo que **no la utilizamos en estas prácticas**. Antes de cualquier eliminación recursiva, comprueba con `pwd` dónde estás y revisa con `ls -R` la ruta que vas a borrar.

## 6. Eliminación recursiva interactiva con `rm -ri`

### 6.1. Preparar una estructura con subdirectorios

Para observar la diferencia entre borrar directamente y confirmar cada operación, creamos otra carpeta de pruebas:

```bash
mkdir -p pruebas-eliminacion/revision-interactiva/informes

touch pruebas-eliminacion/revision-interactiva/borrador.txt \
      pruebas-eliminacion/revision-interactiva/informes/informe-antiguo.txt
```

La comprobamos:

```bash
ls -R pruebas-eliminacion/revision-interactiva
```

![Estructura de prueba preparada para rm -ri](../../imagenes/archivos_linux/eliminacion/comprobacionEstructRepresentativa.png)

*Figura 12. `revision-interactiva` contiene un borrador y un subdirectorio `informes` con otro archivo.*

### 6.2. Confirmar el borrado paso a paso

Ejecutamos:

```bash
rm -ri pruebas-eliminacion/revision-interactiva
```

Al combinar **`-r`** y **`-i`**, solicitamos una eliminación recursiva con confirmaciones. Debian pregunta si puede acceder a cada directorio, borrar los archivos y finalmente eliminar los directorios vacíos. En esta práctica, tras revisar que todas las rutas pertenecen al entorno de pruebas, respondimos **`s` a las seis preguntas**.

![Preguntas de confirmación durante la eliminación con rm -ri](../../imagenes/archivos_linux/eliminacion/eliminacionInteractiva.png)

*Figura 13. Se confirma el acceso a los directorios, la eliminación de los dos archivos y la eliminación final de las dos carpetas.*

Las confirmaciones permiten revisar cada paso, aunque **no sustituyen la comprobación previa de las rutas**: aceptar una eliminación incorrecta también puede provocar la pérdida de archivos.

### 6.3. Verificar qué se ha eliminado y qué se conserva

Comprobamos el directorio principal y el archivo que debía quedar fuera del borrado:

```bash
ls -l pruebas-eliminacion
ls -l pruebas-eliminacion/documentos
```

![Comprobación posterior a la eliminación interactiva](../../imagenes/archivos_linux/eliminacion/comprobacionEliminacionInteractiva.png)

*Figura 14. `revision-interactiva` ha desaparecido, mientras que `documentos/informe-prueba.txt` permanece intacto.*

## 7. Comprobación final del laboratorio Migration

Antes de cerrar el capítulo, comprobamos que los archivos empresariales que utilizamos en las prácticas anteriores siguen disponibles:

```bash
ls -l administracion/empleados.txt
ls -l informatica/inventario.csv
ls -l proyectos/2026/migracion-linux/documentacion
ls -R pruebas-eliminacion
find pruebas-eliminacion
```

![Verificación final de los archivos empresariales y del directorio de pruebas](../../imagenes/archivos_linux/eliminacion/comprobacionesFinales.png)

*Figura 15. Los documentos de Migration se conservan; dentro de `pruebas-eliminacion` solo permanece `documentos/informe-prueba.txt`.*

En nuestras capturas finales se observa que:

- `administracion/empleados.txt` continúa existiendo con **443 bytes**.
- `informatica/inventario.csv` conserva sus **283 bytes**.
- La carpeta del proyecto contiene `plan.md` e `inventario-revisado.csv`.
- En el directorio de pruebas solo quedan `documentos/` e `informe-prueba.txt`.

La estructura final del área de eliminación es:

```text
pruebas-eliminacion/
└── documentos/
    └── informe-prueba.txt
```

No hemos eliminado archivos empresariales: las operaciones se han limitado a los elementos temporales creados para este capítulo.

## 8. Resumen de comandos y recomendaciones

| Comando | Función | Precaución principal |
| --- | --- | --- |
| `rm archivo` | Elimina un archivo. | Comprobar que la ruta identifica el archivo correcto. |
| `rm -i archivo` | Solicita confirmación antes de eliminar. | Leer la pregunta y responder conscientemente. |
| `rmdir directorio` | Elimina un directorio vacío. | No funciona si quedan archivos o subdirectorios. |
| `rm -r directorio` | Elimina recursivamente un directorio y su contenido. | Revisar previamente el alcance de la ruta. |
| `rm -ri directorio` | Combina eliminación recursiva y confirmaciones. | Confirmar cada operación no elimina el riesgo de error. |
| `ls -R directorio` | Muestra la estructura de carpetas y archivos. | Utilizarlo para inspeccionar antes y después de borrar. |

!!! tip "Buenas prácticas en una empresa"
    Antes de borrar documentación compartida, conviene comprobar si otras personas la necesitan, respetar los procedimientos de conservación de información y confirmar que existe una copia recuperable cuando sea necesario. La limpieza de archivos debe ser una **operación controlada**, no simplemente una forma de liberar espacio.

Con estas prácticas terminamos el bloque de **gestión de archivos y directorios**. Hemos aprendido a crear, consultar, copiar, mover, buscar y eliminar elementos, trabajando sobre un mismo laboratorio y comprobando los resultados en cada fase.

**Para repasar:** podemos volver a [Creación de archivos y directorios](creacion.md), [Consulta y edición](consulta-edicion.md), [Copia, movimiento y renombrado](copia-movimiento.md) o [Búsqueda de archivos y contenido](busqueda.md).

[Continuar con usuarios, grupos y permisos](../../usuarios-permisos/index.md)