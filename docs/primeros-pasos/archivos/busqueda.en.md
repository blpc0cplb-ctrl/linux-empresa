# Searching for files and content

In a work environment it is common to need a document without remembering where it was saved, or to locate specific information among many files. The Linux terminal lets you do both quickly, without opening the documents one by one.

In this section we will use **`find` to locate files and directories** and **`grep` to search for text inside them**. The examples come from the **Migration** lab, created on Debian GNU/Linux 13 in the previous sections.

| Tool | What does it search for? | Example need |
| --- | --- | --- |
| `find` | File system elements by name, type or other properties. | Finding where an inventory is saved. |
| `grep` | Lines whose content matches a search pattern. | Finding the status of a computer in an inventory. |

## 1. Preparing the environment

We will work from the folder that contains the lab documents:

```bash
cd ~/migration-lab
pwd
```

The second instruction should show `/home/migration/migration-lab`. In the following exercises, the dot (`.`) will represent **this current directory**, and the search can go through its subdirectories.

!!! info "The examples do not modify the documents"
    The `find` and `grep` commands we are going to use **read** files and directories. They do not change their contents. We will also make use of documents already created: `inventario.csv`, `plan.md` and `incidencias.log`.

## 2. Locating files and directories with `find`

### 2.1. Searching for a file by name

Suppose an employee needs to find the IT inventory and does not know where it is. We run:

```bash
find . -name "inventario.csv"
```

The output on Debian is:

```text
./informatica/inventario.csv
```

![Locating inventario.csv with find by name](../../imagenes/archivos_linux/localizacionNombre.png)

*Figure 1. Searching for the inventory by name from the lab directory.*

| Element | Function |
| --- | --- |
| `find` | Starts the search for files or directories. |
| `.` | Sets the current directory as the starting point. |
| `-name` | Compares each element's name with the given pattern; it is case-sensitive. |
| `"inventario.csv"` | Specifies the name we want to find. |

The result starts with `./` because it is a **path relative** to the directory from which we started the search.

### 2.2. Searching by extension

If we do not know a document's exact name, we can search for all files of the same format. At Migration we need to find the CSV inventories:

```bash
find . -type f -name "*.csv"
```

The result includes the two lab documents:

```text
./informatica/inventario.csv
./proyectos/2026/migracion-linux/documentacion/inventario-revisado.csv
```

![Searching for CSV files by extension](../../imagenes/archivos_linux/localizacionExtension.png)

*Figure 2. Locating the CSV files, including the revised inventory we moved earlier.*

In this instruction, **`-type f`** limits the results to regular files; **`*.csv`** matches names that end in `.csv`. The asterisk (`*`) represents any sequence of characters, including an empty one.

!!! tip "Why do we write `"*.csv"` in quotes?"
    The quotes stop Bash from expanding the wildcard before running the command. That way it is `find` that interprets the pattern and applies it in the directories it goes through.

### 2.3. Searching only for directories

We can also search for folders. For example, to find the directory called `documentacion`:

```bash
find . -type d -name "documentacion"
```

```text
./proyectos/2026/migracion-linux/documentacion
```

![Locating a directory with find](../../imagenes/archivos_linux/busquedaDirectorNombre.png)

*Figure 3. Search restricted to directories with `-type d`.*

The **`-type d`** option searches for directories, while **`-type f`** searches for regular files. The copy of the directory does not appear because we called it `documentacion-migracion`, which does not exactly match the name requested.

We can apply the same procedure to Markdown documents:

```bash
find . -type f -name "*.md"
```

In our exercise, `plan.md` and its copy, saved inside `copias-seguridad/documentacion-migracion/`, appeared. The order of the results may vary.

??? example "Summary of searches with `find`"
    | Need | Command |
    | --- | --- |
    | Find a specific name | `find . -name "inventario.csv"` |
    | Find CSV files | `find . -type f -name "*.csv"` |
    | Find a folder | `find . -type d -name "documentacion"` |
    | Find Markdown documents | `find . -type f -name "*.md"` |

## 3. Searching for text inside files with `grep`

`find` helps us locate a file, but does not tell us what information it contains. To search for lines of text inside it we use **`grep`**.

### 3.1. Searching for a department in the inventory

We want to identify the computers in the IT department ("Informatica"):

```bash
grep "Informatica" informatica/inventario.csv
```

```text
EQ002,Portatil,Informatica,Operativo
EQ004,Servidor,Informatica,En pruebas
EQ006,Portatil,Informatica,En mantenimiento
```

![Searching for the IT department with grep](../../imagenes/archivos_linux/filtrarTextoGrep.png)

*Figure 4. `grep` shows the complete inventory lines that contain the text searched for.*

The structure is `grep "patrón" archivo`. The result **is not limited to the word found**: each line that contains a match is shown. This way we can see the identifier, the type of computer and its status.

If we need a specific computer, we search for its identifier:

```bash
grep "EQ005" informatica/inventario.csv
```

The output identifies `EQ005` as an Administration printer whose status is `Pendiente revision` (pending review).

### 3.2. Showing the line number with `-n`

To find out where the matches are within the document, we add `-n`:

```bash
grep -n "Informatica" informatica/inventario.csv
```

In our exercise we got:

```text
4:EQ002,Portatil,Informatica,Operativo
6:EQ004,Servidor,Informatica,En pruebas
8:EQ006,Portatil,Informatica,En mantenimiento
```

![Search with line numbers](../../imagenes/archivos_linux/buscarNumLinea.png)

*Figure 5. Matches identified on lines 4, 6 and 8 of the inventory used.*

The number before each line shows its position in the file. **Empty lines are also counted**, so we should go by the actual results from our document.

### 3.3. Ignoring case with `-i`

By default, `grep` is case-sensitive. If we search for `informatica` in lower case, no results appear because the inventory contains `Informatica`.

```bash
grep "informatica" informatica/inventario.csv
grep -i "informatica" informatica/inventario.csv
```

With **`-i`** we get the department's three computers, even though the text searched for does not have the same combination of upper and lower case.

![Comparing grep with and without the -i option](../../imagenes/archivos_linux/distincionMayusMinus.png)

*Figure 6. Comparing a case-sensitive search with one that ignores case.*

Options can also be combined:

```bash
grep -in "informatica" informatica/inventario.csv
```

Here `-i` ignores differences in case and `-n` shows the line numbers. The result again corresponds to lines **4, 6 and 8**.

## 4. Searching in several files and filtering the results

### 4.1. Recursive search with `grep -r`

The identifier `EQ005` appears in several lab documents. To search for it in all the files in a folder and its subdirectories we use `-r` (*recursive*):

```bash
grep -rn "EQ005" informatica
```

In our exercise two references were found: one in `incidencias.log`, line 2, and another in `inventario.csv`, line 7.

![Recursive search in the IT department](../../imagenes/archivos_linux/busquedaRecursiva.png)

*Figure 7. Locating the same computer in the incident log and the inventory.*

To extend the search to the project documents, we specify both directories:

```bash
grep -rn "EQ005" informatica proyectos/2026/migracion-linux/documentacion
```

The output includes a third match in `inventario-revisado.csv`. This shows how a single incident can be related to several business documents.

### 4.2. Limiting the search to CSV files

If we are only interested in the inventories, we can exclude other formats with `--include`:

```bash
grep -rn --include="*.csv" "EQ005" .
```

![Recursive search limited to CSV files](../../imagenes/archivos_linux/LimitacionBusqueda.png)

*Figure 8. The extension filter returns the two inventories, but not the `incidencias.log` log.*

In this example, `--include="*.csv"` selects the files whose names end in `.csv` during the recursive search. The result contains two matches because we searched the original inventory and its revised version.

### 4.3. Showing only the files that contain matches

When we want to know **which documents** contain the text, without showing their lines, we use `-l`:

```bash
grep -rl --include="*.csv" "EQ005" .
```

```text
./informatica/inventario.csv
./proyectos/2026/migracion-linux/documentacion/inventario-revisado.csv
```

![Locating the files with matches](../../imagenes/archivos_linux/busquedaArchCoincidentes.png)

*Figure 9. `grep -l` returns the path of each document where the computer was found, once.*

| Option | Function |
| --- | --- |
| `-r` | Goes through directories and subdirectories. |
| `-n` | Adds the line number to each result. |
| `-i` | Ignores upper and lower case. |
| `-l` | Shows the paths of files with matches, instead of the lines. |
| `--include="*.csv"` | Limits the files examined to names ending in `.csv`. |

!!! note "Interpreting the results correctly"
    Finding two matches in `inventario.csv` and `inventario-revisado.csv` **does not necessarily mean there are two different computers**. In our lab it is the same record, present in two versions of the inventory.

## 5. Case study: looking up information at Migration

The IT department needs to review some incidents and check the migration plan before continuing with the work. We will use the files we have already created, without making any changes.

### 5.1. Locating the incident log

```bash
find . -type f -name "*.log"
```

The command identifies `./informatica/incidencias.log`, the log we used during the monitoring exercise with `tail -f`.

### 5.2. Viewing the warnings recorded

```bash
grep -rn "AVISO" informatica/
```

![Viewing the warnings recorded](../../imagenes/archivos_linux/consultaAvisosRegistrados.png)

*Figure 10. The warning ("AVISO") for computer `EQ005` appears on line 2 of `incidencias.log`.*

This query lets us find the warning without having to open and read the whole log. In a real environment, we could also filter by other terms, depending on the information we needed to investigate.

### 5.3. Identifying computers under maintenance

```bash
grep -rn --include="*.csv" "En mantenimiento" .
```

![Locating computers under maintenance in the CSV files](../../imagenes/archivos_linux/equiposMantenimiento.png)

*Figure 11. Computer `EQ006` appears on line 8 of both available inventories.*

The two lines belong to the **same IT laptop**, recorded in the original file and in its revised copy.

### 5.4. Finding references to Debian in the plan

```bash
grep -n "Debian" proyectos/2026/migracion-linux/documentacion/plan.md
```

![Searching for references to Debian in the project plan](../../imagenes/archivos_linux/planifProyecto.png)

*Figure 12. Searching for the tasks that mention Debian, on lines 9 and 18 of the migration plan.*

The first reference corresponds to preparing test computers with Debian; the second, to installing the operating system. The result lets us find relevant tasks without manually reviewing the whole of `plan.md`.

## 6. Summary and practical application

| If we need to… | We can use… |
| --- | --- |
| Find out where a document is | `find . -name "nombre"` |
| Find files of a given format | `find . -type f -name "*.csv"` |
| Find specific folders | `find . -type d -name "documentacion"` |
| View lines that contain a word | `grep "texto" archivo` |
| Find out the line number of a match | `grep -n "texto" archivo` |
| Search without distinguishing case | `grep -i "texto" archivo` |
| Search inside several directories | `grep -rn "texto" directorio` |
| Find out which files contain a piece of data | `grep -rl "texto" directorio` |

In these exercises we have seen that **finding a file** and **finding information inside it** are different, though related, problems. `find` and `grep` solve them in a complementary way, which is especially useful as the number of documents and logs in an organisation grows.

**Next:** [Deleting files and directories](eliminacion.md).
