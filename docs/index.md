
---
hide:
  - navigation
  - toc
---

# Migration

## Linux en la empresa

**Guía práctica de uso, administración y seguridad de Linux en entornos profesionales.**

*Una transición progresiva hacia un entorno tecnológico flexible, seguro y adaptado a las necesidades de la organización.*

---

## Bienvenida a Migration

Migration es una empresa ficticia especializada en servicios informáticos, administración de sistemas y redes, y seguridad informática.

Con el objetivo de ampliar sus posibilidades tecnológicas, la organización ha decidido incorporar progresivamente Linux en determinados puestos de trabajo y servidores.

Hasta ahora, gran parte de los empleados ha desarrollado sus tareas habituales en entornos Windows. La incorporación de Linux plantea nuevas necesidades de formación, especialmente en el manejo de herramientas, la organización de archivos y la administración de recursos y servicios.

Esta guía ha sido elaborada para acompañar ese proceso de adaptación.

## Explora nuestra documentación

<div class="grid cards" markdown>

-   :material-linux:{ .lg .middle } **Conocer Linux**

    ---

    Descubre los fundamentos del sistema, sus principales distribuciones, las diferencias respecto a Windows y la organización del sistema de archivos.

    [Comenzar a conocer Linux](introduccion/index.md)

-   :material-console:{ .lg .middle } **Primeros pasos**

    ---

    Aprende a instalar Debian, utilizar la terminal y gestionar archivos y directorios mediante procedimientos prácticos.

    [Comenzar con Debian](primeros-pasos/index.md)

-   :material-account-lock:{ .lg .middle } **Usuarios, grupos y permisos**

    ---

    Comprende cómo Linux organiza las identidades, los accesos y la protección de los recursos empresariales.

    [Gestionar usuarios y permisos](usuarios-permisos/index.md)

-   :material-cog-outline:{ .lg .middle } **Administración del sistema**

    ---

    Conoce las aplicaciones empresariales, la gestión de software, los servicios y la autenticación centralizada mediante OpenLDAP.

    [Administrar el sistema](administracion/index.md)

-   :material-shield-check:{ .lg .middle } **Redes y seguridad**

    ---

    Estudia la conectividad, DHCP, DNS, el acceso remoto y las medidas necesarias para proteger y mantener los sistemas.

    [Explorar redes y seguridad](redes-seguridad/index.md)

-   :material-book-open-variant:{ .lg .middle } **Glosario y referencias**

    ---

    Consulta los principales términos técnicos y accede a documentación oficial y recursos complementarios.

    [Consultar recursos](recursos/glosario-referencias.md)

</div>

## Una guía adaptada a diferentes perfiles

=== "Empleados"

    Orientada a quienes comienzan a utilizar Linux y necesitan familiarizarse con sus herramientas, aplicaciones y operaciones cotidianas.

=== "Personal de soporte"

    Orientada a quienes proporcionan asistencia técnica y necesitan gestionar cuentas, archivos, permisos y aplicaciones.

=== "Administradores de sistemas"

    Orientada a quienes necesitan comprender la administración de servicios, la configuración de red, la seguridad y la integración empresarial.

## Nuestro itinerario de aprendizaje

```mermaid
flowchart TD
    A["Conocer Linux"] --> B["Instalación y primeros pasos"]
    B --> C["Archivos y directorios"]
    C --> D["Usuarios, grupos y permisos"]
    D --> E["Administración del sistema"]
    E --> F["Redes y seguridad"]
    F --> G["Integración en el entorno empresarial"]
```

## Objetivos de la guía

- Facilitar la adaptación de los empleados procedentes de Windows.
- Desarrollar autonomía en el uso de Linux.
- Comprender la organización y administración del sistema.
- Gestionar usuarios, grupos y recursos de forma segura.
- Conocer los principales servicios de una infraestructura empresarial.
- Aplicar buenas prácticas de seguridad y mantenimiento.

## Metodología y entorno de trabajo

La documentación combina explicaciones teóricas, ejemplos de comandos, diagramas, tablas y procedimientos prácticos.

| Elemento | Tecnología utilizada |
| :--- | :--- |
| Sistema operativo de referencia | Debian GNU/Linux 13 |
| Virtualización | Oracle VirtualBox |
| Edición de contenidos | Visual Studio Code |
| Documentación | Markdown |
| Generación del sitio | MkDocs |
| Diseño visual | Material for MkDocs |
| Control de versiones | Git y GitHub |

!!! info "Alcance de la documentación"

    Las prácticas realizadas en el laboratorio se acompañan de capturas de pantalla y explicaciones sobre los resultados obtenidos.

    Otros procedimientos se presentan como escenarios de referencia que deberán adaptarse a las características de cada infraestructura.

## Sobre el proyecto

Esta guía se ha desarrollado como proyecto académico del módulo de Servicios de Red e Internet del segundo curso de Administración de Sistemas Informáticos en Red.

**Autores:** Alberto Ruiz Galera y Blanca Pacheco Cabrera

**Curso académico:** 2026/2027