# Redes y seguridad

En una red empresarial, disponer de equipos operativos no basta si el direccionamiento IP, la entrega automática de parámetros de red, la resolución de nombres o las medidas básicas de seguridad y mantenimiento no están bien definidas.

En este apartado veremos cómo comprobar y configurar la red en Linux, cómo funciona un servidor DHCP y la resolución DNS, y qué medidas de protección, supervisión y respaldo conviene aplicar para reducir riesgos y mantener la continuidad operativa.

Continuaremos trabajando desde el entorno de laboratorio, prestando especial atención al aislamiento de interfaces, la coherencia de la red y la verificación de cada paso.

## Objetivos

Al finalizar este apartado, el equipo debería ser capaz de:

* Comprobar el estado de las interfaces de red, direcciones IP, rutas, resolución DNS y conectividad básica en Linux.
* Comprender el funcionamiento del protocolo DHCP, su ciclo de concesión y los parámetros principales que entrega a los clientes.
* Configurar y verificar un servicio DHCP en una red interna sin interferir con otras interfaces, así como los fundamentos de DNS.
* Aplicar pautas de ciberseguridad, control de tráfico con cortafuegos, endurecimiento básico de acceso remoto, gestión de procesos/servicios y copias de seguridad.

## Entorno del laboratorio

El escenario de referencia para este bloque contempla las siguientes características:

| Elemento | Configuración |
| :--- | :--- |
| Sistema operativo | Debian GNU/Linux (entorno de laboratorio) |
| Virtualización | Oracle VirtualBox |
| Red interna de pruebas | Segmento aislado (`intnet`, por ejemplo `192.168.10.0/24`) |
| Servicio DHCP | `isc-dhcp-server` |
| Cortafuegos y control | `ufw` / reglas básicas del sistema |

!!! info "Aislamiento de la red de pruebas"
    Cuando se prueban servicios de red como DHCP o DNS en máquinas virtuales, conviene separar claramente la interfaz conectada al exterior de la interfaz de red interna.

## Organización del bloque

El bloque se estructura en tres apartados complementarios dentro de `redes-seguridad/`:

### 1. Redes y DHCP

Abordaremos la comprobación de red, el direccionamiento, el funcionamiento y configuración de un servidor DHCP en un segmento local, la verificación del servicio y nociones de acceso remoto y recursos compartidos.

[Acceder a redes y DHCP](redes-dhcp.md)

### 2. DNS y resolución de nombres

Veremos cómo funciona la resolución DNS, los tipos de registros más habituales, su relación con DHCP y DNS dinámico, el diagnóstico desde consola y la configuración básica en Linux.

[Acceder a DNS y resolución de nombres](dns.md)

### 3. Ciberseguridad y mantenimiento del sistema

Repasaremos el control de tráfico con cortafuegos (`ufw`), el endurecimiento básico de SSH, amenazas como *malware* y troyanos en Linux, la monitorización de procesos y servicios, las copias de seguridad y los hábitos seguros en el uso diario.

[Acceder a ciberseguridad y mantenimiento](ciberseguridad.md)

## Recomendaciones antes de comenzar

!!! tip "Buenas prácticas"
    - Verificar qué interfaz de red corresponde a cada adaptador antes de aplicar cambios de IP o servicios.
    - Probar los cambios de red de forma gradual y comprobar la conectividad tras cada ajuste.
    - Limitar los servicios activos únicamente a los necesarios para el funcionamiento del equipo.
    - Mantener el sistema actualizado con los parches de seguridad disponibles.

Los ejemplos de este bloque corresponden a un laboratorio controlado. En un entorno corporativo real, el diseño de red, el direccionamiento, la resolución de nombres y las políticas de seguridad deben adaptarse a la infraestructura existente y a los criterios del departamento de sistemas.