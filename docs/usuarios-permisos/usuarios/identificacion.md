# Identificación y consulta de usuarios

Linux utiliza cuentas de usuario para identificar a las personas y servicios que trabajan con el sistema. Cada cuenta dispone de un identificador numérico y pertenece, como mínimo, a un grupo principal.

## Identificación del usuario actual

El comando `whoami` permite conocer la identidad efectiva con la que estamos trabajando.

```bash
whoami
```

![Identificación del usuario actual](../../imagenes/usuarios_permisos/usuarios/whoamiMigration.png)

En nuestro laboratorio, el resultado confirma que estamos utilizando la cuenta `migration`.

## Identificadores de usuario y grupo

El comando `id` proporciona información más detallada sobre la identidad del usuario y los grupos a los que pertenece.

```bash
id
```

![Consulta de UID, GID y grupos](../../imagenes/usuarios_permisos/usuarios/idMigration.png)

En la salida podemos distinguir los siguientes elementos:

| Elemento | Significado |
| :--- | :--- |
| UID (User Identifier) | Identificador numérico del usuario. |
| GID (Group Identifier) | Identificador numérico de su grupo principal. |
| Grupos | Relación del grupo principal y los grupos secundarios. |

En nuestro caso, el usuario `migration` tiene asignado el UID 1000 y pertenece al grupo principal `migration`, cuyo GID también es 1000.

!!! note "Usuarios y grupos"

    Aunque el UID y el GID coincidan, representan entidades diferentes. El primero identifica a un usuario y el segundo identifica a un grupo.

## Consulta de grupos

El comando `groups` muestra los nombres de los grupos a los que pertenece el usuario actual.

```bash
groups
```

![Grupos del usuario migration](../../imagenes/usuarios_permisos/usuarios/groupsMigration.png)

Entre los grupos obtenidos encontramos `sudo`, relacionado con la posibilidad de realizar operaciones administrativas según la configuración del sistema.

Estudiaremos la gestión de grupos y los privilegios administrativos en sus correspondientes apartados.

## Consulta de sesiones

Mediante el comando `who` podemos consultar las sesiones de inicio de sesión registradas en el sistema.

```bash
who
```

![Consulta de sesiones registradas](../../imagenes/usuarios_permisos/usuarios/whoMigration.png)

La salida muestra el nombre del usuario, el terminal o puesto asociado y la fecha y hora de inicio de sesión.

En nuestro laboratorio aparecen las entradas `seat0` y `tty2`, relacionadas con el entorno gráfico de Debian.

## Consulta de los registros de usuario

El comando `getent` permite consultar diferentes bases de datos del sistema, entre ellas la información relativa a las cuentas de usuario.

```bash
getent passwd migration
```

![Consulta del registro de migration](../../imagenes/usuarios_permisos/usuarios/getentMigration.png)

El resultado está formado por siete campos separados por dos puntos:

| Campo | Valor obtenido | Significado |
| :--- | :--- | :--- |
| Usuario | `migration` | Nombre de la cuenta. |
| Contraseña | `x` | Información de contraseña almacenada separadamente. |
| UID | `1000` | Identificador del usuario. |
| GID | `1000` | Identificador del grupo principal. |
| GECOS | `migration,,,` | Información descriptiva de la cuenta. |
| Home | `/home/migration` | Directorio personal. |
| Shell | `/bin/bash` | Intérprete de comandos asignado. |

!!! info "Protección de las contraseñas"

    La información de las contraseñas locales se almacena de forma protegida en `/etc/shadow`, cuyo acceso está restringido. El carácter `x` del registro no representa la contraseña del usuario.

### Diferencia entre getent y la consulta directa de archivos

También podemos consultar directamente la información almacenada en el archivo `/etc/passwd`.

```bash
grep '^migration:' /etc/passwd
```

![Consulta directa del archivo passwd](../../imagenes/usuarios_permisos/usuarios/consultaUsuLocales.png)

Aunque ambos procedimientos devuelven el mismo resultado en nuestro laboratorio, existe una diferencia importante:

- `grep` consulta directamente el contenido del archivo local.
- `getent` utiliza las fuentes de información configuradas mediante NSS (Name Service Switch).

```mermaid
flowchart TD
    A["grep /etc/passwd"] --> C["Cuentas locales"]
    B["getent passwd"] --> D["NSS"]
    D --> C
    D -.-> E["Directorio LDAP"]
```

Esta diferencia será especialmente relevante cuando incorporemos la gestión centralizada de identidades mediante OpenLDAP.

## Consulta de registros de grupo

Podemos utilizar `getent` para consultar también la información de los grupos.

```bash
getent group migration
getent group sudo
```

![Consulta del grupo principal](../../imagenes/usuarios_permisos/usuarios/consultaGrupoPrincipal.png)

![Consulta del grupo sudo](../../imagenes/usuarios_permisos/usuarios/consultaGrupoAdminists.png)

Los registros de grupo contienen cuatro campos: nombre, campo de contraseña, GID y lista de miembros explícitos.

En el grupo `migration`, la lista aparece vacía porque la pertenencia al grupo principal se establece mediante el GID del registro del usuario.

En cambio, `migration` aparece expresamente como miembro del grupo secundario `sudo`.

## Resumen de comandos

| Comando | Finalidad |
| :--- | :--- |
| `whoami` | Identificar al usuario efectivo. |
| `id` | Consultar UID, GID y grupos. |
| `groups` | Mostrar los nombres de los grupos. |
| `who` | Consultar las sesiones registradas. |
| `getent passwd usuario` | Consultar el registro de un usuario. |
| `getent group grupo` | Consultar el registro de un grupo. |

[Continuar con la creación de cuentas locales](creacion.md)