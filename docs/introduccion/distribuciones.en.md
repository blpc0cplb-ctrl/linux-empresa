# Main Linux distributions

A **Linux distribution** is an operating system that combines the Linux kernel with a set of tools, applications and components needed for it to work.

There are many distributions, each developed with particular goals. Some prioritise ease of use and the graphical experience, while others are especially aimed at servers, enterprise administration or software development.

Although they share the Linux kernel, they can differ in their interface, the applications included, their update systems and the tools used to install and manage software.

## Best-known distributions


| Distribution | Main features | Typical uses |
| :--- | :--- | :--- |
| **Ubuntu** | Based on Debian. Offers desktop and server versions, including LTS editions with extended maintenance. | Workstations, servers and cloud services. |
| **Debian** | Developed by a community. Its stable branch prioritises reliability and system maintenance. | Servers, workstations and network infrastructure. |
| **Linux Mint** | Focused on making the desktop easy to use, with graphical environments such as Cinnamon. | Personal computers and users who are new to Linux. |
| **Fedora** | Community distribution that includes recent technologies and software versions. | Workstations, software development and servers. |
| **Red Hat Enterprise Linux (RHEL)** | Enterprise distribution with commercial support, maintenance and corporate administration tools. | Enterprise servers and infrastructure. |
| **Rocky Linux** | Community distribution aimed at business environments and designed to remain compatible with RHEL. | Enterprise servers and services. |


### Relationships between distributions

Although all distributions use the Linux kernel, some share the same technological base or belong to related ecosystems.

The following diagram shows these relationships in simplified form:

```mermaid
flowchart TD
    L["Linux distributions"] --> A["Debian family"]
    L --> B["Red Hat ecosystem"]

    A --> D["Debian"]
    D --> U["Ubuntu"]
    U --> M["Linux Mint"]

    B --> F["Fedora"]
    B --> R["Red Hat Enterprise Linux"]
    B --> K["Rocky Linux"]

    R -.->|Compatibility| K
```

*Figure. Simplified relationship between some Linux distributions.*

The diagram shows that Ubuntu is based on Debian and that the main edition of Linux Mint uses Ubuntu as its base. Linux Mint also has an edition based directly on Debian.

Fedora, Red Hat Enterprise Linux and Rocky Linux belong to a related ecosystem, although the three do not follow a direct derivation relationship. Rocky Linux aims to stay compatible with Red Hat Enterprise Linux.

## Which distribution will we use in this guide?

For the examples and practical procedures in this guide we will mainly use **[Debian](https://www.debian.org/)**, installed on virtual machines. This distribution has extensive documentation and can be used on both workstations and servers.

Where useful, we will also refer to **[Ubuntu](https://ubuntu.com/)**, a Debian-based distribution that shares many administration tools.

This way, the examples follow a common reference configuration, although some procedures may vary depending on the distribution used.


Both distributions belong to the same family and share many administration tools. For example, they use the **APT** package manager to install, update and remove software.

However, not all distributions use the same tools. Fedora, Red Hat Enterprise Linux and Rocky Linux belong to another family and usually use **DNF** as their package manager.

So, although many basic Linux commands are common to different distributions, some installation and configuration procedures may vary.


### Distributions by professional profile

The choice of distribution may also depend on the tasks each employee carries out within an organisation.

For example, an employee who mainly uses office applications may need a simple graphical environment, while a system administrator may prioritise stability, administration tools and long-term maintenance.

| Professional profile | Distributions to consider | Reason |
| :--- | :--- | :--- |
| **Office staff** | Linux Mint Cinnamon or Zorin OS | They offer graphical environments that feel familiar to users accustomed to Windows. |
| **Developers** | Ubuntu Desktop or Fedora Workstation | They provide suitable tools and environments for software development. |
| **System and network administrators** | Debian, Ubuntu Server or RHEL | They are common choices for administering enterprise servers and services. |
| **Cybersecurity specialists** | Kali Linux or Parrot Security | They include specialised tools for security audits and analysis. |

These recommendations are only a guide. The final choice should take into account the applications used by the company, compatibility with its computers, staff knowledge, and maintenance and support needs.

!!! note "Cybersecurity distributions"

    Kali Linux and Parrot Security are especially aimed at security auditing, analysis and testing.

    There is no need to use them as employees' main operating system for everyday office or administration tasks.


!!! tip "Do you need to learn every distribution?"

    You don't need to know them all to start using Linux.

    What matters most is understanding the fundamental concepts of the system and learning to work with one specific distribution. Much of that knowledge can later be applied to other distributions, taking their particularities into account.
