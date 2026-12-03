# Navigating between directories with cd

Once we know how to view the contents of a folder with `ls`, the next step is to **move around the file system**. To do this we use `cd` (*Change Directory*), a Bash built-in command that changes the session's working directory.

The general directory structure and the meaning of paths are presented in [File system organisation](../../introduccion/sistema-archivos.md). Here we will focus on applying them with real commands.

## Relative and absolute paths

Before using `cd`, let's recall the difference:

| Type of path | Starting point | Example |
|---|---|---|
| **Relative** | The directory we are working in. | `Documentos` |
| **Absolute** | The root directory `/`. | `/home/migration/Documentos` |

That is why a path that starts with `/` gives access to the same location regardless of the directory from which we run the command.

## Entering a folder with a relative path

We start from `/home/migration` and run:

```bash
cd Documentos
pwd
```

The second command shows `/home/migration/Documentos`. Notice also that the prompt changes to `migration@mkdocs:~/Documentos$`.

![Accessing Documentos with a relative path](../../imagenes/terminal/terminal-cd-documentos.png)

*Figure 1. Changing directory and checking the location with `pwd`.*

We did not need to type the full path because `Documentos` exists inside the directory we started from.

## Going back to the parent directory

From `Documentos` we run:

```bash
cd ..
pwd
```

Bash returns to `/home/migration`, because `..` represents the **parent directory**.

![Returning to the parent directory with cd](../../imagenes/terminal/terminal-cd-padre.png)

*Figure 2. Using `cd ..` to go up one level in the hierarchy.*

!!! info "Two special entries"

    `.` represents the current directory and `..` represents the parent directory. They appear in listings with `ls -a` and can also be used when writing paths.

## Going straight to the root directory

```bash
cd /
pwd
ls
```

In this sequence, `pwd` returns `/` and `ls` shows main directories such as `etc`, `home`, `usr`, `var` or `tmp`.

![Accessing and listing the Linux root directory](../../imagenes/terminal/terminal-cd-raiz.png)

*Figure 3. Viewing the root of the file system.*

The root `/` should not be confused with `/root`, which is usually the superuser's home directory.

## Accessing a location with an absolute path

To view the directory that holds many of the system's configuration files we can type:

```bash
cd /etc
pwd
```

![Accessing the etc directory with an absolute path](../../imagenes/terminal/terminal-cd-etc.png)

*Figure 4. Going directly to the `/etc` directory.*

Since the path starts with `/`, it does not depend on the previous location. In this exercise we have only accessed the directory, **without modifying its contents**.

## Returning to the home directory or the previous one

To return to the home directory we use:

```bash
cd ~
```

`cd` without arguments also works. In our environment, both usually take us to `/home/migration`.

There is another, different operation: **returning to the previous working directory**.

```bash
cd -
```

In our exercise we ran `cd -` after moving from `/home/migration` to `/etc`, so we returned to `/home/migration`.

![Returning to the previous directory with cd -](../../imagenes/terminal/terminal-cd-anterior.png)

*Figure 5. Using `cd -` and checking the recovered path.*

As well as changing directory, `cd -` normally shows the path it has returned to. Bash remembers this location in the `OLDPWD` variable.

!!! warning "Don't confuse cd .. and cd -"

    `cd ..` **goes up one level** to the parent directory. `cd -` **returns to the previous location**, even if it is somewhere else in the system. They are different operations.

## Navigation summary

| Command | Function |
|---|---|
| `cd Documentos` | Enter `Documentos` from the current directory. |
| `cd ..` | Go up to the parent directory. |
| `cd /` | Go to the root of the system. |
| `cd ~` or `cd` | Return to the home directory. |
| `cd /etc` | Go directly to `/etc` using an absolute path. |
| `cd -` | Return to the previous working directory. |

There is no need to memorise every example: the key idea is to **identify where we are and choose the right path** to reach the desired location.

[Continue: help and history](ayuda-historial.md)
