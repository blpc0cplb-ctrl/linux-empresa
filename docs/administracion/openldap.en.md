# Centralized authentication with OpenLDAP

When a company has many computers and employees, managing user accounts separately on each computer can become complicated.

For example, onboarding an employee could require creating their account on several computers. Likewise, when they leave, every system they have access to would have to be reviewed.

To make these tasks easier, there are directory services that centralize the information about user identities.

## What is OpenLDAP?

LDAP (Lightweight Directory Access Protocol) is a protocol for accessing and managing information stored in a directory service over the network.

OpenLDAP is a free implementation of this protocol that stores and queries structured information about users, groups and other elements of an organization.

In a Linux business environment, it can be used as part of a centralized authentication solution.

### Local versus centralized administration

In the previous sections we worked with local accounts, whose information is stored on each computer.

With a centralized directory we can provide identity information to different computers from a common service.

=== "Local administration"

    ```mermaid
    flowchart TD
        A["Computer 1"] --> B["Local users"]
        C["Computer 2"] --> D["Local users"]
        E["Computer 3"] --> F["Local users"]
    ```

    Each computer keeps its own user accounts.

=== "Centralized administration"

    ```mermaid
    flowchart TD
        A["OpenLDAP server"] --- B["Computer 1"]
        A --- C["Computer 2"]
        A --- D["Computer 3"]
    ```

    Client computers can look up the identities stored in a common directory.

| Local administration | Centralized administration |
| :--- | :--- |
| Accounts managed individually on each computer. | Identities managed from a common directory. |
| Greater chance of duplicates. | More consistent identity data. |
| Changes made computer by computer. | Centralized management of entries. |
| Suitable for standalone computers. | Especially useful in organizations with many computers. |

!!! info "Relationship with Active Directory"

    In Windows environments, Active Directory provides directory services and other centralized administration features.

    OpenLDAP implements directory services through LDAP, but on its own it is not a complete replacement for Active Directory, which also integrates technologies such as Kerberos and group policies.

## LDAP directory organization

The information in an LDAP directory is organized in a hierarchical structure called the DIT (Directory Information Tree).

Each entry has attributes that describe its characteristics and a distinguished name that identifies it within the directory.

For our company we will use the lab domain `migration.test`.

```mermaid
flowchart TD
    A["dc=migration,dc=test"]
    A --> B["ou=usuarios"]
    A --> C["ou=grupos"]
    B --> D["uid=blanca.ldap"]
    B --> E["uid=alberto.ldap"]
    B --> F["uid=ana.ldap"]
    C --> G["cn=administracion"]
    C --> H["cn=soporte"]
    C --> I["cn=rrhh"]
```

This structure represents a possible organization of the Migration directory (`usuarios` = users, `grupos` = groups).

### Main elements

| Element | Meaning | Example |
| :--- | :--- | :--- |
| DIT | Directory information tree. | Complete Migration structure. |
| DN | Distinguished Name: uniquely identifies an entry within the directory. | `uid=blanca.ldap,ou=usuarios,dc=migration,dc=test` |
| DC | Domain Component: a component of the domain name. | `dc=migration` |
| OU | Organizational Unit. | `ou=usuarios` |
| CN | Common Name of an entry. | `cn=administracion` |
| UID | Attribute used as the user identifier. | `uid=blanca.ldap` |

!!! note "UID in Linux and in LDAP"

    In Linux, the UID is the user's numeric identifier.

    In an LDAP entry, the `uid` attribute may contain the login name, while `uidNumber` stores the numeric identifier used by Linux systems.

### Object classes and attributes

Object classes (objectClass) determine the mandatory and optional attributes an entry can contain.

| Object class | Purpose |
| :--- | :--- |
| `organizationalUnit` | Represent organizational units. |
| `inetOrgPerson` | Store descriptive information about people. |
| `posixAccount` | Represent accounts compatible with POSIX systems. |
| `posixGroup` | Represent groups compatible with POSIX systems. |
| `shadowAccount` | Add attributes related to account and password expiry information. |

To integrate LDAP accounts on Linux computers, the `uidNumber`, `gidNumber`, `homeDirectory` and `loginShell` attributes are especially important.

## Reference business scenario

The following procedure describes a possible OpenLDAP deployment in a Debian GNU/Linux environment.

| Element | Proposed configuration |
| :--- | :--- |
| Company | Migration |
| Directory server | `ldap.migration.test` |
| Server IP address | `192.168.10.2` |
| Internal lab network | `192.168.10.0/24` |
| Domain | `migration.test` |
| Base DN | `dc=migration,dc=test` |
| Directory administrator | `cn=admin,dc=migration,dc=test` |
| Client system | Debian GNU/Linux |

```mermaid
flowchart TD
    A["Debian server - OpenLDAP"]
    B["Internal network 192.168.10.0/24"]
    A --- B
    B --- C["Linux client - Administration"]
    B --- D["Linux client - Support"]
    B --- E["Linux client - Human Resources"]
```

!!! info "Reference scenario"

    The configuration presented is a proposal for a business deployment.

    IP addresses, host names and parameters must be adapted to the environment where the installation takes place. These values do not necessarily reflect the current configuration of our virtual machine.

## Installing and configuring the server

In Debian we can install the OpenLDAP server and its administration tools with the `slapd` and `ldap-utils` packages.

```bash
sudo apt update
sudo apt install slapd ldap-utils
```

| Package | Purpose |
| :--- | :--- |
| `slapd` | Service that handles LDAP requests. |
| `ldap-utils` | Directory query and administration tools. |

To configure the server's initial parameters we can use:

```bash
sudo dpkg-reconfigure slapd
```

The configuration wizard will set, among other parameters:

- DNS domain name: `migration.test`.
- Organization name: `Migration`.
- Directory administrator password.

!!! warning "Reconfiguring the service"

    This procedure is intended for a new lab installation.

    Reconfiguring an LDAP server that already holds information may affect its data and configuration. The corresponding backups must be made beforehand.

We can check the service status with:

```bash
systemctl status slapd
```

And check the information published at the root of the directory:

```bash
ldapsearch -x -H ldap://localhost -s base -b "" namingContexts
```

The `namingContexts` attribute identifies the directory databases announced by the server.

## Creating the directory structure

LDAP can import information from LDIF (LDAP Data Interchange Format) files.

This format represents directory entries as attributes and values.

### Creating organizational units

We will create a file called `base.ldif` with the following content:

```ldif
dn: ou=usuarios,dc=migration,dc=test
objectClass: organizationalUnit
ou: usuarios

dn: ou=grupos,dc=migration,dc=test
objectClass: organizationalUnit
ou: grupos
```

Entries are added to the directory with `ldapadd`.

```bash
ldapadd -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" \
  -W -f base.ldif
```

| Option | Purpose |
| :--- | :--- |
| `-x` | Uses simple authentication. |
| `-H` | Specifies the LDAP server URI. |
| `-D` | Indicates the DN used to authenticate. |
| `-W` | Prompts for the password interactively. |
| `-f` | Specifies the LDIF file to import. |

In this example we use `localhost` because the operation is run directly on the server.

To check the created entries we can run:

```bash
ldapsearch -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" -W \
  -b "dc=migration,dc=test" "(objectClass=*)" dn
```

## Creating corporate users and groups

To stay consistent with the departments defined earlier for Migration, we will use the Administration, Technical Support and Human Resources groups.

### Proposed identifiers

| LDAP group | GID |
| :--- | :--- |
| `administracion` | 5001 |
| `soporte` | 5002 |
| `rrhh` | 5003 |

| LDAP user | Numeric UID | Primary GID |
| :--- | :--- | :--- |
| `blanca.ldap` | 10001 | 5001 |
| `alberto.ldap` | 10002 | 5002 |
| `ana.ldap` | 10003 | 5003 |

!!! warning "Consistent identifiers"

    The UIDs and GIDs assigned in the directory must be planned to avoid clashes with the local accounts and groups of the client computers.

    In this scenario we will use distinct user names and numeric ranges different from those used in our previous exercises.

    If there are local groups with the same names as the LDAP groups, those clashes must also be reviewed before integrating the clients.

### Creating an LDAP group

As an example, we will create the group for the Administration department.

File `grupo-administracion.ldif`:

```ldif
dn: cn=administracion,ou=grupos,dc=migration,dc=test
objectClass: posixGroup
cn: administracion
gidNumber: 5001
```

The entry contains the group name and the numeric identifier the client systems will use.

### Creating an LDAP account

Before defining the account, we can generate a password hash with:

```bash
slappasswd
```

The system prompts for a password and generates a hashed representation that can be added to the `userPassword` attribute.

File `usuario-blanca.ldif`:

```ldif
dn: uid=blanca.ldap,ou=usuarios,dc=migration,dc=test
objectClass: inetOrgPerson
objectClass: posixAccount
objectClass: shadowAccount
cn: Blanca
sn: Pacheco
uid: blanca.ldap
uidNumber: 10001
gidNumber: 5001
homeDirectory: /home/blanca.ldap
loginShell: /bin/bash
userPassword: SUSTITUIR_POR_HASH_GENERADO
```

The value `SUSTITUIR_POR_HASH_GENERADO` (replace with generated hash) must be replaced with the full output of `slappasswd` before importing the file.

| Attribute | Purpose |
| :--- | :--- |
| `cn` | User's common name. |
| `sn` | Surname. |
| `uid` | Login name. |
| `uidNumber` | User's numeric identifier. |
| `gidNumber` | Numeric identifier of the primary group. |
| `homeDirectory` | Path of the home directory. |
| `loginShell` | Login shell. |
| `userPassword` | Information used for authentication. |

!!! danger "Protecting credentials"

    Real passwords or user hashes must never be published in GitHub repositories, screenshots or shared documentation.

    The hashes generated for LDIF files must also be treated as sensitive information.

### Adding the entries

First we add the group and then the account:

```bash
ldapadd -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" \
  -W -f grupo-administracion.ldif
```

```bash
ldapadd -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" \
  -W -f usuario-blanca.ldif
```

We can repeat the procedure for the other departments and employees, using the corresponding identifiers.

## Querying and managing the directory

LDAP tools can search and manage the stored entries.

For example, to find a specific account:

```bash
ldapsearch -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" -W \
  -b "ou=usuarios,dc=migration,dc=test" \
  "(uid=blanca.ldap)" uid uidNumber gidNumber homeDirectory
```

The query uses a filter to find the entry whose `uid` attribute matches the given user.

| Tool | Purpose |
| :--- | :--- |
| `ldapadd` | Add new entries. |
| `ldapsearch` | Query directory information. |
| `ldapmodify` | Modify existing entries. |
| `ldapdelete` | Delete entries. |
| `ldappasswd` | Manage passwords through LDAP operations. |
| `ldapwhoami` | Check the identity associated with an authenticated connection. |
| `slappasswd` | Generate password hashes. |

These tools make it possible to manage employee identities from the centralized directory.

## Integrating Linux clients

Creating users in OpenLDAP does not mean client computers can use them automatically.

The mechanisms that query the directory and authenticate users must be configured.

### NSS and PAM

| Component | Purpose |
| :--- | :--- |
| NSS (Name Service Switch) | Looks up information about users, groups and other system databases. |
| PAM (Pluggable Authentication Modules) | Manages authentication, account, password and session mechanisms. |
| `nslcd` | Handles communication between the NSS and PAM modules and the LDAP server. |

```mermaid
flowchart TD
    A["Debian client computer"]
    A --> B["NSS - Identity lookup"]
    A --> C["PAM - Authentication and sessions"]
    B --> D["nslcd"]
    C --> D
    D --> E["OpenLDAP server"]
```

This integration lets Linux use directory information without first creating every account in the local files of each computer.

### Installing the client packages

On the client computer we will install:

```bash
sudo apt update
sudo apt install ldap-utils libnss-ldapd libpam-ldapd
```

| Package | Purpose |
| :--- | :--- |
| `ldap-utils` | Tools to query the directory. |
| `libnss-ldapd` | Integration of LDAP identities with NSS. |
| `libpam-ldapd` | Integration of LDAP with PAM. |
| `nslcd` | Service used by the previous modules, installed as a dependency. |

During configuration, the directory parameters will be entered:

| Parameter | Reference value |
| :--- | :--- |
| Server URI | `ldap://ldap.migration.test` |
| Search base | `dc=migration,dc=test` |
| NSS databases | `passwd` and `group` |
| Transport security | TLS |

The client must have connectivity with the server and be able to resolve its name correctly.

The `nslcd` connection parameters are stored mainly in `/etc/nslcd.conf`.

### Configuring NSS

The `/etc/nsswitch.conf` file sets the information sources used by the system.

The configuration can include LDAP as an additional source of users and groups.

Simplified example:

```text
passwd: files ldap
group:  files ldap
```

These lines are only a guide. Any other sources needed in the system's original configuration must be kept.

This way, Linux can look up both local accounts and those stored in the directory.

### Configuring PAM and home directories

The `pam-auth-update` tool manages the PAM integration profiles.

```bash
sudo pam-auth-update
```

Check that the LDAP authentication profile is enabled, while also keeping local authentication.

We can enable the option to create the home directory at login:

```text
Create home directory on login
```

This option uses the `pam_mkhomedir` module, which creates a user's home directory when they log in for the first time, if it does not exist yet.

!!! note "Centralized identity and storage"

    OpenLDAP centralizes identity information, but it does not automatically store employees' personal documents.

    To have the same files available from different computers, additional shared storage mechanisms such as NFS or Samba would be needed.

## Functional checks

Once the server, the client and TLS protection are configured, we can run several checks.

### Querying the directory from the client

```bash
ldapsearch -x -ZZ -H ldap://ldap.migration.test \
  -b "dc=migration,dc=test" "(uid=blanca.ldap)" uid
```

This query checks communication with the server and entry lookup, provided the access rules allow that information to be queried.

### Resolving users and groups

```bash
getent passwd blanca.ldap
getent group 5001
id blanca.ldap
```

These queries verify that the client system can resolve the identifiers and attributes of the LDAP account.

We can compare the result with a search in the local file:

```bash
grep '^blanca.ldap:' /etc/passwd
```

If the account exists only in the LDAP directory, `getent` will find it even though there is no matching entry in `/etc/passwd`.

This difference relates to the concepts covered in the section on [identifying and querying users](../usuarios-permisos/usuarios/identificacion.md).

### Checking credentials

A `getent` query alone does not prove that authentication works correctly.

To check the credentials directly against the directory we can use:

```bash
ldapwhoami -x -ZZ -H ldap://ldap.migration.test \
  -D "uid=blanca.ldap,ou=usuarios,dc=migration,dc=test" -W
```

Finally, from an ordinary account on the client we can try starting a shell with the LDAP account:

```bash
su - blanca.ldap
```

If authentication succeeds, we can check its identity and environment:

```bash
whoami
id
pwd
echo $HOME
```

```mermaid
flowchart TD
    A["LDAP server available"] --> B["Query with ldapsearch"]
    B --> C["Resolution with getent"]
    C --> D["Credential check"]
    D --> E["Login through PAM"]
    E --> F["Personal environment check"]
```

## Securing LDAP communications

Communications between client computers and the server must be protected to avoid exposing credentials and directory information.

LDAP supports protection mechanisms through TLS.

| Mode | Usual port | Characteristics |
| :--- | :--- | :--- |
| LDAP | 389 | LDAP communication that needs additional protection to guarantee confidentiality. |
| LDAP with StartTLS | 389 | Establishes communication protected by TLS. |
| LDAPS | 636 | Establishes TLS from the start of the connection. |

The `-ZZ` option of the LDAP tools requires the StartTLS negotiation to complete successfully.

To use it, the server certificates must be configured beforehand and the corresponding trust established on the clients.

!!! warning "Directory security"

    In a business environment, credentials must not be sent over unprotected LDAP connections.

    Directory access controls must also be configured properly, administrative accounts protected, and users prevented from querying information they do not need.

    The full configuration of certificates, access rules and password policies is beyond the scope of this introductory example.

## Authentication and authorization

It is important to distinguish two fundamental concepts.

| Concept | Question it answers |
| :--- | :--- |
| Identification | Which user is trying to access the system? |
| Authentication | Can they prove they are who they claim to be? |
| Authorization | What operations can they perform on the resources? |

```mermaid
flowchart LR
    A["Employee"] --> B["Identification"]
    B --> C["Authentication"]
    C --> D["Authorization"]
    D --> E["Access to the resource"]
```

OpenLDAP can be part of the employee identification and authentication mechanisms.

Resource permissions, such as those managed with `chmod` and `chown`, are still needed to control the authorized operations on files and directories.

## Business advantages and considerations

| Advantages | Points to consider |
| :--- | :--- |
| Centralized identity management. | Dependence on directory availability. |
| More consistent users and groups. | Planning of UID and GID identifiers. |
| Simpler onboarding and offboarding. | Protection of communications. |
| Integration of different computers. | NSS and PAM configuration on the clients. |
| Organized identity administration. | Backups and service maintenance. |

Adopting OpenLDAP makes it possible to move from administering computers individually to a business model in which identities are managed in a coordinated way.

## Reference documentation

- [Official OpenLDAP documentation](https://www.openldap.org/doc/)
- [LDAP and NSS integration in Debian](https://wiki.debian.org/LDAP/NSS)
- [LDAP and PAM integration in Debian](https://wiki.debian.org/LDAP/PAM)
- [Debian manual pages](https://manpages.debian.org/)

[Back to System administration](index.md)
[Continue with networking and security](../redes-seguridad/index.md)
