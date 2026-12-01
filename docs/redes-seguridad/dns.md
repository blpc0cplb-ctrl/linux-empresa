## Sistema de Nombres de Dominio (DNS)

Como mencionamos anteriormente en el apartado de [Redes y DHCP](redes-dhcp.md), los equipos de una red local o corporativa reciben direcciones IP y parámetros de red de forma automática o estática, pero las personas y las aplicaciones trabajan mucho mejor con nombres legibles (como `intranet.empresa.local`, `ldap.empresa.local` o `debian.org`) que con direcciones numéricas. El servicio **DNS** (*Domain Name System*) se encarga de traducir esos nombres de dominio a direcciones IP —y realizar también la traducción inversa de IP a nombre— de forma jerárquica y distribuida.

En un entorno empresarial o en un laboratorio de administración de sistemas (como una red interna con servidores Linux, directorio centralizado o servicios internos), contar con un servicio DNS bien configurado evita depender de direcciones IP memorizadas o de mantener manualmente archivos `/etc/hosts` repartidos en cada máquina.

### Cómo funciona la resolución DNS

Cuando un equipo cliente Linux solicita resolver un nombre de dominio, la petición pasa por distintos niveles hasta obtener la respuesta:

1. **Resolución local y caché del sistema:** El equipo consulta primero su configuración de resolución local (por ejemplo, `systemd-resolved` o el orden definido en `/etc/nsswitch.conf`) y, si corresponde, la caché local o el fichero `/etc/hosts`.
2. **Servidor DNS asignado:** Si el nombre no está resuelto localmente, envía la consulta al servidor DNS configurado en la interfaz (de manera manual o mediante la opción DHCP correspondiente a los servidores DNS).
3. **Consulta jerárquica (Root → TLD → Autoritative):** Si el servidor DNS consultado actúa como resolvedor recursivo y no tiene la respuesta en caché, pregunta a los servidores raíz (`.`), continúa por el dominio de nivel superior (`local`, `org`, `es`, etc.) y finalmente consulta al servidor autoritativo encargado de la zona específica.

### Tipos de registros DNS más habituales

Dentro de una zona DNS, la información se organiza mediante distintos tipos de registros según el dato que se desee publicar o consultar:

| Tipo de registro | Qué asocia | Ejemplo práctico |
| :--- | :--- | :--- |
| **`A`** | Nombre de dominio o *host* con una dirección **IPv4** | `server01.empresa.local` → `192.168.10.2` |
| **`AAAA`** | Nombre de dominio o *host* con una dirección **IPv6** | `server01.empresa.local` → `fd00:192:168:10::2` |
| **`PTR`** | Dirección IP con un nombre de dominio (resolución inversa) | `192.168.10.2` → `server01.empresa.local` |
| **`CNAME`** | Alias o nombre canónico alternativo que apunta a otro nombre | `ldap.empresa.local` → `server01.empresa.local` |
| **`MX`** | Servidores responsables de recibir correo electrónico para el dominio | `empresa.local` → `mail.empresa.local` |
| **`NS`** | Servidores de nombres autoritativos que gestionan la zona | `empresa.local` → `ns1.empresa.local` |

### Relación con DHCP y DNS dinámico (DDNS)

En redes corporativas donde los equipos obtienen dirección IP de forma dinámica mediante DHCP, los cambios de concesión o de ubicación pueden hacer que un equipo cambie de IP con el tiempo. Para que siga siendo localizable por su nombre sin editar registros a mano, entra en juego la integración con **DNS dinámico (DDNS)**:

* **Actualización automática de registros:** Al conceder, renovar o liberar una dirección IP, el servidor DHCP o el propio cliente pueden actualizar los registros directos (`A`) e inversos (`PTR`) en el servidor DNS según las políticas definidas.
* **Ventaja operativa:** Facilita el acceso a equipos o servicios internos por nombre incluso cuando las concesiones DHCP rotan o los puestos se incorporan y cambian de subred.

### Comprobación y diagnóstico DNS desde la terminal

Cuando un usuario o servicio reporta que no puede acceder a un recurso por su nombre, conviene comprobar el estado del resolvedor y realizar consultas directas contra el servidor DNS:

```bash
# Consultar los servidores DNS activos y dominios de búsqueda configurados
resolvectl status

# Resolver un nombre de dominio a su dirección IP (registro A)
dig debian.org +short
nslookup server01.empresa.local 192.168.10.2

# Comprobar la resolución inversa (PTR) a partir de una dirección IP
dig -x 192.168.10.2 +short
```

??? note "Diferencia entre un problema de red IP y un fallo de DNS"
    Si `ping -c 3 192.168.10.2` o `ping -c 3 8.8.8.8` responden sin pérdida de paquetes pero `ping -c 3 debian.org` muestra un error de resolución de nombres (*Temporary failure in name resolution*), la conectividad IP funciona y el fallo está en los servidores DNS configurados o en el servicio de resolución.

### Configuración básica de un servidor DNS en Linux (`BIND9`)

En entornos Linux (como Debian o Ubuntu Server), **BIND9** es uno de los servidores DNS más utilizados, permitiendo funcionar como servidor de caché/reenvío hacia Internet o como servidor autoritativo para zonas internas de la empresa (por ejemplo, `empresa.local`).

```bash
# Instalar el servidor BIND9 y las utilidades de consulta DNS
sudo apt update
sudo apt install -y bind9 bind9-utils

# Validar la sintaxis de la configuración general y de la zona directa antes de reiniciar
sudo named-checkconf
sudo named-checkzone empresa.local /etc/bind/db.empresa.local

# Reiniciar el servicio y verificar que queda activo sin errores
sudo systemctl restart bind9
sudo systemctl status bind9 --no-pager
```

En la **zona directa** (`db.empresa.local`) se declaran los registros `NS`, `A` y `CNAME` de los equipos y servicios internos, mientras que en la **zona inversa** (`db.10.168.192`) se definen los registros `PTR` para traducir las direcciones IP de la subred `192.168.10.0/24` a sus nombres de equipo.

!!! warning "Coherencia entre DHCP, DNS y cortafuegos"
    Si el servidor DHCP distribuye a los clientes la dirección IP de un servidor DNS interno, comprueba que el servicio esté activo, que la dirección indicada sea alcanzable desde la subred de los clientes y que el puerto `53` (UDP y TCP) no esté bloqueado por el cortafuegos.