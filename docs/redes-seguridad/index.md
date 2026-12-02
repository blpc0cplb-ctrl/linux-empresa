# Redes y seguridad

La incorporación de Linux a un entorno empresarial requiere garantizar que los equipos puedan comunicarse correctamente, acceder a los recursos compartidos y utilizar los servicios de la organización de forma segura.

En este bloque estudiaremos la configuración básica de red, la asignación automática de direcciones IP mediante DHCP, la resolución de nombres mediante DNS y las principales medidas de seguridad y mantenimiento de los sistemas Linux.

Estos conocimientos permiten comprender cómo se integran los puestos de trabajo dentro de una infraestructura empresarial.

## Objetivos

- Consultar la configuración de red de un equipo Linux.
- Identificar las interfaces, direcciones IP y rutas del sistema.
- Comprender el funcionamiento del protocolo DHCP.
- Conocer el servicio DNS y su importancia en las redes empresariales.
- Comprender los mecanismos de acceso remoto y recursos compartidos.
- Aplicar buenas prácticas de seguridad y mantenimiento.

## Entorno de referencia

| Elemento | Tecnología |
| :--- | :--- |
| Sistema operativo | Debian GNU/Linux 13 |
| Virtualización | Oracle VirtualBox |
| Configuración de red | NetworkManager e iproute2 |
| Red interna de referencia | 192.168.10.0/24 |
| Asignación de direcciones | DHCP |
| Resolución de nombres | DNS |
| Acceso remoto | SSH |
| Recursos compartidos | Samba y NFS |
| Protección del sistema | Cortafuegos y buenas prácticas |

## Organización del bloque

<div class="grid cards" markdown>

-   :material-lan: **Redes y DHCP**

    ---

    Configuración de interfaces, diagnóstico de conectividad, asignación automática de direcciones y acceso a recursos de red.

    [Acceder al apartado](redes-dhcp.md)

-   :material-dns: **DNS y resolución de nombres**

    ---

    Funcionamiento del servicio DNS, registros y herramientas de consulta y diagnóstico.

    [Acceder al apartado](dns.md)

-   :material-shield-check: **Ciberseguridad y mantenimiento**

    ---

    Protección del sistema, cortafuegos, acceso remoto seguro, supervisión y conservación de la información.

    [Acceder al apartado](ciberseguridad.md)

</div>

## Relación entre los servicios de red

Los diferentes servicios de una infraestructura empresarial trabajan conjuntamente para facilitar el acceso de los empleados a los recursos.

```mermaid
flowchart TD
    A["Equipo del empleado"] --> B["DHCP"]
    B --> C["Configuración IP"]
    C --> D["DNS"]
    D --> E["Resolución de nombres"]
    E --> F["Acceso a recursos empresariales"]
    G["Medidas de seguridad"] -.-> A
    G -.-> F
```

!!! warning "Aislamiento de las prácticas"

    Las configuraciones de servicios como DHCP y DNS deben probarse inicialmente en redes aisladas, evitando interferir con los servicios de la red física o corporativa.

Los escenarios de este bloque constituyen ejemplos de referencia. Su aplicación deberá adaptarse al direccionamiento, los servicios y las políticas de seguridad de cada organización.