
# Instalación de Debian

La incorporación de Linux a un entorno empresarial requiere disponer de un sistema correctamente instalado y configurado antes de comenzar a utilizar sus herramientas.

En este apartado aprenderemos a preparar una máquina virtual e instalar **Debian GNU/Linux**, una distribución que utilizaremos como entorno de prácticas para familiarizarnos con el sistema operativo y realizar posteriormente tareas de administración.

Para ello, trabajaremos con una máquina virtual creada mediante **Oracle VirtualBox**, lo que nos permitirá utilizar Debian sin modificar el sistema operativo principal de nuestro equipo.

## Objetivos

Al finalizar este apartado, el empleado debería ser capaz de:

- Identificar los recursos necesarios para instalar Debian.
- Crear y configurar una máquina virtual mediante VirtualBox.
- Realizar una instalación básica de Debian.
- Comprender las principales decisiones del proceso de instalación.
- Comprobar el funcionamiento inicial del sistema, la red y los servicios instalados.
- Actualizar los paquetes del sistema y crear un punto de recuperación.

## Entorno del laboratorio

Para desarrollar el procedimiento hemos utilizado la siguiente configuración:

| Elemento | Configuración |
|---|---|
| Software de virtualización | Oracle VirtualBox |
| Nombre de la máquina virtual | `Debian-LinuxEmpresa-Migration` |
| Sistema operativo | Debian GNU/Linux 13 (Trixie) |
| Imagen de instalación | `debian-13.7.0-amd64-netinst.iso` |
| Arquitectura | 64 bits (amd64) |
| Memoria RAM | 4096 MB |
| Procesadores virtuales | 2 |
| Disco virtual | Aproximadamente 40,9 GiB |
| Adaptador de red | NAT |
| Entorno de escritorio | GNOME |
| Nombre del equipo (hostname) | `mkdocs` |
| Usuario habitual | `migration` |
| Servicio de acceso remoto | SSH |

!!! info "Versión de Debian utilizada"

    Aunque la instalación se inició con una imagen ISO de Debian 13.7, el sistema instalado se identifica como Debian 13.8.

    Esto es coherente con la utilización de repositorios de red durante la instalación, que permiten obtener paquetes actualizados.

## Organización del procedimiento

El proceso se divide en tres fases que pueden consultarse de forma independiente:

### 1. Preparación de la máquina virtual

Configuraremos VirtualBox, asignaremos los recursos necesarios y prepararemos el disco y la conexión de red.

[Acceder a la preparación de VirtualBox](virtualbox.md)

### 2. Instalación del sistema operativo

Realizaremos la instalación de Debian, desde la configuración inicial hasta el particionado, la selección del software y la instalación del gestor de arranque.

[Acceder a la instalación de Debian](debian.md)

### 3. Comprobaciones y puesta a punto

Verificaremos el funcionamiento del sistema mediante comandos de Linux, comprobaremos la conectividad y los servicios instalados, y realizaremos las primeras tareas de mantenimiento.

[Acceder a las comprobaciones iniciales](comprobaciones.md)

## Recomendaciones antes de comenzar

!!! tip "Buenas prácticas"

    - Comprobar que el equipo anfitrión dispone de recursos suficientes para ejecutar la máquina virtual.
    - Descargar las imágenes de instalación desde fuentes oficiales.
    - Verificar el disco seleccionado antes de confirmar cualquier operación de particionado.
    - Utilizar contraseñas seguras y evitar mostrarlas en capturas o documentación.
    - Crear una instantánea del sistema una vez comprobado su funcionamiento.

El procedimiento se ha realizado sobre un entorno virtualizado de prácticas. En una instalación empresarial real, sería necesario adaptar la configuración a los requisitos de hardware, seguridad y disponibilidad de la organización.