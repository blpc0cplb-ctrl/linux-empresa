# Administración del sistema

Una vez instalado el sistema operativo y adquiridos los conocimientos básicos sobre Linux, el siguiente paso en una migración empresarial consiste en mantener los equipos operativos, gestionar el software y proporcionar a los empleados las herramientas necesarias para realizar su trabajo.

En este bloque abordaremos la gestión de aplicaciones, paquetes, servicios y registros del sistema, así como la integración centralizada de identidades mediante OpenLDAP.

Estos contenidos complementan lo aprendido anteriormente sobre la [gestión de usuarios, grupos y permisos](../usuarios-permisos/index.md).

## Objetivos

- Identificar aplicaciones Linux equivalentes a las utilizadas habitualmente en Windows.
- Instalar, actualizar y eliminar paquetes mediante APT.
- Comprender el funcionamiento y la administración de los servicios del sistema.
- Consultar registros para identificar posibles incidencias.
- Comprender la gestión centralizada de identidades mediante OpenLDAP.

## Entorno de referencia

| Elemento | Tecnología |
| :--- | :--- |
| Sistema operativo | Debian GNU/Linux 13 |
| Virtualización | Oracle VirtualBox |
| Gestión de paquetes | APT |
| Gestión de servicios | systemd |
| Consulta de registros | journalctl |
| Directorio centralizado | OpenLDAP |

## Organización del bloque

<div class="grid cards" markdown>

-   :material-apps: **Herramientas para la empresa**

    ---

    Aplicaciones de ofimática, correo electrónico, navegación y comunicación para facilitar la adaptación desde Windows.

    [Acceder al apartado](herramientas-empresa.md)

-   :material-package-variant: **Software y servicios**

    ---

    Gestión de paquetes, actualización del sistema, administración de servicios y consulta de registros.

    [Acceder al apartado](software-servicios.md)

-   :material-account-network: **Autenticación centralizada con OpenLDAP**

    ---

    Organización de identidades y grupos mediante un directorio centralizado e integración de equipos Linux.

    [Acceder al apartado](openldap.md)

</div>

!!! tip "Buenas prácticas de administración"

    - Comprobar la identidad del usuario antes de realizar operaciones administrativas.
    - Utilizar privilegios elevados únicamente cuando sean necesarios.
    - Revisar los cambios de configuración antes de reiniciar un servicio.
    - Documentar las modificaciones para facilitar el mantenimiento posterior.

Los procedimientos y ejemplos de este bloque están orientados a un entorno de aprendizaje. Su aplicación en una empresa real deberá adaptarse a las características de su infraestructura y a sus políticas internas de seguridad.