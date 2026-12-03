# System administration

Once the operating system is installed and the basics of Linux have been learned, the next step in a business migration is to keep computers running, manage software and give employees the tools they need to do their work.

In this block we will cover managing applications, packages, services and system logs, as well as centralised identity integration with OpenLDAP.

This content builds on what we learned earlier about [managing users, groups and permissions](../usuarios-permisos/index.md).

## Objectives

- Identify Linux applications equivalent to those commonly used on Windows.
- Install, update and remove packages with APT.
- Understand how system services work and how to administer them.
- Check logs to identify possible incidents.
- Understand centralised identity management with OpenLDAP.

## Reference environment

| Element | Technology |
| :--- | :--- |
| Operating system | Debian GNU/Linux 13 |
| Virtualisation | Oracle VirtualBox |
| Package management | APT |
| Service management | systemd |
| Log viewing | journalctl |
| Centralised directory | OpenLDAP |

## Structure of the block

<div class="grid cards" markdown>

-   :material-apps: **Business tools**

    ---

    Office, email, web browsing and communication applications to make the transition from Windows easier.

    [Go to this section](herramientas-empresa.md)

-   :material-package-variant: **Software and services**

    ---

    Package management, system updates, service administration and log viewing.

    [Go to this section](software-servicios.md)

-   :material-account-network: **Centralised authentication with OpenLDAP**

    ---

    Organising identities and groups with a centralised directory and integrating Linux computers.

    [Go to this section](openldap.md)

</div>

!!! tip "Good administration practices"

    - Check the user's identity before carrying out administrative operations.
    - Use elevated privileges only when necessary.
    - Review configuration changes before restarting a service.
    - Document changes to make later maintenance easier.

The procedures and examples in this block are intended for a learning environment. Applying them in a real company will require adapting them to its infrastructure and internal security policies.
