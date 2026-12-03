# Viewing and editing files

In the previous section we prepared **Migration**'s working structure and created several empty files with `touch`. Now we will learn to **view their contents, enter information and check the changes** from the Debian terminal.

We will keep using the same documents so that the exercises form part of a single business scenario. We will also see how to view only part of a file and how to watch a log while it is being updated.

!!! info "Practice environment"
    We are working with **Debian GNU/Linux 13**, the user `migration` and the directory `/home/migration/migration-lab`. The documents and the staff and inventory data are **fictitious**, created solely for learning the commands.

## 1. Preparing the environment and viewing an empty file

Before we start, we go to the main lab folder:

```bash
cd ~/migration-lab
```

One of the files we created earlier was `plan.md`, intended for the documentation of the migration to Linux project. To view its contents we use:

```bash
cat proyectos/2026/migracion-linux/documentacion/plan.md
```

`cat` displays the contents of one or more files in the terminal. In this case, it shows no text and returns straight to the Bash prompt, because **`plan.md` exists but is still empty**.

![Viewing an empty file with cat](../../imagenes/archivos_linux/consultaContenidoArchivoVacio.png)

*Figure 1. Viewing the `plan.md` file before entering any content.*

!!! tip "Creating a file is not the same as writing to it"
    With `touch` we create the file without adding information. `cat` helps us check what it contains, but **does not modify it**. To write and edit we will use a text editor.

## 2. Editing and saving a document with `nano`

### 2.1. Opening the file

To start documenting the project, we open `plan.md` with the terminal editor `nano`:

```bash
nano proyectos/2026/migracion-linux/documentacion/plan.md
```

Unlike `cat`, `nano` lets us **write and modify text**. In our lab we entered a document with the company name, the objectives, the planned tasks and the project status.

![Migration plan document open in nano](../../imagenes/archivos_linux/contenidoArchivoPlan.png)

*Figure 2. Editing the migration to Linux plan with `nano`.*

The file uses the `.md` extension, used for documents written in **Markdown**. That is why it contains marks such as `#` and `##` to identify titles and sections. In `nano` we edit the original text; we are not looking at a formatted web page.

### 2.2. Saving the changes and exiting

Once the document is finished, we use the following key combinations:

| Action | Keys | Result |
| --- | --- | --- |
| Save the file | `Ctrl + O` | `nano` asks you to confirm the file name. |
| Confirm saving | `Enter` | Writes the changes to the file. |
| Close the editor | `Ctrl + X` | Returns to the terminal. |

If an asterisk (`*`) appears next to the file name at the top of `nano`, it means there are unsaved changes. The letter in `Ctrl + O` is the letter **o**, not the number zero.

### 2.3. Checking the result with `cat`

Once the document has been saved, we view its contents again:

```bash
cat proyectos/2026/migracion-linux/documentacion/plan.md
```

![Viewing plan.md after saving it](../../imagenes/archivos_linux/comprobarContenidoPlan.png)

*Figure 3. Checking the contents saved in `plan.md` with `cat`.*

Now the text of the plan does appear. Comparing figures 1 and 3 shows that the file has gone from empty to containing information. It also confirms that the changes made with `nano` have been saved correctly.

## 3. Viewing parts of a document with `head` and `tail`

When a file contains many lines, we may not need to see all of it. To view its beginning or its end there are two especially useful commands.

### 3.1. Showing the first lines with `head`

We run:

```bash
head -n 5 proyectos/2026/migracion-linux/documentacion/plan.md
```

- **`head`** shows the beginning of the file.
- **`-n 5`** requests the first five lines.
- **The path** indicates which document we want to view.

![Viewing the first five lines with head](../../imagenes/archivos_linux/consultaPrimerasLineas.png)

*Figure 4. Output of `head -n 5` on the migration plan.*

The screenshot shows the beginning of the document. Remember that **blank lines also count**: the command does not look for five lines of text, but for the first five actual lines of the file.

### 3.2. Showing the last lines with `tail`

To view the end of the same document we run:

```bash
tail -n 5 proyectos/2026/migracion-linux/documentacion/plan.md
```

![Viewing the last five lines with tail](../../imagenes/archivos_linux/consultaUltimasLineas.png)

*Figure 5. Output of `tail -n 5`, with the last tasks and the project status.*

In this case we see the last planned tasks and the **Estado** (status) section, including the blank space between the two blocks. As with `head`, empty lines are included in the count.

| Command | What it lets you view | Does it modify the file? |
| --- | --- | --- |
| `cat archivo` | The complete contents. | No. |
| `head -n 5 archivo` | The first five lines. | No. |
| `tail -n 5 archivo` | The last five lines. | No. |

!!! tip "Use in a company"
    `head` can be used to review the header of a document or CSV file. `tail` is useful for viewing the most recent messages in a log that adds new entries at the end.

## 4. Preparing documents for different departments

To continue the lab we also need information in the other files created with `touch`. We edit them with `nano` and check their contents with `cat`, just as we did with `plan.md`.

### 4.1. Administrative record: `empleados.txt`

We open the staff file:

```bash
nano administracion/empleados.txt
```

We enter a **fictitious** record with three employees, identifiers, departments and job titles. Then we save and exit `nano`.

![Record of fictitious employees in nano](../../imagenes/archivos_linux/prepararFicheroEmpleados.png)

*Figure 6. Preparing Migration's staff record with `nano`.*

To verify that it has been saved, we run:

```bash
cat administracion/empleados.txt
```

![Reading the employee record with cat](../../imagenes/archivos_linux/catEmpleados.png)

*Figure 7. Checking the contents of `empleados.txt` from the terminal.*

The `.txt` file contains text organised in lines. In this example, each employee appears in a block with their information, which makes it easy for a person to read.

### 4.2. IT inventory: `inventario.csv`

Next, we open the IT department's inventory:

```bash
nano informatica/inventario.csv
```

The contents start with a header row:

```text
ID,Equipo,Departamento,Estado
```

We then add six fictitious computers with their identifier, type, department and status. The fields are separated by **commas** and each line represents a record.

![Preparing the CSV inventory in nano](../../imagenes/archivos_linux/prepararInventario.png)

*Figure 8. Editing the IT equipment inventory in CSV format.*

After saving the changes, we check it with:

```bash
cat informatica/inventario.csv
```

![Output of cat on inventario.csv](../../imagenes/archivos_linux/catInventario.png)

*Figure 9. Viewing the CSV inventory from the terminal.*

Although `empleados.txt`, `inventario.csv` and `plan.md` are organised differently, all three are **text files**: we can edit them with `nano` and read them with `cat`. The extension helps recognise the intended use, but does not by itself change how these commands work.

!!! info "How do these documents differ?"
    - **`.txt`:** text with no required structure.
    - **`.csv`:** data organised in rows and delimited fields, separated by commas in our example.
    - **`.md`:** text with Markdown marks to organise titles, lists and other elements.

## 5. Watching changes in real time with `tail -f`

So far `tail` showed the end of a file and finished. With the **`-f` (*follow*)** option, it can keep running to show new lines as they are added. This is a common feature when reviewing log files.

To try it, we simulate IT department incidents using **two terminals**.

### 5.1. Creating and watching a log file

In the first terminal, from `~/migration-lab`, we create an empty file:

```bash
touch informatica/incidencias.log
```

Then we start following it:

```bash
tail -n 5 -f informatica/incidencias.log
```

![Starting to follow the incident file with tail](../../imagenes/archivos_linux/monitorizacionArchIncidencias.png)

*Figure 10. `tail -f` waits for new lines in the empty file.*

As the file does not yet contain any information, no entries appear. **The terminal is not frozen:** `tail` keeps running and waiting for new lines.

### 5.2. Adding incidents from another terminal

We open a second terminal tab or window and go to the lab:

```bash
cd ~/migration-lab
```

From this second terminal we run two instructions, one after the other:

```bash
printf '%s\n' 'INFO - Inventario informatico revisado' >> informatica/incidencias.log
printf '%s\n' 'AVISO - Equipo EQ005 pendiente de revision' >> informatica/incidencias.log
```

Here `printf` generates a line of text and `>>` **appends it to the end** of `incidencias.log` without deleting the previous ones. This syntax is an example of Bash output redirection, which we can study in more detail in another section of the guide.

![Simulating a new entry in the log](../../imagenes/archivos_linux/simulacionEventoInfo.png)

*Figure 11. Adding the first incident from the second terminal.*

### 5.3. Checking the monitoring and stopping it

Back in the first terminal, we see that the entries appear automatically, without running `tail` again:

```text
INFO - Inventario informatico revisado
AVISO - Equipo EQ005 pendiente de revision
```

![Final result of following the incidents in real time](../../imagenes/archivos_linux/ResultSimulacionEventoAviso.png)

*Figure 12. The first terminal shows the two lines added to the log.*

To stop following, we press **`Ctrl + C`** in the terminal running `tail -f`. This stops the command, but **does not delete the file or its contents**.

!!! tip "Difference between viewing and following a log"
    - `tail -n 5 archivo` shows the last five lines available at that moment and finishes.
    - `tail -n 5 -f archivo` shows those lines and keeps waiting for new entries.

    Following a log is useful when we need to see what messages an application adds to it while it is running.

## 6. Result of the exercises

After these operations, Migration's structure contains the following documents:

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
│               └── plan.md
└── copias-seguridad/
```

We have used `nano` to write and save information, `cat` to read complete files, `head` and `tail` to view parts of their contents and `tail -f` to watch new entries in a log. We have also seen how `printf` together with `>>` lets us append text to the end of a file.

The documents created **will be kept for the following exercises**. In the next section, [**Copying, moving and renaming**](copia-movimiento.md), we will learn to duplicate them, move them between folders and change their names without starting a new lab.
