---
icon: material/book-open-variant
---

# Glosario y referencias

Esta página reúne los términos más utilizados en la guía y las fuentes oficiales consultadas para elaborar la documentación.

## Glosario

### Fundamentos de Linux y del sistema

| Término | Definición |
| :--- | :--- |
| **Kernel (núcleo)** | Componente principal del sistema operativo. Gestiona el procesador, la memoria y los dispositivos, y permite que los programas utilicen el hardware. |
| **Distribución** | Sistema operativo completo que combina el núcleo Linux con herramientas, aplicaciones y un sistema de gestión de paquetes. |
| **GNU/Linux** | Denominación que destaca la combinación del núcleo Linux con las herramientas del proyecto GNU. |
| **LTS** | Versión con soporte prolongado, habitual en entornos empresariales. |
| **Demonio / Servicio** | Proceso que se ejecuta en segundo plano realizando una función del sistema o de red, gestionado habitualmente con `systemd` (`systemctl`). |

### Terminal, rutas y sistema de archivos

| Término | Definición |
| :--- | :--- |
| **Shell** | Programa que interpreta los comandos introducidos por el usuario. Bash es una de las más utilizadas. |
| **Terminal** | Aplicación que permite introducir comandos y consultar sus resultados. |
| **Directorio raíz (`/`)** | Directorio principal del que parte toda la estructura de archivos de Linux. |
| **Directorio personal (`~`)** | Carpeta de trabajo de cada usuario, normalmente situada dentro de `/home`. |
| **Ruta absoluta** | Ubicación completa de un archivo o directorio a partir de la raíz `/`. |
| **Ruta relativa** | Ubicación de un archivo o directorio tomando como referencia el directorio actual. |
| **Montar** | Hacer accesible un sistema de archivos, como una memoria USB o recurso de red, desde un directorio de la estructura. |

### Gestión de software

| Término | Definición |
| :--- | :--- |
| **Gestor de paquetes** | Herramienta que instala, actualiza y elimina software desde repositorios, como APT o DNF. |
| **Repositorio** | Servidor que almacena paquetes de software preparados para una distribución. |

### Usuarios, grupos y permisos

| Término | Definición |
| :--- | :--- |
| **root** | Superusuario con privilegios para administrar todo el sistema. |
| **sudo** | Comando que permite a un usuario autorizado ejecutar tareas con privilegios de administración. |
| **UID y GID** | Identificadores numéricos únicos asignados a cada usuario (*User ID*) y a cada grupo (*Group ID*) en el sistema. |
| **Permisos (`rwx`)** | Derechos de lectura (`r`), escritura (`w`) y ejecución (`x`) aplicados a propietario, grupo y resto de usuarios sobre archivos y directorios. |
| **Directorio centralizado / OpenLDAP** | Servicio de directorio en red que centraliza la información de usuarios, grupos y autenticación para múltiples equipos de una organización. |

### Redes, seguridad y mantenimiento

| Término | Definición |
| :--- | :--- |
| **IP estática y IP dinámica** | Dirección IP asignada de forma fija a un equipo o entregada automáticamente por un servidor durante un tiempo limitado. |
| **DHCP** | Protocolo que asigna automáticamente direcciones IP, máscara de subred, puerta de enlace y otros parámetros de red a los clientes. |
| **DNS** | Sistema de nombres de dominio que traduce nombres legibles (como `empresa.local`) a direcciones IP y viceversa. |
| **Puerta de enlace (*Gateway*)** | Nodo o router de la red local por donde se envía el tráfico dirigido a otras redes o a Internet. |
| **Cortafuegos (*Firewall*)** | Sistema o regla de control que filtra el tráfico de red entrante y saliente según políticas de seguridad (como `UFW`). |
| **SSH** | Protocolo seguro para administrar equipos de forma remota y transferir archivos cifrados a través de la red. |
| **Copia de seguridad (*Backup*)** | Respaldo de archivos, configuraciones o datos críticos del sistema para poder recuperarse ante fallos o pérdidas de información. |

## Referencias

### Linux y distribuciones

- [The Linux Kernel Archives (kernel.org)](https://www.kernel.org/){ target="_blank" }: sitio oficial del núcleo Linux.
- [Linux y el sistema GNU](https://www.gnu.org/gnu/linux-and-gnu.es.html){ target="_blank" }: explicación del proyecto GNU sobre la denominación GNU/Linux.
- [Red Hat — ¿Qué es Linux?](https://www.redhat.com/es/topics/linux/what-is-linux){ target="_blank" }: introducción general a Linux, su arquitectura, modelo de código abierto y uso empresarial.
- [Debian](https://www.debian.org/){ target="_blank" }: sitio oficial de la distribución utilizada en el laboratorio.
- [Documentación de Debian](https://www.debian.org/doc/){ target="_blank" }: portal central con guías oficiales, manuales y documentación técnica de Debian.
- [Manual de instalación de Debian (versión estable)](https://www.debian.org/releases/stable/installmanual){ target="_blank" }: guía oficial paso a paso para la instalación y configuración inicial de Debian.
- [Guía de referencia de Debian](https://www.debian.org/doc/manuals/debian-reference/){ target="_blank" }: manual oficial con conceptos de uso y administración.
- [Ubuntu](https://ubuntu.com/){ target="_blank" }: sitio oficial de Ubuntu.
- [Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/fhs.shtml){ target="_blank" }: especificación de la estructura de directorios.
- [Manual de GNU Bash](https://www.gnu.org/software/bash/manual/){ target="_blank" }: documentación oficial de la shell Bash.

### Comparativas Windows y Linux y uso en consola

- [Diferencias entre Windows y Linux — PcComponentes](https://www.pccomponentes.com/blog/diferencias-entre-windows-y-linux?srsltid=AYCX9vKcZp7PgeFVDydNT6Ly2_I7CMDpvq-77go0_Ce_mPb-9_JjJLGZ){ target="_blank" }: comparativa entre ambos sistemas operativos y sus principales diferencias de uso.
- [Linux vs. Windows: diferencias clave — GoDaddy](https://www.godaddy.com/resources/latam/tecnologia/linux-vs-windows-diferencias){ target="_blank" }: repaso de ventajas, enfoques de uso y diferencias prácticas entre Linux y Windows.
- [Linux vs. Windows: el gran cuadro comparativo — IONOS](https://www.ionos.es/digitalguide/servidores/know-how/linux-vs-windows-el-gran-cuadro-comparativo/){ target="_blank" }: tabla comparativa orientada a servidores, administración y entornos profesionales.
- [Guía básica para navegar y gestionar archivos en Linux — Contabo](https://contabo.com/blog/es/guia-basica-para-navegar-y-gestionar-archivos-en-linux/){ target="_blank" }: introducción práctica a los comandos esenciales para moverse y trabajar con ficheros y carpetas en Linux.

### Administración del sistema y servicios

- [Manuales de systemd — freedesktop.org](https://www.freedesktop.org/software/systemd/man/latest/){ target="_blank" }: referencia completa de comandos, unidades, servicios y manuales asociados a `systemd`.

### Herramientas de documentación

- [MkDocs](https://www.mkdocs.org/){ target="_blank" }: generador de sitios de documentación utilizado en este proyecto.
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/){ target="_blank" }: tema visual y extensiones empleadas en la guía.
- [GitHub Pages](https://docs.github.com/es/pages){ target="_blank" }: servicio utilizado para publicar la documentación.

!!! info "Uso de las referencias"
    Los contenidos de esta guía han sido redactados por los autores a partir de la documentación oficial y de prácticas realizadas en máquinas virtuales. Las referencias permiten ampliar la información y comprobar los detalles técnicos.
