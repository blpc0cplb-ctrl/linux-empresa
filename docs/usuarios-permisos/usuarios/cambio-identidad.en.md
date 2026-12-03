# Switching identity and user environment

In Linux you can temporarily work with another user's identity without closing the current graphical session.

This is especially useful for system administrators, since it lets them check that accounts work, reproduce incidents and verify access to resources from the point of view of different employees.

## Switching user with su

The `su` command (Substitute User) runs a shell with another user's identity.

In our lab we will access Ana's account from our usual `migration` account.

```bash
su - ana
```

![Switching identity to the user Ana](../../imagenes/usuarios_permisos/usuarios/cambioUsuAna.png)

The system asks for Ana's password and, once the user has been authenticated, the terminal prompt changes.

We can see that the user name changes, but the computer name (`mkdocs`) stays the same, since we are still working on the same system.

### Difference between su and su -

| Feature | `su ana` | `su - ana` |
| :--- | :--- | :--- |
| Changes the user's identity | Yes | Yes |
| Starts a login shell | No | Yes |
| Moves to the user's home directory | No | Yes |
| Prepares an environment similar to a login | Not completely | Yes |

In our exercises we will use `su -` to reproduce the employee's working environment more fully.

## Checking the identity and the environment

Once the switch has been made, we can verify our identity and the characteristics of the new environment with the following commands:

```bash
whoami
id
pwd
echo $HOME
```

![Checking Ana's identity and environment](../../imagenes/usuarios_permisos/usuarios/comprobacionIdentAna.png)

The results confirm that we are working with Ana's account.

| Command | Result | Interpretation |
| :--- | :--- | :--- |
| `whoami` | `ana` | Effective identity of the user. |
| `id` | UID 1001 and GID 1001 | Identifiers and group membership. |
| `pwd` | `/home/ana` | Current working directory. |
| `echo $HOME` | `/home/ana` | Home directory associated with the user's environment. |

!!! note "Current directory and home directory"

    Although `pwd` and `echo $HOME` return the same result in this example, they represent different concepts.

    If Ana moves to another directory, the output of `pwd` will change, while the `$HOME` variable will still identify her home directory.

## Viewing recorded sessions

We can check the recorded sessions with:

```bash
who
```

![Viewing sessions after switching identity](../../imagenes/usuarios_permisos/usuarios/whoAna.png)

In our lab, both the previous `migration` entries and a new entry for Ana appear, associated with the pseudo-terminal `pts/0`.

This shows that switching identity has not replaced or closed the original session.

The way sessions opened with `su` are recorded may vary depending on the system configuration.

## The user's personal environment

Each user has their own home directory, where they can store documents, preferences and configuration files.

To view its contents, including hidden files, we use:

```bash
ls -la
```

![Initial contents of Ana's home directory](../../imagenes/usuarios_permisos/usuarios/contenidoDirectAna.png)

Among the elements found we can highlight:

| Element | Function |
| :--- | :--- |
| `.bashrc` | Bash configuration for interactive non-login shells. |
| `.bash_logout` | Commands that can run when a Bash login shell ends. |
| `.profile` | Login environment configuration. |
| `.local` | Directory for certain user-specific data and files. |
| `.face` | Image associated with the user's profile. |
| `.face.icon` | Symbolic link to the profile image. |

Some of these elements come from the `/etc/skel` template, while others may be generated at login.

## Creating files with the new identity

To see how the user's identity affects resource ownership, we will create a test document from Ana's account.

```bash
touch documento_ana.txt
ls -l documento_ana.txt
```

![Checking the ownership of the document created](../../imagenes/usuarios_permisos/usuarios/comprobacionPropiedadDocumento.png)

The result shows that both the owning user and the owning group of the file are `ana`.

```mermaid
flowchart TD
    A["User ana - UID 1001"] -->|Creates| B["documento_ana.txt"]
    B --> C["Owner: ana"]
    B --> D["Owning group: ana"]
```

In this example, Linux automatically assigned ownership of the document according to the identity used to create it and the characteristics of the directory.

!!! info "Ownership and permissions"

    File ownership is directly related to access control over resources.

    In the following sections we will study how to view and change these properties, as well as the associated permissions.

## Returning to the original identity

To end the shell started with `su` and return to our usual account, we run:

```bash
exit
whoami
```

![Returning to and checking the original identity](../../imagenes/usuarios_permisos/usuarios/regresoMigration.png)

The result confirms that we are working as `migration` again.

```mermaid
flowchart TD
    A["Original shell: migration"] -->|su - ana| B["New shell: ana"]
    B --> C["Working as Ana"]
    C -->|exit| D["Back to migration"]
```

The original shell remains available throughout the procedure, so there is no need to close the terminal or restart the computer.

## Command summary

| Command | Purpose |
| :--- | :--- |
| `su usuario` | Switch identity. |
| `su - usuario` | Switch identity by starting a login shell. |
| `whoami` | View the effective identity. |
| `id` | View the user's identifiers and groups. |
| `echo $HOME` | Show the home directory defined in the environment. |
| `who` | View recorded sessions. |
| `exit` | End the current shell. |

[Continue with modifying and managing accounts](gestion-cuentas.md)
