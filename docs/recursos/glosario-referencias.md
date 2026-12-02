---
icon: material/book-open-variant
---

# Glosario y referencias

Esta página reúne los principales términos técnicos utilizados en la guía de Migration, junto con las fuentes de documentación que permiten ampliar los conocimientos desarrollados.

## Glosario

### Fundamentos de Linux

| Término | Definición |
| :--- | :--- |
| Kernel | Núcleo del sistema operativo encargado de gestionar los recursos y facilitar la comunicación entre el software y el hardware. |
| GNU/Linux | Denominación que destaca la combinación del núcleo Linux con las herramientas del proyecto GNU. |
| Distribución | Sistema operativo que integra el núcleo Linux, herramientas, aplicaciones y mecanismos de gestión de software. |
| LTS | Versión con soporte prolongado. |
| GUI | Interfaz gráfica de usuario basada en ventanas, iconos y menús. |
| CLI | Interfaz de línea de comandos. |
| Máquina virtual | Entorno informático virtualizado que permite ejecutar un sistema operativo de forma independiente. |

[Consultar los fundamentos de Linux](../introduccion/index.md)

### Terminal y sistema de archivos

| Término | Definición |
| :--- | :--- |
| Terminal | Aplicación que permite interactuar con una shell. |
| Shell | Intérprete que permite ejecutar comandos y scripts. |
| Bash | Una de las shells más utilizadas en Linux. |
| Directorio raíz | Directorio principal del sistema, representado mediante `/`. |
| Directorio personal | Espacio asignado a un usuario para sus archivos y configuraciones. |
| Ruta absoluta | Ubicación de un recurso expresada desde la raíz del sistema. |
| Ruta relativa | Ubicación expresada respecto al directorio actual. |
| FHS | Estándar que describe la organización de los directorios en sistemas Unix y similares. |
| Montaje | Operación que permite acceder a un sistema de archivos desde un directorio. |
| Enlace simbólico | Referencia que apunta a otro archivo o directorio. |
| Comodín | Carácter utilizado por la shell para representar patrones de nombres. |

[Consultar los primeros pasos con Linux](../primeros-pasos/index.md)

### Usuarios, grupos y permisos

| Término | Definición |
| :--- | :--- |
| root | Cuenta de superusuario identificada mediante UID 0. |
| sudo | Herramienta que permite ejecutar comandos con los privilegios de otra identidad autorizada. |
| UID | Identificador numérico de un usuario. |
| GID | Identificador numérico de un grupo. |
| Grupo principal | Grupo asociado inicialmente a la identidad del usuario. |
| Grupo secundario | Grupo adicional al que puede pertenecer un usuario. |
| Propietario | Usuario al que pertenece un archivo o directorio. |
| Permisos rwx | Permisos de lectura, escritura y ejecución. |
| Notación octal | Representación numérica de los permisos. |
| umask | Máscara que limita los permisos iniciales de los nuevos recursos. |
| SUID | Permiso especial que puede modificar la identidad efectiva con la que se ejecuta un archivo binario. |
| SGID | Permiso especial que, aplicado a un directorio, facilita la herencia de su grupo propietario. |
| Sticky Bit | Permiso especial que restringe la eliminación o el renombrado de elementos en directorios compartidos. |
| ACL | Mecanismo que permite establecer controles de acceso adicionales. |
| Mínimo privilegio | Principio que limita los permisos a los estrictamente necesarios. |

[Consultar usuarios, grupos y permisos](../usuarios-permisos/index.md)

### Software y servicios

| Término | Definición |
| :--- | :--- |
| Paquete | Unidad de distribución e instalación de software. |
| Dependencia | Componente requerido por otro paquete para funcionar correctamente. |
| Repositorio | Fuente local o remota desde la que se obtienen paquetes y actualizaciones. |
| APT | Herramientas de gestión de paquetes utilizadas en Debian y distribuciones derivadas. |
| DNF | Herramienta de gestión de paquetes utilizada en distribuciones como Fedora. |
| Proceso | Instancia de un programa en ejecución. |
| PID | Identificador numérico de un proceso. |
| Demonio | Programa que normalmente se ejecuta en segundo plano. |
| Servicio | Funcionalidad proporcionada por uno o varios componentes del sistema. |
| systemd | Sistema de inicio y gestión de unidades y servicios. |
| Log | Registro de eventos relacionados con el funcionamiento del sistema. |

[Consultar software y servicios](../administracion/software-servicios.md)

### Directorios y autenticación centralizada

| Término | Definición |
| :--- | :--- |
| LDAP | Protocolo de acceso a servicios de directorio. |
| OpenLDAP | Implementación libre del protocolo LDAP. |
| DIT | Estructura jerárquica de la información del directorio. |
| DN | Nombre distinguido que identifica una entrada LDAP. |
| DC | Componente utilizado habitualmente para representar partes de un dominio. |
| OU | Unidad organizativa. |
| CN | Nombre común asociado a una entrada. |
| LDIF | Formato de intercambio de información de directorios LDAP. |
| NSS | Mecanismo de consulta de diferentes fuentes de información del sistema. |
| PAM | Arquitectura modular para la autenticación y gestión de cuentas y sesiones. |
| Autenticación | Comprobación de la identidad de un usuario. |
| Autorización | Determinación de las operaciones que puede realizar una identidad. |

[Consultar autenticación centralizada con OpenLDAP](../administracion/openldap.md)

### Redes y comunicaciones

| Término | Definición |
| :--- | :--- |
| Dirección IP | Identificador lógico de una interfaz dentro de una red IP. |
| Dirección MAC | Identificador utilizado en la comunicación de nivel de enlace. |
| Subred | División lógica de una red IP. |
| CIDR | Notación que representa la longitud de un prefijo de red IP. |
| Puerta de enlace | Dispositivo que permite enviar tráfico hacia otras redes. |
| NAT | Mecanismo de traducción de direcciones de red. |
| DHCP | Protocolo de configuración automática de parámetros de red. |
| DORA | Secuencia habitual de mensajes Discover, Offer, Request y Acknowledge. |
| Pool | Conjunto de direcciones disponibles para asignación dinámica. |
| Lease | Concesión temporal de una dirección DHCP. |
| DHCP Relay | Agente que retransmite mensajes DHCP entre redes. |
| DNS | Sistema distribuido de nombres de dominio. |
| DDNS | Mecanismo de actualización dinámica de información DNS. |
| FQDN | Nombre de dominio completamente cualificado. |
| TTL | Tiempo durante el cual puede conservarse un registro DNS en caché, según el contexto estudiado. |
| SSH | Protocolo de acceso remoto cifrado. |
| SMB | Protocolo de acceso a recursos compartidos en red. |
| NFS | Protocolo de acceso a sistemas de archivos a través de la red. |

[Consultar redes y DHCP](../redes-seguridad/redes-dhcp.md) · [Consultar DNS](../redes-seguridad/dns.md)

### Seguridad y mantenimiento

| Término | Definición |
| :--- | :--- |
| Cortafuegos | Mecanismo que controla el tráfico de red mediante reglas. |
| UFW | Herramienta que facilita la configuración de un cortafuegos en Linux. |
| TLS | Protocolo criptográfico que protege las comunicaciones. |
| Hash | Resultado de una función que transforma datos en una representación de longitud determinada. |
| Malware | Software desarrollado o utilizado con fines maliciosos. |
| Troyano | Programa aparentemente legítimo que oculta una actividad maliciosa. |
| Ransomware | Amenaza que restringe el acceso a información o sistemas con fines de extorsión. |
| Rootkit | Herramientas destinadas a ocultar actividades o accesos no autorizados. |
| Backup | Copia de seguridad destinada a facilitar la recuperación de información. |
| Monitorización | Observación continuada o periódica del estado de los sistemas. |
| cron | Servicio que permite programar tareas periódicas. |

[Consultar ciberseguridad y mantenimiento](../redes-seguridad/ciberseguridad.md)

## Referencias

Las siguientes fuentes complementan las explicaciones, ejemplos y procedimientos incluidos en la documentación.

### Linux, distribuciones y virtualización

- [The Linux Kernel Archives](https://www.kernel.org/){ target="_blank" rel="noopener" }
- [Linux y el sistema GNU](https://www.gnu.org/gnu/linux-and-gnu.es.html){ target="_blank" rel="noopener" }
- [Red Hat: ¿Qué es Linux?](https://www.redhat.com/es/topics/linux/what-is-linux){ target="_blank" rel="noopener" }
- [Documentación oficial de Debian](https://www.debian.org/doc/){ target="_blank" rel="noopener" }
- [Manual de instalación de Debian](https://www.debian.org/releases/stable/installmanual){ target="_blank" rel="noopener" }
- [Guía de referencia de Debian](https://www.debian.org/doc/manuals/debian-reference/){ target="_blank" rel="noopener" }
- [Ubuntu](https://ubuntu.com/){ target="_blank" rel="noopener" }
- [Oracle VirtualBox](https://www.virtualbox.org/){ target="_blank" rel="noopener" }

### Sistema de archivos y administración

- [Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/fhs.shtml){ target="_blank" rel="noopener" }
- [Manual de GNU Bash](https://www.gnu.org/software/bash/manual/){ target="_blank" rel="noopener" }
- [GNU Coreutils](https://www.gnu.org/software/coreutils/manual/){ target="_blank" rel="noopener" }
- [Manuales de Debian](https://manpages.debian.org/){ target="_blank" rel="noopener" }
- [Documentación de sudo](https://www.sudo.ws/docs/){ target="_blank" rel="noopener" }
- [Documentación de systemd](https://www.freedesktop.org/software/systemd/man/){ target="_blank" rel="noopener" }

### Aplicaciones empresariales

- [LibreOffice](https://www.libreoffice.org/){ target="_blank" rel="noopener" }
- [ONLYOFFICE](https://www.onlyoffice.com/){ target="_blank" rel="noopener" }
- [Thunderbird](https://www.thunderbird.net/){ target="_blank" rel="noopener" }
- [Mozilla Firefox](https://www.mozilla.org/firefox/){ target="_blank" rel="noopener" }
- [GIMP](https://www.gimp.org/){ target="_blank" rel="noopener" }
- [VLC](https://www.videolan.org/){ target="_blank" rel="noopener" }

### Directorios y autenticación

- [Documentación oficial de OpenLDAP](https://www.openldap.org/doc/){ target="_blank" rel="noopener" }
- [Integración LDAP y NSS en Debian](https://wiki.debian.org/LDAP/NSS){ target="_blank" rel="noopener" }
- [Integración LDAP y PAM en Debian](https://wiki.debian.org/LDAP/PAM){ target="_blank" rel="noopener" }

### Redes y servicios de comunicación

- [Configuración de red en Debian](https://wiki.debian.org/NetworkConfiguration){ target="_blank" rel="noopener" }
- [NetworkManager](https://networkmanager.dev/){ target="_blank" rel="noopener" }
- [RFC 2131: DHCP](https://datatracker.ietf.org/doc/html/rfc2131){ target="_blank" rel="noopener" }
- [RFC 2132: Opciones DHCP](https://datatracker.ietf.org/doc/html/rfc2132){ target="_blank" rel="noopener" }
- [Documentación de Kea DHCP](https://kea.readthedocs.io/){ target="_blank" rel="noopener" }
- [RFC 1034: Conceptos de DNS](https://datatracker.ietf.org/doc/html/rfc1034){ target="_blank" rel="noopener" }
- [RFC 1035: Implementación de DNS](https://datatracker.ietf.org/doc/html/rfc1035){ target="_blank" rel="noopener" }
- [RFC 2606: Dominios reservados para pruebas](https://datatracker.ietf.org/doc/html/rfc2606){ target="_blank" rel="noopener" }
- [Documentación de BIND9](https://bind9.readthedocs.io/){ target="_blank" rel="noopener" }
- [OpenSSH](https://www.openssh.com/){ target="_blank" rel="noopener" }
- [Samba](https://www.samba.org/){ target="_blank" rel="noopener" }

### Seguridad y mantenimiento

- [Seguridad en Debian](https://www.debian.org/security/){ target="_blank" rel="noopener" }
- [Proyecto Netfilter](https://www.netfilter.org/){ target="_blank" rel="noopener" }
- [Documentación de ClamAV](https://docs.clamav.net/){ target="_blank" rel="noopener" }
- [Documentación de rsync](https://rsync.samba.org/documentation.html){ target="_blank" rel="noopener" }
- [Instituto Nacional de Ciberseguridad (INCIBE)](https://www.incibe.es/){ target="_blank" rel="noopener" }

### Recursos complementarios

- [Comparativa entre Windows y Linux — IONOS](https://www.ionos.es/digitalguide/servidores/know-how/linux-vs-windows-el-gran-cuadro-comparativo/){ target="_blank" rel="noopener" }
- [Diferencias entre Windows y Linux — GoDaddy](https://www.godaddy.com/resources/latam/tecnologia/linux-vs-windows-diferencias){ target="_blank" rel="noopener" }
- [Guía básica de gestión de archivos — Contabo](https://contabo.com/blog/es/guia-basica-para-navegar-y-gestionar-archivos-en-linux/){ target="_blank" rel="noopener" }
- [Diferencias entre Windows y Linux — PcComponentes](https://www.pccomponentes.com/blog/diferencias-entre-windows-y-linux){ target="_blank" rel="noopener" }

### Elaboración y publicación de la documentación

- [MkDocs](https://www.mkdocs.org/){ target="_blank" rel="noopener" }
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/){ target="_blank" rel="noopener" }
- [Markdown](https://www.markdownguide.org/){ target="_blank" rel="noopener" }
- [Mermaid](https://mermaid.js.org/){ target="_blank" rel="noopener" }
- [Documentación oficial de Git](https://git-scm.com/doc){ target="_blank" rel="noopener" }
- [GitHub Docs](https://docs.github.com/es){ target="_blank" rel="noopener" }
- [GitHub Pages](https://docs.github.com/es/pages){ target="_blank" rel="noopener" }

!!! info "Elaboración de la guía"

    Esta documentación combina explicaciones técnicas, prácticas realizadas en máquinas virtuales y escenarios de referencia elaborados con fines formativos.

    Las fuentes anteriores permiten consultar información adicional y ampliar los procedimientos incluidos en la guía.

[Volver a la página de inicio](../index.md)