# Cybersecurity and system maintenance

The migration to Linux must be accompanied by measures to protect computers, ensure the availability of services and preserve the organisation's information.

Although Linux provides privilege separation, access control and centralised software management mechanisms, using it does not by itself guarantee security.

Responsible administration and good practices for both employees and administrators are needed.

## Information security objectives

In a business environment, information security rests on three fundamental principles.

<div class="grid cards" markdown>

-   :material-lock-outline: **Confidentiality**

    ---

    Ensure that only authorised people can access information.

-   :material-shield-check: **Integrity**

    ---

    Protect information against unauthorised changes or loss of consistency.

-   :material-server-network: **Availability**

    ---

    Ensure that systems and resources are accessible when needed.

</div>

These principles are related to the user, group and permission mechanisms studied in the previous chapters.

## Updating the system

Keeping the operating system up to date fixes bugs and reduces exposure to known vulnerabilities.

On Debian we can check for and install the available updates with:

```bash
sudo apt update
sudo apt upgrade
```

There are also mechanisms for automating certain updates, such as the `unattended-upgrades` package.

!!! note "Planning maintenance"

    In a company, updates to servers and critical services should be planned taking into account their possible effects on availability.

    It is advisable to make backups and check that services work after applying major changes.

Package management is covered in more depth in the [Software and services](../administracion/software-servicios.md) section.

## Firewall and traffic control

A firewall controls network traffic through rules that determine which communications are allowed or denied.

Linux provides mechanisms such as Netfilter and nftables to apply this kind of control.

On Debian we can also use UFW (Uncomplicated Firewall), a tool that makes it easier to configure firewall rules.

### Installing UFW

```bash
sudo apt install ufw
```

### Default policies

As a starting point, we can set a policy that denies unauthorised incoming connections and allows outgoing ones.

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
```

We must then explicitly allow the services that are needed.

### Allowing services

In our reference business scenario, we could allow SSH connections from the internal network:

```bash
sudo ufw allow from 192.168.10.0/24 to any port 22 proto tcp
```

If the computer provides DNS services to that network, we could also allow its queries:

```bash
sudo ufw allow from 192.168.10.0/24 to any port 53 proto udp
sudo ufw allow from 192.168.10.0/24 to any port 53 proto tcp
```

| Service | Usual port | When to allow it |
| :--- | :--- | :--- |
| SSH | TCP 22 | Authorised remote administration. |
| DNS | UDP/TCP 53 | When the computer provides DNS services. |
| HTTP | TCP 80 | When there is a web service that requires it. |
| HTTPS | TCP 443 | When there is a web service protected with TLS. |
| LDAP | TCP 389 | When there is an LDAP directory that uses that port. |
| LDAPS | TCP 636 | When there is an LDAP service with implicit TLS. |

There is no need to open all these ports on every computer. Each system should allow only the traffic related to the services it provides.

### Enabling and checking

```bash
sudo ufw enable
sudo ufw status verbose
sudo ufw status numbered
```

!!! danger "Protecting remote access"

    Before enabling or modifying a firewall on a remotely administered computer, we must check that the rules allow our SSH connection.

    An incorrect configuration could prevent us from continuing to administer the system.

    The examples above must be adapted to the interfaces and networks that are actually authorised.

### Checking exposed services

We can view the listening sockets and ports with:

```bash
sudo ss -tulnp
```

This query identifies the services that are waiting for network connections.

If we detect an unnecessary service, we should consider whether to stop it, limit the interfaces it listens on or restrict access to it with the firewall.

## Protecting remote access over SSH

SSH lets you administer systems remotely through encrypted communications.

However, an incorrect configuration can make unauthorised authentication attempts easier.

### Server configuration

The OpenSSH server configuration is mainly found in:

```text
/etc/ssh/sshd_config
```

There may also be additional files in:

```text
/etc/ssh/sshd_config.d/
```

Directives that can be used to strengthen remote access include:

| Directive | Guideline value | Function |
| :--- | :--- | :--- |
| `PermitRootLogin` | `no` | Prevents direct remote login as root. |
| `PubkeyAuthentication` | `yes` | Allows authentication with public keys. |
| `PasswordAuthentication` | `no` | Disables password authentication through this method. |
| `KbdInteractiveAuthentication` | `no` | Disables keyboard-interactive authentication. |
| `MaxAuthTries` | `3` | Limits authentication attempts per connection. |
| `AllowUsers` | `migration` | Restricts access to the accounts explicitly listed. |

These values are a reference example. They must be adapted to each organisation's authentication mechanisms and policies.

!!! warning "Key-based authentication"

    We should not disable password authentication until we have checked that SSH keys work correctly and that there is an alternative access method in case of problems.

    If the company uses multi-factor authentication through interactive mechanisms, it must keep the configuration needed for it to work.

### Validating the changes

Before applying a change we can check the configuration syntax with:

```bash
sudo sshd -t
```

We can also view the effective configuration:

```bash
sudo sshd -T
```

Once the configuration has been checked, we can request a reload:

```bash
sudo systemctl reload ssh
```

It is advisable to keep the existing administrative session open and check access from a second session before closing the first.

### Protection against repeated attempts

Tools such as Fail2ban monitor certain authentication logs and apply temporary bans against repetitive behaviour that matches their rules.

How they work depends on the configuration of the logs and the services monitored.

On Debian, the information may be found in the systemd journal or in files such as `/var/log/auth.log`, if a logging service generates them.

## Malware and threats on Linux

Linux is not immune to malicious software.

Access control mechanisms and the official repositories help reduce certain risks, but computers can be compromised through vulnerabilities, stolen credentials, insecure configurations or malicious applications.

### Main threats

| Threat | Description | Possible consequence |
| :--- | :--- | :--- |
| Trojan | Apparently legitimate program that hides malicious behaviour. | Theft of information or unauthorised access. |
| Ransomware | Malicious software that can encrypt files or block access to resources. | Loss of availability and extortion. |
| Rootkit | Tools intended to hide unauthorised activities or access. | Difficulty detecting a compromised system. |
| Spyware | Software that collects information without authorisation. | Exposure of data and credentials. |
| Malicious cryptominer | Unauthorised use of resources to mine cryptocurrency. | Excessive CPU and energy consumption. |
| Malicious scripts and macros | Instructions included in files or programs of doubtful origin. | Execution of unauthorised operations. |

### Common entry points

Threats can enter an organisation through:

- Downloads from untrusted sources.
- Documents or links received by email.
- Weak, reused or compromised credentials.
- Exposed services with unpatched vulnerabilities.
- Excessive permissions on shared resources.
- Applications or scripts run without checking where they came from.

### Prevention and detection

To reduce these risks, it is advisable to install software from authorised sources, keep the system up to date and apply suitable permissions.

In some environments, anti-malware tools such as ClamAV can also be used.

For example, if it is installed and has up-to-date signatures, we can scan a directory with:

```bash
clamscan -r /srv/migration
```

Antivirus detection is a complementary measure and does not guarantee that a system is free of threats.

!!! tip "Security at the workstation"

    Employees should not run unknown commands, install programs without authorisation or give their credentials to services whose identity they have not verified.

## Monitoring processes and services

Monitoring makes it possible to detect anomalous behaviour, service failures and problems related to resource usage.

We can use the tools studied earlier:

| Command | Purpose |
| :--- | :--- |
| `top` | Monitor processes and resource usage. |
| `free -h` | View memory usage. |
| `df -h` | View the space available on file systems. |
| `uptime` | View uptime and system load. |
| `systemctl --failed` | Identify units that have failed. |
| `sudo ss -tulnp` | View listening sockets and services. |
| `sudo journalctl -p err` | View error events or higher severities. |

We can also identify the processes with the highest CPU usage:

```bash
ps aux --sort=-%cpu | head -n 15
```

Or view the recent logs of a specific service:

```bash
sudo journalctl -u ssh -n 20 --no-pager
```

These tools provide useful information for investigating incidents, although high usage or an unknown process does not necessarily mean there is an infection.

## Basic incident response

When an employee detects suspicious behaviour, they should report it to the department responsible for systems.

The response should be organised, avoiding actions that could make the incident worse or destroy information needed to investigate it.

```mermaid
flowchart TD
    A["Anomaly detected"] --> B["Report to the systems department"]
    B --> C["Initial assessment"]
    C --> D["Incident containment"]
    D --> E["Preservation of logs and evidence"]
    E --> F["Analysis and removal of the cause"]
    F --> G["Recovery and verification"]
    G --> H["Documentation and improvement"]
```

!!! warning "Acting on a possible compromise"

    It is not advisable to delete files, run unknown tools or immediately reinstall the system without considering the consequences.

    When a computer needs to be isolated, the procedures established by the organisation should be followed.

## Backups and recovery

Backups make it possible to recover information after a failure, an accidental deletion or a security incident.

A data protection strategy must cover both creating copies and checking that they can be restored correctly.

### The 3-2-1 rule

A common strategy is to apply the 3-2-1 rule.

<div class="grid cards" markdown>

-   :material-content-copy: **3 copies**

    ---

    Keep three copies of the information, including the original data.

-   :material-harddisk: **2 media**

    ---

    Use at least two different types of storage or media.

-   :material-cloud-upload-outline: **1 off-site copy**

    ---

    Keep at least one copy outside the main location.

</div>

It is also advisable to have isolated, disconnected or tamper-protected copies.

This is especially important against threats such as ransomware.

### Creating compressed archives with tar

The `tar` command groups files and directories into a single file.

For example, we can create a compressed copy of the `/etc` configuration directory.

```bash
sudo install -d -m 700 /var/backups/migration

sudo tar -czf /var/backups/migration/etc-$(date +%F).tar.gz /etc

sudo chmod 600 /var/backups/migration/etc-$(date +%F).tar.gz
```

| Option | Function |
| :--- | :--- |
| `-c` | Creates a new archive. |
| `-z` | Uses gzip compression. |
| `-f` | Specifies the name of the resulting file. |
| `$(date +%F)` | Adds the current date to the name. |

We can view the contents of a copy without extracting it with:

```bash
sudo tar -tzf /var/backups/migration/etc-$(date +%F).tar.gz
```

!!! warning "Sensitive information"

    The `/etc` directory may contain configuration files, keys and other sensitive data.

    Copies should be protected with suitable permissions and, where appropriate, encryption.

    A copy stored only on the same computer does not protect against the complete loss of that system.

### Synchronising files with rsync

The `rsync` command transfers and synchronises files between different locations.

In our business scenario we could use it to copy the documents in `/srv/migration/` to backup storage.

Before making the copy we should check that the destination storage is available.

```bash
mountpoint /mnt/respaldo
```

If the resource is correctly mounted, we can simulate the operation:

```bash
sudo rsync -anv /srv/migration/ /mnt/respaldo/migration/
```

Once we have reviewed the planned changes, we can make the copy:

```bash
sudo rsync -av /srv/migration/ /mnt/respaldo/migration/
```

| Option | Function |
| :--- | :--- |
| `-a` | Enables archive mode and preserves various characteristics of the elements. |
| `-v` | Shows information about the operation. |
| `-n` | Simulates the changes without carrying out the transfer. |

The trailing slash in `/srv/migration/` indicates that the contents of the directory will be copied.

!!! danger "Take care with the --delete option"

    The `--delete` option deletes from the destination any files that no longer exist in the source.

    This can be useful in certain synchronisations, but it can also propagate accidental deletions.

    For this reason, we will not use it in our basic backup example.

### Difference between synchronisation and backup

| Synchronisation | Backup |
| :--- | :--- |
| Keeps files up to date in another location. | Allows information to be recovered after a loss or incident. |
| May propagate unwanted changes. | Must provide suitable recovery mechanisms. |
| Does not necessarily keep earlier versions. | May include history and retention policies. |

A simple synchronisation can be part of a backup strategy, but does not by itself replace a complete backup policy.

### Automation with cron

Linux lets you schedule periodic tasks with tools such as `cron`.

For example, we can edit the administrator's task table with:

```bash
sudo crontab -e
```

A guideline entry would be:

```text
30 2 * * * /usr/bin/mountpoint -q /mnt/respaldo && /usr/bin/rsync -a /srv/migration/ /mnt/respaldo/migration/ >> /var/log/migration-backup.log 2>&1
```

This task is designed to run a synchronisation of the business documents every day at 02:30, provided the destination storage is mounted.

The configuration requires the cron service, the backup storage and the corresponding permissions.

!!! note "Automation and recovery"

    Scheduling a task does not guarantee that it runs correctly.

    You need to monitor the logs, detect failures and carry out regular restore tests.

## Good practices for employees

- Use individual accounts and strong passwords.
- Lock the session when leaving the workstation.
- Avoid installing applications without authorisation.
- Save business documents in the intended locations.
- Do not share credentials or private keys.
- Report any suspicious behaviour to the systems department.

## Good practices for administrators

- Apply the principle of least privilege.
- Keep software up to date.
- Limit exposed services and ports.
- Regularly review users, groups and permissions.
- Monitor the operation and logs of services.
- Keep protected backups.
- Verify recovery procedures.
- Document the changes made.

## Security during the migration

A business migration is not just about installing a new operating system.

It also requires ensuring that employees can keep carrying out their tasks, that information remains protected and that there are suitable procedures for responding to possible incidents.

```mermaid
flowchart LR
    A["Planning"] --> B["Secure configuration"]
    B --> C["Employee training"]
    C --> D["Monitoring"]
    D --> E["Maintenance"]
    E --> F["Continuous improvement"]
    F --> A
```

Security and maintenance should be understood as continuous processes that accompany the system throughout its working life.

## Reference documentation

- [Debian security](https://www.debian.org/security/)
- [OpenSSH documentation](https://www.openssh.com/)
- [ClamAV documentation](https://docs.clamav.net/)
- [rsync documentation](https://rsync.samba.org/documentation.html)
- [INCIBE - Spanish National Cybersecurity Institute](https://www.incibe.es/)
- [Debian manual pages](https://manpages.debian.org/)

[Back to Networks and security](index.md)
