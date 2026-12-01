# Administración del sistema

Una vez desplegado el sistema base y conocidos los primeros comandos de consola, el siguiente paso en una migración empresarial consiste en administrar el entorno de forma organizada, controlar los accesos y permisos, mantener el software y los servicios al día, dotar a los puestos de las herramientas necesarias y preparar la integración centralizada de identidades.

En este bloque abordamos la gestión de cuentas y permisos locales, la administración de software, servicios y registros del sistema, las aplicaciones cotidianas en Linux frente a un entorno tradicional basado en Windows y la autenticación centralizada mediante OpenLDAP.

Todo el trabajo práctico se apoya sobre la máquina virtual preparada en el laboratorio, manteniendo un enfoque práctico orientado a la operación diaria de una organización.

## Objetivos

Al finalizar este apartado, el equipo debería ser capaz de:

* Gestionar cuentas de usuario, grupos y privilegios con `sudo`, aplicando permisos y propiedad adecuados sobre archivos y directorios.
* Instalar, actualizar y retirar paquetes con `APT`, controlar servicios mediante `systemd` (`systemctl`) y consultar registros con `journalctl`.
* Identificar herramientas equivalentes en Linux para ofimática, correo y trabajo cotidiano al sustituir programas habituales de Windows.
* Comprender cómo se plantea la autenticación centralizada de usuarios y grupos en un entorno empresarial mediante OpenLDAP.

## Entorno del laboratorio

Para las pruebas de este bloque partimos de la siguiente base:

| Elemento | Configuración |
| :--- | :--- |
| Sistema base | Debian GNU/Linux (entorno de laboratorio) |
| Virtualización | Oracle VirtualBox |
| Gestión de servicios | `systemd` (`systemctl` y `journalctl`) |
| Gestión de paquetes | `APT` (`apt`) |
| Acceso remoto | `SSH` |

!!! info "Enfoque práctico en el laboratorio"
    En un entorno de pruebas podemos realizar cambios y comprobar su comportamiento de forma aislada antes de llevarlos a una red corporativa real.

## Organización del bloque

El apartado se estructura en los siguientes documentos dentro de `administración/`:

### 1. Usuarios, grupos y permisos

Revisaremos la gestión de cuentas locales, grupos, elevación de privilegios con `sudo`, permisos (`rwx` y especiales) y propiedad de archivos y directorios.

[Acceder a usuarios, grupos y permisos](usuarios-permisos.md)

### 2. Software y servicios

Veremos cómo mantener actualizado el sistema con `APT`, administrar demonios con `systemd` (`systemctl`), revisar procesos y consultar los registros con `journalctl` para localizar incidencias.

[Acceder a software y servicios](software-servicios.md)

### 3. Herramientas para la empresa

Analizaremos las aplicaciones habituales en Linux para ofimática, correo y trabajo cotidiano al sustituir programas habituales de Windows.

[Acceder a herramientas para la empresa](herramientas-empresa.md)

### 4. Autenticación centralizada con OpenLDAP

Abordaremos el funcionamiento de un directorio centralizado con OpenLDAP, la estructura del árbol (`DIT`), la gestión de entradas y la integración de clientes Linux.

[Acceder a autenticación centralizada con OpenLDAP](openldap.md)

## Recomendaciones antes de comenzar

!!! tip "Buenas prácticas"
    - Comprobar siempre qué usuario y qué directorio estás utilizando antes de modificar configuraciones.
    - Revisar los cambios realizados en archivos de configuración antes de reiniciar un servicio.
    - Mantener las contraseñas y datos de prueba fuera de capturas o documentos compartidos.
    - Documentar cada ajuste importante para facilitar el soporte posterior.

Este apartado se ha planteado sobre un entorno de prácticas. En una empresa real, la configuración de directorios, servicios y aplicaciones deberá ajustarse a las políticas internas y al volumen de usuarios de la organización.