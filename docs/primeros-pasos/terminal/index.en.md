# First steps with the Linux terminal

The **terminal** is one of the fundamental tools for working with Linux. Although Debian has a graphical environment, many lookup, maintenance and administration tasks can also be carried out by typing commands.

At **Migration**, we will use this chapter to become familiar with the Debian GNU/Linux terminal and learn how to move around the file system. There is no need to memorise every instruction: what matters is **understanding what each command does, interpreting its output and knowing where to find help**.

The examples come from our practice environment, with the user `migration` and the computer `mkdocs`.

## What will we learn?

By the end of this chapter you will be able to:

- Recognise the difference between a terminal and the Bash command interpreter.
- Interpret the `migration@mkdocs:~$` prompt and the structure of a command.
- Look up the current user, the computer name and the working directory.
- Examine the contents of directories, including hidden files.
- Move around using absolute and relative paths.
- Consult manuals, options and the command history.

## Structure of the chapter

<div class="grid cards" markdown>

- **1. Basics and first commands**

    ---

    Terminal and shell, the Bash prompt, syntax and the `whoami`, `hostname` and `pwd` commands.

    [Start with the basics](fundamentos.md)

- **2. Exploring files and directories**

    ---

    Using `ls`, detailed listings, hidden files and reading the output.

    [Learn to use ls](exploracion.md)

- **3. Navigating between directories**

    ---

    Differences between paths, moving around with `cd` and its main variants.

    [Practise navigation](navegacion.md)

- **4. Help and history**

    ---

    Using `man`, `--help`, `help` and `history`, with an integrated example.

    [Explore the help tools](ayuda-historial.md)

</div>

## How to use the guide

Commands are shown in code blocks so you can identify and copy them. Below the most representative examples you will find **screenshots taken on our Debian system** and explanations of the results.

!!! tip "Before running a command"

    Check which directory you are working in and read the whole command, especially later on when we learn to modify or delete files. In this chapter we will only use lookup and navigation commands.

We will not yet cover creating, copying or deleting files: those operations are part of the next chapter, **Managing files and directories**.

[Get started: basics and first commands](fundamentos.md)
