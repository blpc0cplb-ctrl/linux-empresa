# File system organisation

Linux organises files and directories in a **hierarchical tree structure**, in which everything starts from a single main directory, called the **root directory** and represented by the `/` symbol.

Unlike Windows, where we usually find drives identified by letters such as `C:\` or `D:\`, Linux integrates the different file systems into a single directory structure.

For example, an employee's personal documents could be found at the following location:

`/home/empleado/Documentos/informe.txt`

This path indicates that the file `informe.txt` is inside the `Documentos` folder, located in the home directory of the user `empleado`.

## Main directory structure
In Linux, directories have specific functions. Their organisation usually follows the recommendations of the **FHS (Filesystem Hierarchy Standard)**, which sets out criteria for distributing system files.
You can read the [Filesystem Hierarchy Standard specification](https://refspecs.linuxfoundation.org/fhs.shtml) for more information on how system directories are organised.


### Example of a directory hierarchy

The following diagram shows part of the Linux directory structure and how some common locations are organised.

```mermaid
flowchart TD
    R["/ (root)"] --> H["/home"]
    R --> E["/etc"]
    R --> V["/var"]
    R --> U["/usr"]

    H --> P["/home/empleado"]
    P --> D["Documentos"]
    V --> L["/var/log"]
```

*Figure 1. Simplified representation of the Linux directory hierarchy.*


Some of the most important directories are:

| Directory | Main function |
| :--- | :--- |
| `/` | Root directory from which the whole structure starts. |
| `/home` | Usually contains users' home directories. |
| `/root` | Home directory of the superuser `root`. |
| `/etc` | Stores configuration files for the system and its services. |
| `/usr` | Contains many applications, libraries and system resources. |
| `/var` | Stores variable data, such as logs, caches and other files used by services. |
| `/tmp` | Used to store temporary files. |
| `/boot` | Contains files needed for the boot process. |
| `/dev` | Provides special files that represent devices. |
| `/proc` | Provides information about processes and system status through a virtual file system. |
| `/mnt` | Commonly used as a temporary mount point. |
| `/media` | Usually used to mount removable media, such as USB drives. |

!!! info "What does mounting a device mean?"

    In Linux, **mounting** a file system means making it accessible from a directory in the existing structure.

    For example, when you plug in a USB drive, its contents may appear inside `/media`, without having to assign it a drive letter as usually happens on Windows.

    The exact location depends on the distribution and how the system is configured.

!!! note "Are all Linux systems the same?"

    Not necessarily. Although many distributions follow the FHS standard, there may be differences in their organisation.

    For example, in modern distributions such as Ubuntu and Debian, traditional directories such as `/bin` may be symbolic links to locations inside `/usr`.

## Absolute and relative paths

To locate files and directories, Linux uses **paths**, which indicate their location within the system.

There are two main types:

- **Absolute path:** gives the full location of a file or directory starting from the root `/`. For example, `/home/empleado/Documentos/informe.txt`.

- **Relative path:** gives a location using the current working directory as a reference. For example, if we are in `/home/empleado`, we can use `Documentos/informe.txt` to access the same file.

There are also some symbols commonly used in paths:

| Symbol | Meaning |
| :---: | :--- |
| `/` | Represents the root directory and separates the components of a path. |
| `.` | Represents the current directory. |
| `..` | Represents the parent directory. |
| `~` | In Bash, it usually expands to the current user's home directory. |

!!! tip "Difference between / and /root"

    Although their names can be confusing, they are not the same:

    - `/` is the root directory of the whole structure.
    - `/root` is the home directory of the superuser `root`.

    It is also worth remembering that Linux generally distinguishes between upper and lower case in file names. For example, `Informe.txt` and `informe.txt` can be two different files.

## First look at the Linux structure
We can use a few simple commands to see how directories are organised.

```bash title="Explore the directory structure" linenums="1"
pwd
ls /
cd ~
pwd
```

These commands let us:

1. Check the directory we are in with `pwd`.
2. Show the contents of the root directory with `ls /`.
3. Go to our home directory with `cd ~`.
4. Check the new location by running `pwd` again.

The commands in this example do not modify any files or system settings.

??? question "Exercise: interpreting a path"

    Look at the following path:

    `/home/empleado/proyectos/informe.txt`

    **What is the user's home directory? Where is the file located?**

    **Solution:**

    - The home directory is `/home/empleado`.
    - The file is called `informe.txt`.
    - It is stored inside the `proyectos` folder, located in the employee's home directory.

!!! warning "Take care when working with system directories"

    Many directories contain files that Linux needs in order to work.

    Before modifying, moving or deleting files outside your home directory, you should know what they are for and check that you have the appropriate permissions.

    An incorrect change in certain locations, such as `/etc` or `/boot`, could cause the system to malfunction.

[Continue with first steps in Linux](../primeros-pasos/index.md)
