# Creación de cuentas locales

En un entorno empresarial, cada empleado debe disponer de una cuenta individual que permita identificar sus acciones, organizar el acceso a los recursos y establecer los permisos correspondientes a sus funciones.

En Debian podemos crear cuentas locales mediante dos herramientas principales: `adduser` y `useradd`.

## Comprobaciones previas

Antes de crear una cuenta, es recomendable comprobar que no existe previamente un usuario con el mismo nombre.

En nuestro laboratorio crearemos una cuenta para Ana, una empleada del departamento de Administración de Migration.

```bash
getent passwd ana
```

![Comprobación de la existencia de la cuenta](../../imagenes/usuarios_permisos/usuarios/comprobacionCuentaInexistente.png)

La ausencia de resultados indica que el sistema no ha encontrado una cuenta con ese nombre.

!!! info "Privilegios administrativos"

    La creación de usuarios requiere privilegios administrativos. En nuestro laboratorio utilizaremos la cuenta `migration`, que dispone de autorización para ejecutar comandos mediante `sudo`.

## Creación de usuarios mediante adduser

El comando `adduser` facilita la creación de cuentas mediante un procedimiento interactivo.

```bash
sudo adduser ana
```

Durante el proceso, el sistema solicita una contraseña y permite introducir información adicional, como el nombre completo del empleado.

![Creación interactiva de la cuenta de Ana](../../imagenes/usuarios_permisos/usuarios/creacionCuentaAna.png)

Con la configuración habitual de Debian, este procedimiento realiza las siguientes operaciones:

- Crea el registro de usuario y asigna un UID disponible.
- Crea un grupo principal asociado a la cuenta.
- Genera el directorio personal del usuario.
- Copia los archivos iniciales desde `/etc/skel`.
- Solicita una contraseña y los datos descriptivos.

```mermaid
flowchart TD
    A["sudo adduser ana"] --> B["Creación de la cuenta"]
    A --> C["Creación del grupo principal"]
    A --> D["Creación del directorio personal"]
    A --> E["Configuración de la contraseña"]
    D --> F["Copia de archivos desde /etc/skel"]
```

!!! tip "Información de los empleados"

    Es recomendable utilizar nombres de usuario coherentes con los criterios establecidos por la empresa y asignar una cuenta individual a cada empleado.

## Verificación de la cuenta creada

Una vez finalizado el procedimiento, debemos comprobar que la cuenta se ha creado correctamente.

### Identificadores y pertenencia a grupos

```bash
id ana
```

![Identificadores y grupos de Ana](../../imagenes/usuarios_permisos/usuarios/idAna.png)

El sistema ha asignado a Ana el UID 1001 y un grupo principal con el mismo nombre, cuyo GID también es 1001.

Además, en nuestra instalación se ha incorporado automáticamente al grupo secundario `users`.

### Registro de usuario

```bash
getent passwd ana
```

![Consulta del registro de Ana](../../imagenes/usuarios_permisos/usuarios/getentAna.png)

Esta consulta permite verificar los identificadores, la información descriptiva, el directorio personal y la shell asignada.

### Grupo principal

```bash
getent group ana
```

![Consulta del grupo principal de Ana](../../imagenes/usuarios_permisos/usuarios/getentGroupAna.png)

El resultado confirma la creación del grupo privado `ana`, con GID 1001.

### Directorio personal

```bash
ls -ld /home/ana
```

![Comprobación del directorio personal de Ana](../../imagenes/usuarios_permisos/usuarios/lsHomeAna.png)

Podemos comprobar que el directorio pertenece al usuario `ana` y al grupo `ana`.

Los permisos `drwx------` indican que, inicialmente, únicamente su propietario dispone de permisos de lectura, escritura y acceso al directorio, sin perjuicio de los privilegios administrativos del sistema.

Estudiaremos estos permisos con mayor profundidad en los siguientes apartados.

## Creación de usuarios mediante useradd

Linux dispone también del comando `useradd`, una herramienta de más bajo nivel que permite especificar las características de una cuenta mediante diferentes opciones.

Para comprobar su funcionamiento, simularemos la incorporación de un empleado temporal.

### Comprobación previa

```bash
getent passwd temporal
```

![Comprobación de la cuenta temporal](../../imagenes/usuarios_permisos/usuarios/getentTemporal.png)

### Creación de la cuenta

```bash
sudo useradd -m -U -s /bin/bash -c "Empleado temporal" temporal
```

![Creación de una cuenta mediante useradd](../../imagenes/usuarios_permisos/usuarios/añadirEmpleadoTemporal.png)

Las opciones utilizadas permiten definir las características de la nueva cuenta.

| Opción | Función |
| :--- | :--- |
| `-m` | Crea el directorio personal del usuario. |
| `-U` | Crea un grupo con el mismo nombre que el usuario. |
| `-s /bin/bash` | Establece Bash como shell de inicio de sesión. |
| `-c "Empleado temporal"` | Añade información descriptiva a la cuenta. |
| `temporal` | Nombre de la cuenta que se desea crear. |

A diferencia de `adduser`, este procedimiento no solicita los datos de forma interactiva.

### Verificación de la cuenta

```bash
id temporal
getent passwd temporal
ls -ld /home/temporal
sudo passwd -S temporal
```

![Comprobación de la cuenta creada mediante useradd](../../imagenes/usuarios_permisos/usuarios/comprobacionEmpTemporal.png)

Los resultados confirman que se ha creado la cuenta con UID 1002, su grupo principal y su directorio personal.

Sin embargo, la consulta del estado de la contraseña devuelve el indicador `L`, que significa que la contraseña está bloqueada.

### Establecimiento de la contraseña

Para permitir la autenticación mediante contraseña, utilizaremos:

```bash
sudo passwd temporal
```

Comprobamos posteriormente su estado:

```bash
sudo passwd -S temporal
```

![Establecimiento y comprobación de la contraseña](../../imagenes/usuarios_permisos/usuarios/contraseñaEmpTemporal.png)

El indicador cambia de `L` a `P`, lo que confirma que la cuenta dispone ahora de una contraseña utilizable.

!!! note "Creación y autenticación"

    Crear una cuenta y habilitar su autenticación mediante contraseña son operaciones diferentes. Una cuenta puede existir en el sistema sin disponer todavía de una contraseña utilizable.

## Comparación entre adduser y useradd

| Característica | `adduser` | `useradd` |
| :--- | :--- | :--- |
| Nivel de abstracción | Más alto. | Más bajo. |
| Procedimiento habitual | Interactivo. | Mediante opciones. |
| Directorio personal | Creación automática habitual en Debian. | Puede solicitarse con `-m`. |
| Grupo privado | Creación automática habitual. | Puede solicitarse con `-U`. |
| Contraseña | Se solicita durante el procedimiento habitual. | Puede establecerse posteriormente con `passwd`. |
| Aplicación práctica | Creación manual de cuentas. | Administración mediante comandos y automatización. |

En nuestro laboratorio también hemos observado que `adduser` incorpora automáticamente a Ana al grupo secundario `users`, mientras que la cuenta `temporal`, creada mediante `useradd`, pertenece inicialmente únicamente a su grupo principal.

Estas diferencias dependen de la configuración de las herramientas y no son necesariamente iguales en todas las distribuciones.

## El directorio personal y los archivos iniciales

El directorio `/etc/skel` actúa como plantilla para los directorios personales de las nuevas cuentas.

Puede contener archivos de configuración de la terminal, preferencias iniciales y otros elementos que se copian al crear el directorio personal.

```mermaid
flowchart TD
    A["/etc/skel"] -->|Copia inicial| B["/home/ana"]
    A -->|Copia inicial| C["/home/temporal"]
    B --> D["Entorno personal de Ana"]
    C --> E["Entorno del empleado temporal"]
```

En una empresa, este mecanismo puede utilizarse para proporcionar configuraciones iniciales comunes a los nuevos empleados.

## Resumen de comandos

| Comando | Finalidad |
| :--- | :--- |
| `getent passwd usuario` | Comprobar la existencia y consultar los datos de una cuenta. |
| `sudo adduser usuario` | Crear una cuenta mediante un procedimiento interactivo. |
| `sudo useradd [opciones] usuario` | Crear una cuenta especificando sus características. |
| `sudo passwd usuario` | Establecer o modificar la contraseña. |
| `id usuario` | Consultar los identificadores y grupos del usuario. |
| `ls -ld /home/usuario` | Comprobar el directorio personal y su propiedad. |

[Continuar con el cambio de identidad y entorno de usuario](cambio-identidad.md)