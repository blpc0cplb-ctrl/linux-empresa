# Usuarios, grupos y permisos

En un entorno empresarial, no todos los empleados necesitan acceder a la misma información ni realizar las mismas operaciones sobre el sistema.

Linux dispone de mecanismos que permiten identificar a los usuarios, organizarlos en grupos y establecer permisos sobre los recursos. De esta forma, es posible proteger la información y facilitar el trabajo de los distintos departamentos de una organización.

En este bloque aprenderemos a gestionar estos elementos mediante herramientas de administración local, utilizando situaciones representativas de la empresa **Migration**.

## Objetivos del aprendizaje

Al finalizar este bloque, el empleado debería ser capaz de:

- Comprender cómo identifica Linux a los usuarios y grupos.
- Consultar y gestionar cuentas de usuario locales.
- Organizar usuarios en grupos de trabajo.
- Interpretar la propiedad y los permisos de archivos y directorios.
- Comprender la diferencia entre usuarios ordinarios y administradores.
- Aplicar el principio de mínimo privilegio.

## Organización del bloque

| Apartado | Contenidos |
| :--- | :--- |
| Usuarios | Identificación, creación, modificación y eliminación de cuentas. |
| Grupos | Organización de usuarios y pertenencia a grupos de trabajo. |
| Propiedad | Usuario y grupo propietario de los recursos. |
| Permisos | Control de lectura, escritura, ejecución y acceso. |
| Privilegios administrativos | Usuario root, sudo y administración segura. |

## Entorno de prácticas

Continuaremos utilizando Debian GNU/Linux en la máquina virtual preparada en los capítulos anteriores.

El usuario `migration` actuará como administrador del laboratorio, mientras que las cuentas creadas durante las prácticas representarán a diferentes empleados de la empresa.

!!! warning "Operaciones administrativas"

    Algunos comandos de este capítulo requieren privilegios elevados y pueden modificar la configuración del sistema.

    Los procedimientos se realizarán en un entorno de laboratorio controlado, utilizando cuentas y documentos de prueba.