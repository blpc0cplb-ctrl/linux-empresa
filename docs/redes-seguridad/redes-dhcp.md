# Redes y DHCP

En una empresa, los equipos necesitan disponer de una configuración de red adecuada para comunicarse entre sí, acceder a Internet y utilizar los servicios corporativos.

Linux proporciona diferentes herramientas para consultar esta configuración, diagnosticar problemas de conectividad y administrar servicios de red.

## Conceptos básicos de configuración de red

Para que un equipo pueda comunicarse correctamente en una red IPv4, debe disponer de determinados parámetros.

| Parámetro | Función | Ejemplo |
| :--- | :--- | :--- |
| Dirección IP | Identifica una interfaz dentro de la red. | `192.168.10.20` |
| Máscara de subred | Permite determinar qué parte de la dirección identifica la red. | `255.255.255.0` |
| Prefijo CIDR | Representación de la longitud del prefijo de red. | `/24` |
| Puerta de enlace | Permite acceder a otras redes cuando es necesario. | `192.168.10.1` |
| Servidor DNS | Permite resolver nombres de dominio. | `192.168.10.2` |

Estos parámetros pueden configurarse manualmente o recibirse automáticamente mediante DHCP.

## Consulta de la configuración de red

### Interfaces y direcciones IP

Mediante el comando `ip` podemos consultar las interfaces disponibles y sus direcciones.

```bash
ip a
```

También podemos obtener una representación más resumida:

```bash
ip -br address
```

Entre las interfaces habituales podemos encontrar:

| Interfaz | Función |
| :--- | :--- |
| `lo` | Interfaz de bucle local (loopback). |
| `enp0s3` | Ejemplo de interfaz Ethernet. |
| `enp0s8` | Ejemplo de una segunda interfaz Ethernet. |
| `wlp2s0` | Ejemplo de interfaz inalámbrica. |

Los nombres concretos dependen del hardware, la virtualización y la configuración del sistema.

### Consulta de las rutas

La tabla de rutas permite conocer cómo decide el sistema por qué interfaz y hacia qué destino debe enviar los paquetes.

```bash
ip route
```

Para consultar específicamente la ruta predeterminada:

```bash
ip route show default
```

Un resultado orientativo podría ser:

```text
default via 192.168.10.1 dev enp0s3
```

Esta entrada indica que el tráfico que no coincide con una ruta más específica se enviará hacia la puerta de enlace indicada.

### Consulta de la configuración DNS

Podemos consultar la configuración del resolvedor mediante:

```bash
cat /etc/resolv.conf
```

Si el equipo utiliza NetworkManager, también podemos obtener información mediante:

```bash
nmcli device show
```

En los sistemas que utilizan `systemd-resolved`, podemos consultar su estado mediante:

```bash
resolvectl status
```

!!! note "Gestión de la configuración DNS"

    La configuración de `/etc/resolv.conf` puede estar gestionada automáticamente por NetworkManager, systemd-resolved u otros mecanismos.

    Por ello, no siempre es recomendable modificar directamente este archivo.

## Diagnóstico de conectividad

### Comprobación mediante ping

El comando `ping` permite comprobar si un destino responde a mensajes ICMP Echo.

```bash
ping -c 4 192.168.10.2
```

La opción `-c 4` limita la prueba a cuatro solicitudes.

También podemos realizar una consulta utilizando un nombre de dominio:

```bash
ping -c 4 debian.org
```

Esta segunda prueba permite comprobar adicionalmente si el sistema es capaz de resolver el nombre indicado.

!!! info "Limitaciones de ping"

    Un equipo puede estar operativo y no responder a ping debido a las reglas de su cortafuegos.

    Por tanto, la ausencia de respuesta no demuestra necesariamente que el destino esté apagado o que no exista conectividad.

### Consulta de puertos y conexiones

El comando `ss` permite consultar sockets y conexiones de red.

```bash
sudo ss -tulnp
```

| Opción | Función |
| :--- | :--- |
| `-t` | Muestra sockets TCP. |
| `-u` | Muestra sockets UDP. |
| `-l` | Muestra sockets que están escuchando o esperando tráfico. |
| `-n` | Muestra valores numéricos sin resolver nombres. |
| `-p` | Muestra información sobre los procesos asociados cuando está disponible. |

Esta herramienta resulta útil para comprobar si un servicio de red está utilizando los puertos esperados.

### Otras herramientas de diagnóstico

| Comando | Finalidad |
| :--- | :--- |
| `nslookup debian.org` | Consultar la resolución DNS de un nombre. |
| `dig debian.org` | Realizar consultas DNS detalladas. |
| `traceroute -n 8.8.8.8` | Examinar los saltos hacia un destino. |
| `ip link` | Consultar las interfaces y su estado. |
| `ip route` | Consultar la tabla de rutas. |

Algunas de estas herramientas pueden requerir la instalación de paquetes adicionales, como `dnsutils` o `traceroute`.

### Procedimiento básico de diagnóstico

Ante un problema de conectividad, es conveniente realizar las comprobaciones de forma ordenada.

```mermaid
flowchart TD
    A["Problema de conectividad"] --> B["Comprobar interfaz de red"]
    B --> C["Consultar direccionamiento IP"]
    C --> D["Revisar tabla de rutas"]
    D --> E["Comprobar conectividad por IP"]
    E --> F["Comprobar resolución DNS"]
    F --> G["Revisar servicio y cortafuegos"]
```

Este procedimiento permite identificar progresivamente si la incidencia está relacionada con la configuración del equipo, el direccionamiento, la resolución de nombres o el servicio de destino.

## Configuración de interfaces en Debian

En instalaciones de Debian con entorno de escritorio es habitual utilizar NetworkManager para gestionar las conexiones de red.

La configuración puede realizarse desde las herramientas gráficas del escritorio o mediante el comando `nmcli`.

### Consulta de las conexiones

```bash
nmcli device status
nmcli connection show
```

Estos comandos permiten identificar las interfaces y los perfiles de conexión configurados.

### Escenario de referencia con dos interfaces

Para realizar pruebas de servicios de red en VirtualBox podemos utilizar dos adaptadores diferenciados.

```mermaid
flowchart TD
    A["Servidor Debian"]
    A --> B["Adaptador 1 - NAT"]
    A --> C["Adaptador 2 - Red interna"]
    B --> D["Acceso a Internet"]
    C --> E["Red 192.168.10.0/24"]
    E --> F["Cliente Debian"]
    E --> G["Otros clientes de laboratorio"]
```

| Adaptador | Configuración | Finalidad |
| :--- | :--- | :--- |
| Adaptador 1 | NAT y configuración automática | Acceso a Internet y repositorios. |
| Adaptador 2 | Red interna y dirección IP estática | Comunicación con los clientes del laboratorio. |

### Configuración de una dirección estática

Suponiendo que exista un perfil de NetworkManager llamado `red-interna`, podemos asignarle una dirección estática.

```bash
sudo nmcli connection modify "red-interna" \
  ipv4.method manual \
  ipv4.addresses 192.168.10.2/24 \
  ipv4.gateway "" \
  ipv4.never-default yes
```

Posteriormente podemos activar la conexión:

```bash
sudo nmcli connection up "red-interna"
```

En este escenario no configuramos una puerta de enlace en la interfaz interna, puesto que la salida a Internet se realiza mediante el adaptador NAT.

!!! warning "Configuración de interfaces"

    Antes de modificar una conexión, debemos comprobar su nombre y la interfaz asociada.

    Estos comandos son ejemplos de referencia y deben adaptarse a la configuración real del equipo.

    No se deben modificar conexiones de acceso remoto sin prever cómo recuperar la conectividad.

!!! info "Diferencias entre distribuciones"

    Ubuntu utiliza habitualmente Netplan para gestionar determinadas configuraciones de red.

    Debian puede utilizar NetworkManager, ifupdown, systemd-networkd u otras alternativas, dependiendo de su instalación.

    No existe un único procedimiento de configuración aplicable a todas las distribuciones Linux.

## El protocolo DHCP

DHCP (Dynamic Host Configuration Protocol) permite proporcionar automáticamente direcciones IP y otros parámetros de red a los dispositivos cliente.

Su utilización facilita la administración centralizada de equipos y reduce los errores derivados de la configuración manual.

### Componentes principales

| Componente | Función |
| :--- | :--- |
| Cliente DHCP | Solicita una configuración de red. |
| Servidor DHCP | Gestiona y proporciona los parámetros de configuración. |
| Pool de direcciones | Conjunto de direcciones disponibles para asignación dinámica. |
| Concesión (lease) | Periodo durante el cual el cliente puede utilizar la dirección asignada. |
| Reserva | Asociación de una dirección determinada con un identificador de cliente, como su dirección MAC. |

### Funcionamiento del proceso DORA

Durante una asignación inicial de dirección IPv4, el cliente y el servidor intercambian habitualmente cuatro mensajes principales.

```mermaid
sequenceDiagram
    participant C as Cliente DHCP
    participant S as Servidor DHCP

    C->>S: DHCPDISCOVER
    S->>C: DHCPOFFER
    C->>S: DHCPREQUEST
    S->>C: DHCPACK
```

| Mensaje | Función |
| :--- | :--- |
| DHCPDISCOVER | El cliente busca servidores DHCP disponibles. |
| DHCPOFFER | El servidor propone una dirección y parámetros de red. |
| DHCPREQUEST | El cliente solicita formalmente la configuración ofrecida. |
| DHCPACK | El servidor confirma la concesión. |

DHCP para IPv4 utiliza habitualmente el puerto UDP 67 en el servidor y el puerto UDP 68 en el cliente.

La comunicación inicial puede utilizar mensajes de difusión (broadcast), ya que el cliente todavía no dispone de una configuración IP válida.

### Duración y renovación de las concesiones

Las direcciones asignadas dinámicamente tienen un tiempo de concesión.

Antes de que dicho periodo finalice, el cliente intenta renovar su configuración.

Por defecto, los tiempos de renovación suelen situarse en los siguientes porcentajes:

| Momento | Tiempo habitual | Función |
| :--- | :---: | :--- |
| Asignación | 0 % | Comienza la concesión. |
| T1 | 50 % | El cliente intenta renovar con el servidor que concedió la dirección. |
| T2 | 87,5 % | Si no ha conseguido renovar, intenta contactar con cualquier servidor DHCP disponible. |
| Expiración | 100 % | Si no ha renovado, debe dejar de utilizar la dirección. |

```mermaid
flowchart LR
    A["Asignación 0 %"] --> B["T1 - 50 %"]
    B --> C["T2 - 87,5 %"]
    C --> D["Expiración - 100 %"]
```

Estos tiempos pueden modificarse mediante la configuración correspondiente.

La desconexión de un equipo no implica necesariamente que su dirección quede disponible de forma inmediata. El servidor puede conservar la concesión hasta que expire o sea liberada.

### Parámetros proporcionados por DHCP

| Parámetro | Función |
| :--- | :--- |
| Dirección IP | Identifica al cliente dentro de la red. |
| Máscara de subred | Permite identificar la red a la que pertenece. |
| Puerta de enlace | Facilita el acceso a otras redes. |
| Servidores DNS | Permiten resolver nombres de dominio. |
| Tiempo de concesión | Establece la duración de la asignación. |
| Nombre de dominio | Proporciona información del dominio de búsqueda. |

Los parámetros necesarios dependen de las características de la red.

Por ejemplo, una red interna completamente aislada puede funcionar sin proporcionar una puerta de enlace predeterminada a sus clientes.

### Reservas y agentes de retransmisión

Las reservas DHCP permiten proporcionar una dirección determinada a un dispositivo identificado, por ejemplo, mediante su dirección MAC.

Son útiles para impresoras, equipos o dispositivos que necesitan mantener un direccionamiento previsible.

En redes con varias subredes o VLAN, puede utilizarse un agente DHCP Relay para reenviar las peticiones de los clientes hacia un servidor situado en otra red.

```mermaid
flowchart LR
    A["Clientes de una subred"] --> B["DHCP Relay"]
    B --> C["Servidor DHCP centralizado"]
    D["Clientes de otra subred"] --> E["DHCP Relay"]
    E --> C
```

De esta forma, una organización puede centralizar la administración de direcciones sin instalar necesariamente un servidor DHCP en cada subred.

## Ejemplo de configuración de un servidor DHCP

Para comprender el funcionamiento del servicio, utilizaremos el siguiente escenario de referencia.

| Elemento | Configuración propuesta |
| :--- | :--- |
| Red interna | `192.168.10.0/24` |
| Servidor DHCP | `192.168.10.2` |
| Rango dinámico | `192.168.10.11` a `192.168.10.45` |
| Máscara | `255.255.255.0` |
| Tiempo de concesión | 600 segundos |
| Tiempo máximo de concesión | 7200 segundos |

### ISC DHCP y Kea

Tradicionalmente, numerosas distribuciones Linux han utilizado ISC DHCP Server (`isc-dhcp-server`) para proporcionar este servicio.

Aunque continúa disponible en Debian 13, ISC DHCP es una solución cuyo desarrollo principal ha finalizado.

Para nuevas implantaciones se recomienda considerar alternativas mantenidas, como Kea DHCP.

!!! note "Ejemplo de referencia"

    Conservaremos el ejemplo de ISC DHCP por su utilidad didáctica y su presencia en instalaciones existentes.

    En una nueva infraestructura empresarial conviene evaluar soluciones mantenidas y sus correspondientes requisitos de seguridad.

### Instalación del servidor tradicional

```bash
sudo apt update
sudo apt install isc-dhcp-server
```

Su archivo principal de configuración se encuentra habitualmente en:

```text
/etc/dhcp/dhcpd.conf
```

Un ejemplo simplificado de configuración para nuestra red interna sería:

```text
default-lease-time 600;
max-lease-time 7200;

subnet 192.168.10.0 netmask 255.255.255.0 {
    range 192.168.10.11 192.168.10.45;
    option subnet-mask 255.255.255.0;
}
```

Este ejemplo permite asignar direcciones dentro del rango indicado.

Al tratarse de una red interna aislada, no anunciamos una puerta de enlace ni un servidor DNS que todavía no haya sido configurado.

Si la infraestructura dispone de estos servicios, podrían incorporarse las opciones correspondientes.

### Selección de la interfaz

Cuando el servidor dispone de varias interfaces de red, debemos limitar el servicio DHCP a la interfaz de la red interna.

En ISC DHCP Server, esta selección se realiza habitualmente mediante el archivo:

```text
/etc/default/isc-dhcp-server
```

Ejemplo:

```bash
INTERFACESv4="enp0s8"
```

El nombre de la interfaz debe coincidir con el existente en el servidor.

!!! danger "Servidores DHCP no autorizados"

    Nunca debemos activar un servidor DHCP de laboratorio sobre una red corporativa o física sin autorización.

    La presencia de servidores DHCP no coordinados puede provocar configuraciones incorrectas, conflictos e interrupciones en la conectividad de otros equipos.

### Validación y comprobación del servicio

Antes de reiniciar el servicio, podemos comprobar la sintaxis de su configuración.

```bash
sudo dhcpd -t -cf /etc/dhcp/dhcpd.conf
```

Si no se detectan errores, podemos reiniciar el servicio:

```bash
sudo systemctl restart isc-dhcp-server
```

Posteriormente consultaremos su estado y los últimos registros:

```bash
sudo systemctl status isc-dhcp-server
sudo journalctl -u isc-dhcp-server -n 15 --no-pager
```

También podemos examinar las concesiones registradas:

```bash
sudo tail -n 25 /var/lib/dhcp/dhcpd.leases
```

El archivo de concesiones contiene información sobre las direcciones asignadas y su estado. Puede conservar registros históricos, por lo que su contenido debe interpretarse teniendo en cuenta las fechas y estados de cada concesión.

Desde un equipo cliente configurado para obtener automáticamente su dirección, podemos comprobar los parámetros recibidos mediante:

```bash
ip -br address
ip route
```

## Acceso remoto mediante SSH

SSH (Secure Shell) es un protocolo que permite establecer conexiones remotas cifradas entre equipos.

En una organización facilita la administración de sistemas sin necesidad de acceder físicamente a cada ordenador.

```mermaid
flowchart LR
    A["Equipo administrador"] <-->|"Conexión SSH cifrada"| B["Servidor Linux"]
```

### Conexión a un equipo remoto

```bash
ssh usuario@192.168.10.2
```

Para que la conexión funcione, el equipo remoto debe disponer de un servidor SSH activo y permitir el acceso correspondiente.

En Debian puede instalarse mediante el paquete `openssh-server`.

!!! warning "Identidad del servidor"

    En la primera conexión debemos comprobar que la huella de la clave del servidor corresponde realmente al equipo remoto.

    No debemos aceptar automáticamente una identidad desconocida o modificada.

### Autenticación mediante claves

SSH permite utilizar pares de claves para la autenticación.

```bash
ssh-keygen -t ed25519
ssh-copy-id usuario@192.168.10.2
```

| Elemento | Función |
| :--- | :--- |
| Clave pública | Se instala en los equipos remotos autorizados. |
| Clave privada | Permanece protegida en el equipo del usuario. |

Es recomendable proteger la clave privada mediante una frase de contraseña y evitar compartirla con otros usuarios.

### Transferencia de archivos

Mediante `scp` podemos copiar archivos utilizando una conexión protegida por SSH.

```bash
scp informe.md usuario@192.168.10.2:/home/usuario/
```

Esta operación permite transferir el documento al directorio indicado del equipo remoto.

## Recursos compartidos en red

En una empresa es habitual que diferentes empleados necesiten acceder a documentos almacenados en servidores de archivos.

Linux puede utilizar diferentes protocolos para acceder a estos recursos.

| Protocolo | Aplicación habitual |
| :--- | :--- |
| SMB/CIFS | Recursos compartidos entre Windows y Linux. |
| NFS | Recursos compartidos principalmente entre sistemas Unix y Linux. |
| SFTP | Transferencia de archivos mediante SSH. |

### Acceso a recursos SMB mediante Samba

Para consultar y montar recursos compartidos SMB desde Debian podemos utilizar:

```bash
sudo apt install cifs-utils smbclient
```

Consultamos los recursos compartidos disponibles:

```bash
smbclient -L //192.168.10.2 -U usuario
```

También podemos montar temporalmente un recurso dentro del sistema de archivos local.

```bash
sudo mkdir -p /mnt/compartido
sudo mount -t cifs //192.168.10.2/documentos \
  /mnt/compartido -o username=usuario
```

Este ejemplo requiere que el recurso `documentos` exista en el servidor y que el usuario disponga de los permisos correspondientes.

Una vez finalizado el trabajo, podemos desmontar el recurso:

```bash
sudo umount /mnt/compartido
```

!!! info "Acceso desde el entorno gráfico"

    Muchos gestores de archivos permiten acceder a recursos compartidos mediante una dirección como `smb://servidor/documentos`.

    Esta posibilidad facilita la adaptación de los empleados acostumbrados a las carpetas de red de Windows.

### Acceso mediante NFS

NFS (Network File System) permite acceder a directorios exportados por otros sistemas a través de la red.

En Debian, el soporte cliente puede instalarse mediante:

```bash
sudo apt install nfs-common
```

Un ejemplo de montaje temporal sería:

```bash
sudo mkdir -p /mnt/nfs
sudo mount -t nfs 192.168.10.2:/srv/compartido /mnt/nfs
```

El servidor debe disponer de una exportación NFS configurada y autorizar el acceso del cliente.

Para finalizar el acceso:

```bash
sudo umount /mnt/nfs
```

## Equivalencias entre Windows y Linux

| Operación | Windows | Linux |
| :--- | :--- | :--- |
| Consultar configuración IP | `ipconfig /all` | `ip a` y `nmcli device show` |
| Consultar rutas | `route print` | `ip route` |
| Comprobar conectividad | `ping` | `ping` |
| Examinar saltos de red | `tracert` | `traceroute` |
| Consultar puertos | `netstat` | `ss` |
| Consultar DNS | `nslookup` | `nslookup` y `dig` |
| Acceder a carpetas compartidas | Explorador de archivos | Gestor de archivos o montaje SMB |
| Acceder mediante SSH | Cliente OpenSSH | `ssh` |

## Buenas prácticas empresariales

- Mantener un direccionamiento IP organizado y documentado.
- Utilizar DHCP para facilitar la configuración de los puestos de trabajo.
- Reservar las direcciones necesarias para los servicios de infraestructura.
- Evitar servidores DHCP no autorizados.
- Comprobar la conectividad antes de modificar servicios.
- Proteger el acceso remoto y las credenciales.
- Asignar los permisos necesarios sobre los recursos compartidos.
- Realizar las pruebas en entornos aislados antes de aplicar cambios en producción.

## Documentación de consulta

- [Configuración de red en Debian](https://wiki.debian.org/NetworkConfiguration)
- [NetworkManager en Debian](https://wiki.debian.org/NetworkManager)
- [RFC 2131 - Dynamic Host Configuration Protocol](https://datatracker.ietf.org/doc/html/rfc2131)
- [RFC 2132 - DHCP Options](https://datatracker.ietf.org/doc/html/rfc2132)
- [Documentación de Kea DHCP](https://kea.readthedocs.io/)
- [OpenSSH](https://www.openssh.com/)
- [Samba](https://www.samba.org/)

[Continuar con DNS y resolución de nombres](dns.md)