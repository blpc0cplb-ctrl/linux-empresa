# Getting to know Linux

## What is Linux?
In everyday language, the term **Linux** refers to various operating systems that share the same core. These systems are used on personal computers, servers and many other devices.

In technical terms, **Linux is the kernel**. This component manages the computer's fundamental resources, such as the processor, memory and devices, and allows programs to interact with the hardware.

To provide a complete operating system, the kernel is combined with other tools, libraries and applications. This set is usually offered through so-called **Linux distributions**, such as Ubuntu, Debian or Fedora, which we will study on the next page.

You can learn about their main features in the [Main Linux distributions](distribuciones.md) section.


Linux can be used through a **graphical interface**, with windows and menus, or through a **command-line interface**, which is especially useful for administration tasks. Both ways of interacting can complement each other.
Both are explained in more detail in [Windows, GUI and terminal](windows-linux.md).


One of its main features is that the kernel source code can be viewed, modified and distributed according to its licence. This has encouraged the development of systems adapted to different personal and professional needs.

The Linux kernel source code is published at [The Linux Kernel Archives](https://www.kernel.org/).

### Components of a Linux system

The following diagram shows, in simplified form, the relationship between the user, the applications, the Linux kernel and the hardware.

```mermaid
flowchart TD
    A["User"] --> B["Applications and user interfaces"]
    B --> C["Linux kernel"]
    C --> D["Hardware"]
```

*Figure 1. Simplified representation of the components of a Linux system.*

!!! info "Linux and GNU/Linux"

    Many distributions combine the Linux kernel with tools from the GNU project and other components. For this reason, you may also come across the name **GNU/Linux**, especially when referring to the complete system.
    
    For more information, see the [GNU project documentation](https://www.gnu.org/gnu/linux-and-gnu.en.html).

## Why use Linux in a company?

Linux is used in many business environments thanks to its flexibility, its administration capabilities and its ability to adapt to different needs. It can be used both on workstations and on servers that provide services to other devices on the network.

Using it does not necessarily mean replacing Windows on every computer. In many organisations, both systems can coexist and fulfil different roles depending on the needs of the users and the services to be administered.

### Main advantages

Among the features that make Linux an attractive alternative for companies are:

- **Flexibility and customisation:** the system can be adapted to the needs of each organisation, installing only the components and tools required for a specific role.

- **Administration and automation:** tasks can be carried out using commands, scripts and administration tools, which is especially useful for managing servers, users and services.

- **Stability and availability:** some distributions are aimed at environments where it is important to keep services running continuously, provided the system is properly configured and maintained.

- **Licensing costs:** many distributions can be used without paying for licences. However, deployment, maintenance, training and professional support may involve other costs.

- **Security and access control:** it provides mechanisms to manage users, groups, permissions and services, as well as tools to protect communications and monitor how the system is running.

- **Wide range of applications:** it can be used to host websites, share files, manage databases, make backups and provide network services, among other functions.

### Examples of business use

| Business need | Linux application |
| :--- | :--- |
| Publish a website | Set up a web server with Apache or Nginx. |
| Share documents | Deploy a file server using Samba. |
| Manage databases | Install systems such as MariaDB or PostgreSQL. |
| Administer computers remotely | Use SSH to access other systems securely. |
| Centralise users | Deploy a directory service using OpenLDAP. |
| Make backups | Schedule tasks using scripts and specialised tools. |
| Monitor servers | Use monitoring tools to check their status and performance. |

### Things to bear in mind

Although Linux offers many possibilities, adopting it can also present difficulties.

Some business applications are developed specifically for Windows and may require alternatives or compatibility solutions. In addition, employees used to other operating systems may need training to become familiar with the new environment.

It is also necessary to assess compatibility with the company's devices, the availability of technical support and the knowledge of the staff responsible for administering the computers.

Therefore, choosing Linux should respond to the real needs of each organisation, considering both its advantages and the resources needed to use and maintain it properly.

!!! example "Example of use in a company"

    A company whose employees use Windows for their everyday tasks decides to add a Linux server to centralise certain internal services.

    The IT department configures the server to store shared files, make backups and allow remote administration via SSH.

    In this way, employees can keep using their usual computers while Linux provides some of the services the organisation needs to operate.
