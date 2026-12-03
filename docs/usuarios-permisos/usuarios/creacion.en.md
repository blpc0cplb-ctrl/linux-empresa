# Creating local accounts

In a business environment, each employee should have an individual account that identifies their actions, organises access to resources and sets the permissions that match their role.

On Debian we can create local accounts with two main tools: `adduser` and `useradd`.

## Preliminary checks

Before creating an account, it is advisable to check that no user with the same name already exists.

In our lab we will create an account for Ana, an employee in Migration's Administration department.

```bash
getent passwd ana
```

![Checking whether the account exists](../../imagenes/usuarios_permisos/usuarios/comprobacionCuentaInexistente.png)

The absence of results means that the system has not found an account with that name.

!!! info "Administrative privileges"

    Creating users requires administrative privileges. In our lab we will use the `migration` account, which is authorised to run commands with `sudo`.

## Creating users with adduser

The `adduser` command makes it easy to create accounts through an interactive procedure.

```bash
sudo adduser ana
```

During the process, the system asks for a password and lets you enter additional information, such as the employee's full name.

![Interactive creation of Ana's account](../../imagenes/usuarios_permisos/usuarios/creacionCuentaAna.png)

With Debian's usual configuration, this procedure carries out the following operations:

- Creates the user record and assigns an available UID.
- Creates a primary group associated with the account.
- Creates the user's home directory.
- Copies the initial files from `/etc/skel`.
- Asks for a password and descriptive details.

```mermaid
flowchart TD
    A["sudo adduser ana"] --> B["Account creation"]
    A --> C["Primary group creation"]
    A --> D["Home directory creation"]
    A --> E["Password setup"]
    D --> F["Copy of files from /etc/skel"]
```

!!! tip "Employee information"

    It is advisable to use user names that follow the company's naming criteria and to give each employee an individual account.

## Verifying the account created

Once the procedure has finished, we should check that the account has been created correctly.

### Identifiers and group membership

```bash
id ana
```

![Ana's identifiers and groups](../../imagenes/usuarios_permisos/usuarios/idAna.png)

The system has assigned Ana UID 1001 and a primary group with the same name, whose GID is also 1001.

In addition, on our installation she has automatically been added to the secondary group `users`.

### User record

```bash
getent passwd ana
```

![Viewing Ana's record](../../imagenes/usuarios_permisos/usuarios/getentAna.png)

This query lets us verify the identifiers, the descriptive information, the home directory and the assigned shell.

### Primary group

```bash
getent group ana
```

![Viewing Ana's primary group](../../imagenes/usuarios_permisos/usuarios/getentGroupAna.png)

The result confirms that the private group `ana` has been created, with GID 1001.

### Home directory

```bash
ls -ld /home/ana
```

![Checking Ana's home directory](../../imagenes/usuarios_permisos/usuarios/lsHomeAna.png)

We can see that the directory belongs to the user `ana` and the group `ana`.

The permissions `drwx------` indicate that, initially, only its owner has read, write and access permissions on the directory, notwithstanding the system's administrative privileges.

We will study these permissions in more depth in the following sections.

## Creating users with useradd

Linux also provides the `useradd` command, a lower-level tool that lets you specify an account's characteristics through various options.

To see how it works, we will simulate the arrival of a temporary employee.

### Preliminary check

```bash
getent passwd temporal
```

![Checking the temporary account](../../imagenes/usuarios_permisos/usuarios/getentTemporal.png)

### Creating the account

```bash
sudo useradd -m -U -s /bin/bash -c "Empleado temporal" temporal
```

![Creating an account with useradd](../../imagenes/usuarios_permisos/usuarios/añadirEmpleadoTemporal.png)

The options used define the characteristics of the new account.

| Option | Function |
| :--- | :--- |
| `-m` | Creates the user's home directory. |
| `-U` | Creates a group with the same name as the user. |
| `-s /bin/bash` | Sets Bash as the login shell. |
| `-c "Empleado temporal"` | Adds descriptive information to the account ("temporary employee"). |
| `temporal` | Name of the account to be created. |

Unlike `adduser`, this procedure does not ask for the details interactively.

### Verifying the account

```bash
id temporal
getent passwd temporal
ls -ld /home/temporal
sudo passwd -S temporal
```

![Checking the account created with useradd](../../imagenes/usuarios_permisos/usuarios/comprobacionEmpTemporal.png)

The results confirm that the account has been created with UID 1002, its primary group and its home directory.

However, checking the password status returns the `L` indicator, which means that the password is locked.

### Setting the password

To allow password authentication, we will use:

```bash
sudo passwd temporal
```

We then check its status:

```bash
sudo passwd -S temporal
```

![Setting and checking the password](../../imagenes/usuarios_permisos/usuarios/contraseñaEmpTemporal.png)

The indicator changes from `L` to `P`, which confirms that the account now has a usable password.

!!! note "Creation and authentication"

    Creating an account and enabling password authentication for it are different operations. An account can exist on the system without yet having a usable password.

## Comparing adduser and useradd

| Feature | `adduser` | `useradd` |
| :--- | :--- | :--- |
| Level of abstraction | Higher. | Lower. |
| Usual procedure | Interactive. | Through options. |
| Home directory | Usually created automatically on Debian. | Can be requested with `-m`. |
| Private group | Usually created automatically. | Can be requested with `-U`. |
| Password | Requested during the usual procedure. | Can be set afterwards with `passwd`. |
| Practical use | Creating accounts manually. | Command-line administration and automation. |

In our lab we also observed that `adduser` automatically added Ana to the secondary group `users`, while the `temporal` account, created with `useradd`, initially belongs only to its primary group.

These differences depend on how the tools are configured and are not necessarily the same in every distribution.

## The home directory and initial files

The `/etc/skel` directory acts as a template for the home directories of new accounts.

It may contain terminal configuration files, initial preferences and other elements that are copied when the home directory is created.

```mermaid
flowchart TD
    A["/etc/skel"] -->|Initial copy| B["/home/ana"]
    A -->|Initial copy| C["/home/temporal"]
    B --> D["Ana's personal environment"]
    C --> E["Temporary employee's environment"]
```

In a company, this mechanism can be used to provide common initial settings for new employees.

## Command summary

| Command | Purpose |
| :--- | :--- |
| `getent passwd usuario` | Check whether an account exists and view its details. |
| `sudo adduser usuario` | Create an account through an interactive procedure. |
| `sudo useradd [opciones] usuario` | Create an account specifying its characteristics. |
| `sudo passwd usuario` | Set or change the password. |
| `id usuario` | View the user's identifiers and groups. |
| `ls -ld /home/usuario` | Check the home directory and its ownership. |

[Continue with switching identity and user environment](cambio-identidad.md)
