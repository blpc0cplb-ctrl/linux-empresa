# Networks and DHCP

In a company, computers need a suitable network configuration to communicate with each other, reach the Internet and use corporate services.

Linux provides several tools to check this configuration, troubleshoot connectivity problems and manage network services.

## Basic network configuration concepts

For a computer to communicate correctly on an IPv4 network, it needs certain parameters.

| Parameter | Purpose | Example |
| :--- | :--- | :--- |
| IP address | Identifies an interface within the network. | `192.168.10.20` |
| Subnet mask | Determines which part of the address identifies the network. | `255.255.255.0` |
| CIDR prefix | Represents the length of the network prefix. | `/24` |
| Gateway | Provides access to other networks when needed. | `192.168.10.1` |
| DNS server | Resolves domain names. | `192.168.10.2` |

These parameters can be configured manually or received automatically through DHCP.

## Checking the network configuration

### Interfaces and IP addresses

With the `ip` command we can list the available interfaces and their addresses.

```bash
ip a
```

We can also get a more compact view:

```bash
ip -br address
```

Common interfaces include:

| Interface | Purpose |
| :--- | :--- |
| `lo` | Local loopback interface. |
| `enp0s3` | Example of an Ethernet interface. |
| `enp0s8` | Example of a second Ethernet interface. |
| `wlp2s0` | Example of a wireless interface. |

The actual names depend on the hardware, virtualization and system configuration.

### Checking routes

The routing table shows how the system decides through which interface and towards which destination it must send packets.

```bash
ip route
```

To check the default route specifically:

```bash
ip route show default
```

A sample result could be:

```text
default via 192.168.10.1 dev enp0s3
```

This entry means that traffic not matching a more specific route will be sent to the indicated gateway.

### Checking the DNS configuration

We can check the resolver configuration with:

```bash
cat /etc/resolv.conf
```

If the computer uses NetworkManager, we can also get information with:

```bash
nmcli device show
```

On systems that use `systemd-resolved`, we can check its status with:

```bash
resolvectl status
```

!!! note "DNS configuration management"

    The content of `/etc/resolv.conf` may be managed automatically by NetworkManager, systemd-resolved or other mechanisms.

    For this reason, editing this file directly is not always advisable.

## Connectivity troubleshooting

### Testing with ping

The `ping` command checks whether a destination answers ICMP Echo messages.

```bash
ping -c 4 192.168.10.2
```

The `-c 4` option limits the test to four requests.

We can also run the test using a domain name:

```bash
ping -c 4 debian.org
```

This second test additionally checks whether the system can resolve the given name.

!!! info "Limitations of ping"

    A computer may be running and still not answer ping because of its firewall rules.

    Therefore, the lack of a reply does not necessarily prove that the destination is switched off or that there is no connectivity.

### Checking ports and connections

The `ss` command shows sockets and network connections.

```bash
sudo ss -tulnp
```

| Option | Purpose |
| :--- | :--- |
| `-t` | Shows TCP sockets. |
| `-u` | Shows UDP sockets. |
| `-l` | Shows sockets that are listening or waiting for traffic. |
| `-n` | Shows numeric values without resolving names. |
| `-p` | Shows information about the associated processes when available. |

This tool is useful to check whether a network service is using the expected ports.

### Other troubleshooting tools

| Command | Purpose |
| :--- | :--- |
| `nslookup debian.org` | Query the DNS resolution of a name. |
| `dig debian.org` | Run detailed DNS queries. |
| `traceroute -n 8.8.8.8` | Examine the hops towards a destination. |
| `ip link` | Check the interfaces and their state. |
| `ip route` | Check the routing table. |

Some of these tools may require installing additional packages, such as `dnsutils` or `traceroute`.

### Basic troubleshooting procedure

When facing a connectivity problem, it is best to run the checks in order.

```mermaid
flowchart TD
    A["Connectivity problem"] --> B["Check network interface"]
    B --> C["Check IP addressing"]
    C --> D["Review routing table"]
    D --> E["Test connectivity by IP"]
    E --> F["Test DNS resolution"]
    F --> G["Review service and firewall"]
```

This procedure progressively identifies whether the issue is related to the computer's configuration, addressing, name resolution or the destination service.

## Configuring interfaces in Debian

In Debian installations with a desktop environment, NetworkManager is commonly used to manage network connections.

Configuration can be done from the desktop's graphical tools or with the `nmcli` command.

### Listing connections

```bash
nmcli device status
nmcli connection show
```

These commands identify the interfaces and the configured connection profiles.

### Reference scenario with two interfaces

To test network services in VirtualBox we can use two separate adapters.

```mermaid
flowchart TD
    A["Debian server"]
    A --> B["Adapter 1 - NAT"]
    A --> C["Adapter 2 - Internal network"]
    B --> D["Internet access"]
    C --> E["Network 192.168.10.0/24"]
    E --> F["Debian client"]
    E --> G["Other lab clients"]
```

| Adapter | Configuration | Purpose |
| :--- | :--- | :--- |
| Adapter 1 | NAT and automatic configuration | Internet and repository access. |
| Adapter 2 | Internal network and static IP address | Communication with the lab clients. |

### Configuring a static address

Assuming there is a NetworkManager profile called `red-interna` (internal network), we can assign it a static address.

```bash
sudo nmcli connection modify "red-interna" \
  ipv4.method manual \
  ipv4.addresses 192.168.10.2/24 \
  ipv4.gateway "" \
  ipv4.never-default yes
```

Then we can bring the connection up:

```bash
sudo nmcli connection up "red-interna"
```

In this scenario we do not configure a gateway on the internal interface, since Internet access goes through the NAT adapter.

!!! warning "Interface configuration"

    Before modifying a connection, we must check its name and the associated interface.

    These commands are reference examples and must be adapted to the computer's actual configuration.

    Remote access connections should not be modified without planning how to recover connectivity.

!!! info "Differences between distributions"

    Ubuntu usually uses Netplan to manage certain network settings.

    Debian may use NetworkManager, ifupdown, systemd-networkd or other alternatives, depending on the installation.

    There is no single configuration procedure that applies to every Linux distribution.

## The DHCP protocol

DHCP (Dynamic Host Configuration Protocol) automatically provides IP addresses and other network parameters to client devices.

Using it makes centralized management of computers easier and reduces errors caused by manual configuration.

### Main components

| Component | Purpose |
| :--- | :--- |
| DHCP client | Requests a network configuration. |
| DHCP server | Manages and provides the configuration parameters. |
| Address pool | Set of addresses available for dynamic assignment. |
| Lease | Period during which the client may use the assigned address. |
| Reservation | Association of a specific address with a client identifier, such as its MAC address. |

### How the DORA process works

During an initial IPv4 address assignment, the client and the server usually exchange four main messages.

```mermaid
sequenceDiagram
    participant C as DHCP client
    participant S as DHCP server

    C->>S: DHCPDISCOVER
    S->>C: DHCPOFFER
    C->>S: DHCPREQUEST
    S->>C: DHCPACK
```

| Message | Purpose |
| :--- | :--- |
| DHCPDISCOVER | The client looks for available DHCP servers. |
| DHCPOFFER | The server proposes an address and network parameters. |
| DHCPREQUEST | The client formally requests the offered configuration. |
| DHCPACK | The server confirms the lease. |

DHCP for IPv4 usually uses UDP port 67 on the server and UDP port 68 on the client.

The initial communication may use broadcast messages, since the client does not yet have a valid IP configuration.

### Lease duration and renewal

Dynamically assigned addresses have a lease time.

Before that period ends, the client tries to renew its configuration.

By default, renewal times are usually set at the following percentages:

| Moment | Usual time | Purpose |
| :--- | :---: | :--- |
| Assignment | 0 % | The lease begins. |
| T1 | 50 % | The client tries to renew with the server that granted the address. |
| T2 | 87.5 % | If it has not renewed, it tries to contact any available DHCP server. |
| Expiry | 100 % | If it has not renewed, it must stop using the address. |

```mermaid
flowchart LR
    A["Assignment 0 %"] --> B["T1 - 50 %"]
    B --> C["T2 - 87.5 %"]
    C --> D["Expiry - 100 %"]
```

These times can be changed through the corresponding configuration.

Disconnecting a computer does not necessarily make its address available immediately. The server may keep the lease until it expires or is released.

### Parameters provided by DHCP

| Parameter | Purpose |
| :--- | :--- |
| IP address | Identifies the client within the network. |
| Subnet mask | Identifies the network it belongs to. |
| Gateway | Provides access to other networks. |
| DNS servers | Resolve domain names. |
| Lease time | Sets the duration of the assignment. |
| Domain name | Provides the search domain information. |

The required parameters depend on the characteristics of the network.

For example, a fully isolated internal network can work without providing a default gateway to its clients.

### Reservations and relay agents

DHCP reservations provide a specific address to an identified device, for example through its MAC address.

They are useful for printers, computers or devices that need predictable addressing.

In networks with several subnets or VLANs, a DHCP Relay agent can forward client requests to a server located on another network.

```mermaid
flowchart LR
    A["Clients on one subnet"] --> B["DHCP Relay"]
    B --> C["Central DHCP server"]
    D["Clients on another subnet"] --> E["DHCP Relay"]
    E --> C
```

This way, an organization can centralize address management without necessarily installing a DHCP server on each subnet.

## Example DHCP server configuration

To understand how the service works, we will use the following reference scenario.

| Element | Proposed configuration |
| :--- | :--- |
| Internal network | `192.168.10.0/24` |
| DHCP server | `192.168.10.2` |
| Dynamic range | `192.168.10.11` to `192.168.10.45` |
| Mask | `255.255.255.0` |
| Lease time | 600 seconds |
| Maximum lease time | 7200 seconds |

### ISC DHCP and Kea

Traditionally, many Linux distributions have used ISC DHCP Server (`isc-dhcp-server`) to provide this service.

Although it is still available in Debian 13, ISC DHCP is a solution whose main development has ended.

For new deployments, maintained alternatives such as Kea DHCP should be considered.

!!! note "Reference example"

    We keep the ISC DHCP example because of its teaching value and its presence in existing installations.

    In a new business infrastructure, it is advisable to evaluate maintained solutions and their security requirements.

### Installing the traditional server

```bash
sudo apt update
sudo apt install isc-dhcp-server
```

Its main configuration file is usually located at:

```text
/etc/dhcp/dhcpd.conf
```

A simplified configuration example for our internal network would be:

```text
default-lease-time 600;
max-lease-time 7200;

subnet 192.168.10.0 netmask 255.255.255.0 {
    range 192.168.10.11 192.168.10.45;
    option subnet-mask 255.255.255.0;
}
```

This example assigns addresses within the indicated range.

Since this is an isolated internal network, we do not announce a gateway or a DNS server that has not been configured yet.

If the infrastructure has these services, the corresponding options could be added.

### Selecting the interface

When the server has several network interfaces, we must restrict the DHCP service to the internal network interface.

In ISC DHCP Server, this selection is usually made in the file:

```text
/etc/default/isc-dhcp-server
```

Example:

```bash
INTERFACESv4="enp0s8"
```

The interface name must match the one present on the server.

!!! danger "Rogue DHCP servers"

    We must never enable a lab DHCP server on a corporate or physical network without authorization.

    Uncoordinated DHCP servers can cause incorrect configurations, conflicts and connectivity outages for other computers.

### Validating and checking the service

Before restarting the service, we can check the syntax of its configuration.

```bash
sudo dhcpd -t -cf /etc/dhcp/dhcpd.conf
```

If no errors are found, we can restart the service:

```bash
sudo systemctl restart isc-dhcp-server
```

Then we check its status and the latest log entries:

```bash
sudo systemctl status isc-dhcp-server
sudo journalctl -u isc-dhcp-server -n 15 --no-pager
```

We can also examine the recorded leases:

```bash
sudo tail -n 25 /var/lib/dhcp/dhcpd.leases
```

The leases file contains information about the assigned addresses and their state. It may keep historical records, so its content should be interpreted taking into account the dates and state of each lease.

From a client computer configured to obtain its address automatically, we can check the received parameters with:

```bash
ip -br address
ip route
```

## Remote access with SSH

SSH (Secure Shell) is a protocol for establishing encrypted remote connections between computers.

In an organization, it makes system administration possible without physically accessing each computer.

```mermaid
flowchart LR
    A["Administrator computer"] <-->|"Encrypted SSH connection"| B["Linux server"]
```

### Connecting to a remote computer

```bash
ssh usuario@192.168.10.2
```

For the connection to work, the remote computer must have an active SSH server and allow the corresponding access.

In Debian, it can be installed with the `openssh-server` package.

!!! warning "Server identity"

    On the first connection, we must check that the server key fingerprint really belongs to the remote computer.

    We must not automatically accept an unknown or changed identity.

### Key-based authentication

SSH allows key pairs to be used for authentication.

```bash
ssh-keygen -t ed25519
ssh-copy-id usuario@192.168.10.2
```

| Element | Purpose |
| :--- | :--- |
| Public key | Installed on the authorized remote computers. |
| Private key | Stays protected on the user's computer. |

It is advisable to protect the private key with a passphrase and avoid sharing it with other users.

### File transfer

With `scp` we can copy files over a connection protected by SSH.

```bash
scp informe.md usuario@192.168.10.2:/home/usuario/
```

This operation transfers the document to the indicated directory on the remote computer.

## Network shared resources

In a company, different employees commonly need to access documents stored on file servers.

Linux can use different protocols to access these resources.

| Protocol | Common use |
| :--- | :--- |
| SMB/CIFS | Shared resources between Windows and Linux. |
| NFS | Shared resources mainly between Unix and Linux systems. |
| SFTP | File transfer over SSH. |

### Accessing SMB resources with Samba

To list and mount SMB shared resources from Debian we can use:

```bash
sudo apt install cifs-utils smbclient
```

We list the available shared resources:

```bash
smbclient -L //192.168.10.2 -U usuario
```

We can also temporarily mount a resource inside the local file system.

```bash
sudo mkdir -p /mnt/compartido
sudo mount -t cifs //192.168.10.2/documentos \
  /mnt/compartido -o username=usuario
```

This example requires the `documentos` (documents) share to exist on the server and the user to have the corresponding permissions.

Once the work is done, we can unmount the resource:

```bash
sudo umount /mnt/compartido
```

!!! info "Access from the graphical environment"

    Many file managers can access shared resources through an address such as `smb://servidor/documentos`.

    This makes the transition easier for employees used to Windows network folders.

### Accessing with NFS

NFS (Network File System) gives access over the network to directories exported by other systems.

In Debian, client support can be installed with:

```bash
sudo apt install nfs-common
```

An example of a temporary mount would be:

```bash
sudo mkdir -p /mnt/nfs
sudo mount -t nfs 192.168.10.2:/srv/compartido /mnt/nfs
```

The server must have an NFS export configured and authorize the client's access.

To end the access:

```bash
sudo umount /mnt/nfs
```

## Windows and Linux equivalents

| Operation | Windows | Linux |
| :--- | :--- | :--- |
| Check IP configuration | `ipconfig /all` | `ip a` and `nmcli device show` |
| Check routes | `route print` | `ip route` |
| Test connectivity | `ping` | `ping` |
| Examine network hops | `tracert` | `traceroute` |
| Check ports | `netstat` | `ss` |
| Query DNS | `nslookup` | `nslookup` and `dig` |
| Access shared folders | File Explorer | File manager or SMB mount |
| Access via SSH | OpenSSH client | `ssh` |

## Business best practices

- Keep IP addressing organized and documented.
- Use DHCP to simplify workstation configuration.
- Reserve the addresses needed for infrastructure services.
- Avoid rogue DHCP servers.
- Check connectivity before modifying services.
- Protect remote access and credentials.
- Grant only the necessary permissions on shared resources.
- Test in isolated environments before applying changes in production.

## Reference documentation

- [Network configuration in Debian](https://wiki.debian.org/NetworkConfiguration)
- [NetworkManager in Debian](https://wiki.debian.org/NetworkManager)
- [RFC 2131 - Dynamic Host Configuration Protocol](https://datatracker.ietf.org/doc/html/rfc2131)
- [RFC 2132 - DHCP Options](https://datatracker.ietf.org/doc/html/rfc2132)
- [Kea DHCP documentation](https://kea.readthedocs.io/)
- [OpenSSH](https://www.openssh.com/)
- [Samba](https://www.samba.org/)

[Continue with DNS and name resolution](dns.md)
