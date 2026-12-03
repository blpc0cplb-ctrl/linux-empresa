# File and directory permissions

Permissions control the operations that users can carry out on system resources.

In a business environment, configuring them correctly is essential to protect confidential information, make collaboration between employees easier and prevent unauthorised changes.

## Types of permissions

Linux uses three basic permissions: read, write and execute.

| Permission | Symbol | Octal value | On files | On directories |
| :--- | :---: | :---: | :--- | :--- |
| Read | `r` | 4 | View the contents. | List the names of the elements. |
| Write | `w` | 2 | Modify the contents. | Create, delete or rename elements, normally together with the execute permission. |
| Execute | `x` | 1 | Run the file as a program. | Traverse the directory and access its elements. |

These permissions are organised into three categories:

- Owning user (`u`).
- Owning group (`g`).
- Other users (`o`).

## Interpreting permissions

When we run `ls -l`, we can see the permissions in symbolic form.

For example:

```text
drwxrwx---
```

| Fragment | Meaning |
| :---: | :--- |
| `d` | The element is a directory. |
| `rwx` | Permissions of the owning user. |
| `rwx` | Permissions of the owning group. |
| `---` | Other users have no permissions. |

For regular files, the first character is shown as `-`, while for directories it is `d`.

## Octal notation

Permissions can also be represented by numeric values.

Each set is obtained by combining the values for read (4), write (2) and execute (1).

| Value | Representation | Permissions |
| :---: | :---: | :--- |
| 0 | `---` | None. |
| 1 | `--x` | Execute. |
| 2 | `-w-` | Write. |
| 3 | `-wx` | Write and execute. |
| 4 | `r--` | Read. |
| 5 | `r-x` | Read and execute. |
| 6 | `rw-` | Read and write. |
| 7 | `rwx` | Read, write and execute. |

For example, permissions `770` give all permissions to the owner and the owning group, while other users have none.

## Configuring departmental permissions

The `chmod` command (Change Mode) lets you change the permissions of files and directories.

In our business structure we will assign permissions `770` to the departmental directories and `775` to the common directory.

```bash
sudo chmod 770 /srv/migration/administracion
sudo chmod 770 /srv/migration/soporte
sudo chmod 770 /srv/migration/rrhh
sudo chmod 775 /srv/migration/comun
ls -l /srv/migration
```

![Configuring departmental permissions](../imagenes/usuarios_permisos/propiedad_permisos/configPermisosOctal.png)

The resulting configuration is as follows:

| Directory | Permissions | Owner | Group | Others |
| :--- | :---: | :---: | :---: | :---: |
| Administration | 770 | rwx | rwx | --- |
| Support | 770 | rwx | rwx | --- |
| Human Resources | 770 | rwx | rwx | --- |
| Common | 775 | rwx | rwx | r-x |

In this way, the departmental directories are restricted to their owners and members of the corresponding group, while the common directory can also be viewed and accessed by other ordinary users.

## Checking access

### Authorised access

To verify how the permissions work, we will log in with the `blanca` account, which belongs to the Administration department.

```bash
su - blanca
cd /srv/migration/administracion
pwd
echo "Informe interno de administracion" > informe.txt
ls -l informe.txt
cat informe.txt
```

![Authorised access and creating a report](../imagenes/usuarios_permisos/propiedad_permisos/comprobacionAccesoAutorizado.png)

The results confirm that the employee can access her department, create documents and view their contents.

### Denied access and using the common directory

From the same account we will try to access other departments.

```bash
ls /srv/migration/rrhh
cd /srv/migration/soporte
```

Then we will access the common area:

```bash
cd /srv/migration/comun
touch documento_compartido.txt
ls -l documento_compartido.txt
```

![Checking authorised and denied access](../imagenes/usuarios_permisos/propiedad_permisos/comprobacionAccesoNoAutorizado.png)

We can see that Linux denies access to Human Resources and Support, but allows documents to be created in the common directory because `blanca` belongs to the `users` group.

The following table shows the intended access according to the groups and permissions configured:

| User | Administration | Support | HR | Common |
| :--- | :---: | :---: | :---: | :---: |
| blanca | Yes | No | No | Yes |
| alberto | No | Yes | No | Yes |
| ana | No | No | Yes | Yes |

The practical check was carried out from the `blanca` account.

!!! info "Directory and file permissions"

    Being able to access a directory does not necessarily mean being able to read or modify all of its documents.

    Each file has its own permissions. The permissions of the directories leading to it must also be taken into account.

## Changing file permissions

We return to our administrative account with `exit`.

We will set the Administration report's permissions to `640`.

```bash
sudo chmod 640 /srv/migration/administracion/informe.txt
sudo ls -l /srv/migration/administracion/informe.txt
```

![Assigning octal permissions to a document](../imagenes/usuarios_permisos/propiedad_permisos/modificacionPermisosSimbolicos.png)

The owner has read and write permissions, the owning group has read only and other users have no permissions.

### Symbolic notation

As well as the octal representation, `chmod` lets you change permissions using symbols.

| Symbol | Function |
| :---: | :--- |
| `u` | Owning user. |
| `g` | Owning group. |
| `o` | Other users. |
| `a` | All categories. |
| `+` | Add permissions. |
| `-` | Remove permissions. |
| `=` | Set specific permissions. |

We will temporarily add the write permission to the owning group.

```bash
sudo chmod g+w /srv/migration/administracion/informe.txt
sudo ls -l /srv/migration/administracion/informe.txt
```

![Adding the write permission to the group](../imagenes/usuarios_permisos/propiedad_permisos/añadirEscrituraGrupo.png)

We will then remove that permission.

```bash
sudo chmod g-w /srv/migration/administracion/informe.txt
sudo ls -l /srv/migration/administracion/informe.txt
```

![Removing the write permission from the group](../imagenes/usuarios_permisos/propiedad_permisos/retirarEscrituraGrupo.png)

The sequence carried out can be represented as follows:

```mermaid
flowchart TD
    A["640 - rw-r-----"] -->|chmod g+w| B["660 - rw-rw----"]
    B -->|chmod g-w| C["640 - rw-r-----"]
```

During this demonstration, the report's owning group was still `blanca`. We later reassigned it to the `administracion` group, as explained in the section on [file and directory ownership](propiedad.md).

## Initial permissions and umask

The `umask` mask plays a part in assigning permissions when new files and directories are created.

We can view its value with:

```bash
umask
umask -S
```

![Viewing the permission mask](../imagenes/usuarios_permisos/propiedad_permisos/consultaUmask.png)

In our `migration` user's session, we get the value `0002`, which removes the write permission for other users from the permissions initially requested.

| Type of resource | Usual base permissions | Result with umask 0002 |
| :--- | :---: | :---: |
| Regular file | 666 | 664 |
| Directory | 777 | 775 |

This behaviour matches the initial permissions observed on the documents created during our exercises.

!!! note "Scope of umask"

    The mask applies when new resources are created and does not change the permissions of existing files.

    The resulting permissions also depend on the permissions requested by the application that creates the resource.

## Special permissions

As well as the basic read, write and execute permissions, Linux provides special permissions that control certain behaviours of files and directories.

These mechanisms are especially useful in environments where several users work on shared resources.

| Permission | Symbolic notation | Octal value | Function |
| :--- | :---: | :---: | :--- |
| SUID | `u+s` | 4000 | Lets certain binary files run with the effective identity of their owner. |
| SGID | `g+s` | 2000 | On directories, makes new elements inherit the directory's owning group. |
| Sticky Bit | `+t` | 1000 | On shared directories, restricts the deletion and renaming of elements by other users. |

### SGID on departmental directories

In Migration's shared directories it can be useful for new documents to automatically inherit the department's group.

For example, we could apply SGID to the Administration directory:

```bash
sudo chmod g+s /srv/migration/administracion
```

The octal equivalent, keeping the 770 permissions, would be:

```bash
sudo chmod 2770 /srv/migration/administracion
```

When viewing the permissions, we might get a representation such as the following:

```text
drwxrws---
```

The letter `s` indicates that SGID is set together with the group's execute permission.

### Sticky Bit on shared directories

In a directory where several employees have write permission, the Sticky Bit restricts the deletion and renaming of elements.

For example:

```bash
sudo chmod +t /srv/migration/comun
```

With this permission, generally only the element's owner, the directory's owner or a user with the appropriate privileges can delete or rename an element.

A common example on Linux systems is the `/tmp` directory, which stores temporary files from different users.

!!! note "Protecting shared files"

    The Sticky Bit restricts certain operations on the directory's elements, but does not prevent the contents of a file from being modified if the file's own permissions allow it.

!!! warning "Scope of the examples"

    These special permissions are possible extensions to the departmental configuration.

    They were not applied during the practical checks above, so the lab screenshots keep the originally configured permissions.

## Good business practices

- Apply only the permissions each employee needs.
- Organise access through departmental groups.
- Take special care to protect resources that contain confidential information.
- Check access from ordinary accounts.
- Avoid granting `777` permissions indiscriminately.
- Review document ownership together with their permissions.

## Command summary

| Command | Purpose |
| :--- | :--- |
| `ls -l` | View permissions and ownership. |
| `chmod 770 directorio` | Set permissions using octal notation. |
| `chmod g+w archivo` | Add write permission for the owning group. |
| `chmod g-w archivo` | Remove write permission from the owning group. |
| `umask` | View the mask in octal format. |
| `umask -S` | View the mask in symbolic format. |

[Continue with administrative privileges](privilegios.md)
