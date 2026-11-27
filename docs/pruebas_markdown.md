# Welcome to MkDocs

For full documentation visit [mkdocs.org](https://www.mkdocs.org).

## Commands

* `mkdocs new [dir-name]` - Create a new project.
* `mkdocs serve` - Start the live-reloading docs server.
* `mkdocs build` - Build the documentation site.
* `mkdocs -h` - Print help message and exit.

## Project layout

    mkdocs.yml    # The configuration file.
    docs/
        index.md  # The documentation homepage.
        ...       # Other markdown pages, images and other files.


# Linux en la empresa

**Guía práctica de uso, administración y seguridad de Linux en entornos profesionales.**

**Autores:** Alberto Ruiz Galera y Blanca Pacheco Cabrera. 

## Bienvenida

Bienvenido a esta guía de Linux, diseñada para facilitar el aprendizaje y la adaptación a este sistema operativo en un entorno empresarial.

La documentación está especialmente orientada a empleados acostumbrados a trabajar con Windows o mediante interfaces gráficas, que desean conocer las principales herramientas y posibilidades que ofrece Linux.

## Objetivos de la guía

El propósito de esta documentación es proporcionar los conocimientos necesarios para comenzar a utilizar Linux y familiarizarse progresivamente con algunas tareas propias de la administración de sistemas.

## ¿Qué aprenderás?

A lo largo de esta guía abordaremos diferentes contenidos:

- Introducción a Linux y sus principales características.
- Instalación y primeros pasos en el sistema.
- Uso de la terminal y comandos básicos.
- Gestión de archivos y directorios.
- Administración de usuarios, grupos y permisos.
- Gestión y mantenimiento del sistema.
- Configuración básica de redes y seguridad.
- Administración centralizada de usuarios mediante LDAP.

## ¿Cómo utilizar esta guía?

Los contenidos están organizados de forma progresiva, comenzando por los conceptos fundamentales y avanzando hacia procedimientos de administración más especializados.

Cada apartado incluirá explicaciones, ejemplos de comandos y, cuando corresponda, ejercicios prácticos que permitan aplicar los conocimientos adquiridos.


---

## Pruebas de Markdown

### 1. Enlaces

Puedes consultar más información en la [documentación oficial de Linux](https://www.kernel.org/).

### 2. Comandos de Linux

Para conocer el directorio en el que nos encontramos, utilizamos:

```bash
pwd
```

Para mostrar los archivos y directorios, utilizamos:

```bash
ls -la
```

### 3. Tablas

| Comando | Función |
|---------|---------|
| pwd | Muestra el directorio actual |
| ls | Lista archivos y directorios |
| cd | Permite cambiar de directorio |
| mkdir | Crea un directorio |

### 4. Citas

> Linux permite administrar un sistema mediante herramientas gráficas y comandos de terminal.


---

## Pruebas de extensiones Markdown

### 1. Cuadro informativo

!!! info "Información importante"

    Linux permite realizar numerosas tareas de administración mediante comandos de terminal.

### 2. Advertencia de seguridad

!!! warning "Precaución al eliminar archivos"

    El comando `rm` permite eliminar archivos en Linux.

    Antes de utilizarlo, debemos comprobar que estamos trabajando sobre los archivos correctos, ya que la eliminación puede ser irreversible.

### 3. Consejo práctico

!!! tip "Consultar la ayuda"

    Podemos utilizar el comando `man` para consultar el manual de muchas herramientas de Linux.

    Por ejemplo: `man ls`

### 4. Bloque desplegable

??? question "¿Qué hace el comando pwd?"

    El comando `pwd` muestra la ruta absoluta del directorio de trabajo actual.

    ```bash
    pwd
    ```

    Por ejemplo, podría devolver `/home/usuario`.

### 5. Bloque desplegable abierto inicialmente

???+ example "Ejemplo de creación de un directorio"

    Para crear una carpeta llamada `proyecto`, utilizamos:

    ```bash
    mkdir proyecto
    ```

    Después podemos acceder a ella mediante:

    ```bash
    cd proyecto
    ```

### 6. Pestañas de contenido

=== "Windows (CMD)"

    Para mostrar los archivos y carpetas del directorio actual en Windows, podemos ejecutar:

    ```cmd
    dir
    ```

=== "Linux (Bash)"

    Para mostrar los archivos y directorios, incluidos los ocultos, en Linux utilizamos:

    ```bash
    ls -la
    ```

### 7. Iconos personalizados

**Gestión de archivos:** :material-folder:

**Administración del sistema:** :material-console:

**Seguridad informática:** :material-shield-check:

**Linux:** :simple-linux:


### 8. Listas de tareas

#### Preparación de un equipo Linux para un empleado

- [x] Instalar el sistema operativo.
- [x] Configurar la conexión de red.
- [ ] Crear la cuenta del empleado.
- [ ] Asignar los grupos y permisos necesarios.
- [ ] Instalar las aplicaciones de trabajo.
- [ ] Comprobar las actualizaciones de seguridad.
- [ ] Verificar que el empleado puede iniciar sesión.


### 9. Notas al pie

Linux es ampliamente utilizado en servidores y entornos empresariales debido a su flexibilidad y capacidad de administración.[^1]

También permite automatizar numerosas tareas mediante scripts y herramientas de administración.[^2]

[^1]: En esta guía utilizaremos principalmente Ubuntu y Debian como distribuciones de referencia.
[^2]: Más adelante estudiaremos algunos ejemplos de automatización con Bash.

### 10. Resaltado de texto

En Linux es importante aplicar el ==principio de mínimo privilegio== para limitar los permisos de los usuarios.

Antes de modificar los permisos de un archivo, debemos ==comprobar su propietario y grupo==.


---

## Pruebas de bloques de código avanzados

### 11. Código con numeración de líneas

```bash linenums="1"
pwd
mkdir proyecto
cd proyecto
ls -la
```

### 12. Código con líneas resaltadas

```bash linenums="1" hl_lines="2"
pwd
mkdir proyecto
cd proyecto
ls -la
```

### 13. Código con anotaciones

```bash title="Preparación de un directorio de trabajo" linenums="1"
pwd
mkdir -p ~/practica-linux # (1)!
cd ~/practica-linux
ls -la
```

1. La opción `-p` permite crear los directorios intermedios necesarios y evita que se produzca un error si el directorio ya existe.


### 14. Diagramas con Mermaid

#### Administración básica de Linux

El siguiente diagrama representa algunas de las tareas que podemos realizar desde la terminal:

```mermaid
flowchart TD
    A[Empleado] --> B[Terminal Linux]
    B --> C[Comandos]
    C --> D[Gestión de archivos]
    C --> E[Usuarios y permisos]
    C --> F[Configuración de redes]
```

### 15. Tablas avanzadas

#### Comandos de administración en Linux

| Comando | Función principal | Privilegios de administrador |
| :--- | :--- | :---: |
| `pwd` | Muestra el **directorio actual** | :material-close: |
| `ls -la` | Lista archivos, incluidos los *ocultos* | :material-close: |
| `sudo apt update` | Actualiza el índice de paquetes | :material-check: |
| `sudo systemctl restart ssh` | Reinicia el servicio SSH | :material-check: |
| `sudo useradd usuario` | Crea una cuenta de usuario | :material-check: |

!!! note "Sobre los privilegios"

    Los comandos marcados con :material-check: requieren privilegios administrativos en su uso habitual. Los demás pueden ejecutarse como un usuario normal, aunque el acceso a determinados recursos puede estar restringido.
