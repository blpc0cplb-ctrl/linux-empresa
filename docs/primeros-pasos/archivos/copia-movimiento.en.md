# Copying, moving and renaming files and directories

In the previous sections we created **Migration**'s working structure and learned to enter and view information in our documents. Now we are going to **copy files and folders, change names and move documents between directories**, checking in each case what happens to the original.

These operations are common in a company: they let you prepare working versions, reorganise documentation and keep duplicates before making changes. To understand them we will use the files that already exist in the lab, without starting from scratch.

!!! info "Practice environment"
    We are working on **Debian GNU/Linux 13**, with the user `migration`, inside `/home/migration/migration-lab`. The documents and the staff and inventory data are **fictitious**. We start from `administracion/empleados.txt`, `informatica/inventario.csv` and `proyectos/2026/migracion-linux/documentacion/plan.md`, prepared in the previous exercises.

## 1. Preparing the environment and distinguishing the operations

Before we start, we go to the main lab folder:

```bash
cd ~/migration-lab
```

Although **copying**, **moving** and **renaming** may seem similar, their results are different:

| Operation | Main command | What happens to the original file? |
| --- | --- | --- |
| Copy | `cp` | It stays where it is and another file is created. |
| Copy a directory | `cp -r` | The original directory remains and its contents are copied. |
| Rename | `mv` | The file still exists, but with a different name. |
| Move | `mv` | The file goes to the destination and is no longer in the previous location. |

!!! tip "How to read the examples"
    We run the commands **from `~/migration-lab`**, unless stated otherwise. Paths that start with `administracion/`, `informatica/` or `copias-seguridad/` are **relative** to that directory.

## 2. Copying a file with `cp`

### 2.1. Creating a copy of the staff record

Imagine that we need to keep a duplicate of Migration's employee record. We use the `cp` command (*copy*):

```bash
cp administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

![Copying the staff record with cp](../../imagenes/archivos_linux/copiaArchivo.png)

*Figure 1. Creating `empleados-respaldo.txt` from the administration document.*

Its basic structure is `cp origen destino` (source, destination):

- **`administracion/empleados.txt`:** source file we want to copy.
- **`copias-seguridad/empleados-respaldo.txt`:** location and name of the copy that will be created.

In this case, the copy is given a **different name** from the original. The command finishes without showing any message, which is normal when it runs successfully.

### 2.2. Checking that it exists and its contents

To view both files we run:

```bash
ls -l administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

![Listing of the source file and its copy](../../imagenes/archivos_linux/comprobacionArchivoYCopia.png)

*Figure 2. Checking that the original and the copy exist and take up 443 bytes.*

In our result, both files are **443 bytes**, but show different modification times: **16:07** for the original and **16:47** for the copy. This is because `cp`, by default, does not necessarily keep the source file's timestamps.

Having the same size is a good sign, but does not by itself show that their contents are identical. To compare them we use `diff`:

```bash
diff administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

![Comparing the original and copied contents with diff](../../imagenes/archivos_linux/comparacionContenidoCopiaArchivo.png)

*Figure 3. `diff` shows no differences between `empleados.txt` and `empleados-respaldo.txt`.*

**`diff` compares the contents of text files**. If they are the same, it shows no differences and returns to the terminal prompt. If it finds changes, it shows the lines that differ. This check refers to the **contents**, not to whether they have the same permissions or dates.

!!! warning "A copy on the same disk is not a complete backup strategy"
    In this lab we use `copias-seguridad/` for practice. However, both the originals and their copies are still on the same virtual disk. A fault or loss of that disk could affect both. A real backup policy also requires independent storage and recovery procedures.

## 3. Copying an entire directory with `cp -r`

### 3.1. Recursive copy of the documentation

When we need to copy a folder with its contents, we use the **`-r` (recursive)** option. Let's duplicate the directory that contains the migration plan:

```bash
cp -r proyectos/2026/migracion-linux/documentacion copias-seguridad/documentacion-migracion
```

![Recursive copy of the documentation directory](../../imagenes/archivos_linux/copiaRecursivaDocumentacion.png)

*Figure 4. Copying the `documentacion` folder into `copias-seguridad`.*

The `-r` option goes through the source directory and copies the files and subdirectories it contains. Since `documentacion-migracion` did not exist previously, it is created with that name at the given path.

### 3.2. Verifying the copied structure

To check the result, we use `ls -R`, which shows the contents of directories recursively:

```bash
ls -R copias-seguridad
```

![Structure of the backup directory](../../imagenes/archivos_linux/comprobacionResultadoCopiaSeg.png)

*Figure 5. The `copias-seguridad` directory contains the staff backup and the documentation folder, inside which `plan.md` appears.*

The copy is organised as follows:

```text
copias-seguridad/
├── empleados-respaldo.txt
└── documentacion-migracion/
    └── plan.md
```

We also check the contents of the two `plan.md` documents with:

```bash
diff proyectos/2026/migracion-linux/documentacion/plan.md copias-seguridad/documentacion-migracion/plan.md
```

As no differences are shown, we verify that the copied document contains the same text as the original.

!!! info "When do we need `-r`?"
    To copy **a file**, `cp` is enough. To copy **a directory and everything it contains**, we use `cp -r`. The option affects how the source is traversed; it does not mean that a backup is automatically created outside the current disk.

## 4. Avoiding overwrites with `cp -i`

### 4.1. Asking for confirmation before replacing

In the previous exercises we already created `empleados-respaldo.txt`. What happens if we try to copy the original file onto that same destination again?

To control the operation, we use the **`-i` (*interactive*)** option:

```bash
cp -i administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

Since the destination file already exists, Debian asks for confirmation to overwrite it. In our exercise we answered **`n`** to cancel the replacement.

![Cancelling an overwrite with interactive cp](../../imagenes/archivos_linux/copiaInteractiva.png)

*Figure 6. `cp -i` asks whether we want to overwrite the backup and the answer `n` rejects the operation.*

Next, we check again that the contents are the same with `diff`. No differences appear, although **this check by itself would not prove that nothing was overwritten**, since the files were already identical before the attempt.

### 4.2. Verifying that the copy was not modified

That is why we also check the modification times:

```bash
ls -l administracion/empleados.txt copias-seguridad/empleados-respaldo.txt
```

![Checking the dates after rejecting the overwrite](../../imagenes/archivos_linux/confirmacionModificacionCopiaInteract.png)

*Figure 7. The backup keeps its previous modification time after answering `n`.*

In the screenshot, `empleados-respaldo.txt` keeps **16:47** as its modification time. The negative confirmation has prevented it from being replaced.

!!! tip "Using `cp -i`"
    `cp -i` asks for confirmation **if the destination already exists**. It does not prevent every loss of information: if we answer yes, the overwrite will go ahead. That is why you should always check the source, the destination and the file name.

## 5. Renaming and moving files with `mv`

The `mv` command (*move*) is used both to **change the name** of a file and to **move it to another directory**. Let's try both with the IT inventory.

### 5.1. Preparing a working copy

To keep the original inventory intact, we first create a draft:

```bash
cp informatica/inventario.csv informatica/inventario-borrador.csv
ls -l informatica
```

![Preparing and checking the copy of the inventory](../../imagenes/archivos_linux/copiaTrabajoyComprobacion.png)

*Figure 8. `informatica` contains the original inventory, the draft and the incident log.*

In our exercise, both `inventario.csv` and `inventario-borrador.csv` take up **283 bytes**. The original will remain unchanged during the following operations.

### 5.2. Renaming a file

Imagine that we have finished preparing the draft and want to identify it as the revised inventory. We run:

```bash
mv informatica/inventario-borrador.csv informatica/inventario-revisado.csv
```

![Renaming inventario-borrador.csv with mv](../../imagenes/archivos_linux/renombrarArchivo.png)

*Figure 9. Renaming the draft without moving it to another directory.*

The file is no longer called `inventario-borrador.csv` and is now called `inventario-revisado.csv`. **No second copy is created:** only the name through which we access the file changes.

We compare its contents with the original:

```bash
diff informatica/inventario.csv informatica/inventario-revisado.csv
```

As no differences appear, we verify that the change of name has not altered the inventory text.

### 5.3. Moving the file to another directory

Now we move the revised inventory to the project's documentation folder:

```bash
mv informatica/inventario-revisado.csv proyectos/2026/migracion-linux/documentacion/
```

![Moving the revised inventory to documentation](../../imagenes/archivos_linux/moverArchivo.png)

*Figure 10. Moving `inventario-revisado.csv` from `informatica` to the documentation directory.*

The destination ends in `/` because we are specifying **an existing directory**. The file keeps the name `inventario-revisado.csv`, but changes location.

To check this, we view the source directory and compare the moved file with the original inventory:

```bash
ls -l informatica
diff informatica/inventario.csv proyectos/2026/migracion-linux/documentacion/inventario-revisado.csv
```

![Checking the location and contents of the moved file](../../imagenes/archivos_linux/comprobacionMovimiento.png)

*Figure 11. The revised file no longer appears in `informatica`, while `diff` confirms that it is in its new location with the same contents.*

This shows the two possibilities of `mv`:

- If we give **another path with another name**, we can rename the file.
- If we give **an existing directory**, we move the file to that location, keeping its name.

!!! info "Does moving change the file's date?"
    In our screenshots, the revised inventory keeps its modification time of **17:09**. When moving within the same file system, `mv` normally changes the location or the name without modifying the contents. If it is moved between different file systems, it may need to be copied and the source deleted afterwards.

## 6. Avoiding overwrites with `mv -i`

### 6.1. Preparing a temporary file

As with `cp`, a move can replace an existing destination file. To show how to prevent this, we create a temporary copy:

```bash
cp administracion/empleados.txt informatica/empleados-temporal.txt
```

Then we try to move it onto a backup that already exists, using the **`-i`** option:

```bash
mv -i informatica/empleados-temporal.txt copias-seguridad/empleados-respaldo.txt
```

When the confirmation question appeared, we answered **`n`**.

![Rejecting an overwrite when using interactive mv](../../imagenes/archivos_linux/rechazoSobreescritura.png)

*Figure 12. `mv -i` asks for confirmation and the negative answer cancels the move.*

### 6.2. Checking that both files remain

We check that the files exist and compare their contents:

```bash
ls -l informatica/empleados-temporal.txt copias-seguridad/empleados-respaldo.txt
diff informatica/empleados-temporal.txt copias-seguridad/empleados-respaldo.txt
```

![Check after rejecting the move](../../imagenes/archivos_linux/comprobacionArchivossinReemplazo.png)

*Figure 13. Both files still exist and have the same contents, without the backup having been replaced.*

The result shows that **both files keep their 443 bytes** and that the backup keeps its previous modification time. The temporary file also remains in `informatica`: it has not been moved because we rejected the operation.

To finish, we delete only that test file:

```bash
rm informatica/empleados-temporal.txt
```

`rm` shows no message when it finishes normally. Here we use it only to **tidy up the lab**; we will study deleting files and directories, and the precautions involved, in the section on [**Deleting files and directories**](eliminacion.md).

!!! warning "Take care when overwriting"
    Both `cp` and `mv` can replace existing destination files. The `cp -i` and `mv -i` options ask for confirmation in that case, but we must always check the paths carefully before answering.

## 7. Result of the exercises

After these operations, the files used in this section are organised as follows:

```text
migration-lab/
├── administracion/
│   └── empleados.txt
├── informatica/
│   ├── incidencias.log
│   └── inventario.csv
├── proyectos/
│   └── 2026/
│       └── migracion-linux/
│           └── documentacion/
│               ├── inventario-revisado.csv
│               └── plan.md
└── copias-seguridad/
    ├── documentacion-migracion/
    │   └── plan.md
    └── empleados-respaldo.txt
```

| Command | Function practised | Main precaution |
| --- | --- | --- |
| `cp origen destino` | Duplicate a file. | It may overwrite an existing destination. |
| `cp -r origen destino` | Copy a directory and its contents. | Check where the copied folder will end up. |
| `cp -i origen destino` | Copy, asking for confirmation if the destination exists. | Read the question before answering. |
| `mv origen destino` | Rename or move a file or directory. | The element does not necessarily remain at its previous path. |
| `mv -i origen destino` | Move, asking for confirmation if the destination exists. | Say no if we do not want to replace it. |
| `diff archivo1 archivo2` | Compare the contents of two text files. | It does not compare all their metadata. |

We have practised these operations with real documents from our **fictitious lab**, keeping the originals and checking the results at each stage. In the next section, [**Searching for files and content**](busqueda.md), we will learn to find these documents and locate information inside them.
