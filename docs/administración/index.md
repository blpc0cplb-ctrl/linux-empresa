# Administración del sistema

Una vez desplegado el sistema base y conocidos los primeros comandos de consola, el siguiente paso en una migración empresarial consiste en administrar el entorno de forma centralizada, mantener el software al día y dotar a los puestos de trabajo de las herramientas necesarias para el día a día.

En este bloque abordaremos la gestión de usuarios y permisos, el control de servicios y registros del sistema, y las alternativas de software corporativo en Linux frente a un entorno tradicional basado en Windows.

Todo el trabajo práctico se apoyará sobre la máquina virtual preparada en el laboratorio, manteniendo un enfoque práctico orientado a la operación diaria de una organización.

## Objetivos

Al finalizar este apartado, el equipo debería ser capaz de:

- Comprender la diferencia entre la administración local y la gestión centralizada de usuarios mediante OpenLDAP.
- Aplicar permisos adecuados sobre archivos y directorios para proteger la información interna.
- Instalar, actualizar y gestionar paquetes y servicios del sistema con solvencia.
- Consultar los registros del sistema para diagnosticar incidencias habituales.
- Identificar herramientas equivalentes en Linux para cubrir las tareas ofimáticas y de comunicación de la empresa.

## Entorno del laboratorio

Para las pruebas de este bloque partimos de la siguiente base:

| Elemento | Configuración |
| --- | --- |
| Sistema base | Debian GNU/Linux (entorno de laboratorio) |
| Virtualización | Oracle VirtualBox |
| Gestión de servicios | `systemd` (`systemctl` y `journalctl`) |
| Gestión de paquetes | `APT` (`apt`) |
| Acceso remoto | `SSH` |

!!! info "Enfoque práctico en el laboratorio"
    En un entorno de pruebas podemos realizar cambios y comprobar su comportamiento de forma aislada antes de llevarlos a una red corporativa real.

## Organización del procedimiento

El bloque se divide en tres apartados principales que pueden consultarse según la tarea a realizar:

### 1. Usuarios, permisos y OpenLDAP

Revisaremos la gestión de cuentas y permisos en Linux y cómo se plantea la autenticación centralizada en una empresa mediante OpenLDAP.

[Acceder a usuarios, permisos y OpenLDAP](usuarios-permisos.md)

### 2. Software y servicios

Veremos cómo mantener actualizado el sistema, administrar servicios con `systemd` y revisar los registros con `journalctl` para localizar fallos.

[Acceder a software y servicios](software-servicios.md)

### 3. Herramientas para la empresa

Analizaremos las aplicaciones habituales en Linux para ofimática, correo y trabajo cotidiano al sustituir programas habituales de Windows.

[Acceder a herramientas para la empresa](herramientas-empresa.md)

## Recomendaciones antes de comenzar

!!! tip "Buenas prácticas"
    - Comprobar siempre qué usuario y qué directorio estás utilizando antes de modificar configuraciones.
    - Revisar los cambios realizados en archivos de configuración antes de reiniciar un servicio.
    - Mantener las contraseñas y datos de prueba fuera de capturas o documentos compartidos.
    - Documentar cada ajuste importante para facilitar el soporte posterior.

Este apartado se ha planteado sobre un entorno de prácticas. En una empresa real, la configuración de directorios, servicios y aplicaciones deberá ajustarse a las políticas internas y al volumen de usuarios de la organización.