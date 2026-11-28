# Conocer Linux

## ¿Qué es Linux?
En el lenguaje cotidiano, el término **Linux** se utiliza para referirse a distintos sistemas operativos que comparten un mismo núcleo. Estos sistemas se utilizan en ordenadores personales, servidores y numerosos dispositivos.

En sentido técnico, **Linux es el núcleo o *kernel***. Este componente se encarga de gestionar recursos fundamentales del equipo, como el procesador, la memoria y los dispositivos, y permite que los programas interactúen con el hardware.

Para disponer de un sistema operativo completo, el núcleo se combina con otras herramientas, bibliotecas y aplicaciones. Este conjunto se ofrece habitualmente mediante las llamadas **distribuciones de Linux**, como Ubuntu, Debian o Fedora, que estudiaremos en la siguiente página.

Puedes conocer sus principales características en el apartado [Principales distribuciones de Linux](distribuciones.md).


Linux puede utilizarse mediante una **interfaz gráfica**, con ventanas y menús, o mediante una **interfaz de línea de comandos**, especialmente útil para tareas de administración. Ambas formas de interacción pueden complementarse.
Ambas formas de interacción se explican con más detalle en [Windows, GUI y terminal](windows-linux.md).


Una de sus principales características es que el código fuente del núcleo puede consultarse, modificarse y distribuirse de acuerdo con su licencia. Esto ha favorecido el desarrollo de sistemas adaptados a distintas necesidades personales y profesionales.

El código fuente del núcleo Linux se publica en [The Linux Kernel Archives](https://www.kernel.org/).

### Componentes de un sistema Linux

El siguiente diagrama muestra de forma simplificada la relación entre el usuario, las aplicaciones, el núcleo Linux y el hardware.

```mermaid
flowchart TD
    A["Usuario"] --> B["Aplicaciones e interfaces de usuario"]
    B --> C["Kernel de Linux"]
    C --> D["Hardware"]
```

*Figura 1. Representación simplificada de los componentes de un sistema Linux.*

!!! info "Linux y GNU/Linux"

    Muchas distribuciones combinan el núcleo Linux con herramientas del proyecto GNU y otros componentes. Por ello, también puede encontrarse la denominación **GNU/Linux**, especialmente cuando se hace referencia al sistema completo.
    
    Para ampliar esta información, puede consultarse la [documentación del proyecto GNU](https://www.gnu.org/gnu/linux-and-gnu.es.html).

## ¿Por qué utilizar Linux en una empresa?

Linux se utiliza en numerosos entornos empresariales gracias a su flexibilidad, sus posibilidades de administración y su capacidad para adaptarse a diferentes necesidades. Puede emplearse tanto en equipos de trabajo como en servidores encargados de proporcionar servicios a otros dispositivos de la red.

Su utilización no implica necesariamente sustituir Windows en todos los equipos. En muchas organizaciones, ambos sistemas pueden convivir y desempeñar funciones diferentes según las necesidades de los usuarios y los servicios que se deban administrar.

### Principales ventajas

Entre las características que hacen de Linux una alternativa interesante para las empresas destacan:

- **Flexibilidad y personalización:** permite adaptar el sistema a las necesidades de cada organización, instalando los componentes y herramientas necesarios para desempeñar una función concreta.

- **Administración y automatización:** facilita la realización de tareas mediante comandos, scripts y herramientas de administración, lo que resulta especialmente útil para gestionar servidores, usuarios y servicios.

- **Estabilidad y disponibilidad:** determinadas distribuciones están orientadas a entornos donde es importante mantener los servicios funcionando de forma continua, siempre que el sistema esté correctamente configurado y mantenido.

- **Costes de licencias:** muchas distribuciones pueden utilizarse sin pagar licencias de uso. No obstante, la implantación, el mantenimiento, la formación y el soporte profesional pueden generar otros costes.

- **Seguridad y control de acceso:** dispone de mecanismos para administrar usuarios, grupos, permisos y servicios, así como herramientas para proteger las comunicaciones y supervisar el funcionamiento del sistema.

- **Variedad de aplicaciones:** puede utilizarse para alojar páginas web, compartir archivos, gestionar bases de datos, realizar copias de seguridad y proporcionar servicios de red, entre otras funciones.

### Ejemplos de utilización empresarial

| Necesidad de la empresa | Aplicación de Linux |
| :--- | :--- |
| Publicar una página web | Configurar un servidor web con Apache o Nginx. |
| Compartir documentos | Implementar un servidor de archivos mediante Samba. |
| Gestionar bases de datos | Instalar sistemas como MariaDB o PostgreSQL. |
| Administrar equipos remotamente | Utilizar SSH para acceder a otros sistemas de forma segura. |
| Centralizar usuarios | Implementar un servicio de directorio mediante OpenLDAP. |
| Realizar copias de seguridad | Programar tareas mediante scripts y herramientas especializadas. |
| Supervisar servidores | Utilizar herramientas de monitorización para consultar su estado y rendimiento. |

### Aspectos que deben tenerse en cuenta

Aunque Linux ofrece numerosas posibilidades, su implantación también puede presentar dificultades.

Algunas aplicaciones empresariales están desarrolladas específicamente para Windows y pueden requerir alternativas o soluciones de compatibilidad. Además, los empleados acostumbrados a otros sistemas operativos pueden necesitar formación para familiarizarse con el nuevo entorno.

También es necesario valorar la compatibilidad con los dispositivos de la empresa, la disponibilidad de soporte técnico y los conocimientos del personal encargado de administrar los equipos.

Por tanto, la elección de Linux debe responder a las necesidades reales de cada organización, considerando tanto sus ventajas como los recursos necesarios para utilizarlo y mantenerlo correctamente.

!!! example "Ejemplo de aplicación en una empresa"

    Una empresa cuyos empleados utilizan Windows para sus tareas habituales decide incorporar un servidor Linux para centralizar determinados servicios internos.

    El departamento de informática configura el servidor para almacenar archivos compartidos, realizar copias de seguridad y permitir su administración remota mediante SSH.

    De esta manera, los empleados pueden continuar utilizando sus equipos habituales mientras Linux proporciona algunos de los servicios necesarios para el funcionamiento de la organización.
