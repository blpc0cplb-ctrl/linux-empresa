# Basics and first commands

Before navigating Linux, it helps to understand which tool we are using and how to interpret the instructions written in it. This will let us work more independently and understand the screenshots that appear in the **Migration** documentation.

## Terminal, shell and Bash

Although they are often used as synonyms, **terminal** and **shell** refer to different components:

| Concept | What does it do? |
|---|---|
| **Terminal** | Application that lets you type instructions and view their results. |
| **Shell** | Interpreter that processes the instructions and runs programs or its own operations. |
| **Bash** | Shell (*Bourne Again Shell*) that we will use in our Debian lab. |

For example, in GNOME we open a terminal application and, inside it, Bash receives the commands we enter.

!!! info "Usefulness in business environments"

    The terminal lets you look up information, manage services and work on systems without a graphical environment. It can also be used remotely, for example over SSH, although remote connections will be covered in another section.

## The Bash prompt

When we open our terminal, a prompt similar to this one appears:

```text
migration@mkdocs:~$
```

It is called the **prompt** and indicates that Bash is ready to receive instructions. Each part provides information:

| Element | Meaning |
|---|---|
| `migration` | User who has logged in. |
| `@` | Separator between the user and the computer name. |
| `mkdocs` | Computer name (*hostname*). |
| `:` | Separator included in this prompt format. |
| `~` | The user's home directory: `/home/migration`. |
| `$` | Usual symbol for a session without superuser privileges. |

If we go into the `Documentos` folder, the prompt may change to `migration@mkdocs:~/Documentos$`.

!!! note "The prompt is not part of the command"

    When you copy an example from this guide, type only the instruction: **you don't need to type** `migration@mkdocs:~$`. Its appearance may also vary depending on the Bash configuration.

## How a command is written

Many programs follow a structure like this:

```text
comando [opciones] [argumentos]
```

The square brackets in this pattern represent parts that may be optional; normally they are **not typed literally**.

For example:

```bash
ls -l Documentos
```

| Part | Role in this example |
|---|---|
| `ls` | Command that shows the contents of a directory. |
| `-l` | Option that requests a detailed listing. |
| `Documentos` | Argument that identifies the directory we want to look at. |

Options usually start with `-` or `--`. In some programs several short options can be combined, as we will see with `ls -la`.

## Identifying the session and the location

Before carrying out operations, we can check who is logged in, what the computer is called and where we are.

### User and computer name

```bash
whoami
hostname
```

In our lab, the results are `migration` and `mkdocs`, respectively. This confirms the user's identity and the name given to the system during the Debian installation.

### Working directory: pwd

```bash
pwd
```

The `pwd` command (*Print Working Directory*) shows the **absolute path** of the current directory. When we first open the terminal in our case, it returns:

```text
/home/migration
```

![Output of pwd in the Migration lab](../../imagenes/terminal/terminal-pwd.png)

*Figure 1. Checking the current working directory with `pwd`.*

The `~` symbol in the prompt represents that home directory, but `pwd` lets you see its full path. This check will be useful when we start moving between different folders.

!!! tip "Three quick checks"

    Whenever you are unsure about your session, remember `whoami` (who am I), `hostname` (which computer am I on) and `pwd` (which directory am I in).

[Continue: exploring files and directories](exploracion.md)
