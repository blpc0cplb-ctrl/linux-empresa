# Software and services

Managing software and system services is a fundamental task for keeping a company's computers up to date, secure and operational.

Linux provides various tools for installing applications, managing updates, controlling background services and viewing information about how the system is running.

On Debian we will mainly use `apt`, `systemctl` and `journalctl`.

## Package management with APT

On Debian-based distributions, APT (Advanced Package Tool) manages the software installed on the system through packages.

A package contains the files needed to install an application or system component, along with information about its version and dependencies.

Dependencies are other packages that an application needs in order to work properly.

### Software repositories

Repositories are software sources from which the system can obtain packages and updates.

APT queries the configured repositories, finds the requested packages and handles the necessary dependencies during installation.

```mermaid
flowchart LR
    A["User or administrator"] --> B["APT"]
    B --> C["Repositories"]
    C --> D["Packages and dependencies"]
    D --> E["Debian system"]
```

!!! tip "Installing software safely"

    Whenever possible, it is advisable to install applications from the official repositories or from sources authorised by the organisation.

    Downloading programs of unknown origin can compromise the security of the computer.

### Updating the system

Before installing or updating applications, it is advisable to update the local index of available packages.

```bash
sudo apt update
```

This command queries the repositories and updates the information about the available versions, but does not install the updates.

To update the installed packages we use:

```bash
sudo apt upgrade
```

| Command | Function |
| :--- | :--- |
| `apt update` | Updates the local information about the available packages. |
| `apt upgrade` | Installs the available updates for the installed packages, within the conditions of this operation. |

```mermaid
flowchart TD
    A["apt update"] --> B["Query the repositories"]
    B --> C["Update the local index"]
    C --> D["apt upgrade"]
    D --> E["Update the installed packages"]
```

!!! note "Updates in the company"

    On computers that provide critical services, updates should be planned taking into account their possible effects on system availability.

### Searching for and installing applications

We can search for applications and view their details before installing them.

```bash
apt search nombre-paquete
apt show nombre-paquete
```

For example, to look up information about the VLC media player:

```bash
apt search vlc
apt show vlc
```

It would be installed with:

```bash
sudo apt install vlc
```

APT downloads the package and installs the necessary dependencies.

We can also view the installed packages:

```bash
apt list --installed
```

### Removing packages

When an application is no longer needed, we can uninstall it with:

```bash
sudo apt remove nombre-paquete
```

If we also want to delete the system configuration files managed by that package, we can use:

```bash
sudo apt purge nombre-paquete
```

There are other operations intended for maintaining the installed software.

| Command | Function |
| :--- | :--- |
| `sudo apt remove paquete` | Uninstalls the package, normally keeping its configuration files. |
| `sudo apt purge paquete` | Uninstalls the package and deletes its configuration files managed by the package system. |
| `sudo apt autoremove` | Removes automatically installed dependencies that are no longer needed. |
| `sudo apt clean` | Deletes downloaded packages stored in APT's local cache. |

!!! warning "Removing software"

    Before confirming an uninstallation, especially with `autoremove`, it is advisable to review the list of packages that will be removed.

    The `purge` operation does not necessarily delete documents and personal preferences stored in the user's directory.

## Service administration with systemd

A service is a system component that provides a particular functionality, usually through processes that run in the background.

For example, a web server, an SSH server or a printing service can run without the user having to keep a graphical application open.

Debian uses `systemd` as its init and service management system.

The `systemctl` tool lets you view and control the units managed by `systemd`.

### Checking a service's status

Taking the SSH service as an example, we can check its status with:

```bash
systemctl status ssh
```

This command gives information about:

- The current status of the service.
- Its automatic start-up configuration.
- The identifier of its main process, when available.
- Some of the latest messages recorded.

The states we may find include:

| State | Meaning |
| :--- | :--- |
| `active` | The unit is active. |
| `inactive` | The unit is not active. |
| `failed` | A failure has occurred in its operation. |

!!! info "Availability of services"

    The SSH examples require the OpenSSH server to be installed on the computer.

    Not all the services mentioned in this guide have to be present in a basic Debian installation.

### Starting, stopping and restarting

Administrators can control how services run with the following commands:

| Command | Function |
| :--- | :--- |
| `sudo systemctl start servicio` | Starts the service. |
| `sudo systemctl stop servicio` | Stops the service. |
| `sudo systemctl restart servicio` | Restarts the service. |
| `sudo systemctl reload servicio` | Requests a reload of its configuration, if the service supports this operation. |
| `systemctl status servicio` | Checks its status. |

For example, after modifying and validating the SSH configuration, it might be necessary to restart the service:

```bash
sudo systemctl restart ssh
```

!!! warning "Availability of services"

    Stopping or restarting a service may temporarily interrupt employees' access to the resources it provides.

    In a company, these operations should be carried out in a controlled way, taking into account the users affected.

### Automatic start-up of services

As well as controlling how a service is running right now, we can configure whether it should start automatically when the system boots.

```bash
sudo systemctl enable ssh
sudo systemctl disable ssh
```

It is important to distinguish between a service's current state and its start-up configuration.

| Operation | Effect |
| :--- | :--- |
| `start` | Starts the service at that moment. |
| `stop` | Stops the service at that moment. |
| `enable` | Configures it to be activated automatically when appropriate during boot. |
| `disable` | Removes that automatic activation configuration. |

So enabling a service with `enable` does not necessarily start it immediately.

To do both operations at once we can use:

```bash
sudo systemctl enable --now ssh
```

### Viewing active services and units with errors

To get an overview of the running services:

```bash
systemctl list-units --type=service --state=running
```

To find units that have failed:

```bash
systemctl --failed
```

These queries are especially useful when maintaining and troubleshooting business computers.

## Viewing logs with journalctl

System logs contain information about events, errors and activities related to how the computer is running.

On systems that use `systemd`, the `journalctl` command lets you view the logs collected by `systemd-journald`.

### Viewing recent events

To show the last ten log entries accessible to the user:

```bash
journalctl -n 10 --no-pager
```

| Option | Function |
| :--- | :--- |
| `-n 10` | Limits the query to the last ten entries. |
| `--no-pager` | Shows the output directly, without using an interactive pager. |

Additional privileges may be needed to access certain system logs.

### Logs for a specific service

We can limit the query to the events associated with a particular unit.

```bash
sudo journalctl -u ssh -n 15 --no-pager
```

The `-u` option selects the unit whose logs we want to view.

### Filtering and following logs

| Command | Function |
| :--- | :--- |
| `journalctl -b` | Shows the logs from the current boot. |
| `journalctl --since today` | Shows the events recorded since the start of the day. |
| `journalctl -p err` | Filters error messages and higher severities. |
| `sudo journalctl -u ssh -f` | Follows the SSH service's logs in real time. |

To stop following in real time we can use `Ctrl + C`.

### Troubleshooting incidents

Combining `systemctl` and `journalctl` makes it possible to identify problems related to system services.

For example, if a service is not working properly, we can first check its status and then review the associated logs.

```bash
systemctl status ssh
sudo journalctl -u ssh -n 20 --no-pager
```

```mermaid
flowchart TD
    A["Incident in a service"] --> B["Check status with systemctl"]
    B --> C["Review logs with journalctl"]
    C --> D["Identify the possible cause"]
    D --> E["Apply the necessary fix"]
    E --> F["Verify that it works"]
```

!!! tip "Resolving incidents"

    Restarting a service without first investigating the problem may temporarily hide its symptoms without resolving the cause.

## Running processes and resource usage

A process is an instance of a program that is running.

Linux assigns each process a numeric identifier called the PID (Process Identifier), which lets you locate it and carry out certain operations on it.

### Viewing processes

To get information about the system's processes we can use:

```bash
ps aux
```

We can also search for processes related to a particular name:

```bash
ps aux | grep nombre-proceso
```

Another alternative is to use:

```bash
pgrep -a nombre-proceso
```

To watch the system's resource usage in real time:

```bash
top
```

This tool shows information about CPU and memory usage and the running processes.

We can exit `top` by pressing the `q` key.

### Ending processes

When a program stops responding, we can request that its process be ended with:

```bash
kill PID
```

For example, if the process we want to end has the identifier 2500:

```bash
kill 2500
```

It is also possible to send a signal to the processes that match a name:

```bash
pkill nombre-proceso
```

By default, these commands send a termination signal (`SIGTERM`), allowing the process to end in an orderly way if it responds properly to it.

An ordinary user can act on their own processes, while administrative privileges may be needed to manage other users' processes.

!!! warning "Ending processes"

    Before ending a process, we must identify it correctly and check what it does.

    It is not advisable to end system processes without knowing the consequences, since other programs or services could be affected.

    When it is a service managed by systemd, it is preferable to manage it with `systemctl`.

## Windows and Linux equivalents

Administrators coming from Windows will find tools that perform similar functions on Linux.

| Task | Usual Windows tool | Linux tool |
| :--- | :--- | :--- |
| Installing software | Microsoft Store, winget or installers | APT |
| Updates | Windows Update | APT for packages managed by the system |
| Managing services | Services console (`services.msc`) | `systemctl` |
| Viewing events | Event Viewer | `journalctl` |
| Managing processes | Task Manager | `ps`, `top`, `pgrep` |
| Ending processes | Task Manager or taskkill | `kill`, `pkill` |

Although these tools are not completely equivalent, knowing what they do makes it easier for administrators to adapt to the new environment.

## Good business practices

- Install applications from trusted sources.
- Keep the operating system and its applications up to date.
- Review dependencies before removing packages.
- Keep only the necessary services running.
- Check the logs before acting on an incident.
- Plan operations that may affect availability.
- Document the changes made to the system.

## Reference documentation

Linux provides manuals for looking up the options and operation of the tools studied.

```bash
man apt
man systemctl
man journalctl
man ps
man kill
```

You can also consult the following references:

- [Official Debian documentation](https://www.debian.org/doc/)
- [Debian manual pages](https://manpages.debian.org/)
- [systemd documentation](https://www.freedesktop.org/software/systemd/man/)

[Continue with centralised authentication with OpenLDAP](openldap.md)
