# Networks and security

Bringing Linux into a business environment requires making sure that computers can communicate properly, access shared resources and use the organisation's services securely.

In this block we will study basic network configuration, automatic IP address assignment with DHCP, name resolution with DNS, and the main security and maintenance measures for Linux systems.

This knowledge helps us understand how workstations fit into a business infrastructure.

## Objectives

- Check the network configuration of a Linux computer.
- Identify the system's interfaces, IP addresses and routes.
- Understand how the DHCP protocol works.
- Learn about the DNS service and its importance in business networks.
- Understand remote access and shared resource mechanisms.
- Apply good security and maintenance practices.

## Reference environment

| Element | Technology |
| :--- | :--- |
| Operating system | Debian GNU/Linux 13 |
| Virtualisation | Oracle VirtualBox |
| Network configuration | NetworkManager and iproute2 |
| Reference internal network | 192.168.10.0/24 |
| Address assignment | DHCP |
| Name resolution | DNS |
| Remote access | SSH |
| Shared resources | Samba and NFS |
| System protection | Firewall and good practices |

## Structure of the block

<div class="grid cards" markdown>

-   :material-lan: **Networks and DHCP**

    ---

    Interface configuration, connectivity troubleshooting, automatic address assignment and access to network resources.

    [Go to this section](redes-dhcp.md)

-   :material-dns: **DNS and name resolution**

    ---

    How the DNS service works, records, and lookup and troubleshooting tools.

    [Go to this section](dns.md)

-   :material-shield-check: **Cybersecurity and maintenance**

    ---

    System protection, firewall, secure remote access, monitoring and information retention.

    [Go to this section](ciberseguridad.md)

</div>

## How network services relate to each other

The different services of a business infrastructure work together to give employees access to resources.

```mermaid
flowchart TD
    A["Employee's computer"] --> B["DHCP"]
    B --> C["IP configuration"]
    C --> D["DNS"]
    D --> E["Name resolution"]
    E --> F["Access to business resources"]
    G["Security measures"] -.-> A
    G -.-> F
```

!!! warning "Isolating the exercises"

    Service configurations such as DHCP and DNS should first be tested on isolated networks, to avoid interfering with the services of the physical or corporate network.

The scenarios in this block are reference examples. Applying them will require adapting them to each organisation's addressing, services and security policies.
