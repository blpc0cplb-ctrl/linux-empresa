# Getting help and using the history in Bash

Linux provides tools that let you **look up command documentation from the terminal itself**. Knowing how to use them is especially important in a professional environment: we don't need to memorise every option, but we do need to know how to find a reliable explanation when we need it.

In our Migration lab we tried four ways of getting information: `man`, `--help`, `help` and `history`.

## Reading manual pages: man

We run:

```bash
man ls
```

The `ls` manual opens; on our Debian system it appears in Spanish.

![Manual for the ls command open on Debian](../../imagenes/terminal/terminal-man-ls.png)

*Figure 1. First page of the manual opened with `man ls`.*

The screenshot shows several relevant sections (with their Spanish headings):

| Section | Information it provides |
|---|---|
| **NOMBRE** (NAME) | Identification of the command and a short description. |
| **SINOPSIS** (SYNOPSIS) | General way of using it. |
| **DESCRIPCIÓN** (DESCRIPTION) | How it works and the options available. |

For example, the synopsis shows a structure similar to `ls [OPCIÓN]... [ARCHIVO]...`. Square brackets indicate optional parts and the ellipsis means that more than one element can be given.

When the manual is open, you can move with the arrow keys, advance one screen with the space bar, search with `/palabra` and exit with the `q` key.

## Getting quick help: --help

Many programs include an option to show how they are used:

```bash
ls --help
```

In our test, a description of the command and its many options appears. For example, `-a` and `--all` express the same option in short and long form.

![Help available with ls --help](../../imagenes/terminal/terminal-ls-help.png)

*Figure 2. Options for `ls` shown directly in the terminal.*

The practical difference is that `man` opens a navigable manual page, while `--help` writes the help directly to the terminal output. **Not all programs accept exactly the same options**, so it is worth checking their documentation.

## Looking up built-in commands: help

Some instructions, such as `cd`, are **Bash built-in commands**. To see their help we use:

```bash
help cd
```

![Bash built-in help for the cd command](../../imagenes/terminal/terminal-help-cd.png)

*Figure 3. Explanation of `cd` provided by Bash.*

In the screenshot we find the description *Change the shell working directory* and the reference to `$OLDPWD`, a variable related to `cd -`.

!!! info "Why is help shown in different languages?"

    In our lab, `man ls` appears in Spanish and `help cd` in English. The available translations can vary between programs, documentation and system components.

## Recalling previous instructions: history

Bash keeps a history that lets you view instructions entered earlier:

```bash
history 10
```

The argument `10` requests the last ten entries of the available history. Our screenshot shows, among others, the instructions `pwd`, `cd /etc`, `cd -`, `man ls`, `ls --help` and `help cd`.

![Recent command history in Bash](../../imagenes/terminal/terminal-history.png)

*Figure 4. Viewing the last ten entries with `history 10`.*

The numbers before the instructions are history entry numbers; **they do not necessarily represent only the commands from the current session**. We can also recall earlier instructions with the up and down arrow keys.

!!! warning "Be careful with sensitive data"

    Avoid entering passwords, tokens or other secrets as command arguments. They may be recorded in the history and, in some environments, become visible to other tools or authorised users.

## Integrated practical application

The operations we have carried out during this chapter can be combined into a lookup and navigation sequence:

```bash
cd ~
pwd
cd Documentos
ls -la
cd /etc
cd -
pwd
history 5
```

This sequence lets us return to the home directory, enter `Documentos`, review its contents, visit `/etc`, return to the previous location and check the recent history. **It is not a new exercise to repeat**: it brings together the checks we already did on Debian and serves as a reference example.

### Which tool to choose

| Need | Tool |
|---|---|
| Read a complete manual | `man comando` |
| Quickly check the available options | `comando --help`, if supported |
| Look up a Bash built-in command | `help comando` |
| Review previous commands | `history` |

For more information, see the [official GNU Bash documentation](https://www.gnu.org/software/bash/manual/), which we will also include in the project's general references.

## Continuing to learn

We now know the basic lookup, navigation and help commands. The next step is to learn how to **create, copy, move, edit and delete files and directories**, operations for which you should always know which location you are working in.

[Continue with Managing files and directories](../archivos/index.md)
