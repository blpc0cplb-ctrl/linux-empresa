# Step-by-step Debian installation

Once the virtual machine has been prepared in VirtualBox, we start installing **Debian GNU/Linux 13 (Trixie)**.

During this procedure we will configure the language, the network, the user accounts, the storage and the components needed to have a working system.

The installation is carried out on the virtual disk prepared earlier, without modifying the host computer's operating system.

## 1. Starting the installer

We start the virtual machine with the Debian ISO image attached to its virtual optical drive.

When it boots, the installation menu appears, from which we select **Graphical install**.

![Debian installation start menu](../../imagenes/instalacion-debian/instalacionGrafica.png)

*Figure 1. Start menu of the Debian installer.*

This option starts the graphical installation wizard. In our environment, the following screens were shown through a text interface, which also lets you carry out all the necessary operations.

!!! info "Graphical and text-mode installation"

    Debian provides different interfaces for carrying out the installation.

    Although they look different, both let you configure the fundamental aspects of the operating system.

## 2. Configuring language and locale

On the first screens we select the system's regional settings.

| Parameter | Configuration |
|---|---|
| Language | Spanish |
| Country | Spain |
| Keyboard layout | Spanish |
| Time zone | Peninsula (mainland Spain) |

These options adapt the system language, keyboard and time settings to our working environment.

Choosing the time zone is especially important so that the system records the date and time of operations correctly.

## 3. Initial network configuration

During installation, Debian detects the virtual network adapter and configures it initially using DHCP.

In our lab the interface `enp0s3` was detected, connected through VirtualBox's NAT adapter.

The installer then asks for the name that will identify the computer.

We enter:

`mkdocs`

![Configuring the computer name](../../imagenes/instalacion-debian/ConfigNombreMaq.png)

*Figure 2. Assigning the computer name during installation.*

This name is known as the **hostname** and identifies the system within its network environment.

Next, Debian asks for a domain name. In our case we leave the field empty, since we have not yet configured a domain for the lab.

!!! info "Hostname and domain name"

    The hostname identifies a computer, while the domain places it within a network namespace.

    A domain is not needed for our first exercises, although we will later study its usefulness in business environments.

## 4. Creating users and passwords

Debian asks us to configure the accounts that will be used to access and administer the system.

First, the configuration of the `root` account appears, which has full administrative privileges.

In our lab we left its password empty during installation. This way, Debian disables direct password access to this account and allows the first user created to carry out administrative tasks using `sudo`.

We then create the regular account with the following details:

| Parameter | Value |
|---|---|
| Full name | `migration` |
| User name | `migration` |
| Home directory | `/home/migration` |
| Computer name | `mkdocs` |

The installer also asks us to set and confirm a password for the new user.

!!! warning "Password security"

    Passwords should be strong and should not appear in screenshots, documents or repositories.

    In a business environment, administrative accounts and access permissions should be configured according to the organisation's security policies.

Once the installation is complete, the user will be able to open a terminal with the following prompt:

`migration@mkdocs:~$`

This prompt identifies the user, the computer and the current working directory.

## 5. Disk partitioning

Partitioning means organising the space on a disk into different areas that the operating system can use to store files and other data.

During installation we selected the method:

**Guided – use entire disk.**

We then chose the virtual disk presented by VirtualBox:

`/dev/sda - 43,9 GB ATA VBOX HARDDISK`

Finally, we selected the **All files in one partition** scheme, recommended for simple installations.

### Partition scheme

The installer generated the following layout:

![Debian partitioning scheme](../../imagenes/instalacion-debian/esquemaParticionado.png)

*Figure 3. Partition layout proposed by the installer.*

| Partition | Size | File system or use |
|---|---|---|
| `/dev/sda1` | 41.6 GB | `ext4`, mounted on `/` |
| `/dev/sda5` | 2.3 GB | Swap area (*swap*) |

The main partition uses **ext4**, a common file system on Linux.

Its mount point is `/`, known as the root directory, from which the whole system file structure is organised.

The second partition is used for *swap*, a disk area that Linux can use to support memory management.

!!! info "Why do we use a single main partition?"

    This scheme simplifies the installation and the initial administration of the system.

    In business environments more complex schemes can be used, with separate partitions, LVM or encryption, depending on security and storage needs.

### Confirming the partitioning

After reviewing the partitions, we select the option **Finish partitioning and write changes to disk**.

Debian asks for a final confirmation before applying the changes.

![Partitioning confirmation](../../imagenes/instalacion-debian/confirmParticionado.png)

*Figure 4. Confirming the changes that will be applied to the virtual disk.*

We check that the operations affect the virtual disk `/dev/sda` and confirm that the changes should be written.

!!! warning "Check the disk before confirming"

    Formatting deletes any data that previously existed on the selected partitions.

    Before confirming any partitioning, it is essential to identify the target device correctly.

    In this lab, the operation is carried out on the virtual disk created for Debian.

## 6. Configuring the repositories

After installing the base system, Debian configures the APT package manager.

First, it asks whether we want to scan other installation media. We select **No**, because we are using a `netinst` image and have an Internet connection.

Next, we configure a network mirror to obtain the necessary packages.

We choose Spain as the country and keep the recommended server:

`deb.debian.org`

![Selecting the Debian mirror](../../imagenes/instalacion-debian/servReplicaDebian.png)

*Figure 5. Selecting the mirror server for downloading packages.*

A mirror gives access to the software packages available for Debian.

The HTTP proxy configuration also appears. We leave this field empty, since our lab does not use a proxy server.

!!! info "What is APT?"

    APT (Advanced Package Tool) is the package management system normally used on Debian.

    It lets you install, update and remove software, also handling the necessary dependencies.

    We will learn how to use its commands in the system administration exercises.

## 7. Selecting software

Once the repositories are configured, the installer lets you select different groups of programs.

For the Migration lab we chose the following options:

| Option | Component |
|---|---|
| 1 | Debian desktop environment |
| 2 | GNOME |
| 11 | SSH server |
| 12 | Standard system utilities |

![Selecting software during installation](../../imagenes/instalacion-debian/seleccProgramasInst.png)

*Figure 6. Selecting the components to be installed on Debian.*

The **GNOME** environment provides a graphical interface from which we can use applications and manage certain system options.

The **SSH** server will allow secure remote connections when we cover administering computers over the network.

The standard utilities include common tools for the operation and basic administration of Debian.

## 8. Installing the GRUB boot loader

After installing the selected components, Debian asks us to configure the boot loader.

For this we use **GRUB (GRand Unified Bootloader)**.

GRUB starts the installed operating system, loading the components needed during boot.

In our lab we confirmed its installation and selected the whole virtual disk as the target:

`/dev/sda`

![Selecting the device on which to install GRUB](../../imagenes/instalacion-debian/instalacionGrub.png)

*Figure 7. Installing GRUB on the Debian virtual disk.*

By using the whole disk as the target in this BIOS-mode installation, we allow the virtual machine to boot Debian from its own storage.

## 9. Finishing the installation

Once GRUB is installed, Debian completes the system configuration and shows a message indicating that the installation has finished.

![Debian installation complete](../../imagenes/instalacion-debian/finalizacionInstalacion.png)

*Figure 8. Confirmation that the installation is complete.*

We select the option to continue and restart the virtual machine.

After the restart, Debian boots from the virtual disk and shows the login screen, where we can log in with the user `migration`.

The appearance of the graphical environment confirms that the system has booted, although we still need to carry out some checks to verify that the installed components work.

These checks are described in the next section:

[Continue with checks and fine-tuning](comprobaciones.md)
