# Deleting files and directories

In **Migration**'s day-to-day work we may need to remove drafts, temporary files or folders that are no longer used. From the Linux terminal these operations can be carried out quickly, but it is also important to understand **what each command deletes and how to check the result**.

In this section we will practise with files created specifically to be deleted. This way, we will learn to use `rm`, `rmdir` and their options without putting the company's inventory, employee record or documentation at risk.

!!! info "Practice environment"
    We continue on **Debian GNU/Linux 13**, with the user `migration`, inside `/home/migration/migration-lab`. The business documents are fictitious. All the paths in the examples are **relative to `~/migration-lab`**, unless stated otherwise; there is no need to use `sudo`.

!!! warning "Before deleting, check the path"
    The `rm` command does not normally send files to the desktop recycle bin. Its deletion cannot be undone from the terminal with a simple command. So before deleting, you should identify the current directory with `pwd` and review the contents of the path with `ls`.

## 1. Preparing a safe deletion environment

### 1.1. Creating the test folders and files

First we go to the lab:

```bash
cd ~/migration-lab
pwd
```

The working path should be `/home/migration/migration-lab`. Now we create a structure separate from the documents we want to keep:

```bash
mkdir -p pruebas-eliminacion/vacia pruebas-eliminacion/documentos/antiguos
```

The `-p` option of `mkdir`, covered in the section on [creating files and directories](creacion.md), creates any missing intermediate directories. Then we create three empty files:

```bash
touch pruebas-eliminacion/nota-temporal.txt \
      pruebas-eliminacion/documentos/informe-prueba.txt \
      pruebas-eliminacion/documentos/antiguos/registro-antiguo.log
```

We check the structure with `ls -R`:

```bash
ls -R pruebas-eliminacion
```

![Initial structure of the test folders and files](../../imagenes/archivos_linux/eliminacion/comprobacionEstructura.png)

*Figure 1. Initial structure of the `pruebas-eliminacion` directory, with an empty folder and another that contains files and subdirectories.*

The starting layout is as follows:

```text
pruebas-eliminacion/
├── nota-temporal.txt
├── vacia/
└── documentos/
    ├── informe-prueba.txt
    └── antiguos/
        └── registro-antiguo.log
```

This folder will let us see the differences between deleting **a file**, **an empty directory** and **a directory with contents**.

## 2. Deleting a file with `rm`

### 2.1. Deleting a temporary file

Suppose the temporary note is no longer needed. We delete it with `rm` (*remove*):

```bash
rm pruebas-eliminacion/nota-temporal.txt
```

![Deleting nota-temporal.txt with rm](../../imagenes/archivos_linux/eliminacion/eliminarArchivo.png)

*Figure 2. Running `rm` to delete only `nota-temporal.txt`.*

The basic structure is **`rm ruta_del_archivo`**. In this example, the path identifies a specific file inside the test directory. If the command runs successfully, it normally returns to the terminal prompt **without showing a message**.

### 2.2. Confirming that the file no longer exists

We view the contents of the directory and then try to find the deleted file explicitly:

```bash
ls -l pruebas-eliminacion
ls pruebas-eliminacion/nota-temporal.txt
```

![Checking that the temporary note no longer exists](../../imagenes/archivos_linux/eliminacion/comprobarEliminacion.png)

*Figure 3. The directories remain in the listing; the second `ls` indicates that `nota-temporal.txt` no longer exists.*

The message "No existe el fichero o el directorio" ("No such file or directory") appears because we tried to view an element we have just deleted. **In this context, it is the expected result**, not a failure of the exercise.

## 3. Deleting empty directories with `rmdir`

### 3.1. Deleting a folder with no contents

To delete the `vacia` directory, which does not contain any files, we use `rmdir` (*remove directory*):

```bash
rmdir pruebas-eliminacion/vacia
ls -l pruebas-eliminacion
```

![Checking that the empty directory has been deleted](../../imagenes/archivos_linux/eliminacion/comprobarEliminDirect.png)

*Figure 4. After running `rmdir`, only the `documentos` folder remains inside `pruebas-eliminacion`.*

Unlike `rm` applied to a file, `rmdir` is intended to **delete directories that are empty**.

### 3.2. What happens if the directory contains files?

Now we try to delete `documentos`, which still contains `informe-prueba.txt` and the subdirectory `antiguos`:

```bash
rmdir pruebas-eliminacion/documentos
```

![Error when trying to delete a directory with contents using rmdir](../../imagenes/archivos_linux/eliminacion/intentoEliminDirectorioNoVacio.png)

*Figure 5. `rmdir` refuses the operation and reports that the directory is not empty.*

This shows that `rmdir` **does not automatically delete the contents of a folder**. If we want to delete a directory with files, we will need another operation, which we will see later.

!!! tip "Choosing between `rm` and `rmdir`"
    For a **file**, we use `rm`. For an **empty directory**, we can use `rmdir`. The fact that `rmdir` refuses directories with contents lets us detect that there are still elements inside before deleting them.

## 4. Confirming or rejecting a deletion with `rm -i`

### 4.1. Creating a disposable file

In a work environment it is wise to avoid accidental deletions. To practise an interactive confirmation, we create an empty file:

```bash
touch pruebas-eliminacion/documento-descartable.txt
ls -l pruebas-eliminacion
```

In our screenshot, `documento-descartable.txt` appears with **0 bytes** next to the `documentos` directory.

### 4.2. Rejecting the deletion

The **`-i` (*interactive*)** option asks for confirmation before each file `rm` is going to delete. We run:

```bash
rm -i pruebas-eliminacion/documento-descartable.txt
```

When the question appears, we answer **`n`** so as not to delete the file.

![Rejecting the deletion with rm -i](../../imagenes/archivos_linux/eliminacion/intentoElimArchTemporal.png)

*Figure 6. The system asks for confirmation and the answer `n` cancels the deletion.*

We check that it still exists:

```bash
ls -l pruebas-eliminacion/documento-descartable.txt
```

![Checking that the file still exists after rejecting rm -i](../../imagenes/archivos_linux/eliminacion/comprobacionArchTemporalTrasIntento.png)

*Figure 7. The temporary file remains in its location after rejecting the deletion.*

### 4.3. Accepting the deletion

We repeat the command, but this time answer **`s`** when asked for confirmation:

```bash
rm -i pruebas-eliminacion/documento-descartable.txt
```

![Positive confirmation of deletion with rm -i](../../imagenes/archivos_linux/eliminacion/eliminacionArchTemporal.png)

*Figure 8. The answer `s` authorises the deletion of the disposable file.*

To verify it, we run:

```bash
ls pruebas-eliminacion/documento-descartable.txt
```

The result indicates that the file no longer exists. We have thus checked **both behaviours** of `rm -i`: a negative answer keeps the file, while a positive one allows it to be deleted.

!!! note "Confirmations depend on the system language"
    On our Debian system the answers `(s/n)` appear because the prompt is shown in Spanish (*sí/no*). In other environments `(y/n)` (*yes/no*) may appear. What matters is to **read the question before answering**, without assuming that all systems use the same letters.

## 5. Deleting a directory with contents using `rm -r`

### 5.1. Reviewing the folder before deleting it

So far we have kept `pruebas-eliminacion/documentos/antiguos`, with the file `registro-antiguo.log`. We view its contents:

```bash
ls -R pruebas-eliminacion/documentos/antiguos
```

![Contents of the antiguos directory before deleting it](../../imagenes/archivos_linux/eliminacion/consultaContenidoCarpeta.png)

*Figure 9. Before deleting the `antiguos` folder, we check that it contains the test file `registro-antiguo.log`.*

### 5.2. Carrying out the recursive deletion

The **`-r` (*recursive*)** option deletes a directory, its files and its subdirectories:

```bash
rm -r pruebas-eliminacion/documentos/antiguos
```

![Recursive deletion of antiguos with rm -r](../../imagenes/archivos_linux/eliminacion/eliminacionRecursiva.png)

*Figure 10. Deleting the `antiguos` directory together with its log file.*

We check which elements remain:

```bash
ls -R pruebas-eliminacion/documentos
```

![Checking the contents kept after rm -r](../../imagenes/archivos_linux/eliminacion/comprobacionEliminRecursiva.png)

*Figure 11. `documentos` still exists and keeps `informe-prueba.txt`, while `antiguos` no longer appears.*

The path given is decisive: we delete **only `antiguos` and its contents**, not the parent directory `documentos`.

!!! danger "Be careful with recursive deletions"
    `rm -r` can delete an entire folder and all its elements **without asking for confirmation for each file**. The `rm -rf` variant also adds the option to force the operation and suppress certain questions or errors, so **we do not use it in these exercises**. Before any recursive deletion, check where you are with `pwd` and review the path you are going to delete with `ls -R`.

## 6. Interactive recursive deletion with `rm -ri`

### 6.1. Preparing a structure with subdirectories

To see the difference between deleting directly and confirming each operation, we create another test folder:

```bash
mkdir -p pruebas-eliminacion/revision-interactiva/informes

touch pruebas-eliminacion/revision-interactiva/borrador.txt \
      pruebas-eliminacion/revision-interactiva/informes/informe-antiguo.txt
```

We check it:

```bash
ls -R pruebas-eliminacion/revision-interactiva
```

![Test structure prepared for rm -ri](../../imagenes/archivos_linux/eliminacion/comprobacionEstructRepresentativa.png)

*Figure 12. `revision-interactiva` contains a draft and an `informes` subdirectory with another file.*

### 6.2. Confirming the deletion step by step

We run:

```bash
rm -ri pruebas-eliminacion/revision-interactiva
```

By combining **`-r`** and **`-i`**, we request a recursive deletion with confirmations. Debian asks whether it can enter each directory, delete the files and finally delete the empty directories. In this exercise, after checking that all the paths belong to the test environment, we answered **`s` to all six questions**.

![Confirmation questions during deletion with rm -ri](../../imagenes/archivos_linux/eliminacion/eliminacionInteractiva.png)

*Figure 13. We confirm entering the directories, deleting the two files and finally deleting the two folders.*

Confirmations let you review each step, although **they do not replace checking the paths beforehand**: accepting an incorrect deletion can also cause files to be lost.

### 6.3. Verifying what has been deleted and what is kept

We check the main directory and the file that should have been left out of the deletion:

```bash
ls -l pruebas-eliminacion
ls -l pruebas-eliminacion/documentos
```

![Check after the interactive deletion](../../imagenes/archivos_linux/eliminacion/comprobacionEliminacionInteractiva.png)

*Figure 14. `revision-interactiva` has disappeared, while `documentos/informe-prueba.txt` remains intact.*

## 7. Final check of the Migration lab

Before closing the chapter, we check that the business files we used in the previous exercises are still available:

```bash
ls -l administracion/empleados.txt
ls -l informatica/inventario.csv
ls -l proyectos/2026/migracion-linux/documentacion
ls -R pruebas-eliminacion
find pruebas-eliminacion
```

![Final verification of the business files and the test directory](../../imagenes/archivos_linux/eliminacion/comprobacionesFinales.png)

*Figure 15. Migration's documents are kept; inside `pruebas-eliminacion` only `documentos/informe-prueba.txt` remains.*

In our final screenshots we can see that:

- `administracion/empleados.txt` still exists with **443 bytes**.
- `informatica/inventario.csv` keeps its **283 bytes**.
- The project folder contains `plan.md` and `inventario-revisado.csv`.
- Only `documentos/` and `informe-prueba.txt` remain in the test directory.

The final structure of the deletion area is:

```text
pruebas-eliminacion/
└── documentos/
    └── informe-prueba.txt
```

We have not deleted any business files: the operations were limited to the temporary elements created for this chapter.

## 8. Command summary and recommendations

| Command | Function | Main precaution |
| --- | --- | --- |
| `rm archivo` | Deletes a file. | Check that the path identifies the right file. |
| `rm -i archivo` | Asks for confirmation before deleting. | Read the question and answer consciously. |
| `rmdir directorio` | Deletes an empty directory. | It does not work if files or subdirectories remain. |
| `rm -r directorio` | Recursively deletes a directory and its contents. | Review the scope of the path beforehand. |
| `rm -ri directorio` | Combines recursive deletion and confirmations. | Confirming each operation does not remove the risk of error. |
| `ls -R directorio` | Shows the structure of folders and files. | Use it to inspect before and after deleting. |

!!! tip "Good practices in a company"
    Before deleting shared documentation, you should check whether other people need it, follow the information retention procedures and confirm that a recoverable copy exists when necessary. Cleaning up files should be a **controlled operation**, not simply a way of freeing up space.

With these exercises we finish the **managing files and directories** block. We have learned to create, view, copy, move, search for and delete elements, working on the same lab and checking the results at each stage.

**To review:** you can go back to [Creating files and directories](creacion.md), [Viewing and editing](consulta-edicion.md), [Copying, moving and renaming](copia-movimiento.md) or [Searching for files and content](busqueda.md).

[Continue with users, groups and permissions](../../usuarios-permisos/index.md)
