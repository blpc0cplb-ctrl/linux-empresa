# DNS and name resolution

As we saw in the [Networks and DHCP](redes-dhcp.md) section, computers need a suitable IP configuration in order to communicate.

However, it is easier for employees to access a resource through a name such as `intranet.migration.test` than to remember its IP address.

The DNS service (Domain Name System) lets you look up information associated with domain names, including the IP addresses of computers and services.

In a business environment, it makes it easier to access internal resources and avoids having to maintain name resolution files manually on each computer.

## How the DNS service works

DNS is a hierarchical and distributed system for organising and looking up information about domain names.

Its main functions include:

- Forward resolution: obtaining an IP address from a name.
- Reverse resolution: obtaining the name associated with an IP address.
- Identifying mail servers.
- Locating certain services.
- Creating aliases to make resources easier to access.

### The name resolution process

When a user tries to access a resource by its name, the system must obtain the information needed to locate it.

In a public DNS query, the process may involve different components.

```mermaid
flowchart TD
    A["Client computer"] --> B["Local resolution"]
    B --> C{"Name resolved?"}
    C -->|Yes| H["Answer to the user"]
    C -->|No| D["DNS resolver"]
    D --> E{"Answer available in cache?"}
    E -->|Yes| H
    E -->|No| F["Query to root and TLD servers"]
    F --> G["Authoritative server"]
    G --> D
```

The main elements involved are:

| Component | Function |
| :--- | :--- |
| DNS client | Requests the resolution of a name. |
| Recursive resolver | Obtains the answer using the sources available. |
| Root servers | Direct queries towards the top-level domain servers. |
| TLD servers | Provide referrals to the servers responsible for the requested domain. |
| Authoritative server | Provides information about the DNS zones it manages. |
| DNS cache | Temporarily keeps answers obtained earlier. |

Not every query needs to go through the whole hierarchy, since it can be resolved with information stored in cache or with zones known to the server.

## Public DNS and internal DNS

An organisation can use DNS both to access Internet resources and to locate its own services.

=== "Public DNS"

    Resolves names available through the public Internet infrastructure.

    Examples:

    - `debian.org`
    - `www.libreoffice.org`
    - `www.kernel.org`

=== "Internal DNS"

    Organises the names of computers and services in a private infrastructure.

    Migration examples:

    - `server01.migration.test`
    - `ldap.migration.test`
    - `intranet.migration.test`

!!! info "Lab domain"

    We will use `migration.test` as the reference domain for our network examples.

    The `.test` domain is reserved for testing and does not require registering a public domain on the Internet.

    Its resolution must be configured within the lab infrastructure.

## DNS zones and records

A DNS zone contains information about a part of the namespace managed by one or more authoritative servers.

Within each zone, information is organised in resource records.

### Main record types

| Record | Function | Example |
| :---: | :--- | :--- |
| `A` | Associates a name with an IPv4 address. | `server01.migration.test` → `192.168.10.2` |
| `AAAA` | Associates a name with an IPv6 address. | `server01.migration.test` → `fd00:192:168:10::2` |
| `PTR` | Associates an IP address with a name through reverse resolution. | `192.168.10.2` → `server01.migration.test` |
| `CNAME` | Defines an alias that points to another name. | `ldap.migration.test` → `server01.migration.test` |
| `MX` | Identifies a domain's mail servers. | `migration.test` → `mail.migration.test` |
| `NS` | Identifies a zone's authoritative servers. | `ns1.migration.test` |
| `SOA` | Contains administrative information and zone parameters. | Serial number and refresh times. |
| `TXT` | Publishes text information associated with a name. | Mail policies or service verifications. |

!!! note "CNAME records"

    A name defined as an alias with a CNAME record must not have other ordinary records associated with the same name.

    For example, we must not define both an A record and a CNAME record for `ldap.migration.test`.

## DNS cache and TTL

To avoid repeating the same queries over and over, DNS resolvers can temporarily store the answers they obtain.

The TTL (Time To Live) parameter indicates how long a record can be kept in cache.

For example, a TTL of 3600 seconds lets an answer be kept for one hour from when it was obtained, unless an additional policy reduces that time.

This feature improves name resolution performance, although it also means that certain changes may take a while to become visible to clients that still hold older information in cache.

## Relationship between DHCP and DNS

DHCP provides computers with network configuration parameters, including the addresses of the DNS servers they should use.

DNS, for its part, makes it easier to locate resources by name.

```mermaid
flowchart TD
    A["Linux client"] -->|Requests configuration| B["DHCP server"]
    B -->|IP and DNS parameters| A
    A -->|Looks up a name| C["DNS server"]
    C -->|DNS answer| A
    A -->|Accesses the service| D["Business resource"]
```

The two services are independent, but they can work together.

### Dynamic DNS

Dynamic DNS (DDNS) automatically updates certain records when the IP configuration of computers changes.

In a business infrastructure, the DHCP server or the clients themselves can carry out these updates, provided there is a configuration that authorises them.

!!! warning "Dynamic updates"

    Using DHCP does not mean that DNS records are updated automatically.

    This requires explicitly configuring the update mechanisms and establishing suitable security controls.

## Lookup and troubleshooting tools

Linux provides various tools for checking name resolution.

On Debian we can install the DNS lookup utilities with:

```bash
sudo apt install dnsutils
```

### Viewing the local configuration

```bash
cat /etc/resolv.conf
```

On computers managed by NetworkManager we can also use:

```bash
nmcli device show
```

If the system uses systemd-resolved, we can check its status with:

```bash
resolvectl status
```

### Resolution with getent

The `getent` command queries the resolution sources configured on the system through NSS.

```bash
getent hosts debian.org
```

This query may use DNS, local files or other sources, depending on the configuration of `/etc/nsswitch.conf`.

### Queries with nslookup

```bash
nslookup debian.org
```

We can also choose a specific DNS server:

```bash
nslookup ldap.migration.test 192.168.10.2
```

This second example requires the internal server to be configured and reachable.

### Queries with dig

The `dig` command provides detailed information about DNS answers.

```bash
dig debian.org A
```

We can make queries of different types:

```bash
dig debian.org MX
dig debian.org NS
dig debian.org AAAA
```

We can also query our reference server directly:

```bash
dig @192.168.10.2 ldap.migration.test
```

The `+short` option gives a more concise answer.

```bash
dig debian.org +short
```

### Reverse resolution

To look up the name associated with an IP address we will use:

```bash
dig -x 192.168.10.2
```

This operation requires the corresponding PTR record to exist.

## Example configuration of a DNS server with BIND9

BIND9 is a DNS server implementation that can manage authoritative zones and carry out recursive resolution, depending on its configuration.

In this example we will use an authoritative server for Migration's internal names.

### Reference scenario

| Element | Configuration |
| :--- | :--- |
| DNS server | `ns1.migration.test` |
| IP address | `192.168.10.2` |
| Internal network | `192.168.10.0/24` |
| Forward zone | `migration.test` |
| Reverse zone | `10.168.192.in-addr.arpa` |

!!! info "Scope of the example"

    The following procedure is a guideline configuration for an isolated lab.

    It does not represent an installation verified on our virtual machine.

### Installing BIND9

```bash
sudo apt update
sudo apt install bind9 bind9-utils dnsutils
```

The configuration files are usually found in `/etc/bind/`.

### Declaring the zones

In the `/etc/bind/named.conf.local` file we can declare the zones our server will manage.

```text
zone "migration.test" {
    type master;
    file "/etc/bind/db.migration.test";
};

zone "10.168.192.in-addr.arpa" {
    type master;
    file "/etc/bind/db.10.168.192";
};
```

The first zone resolves names to IP addresses.

The second configures reverse resolution for the addresses in the `192.168.10.0/24` network.

### Configuring the forward zone

File `/etc/bind/db.migration.test`:

```dns
$TTL 3600

@ IN SOA ns1.migration.test. admin.migration.test. (
    2026120201 ; Serial
    3600       ; Refresh
    1800       ; Retry
    604800     ; Expire
    3600       ; Negative caching TTL
)

@        IN NS     ns1.migration.test.

ns1      IN A      192.168.10.2
server01 IN A      192.168.10.2

ldap     IN CNAME  server01.migration.test.
intranet IN CNAME  server01.migration.test.
```

The file defines the name server, the address of the main server and several aliases associated with it.

The existence of these records does not mean that the LDAP or web services are installed and running.

### Configuring the reverse zone

File `/etc/bind/db.10.168.192`:

```dns
$TTL 3600

@ IN SOA ns1.migration.test. admin.migration.test. (
    2026120201
    3600
    1800
    604800
    3600
)

@ IN NS ns1.migration.test.

2 IN PTR server01.migration.test.
```

The PTR record associates the address `192.168.10.2` with the name `server01.migration.test`.

!!! note "Serial number and absolute names"

    The serial number in the SOA record must be incremented whenever the zone is modified.

    Absolute domain names in zone files end with a dot so that the origin domain is not automatically appended to them.

### Validating the configuration

Before applying the changes, we must check the syntax.

```bash
sudo named-checkconf
```

We then validate the two zones:

```bash
sudo named-checkzone migration.test /etc/bind/db.migration.test

sudo named-checkzone 10.168.192.in-addr.arpa /etc/bind/db.10.168.192
```

Once the configuration has been validated, we can restart the service:

```bash
sudo systemctl restart named
systemctl status named --no-pager
```

### Checking the zones

```bash
dig @192.168.10.2 server01.migration.test A
dig @192.168.10.2 ldap.migration.test
dig @192.168.10.2 migration.test SOA
dig @192.168.10.2 -x 192.168.10.2
```

These queries verify the forward records, the aliases, the administrative information and reverse resolution.

!!! warning "DNS server security"

    The server should limit queries and recursive access according to the organisation's needs.

    This scenario assumes an isolated internal network.

    A recursive resolver must not be exposed to the Internet without the corresponding access controls.

## Troubleshooting DNS problems

When an employee cannot access a resource by its name, it helps to distinguish connectivity problems from resolution problems.

```mermaid
flowchart TD
    A["A resource cannot be accessed"] --> B["Check connectivity by IP"]
    B --> C{"Is there connectivity?"}
    C -->|No| D["Review interfaces, routes and firewall"]
    C -->|Yes| E["Look up the name with dig"]
    E --> F{"Correct DNS answer?"}
    F -->|No| G["Review resolver, server and records"]
    F -->|Yes| H["Check the destination service"]
```

You also need to check that the DNS server is reachable and that the firewall allows the necessary queries on UDP and TCP port 53.

## Good business practices

- Keep the names and addresses of resources documented.
- Use records that are consistent with the existing services.
- Validate zone files before applying changes.
- Increment the serial number whenever a zone is modified.
- Limit access to internal DNS services.
- Keep backups of the configuration files.

## Reference documentation

- [BIND9 Administrator Reference Manual](https://bind9.readthedocs.io/)
- [BIND9 on Debian](https://wiki.debian.org/BIND9)
- [RFC 1034 - Domain Names: Concepts and Facilities](https://datatracker.ietf.org/doc/html/rfc1034)
- [RFC 1035 - Domain Names: Implementation and Specification](https://datatracker.ietf.org/doc/html/rfc1035)
- [RFC 2606 - Reserved Top Level DNS Names](https://datatracker.ietf.org/doc/html/rfc2606)

[Continue with cybersecurity and maintenance](ciberseguridad.md)
