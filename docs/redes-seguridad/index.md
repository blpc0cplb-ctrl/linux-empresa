# Redes y seguridad

En una red empresarial, disponer de equipos operativos no basta si el direccionamiento IP, la entrega automática de parámetros de red o las medidas básicas de seguridad no están bien definidas.

En este apartado veremos cómo comprobar y configurar la red en Linux, cómo funciona un servidor DHCP en un entorno local y qué medidas elementales conviene aplicar para reducir riesgos.

Continuaremos trabajando desde el entorno de laboratorio, prestando especial atención al aislamiento de interfaces y a la verificación de cada paso.

## Objetivos

Al finalizar este apartado, el equipo debería ser capaz de:

- Comprobar el estado de las interfaces de red, direcciones IP y conectividad básica en Linux.
- Comprender el funcionamiento de un servidor DHCP y los parámetros principales que entrega a los clientes.
- Configurar y verificar un servicio DHCP en una red interna sin interferir con otras interfaces.
- Aplicar pautas básicas de seguridad en el sistema y en el acceso a los equipos.

## Entorno del laboratorio

El escenario de referencia para este bloque contempla las siguientes características:

| Elemento | Configuración |
| --- | --- |
| Sistema operativo | Debian GNU/Linux (entorno de laboratorio) |
| Virtualización | Oracle VirtualBox |
| Red interna de pruebas | Segmento aislado (`intnet`, por ejemplo `192.168.10.0/24`) |
| Servicio DHCP | `isc-dhcp-server` |
| Cortafuegos y control | `ufw` / reglas básicas del sistema |

!!! info "Aislamiento de la red de pruebas"
    Cuando se prueban servicios de red como DHCP en máquinas virtuales, conviene separar claramente la interfaz conectada al exterior de la interfaz de red interna.

## Organización del procedimiento

El bloque se estructura en dos apartados complementarios:

### 1. Redes y DHCP

Abordaremos la comprobación de red, el direccionamiento y la configuración básica de un servidor DHCP en un segmento local.

[Acceder a redes y DHCP](redes-dhcp.md)

### 2. Ciberseguridad

Repasaremos medidas básicas de protección, control de puertos/servicios y hábitos seguros en el uso diario del sistema.

[Acceder a ciberseguridad](ciberseguridad.md)

## Recomendaciones antes de comenzar

!!! tip "Buenas prácticas"
    - Verificar qué interfaz de red corresponde a cada adaptador antes de aplicar cambios de IP o servicios.
    - Probar los cambios de red de forma gradual y comprobar la conectividad tras cada ajuste.
    - Limitar los servicios activos únicamente a los necesarios para el funcionamiento del equipo.
    - Mantener el sistema actualizado con los parches de seguridad disponibles.

Los ejemplos de este bloque corresponden a un laboratorio controlado. En un entorno corporativo real, el diseño de red, el direccionamiento y las políticas de seguridad deben adaptarse a la infraestructura existente y a los criterios del departamento de sistemas.