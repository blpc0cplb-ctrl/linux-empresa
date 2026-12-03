# Preparing the virtual machine in VirtualBox

Before installing Debian, we need to prepare the environment in which the operating system will run.

To do this we will use **Oracle VirtualBox**, a virtualisation tool that lets you create virtual machines and run other operating systems inside your usual computer.

In the **Migration** lab, we will use a Debian virtual machine to carry out the exercises without having to install Linux directly on the physical work computer.

## 1. Preparing the installation image

The first step is to get a Debian ISO image from its [official website](https://www.debian.org/distrib/).

In our lab we used the following file:

`debian-13.7.0-amd64-netinst.iso`

This image corresponds to Debian 13 (Trixie), for 64-bit systems, and uses the network installer (*netinst*).

The *netinst* image contains the basic components needed to start the installation, while other packages can be downloaded from the Debian repositories over an Internet connection.

!!! info "What is an ISO image?"

    It is a file that contains a copy of an installation medium. VirtualBox can use it as a virtual optical drive from which to boot and install the operating system.

## 2. Creating the virtual machine

We open Oracle VirtualBox and select the **New** option to start creating a virtual machine.

We enter the following details:

| Parameter | Configuration |
|---|---|
| Name | `Debian-LinuxEmpresa-Migration` |
| Operating system | Linux |
| Distribution | Debian 64-bit |
| ISO image | `debian-13.7.0-amd64-netinst.iso` |

We also choose the location where the virtual machine files will be stored.

During creation, we disable the **Unattended Installation** option.

This way, we can carry out the Debian installation process manually, configuring the language, users, partitions and components we need.

!!! tip "Manual and unattended installation"

    A manual installation lets the user decide the system parameters during the process.

    In an unattended installation, most of these decisions are made in advance so that the installer can run with less intervention.

    For this lab we will use the manual installation, since it lets us learn about the main phases of the procedure.

## 3. Allocating hardware resources

Once the virtual machine has been defined, we configure the resources it will use.

In our lab we allocated:

| Resource | Configuration |
|---|---|
| RAM | 4096 MB |
| Virtual processors | 2 |

![Memory and processor configuration in VirtualBox](../../imagenes/instalacion-debian/VirtualHardware.png)

*Figure 1. Allocating RAM and virtual processors.*

RAM gives the operating system and its applications working space while they run.

The virtual processors represent the processing capacity that VirtualBox assigns to the machine.

The chosen configuration is suitable for starting to work with Debian and the GNOME desktop environment in our lab.

!!! warning "Allocating resources"

    The resources allocated to the virtual machine are also used by the host computer while it is running.

    For this reason, it is important to allocate a suitable amount of memory and processors without compromising the performance of the main system.

## 4. Configuring the virtual disk

Next, we create the disk on which Debian will be installed.

We used a virtual disk with a configured capacity of approximately **40.9 GiB**, equivalent to about 43.9 GB.

![Virtual disk configuration in VirtualBox](../../imagenes/instalacion-debian/VirtualHardDisk.png)

*Figure 2. Creating and configuring the virtual disk.*

The disk is configured with dynamic allocation, so the file that represents it can grow as data is stored, up to the maximum capacity set.

This makes better use of the space available on the host computer.

!!! info "What is the difference between a dynamic disk and a fixed-size one?"

    A dynamically allocated disk increases the space it physically occupies as it is used.

    A fixed-size disk, on the other hand, reserves the configured space from the moment it is created.

    In both cases, the guest operating system uses a virtual disk with the capacity assigned to it.

## 5. Configuring the network adapter

Before starting the installation, we open the virtual machine settings and select the **Network** section.

In our lab we will use **NAT (Network Address Translation)** mode.

![NAT network adapter configuration](../../imagenes/instalacion-debian/VMConfigRed.png)

*Figure 3. Configuring the network adapter in NAT mode.*

NAT mode lets the virtual machine use the host computer's connection to communicate with external networks, without needing its own address on the local physical network.

This configuration is suitable for our installation, since we will need to download packages from the Debian repositories.

Later on, it will also let us check the system's connectivity using Linux commands.

!!! note "Remote access to the virtual machine"

    Although NAT allows outgoing connections, connections started from other computers towards the virtual machine require additional configuration.

    Later we will look at alternatives such as port forwarding or using other network adapters to carry out remote administration exercises over SSH.

## 6. Starting the installation

Once the resources, disk and network have been configured, we check that the Debian ISO image is attached to the virtual optical drive.

We then start the machine from VirtualBox.

If everything is configured correctly, the Debian installation menu will appear, from which we can start the process.

In our lab we will select the **Graphical install** option to start the installer.

The complete procedure is described in the next section:

[Continue with the Debian installation](debian.md)
