# Ciberseguridad y mantenimiento del sistema

La migración hacia Linux debe acompañarse de medidas que permitan proteger los equipos, garantizar la disponibilidad de los servicios y conservar la información de la organización.

Aunque Linux proporciona mecanismos de separación de privilegios, control de acceso y gestión centralizada del software, su utilización no garantiza por sí sola la seguridad.

Es necesario mantener una administración responsable y establecer buenas prácticas tanto para los empleados como para los administradores.

## Objetivos de la seguridad de la información

En un entorno empresarial, la seguridad de la información se apoya en tres principios fundamentales.

<div class="grid cards" markdown>

-   :material-lock-outline: **Confidencialidad**

    ---

    Garantizar que únicamente las personas autorizadas puedan acceder a la información.

-   :material-shield-check: **Integridad**

    ---

    Proteger la información frente a modificaciones no autorizadas o pérdidas de consistencia.

-   :material-server-network: **Disponibilidad**

    ---

    Garantizar que los sistemas y recursos estén accesibles cuando sean necesarios.

</div>

Estos principios están relacionados con los mecanismos de usuarios, grupos y permisos estudiados en los capítulos anteriores.

## Actualización del sistema

Mantener actualizado el sistema operativo permite corregir errores y reducir la exposición a vulnerabilidades conocidas.

En Debian podemos consultar e instalar las actualizaciones disponibles mediante:

```bash
sudo apt update
sudo apt upgrade
```

También existen mecanismos para automatizar determinadas actualizaciones, como el paquete `unattended-upgrades`.

!!! note "Planificación del mantenimiento"

    En una empresa, las actualizaciones de servidores y servicios críticos deben planificarse teniendo en cuenta sus posibles efectos sobre la disponibilidad.

    Conviene realizar copias de seguridad y comprobar el funcionamiento de los servicios después de aplicar cambios importantes.

La gestión de paquetes se desarrolla con mayor profundidad en el apartado de [Software y servicios](../administracion/software-servicios.md).

## Cortafuegos y control del tráfico

Un cortafuegos permite controlar el tráfico de red mediante reglas que determinan qué comunicaciones están permitidas o denegadas.

Linux dispone de mecanismos como Netfilter y nftables para aplicar este tipo de controles.

En Debian también podemos utilizar UFW (Uncomplicated Firewall), una herramienta que facilita la configuración de reglas de cortafuegos.

### Instalación de UFW

```bash
sudo apt install ufw
```

### Políticas predeterminadas

Como punto de partida, podemos establecer una política que deniegue las conexiones entrantes no autorizadas y permita las salientes.

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
```

Posteriormente debemos permitir de forma explícita los servicios necesarios.

### Autorización de servicios

En nuestro escenario empresarial de referencia, podríamos permitir conexiones SSH procedentes de la red interna:

```bash
sudo ufw allow from 192.168.10.0/24 to any port 22 proto tcp
```

Si el equipo proporciona servicios DNS a dicha red, también podríamos permitir sus consultas:

```bash
sudo ufw allow from 192.168.10.0/24 to any port 53 proto udp
sudo ufw allow from 192.168.10.0/24 to any port 53 proto tcp
```

| Servicio | Puerto habitual | Cuándo permitirlo |
| :--- | :--- | :--- |
| SSH | TCP 22 | Administración remota autorizada. |
| DNS | UDP/TCP 53 | Cuando el equipo proporciona servicios DNS. |
| HTTP | TCP 80 | Cuando existe un servicio web que lo requiere. |
| HTTPS | TCP 443 | Cuando existe un servicio web protegido mediante TLS. |
| LDAP | TCP 389 | Cuando existe un directorio LDAP que utiliza ese puerto. |
| LDAPS | TCP 636 | Cuando existe un servicio LDAP con TLS implícito. |

No es necesario abrir todos estos puertos en todos los equipos. Cada sistema debe permitir únicamente el tráfico relacionado con los servicios que proporciona.

### Activación y comprobación

```bash
sudo ufw enable
sudo ufw status verbose
sudo ufw status numbered
```

!!! danger "Protección del acceso remoto"

    Antes de activar o modificar un cortafuegos en un equipo administrado remotamente, debemos comprobar que las reglas permiten nuestra conexión SSH.

    Una configuración incorrecta podría impedirnos continuar administrando el sistema.

    Los ejemplos anteriores deben adaptarse a las interfaces y redes realmente autorizadas.

### Comprobación de servicios expuestos

Podemos consultar los sockets y puertos en escucha mediante:

```bash
sudo ss -tulnp
```

Esta consulta permite identificar los servicios que están esperando conexiones de red.

Si detectamos un servicio innecesario, debemos valorar si es conveniente detenerlo, limitar las interfaces en las que escucha o restringir su acceso mediante el cortafuegos.

## Protección del acceso remoto mediante SSH

SSH permite administrar sistemas de forma remota mediante comunicaciones cifradas.

Sin embargo, una configuración incorrecta puede facilitar intentos de autenticación no autorizados.

### Configuración del servidor

La configuración del servidor OpenSSH se encuentra principalmente en:

```text
/etc/ssh/sshd_config
```

También pueden existir archivos adicionales en:

```text
/etc/ssh/sshd_config.d/
```

Entre las directivas que pueden utilizarse para reforzar el acceso remoto encontramos:

| Directiva | Valor orientativo | Función |
| :--- | :--- | :--- |
| `PermitRootLogin` | `no` | Impide el inicio de sesión remoto directo como root. |
| `PubkeyAuthentication` | `yes` | Permite la autenticación mediante claves públicas. |
| `PasswordAuthentication` | `no` | Deshabilita la autenticación mediante contraseña por este método. |
| `KbdInteractiveAuthentication` | `no` | Deshabilita la autenticación interactiva mediante teclado. |
| `MaxAuthTries` | `3` | Limita los intentos de autenticación por conexión. |
| `AllowUsers` | `migration` | Restringe el acceso a las cuentas expresamente indicadas. |

Estos valores constituyen un ejemplo de referencia. Deben adaptarse a los mecanismos de autenticación y políticas de cada organización.

!!! warning "Autenticación mediante claves"

    No debemos deshabilitar la autenticación mediante contraseña hasta comprobar que las claves SSH funcionan correctamente y que existe un método de acceso alternativo en caso de incidencia.

    Si la empresa utiliza autenticación multifactor mediante mecanismos interactivos, deberá conservar la configuración necesaria para su funcionamiento.

### Validación de los cambios

Antes de aplicar una modificación podemos comprobar la sintaxis de la configuración mediante:

```bash
sudo sshd -t
```

También podemos consultar la configuración efectiva:

```bash
sudo sshd -T
```

Una vez comprobada la configuración, podemos solicitar su recarga:

```bash
sudo systemctl reload ssh
```

Es recomendable mantener abierta la sesión administrativa existente y comprobar el acceso desde una segunda sesión antes de finalizar la primera.

### Protección frente a intentos repetidos

Herramientas como Fail2ban permiten supervisar determinados registros de autenticación y aplicar bloqueos temporales frente a comportamientos repetitivos que coincidan con sus reglas.

Su funcionamiento depende de la configuración de los registros y de los servicios supervisados.

En Debian, la información puede encontrarse en el journal de systemd o en archivos como `/var/log/auth.log`, si existe un servicio de registro que los genere.

## Malware y amenazas en Linux

Linux no es inmune al software malicioso.

Los mecanismos de control de acceso y los repositorios oficiales contribuyen a reducir determinados riesgos, pero los equipos pueden verse comprometidos mediante vulnerabilidades, credenciales robadas, configuraciones inseguras o aplicaciones maliciosas.

### Principales amenazas

| Amenaza | Descripción | Consecuencia posible |
| :--- | :--- | :--- |
| Troyano | Programa aparentemente legítimo que oculta un comportamiento malicioso. | Robo de información o acceso no autorizado. |
| Ransomware | Software malicioso que puede cifrar archivos o impedir el acceso a los recursos. | Pérdida de disponibilidad y extorsión. |
| Rootkit | Herramientas destinadas a ocultar actividades o accesos no autorizados. | Dificultad para detectar un sistema comprometido. |
| Spyware | Software que recopila información sin autorización. | Exposición de datos y credenciales. |
| Cryptominer malicioso | Utilización no autorizada de recursos para generar criptomonedas. | Consumo excesivo de CPU y energía. |
| Scripts y macros maliciosos | Instrucciones incluidas en archivos o programas de procedencia dudosa. | Ejecución de operaciones no autorizadas. |

### Vías habituales de entrada

Las amenazas pueden introducirse en una organización a través de:

- Descargas desde fuentes no fiables.
- Documentos o enlaces recibidos por correo electrónico.
- Credenciales débiles, reutilizadas o comprometidas.
- Servicios expuestos con vulnerabilidades sin corregir.
- Permisos excesivos sobre recursos compartidos.
- Aplicaciones o scripts ejecutados sin comprobar su procedencia.

### Prevención y detección

Para reducir estos riesgos es recomendable instalar software desde fuentes autorizadas, mantener el sistema actualizado y aplicar permisos adecuados.

En determinados entornos también pueden utilizarse herramientas antimalware, como ClamAV.

Por ejemplo, si se encuentra instalado y dispone de firmas actualizadas, podemos realizar un análisis de un directorio mediante:

```bash
clamscan -r /srv/migration
```

La detección mediante antivirus constituye una medida complementaria y no garantiza que un sistema esté libre de amenazas.

!!! tip "Seguridad en el puesto de trabajo"

    Los empleados no deben ejecutar comandos desconocidos, instalar programas sin autorización ni proporcionar sus credenciales a través de servicios cuya identidad no hayan comprobado.

## Monitorización de procesos y servicios

La monitorización permite detectar comportamientos anómalos, fallos de servicios y problemas relacionados con el consumo de recursos.

Podemos utilizar las herramientas estudiadas anteriormente:

| Comando | Finalidad |
| :--- | :--- |
| `top` | Supervisar procesos y consumo de recursos. |
| `free -h` | Consultar la utilización de la memoria. |
| `df -h` | Consultar el espacio disponible en los sistemas de archivos. |
| `uptime` | Consultar el tiempo de funcionamiento y la carga del sistema. |
| `systemctl --failed` | Identificar unidades que han presentado fallos. |
| `sudo ss -tulnp` | Consultar sockets y servicios en escucha. |
| `sudo journalctl -p err` | Consultar eventos de error o gravedad superior. |

También podemos identificar los procesos que presentan mayor consumo de CPU:

```bash
ps aux --sort=-%cpu | head -n 15
```

O consultar los registros recientes de un servicio concreto:

```bash
sudo journalctl -u ssh -n 20 --no-pager
```

Estas herramientas proporcionan información útil para investigar incidencias, aunque un consumo elevado o un proceso desconocido no implican necesariamente que exista una infección.

## Respuesta básica ante incidencias

Cuando un empleado detecta un comportamiento sospechoso, debe comunicarlo al departamento responsable de sistemas.

La respuesta debe realizarse de manera organizada, evitando actuaciones que puedan agravar el incidente o destruir información necesaria para investigarlo.

```mermaid
flowchart TD
    A["Detección de una anomalía"] --> B["Comunicación al departamento de sistemas"]
    B --> C["Evaluación inicial"]
    C --> D["Contención del incidente"]
    D --> E["Conservación de registros y evidencias"]
    E --> F["Análisis y eliminación de la causa"]
    F --> G["Recuperación y verificación"]
    G --> H["Documentación y mejora"]
```

!!! warning "Actuación ante un posible compromiso"

    No es recomendable borrar archivos, ejecutar herramientas desconocidas o reinstalar inmediatamente el sistema sin valorar las consecuencias.

    Cuando sea necesario aislar un equipo, debe actuarse siguiendo los procedimientos establecidos por la organización.

## Copias de seguridad y recuperación

Las copias de seguridad permiten recuperar información después de un fallo, una eliminación accidental o un incidente de seguridad.

Una estrategia de protección de datos debe contemplar tanto la creación de copias como la comprobación de que estas pueden restaurarse correctamente.

### Regla 3-2-1

Una estrategia habitual consiste en aplicar la regla 3-2-1.

<div class="grid cards" markdown>

-   :material-content-copy: **3 copias**

    ---

    Mantener tres copias de la información, incluyendo los datos originales.

-   :material-harddisk: **2 soportes**

    ---

    Utilizar al menos dos tipos de almacenamiento o soportes diferentes.

-   :material-cloud-upload-outline: **1 copia externa**

    ---

    Conservar al menos una copia fuera de la ubicación principal.

</div>

También es recomendable disponer de copias aisladas, desconectadas o protegidas frente a modificaciones no autorizadas.

Esto resulta especialmente importante ante amenazas como el ransomware.

### Creación de archivos comprimidos mediante tar

El comando `tar` permite agrupar archivos y directorios en un único archivo.

Por ejemplo, podemos crear una copia comprimida del directorio de configuración `/etc`.

```bash
sudo install -d -m 700 /var/backups/migration

sudo tar -czf /var/backups/migration/etc-$(date +%F).tar.gz /etc

sudo chmod 600 /var/backups/migration/etc-$(date +%F).tar.gz
```

| Opción | Función |
| :--- | :--- |
| `-c` | Crea un nuevo archivo. |
| `-z` | Utiliza compresión gzip. |
| `-f` | Especifica el nombre del archivo resultante. |
| `$(date +%F)` | Incorpora la fecha actual al nombre. |

Podemos consultar el contenido de una copia sin extraerla mediante:

```bash
sudo tar -tzf /var/backups/migration/etc-$(date +%F).tar.gz
```

!!! warning "Información sensible"

    El directorio `/etc` puede contener archivos de configuración, claves y otros datos sensibles.

    Las copias deben protegerse mediante permisos adecuados y, cuando corresponda, mediante cifrado.

    Una copia almacenada únicamente en el mismo equipo no protege frente a la pérdida completa de dicho sistema.

### Sincronización de archivos mediante rsync

El comando `rsync` permite transferir y sincronizar archivos entre diferentes ubicaciones.

En nuestro escenario empresarial podríamos utilizarlo para copiar los documentos de `/srv/migration/` hacia un almacenamiento de respaldo.

Antes de realizar la copia debemos comprobar que el almacenamiento de destino está disponible.

```bash
mountpoint /mnt/respaldo
```

Si el recurso se encuentra correctamente montado, podemos simular la operación:

```bash
sudo rsync -anv /srv/migration/ /mnt/respaldo/migration/
```

Una vez revisados los cambios previstos, podemos realizar la copia:

```bash
sudo rsync -av /srv/migration/ /mnt/respaldo/migration/
```

| Opción | Función |
| :--- | :--- |
| `-a` | Activa el modo archivo y conserva diferentes características de los elementos. |
| `-v` | Muestra información sobre la operación. |
| `-n` | Simula los cambios sin realizar la transferencia. |

La barra final de `/srv/migration/` indica que se copiará el contenido del directorio.

!!! danger "Precaución con la opción --delete"

    La opción `--delete` permite eliminar del destino los archivos que ya no existen en el origen.

    Esto puede resultar útil en determinadas sincronizaciones, pero también puede propagar eliminaciones accidentales.

    Por este motivo, no la utilizaremos en nuestro ejemplo básico de respaldo.

### Diferencia entre sincronización y copia de seguridad

| Sincronización | Copia de seguridad |
| :--- | :--- |
| Mantiene actualizados los archivos en otra ubicación. | Permite recuperar información después de una pérdida o incidencia. |
| Puede propagar modificaciones no deseadas. | Debe proporcionar mecanismos de recuperación adecuados. |
| No conserva necesariamente versiones anteriores. | Puede incorporar históricos y políticas de retención. |

Una sincronización sencilla puede formar parte de una estrategia de respaldo, pero no sustituye por sí sola una política completa de copias de seguridad.

### Automatización mediante cron

Linux permite programar tareas periódicas mediante herramientas como `cron`.

Por ejemplo, podemos editar la tabla de tareas del administrador mediante:

```bash
sudo crontab -e
```

Una entrada orientativa sería:

```text
30 2 * * * /usr/bin/mountpoint -q /mnt/respaldo && /usr/bin/rsync -a /srv/migration/ /mnt/respaldo/migration/ >> /var/log/migration-backup.log 2>&1
```

Esta tarea está planteada para ejecutar diariamente a las 02:30 una sincronización de los documentos empresariales, siempre que el almacenamiento de destino se encuentre montado.

La configuración requiere disponer del servicio cron, del almacenamiento de respaldo y de los permisos correspondientes.

!!! note "Automatización y recuperación"

    Programar una tarea no garantiza que se ejecute correctamente.

    Es necesario supervisar los registros, detectar fallos y realizar pruebas periódicas de restauración.

## Buenas prácticas para los empleados

- Utilizar cuentas individuales y contraseñas seguras.
- Bloquear la sesión al abandonar el puesto de trabajo.
- Evitar instalar aplicaciones sin autorización.
- Guardar los documentos empresariales en las ubicaciones previstas.
- No compartir credenciales ni claves privadas.
- Comunicar cualquier comportamiento sospechoso al departamento de sistemas.

## Buenas prácticas para los administradores

- Aplicar el principio de mínimo privilegio.
- Mantener actualizado el software.
- Limitar los servicios y puertos expuestos.
- Revisar periódicamente usuarios, grupos y permisos.
- Supervisar el funcionamiento y los registros de los servicios.
- Mantener copias de seguridad protegidas.
- Verificar los procedimientos de recuperación.
- Documentar los cambios realizados.

## Seguridad durante la migración

Una migración empresarial no consiste únicamente en instalar un nuevo sistema operativo.

También requiere garantizar que los empleados puedan continuar realizando sus tareas, que la información permanezca protegida y que existan procedimientos adecuados para responder ante posibles incidencias.

```mermaid
flowchart LR
    A["Planificación"] --> B["Configuración segura"]
    B --> C["Formación de empleados"]
    C --> D["Supervisión"]
    D --> E["Mantenimiento"]
    E --> F["Mejora continua"]
    F --> A
```

La seguridad y el mantenimiento deben entenderse como procesos continuos que acompañan al sistema durante toda su vida útil.

## Documentación de consulta

- [Seguridad en Debian](https://www.debian.org/security/)
- [Documentación de OpenSSH](https://www.openssh.com/)
- [Documentación de ClamAV](https://docs.clamav.net/)
- [Documentación de rsync](https://rsync.samba.org/documentation.html)
- [INCIBE - Instituto Nacional de Ciberseguridad](https://www.incibe.es/)
- [Manuales de Debian](https://manpages.debian.org/)

[Volver a Redes y seguridad](index.md)