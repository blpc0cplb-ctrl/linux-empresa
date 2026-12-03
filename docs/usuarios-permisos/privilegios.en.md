# Administrative privileges

In Linux there are operations that require special privileges, such as creating users, installing programs, modifying configuration files or managing system services.

Separating ordinary tasks from administrative ones is a fundamental security measure.

## The root user

The `root` user is Linux's traditional administration account and has UID 0.

It can carry out operations that are normally restricted for ordinary users.

| Ordinary user | root user |
| :--- | :--- |
| Works with limited permissions. | Has administrative privileges. |
| Uses authorised resources. | Can administer system resources. |
| Carries out everyday work tasks. | Manages users, services and configuration. |

In a business environment, it is not advisable to use the `root` account permanently for everyday tasks.

## Administration with sudo

The `sudo` command lets you run operations with the identity and privileges of another user, usually `root`, provided you are authorised to do so.

During our exercises we have used this tool for operations such as:

```bash
sudo adduser ana
sudo groupadd administracion
sudo chown blanca:administracion /srv/migration/administracion
sudo chmod 770 /srv/migration/administracion
```

This way, we can work normally with an ordinary account and elevate privileges when an administrative operation requires it.

## Checking authorisations

The `sudo -l` command shows which operations the user can perform with `sudo`.

```bash
sudo -l
```

![Checking administrative privileges](../imagenes/usuarios_permisos/usuarios/comprobarPrivilAdministvos.png)

In our lab, the user `migration` has the following authorisation:

```text
(ALL : ALL) ALL
```

| Element | Meaning |
| :--- | :--- |
| First `ALL` | Can run commands as any user. |
| Second `ALL` | Can use any execution group authorised by the rule. |
| Last `ALL` | Can run any command. |

This configuration grants broad administrative privileges to our lab account.

## Difference between belonging to sudo and using sudo

Belonging to the `sudo` group does not mean that the user permanently has `root` privileges.

During the permissions exercises, we tried to view the Administration report from the `migration` account.

```bash
ls -l /srv/migration/administracion/informe.txt
```

```text
ls: no se puede acceder a '/srv/migration/administracion/informe.txt': Permiso denegado
```

The system denied access (the message means "cannot access ... Permission denied") because `migration` was not the owner of the directory and did not belong to the `administracion` group.

Using `sudo`, we were able to view it with the necessary privileges.

```bash
sudo ls -l /srv/migration/administracion/informe.txt
```

![Viewing the document using sudo](../imagenes/usuarios_permisos/propiedad_permisos/modificacionPermisosSimbolicos.png)

```mermaid
flowchart TD
    A["User migration"] --> B["ls -l"]
    A --> C["sudo ls -l"]
    B --> D["Ordinary permissions"]
    C --> E["Elevated privileges"]
    D --> F["Access denied"]
    E --> G["Access granted"]
```

This result shows that administrative privileges must be used explicitly when they are needed.

## Difference between su and sudo

In earlier sections we also used the `su` command to switch identity.

| Command | Purpose |
| :--- | :--- |
| `su - usuario` | Start a shell with another user's identity. |
| `sudo comando` | Run a specific operation with the authorised privileges. |
| `sudo -l` | View the available authorisations. |

Both tools let you work with different identities, but they meet different needs.

## Configuring administrative authorisations

`sudo` authorisations are mainly managed through the `/etc/sudoers` file and the additional files in the `/etc/sudoers.d/` directory.

When these settings need to be changed, a tool such as `visudo` should be used, since it checks the syntax before saving the changes.

### Delegating administrative tasks

In an organisation, not every employee in the technical department needs full administrative privileges.

`sudo` rules make it possible to specify which users or groups can run certain operations and with which identity they must do so.

To view or change these authorisations in a controlled way, use:

```bash
sudo visudo
```

This tool checks the configuration syntax and helps avoid errors that could block administrative access.

Delegating specific tasks makes it possible to apply the principle of least privilege without granting unlimited access to the system.

!!! warning "Administrative configuration"

    An incorrect change to the authorisations may prevent administrative tasks from being carried out or grant unnecessary privileges.

    In our lab we will keep the existing configuration.

## Principle of least privilege

The principle of least privilege states that each user should have only the permissions needed to carry out their duties.

In our simulated company, responsibilities are distributed as follows:

| Account | Role | Privileges |
| :--- | :--- | :--- |
| `migration` | Lab administration | Administrative authorisation through sudo. |
| `blanca` | Business administration | Ordinary account with departmental access. |
| `alberto` | Technical support | Ordinary account with departmental access. |
| `ana` | Human Resources | Ordinary account with departmental access. |

Belonging to a business department does not necessarily mean having administrative privileges over the operating system.

## Good practices

- Use ordinary accounts for everyday work.
- Use `sudo` only when necessary.
- Avoid sharing administrative accounts.
- Review the authorisations granted regularly.
- Check commands before running them with elevated privileges.

Properly managing identities, groups, ownership and permissions provides a secure foundation for bringing Linux into a business environment.

[Back to Users, groups and permissions](index.md)
[Continue with system administration](../administracion/index.md)
