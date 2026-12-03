# Exploring files and directories with ls

The `ls` command lets you **view the contents of a directory**. It is one of the most common instructions when you start working with Linux, because it helps us find out what elements exist before accessing them or carrying out operations.

In the following examples we start from the home directory `/home/migration`.

## Viewing the visible elements

We run:

```bash
ls
```

On our Debian system we find the folders `Descargas`, `Documentos`, `Escritorio`, `Imágenes`, `Música`, `Plantillas`, `Público` and `Vídeos` (the Spanish names for Downloads, Documents, Desktop, Pictures, Music, Templates, Public and Videos).

![Visible contents of the home directory with ls](../../imagenes/terminal/terminal-ls.png)

*Figure 1. Basic listing of the `migration` user's folders.*

By default, `ls` does not show elements whose names start with a dot. This does not mean that there are no other files or folders.

## Viewing a detailed listing

To get more information we use the `-l` option:

```bash
ls -l
```

![Detailed directory listing with ls -l](../../imagenes/terminal/terminal-ls-l.png)

*Figure 2. Additional information about the elements shown by `ls -l`.*

One of the lines we get is:

```text
drwxr-xr-x 2 migration migration 4096 nov 28 19:35 Documentos
```

We interpret it from left to right:

| Element | Interpretation |
|---|---|
| `d` | The element is a directory. |
| `rwxr-xr-x` | Permissions assigned to the owner, the group and other users. |
| `2` | Number of hard links to the directory. |
| `migration` | Owning user. |
| `migration` | Owning group. |
| `4096` | Size shown in bytes for this entry, **not** the total size of the files it contains. |
| `nov 28 19:35` | Date and time of last modification. |
| `Documentos` | Directory name. |

In the permissions field, `r` means read, `w` write and `x` execute or access, depending on the type of element. For now it is enough to recognise where it is: permission management will be covered later.

!!! info "What does total 32 mean?"

    The `total 32` line at the beginning of our output **does not count 32 files**. It summarises the storage blocks counted for the entries in the listing; its value depends on the contents and the units used by `ls`.

## Showing hidden files and folders

In Linux, certain configuration files usually start with a dot. To include them in the listing we run:

```bash
ls -a
```

The `-a` option (*all*) also shows those elements. Among those that appear in our home directory are:

| Element | What it is usually used for |
|---|---|
| `.bashrc` | Bash configuration for interactive sessions. |
| `.bash_history` | Command history that Bash can save. |
| `.config` | Configuration for various applications. |
| `.cache` | Application cache data. |
| `.ssh` | Configuration files and keys related to SSH. |

The entries `.` (current directory) and `..` (parent directory) also appear. They are not folders we created: they are part of the way directory navigation is represented.

## Combining options: ls -la

We can use both options at once:

```bash
ls -la
```

- `-l` requests a **detailed listing**.
- `-a` includes **hidden elements**.
- `-la` combines both behaviours.

![Detailed listing including hidden elements](../../imagenes/terminal/terminal-ls-la.png)

*Figure 3. Actual output of `ls -la` in `/home/migration`.*

In this screenshot we can identify both the usual folders and configuration files, and see that the output includes permissions, owners, sizes and dates.

### Quick comparison

| Command | Result |
|---|---|
| `ls` | Visible elements of the directory. |
| `ls -l` | Visible elements in detailed format. |
| `ls -a` | Visible and hidden elements. |
| `ls -la` | Visible and hidden elements in detailed format. |

!!! tip "Before modifying files"

    Checking the contents of a directory with `ls` first is good practice: it helps confirm that we are working in the right location. In this chapter we do not modify or delete any files.

[Continue: navigating between directories](navegacion.md)
