# Group management

In a business environment, different employees may need to access the same documents, applications and resources.

Linux lets you organise accounts into groups, making permission management easier and avoiding the need to configure each user's access individually.

## Primary group and secondary groups

Each user has a primary group, identified by a GID, and may also belong to one or more secondary groups.

| Type of group | Characteristics |
| :--- | :--- |
| Primary group | Group initially associated with the user's account. It is usually used when creating files, unless other settings apply. |
| Secondary groups | Additional groups that make it possible to share resources and assign certain permissions. |

In our lab we will use three accounts to represent employees from different Migration departments.

```bash
id ana
id alberto
id blanca
```

![Initial identification of the employees](../imagenes/usuarios_permisos/grupos/comprobacionCuentas.png)

Initially, each employee belongs to their private group and to the secondary group `users`.

## Creating departmental groups

The `groupadd` command creates new groups on the system.

We will create a group for each department of our company.

```bash
sudo groupadd administracion
sudo groupadd soporte
sudo groupadd rrhh
```

![Creating the departmental groups](../imagenes/usuarios_permisos/grupos/creacionGruposDepartamentos.png)

To verify that they have been created, we will view their records with `getent`.

```bash
getent group administracion
getent group soporte
getent group rrhh
```

![Checking the groups created](../imagenes/usuarios_permisos/grupos/comprobacionGruposDepartamentos.png)

The system has assigned a different numeric identifier to each group.

| Department | Group | GID |
| :--- | :--- | :--- |
| Administration | `administracion` | 1005 |
| Technical support | `soporte` | 1006 |
| Human Resources | `rrhh` | 1007 |

For now, the records contain no explicit members.

## Adding users to groups

To organise employees according to their roles, we will use the `usermod` command with the `-aG` options.

```bash
sudo usermod -aG administracion blanca
sudo usermod -aG soporte alberto
sudo usermod -aG rrhh ana
```

![Adding the employees to their departments](../imagenes/usuarios_permisos/grupos/incorporacionEmpleadosDepartamentos.png)

| Option | Function |
| :--- | :--- |
| `-a` | Adds new memberships while keeping the existing ones. |
| `-G` | Specifies the user's secondary groups. |

!!! warning "Take care when modifying groups"

    Using the `-G` option without `-a` can replace the user's list of secondary groups, removing memberships they may need for their work.

### Checking membership

We can verify the changes by checking each employee's identity.

```bash
id ana
id alberto
id blanca
```

![Checking each employee's groups](../imagenes/usuarios_permisos/grupos/comprobacionIncorporacion.png)

We can also view the explicit members of each group directly.

```bash
getent group administracion
getent group soporte
getent group rrhh
```

![Viewing the members of the departmental groups](../imagenes/usuarios_permisos/grupos/consultaRegistrosGrupos.png)

The resulting organisation of our company is as follows:

```mermaid
flowchart TD
    A["Migration"] --> B["Administration"]
    A --> C["Technical support"]
    A --> D["Human Resources"]
    B --> E["Group administracion - GID 1005"]
    C --> F["Group soporte - GID 1006"]
    D --> G["Group rrhh - GID 1007"]
    E --> H["blanca"]
    F --> I["alberto"]
    G --> J["ana"]
```

This arrangement will later let us configure access to each department's documents.

## Belonging to several groups

An employee may need to work with other departments while still belonging to their usual group.

In our lab we will simulate that Alberto, from the Technical support department, needs to work temporarily with Administration.

```bash
sudo usermod -aG administracion alberto
id alberto
getent group administracion
```

![Adding Alberto to a second departmental group](../imagenes/usuarios_permisos/grupos/pertenenciaVariosDepartamentos.png)

The results show that Alberto belongs to both the `soporte` and `administracion` groups, while keeping his previous memberships.

```mermaid
flowchart TD
    A["administracion"] --- B["blanca"]
    A --- C["alberto"]
    D["soporte"] --- C
```

This makes it possible to manage access to the resources of different departments without creating additional accounts for the same employee.

## Removing users from a group

Once the collaboration is over, we can remove Alberto from the `administracion` group.

To do this we will use the `gpasswd` command with the `-d` option.

```bash
sudo gpasswd -d alberto administracion
id alberto
getent group administracion
```

![Removing Alberto from the Administration group](../imagenes/usuarios_permisos/grupos/retiradaEmpleadoGrupo.png)

The checks confirm that Alberto no longer belongs to the `administracion` group, but keeps his account, his primary group and his membership of the Technical support department.

!!! info "When changes take effect"

    Changes to secondary groups normally take effect when a new session is started.

    A session that was already open might temporarily keep the groups it had when it started.

## Other administration operations

As well as creating groups and managing their members, Linux provides tools to modify or delete existing groups.

| Command | Purpose |
| :--- | :--- |
| `sudo groupmod -n nuevo antiguo` | Rename a group. |
| `sudo groupdel grupo` | Delete an existing group, provided it is not an account's primary group. |
| `groups usuario` | View the names of a user's groups. |

Before deleting a group, it is important to review the resources associated with it, since they may keep its GID even after the group no longer exists.

## Application in the business environment

Organising users into groups makes it easier to assign permissions according to each employee's responsibilities.

Instead of configuring access to each document individually, we can associate resources with departmental groups and manage user membership according to their roles.

!!! tip "Principle of least privilege"

    Each employee should belong only to the groups they need to do their work.

    Temporary memberships should be reviewed and removed when they are no longer needed.

## Command summary

| Command | Purpose |
| :--- | :--- |
| `sudo groupadd grupo` | Create a group. |
| `getent group grupo` | View a group's record. |
| `sudo usermod -aG grupo usuario` | Add a user to a secondary group. |
| `sudo gpasswd -d usuario grupo` | Remove a user from a group. |
| `id usuario` | View the user's identifiers and groups. |
| `groups usuario` | View the names of their groups. |
| `sudo groupmod` | Modify a group. |
| `sudo groupdel grupo` | Delete a group. |
