# Principales distribuciones de Linux

Una **distribución de Linux** es un sistema operativo que combina el núcleo Linux con un conjunto de herramientas, aplicaciones y componentes necesarios para su funcionamiento.

Existen numerosas distribuciones, cada una desarrollada con determinados objetivos. Algunas priorizan la facilidad de uso y la experiencia gráfica, mientras que otras están especialmente orientadas a servidores, administración empresarial o desarrollo de software.

Aunque comparten el núcleo Linux, pueden presentar diferencias en su interfaz, las aplicaciones incluidas, los sistemas de actualización y las herramientas utilizadas para instalar y administrar programas.

## Distribuciones más conocidas


| Distribución | Características principales | Aplicaciones habituales |
| :--- | :--- | :--- |
| **Ubuntu** | Basada en Debian. Ofrece versiones para escritorio y servidor, incluidas ediciones LTS con mantenimiento prolongado. | Equipos de trabajo, servidores y servicios en la nube. |
| **Debian** | Desarrollada por una comunidad. Su rama estable prioriza la fiabilidad y el mantenimiento del sistema. | Servidores, estaciones de trabajo e infraestructuras de red. |
| **Linux Mint** | Centrada en facilitar el uso del escritorio, con entornos gráficos como Cinnamon. | Ordenadores personales y equipos de usuarios que comienzan con Linux. |
| **Fedora** | Distribución comunitaria que incorpora tecnologías y versiones de software recientes. | Estaciones de trabajo, desarrollo de software y servidores. |
| **Red Hat Enterprise Linux (RHEL)** | Distribución empresarial con soporte comercial, mantenimiento y herramientas de administración corporativa. | Servidores e infraestructuras empresariales. |
| **Rocky Linux** | Distribución comunitaria orientada al entorno empresarial y diseñada para mantener compatibilidad con RHEL. | Servidores y servicios empresariales. |


### Relaciones entre distribuciones

Aunque todas las distribuciones utilizan el núcleo Linux, algunas comparten una misma base tecnológica o pertenecen a ecosistemas relacionados.

El siguiente esquema representa estas relaciones de forma simplificada:

```mermaid
flowchart TD
    L["Distribuciones Linux"] --> A["Familia Debian"]
    L --> B["Ecosistema Red Hat"]

    A --> D["Debian"]
    D --> U["Ubuntu"]
    U --> M["Linux Mint"]

    B --> F["Fedora"]
    B --> R["Red Hat Enterprise Linux"]
    B --> K["Rocky Linux"]

    R -.->|Compatibilidad| K
```

*Figura. Relación simplificada entre algunas distribuciones de Linux.*

El esquema muestra que Ubuntu se basa en Debian y que la edición principal de Linux Mint utiliza Ubuntu como base. Linux Mint también dispone de una edición basada directamente en Debian.

Por su parte, Fedora, Red Hat Enterprise Linux y Rocky Linux pertenecen a un ecosistema relacionado, aunque no siguen una relación de derivación directa entre las tres. Rocky Linux busca mantener compatibilidad con Red Hat Enterprise Linux.

## ¿Qué distribución utilizaremos en esta guía?

Para los ejemplos y procedimientos prácticos de esta guía utilizaremos principalmente **[Debian](https://www.debian.org/)**, instalado en máquinas virtuales. Esta distribución cuenta con una amplia documentación y puede emplearse tanto en equipos de trabajo como en servidores.

Cuando resulte útil, también haremos referencia a **[Ubuntu](https://ubuntu.com/)**, una distribución basada en Debian que comparte numerosas herramientas de administración.

De esta manera, los ejemplos seguirán una configuración de referencia común, aunque determinados procedimientos puedan variar según la distribución utilizada.


Ambas distribuciones pertenecen a la misma familia y comparten numerosas herramientas de administración. Por ejemplo, utilizan el gestor de paquetes **APT** para instalar, actualizar y eliminar software.

Sin embargo, no todas las distribuciones emplean las mismas herramientas. Fedora, Red Hat Enterprise Linux y Rocky Linux pertenecen a otra familia y utilizan habitualmente **DNF** como gestor de paquetes.

Por ello, aunque muchos comandos básicos de Linux son comunes a diferentes distribuciones, determinados procedimientos de instalación y configuración pueden variar.


### Distribuciones según el perfil profesional

La elección de una distribución también puede depender de las tareas que desempeñe cada empleado dentro de una organización.

Por ejemplo, un trabajador que utiliza principalmente aplicaciones de oficina puede necesitar un entorno gráfico sencillo, mientras que un administrador de sistemas puede priorizar la estabilidad, las herramientas de administración y el mantenimiento a largo plazo.

| Perfil profesional | Distribuciones que pueden considerarse | Motivo |
| :--- | :--- | :--- |
| **Empleados de oficina** | Linux Mint Cinnamon o Zorin OS | Ofrecen entornos gráficos familiares para usuarios acostumbrados a Windows. |
| **Desarrolladores** | Ubuntu Desktop o Fedora Workstation | Disponen de herramientas y entornos adecuados para el desarrollo de software. |
| **Administradores de sistemas y redes** | Debian, Ubuntu Server o RHEL | Son opciones habituales para administrar servidores y servicios empresariales. |
| **Especialistas en ciberseguridad** | Kali Linux o Parrot Security | Incorporan herramientas especializadas para auditorías y análisis de seguridad. |

Estas recomendaciones son orientativas. La elección definitiva debe tener en cuenta las aplicaciones utilizadas por la empresa, la compatibilidad con sus equipos, los conocimientos del personal y las necesidades de mantenimiento y soporte.

!!! note "Distribuciones especializadas en ciberseguridad"

    Kali Linux y Parrot Security están orientadas especialmente a tareas de auditoría, análisis y pruebas de seguridad.

    No es necesario utilizarlas como sistema operativo principal de los empleados para realizar tareas habituales de oficina o administración.


!!! tip "¿Es necesario aprender todas las distribuciones?"

    No es necesario conocerlas todas para empezar a utilizar Linux.

    Lo más importante es comprender los conceptos fundamentales del sistema y aprender a trabajar con una distribución concreta. Muchos de esos conocimientos podrán aplicarse posteriormente a otras distribuciones, teniendo en cuenta sus particularidades.