# Identifying and looking up users

Linux uses user accounts to identify the people and services that work with the system. Each account has a numeric identifier and belongs to at least one primary group.

## Identifying the current user

The `whoami` command tells us the effective identity we are working with.

```bash
whoami
```

![Identifying the current user](../../imagenes/usuarios_permisos/usuarios/whoamiMigration.png)

In our lab, the result confirms that we are using the `migration` account.

## User and group identifiers

The `id` command provides more detailed information about the user's identity and the groups they belong to.

```bash
id
```

![Viewing UID, GID and groups](../../imagenes/usuarios_permisos/usuarios/idMigration.png)

In the output we can distinguish the following elements:

| Element | Meaning |
| :--- | :--- |
| UID (User Identifier) | Numeric identifier of the user. |
| GID (Group Identifier) | Numeric identifier of their primary group. |
| Groups | List of the primary group and secondary groups. |

In our case, the user `migration` has UID 1000 and belongs to the primary group `migration`, whose GID is also 1000.

!!! note "Users and groups"

    Even if the UID and GID match, they represent different entities. The first identifies a user and the second identifies a group.

## Viewing groups

The `groups` command shows the names of the groups the current user belongs to.

```bash
groups
```

![Groups of the migration user](../../imagenes/usuarios_permisos/usuarios/groupsMigration.png)

Among the groups returned we find `sudo`, related to the ability to perform administrative operations depending on the system configuration.

We will study group management and administrative privileges in their own sections.

## Viewing sessions

With the `who` command we can view the login sessions recorded on the system.

```bash
who
```

![Viewing recorded sessions](../../imagenes/usuarios_permisos/usuarios/whoMigration.png)

The output shows the user name, the associated terminal or seat, and the login date and time.

In our lab the entries `seat0` and `tty2` appear, related to Debian's graphical environment.

## Viewing user records

The `getent` command lets you query various system databases, including the information about user accounts.

```bash
getent passwd migration
```

![Viewing the migration record](../../imagenes/usuarios_permisos/usuarios/getentMigration.png)

The result consists of seven fields separated by colons:

| Field | Value obtained | Meaning |
| :--- | :--- | :--- |
| User | `migration` | Account name. |
| Password | `x` | Password information stored separately. |
| UID | `1000` | User identifier. |
| GID | `1000` | Primary group identifier. |
| GECOS | `migration,,,` | Descriptive information about the account. |
| Home | `/home/migration` | Home directory. |
| Shell | `/bin/bash` | Assigned command interpreter. |

!!! info "Password protection"

    Local password information is stored securely in `/etc/shadow`, whose access is restricted. The `x` character in the record does not represent the user's password.

### Difference between getent and reading files directly

We can also read the information stored in the `/etc/passwd` file directly.

```bash
grep '^migration:' /etc/passwd
```

![Reading the passwd file directly](../../imagenes/usuarios_permisos/usuarios/consultaUsuLocales.png)

Although both procedures return the same result in our lab, there is an important difference:

- `grep` reads the contents of the local file directly.
- `getent` uses the information sources configured through NSS (Name Service Switch).

```mermaid
flowchart TD
    A["grep /etc/passwd"] --> C["Local accounts"]
    B["getent passwd"] --> D["NSS"]
    D --> C
    D -.-> E["LDAP directory"]
```

This difference will be especially relevant when we add centralised identity management with OpenLDAP.

## Viewing group records

We can also use `getent` to look up group information.

```bash
getent group migration
getent group sudo
```

![Viewing the primary group](../../imagenes/usuarios_permisos/usuarios/consultaGrupoPrincipal.png)

![Viewing the sudo group](../../imagenes/usuarios_permisos/usuarios/consultaGrupoAdminists.png)

Group records contain four fields: name, password field, GID and list of explicit members.

In the `migration` group the list is empty, because membership of the primary group is established through the GID in the user's record.

On the other hand, `migration` appears explicitly as a member of the secondary group `sudo`.

## Command summary

| Command | Purpose |
| :--- | :--- |
| `whoami` | Identify the effective user. |
| `id` | View UID, GID and groups. |
| `groups` | Show the names of the groups. |
| `who` | View recorded sessions. |
| `getent passwd usuario` | View a user's record. |
| `getent group grupo` | View a group's record. |

[Continue with creating local accounts](creacion.md)
