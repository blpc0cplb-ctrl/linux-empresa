# Windows and Linux: differences and interaction

## Differences between Windows and Linux

Windows and Linux are operating systems that let you use applications, manage files, administer users and control a computer's resources. Although they share many functions, they differ in how they are organised, their administration tools and the way they manage certain components.

Windows is an operating system developed by Microsoft, widely used on personal computers and in business environments. Linux distributions, on the other hand, combine the Linux kernel with different tools and applications, offering alternatives for desktops, servers and other infrastructure.

For an employee used to Windows, the most important change is not just learning new commands, but also understanding how the system is organised and administered.

One of the most visible differences is the way files and directories are organised, which is explained in more detail in [File system organisation](sistema-archivos.md).

### Main differences

| Feature | Windows | Linux |
| :--- | :--- | :--- |
| **Licensing** | Proprietary system, generally subject to commercial licences. | The kernel is open source and many distributions can be used free of charge, although commercial solutions exist. |
| **User interface** | Has an integrated graphical environment and administration tools. | Can use different graphical environments or run without one, especially on servers. |
| **File system** | Usually organises drives with letters, such as `C:\` or `D:\`. | Uses a directory structure that starts at the root `/`, where mounted file systems are integrated. |
| **Terminal** | Provides tools such as CMD and PowerShell. | Uses different shells, such as Bash, to run commands and scripts. |
| **Software installation** | Applications can be installed with installers, the Microsoft Store or managers such as WinGet. | Usually uses repositories and package managers, such as APT or DNF, as well as other methods. |
| **Users and permissions** | Manages accounts and permissions with graphical tools, commands and mechanisms such as ACLs. | Manages users, groups and permissions with graphical tools, commands and mechanisms such as traditional permissions and ACLs. |
| **System configuration** | Combines graphical tools, configuration files and the Windows Registry. | Many settings are stored in text files, often inside `/etc`. |
| **Service administration** | Provides the Services manager and tools such as PowerShell. | Many distributions use `systemd` and tools such as `systemctl`. |

### Tools for everyday work

Moving to Linux does not necessarily mean giving up a company's usual applications. Some programs are available for both operating systems, and other alternatives let you carry out similar tasks.

The following table shows some examples of tools that can be used in different professional areas.

| Work area | Common tools on Windows | Options available on Linux |
| :--- | :--- | :--- |
| **Office** | Microsoft Office | LibreOffice, ONLYOFFICE |
| **Web browsing** | Microsoft Edge, Google Chrome | Firefox, Chromium, Google Chrome |
| **Email** | Microsoft Outlook | Thunderbird, webmail clients |
| **Communication** | Microsoft Teams, Zoom | Microsoft Teams (web version), Zoom |
| **Design and editing** | Adobe Photoshop, Illustrator | GIMP, Inkscape |
| **Software development** | Visual Studio Code, Git | Visual Studio Code, Git |
| **Virtualisation** | Hyper-V, VirtualBox | KVM/QEMU, VirtualBox |
| **Remote administration** | Remote Desktop, PuTTY, OpenSSH | OpenSSH, Remmina |
| **Network analysis** | Wireshark | Wireshark, tcpdump |
| **Backups** | File History and other tools | Déjà Dup, rsync, BorgBackup |

Bear in mind that these applications do not always offer exactly the same features, nor are they always fully compatible with each other. Before replacing a program, the company should check that the chosen alternative can carry out the necessary tasks and work with its file formats.

Some tools, such as Visual Studio Code, Git or Wireshark, are available on both Windows and Linux. In these cases, employees can keep using programs they already know.

!!! tip "Gradual adaptation to the working environment"

    Before changing the operating system of a workstation, it is advisable to identify the applications the employee uses and check whether they, or suitable alternatives, are available on Linux.

    This way, the transition can be planned without unnecessarily interrupting the company's usual tasks.

### Practical example: listing files and directories

The same operation can be carried out with different commands depending on the operating system.

For example, to view the contents of the current directory we can use:

=== "Windows (CMD)"

    ```cmd
    dir
    ```

    Shows the files and folders in the current directory.

=== "Linux (Bash)"

    ```bash
    ls -la
    ```

    Shows files and directories, including hidden ones, along with additional information such as permissions and owners.

Although the syntax is different, both commands let you view the contents of a directory.

### Adapting to a Linux environment

Moving from Windows to Linux does not require abandoning all familiar tools. Many everyday tasks, such as opening documents, browsing the Internet or managing folders, can be done through graphical interfaces similar to those used on Windows.

However, learning to use the terminal opens up other administration possibilities, which are especially useful on servers and in business environments where some tasks are carried out remotely or automatically.

!!! info "Do you always have to use the terminal?"

    No. Linux can be used through a graphical interface, depending on the distribution and how it was installed.

    Even so, knowing the basic commands makes administration, troubleshooting and task automation easier, so it is an important skill for anyone working with Linux systems.

## Graphical interface and terminal

Linux lets you interact with the system in different ways, depending on the user's needs and the computer's configuration. The two most common are the **graphical user interface (GUI)** and the **command-line interface (CLI)**.

Both let you carry out tasks such as managing files, running applications or configuring the system, although they use different methods of interaction.

### Graphical interface (GUI)

The **graphical user interface** lets you interact with the system through visual elements such as windows, icons, menus and buttons.

It will feel familiar to Windows users, since many operations can be carried out with the mouse and keyboard without typing commands.

Linux offers different desktop environments, notably GNOME, KDE Plasma and Cinnamon. These provide graphical tools to manage files, run programs and configure different aspects of the system.

### Command-line interface (CLI)

The **command-line interface** lets you interact with the system by entering text instructions.

Instead of using windows and menus to carry out an operation, the user types a command that the system interprets and runs.

This way of working is especially useful in system administration, since it makes it easier to run repetitive tasks, automate procedures and manage servers remotely.

### What is the difference between a terminal and a shell?

Although the two terms are often used interchangeably, they refer to different components:

- **Terminal:** the interface or application that lets you enter commands and see their output. In a graphical environment, a terminal emulator is normally used.

- **Shell:** the program that interprets the instructions entered by the user and runs commands and other operations. One of the most widely used shells on Linux is **Bash**, although there are others, such as Zsh.

For more information on how it works and what it can do, see the [official GNU Bash manual](https://www.gnu.org/software/bash/manual/).

For example, when we open a terminal application and type a command, the shell interprets it and asks for it to be run.

| Concept | Function |
| :--- | :--- |
| **GUI** | Lets you interact through graphical elements. |
| **CLI** | Lets you enter instructions as text. |
| **Terminal** | Provides an environment in which to enter commands and view results. |
| **Shell** | Interprets commands and runs programs and scripts. |
| **Bash** | A shell widely used on Linux systems. |

### Practical example: creating a directory

The same operation can be carried out from the graphical interface or from the terminal.

Imagine an employee needs to create a folder called `proyecto-linux` in their home directory.

=== "Graphical interface"

    1. Open the file manager.
    2. Go to the user's home folder.
    3. Right-click on an empty space.
    4. Choose the option to create a folder.
    5. Enter the name `proyecto-linux` and confirm.

=== "Linux terminal"

    We can carry out the same operation by running:

    ```bash
    mkdir ~/proyecto-linux
    ```

    The `mkdir` command creates a directory, and the `~` symbol represents the current user's home directory in this context.

    To check that it exists, we can run:

    ```bash
    ls -ld ~/proyecto-linux
    ```

    This last command shows information about the directory created, including its permissions and owner.

Both methods achieve the same result, although through different procedures.

### Which method is best?

The choice depends on the task to be carried out and the user's knowledge.

The graphical interface is especially convenient for everyday operations, while the terminal has advantages for administering servers, automating tasks and running repetitive procedures.

In addition, some Linux servers are installed without a graphical environment to reduce resource usage and the number of components that need maintenance. In these cases, administration is usually carried out with commands, either locally or over remote connections.

!!! tip "Where to start?"

    If you are used to Windows, you can start by using a Linux graphical environment to become familiar with its applications and how files are organised.

    As you progress, learning the basic commands will let you carry out the same tasks from the terminal and discover other administration possibilities.

    There is no need to give up the graphical interface: both ways of interacting can complement each other.
