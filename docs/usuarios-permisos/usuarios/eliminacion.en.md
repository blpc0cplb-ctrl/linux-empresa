# Deleting accounts and retaining data

When an employee leaves an organisation, their account may no longer be needed. However, the documents produced during their work may still be relevant to the company.

For this reason, before deleting an account we should consider what information needs to be kept, who will be responsible for it and which resources can be safely deleted.

## Preparing the scenario

In our lab we will use the `temporal` account, created earlier to represent an employee on a fixed-term contract.

From this account we have created a working document called `informe.txt`.

![Working document of the temporary employee](../../imagenes/usuarios_permisos/usuarios/infoPruebaEmpTemporal.png)

We will simulate the end of their contract, keeping the documentation they have produced.

## Preliminary checks

Before deleting an account, we should check that it is no longer carrying out tasks on the system.

```bash
pgrep -a -u temporal
```

The `pgrep` command finds running processes. The `-u` option filters processes by effective user and `-a` shows their identifier and command line.

If it returns no results, no processes have been found with that effective identity.

We will also check the ownership of the document before deleting the account:

```bash
sudo ls -l /home/temporal/informe.txt
sudo ls -ln /home/temporal/informe.txt
```

![Comparing ownership by names and by identifiers](../../imagenes/usuarios_permisos/usuarios/comrpobacionPropiedadEmpTemporal.png)

The `-n` option shows the numeric identifiers of the owner and group instead of their names.

In our case, both identifiers have the value 1002.

## Deleting an account while keeping its files

On Debian we can use `deluser` to delete local accounts.

```bash
sudo deluser temporal
```

![Deleting the temporal account](../../imagenes/usuarios_permisos/usuarios/eliminacionEmpTemporal.png)

With this tool's default configuration, the home directory and its documents are kept.

### Verifying the deletion

```bash
getent passwd temporal
id temporal
getent group temporal
```

![Checking that the user and their group have been deleted](../../imagenes/usuarios_permisos/usuarios/comprobacionEliminacionCuentaTemporal.png)

The results confirm that the system no longer recognises the `temporal` account or its private group.

### Checking the documents kept

```bash
sudo ls -ld /home/temporal
sudo ls -l /home/temporal/informe.txt
sudo cat /home/temporal/informe.txt
```

![Checking that the data has been kept](../../imagenes/usuarios_permisos/usuarios/comprobacionConservacionDatosEmpTemporal.png)

Although the account has gone, both its home directory and the document still exist.

However, the system now shows the numeric identifiers of the owner and group, since it can no longer associate them with their former names.

| Element | Before deletion | After deletion |
| :--- | :--- | :--- |
| Account | `temporal` | Does not exist |
| Private group | `temporal` | Does not exist |
| Home directory | Exists | Kept |
| Document | Exists | Kept |
| Owner UID | 1002 | 1002 |
| Owner GID | 1002 | 1002 |
| Document permissions | 664 | 664 |

## Orphaned files

When a file keeps a UID or GID that no longer corresponds to an identity known to the system, it may be left without a recognised owning user or group.

These elements are usually called orphaned files.

```mermaid
flowchart TD
    A["User temporal - UID 1002"] --> B["Document owned by UID 1002"]
    A -->|Account deletion| C["Non-existent user"]
    B --> D["Document kept with UID 1002"]
    C -.->|No associated identity| D
```

### Finding orphaned elements

With the `find` command we can locate these elements within a given path.

```bash
sudo find /home/temporal -nouser -ls
sudo find /home/temporal -nogroup -ls
```

![Finding orphaned files and directories](../../imagenes/usuarios_permisos/usuarios/localizacionElementosHuerfanos.png)

| Option | Function |
| :--- | :--- |
| `-nouser` | Finds elements without a recognised owning user. |
| `-nogroup` | Finds elements without a recognised owning group. |
| `-ls` | Shows detailed information about the elements found. |

In our lab we found both the working document and other files and directories that belonged to the former employee.

!!! warning "Reuse of identifiers"

    If the same UID or GID is later assigned to another account or group, it could gain access to the files kept, depending on their permissions and the directories that contain them.

    For this reason, it is important to review and reassign resource ownership after an employee leaves.

## Reassigning ownership

To keep the documentation under the responsibility of the lab administrator, we will transfer ownership of the files to the user `migration`.

```bash
sudo chown -R migration:migration /home/temporal
```

![Reassigning ownership of the directory](../../imagenes/usuarios_permisos/usuarios/reasignacionPropiedad.png)

The `chown` command changes the ownership of files and directories.

The `-R` option applies the change recursively, and the expression `migration:migration` sets the new owning user and owning group.

### Checking the new ownership

```bash
ls -ld /home/temporal
ls -l /home/temporal/informe.txt
ls -ln /home/temporal/informe.txt
```

![Checking the new ownership](../../imagenes/usuarios_permisos/usuarios/comprobacionNuevaPropiedad.png)

The results show that both the directory and the document now have UID and GID 1000, corresponding to `migration`.

We can also check for elements without a recognised owner or group in a single command:

```bash
sudo find /home/temporal \( -nouser -o -nogroup \) -ls
```

![Checking for orphaned elements](../../imagenes/usuarios_permisos/usuarios/comprobacionElemHuerfanoInexistente.png)

The absence of results indicates that no orphaned elements have been found within the path examined.

## Archiving business documentation

Once ownership has been reassigned, we will move the data kept to a location intended for archiving former employees' documentation.

```bash
mkdir -p ~/archivo-empleados
sudo mv /home/temporal /home/migration/archivo-empleados/
```

We then check its new location and contents:

```bash
ls -ld ~/archivo-empleados/temporal
ls -l ~/archivo-empleados/temporal/informe.txt
cat ~/archivo-empleados/temporal/informe.txt
```

![Archiving and checking the documentation kept](../../imagenes/usuarios_permisos/usuarios/ArchivarDirectEmpTemporal.png)

The resulting structure is as follows:

```text
/home/migration/
└── archivo-empleados/
    └── temporal/
        └── informe.txt
```

!!! info "Data retention in the company"

    In this lab we used the administrator's home directory to simplify the procedure.

    In a real organisation, the documentation should be moved to protected corporate storage, applying the relevant access, data retention and backup policies.

## Deleting an account and its home directory

In certain situations it may be necessary to delete both the account and the files in its home directory.

To try this procedure we will create a separate lab account.

```bash
sudo adduser prueba-baja
```

![Creating a test account](../../imagenes/usuarios_permisos/usuarios/creacionCuentaPrueba.png)

From this account we create a disposable document:

```bash
su - prueba-baja
echo "Documento prescindible de laboratorio" > prueba.txt
ls -l prueba.txt
exit
```

![Creating a disposable document](../../imagenes/usuarios_permisos/usuarios/creacionDocumentoPrueba.png)

### Preliminary checks

```bash
pgrep -a -u prueba-baja
getent passwd prueba-baja
sudo ls -la /home/prueba-baja
```

![Checks before deleting the account](../../imagenes/usuarios_permisos/usuarios/comprobacionUsPrueba.png)

In our lab we observed two relevant situations:

- Some services associated with the user may remain active for a while after their shell ends.
- The new account has received UID and GID 1002, previously assigned to the employee `temporal`.

This second result shows that numeric identifiers can be reused after an account is deleted.

!!! note "Processes associated with the user"

    Before deleting an account, it is advisable to check its active processes and sessions again. If necessary, they should be ended in a controlled way.

### Permanent deletion

The `--remove-home` option requests the deletion of the account together with its home directory and its local mailbox, if any.

```bash
sudo deluser --remove-home prueba-baja
```

We then check the result:

```bash
getent passwd prueba-baja
getent group prueba-baja
ls -ld /home/prueba-baja
```

![Deleting and checking the test account](../../imagenes/usuarios_permisos/usuarios/eliminacionCuentaPrueba.png)

The results confirm that the account, its private group and its home directory no longer exist.

!!! danger "Deleting information"

    The `--remove-home` option deletes the files in the home directory.

    Before using it, we must check that there is no information that needs to be kept.

    This procedure does not guarantee the deletion of the user's other files scattered across different locations on the system.

## Comparing the procedures

| Feature | `deluser usuario` | `deluser --remove-home usuario` |
| :--- | :--- | :--- |
| Deletes the account | Yes | Yes |
| Keeps the home directory | Yes, by default | No |
| Keeps the documents in home | Yes, by default | No |
| May leave orphaned files | Yes | Yes, outside home |
| Requires reviewing the data first | Yes | Yes |

## Good practices when an employee leaves

```mermaid
flowchart TD
    A["Employee leaves"] --> B["Review sessions and processes"]
    B --> C["Identify information that must be kept"]
    C --> D["Transfer and protect the necessary data"]
    D --> E["Delete the account"]
    E --> F["Verify the deletion and review ownership"]
```

Deleting an account should be understood as part of an administration and security procedure, not just as running a command.

Handling departures properly protects business information and prevents improper access related to the reuse of identifiers.

## Command summary

| Command | Purpose |
| :--- | :--- |
| `pgrep -a -u usuario` | View processes associated with the effective user. |
| `sudo deluser usuario` | Delete a local account. |
| `sudo deluser --remove-home usuario` | Delete the account and its home directory. |
| `ls -ln archivo` | View ownership by UID and GID. |
| `find ruta -nouser -ls` | Find elements without a recognised owning user. |
| `find ruta -nogroup -ls` | Find elements without a recognised owning group. |
| `sudo chown -R usuario:grupo ruta` | Reassign ownership recursively. |

[Back to managing local users](index.md)
