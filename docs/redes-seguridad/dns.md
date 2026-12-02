# DNS y resolución de nombres

Como hemos estudiado en el apartado de [Redes y DHCP](redes-dhcp.md), los equipos necesitan disponer de una configuración IP adecuada para comunicarse.

Sin embargo, para los empleados resulta más sencillo acceder a un recurso mediante un nombre como `intranet.migration.test` que recordar su dirección IP.

El servicio DNS (Domain Name System) permite consultar información asociada a nombres de dominio, incluyendo las direcciones IP de equipos y servicios.

En un entorno empresarial, facilita el acceso a los recursos internos y evita tener que mantener manualmente archivos de resolución de nombres en cada ordenador.

## Funcionamiento del servicio DNS

DNS es un sistema jerárquico y distribuido que permite organizar y consultar información sobre los nombres de dominio.

Entre sus principales funciones encontramos:

- Resolución directa: obtener una dirección IP a partir de un nombre.
- Resolución inversa: obtener el nombre asociado a una dirección IP.
- Identificación de servidores de correo.
- Localización de determinados servicios.
- Creación de alias para facilitar el acceso a recursos.

### Proceso de resolución de nombres

Cuando un usuario intenta acceder a un recurso mediante su nombre, el sistema debe obtener la información necesaria para localizarlo.

En una consulta DNS pública, el proceso puede involucrar diferentes componentes.

```mermaid
flowchart TD
    A["Equipo cliente"] --> B["Resolución local"]
    B --> C{"¿Nombre resuelto?"}
    C -->|Sí| H["Respuesta al usuario"]
    C -->|No| D["Resolvedor DNS"]
    D --> E{"¿Respuesta disponible en caché?"}
    E -->|Sí| H
    E -->|No| F["Consulta a servidores raíz y TLD"]
    F --> G["Servidor autoritativo"]
    G --> D
```

Los principales elementos que intervienen son:

| Componente | Función |
| :--- | :--- |
| Cliente DNS | Solicita la resolución de un nombre. |
| Resolvedor recursivo | Obtiene la respuesta utilizando las fuentes disponibles. |
| Servidores raíz | Orientan las consultas hacia los servidores de dominios de nivel superior. |
| Servidores TLD | Proporcionan referencias hacia los servidores responsables del dominio solicitado. |
| Servidor autoritativo | Proporciona información de las zonas DNS que administra. |
| Caché DNS | Conserva temporalmente respuestas obtenidas anteriormente. |

No todas las consultas necesitan recorrer la jerarquía completa, puesto que pueden resolverse mediante información almacenada en caché o mediante zonas conocidas por el servidor.

## DNS público y DNS interno

Una organización puede utilizar DNS tanto para acceder a recursos de Internet como para localizar servicios propios.

=== "DNS público"

    Permite resolver nombres disponibles a través de la infraestructura pública de Internet.

    Ejemplos:

    - `debian.org`
    - `www.libreoffice.org`
    - `www.kernel.org`

=== "DNS interno"

    Permite organizar los nombres de equipos y servicios de una infraestructura privada.

    Ejemplos de Migration:

    - `server01.migration.test`
    - `ldap.migration.test`
    - `intranet.migration.test`

!!! info "Dominio del laboratorio"

    Utilizaremos `migration.test` como dominio de referencia para nuestros ejemplos de red.

    El dominio `.test` está reservado para pruebas y no requiere registrar un dominio público en Internet.

    Su resolución deberá configurarse dentro de la infraestructura del laboratorio.

## Zonas y registros DNS

Una zona DNS contiene información sobre una parte del espacio de nombres administrada por uno o varios servidores autoritativos.

Dentro de cada zona, la información se organiza mediante registros de recursos.

### Principales tipos de registros

| Registro | Función | Ejemplo |
| :---: | :--- | :--- |
| `A` | Asocia un nombre con una dirección IPv4. | `server01.migration.test` → `192.168.10.2` |
| `AAAA` | Asocia un nombre con una dirección IPv6. | `server01.migration.test` → `fd00:192:168:10::2` |
| `PTR` | Asocia una dirección IP con un nombre mediante la resolución inversa. | `192.168.10.2` → `server01.migration.test` |
| `CNAME` | Define un alias que apunta a otro nombre. | `ldap.migration.test` → `server01.migration.test` |
| `MX` | Identifica los servidores de correo de un dominio. | `migration.test` → `mail.migration.test` |
| `NS` | Identifica los servidores autoritativos de una zona. | `ns1.migration.test` |
| `SOA` | Contiene información administrativa y parámetros de la zona. | Número de serie y tiempos de actualización. |
| `TXT` | Permite publicar información textual asociada a un nombre. | Políticas de correo o verificaciones de servicios. |

!!! note "Registros CNAME"

    Un nombre definido como alias mediante un registro CNAME no debe contener otros registros ordinarios asociados al mismo nombre.

    Por ejemplo, no debemos definir simultáneamente un registro A y un registro CNAME para `ldap.migration.test`.

## Caché DNS y TTL

Para evitar realizar continuamente las mismas consultas, los resolvedores DNS pueden almacenar temporalmente las respuestas obtenidas.

El parámetro TTL (Time To Live) indica durante cuánto tiempo puede conservarse un registro en caché.

Por ejemplo, un TTL de 3600 segundos permite conservar una respuesta durante una hora desde su obtención, siempre que no exista alguna política adicional que reduzca ese tiempo.

Esta característica mejora el rendimiento de la resolución de nombres, aunque también implica que determinados cambios pueden tardar en ser visibles para los clientes que todavía conservan información anterior en caché.

## Relación entre DHCP y DNS

DHCP permite proporcionar a los equipos parámetros de configuración de red, incluyendo las direcciones de los servidores DNS que deben utilizar.

DNS, por su parte, facilita la localización de los recursos mediante nombres.

```mermaid
flowchart TD
    A["Cliente Linux"] -->|Solicita configuración| B["Servidor DHCP"]
    B -->|IP y parámetros DNS| A
    A -->|Consulta un nombre| C["Servidor DNS"]
    C -->|Respuesta DNS| A
    A -->|Accede al servicio| D["Recurso empresarial"]
```

Ambos servicios son independientes, pero pueden trabajar conjuntamente.

### DNS dinámico

El DNS dinámico (DDNS) permite actualizar automáticamente determinados registros cuando cambia la configuración IP de los equipos.

En una infraestructura empresarial, el servidor DHCP o los propios clientes pueden realizar estas actualizaciones, siempre que exista una configuración que las autorice.

!!! warning "Actualizaciones dinámicas"

    La utilización de DHCP no implica que los registros DNS se actualicen automáticamente.

    Para ello es necesario configurar expresamente los mecanismos de actualización y establecer controles de seguridad adecuados.

## Herramientas de consulta y diagnóstico

Linux dispone de diferentes herramientas para comprobar la resolución de nombres.

En Debian podemos instalar las utilidades de consulta DNS mediante:

```bash
sudo apt install dnsutils
```

### Consulta de la configuración local

```bash
cat /etc/resolv.conf
```

En equipos gestionados mediante NetworkManager también podemos utilizar:

```bash
nmcli device show
```

Si el sistema utiliza systemd-resolved, podemos consultar su estado mediante:

```bash
resolvectl status
```

### Resolución mediante getent

El comando `getent` permite consultar las fuentes de resolución configuradas en el sistema mediante NSS.

```bash
getent hosts debian.org
```

Esta consulta puede utilizar DNS, archivos locales u otras fuentes, dependiendo de la configuración de `/etc/nsswitch.conf`.

### Consultas mediante nslookup

```bash
nslookup debian.org
```

También podemos seleccionar un servidor DNS concreto:

```bash
nslookup ldap.migration.test 192.168.10.2
```

Este segundo ejemplo requiere que el servidor interno esté configurado y sea accesible.

### Consultas mediante dig

El comando `dig` permite obtener información detallada sobre las respuestas DNS.

```bash
dig debian.org A
```

Podemos realizar consultas de diferentes tipos:

```bash
dig debian.org MX
dig debian.org NS
dig debian.org AAAA
```

También podemos consultar directamente nuestro servidor de referencia:

```bash
dig @192.168.10.2 ldap.migration.test
```

La opción `+short` permite obtener una respuesta más resumida.

```bash
dig debian.org +short
```

### Resolución inversa

Para consultar el nombre asociado a una dirección IP utilizaremos:

```bash
dig -x 192.168.10.2
```

Esta operación requiere que exista el correspondiente registro PTR.

## Ejemplo de configuración de un servidor DNS con BIND9

BIND9 es una implementación de servidor DNS que permite administrar zonas autoritativas y realizar funciones de resolución recursiva, dependiendo de su configuración.

En este ejemplo utilizaremos un servidor autoritativo para los nombres internos de Migration.

### Escenario de referencia

| Elemento | Configuración |
| :--- | :--- |
| Servidor DNS | `ns1.migration.test` |
| Dirección IP | `192.168.10.2` |
| Red interna | `192.168.10.0/24` |
| Zona directa | `migration.test` |
| Zona inversa | `10.168.192.in-addr.arpa` |

!!! info "Alcance del ejemplo"

    El siguiente procedimiento constituye una configuración orientativa para un laboratorio aislado.

    No representa una instalación verificada en nuestra máquina virtual.

### Instalación de BIND9

```bash
sudo apt update
sudo apt install bind9 bind9-utils dnsutils
```

Los archivos de configuración se encuentran habitualmente en `/etc/bind/`.

### Declaración de las zonas

En el archivo `/etc/bind/named.conf.local` podemos declarar las zonas que administrará nuestro servidor.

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

La primera zona permite resolver nombres a direcciones IP.

La segunda permite configurar la resolución inversa de las direcciones pertenecientes a la red `192.168.10.0/24`.

### Configuración de la zona directa

Archivo `/etc/bind/db.migration.test`:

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

El archivo define el servidor de nombres, la dirección del servidor principal y diferentes alias asociados a este.

La existencia de estos registros no implica que los servicios LDAP o web estén instalados y funcionando.

### Configuración de la zona inversa

Archivo `/etc/bind/db.10.168.192`:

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

El registro PTR permite asociar la dirección `192.168.10.2` al nombre `server01.migration.test`.

!!! note "Número de serie y nombres absolutos"

    El número de serie del registro SOA debe incrementarse cuando se modifica la zona.

    Los nombres de dominio absolutos incluidos en los archivos de zona terminan en un punto para evitar que se les añada automáticamente el dominio de origen.

### Validación de la configuración

Antes de aplicar los cambios, debemos comprobar la sintaxis.

```bash
sudo named-checkconf
```

Validamos posteriormente las dos zonas:

```bash
sudo named-checkzone migration.test /etc/bind/db.migration.test

sudo named-checkzone 10.168.192.in-addr.arpa /etc/bind/db.10.168.192
```

Una vez validada la configuración, podemos reiniciar el servicio:

```bash
sudo systemctl restart named
systemctl status named --no-pager
```

### Comprobación de las zonas

```bash
dig @192.168.10.2 server01.migration.test A
dig @192.168.10.2 ldap.migration.test
dig @192.168.10.2 migration.test SOA
dig @192.168.10.2 -x 192.168.10.2
```

Estas consultas permiten verificar los registros directos, los alias, la información administrativa y la resolución inversa.

!!! warning "Seguridad del servidor DNS"

    El servidor debe limitar las consultas y el acceso recursivo según las necesidades de la organización.

    Para este escenario se presupone una red interna aislada.

    No debe exponerse un resolvedor recursivo a Internet sin los correspondientes controles de acceso.

## Diagnóstico de problemas DNS

Cuando un empleado no puede acceder a un recurso mediante su nombre, conviene diferenciar los problemas de conectividad de los problemas de resolución.

```mermaid
flowchart TD
    A["No se puede acceder a un recurso"] --> B["Comprobar conectividad por IP"]
    B --> C{"¿Existe conectividad?"}
    C -->|No| D["Revisar interfaces, rutas y cortafuegos"]
    C -->|Sí| E["Consultar el nombre mediante dig"]
    E --> F{"¿Respuesta DNS correcta?"}
    F -->|No| G["Revisar resolvedor, servidor y registros"]
    F -->|Sí| H["Comprobar el servicio de destino"]
```

También es necesario comprobar que el servidor DNS sea accesible y que el cortafuegos permita las consultas necesarias mediante los puertos UDP y TCP 53.

## Buenas prácticas empresariales

- Mantener documentados los nombres y direcciones de los recursos.
- Utilizar registros coherentes con los servicios existentes.
- Validar los archivos de zona antes de aplicar cambios.
- Incrementar el número de serie cuando se modifica una zona.
- Limitar el acceso a los servicios DNS internos.
- Mantener copias de seguridad de los archivos de configuración.

## Documentación de consulta

- [BIND9 Administrator Reference Manual](https://bind9.readthedocs.io/)
- [BIND9 en Debian](https://wiki.debian.org/BIND9)
- [RFC 1034 - Domain Names: Concepts and Facilities](https://datatracker.ietf.org/doc/html/rfc1034)
- [RFC 1035 - Domain Names: Implementation and Specification](https://datatracker.ietf.org/doc/html/rfc1035)
- [RFC 2606 - Reserved Top Level DNS Names](https://datatracker.ietf.org/doc/html/rfc2606)

[Continuar con ciberseguridad y mantenimiento](ciberseguridad.md)