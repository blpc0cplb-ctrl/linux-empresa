# Consulta y edición de archivos

En el apartado anterior preparamos la estructura de trabajo de **Migration** y creamos varios archivos vacíos mediante `touch`. Ahora aprenderemos a **consultar su contenido, introducir información y comprobar los cambios** desde la terminal de Debian.

Seguiremos utilizando los mismos documentos para que las prácticas formen parte de un único escenario empresarial. También veremos cómo consultar solo una parte de un archivo y cómo observar un registro mientras se actualiza.

!!! info "Entorno de prácticas"
    Trabajamos con **Debian GNU/Linux 13**, el usuario `migration` y el directorio `/home/migration/migration-lab`. Los documentos y los datos de personal e inventario son **ficticios**, creados exclusivamente para aprender los comandos.

## 1. Preparar el entorno y consultar un archivo vacío

Antes de comenzar, accedemos a la carpeta principal del laboratorio:

```bash
cd ~/migration-lab
```

Uno de los archivos que creamos anteriormente fue `plan.md`, destinado a la documentación del proyecto de migración a Linux. Para consultar su contenido utilizamos:

```bash
cat proyectos/2026/migracion-linux/documentacion/plan.md
```

`cat` permite mostrar en la terminal el contenido de uno o varios archivos. En este caso, la ejecución no muestra texto y devuelve directamente el indicador de Bash, porque **`plan.md` existe, pero todavía está vacío**.

![Consulta con cat de un archivo vacío](../../imagenes/archivos_linux/consultaContenidoArchivoVacio.png)

*Figura 1. Consulta del archivo `plan.md` antes de introducir contenido.*

!!! tip "Crear un archivo no es lo mismo que escribir en él"
    Con `touch` generamos el archivo sin añadir información. `cat` nos ayuda a comprobar qué contiene, pero **no lo modifica**. Para escribir y editar utilizaremos un editor de texto.

## 2. Editar y guardar un documento con `nano`

### 2.1. Abrir el archivo

Para comenzar a documentar el proyecto, abrimos `plan.md` con el editor de terminal `nano`:

```bash
nano proyectos/2026/migracion-linux/documentacion/plan.md
```

A diferencia de `cat`, `nano` nos permite **escribir y modificar texto**. En nuestro laboratorio introdujimos un documento con el nombre de la empresa, los objetivos, las tareas previstas y el estado del proyecto.

![Documento del plan de migración abierto en nano](../../imagenes/archivos_linux/contenidoArchivoPlan.png)

*Figura 2. Edición del plan de migración a Linux mediante `nano`.*

El archivo utiliza la extensión `.md`, propia de documentos escritos en **Markdown**. Por eso contiene marcas como `#` y `##` para identificar títulos y apartados. En `nano` editamos el texto original; no estamos viendo una página web formateada.

### 2.2. Guardar los cambios y salir

Una vez terminado el documento, utilizamos las siguientes combinaciones de teclas:

| Acción | Teclas | Resultado |
| --- | --- | --- |
| Guardar el archivo | `Ctrl + O` | `nano` solicita confirmar el nombre del archivo. |
| Confirmar el guardado | `Enter` | Escribe los cambios en el archivo. |
| Cerrar el editor | `Ctrl + X` | Regresa a la terminal. |

Si aparece un asterisco (`*`) junto al nombre del archivo en la parte superior de `nano`, indica que hay modificaciones pendientes de guardar. La letra de `Ctrl + O` es una **o**, no el número cero.

### 2.3. Comprobar el resultado con `cat`

Una vez guardado el documento, volvemos a consultar su contenido:

```bash
cat proyectos/2026/migracion-linux/documentacion/plan.md
```

![Consulta del documento plan.md después de guardarlo](../../imagenes/archivos_linux/comprobarContenidoPlan.png)

*Figura 3. Comprobación con `cat` del contenido guardado en `plan.md`.*

Ahora sí aparece el texto del plan. La comparación entre las figuras 1 y 3 demuestra que el archivo ha pasado de estar vacío a contener información. También confirma que los cambios realizados con `nano` se han guardado correctamente.

## 3. Consultar partes de un documento con `head` y `tail`

Cuando un archivo contiene muchas líneas, puede que no necesitemos visualizarlo por completo. Para consultar su comienzo o su final disponemos de dos comandos especialmente útiles.

### 3.1. Mostrar las primeras líneas con `head`

Ejecutamos:

```bash
head -n 5 proyectos/2026/migracion-linux/documentacion/plan.md
```

- **`head`** muestra el comienzo del archivo.
- **`-n 5`** solicita las cinco primeras líneas.
- **La ruta** indica qué documento queremos consultar.

![Consulta de las primeras cinco líneas con head](../../imagenes/archivos_linux/consultaPrimerasLineas.png)

*Figura 4. Resultado de `head -n 5` sobre el plan de migración.*

En la captura se muestra el inicio del documento. Debemos recordar que **las líneas en blanco también cuentan**: el comando no busca cinco líneas con texto, sino las cinco primeras líneas reales del archivo.

### 3.2. Mostrar las últimas líneas con `tail`

Para consultar el final del mismo documento ejecutamos:

```bash
tail -n 5 proyectos/2026/migracion-linux/documentacion/plan.md
```

![Consulta de las últimas cinco líneas con tail](../../imagenes/archivos_linux/consultaUltimasLineas.png)

*Figura 5. Resultado de `tail -n 5`, con las últimas tareas y el estado del proyecto.*

En este caso observamos las últimas tareas de la planificación y el apartado **Estado**, incluido el espacio en blanco entre ambos bloques. Igual que en `head`, las líneas vacías forman parte del recuento.

| Comando | Qué permite consultar | ¿Modifica el archivo? |
| --- | --- | --- |
| `cat archivo` | El contenido completo. | No. |
| `head -n 5 archivo` | Las primeras cinco líneas. | No. |
| `tail -n 5 archivo` | Las últimas cinco líneas. | No. |

!!! tip "Aplicación en una empresa"
    `head` puede servir para revisar la cabecera de un documento o archivo CSV. `tail` es útil para consultar los mensajes más recientes de un registro que añade sus nuevas entradas al final.

## 4. Preparar documentos de distintos departamentos

Para continuar el laboratorio también necesitamos información en los otros archivos creados con `touch`. Los editamos con `nano` y comprobamos su contenido con `cat`, del mismo modo que hicimos con `plan.md`.

### 4.1. Registro administrativo: `empleados.txt`

Abrimos el archivo de personal:

```bash
nano administracion/empleados.txt
```

Introducimos un registro **ficticio** con tres empleados, identificadores, departamentos y puestos de trabajo. Después guardamos y salimos de `nano`.

![Registro de empleados ficticios en nano](../../imagenes/archivos_linux/prepararFicheroEmpleados.png)

*Figura 6. Preparación del registro de personal de Migration con `nano`.*

Para verificar que se ha guardado, ejecutamos:

```bash
cat administracion/empleados.txt
```

![Lectura del registro de empleados mediante cat](../../imagenes/archivos_linux/catEmpleados.png)

*Figura 7. Comprobación del contenido de `empleados.txt` desde la terminal.*

El archivo `.txt` contiene texto organizado en líneas. En este ejemplo, cada empleado aparece en un bloque con su información, lo que facilita su lectura por una persona.

### 4.2. Inventario informático: `inventario.csv`

A continuación, abrimos el inventario del departamento de informática:

```bash
nano informatica/inventario.csv
```

El contenido comienza con una fila de cabecera:

```text
ID,Equipo,Departamento,Estado
```

A continuación, añadimos seis equipos ficticios con su identificador, tipo, departamento y estado. Los campos están separados por **comas** y cada línea representa un registro.

![Preparación del inventario CSV en nano](../../imagenes/archivos_linux/prepararInventario.png)

*Figura 8. Edición del inventario de equipos informáticos en formato CSV.*

Tras guardar los cambios, lo comprobamos con:

```bash
cat informatica/inventario.csv
```

![Resultado de cat sobre inventario.csv](../../imagenes/archivos_linux/catInventario.png)

*Figura 9. Consulta del inventario CSV desde la terminal.*

Aunque `empleados.txt`, `inventario.csv` y `plan.md` se organizan de forma diferente, los tres son **archivos de texto**: podemos editarlos con `nano` y leerlos con `cat`. La extensión ayuda a reconocer el uso previsto, pero no cambia por sí sola el funcionamiento de estos comandos.

!!! info "¿En qué se diferencian estos documentos?"
    - **`.txt`:** texto sin una estructura obligatoria.
    - **`.csv`:** datos organizados en filas y campos delimitados, en nuestro ejemplo por comas.
    - **`.md`:** texto con marcas de Markdown para organizar títulos, listas y otros elementos.

## 5. Observar cambios en tiempo real con `tail -f`

Hasta ahora `tail` mostraba el final de un archivo y terminaba. Con la opción **`-f` (*follow*)**, puede permanecer en ejecución para mostrar nuevas líneas conforme se añaden. Es una función habitual al revisar archivos de registro (*logs*).

Para comprobarlo, simulamos incidencias del departamento de informática utilizando **dos terminales**.

### 5.1. Crear y observar un archivo de registro

En la primera terminal, desde `~/migration-lab`, creamos un archivo vacío:

```bash
touch informatica/incidencias.log
```

A continuación, iniciamos el seguimiento:

```bash
tail -n 5 -f informatica/incidencias.log
```

![Inicio del seguimiento del archivo de incidencias con tail](../../imagenes/archivos_linux/monitorizacionArchIncidencias.png)

*Figura 10. `tail -f` permanece a la espera de nuevas líneas en el archivo vacío.*

Como el archivo no contiene información todavía, no aparece ninguna entrada. **La terminal no está bloqueada:** `tail` continúa ejecutándose y esperando nuevas líneas.

### 5.2. Añadir incidencias desde otra terminal

Abrimos una segunda pestaña o ventana de terminal y accedemos al laboratorio:

```bash
cd ~/migration-lab
```

Desde esta segunda terminal ejecutamos dos instrucciones, una detrás de otra:

```bash
printf '%s\n' 'INFO - Inventario informatico revisado' >> informatica/incidencias.log
printf '%s\n' 'AVISO - Equipo EQ005 pendiente de revision' >> informatica/incidencias.log
```

Aquí `printf` genera una línea de texto y `>>` la **añade al final** de `incidencias.log` sin borrar las anteriores. Esta sintaxis es un ejemplo de redirección de salida de Bash, que podremos estudiar con más detalle en otra sección de la guía.

![Simulación de una nueva entrada en el registro](../../imagenes/archivos_linux/simulacionEventoInfo.png)

*Figura 11. Incorporación de la primera incidencia desde la segunda terminal.*

### 5.3. Comprobar la monitorización y finalizarla

Al regresar a la primera terminal, vemos que las entradas aparecen automáticamente, sin repetir el comando `tail`:

```text
INFO - Inventario informatico revisado
AVISO - Equipo EQ005 pendiente de revision
```

![Resultado final del seguimiento de incidencias en tiempo real](../../imagenes/archivos_linux/ResultSimulacionEventoAviso.png)

*Figura 12. La primera terminal muestra las dos líneas añadidas al registro.*

Para finalizar el seguimiento pulsamos **`Ctrl + C`** en la terminal que ejecuta `tail -f`. Esto detiene el comando, pero **no elimina el archivo ni su contenido**.

!!! tip "Diferencia entre consultar y seguir un registro"
    - `tail -n 5 archivo` muestra las últimas cinco líneas disponibles en ese momento y finaliza.
    - `tail -n 5 -f archivo` muestra esas líneas y continúa esperando nuevas entradas.

    Este seguimiento resulta útil cuando necesitamos observar qué mensajes añade una aplicación a un registro mientras está funcionando.

## 6. Resultado de las prácticas

Después de estas operaciones, la estructura de Migration contiene los siguientes documentos:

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
│               └── plan.md
└── copias-seguridad/
```

Hemos utilizado `nano` para escribir y guardar información, `cat` para leer archivos completos, `head` y `tail` para consultar partes de su contenido y `tail -f` para observar nuevas entradas en un registro. También hemos comprobado cómo `printf` junto con `>>` permite añadir texto al final de un archivo.

Los documentos creados **se conservarán para las siguientes prácticas**. En el próximo apartado, [**Copia, movimiento y renombrado**](copia-movimiento.md), aprenderemos a duplicarlos, trasladarlos entre carpetas y cambiar sus nombres sin comenzar un laboratorio nuevo.