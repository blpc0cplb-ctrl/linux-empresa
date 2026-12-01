# Redes y DHCP

Antes de configurar servicios de red en una organización o durante una migración desde Windows a Linux, es imprescindible comprobar cómo están nombradas las interfaces, qué direcciones IP tienen asignadas, cómo se resuelven los nombres y si existe conectividad hacia los destinos esperados.

## Comprobación básica de red, IP y DNS

Desde la terminal podemos inspeccionar las interfaces activas, la tabla de rutas, la resolución DNS y la respuesta de otros equipos en la red.

```bash
# Mostrar interfaces y direcciones IP asignadas
ip a

# Ver la ruta por defecto (puerta de enlace)
ip route

# Comprobar conectividad básica
ping -c 4 192.168.10.1
```

Para ampliar el diagnóstico cuando falla la comunicación o la resolución de nombres en la red corporativa, conviene revisar también la resolución DNS, los puertos en escucha y la ruta hacia el destino:

```bash
# Consultar resolución DNS de un dominio o comprobar el estado del resolvedor
nslookup debian.org
resolvectl status

# Listar sockets y puertos abiertos o a la escucha (TCP/UDP)
ss -tulnp

# Trazar los saltos intermedios hasta un destino externo
traceroute -n 8.8.8.8
```

| Herramienta / Comando | Qué permite comprobar | Ejemplo de uso |
| :--- | :--- | :--- |
| `ip a` / `ip route` | Direcciones IP, estado de interfaces y puerta de enlace | `ip route show default` |
| `ping` | Alcance IP, latencia (RTT) y pérdida de paquetes ICMP | `ping -c 4 192.168.10.2` |
| `ss -tulnp` | Servicios escuchando en puertos TCP/UDP y su proceso | `ss -tulnp \| grep 67` |
| `nslookup` / `dig` | Traducción de nombres de dominio a direcciones IP (DNS) | `nslookup servidor.empresa.local` |

## Funcionamiento del protocolo DHCP en redes modernas

El protocolo **DHCP** (*Dynamic Host Configuration Protocol*) permite asignar automáticamente direcciones IP y otros parámetros de configuración TCP/IP a los equipos cliente, evitando configuraciones manuales repetitivas y reduciendo errores de duplicidad de IP o de escritura en redes de tamaño medio y grande[cite: 16].

### Ciclo de concesión (DORA) y tiempos de alquiler

Cuando un cliente se conecta a la red y solicita configuración automática, negocia con el servidor DHCP mediante cuatro mensajes principales (ciclo **DORA**) sobre los puertos UDP `67` (servidor) y `68` (cliente)[cite: 16]:

1. **DHCPDISCOVER:** El cliente emite un mensaje de difusión (*broadcast*) buscando servidores DHCP disponibles en la red cuando aún no tiene dirección IP asignada[cite: 16].
2. **DHCPOFFER:** El servidor DHCP responde proponiendo una dirección IP disponible del ámbito y los parámetros de red asociados[cite: 16].
3. **DHCPREQUEST:** El cliente solicita formalmente la dirección ofrecida (indicando qué oferta acepta si recibió más de una)[cite: 16].
4. **DHCPACK:** El servidor confirma la asignación, registra la concesión y entrega los parámetros definitivos para que el cliente configure su interfaz[cite: 16].

La asignación no es indefinida, sino que está sujeta a un **tiempo de concesión** (*lease time*)[cite: 16], junto con los intervalos de renovación (*renewal time*, habitualmente al 50 % del tiempo de concesión) y reconexión (*rebinding time*, en torno al 87,5 %)[cite: 17]. Si el equipo se desconecta o no renueva a tiempo, la dirección vuelve a quedar disponible en el rango (*pool*) para otros dispositivos.

### Parámetros obligatorios, opcionales, reservas y DHCP Relay

Además de la dirección IP y la máscara de subred, el servidor puede entregar mediante opciones DHCP (como las definidas en la RFC 2132) otros datos de red[cite: 16, 17]:

| Tipo de parámetro | Ejemplos habituales | Función en la red |
| :--- | :--- | :--- |
| **Habituales / obligatorios en la concesión** | Dirección IP, máscara de subred, puerta de enlace (*router*), tiempo de concesión (*lease time*) | Permiten que el host se comunique dentro de su subred y salga hacia otras redes[cite: 16, 17] |
| **Opcionales (opciones DHCP)** | Servidores DNS, nombre de dominio DNS, dirección de *broadcast*, servidores SMTP/WINS, MTU | Completan la configuración de red y servicios de la organización según el escenario[cite: 16, 17] |

En redes corporativas o educativas también se emplean:

* **Reservas (asignación fija por MAC):** Asocian una dirección IP concreta a la dirección física (`MAC`) de un equipo (por ejemplo, una impresora de red, un servidor o un puesto concreto) para que conserve siempre la misma IP gestionada centralmente.
* **Agentes de retransmisión (*DHCP Relay*):** Como los mensajes iniciales de difusión (`DHCPDISCOVER`) no atraviesan normalmente los *routers* entre distintas subredes o VLANs, un agente *DHCP Relay* reenvía las peticiones hacia un servidor DHCP centralizado situado en otra red, evitando tener que desplegar un servidor independiente en cada subred[cite: 16].

## Configuración del servidor DHCP y Netplan

En una red interna de pruebas (por ejemplo, `192.168.10.0/24`), el servidor suele tener una IP estática definida dentro del rango de la red y entrega direcciones dinámicas dentro de un margen reservado para clientes.

```text
# Ejemplo orientativo de ámbito en /etc/dhcp/dhcpd.conf
subnet 192.168.10.0 netmask 255.255.255.0 {
  range 192.168.10.11 192.168.10.45;
  option routers 192.168.10.1;
  option subnet-mask 255.255.255.0;
}
```

Cuando se configura una interfaz estática en Ubuntu mediante **Netplan** (por ejemplo, en `/etc/netplan/00-installer-config.yaml`), es conveniente realizar primero una copia de seguridad del archivo y respetar estrictamente la indentación con espacios (nunca tabuladores) antes de aplicar los cambios[cite: 18]:

```bash
# Hacer copia de seguridad antes de editar la configuración de Netplan
sudo cp /etc/netplan/00-installer-config.yaml /etc/netplan/00-installer-config.yaml.copia

# Aplicar la configuración tras editar el archivo
sudo netplan apply
```

```yaml
# Ejemplo de configuración en Netplan con interfaz dinámica y otra estática
network:
  version: 2
  ethernets:
    enp0s3:
      dhcp4: true
    enp0s8:
      addresses:
        - 192.168.10.2/24
      routes:
        - to: default
          via: 192.168.10.1
      nameservers:
        addresses: [127.0.0.1, 8.8.8.8]
```

!!! warning "Control de la interfaz de escucha"
    Si el equipo tiene más de una interfaz de red, asegúrate de indicar en la configuración del servicio DHCP la interfaz de la red interna para no interferir con otras redes.

## Verificación del servicio

Tras guardar la configuración y reiniciar el servicio, conviene comprobar que el demonio sigue activo y no registra errores:

```bash
sudo systemctl status isc-dhcp-server
sudo journalctl -u isc-dhcp-server -n 15 --no-pager
```

También puedes revisar las concesiones activas registradas por el servidor para confirmar qué equipos han obtenido dirección y durante cuánto tiempo:

```bash
# Ver las últimas concesiones registradas por el servidor DHCP
sudo tail -n 25 /var/lib/dhcp/dhcpd.leases
```

## Recursos compartidos y acceso remoto

En un entorno de empresa con equipos Linux y servidores internos, es habitual combinar la conectividad de red con el acceso remoto seguro y el intercambio de archivos compartidos.

### Acceso remoto y transferencia segura (SSH)

El protocolo **SSH** (*Secure Shell*) permite administrar equipos Linux de forma remota y cifrada a través de la red, así como copiar archivos entre máquinas sin exponer credenciales en texto plano:

```bash
# Conectarse por SSH a un servidor o equipo de la red
ssh usuario@192.168.10.2

# Generar un par de claves SSH y copiar la clave pública al equipo remoto
ssh-keygen -t ed25519
ssh-copy-id usuario@192.168.10.2

# Copiar un archivo de documentación o configuración hacia el equipo remoto
scp informe.md usuario@192.168.10.2:/home/usuario/
```

### Recursos compartidos en red (Samba / CIFS y NFS)

Para acceder a carpetas compartidas en la red local desde un equipo Linux, el método habitual depende del tipo de servidor de archivos:

* **Carpetas compartidas SMB/CIFS (Samba o servidores Windows):** permiten montar recursos compartidos de red en el sistema de archivos local para trabajar con documentos comunes.
* **Exportaciones NFS:** habituales entre servidores y estaciones Linux dentro de una red interna controlada para compartir directorios de forma nativa.

```bash
# Instalar soporte cliente CIFS y comprobar recursos compartidos disponibles en un host
sudo apt install -y cifs-utils smbclient
smbclient -L //192.168.10.2 -U usuario

# Montar temporalmente una carpeta compartida en /mnt/compartido
sudo mkdir -p /mnt/compartido
sudo mount -t cifs //192.168.10.2/documentos /mnt/compartido -o username=usuario
```

??? note "Desmontar un recurso compartido cuando termine el trabajo"
    Antes de desconectar la red o apagar el equipo tras una prueba de montaje manual, ejecuta `sudo umount /mnt/compartido` para evitar que quede el punto de montaje colgado.