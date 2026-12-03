# Checks and fine-tuning of Debian

Once the Debian installation has finished, it is important to carry out a series of checks to verify that the system works correctly and has the components needed to start working.

In this section we will review the configuration of our **Migration** lab, mainly using terminal commands and some VirtualBox tools.

We will also carry out the first maintenance tasks and create a recovery point before continuing with the exercises.

## 1. First login

After completing the installation and restarting the virtual machine, Debian shows the login screen.

We log in with the `migration` account and the password set during installation.

Once authenticated, the **GNOME** desktop environment starts, from which we can access applications, files and system configuration tools.

![Debian initial desktop](../../imagenes/instalacion-debian/escritorioInicialDebian.png)

*Figure 1. GNOME desktop environment after logging in to Debian.*

We will use the terminal for the following checks.

We can open it from the GNOME applications menu by searching for **Terminal**.

## 2. Identifying the system

Before starting to administer a computer, it is worth identifying the user we are working with, the machine name and the operating system version.

To do this we run the following commands:

```bash
whoami
hostname
cat /etc/os-release
pwd
```

![Initial system checks](../../imagenes/comprobaciones-iniciales/comandosIniciales.png)

*Figure 2. Identifying the user, computer, operating system and working directory.*

The results are summarised in the following table:

| Command | Function | Result |
|---|---|---|
| `whoami` | Shows the current user. | `migration` |
| `hostname` | Shows the computer name. | `mkdocs` |
| `cat /etc/os-release` | Shows information about the installed distribution. | Debian GNU/Linux 13 (Trixie) |
| `pwd` | Shows the path of the current working directory. | `/home/migration` |

In the `/etc/os-release` file we also see the value `DEBIAN_VERSION_FULL=13.8`.

Although we used a Debian 13.7 ISO image, the installed system identifies itself as Debian 13.8. Network repositories were configured during installation, from which updated packages could be obtained.

!!! info "What does the terminal prompt represent?"

    In our lab the following prompt appears:

    `migration@mkdocs:~$`

    Its elements represent:

    - `migration`: user who has logged in.
    - `mkdocs`: computer name.
    - `~`: the user's home directory.
    - `$`: usual indicator of a user session without superuser privileges.

    This information is useful for identifying the context in which we run commands.

## 3. Checking administrative permissions

In Linux, users can belong to different groups that organise and control certain permissions.

During installation we configured the `migration` account to be used as the regular user and to carry out administrative tasks with `sudo`.

### 3.1. Viewing the user's groups

We run:

```bash
id -nG
```

This command shows the names of the groups the current user belongs to.

![Groups of the migration user](../../imagenes/comprobaciones-iniciales/comprobarGruposUsuario.png)

*Figure 3. Viewing the groups of the migration user.*

Among the groups returned is `sudo`, which indicates that our user belongs to the group that usually allows administrative operations on Debian.

### 3.2. Validating the use of sudo

To check that we can use `sudo`, we run:

```bash
sudo -v
```

The system asks for the `migration` user's password.

After entering it correctly, the command finishes without showing any errors.

This confirms that the user can validate their credentials to carry out administrative tasks with `sudo`.

!!! info "Difference between root and sudo"

    `root` is the Linux superuser account and has full administrative privileges.

    `sudo`, on the other hand, lets an authorised user run commands with elevated privileges.

    This way, we can carry out everyday tasks with normal permissions and use administrative privileges only when necessary.

## 4. Checking the network configuration

To view the network interfaces and their IP addresses we run:

```bash
ip -br address
```

The `-br` option shows the information in brief form, making it easier to read.

![Debian initial network configuration](../../imagenes/comprobaciones-iniciales/configRedInicial.png)

*Figure 4. Viewing the network interfaces and their IP addresses.*

In our lab we see the following interfaces:

| Interface | State | IPv4 address | Function |
|---|---|---|---|
| `lo` | UNKNOWN | `127.0.0.1/8` | Local loopback interface (*loopback*). |
| `enp0s3` | UP | `10.0.2.15/24` | Virtual network adapter connected through NAT. |

The `lo` interface lets the system communicate with itself.

The `enp0s3` interface corresponds to the virtual adapter Debian detected during installation. Its `UP` state indicates that it is enabled.

The address `10.0.2.15/24` is consistent with the NAT configuration used in VirtualBox.

IPv6 addresses also appear; these will be studied later when we cover network configuration.

!!! note "IP address and connectivity"

    An interface having an IP address does not by itself guarantee an Internet connection.

    To check communication with external networks we will carry out an additional test.

## 5. Checking connectivity

To verify communication with an external server we run:

```bash
ping -c 4 deb.debian.org
```

The `ping` command sends ICMP requests to a destination and lets you check whether it receives replies.

The `-c 4` option limits the number of requests sent to four.

![Checking connectivity with ping](../../imagenes/comprobaciones-iniciales/comprobacionConexInternet.png)

*Figure 5. Connectivity test with a Debian server.*

In our lab we obtained the following results:

| Parameter | Result |
|---|---|
| Server queried | `deb.debian.org` |
| Resolved IPv4 address | `151.101.134.132` |
| Packets transmitted | 4 |
| Packets received | 4 |
| Packet loss | 0 % |
| Average response time | 17.741 ms |

The result confirms that Debian was able to resolve the server name through DNS and communicate with it over the network.

The absence of losses during this test indicates that the four requests sent received a reply.

!!! tip "Interpreting ping"

    A correct reply confirms connectivity with a destination that accepts ICMP requests.

    However, some servers block this type of traffic. So the absence of a reply does not necessarily mean that there is no Internet connection.

## 6. Checking the SSH server

During installation we selected the **SSH server** component, intended to allow secure remote connections.

Before using it, we check that the service is installed and running.

### 6.1. Checking the service status

We run:

```bash
systemctl is-active ssh
```

The result is:

```text
active
```

This indicates that the SSH service is currently running.

### 6.2. Checking automatic start-up

Next we run:

```bash
systemctl is-enabled ssh
```

We get:

```text
enabled
```

This result indicates that the service is enabled to start automatically when the system boots.

![Status and automatic start-up of the SSH server](../../imagenes/comprobaciones-iniciales/estado&inicioSSH.png)

*Figure 6. Checking the status and automatic start-up of the SSH service.*

It is important to distinguish between the two concepts:

| State | Meaning |
|---|---|
| `active` | The service is currently running. |
| `enabled` | The service is enabled to start automatically. |

!!! note "Remote connections over SSH"

    These checks confirm the status of the service, but we have not yet made a remote connection from another computer.

    Since our virtual machine uses NAT, certain incoming connections will require a suitable access mechanism to be configured, such as port forwarding.

    This procedure will be covered later, when we study remote system administration.

## 7. Creating an initial snapshot

Once we have checked that the system works, it is a good idea to keep a recovery point before changing its configuration.

To do this we use the **Snapshots** feature of Oracle VirtualBox.

First, we shut Debian down properly with:

```bash
sudo poweroff
```

Then, from the VirtualBox manager, we select the virtual machine and open the **Snapshots** section.

We create a snapshot with the following name:

`Debian13_InstalacionInicial`

This snapshot keeps the initial state of the lab, with Debian installed, the GNOME desktop and the services and settings checked.

![Initial Debian snapshot in VirtualBox](../../imagenes/comprobaciones-iniciales/comprobacionSnapshotInstInicial.png)

*Figure 7. Initial Debian snapshot created in VirtualBox.*

The snapshot was taken before running the system update commands.

This way, we can return to that state if a later exercise causes unwanted changes.

!!! warning "Snapshots are not a substitute for backups"

    A snapshot lets you recover an earlier state of the virtual machine, but it depends on the files that make up the machine.

    It is therefore not an independent backup and does not fully protect against the loss of the virtual machine's files.

## 8. Initial system update

Once the snapshot has been created, we start Debian again and log in with the user `migration`.

Next, we check that the system has the updates offered by the configured repositories.

### 8.1. Updating the package information

We run:

```bash
sudo apt update
```

This command queries the repositories and updates the local information about packages and their available versions.

It does not directly install new versions of the programs.

![Updating the package information](../../imagenes/comprobaciones-iniciales/actualizacionDebian.png)

*Figure 8. Checking the repositories with apt update.*

In our lab the following Debian 13 repositories were queried:

| Repository | Function |
|---|---|
| `trixie` | Packages from the stable distribution. |
| `trixie-security` | Security updates. |
| `trixie-updates` | Certain updates for the stable distribution. |

The result showed:

`Todos los paquetes están actualizados.` ("All packages are up to date.")

This indicates that, according to APT's information, there were no pending updates.

### 8.2. Viewing the upgradable packages

To check which packages have a newer version we run:

```bash
apt list --upgradable
```

In our case, the command showed no packages pending an update.

### 8.3. Applying the available updates

Finally, we run:

```bash
sudo apt upgrade
```

This command updates the installed packages according to the information available in the repositories and APT's upgrade rules.

![Final update check](../../imagenes/comprobaciones-iniciales/actualizacionPaquetes.png)

*Figure 9. Result of checking and updating packages.*

The result was:

```text
Upgrading: 0, Installing: 0, Removing: 0, Not Upgrading: 0
```

This indicates that no packages needed to be upgraded, installed or removed during this operation.

The system was therefore up to date according to the repositories configured at that time.

!!! tip "Updates in business environments"

    Keeping systems up to date helps fix bugs and security vulnerabilities.

    However, on computers that provide services to an organisation, updates should be planned and their impact on availability and on how applications work should be assessed.

## 9. Result of the checks

The tests carried out confirm that Debian has been installed correctly and provides a working environment for continuing with the learning activities.

We have verified the user and computer name, the operating system version, the administrative permissions, the network configuration, external connectivity and the operation of the SSH server.

We have also created an initial snapshot and checked the update status with APT.

With these checks completed, the **Migration** lab is ready to start working with the terminal and carrying out file and directory management operations.

[Continue with first steps in the terminal](../terminal/index.md)
