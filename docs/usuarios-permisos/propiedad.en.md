# File and directory ownership

In Linux, every file and directory has an owning user and an owning group. This information makes it possible to set different access conditions for system resources.

In a business environment, ownership helps organise documents according to departments and employee responsibilities.

## Creating a business structure

In our lab we will create a directory structure that represents Migration's internal resources.

We will use `/srv/migration` as the reference location for business data.

```bash
sudo mkdir -p /srv/migration/{administracion,soporte,rrhh,comun}
ls -ld /srv/migration
ls -l /srv/migration
```

![Creating the directories and their initial ownership](../imagenes/usuarios_permisos/propiedad_permisos/creacionEstructEmpresarial.png)

Initially, the directories belong to the user and group `root`, since we created them with administrative privileges using `sudo`.

The structure represents four workspaces (administration, support, human resources and a common area):

```mermaid
flowchart TD
    A["/srv/migration"] --> B["administracion"]
    A --> C["soporte"]
    A --> D["rrhh"]
    A --> E["comun"]
```

## Changing ownership with chown

The `chown` command (Change Owner) lets you change the owning user of a resource and, optionally, its owning group.

Its basic syntax is:

```bash
chown usuario:grupo recurso
```

We will assign each departmental directory to the corresponding employee and group.

```bash
sudo chown blanca:administracion /srv/migration/administracion
sudo chown alberto:soporte /srv/migration/soporte
sudo chown ana:rrhh /srv/migration/rrhh
ls -l /srv/migration
```

![Assigning departmental owners and groups](../imagenes/usuarios_permisos/propiedad_permisos/asignacionPropietariosGrupos.png)

The results show that each directory now has an owning user and a group related to its department.

!!! note "Recursive ownership"

    The `-R` option applies ownership changes recursively to a directory and its contents.

    We already used this option when [deleting accounts and retaining data](usuarios/eliminacion.md).

## Changing the group with chgrp

When we only need to change the owning group, we can use the `chgrp` command (Change Group).

For the common directory we will keep `root` as owner and assign the `users` group.

```bash
sudo chgrp users /srv/migration/comun
ls -ld /srv/migration/comun
```

![Changing the owning group of the common directory](../imagenes/usuarios_permisos/propiedad_permisos/modificarGrupo.png)

Ownership is now distributed as follows:

| Directory | Owning user | Owning group |
| :--- | :--- | :--- |
| `administracion` | blanca | administracion |
| `soporte` | alberto | soporte |
| `rrhh` | ana | rrhh |
| `comun` | root | users |

## Detailed information with stat

The `stat` command shows detailed information about the metadata of a file or directory.

```bash
stat /srv/migration/administracion
```

![Detailed view of the directory metadata](../imagenes/usuarios_permisos/propiedad_permisos/consultaInfoDetallada.png)

Among the data returned we can identify:

| Field | Result | Meaning |
| :--- | :--- | :--- |
| UID | 1004 (blanca) | Identifier of the owning user. |
| GID | 1005 (administracion) | Identifier of the owning group. |
| Permissions | 0755 | Permissions at the time of the query. |
| Inode | 1308163 | Identifier of the element within the file system. |
| Size | 4096 bytes | Size of the directory itself. |

Several timestamps are also shown, related to access, modification, metadata changes and creation of the resource.

## Ownership of new documents

When a file is created, Linux assigns its ownership according to the identity of the process that creates it and the directory configuration.

During our exercises we observed that documents created by `blanca` initially have her private group, also called `blanca`, as their owning group.

To associate them with the corresponding business groups, we will use:

```bash
sudo chgrp administracion /srv/migration/administracion/informe.txt
sudo chgrp users /srv/migration/comun/documento_compartido.txt
```

We then check the changes:

```bash
sudo ls -l /srv/migration/administracion/informe.txt
sudo ls -l /srv/migration/comun/documento_compartido.txt
```

![Checking the owning groups of the documents](../imagenes/usuarios_permisos/propiedad_permisos/correcionGrupoPropietario.png)

The documents are now associated with the corresponding business groups, keeping their owning user.

!!! info "Inheriting the owning group"

    Linux lets you configure collaborative directories with the special SGID permission, so that new files inherit the directory's owning group.

    In our lab we made this assignment manually with `chgrp`.

## Command summary

| Command | Purpose |
| :--- | :--- |
| `ls -l` | View ownership and permissions. |
| `ls -ln` | Show the numeric UID and GID identifiers. |
| `chown usuario recurso` | Change the owning user. |
| `chown usuario:grupo recurso` | Change the owning user and group. |
| `chown -R` | Apply ownership changes recursively. |
| `chgrp grupo recurso` | Change the owning group. |
| `stat recurso` | View detailed information about the resource. |

[Continue with permission management](permisos.md)
