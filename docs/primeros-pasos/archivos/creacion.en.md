# Creating files and directories

To organise a company's documentation, we need folders in which to classify information and files in which to store it. In Linux we can create both directly from the terminal, without using the graphical file manager.

In this exercise we will prepare a small working environment for **Migration**. We will also use it in the following sections, so that each operation follows on from the last and we can check its results on the same structure.

!!! info "Before you start"
    We will work on **Debian GNU/Linux 13**, with the user `migration` and the hostname `mkdocs`. All the examples are carried out inside the user's home directory, without modifying system files or needing administrator privileges.

## 1. Preparing the working environment

### 1.1. Checking the home directory

First we go to our home directory and check where we are:

```bash
cd ~
pwd
```

The `cd ~` command takes us to the current user's home directory. Then `pwd` (*Print Working Directory*) shows its full path. In our lab we get:

```text
/home/migration
```

![Checking the home directory of the migration user](../../imagenes/archivos_linux/directPersonal.png)

*Figure 1. Going to the home directory and checking its path with `pwd`.*

### 1.2. Creating the main lab folder

Next, we create a directory to hold the exercises in this chapter:

```bash
mkdir migration-lab
```

`mkdir` (*make directory*) creates a directory with the given name. If the operation succeeds, it normally shows no message.

We go into the new folder and check its location and contents:

```bash
cd migration-lab
pwd
ls -la
```

The path returned is `/home/migration/migration-lab`. `ls -la` shows a detailed listing that includes hidden entries. As we have not created anything inside yet, only `.` (current directory) and `..` (parent directory) appear.

![Checking the newly created migration-lab folder](../../imagenes/archivos_linux/comprobacionCarpetaLaboratorio.png)

*Figure 2. Verifying the location and initial contents of `migration-lab`.*

## 2. Creating several directories with `mkdir`

Imagine that Migration needs to separate administrative documentation, IT resources, projects and backups. We can create those four folders with a single instruction:

```bash
mkdir administracion informatica proyectos copias-seguridad
```

The names are separated by spaces. In this case, `mkdir` creates **four different directories** inside `migration-lab` (administration, IT, projects and backups).

To check this, we run:

```bash
ls -l
```

![Listing of the four directories created](../../imagenes/archivos_linux/listadoDirectorios.png)

*Figure 3. Migration's department directories shown with `ls -l`.*

The output shows `administracion`, `copias-seguridad`, `informatica` and `proyectos`. The letter `d` at the start of their permissions indicates that they are directories; the other fields show, among other things, the owner, group and modification date.

!!! tip "What happens if a directory already exists?"
    If we try to create an existing directory again with `mkdir` without options, the command shows an error. In the next section we will see how `mkdir -p` lets us work with paths that include directories that already exist.

## 3. Creating nested directories with `mkdir -p`

In the projects department we need a folder for the documentation of the 2026 migration to Linux.

We could create the subdirectories one by one, but the `-p` option creates any **missing intermediate directories** in a single operation:

```bash
mkdir -p proyectos/2026/migracion-linux/documentacion
```

In our case, `proyectos` already exists. The command creates `2026`, `migracion-linux` and `documentacion` inside it.

![Creating nested directories with mkdir -p](../../imagenes/archivos_linux/directAnidadosProyectos.png)

*Figure 4. Creating a nested structure with the `-p` option.*

We check the structure with:

```bash
ls -R proyectos
```

The `-R` option shows the contents of a directory recursively, including its subdirectories.

![Recursive listing of the proyectos folder](../../imagenes/archivos_linux/comprobacionEstructura.png)

*Figure 5. Checking the structure created with `ls -R proyectos`.*

The result confirms that the path ends in `documentacion`, which does not yet contain any files. In addition, if we run `mkdir -p` again with the same path, no error will occur simply because the directories already exist.

## 4. Creating empty files with `touch`

Once the folders are organised, we will create several files related to Migration's work. To do this we use `touch`:

```bash
touch administracion/empleados.txt informatica/inventario.csv proyectos/2026/migracion-linux/documentacion/plan.md
```

This instruction creates **three files**, each in its corresponding location:

| File | Intended use |
| --- | --- |
| `administracion/empleados.txt` | List of employees. |
| `informatica/inventario.csv` | Inventory of IT equipment. |
| `proyectos/2026/migracion-linux/documentacion/plan.md` | Work plan for the migration project. |

The `.txt`, `.csv` and `.md` extensions help us recognise the type of information we will store, but `touch` **does not write any content** to the files.

We check this with:

```bash
ls -l administracion informatica proyectos/2026/migracion-linux/documentacion/
```

![Checking the three empty files created in the departments](../../imagenes/archivos_linux/comprobarExistenciaArchVacios.png)

*Figure 6. Listing of the files created, all with an initial size of 0 bytes.*

The screenshot shows that the three files exist and have size `0`. They also appear with a hyphen (`-`) at the start of the permissions field, which identifies a regular file, unlike the `d` we saw for directories.

## 5. Viewing and updating timestamps with `stat`

`touch` is not only used to create empty files. **If a file already exists, it normally updates its access and modification timestamps without changing its contents.** Let's check this with `empleados.txt`.

### 5.1. Viewing the initial information

We run:

```bash
stat administracion/empleados.txt
```

The `stat` command provides detailed information about a file: size, permissions, owner, group and various timestamps.

![Initial information for empleados.txt with stat](../../imagenes/archivos_linux/infoDetalladaStat.png)

*Figure 7. File information before running `touch` again.*

In our initial screenshot, the file takes up **0 bytes** and the access, modification, change and birth timestamps all show approximately **13:46:31** on 30 November 2026.

### 5.2. Updating the timestamps

Without modifying the contents, we run `touch` again on the same file and check its details once more:

```bash
touch administracion/empleados.txt
stat administracion/empleados.txt
```

![Comparing the timestamps after running touch again](../../imagenes/archivos_linux/comprobacionInfoArchivoExistente.png)

*Figure 8. Updating the timestamps of the existing file and checking them with `stat`.*

Now we can see that the **access**, **modification** and **change** timestamps show approximately **13:50:40**, while the **birth** timestamp still shows **13:46:31**. The size remains at **0 bytes**.

To interpret these data correctly, it helps to distinguish the following fields (the screenshot shows their Spanish labels):

| `stat` field | What it represents |
| --- | --- |
| **Access** (*atime*, "Acceso") | Last recorded access time. Whether it is updated on reads depends on the file system configuration. |
| **Modify** (*mtime*, "Modificación") | Last modification of the contents or explicit update of this timestamp. |
| **Change** (*ctime*, "Cambio") | Last change of the file's status, for example in its metadata or timestamps. **It is not the creation date**. |
| **Birth** (*birth time*, "Creación") | Creation date, when the file system records it. |

!!! info "What does this check show?"
    Running `touch` on an existing file does not mean that information has been added. In our example, certain timestamps change, but **the contents are still empty** and the creation date stays the same.

## 6. Result of the exercise

At the end, we have a working structure that will serve as the starting point for the following sections:

```text
migration-lab/
├── administracion/
│   └── empleados.txt
├── informatica/
│   └── inventario.csv
├── proyectos/
│   └── 2026/
│       └── migracion-linux/
│           └── documentacion/
│               └── plan.md
└── copias-seguridad/
```

We have used `mkdir` and `mkdir -p` to create directories, `touch` to create empty files and update timestamps, and `pwd`, `ls` and `stat` to check the results.

In the next section, [**Viewing and editing files**](consulta-edicion.md), we will start entering and reading information in the documents we have just prepared, without needing to create a new environment.
