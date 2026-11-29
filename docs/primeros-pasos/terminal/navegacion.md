# Navegar entre directorios con cd

Una vez que sabemos consultar el contenido de una carpeta mediante `ls`, el siguiente paso es **desplazarnos por el sistema de archivos**. Para ello utilizamos `cd` (*Change Directory*), una orden interna de Bash que cambia el directorio de trabajo de la sesión.

La estructura general de directorios y el significado de las rutas se presentan en [Organización del sistema de archivos](../../introduccion/sistema-archivos.md). Aquí nos centraremos en aplicarlos mediante comandos reales.

## Rutas relativas y rutas absolutas

Antes de utilizar `cd`, recordemos la diferencia:

| Tipo de ruta | Punto de partida | Ejemplo |
|---|---|---|
| **Relativa** | El directorio en el que estamos trabajando. | `Documentos` |
| **Absoluta** | El directorio raíz `/`. | `/home/migration/Documentos` |

Por eso, una ruta que comienza por `/` permite acceder a la misma ubicación independientemente del directorio desde el que ejecutemos el comando.

## Entrar en una carpeta mediante ruta relativa

Partimos de `/home/migration` y ejecutamos:

```bash
cd Documentos
pwd
```

El segundo comando muestra `/home/migration/Documentos`. Observa también que el indicador cambia a `migration@mkdocs:~/Documentos$`.

![Acceso a Documentos mediante una ruta relativa](../../imagenes/terminal/terminal-cd-documentos.png)

*Figura 1. Cambio de directorio y comprobación de la ubicación con `pwd`.*

No hemos necesitado escribir la ruta completa porque `Documentos` existe dentro del directorio del que partíamos.

## Volver al directorio padre

Desde `Documentos` ejecutamos:

```bash
cd ..
pwd
```

Bash regresa a `/home/migration`, porque `..` representa el **directorio padre**.

![Regreso al directorio padre con cd](../../imagenes/terminal/terminal-cd-padre.png)

*Figura 2. Uso de `cd ..` para subir un nivel en la jerarquía.*

!!! info "Dos entradas especiales"

    `.` representa el directorio actual y `..` representa el directorio padre. Aparecen en los listados con `ls -a` y también se pueden utilizar al escribir rutas.

## Acceder directamente al directorio raíz

```bash
cd /
pwd
ls
```

En esta secuencia, `pwd` devuelve `/` y `ls` muestra directorios principales como `etc`, `home`, `usr`, `var` o `tmp`.

![Acceso y listado del directorio raíz de Linux](../../imagenes/terminal/terminal-cd-raiz.png)

*Figura 3. Consulta de la raíz del sistema de archivos.*

La raíz `/` no debe confundirse con `/root`, que es habitualmente el directorio personal del superusuario.

## Acceder a una ubicación mediante ruta absoluta

Para consultar el directorio que reúne numerosos archivos de configuración del sistema podemos escribir:

```bash
cd /etc
pwd
```

![Acceso al directorio etc mediante ruta absoluta](../../imagenes/terminal/terminal-cd-etc.png)

*Figura 4. Acceso directo al directorio `/etc`.*

Como la ruta comienza por `/`, no depende de la ubicación previa. En este ejercicio solamente hemos accedido al directorio, **sin modificar su contenido**.

## Regresar al directorio personal o al anterior

Para volver al directorio personal utilizamos:

```bash
cd ~
```

También funciona `cd` sin argumentos. En nuestro entorno, ambos nos llevan habitualmente a `/home/migration`.

Hay otra operación diferente: **regresar al directorio de trabajo anterior**.

```bash
cd -
```

En nuestra práctica ejecutamos `cd -` después de desplazarnos desde `/home/migration` hasta `/etc`, por lo que regresamos a `/home/migration`.

![Regreso al directorio anterior mediante cd -](../../imagenes/terminal/terminal-cd-anterior.png)

*Figura 5. Uso de `cd -` y comprobación de la ruta recuperada.*

Además de cambiar de directorio, `cd -` muestra normalmente la ruta a la que ha regresado. Bash recuerda esta ubicación mediante la variable `OLDPWD`.

!!! warning "No confundir cd .. y cd -"

    `cd ..` **sube un nivel** al directorio padre. `cd -` **vuelve a la ubicación anterior**, aunque se encuentre en otra parte del sistema. Son operaciones distintas.

## Resumen de navegación

| Comando | Función |
|---|---|
| `cd Documentos` | Entrar en `Documentos` desde el directorio actual. |
| `cd ..` | Subir al directorio padre. |
| `cd /` | Ir a la raíz del sistema. |
| `cd ~` o `cd` | Regresar al directorio personal. |
| `cd /etc` | Ir directamente a `/etc` mediante una ruta absoluta. |
| `cd -` | Regresar al directorio de trabajo anterior. |

No es necesario memorizar cada ejemplo: la idea fundamental es **identificar dónde estamos y elegir la ruta adecuada** para llegar a la ubicación deseada.

[Continuar: consultar ayuda e historial](ayuda-historial.md)