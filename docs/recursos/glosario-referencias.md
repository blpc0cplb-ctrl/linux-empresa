---
icon: material/book-open-variant
---

# Glosario y referencias

Esta página reúne los términos más utilizados en la guía y las fuentes oficiales consultadas para elaborar la documentación.

## Glosario

| Término | Definición |
| :--- | :--- |
| **Kernel (núcleo)** | Componente principal del sistema operativo. Gestiona el procesador, la memoria y los dispositivos, y permite que los programas utilicen el hardware. |
| **Distribución** | Sistema operativo completo que combina el núcleo Linux con herramientas, aplicaciones y un sistema de gestión de paquetes. |
| **GNU/Linux** | Denominación que destaca la combinación del núcleo Linux con las herramientas del proyecto GNU. |
| **Shell** | Programa que interpreta los comandos introducidos por el usuario. Bash es una de las más utilizadas. |
| **Terminal** | Aplicación que permite introducir comandos y consultar sus resultados. |
| **Directorio raíz (`/`)** | Directorio principal del que parte toda la estructura de archivos de Linux. |
| **Directorio personal (`~`)** | Carpeta de trabajo de cada usuario, normalmente situada dentro de `/home`. | <!--directorio asignado a un usuario para almacenar sus archivos y configuraciones personales. Habitualmente se encuentra dentro de /home, aunque su ubicación puede variar.-->
| **Ruta absoluta** | Ubicación completa de un archivo o directorio a partir de la raíz `/`. |
| **Ruta relativa** | Ubicación de un archivo o directorio tomando como referencia el directorio actual. |
| **Montar** | Hacer accesible un sistema de archivos, como una memoria USB, desde un directorio de la estructura. |
| **Gestor de paquetes** | Herramienta que instala, actualiza y elimina software desde repositorios, como APT o DNF. |
| **Repositorio** | Servidor que almacena paquetes de software preparados para una distribución. | <!--ubicación local o remota desde la que un gestor de paquetes puede obtener software y sus actualizaciones.-->
| **root** | Superusuario con permisos para administrar todo el sistema. |
| **sudo** | Comando que permite a un usuario autorizado ejecutar tareas con privilegios de administración. |
| **LTS** | Versión con soporte prolongado, habitual en entornos empresariales. |

## Referencias

### Linux y distribuciones

- [The Linux Kernel Archives (kernel.org)](https://www.kernel.org/){ target="_blank" }: sitio oficial del núcleo Linux.
- [Linux y el sistema GNU](https://www.gnu.org/gnu/linux-and-gnu.es.html){ target="_blank" }: explicación del proyecto GNU sobre la denominación GNU/Linux.
- [Debian](https://www.debian.org/){ target="_blank" }: sitio oficial de la distribución utilizada en el laboratorio.
- [Guía de referencia de Debian](https://www.debian.org/doc/manuals/debian-reference/){ target="_blank" }: manual oficial con conceptos de uso y administración.
- [Ubuntu](https://ubuntu.com/){ target="_blank" }: sitio oficial de Ubuntu.
- [Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/fhs.shtml){ target="_blank" }: especificación de la estructura de directorios.
- [Manual de GNU Bash](https://www.gnu.org/software/bash/manual/){ target="_blank" }: documentación oficial de la shell Bash.

### Herramientas de documentación

- [MkDocs](https://www.mkdocs.org/){ target="_blank" }: generador de sitios de documentación utilizado en este proyecto.
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/){ target="_blank" }: tema visual y extensiones empleadas en la guía.
- [GitHub Pages](https://docs.github.com/es/pages){ target="_blank" }: servicio utilizado para publicar la documentación.

!!! info "Uso de las referencias"

    Los contenidos de esta guía han sido redactados por los autores a partir de la documentación oficial y de prácticas realizadas en máquinas virtuales. Las referencias permiten ampliar la información y comprobar los detalles técnicos.
