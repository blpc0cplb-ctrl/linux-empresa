# Installing Debian

Bringing Linux into a business environment requires a properly installed and configured system before you start using its tools.

In this section we will learn how to prepare a virtual machine and install **Debian GNU/Linux**, a distribution we will use as a practice environment to become familiar with the operating system and later carry out administration tasks.

To do this, we will work with a virtual machine created with **Oracle VirtualBox**, which lets us use Debian without modifying the main operating system of our computer.

## Objectives

By the end of this section, employees should be able to:

- Identify the resources needed to install Debian.
- Create and configure a virtual machine with VirtualBox.
- Perform a basic installation of Debian.
- Understand the main decisions in the installation process.
- Check the initial operation of the system, the network and the installed services.
- Update the system packages and create a recovery point.

## Lab environment

We used the following configuration to carry out the procedure:

| Element | Configuration |
|---|---|
| Virtualisation software | Oracle VirtualBox |
| Virtual machine name | `Debian-LinuxEmpresa-Migration` |
| Operating system | Debian GNU/Linux 13 (Trixie) |
| Installation image | `debian-13.7.0-amd64-netinst.iso` |
| Architecture | 64-bit (amd64) |
| RAM | 4096 MB |
| Virtual processors | 2 |
| Virtual disk | Approximately 40.9 GiB |
| Network adapter | NAT |
| Desktop environment | GNOME |
| Computer name (hostname) | `mkdocs` |
| Regular user | `migration` |
| Remote access service | SSH |

!!! info "Debian version used"

    Although the installation was started with a Debian 13.7 ISO image, the installed system identifies itself as Debian 13.8.

    This is consistent with the use of network repositories during installation, which provide updated packages.

## Structure of the procedure

The process is divided into three phases that can be consulted independently:

### 1. Preparing the virtual machine

We will configure VirtualBox, allocate the necessary resources and prepare the disk and the network connection.

[Go to VirtualBox preparation](virtualbox.md)

### 2. Installing the operating system

We will install Debian, from the initial configuration to partitioning, software selection and boot loader installation.

[Go to the Debian installation](debian.md)

### 3. Checks and fine-tuning

We will verify that the system works using Linux commands, check connectivity and the installed services, and carry out the first maintenance tasks.

[Go to the initial checks](comprobaciones.md)

## Recommendations before you start

!!! tip "Good practices"

    - Check that the host computer has enough resources to run the virtual machine.
    - Download installation images from official sources.
    - Double-check the selected disk before confirming any partitioning operation.
    - Use strong passwords and avoid showing them in screenshots or documentation.
    - Take a snapshot of the system once you have checked that it works.

The procedure was carried out in a virtualised practice environment. In a real business installation, the configuration would need to be adapted to the organisation's hardware, security and availability requirements.
