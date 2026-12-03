---
icon: material/book-open-variant
---

# Glossary and references

This page brings together the main technical terms used in the Migration guide, along with documentation sources for further reading.

## Glossary

### Linux fundamentals

| Term | Definition |
| :--- | :--- |
| Kernel | Core of the operating system, responsible for managing resources and enabling communication between software and hardware. |
| GNU/Linux | Name that highlights the combination of the Linux kernel with the tools of the GNU project. |
| Distribution | Operating system that integrates the Linux kernel, tools, applications and software management mechanisms. |
| LTS | Version with long-term support. |
| GUI | Graphical user interface based on windows, icons and menus. |
| CLI | Command-line interface. |
| Virtual machine | Virtualised computing environment that runs an operating system independently. |

[See Linux fundamentals](../introduccion/index.md)

### Terminal and file system

| Term | Definition |
| :--- | :--- |
| Terminal | Application that lets you interact with a shell. |
| Shell | Interpreter that runs commands and scripts. |
| Bash | One of the most widely used shells on Linux. |
| Root directory | Main directory of the system, represented by `/`. |
| Home directory | Space assigned to a user for their files and settings. |
| Absolute path | Location of a resource expressed from the root of the system. |
| Relative path | Location expressed relative to the current directory. |
| FHS | Standard that describes how directories are organised on Unix and Unix-like systems. |
| Mounting | Operation that makes a file system accessible from a directory. |
| Symbolic link | Reference that points to another file or directory. |
| Wildcard | Character used by the shell to represent name patterns. |

[See first steps with Linux](../primeros-pasos/index.md)

### Users, groups and permissions

| Term | Definition |
| :--- | :--- |
| root | Superuser account identified by UID 0. |
| sudo | Tool that runs commands with the privileges of another authorised identity. |
| UID | Numeric identifier of a user. |
| GID | Numeric identifier of a group. |
| Primary group | Group initially associated with the user's identity. |
| Secondary group | Additional group a user can belong to. |
| Owner | User to whom a file or directory belongs. |
| rwx permissions | Read, write and execute permissions. |
| Octal notation | Numeric representation of permissions. |
| umask | Mask that limits the initial permissions of new resources. |
| SUID | Special permission that can change the effective identity with which a binary file runs. |
| SGID | Special permission that, applied to a directory, makes it easier to inherit its owning group. |
| Sticky Bit | Special permission that restricts the deletion or renaming of elements in shared directories. |
| ACL | Mechanism for setting additional access controls. |
| Least privilege | Principle that limits permissions to those strictly necessary. |

[See users, groups and permissions](../usuarios-permisos/index.md)

### Software and services

| Term | Definition |
| :--- | :--- |
| Package | Unit for distributing and installing software. |
| Dependency | Component that another package needs in order to work properly. |
| Repository | Local or remote source from which packages and updates are obtained. |
| APT | Package management tools used on Debian and derived distributions. |
| DNF | Package management tool used on distributions such as Fedora. |
| Process | Instance of a running program. |
| PID | Numeric identifier of a process. |
| Daemon | Program that normally runs in the background. |
| Service | Functionality provided by one or more system components. |
| systemd | Init system and manager of units and services. |
| Log | Record of events related to how the system is running. |

[See software and services](../administracion/software-servicios.md)

### Directories and centralised authentication

| Term | Definition |
| :--- | :--- |
| LDAP | Protocol for accessing directory services. |
| OpenLDAP | Free implementation of the LDAP protocol. |
| DIT | Hierarchical structure of the directory information. |
| DN | Distinguished name that identifies an LDAP entry. |
| DC | Component commonly used to represent parts of a domain. |
| OU | Organisational unit. |
| CN | Common name associated with an entry. |
| LDIF | Interchange format for LDAP directory information. |
| NSS | Mechanism for querying different system information sources. |
| PAM | Modular architecture for authentication and account and session management. |
| Authentication | Verifying a user's identity. |
| Authorisation | Determining the operations an identity can carry out. |

[See centralised authentication with OpenLDAP](../administracion/openldap.md)

### Networks and communications

| Term | Definition |
| :--- | :--- |
| IP address | Logical identifier of an interface within an IP network. |
| MAC address | Identifier used in data-link-layer communication. |
| Subnet | Logical division of an IP network. |
| CIDR | Notation that represents the length of an IP network prefix. |
| Gateway | Device that forwards traffic to other networks. |
| NAT | Network address translation mechanism. |
| DHCP | Protocol for the automatic configuration of network parameters. |
| DORA | Usual sequence of Discover, Offer, Request and Acknowledge messages. |
| Pool | Set of addresses available for dynamic assignment. |
| Lease | Temporary assignment of a DHCP address. |
| DHCP Relay | Agent that forwards DHCP messages between networks. |
| DNS | Distributed domain name system. |
| DDNS | Mechanism for dynamically updating DNS information. |
| FQDN | Fully qualified domain name. |
| TTL | Time during which a DNS record may be kept in cache, in the context studied. |
| SSH | Encrypted remote access protocol. |
| SMB | Protocol for accessing shared network resources. |
| NFS | Protocol for accessing file systems over the network. |

[See networks and DHCP](../redes-seguridad/redes-dhcp.md) · [See DNS](../redes-seguridad/dns.md)

### Security and maintenance

| Term | Definition |
| :--- | :--- |
| Firewall | Mechanism that controls network traffic through rules. |
| UFW | Tool that makes it easier to configure a firewall on Linux. |
| TLS | Cryptographic protocol that protects communications. |
| Hash | Result of a function that transforms data into a fixed-length representation. |
| Malware | Software developed or used for malicious purposes. |
| Trojan | Apparently legitimate program that hides malicious activity. |
| Ransomware | Threat that restricts access to information or systems for extortion. |
| Rootkit | Tools intended to hide unauthorised activities or access. |
| Backup | Copy intended to make it easier to recover information. |
| Monitoring | Continuous or periodic observation of the status of systems. |
| cron | Service for scheduling periodic tasks. |

[See cybersecurity and maintenance](../redes-seguridad/ciberseguridad.md)

## References

The following sources complement the explanations, examples and procedures included in the documentation.

### Linux, distributions and virtualisation

- [The Linux Kernel Archives](https://www.kernel.org/){ target="_blank" rel="noopener" }
- [Linux and the GNU System](https://www.gnu.org/gnu/linux-and-gnu.en.html){ target="_blank" rel="noopener" }
- [Red Hat: What is Linux?](https://www.redhat.com/en/topics/linux/what-is-linux){ target="_blank" rel="noopener" }
- [Official Debian documentation](https://www.debian.org/doc/){ target="_blank" rel="noopener" }
- [Debian installation guide](https://www.debian.org/releases/stable/installmanual){ target="_blank" rel="noopener" }
- [Debian reference guide](https://www.debian.org/doc/manuals/debian-reference/){ target="_blank" rel="noopener" }
- [Ubuntu](https://ubuntu.com/){ target="_blank" rel="noopener" }
- [Oracle VirtualBox](https://www.virtualbox.org/){ target="_blank" rel="noopener" }

### File system and administration

- [Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/fhs.shtml){ target="_blank" rel="noopener" }
- [GNU Bash manual](https://www.gnu.org/software/bash/manual/){ target="_blank" rel="noopener" }
- [GNU Coreutils](https://www.gnu.org/software/coreutils/manual/){ target="_blank" rel="noopener" }
- [Debian manual pages](https://manpages.debian.org/){ target="_blank" rel="noopener" }
- [sudo documentation](https://www.sudo.ws/docs/){ target="_blank" rel="noopener" }
- [systemd documentation](https://www.freedesktop.org/software/systemd/man/){ target="_blank" rel="noopener" }

### Business applications

- [LibreOffice](https://www.libreoffice.org/){ target="_blank" rel="noopener" }
- [ONLYOFFICE](https://www.onlyoffice.com/){ target="_blank" rel="noopener" }
- [Thunderbird](https://www.thunderbird.net/){ target="_blank" rel="noopener" }
- [Mozilla Firefox](https://www.mozilla.org/firefox/){ target="_blank" rel="noopener" }
- [GIMP](https://www.gimp.org/){ target="_blank" rel="noopener" }
- [VLC](https://www.videolan.org/){ target="_blank" rel="noopener" }

### Directories and authentication

- [Official OpenLDAP documentation](https://www.openldap.org/doc/){ target="_blank" rel="noopener" }
- [LDAP and NSS integration on Debian](https://wiki.debian.org/LDAP/NSS){ target="_blank" rel="noopener" }
- [LDAP and PAM integration on Debian](https://wiki.debian.org/LDAP/PAM){ target="_blank" rel="noopener" }

### Networks and communication services

- [Network configuration on Debian](https://wiki.debian.org/NetworkConfiguration){ target="_blank" rel="noopener" }
- [NetworkManager](https://networkmanager.dev/){ target="_blank" rel="noopener" }
- [RFC 2131: DHCP](https://datatracker.ietf.org/doc/html/rfc2131){ target="_blank" rel="noopener" }
- [RFC 2132: DHCP options](https://datatracker.ietf.org/doc/html/rfc2132){ target="_blank" rel="noopener" }
- [Kea DHCP documentation](https://kea.readthedocs.io/){ target="_blank" rel="noopener" }
- [RFC 1034: DNS concepts](https://datatracker.ietf.org/doc/html/rfc1034){ target="_blank" rel="noopener" }
- [RFC 1035: DNS implementation](https://datatracker.ietf.org/doc/html/rfc1035){ target="_blank" rel="noopener" }
- [RFC 2606: Domains reserved for testing](https://datatracker.ietf.org/doc/html/rfc2606){ target="_blank" rel="noopener" }
- [BIND9 documentation](https://bind9.readthedocs.io/){ target="_blank" rel="noopener" }
- [OpenSSH](https://www.openssh.com/){ target="_blank" rel="noopener" }
- [Samba](https://www.samba.org/){ target="_blank" rel="noopener" }

### Security and maintenance

- [Debian security](https://www.debian.org/security/){ target="_blank" rel="noopener" }
- [Netfilter project](https://www.netfilter.org/){ target="_blank" rel="noopener" }
- [ClamAV documentation](https://docs.clamav.net/){ target="_blank" rel="noopener" }
- [rsync documentation](https://rsync.samba.org/documentation.html){ target="_blank" rel="noopener" }
- [Spanish National Cybersecurity Institute (INCIBE)](https://www.incibe.es/){ target="_blank" rel="noopener" }

### Further resources

- [Windows and Linux comparison — IONOS (in Spanish)](https://www.ionos.es/digitalguide/servidores/know-how/linux-vs-windows-el-gran-cuadro-comparativo/){ target="_blank" rel="noopener" }
- [Differences between Windows and Linux — GoDaddy (in Spanish)](https://www.godaddy.com/resources/latam/tecnologia/linux-vs-windows-diferencias){ target="_blank" rel="noopener" }
- [Basic guide to file management — Contabo (in Spanish)](https://contabo.com/blog/es/guia-basica-para-navegar-y-gestionar-archivos-en-linux/){ target="_blank" rel="noopener" }
- [Differences between Windows and Linux — PcComponentes (in Spanish)](https://www.pccomponentes.com/blog/diferencias-entre-windows-y-linux){ target="_blank" rel="noopener" }

### Writing and publishing the documentation

- [MkDocs](https://www.mkdocs.org/){ target="_blank" rel="noopener" }
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/){ target="_blank" rel="noopener" }
- [Markdown](https://www.markdownguide.org/){ target="_blank" rel="noopener" }
- [Mermaid](https://mermaid.js.org/){ target="_blank" rel="noopener" }
- [Official Git documentation](https://git-scm.com/doc){ target="_blank" rel="noopener" }
- [GitHub Docs](https://docs.github.com/en){ target="_blank" rel="noopener" }
- [GitHub Pages](https://docs.github.com/en/pages){ target="_blank" rel="noopener" }

!!! info "How the guide was written"

    This documentation combines technical explanations, exercises carried out on virtual machines and reference scenarios created for training purposes.

    The sources above provide additional information and let you extend the procedures included in the guide.

[Back to the home page](../index.md)
