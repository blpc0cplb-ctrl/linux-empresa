# Gestión de usuarios locales

Una cuenta de usuario permite identificar a una persona o servicio dentro del sistema operativo y establecer las condiciones bajo las que puede acceder a sus recursos.

En Linux, cada usuario dispone de un identificador numérico, una configuración de acceso y una pertenencia a uno o varios grupos.

## Tipos de usuarios

| Tipo | Características |
| :--- | :--- |
| Administrador (`root`) | Dispone de privilegios elevados para administrar el sistema. |
| Usuarios de sistema | Cuentas destinadas principalmente a la ejecución de servicios y procesos. |
| Usuarios ordinarios | Cuentas utilizadas para realizar las tareas habituales de trabajo. |

## Ciclo de vida de una cuenta

En una empresa, la administración de usuarios comprende diferentes operaciones, desde la incorporación de un empleado hasta su baja definitiva.

```mermaid
flowchart TD
    A[Creación de la cuenta] --> B[Utilización]
    B --> C[Modificación y mantenimiento]
    C --> D{¿Continúa siendo necesaria?}
    D -->|Sí| B
    D -->|No| E[Revisión y conservación de datos]
    E --> F[Eliminación de la cuenta]
```

## Contenidos del apartado

- [Identificación y consulta de usuarios](identificacion.md)
- [Creación de cuentas locales](creacion.md)
- [Cambio de identidad y entorno de usuario](cambio-identidad.md)
- [Modificación y gestión de cuentas](gestion-cuentas.md)
- [Eliminación de cuentas y conservación de datos](eliminacion.md)

!!! info "Administración local y centralizada"

    En este apartado trabajaremos con cuentas locales de Debian. Posteriormente estudiaremos cómo centralizar la gestión de identidades mediante OpenLDAP en un entorno empresarial.