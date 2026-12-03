# Modifying and managing accounts

User administration does not end when an account is created. During an employee's working life it may be necessary to update their details, change their password or temporarily restrict certain access methods.

Linux provides several tools to carry out these operations without having to delete and recreate the account.

## Modifying user information

The `usermod` command lets you modify the characteristics of an existing account.

In our lab we will update Ana's descriptive information to include her full name.

```bash
sudo usermod -c "Ana Garcia" ana
getent passwd ana
```

![Modifying and checking Ana's information](../../imagenes/usuarios_permisos/usuarios/verificacionModificacionInfo.png)

The `-c` option modifies the GECOS descriptive field.

We can see that this field has been updated, while the user name, UID, GID, home directory and shell remain the same.

### Main usermod options

| Option | Function |
| :--- | :--- |
| `-c` | Modifies the descriptive information. |
| `-l` | Changes the user name. |
| `-s` | Changes the login shell. |
| `-d` | Changes the home directory path. |
| `-g` | Changes the primary group. |
| `-aG` | Adds the user to secondary groups without removing the existing ones. |

!!! warning "Modifying accounts"

    Some changes, such as renaming the user or moving their home directory, require additional checks and may affect how their applications work.

    Before making them, it is advisable to close the user's sessions and review the consequences of the operation.

## Checking the password status

The `passwd` command with the `-S` option shows the password status of an account.

```bash
sudo passwd -S ana
```

![Checking the password status](../../imagenes/usuarios_permisos/usuarios/consultaEstadoContraseña.png)

The information returned is divided into seven fields:

| Field | Result | Meaning |
| :--- | :--- | :--- |
| User | `ana` | Account queried. |
| Status | `P` | Usable password. |
| Last change | `2026-12-01` | Date of the last password change. |
| Minimum age | `0` | Minimum days between changes. |
| Maximum age | `99999` | Maximum days of validity. |
| Warning | `7` | Days of warning before expiry. |
| Inactivity | `-1` | Inactivity period after expiry disabled. |

The main password status indicators are:

| Indicator | Meaning |
| :---: | :--- |
| `P` | Usable password. |
| `L` | Locked password. |
| `NP` | No password set. |

This procedure lets you check password information without displaying it or exposing its hash.

## Checking the expiry policy

The `chage` command lets you manage and view information about password age and expiry.

With the `-l` option we can view an account's current configuration.

```bash
sudo chage -l ana
```

![Checking the expiry policy](../../imagenes/usuarios_permisos/usuarios/consultaPoliticaCaducidad.png)

In our lab we can see that Ana has no effective expiry set for her password and no expiry date for her account.

!!! note "Password expiry and account expiry"

    Password expiry affects the validity of the credentials used for authentication.

    Account expiry affects the validity of the account itself and can be used, for example, to limit access for temporary employees.

    These settings should follow each organisation's security policies.

## Changing a password

An administrator can set a new password for an account with the following command:

```bash
sudo passwd ana
```

![Changing Ana's password](../../imagenes/usuarios_permisos/usuarios/cambioContraseña.png)

The system asks you to enter and confirm the new password.

During this procedure no characters are shown in the terminal, as a protection against someone looking over your shoulder.

!!! info "Changing your own password"

    An ordinary user can also change their own password by running `passwd` without a user name, subject to the authentication and security conditions set on the system.

## Temporarily locking a password

Imagine that we need to temporarily restrict Ana's password authentication.

To do this we will use:

```bash
sudo passwd -l ana
sudo passwd -S ana
```

![Checking the status after locking the password](../../imagenes/usuarios_permisos/usuarios/estadoContraseñaTrasBloqueo.png)

The indicator changes from `P` to `L`, confirming that the password is locked.

### Checking access

We try to access the account again from our usual user:

```bash
su - ana
```

![Authentication attempt with the locked password](../../imagenes/usuarios_permisos/usuarios/intentoAccesoTrasBloqueoContraseña.png)

The system returns an authentication failure, showing that the password no longer gives access through this procedure.

!!! warning "Scope of the lock"

    Locking a password is not necessarily the same as fully disabling an account.

    Other authentication methods, such as certain SSH keys, could keep working. Sessions that are already open are not automatically ended either.

## Unlocking the password

To restore authentication with the previous password, we use:

```bash
sudo passwd -u ana
sudo passwd -S ana
su - ana
```

![Unlocking and checking access](../../imagenes/usuarios_permisos/usuarios/desbloqueoContraseña.png)

The indicator returns to `P` and we can see that Ana can authenticate again.

```mermaid
flowchart TD
    A["Usable password - P"] -->|passwd -l| B["Locked password - L"]
    B --> C["Password authentication fails"]
    B -->|passwd -u| D["Usable password - P"]
    D --> E["Authentication available again"]
```

Throughout this procedure the user account, its home directory, its files and its identifiers are kept.

## Command summary

| Command | Purpose |
| :--- | :--- |
| `sudo usermod -c "Nombre" usuario` | Modify the descriptive information. |
| `sudo passwd -S usuario` | Check the password status. |
| `sudo chage -l usuario` | View expiry information. |
| `sudo passwd usuario` | Set a new password. |
| `sudo passwd -l usuario` | Lock the password. |
| `sudo passwd -u usuario` | Unlock the password. |

[Continue with deleting accounts and retaining data](eliminacion.md)
