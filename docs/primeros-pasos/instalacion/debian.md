
# Instalación de Debian paso a paso

Una vez preparada la máquina virtual en VirtualBox, comenzamos la instalación de **Debian GNU/Linux 13 (Trixie)**.

Durante este procedimiento configuraremos el idioma, la red, las cuentas de usuario, el almacenamiento y los componentes necesarios para disponer de un sistema funcional.

La instalación se realiza sobre el disco virtual preparado anteriormente, sin modificar el sistema operativo del equipo anfitrión.

## 1. Inicio del instalador

Iniciamos la máquina virtual con la imagen ISO de Debian asociada a su unidad óptica virtual.

Al arrancar aparece el menú de instalación, desde el que seleccionamos **Graphical install**.

![Menú inicial de instalación de Debian](../../imagenes/instalacion-debian/instalacionGrafica.png)

*Figura 1. Menú inicial del instalador de Debian.*

Esta opción permite iniciar el asistente de instalación gráfica. En nuestro entorno, las pantallas posteriores se mostraron mediante una interfaz de texto, que también permite realizar todas las operaciones necesarias.

!!! info "Instalación gráfica y en modo texto"

    Debian dispone de distintas interfaces para realizar la instalación.

    Aunque su presentación es diferente, ambas permiten configurar los aspectos fundamentales del sistema operativo.

## 2. Configuración del idioma y la localización

En las primeras pantallas seleccionamos los parámetros regionales del sistema.

| Parámetro | Configuración |
|---|---|
| Idioma | Español |
| País | España |
| Distribución del teclado | Español |
| Zona horaria | Península |

Estas opciones permiten adaptar el idioma del sistema, el teclado y la configuración horaria a nuestro entorno de trabajo.

La selección de la zona horaria resulta especialmente importante para que el sistema registre correctamente la fecha y hora de las operaciones.

## 3. Configuración inicial de red

Durante la instalación, Debian detecta el adaptador de red virtual y realiza su configuración inicial mediante DHCP.

En nuestro laboratorio se detectó la interfaz `enp0s3`, conectada a través del adaptador NAT de VirtualBox.

Posteriormente, el instalador solicita el nombre que identificará al equipo.

Introducimos:

`mkdocs`

![Configuración del nombre del equipo](../../imagenes/instalacion-debian/ConfigNombreMaq.png)

*Figura 2. Asignación del nombre de equipo durante la instalación.*

Este nombre se conoce como **hostname** y permite identificar el sistema dentro de su entorno de red.

A continuación, Debian solicita un nombre de dominio. En nuestro caso dejamos el campo vacío, puesto que todavía no hemos configurado ningún dominio para el laboratorio.

!!! info "Hostname y nombre de dominio"

    El hostname identifica a un equipo, mientras que el dominio permite situarlo dentro de un espacio de nombres de red.

    Para realizar nuestras primeras prácticas no es necesario configurar un dominio, aunque posteriormente estudiaremos su utilidad en entornos empresariales.

## 4. Creación de usuarios y contraseñas

Debian solicita configurar las cuentas que se utilizarán para acceder y administrar el sistema.

En primer lugar, aparece la configuración de la cuenta `root`, que dispone de privilegios administrativos completos.

En nuestro laboratorio dejamos vacía su contraseña durante la instalación. De esta forma, Debian deshabilita el acceso directo mediante contraseña a esta cuenta y permite que el primer usuario creado realice tareas administrativas utilizando `sudo`.

Después creamos la cuenta habitual con los siguientes datos:

| Parámetro | Valor |
|---|---|
| Nombre completo | `migration` |
| Nombre de usuario | `migration` |
| Directorio personal | `/home/migration` |
| Nombre del equipo | `mkdocs` |

El instalador solicita también establecer y confirmar una contraseña para el nuevo usuario.

!!! warning "Seguridad de las contraseñas"

    Las contraseñas deben ser seguras y no deben incluirse en capturas, documentos o repositorios.

    En un entorno empresarial, las cuentas administrativas y los permisos de acceso deben configurarse siguiendo las políticas de seguridad de la organización.

Una vez completada la instalación, el usuario podrá abrir una terminal con el siguiente indicador:

`migration@mkdocs:~$`

Este indicador identifica el usuario, el equipo y el directorio de trabajo actual.

## 5. Particionado del disco

El particionado consiste en organizar el espacio de un disco en distintas áreas que el sistema operativo puede utilizar para almacenar archivos y otros datos.

Durante la instalación seleccionamos el método:

**Guiado – utilizar todo el disco.**

Después elegimos el disco virtual presentado por VirtualBox:

`/dev/sda - 43,9 GB ATA VBOX HARDDISK`

Finalmente, seleccionamos el esquema **Todos los ficheros en una partición**, recomendado para instalaciones sencillas.

### Esquema de particiones

El instalador generó la siguiente distribución:

![Esquema de particionado de Debian](../../imagenes/instalacion-debian/esquemaParticionado.png)

*Figura 3. Distribución de las particiones propuesta por el instalador.*

| Partición | Tamaño | Sistema de archivos o uso |
|---|---|---|
| `/dev/sda1` | 41,6 GB | `ext4`, montada en `/` |
| `/dev/sda5` | 2,3 GB | Área de intercambio (*swap*) |

La partición principal utiliza **ext4**, un sistema de archivos habitual en Linux.

Su punto de montaje es `/`, conocido como directorio raíz, desde el que se organiza toda la estructura de archivos del sistema.

La segunda partición se destina al intercambio (*swap*), un espacio del disco que Linux puede utilizar como apoyo a la gestión de memoria.

!!! info "¿Por qué utilizamos una sola partición principal?"

    Este esquema simplifica la instalación y la administración inicial del sistema.

    En entornos empresariales pueden utilizarse esquemas más complejos, con particiones independientes, LVM o cifrado, dependiendo de las necesidades de seguridad y almacenamiento.

### Confirmación del particionado

Después de revisar las particiones, seleccionamos la opción **Finalizar el particionado y escribir los cambios en el disco**.

Debian solicita una última confirmación antes de aplicar las modificaciones.

![Confirmación del particionado](../../imagenes/instalacion-debian/confirmParticionado.png)

*Figura 4. Confirmación de las modificaciones que se aplicarán al disco virtual.*

Verificamos que las operaciones afectan al disco virtual `/dev/sda` y confirmamos la escritura de los cambios.

!!! warning "Comprobar el disco antes de confirmar"

    El formateo elimina los datos que existieran previamente en las particiones seleccionadas.

    Antes de confirmar cualquier particionado es fundamental identificar correctamente el dispositivo de destino.

    En este laboratorio, la operación se realiza sobre el disco virtual creado para Debian.

## 6. Configuración de repositorios

Tras instalar el sistema base, Debian configura el gestor de paquetes APT.

En primer lugar, pregunta si queremos analizar otros medios de instalación. Seleccionamos **No**, porque utilizamos una imagen `netinst` y disponemos de conexión a Internet.

A continuación, configuramos una réplica de red para obtener los paquetes necesarios.

Elegimos España como país y mantenemos el servidor recomendado:

`deb.debian.org`

![Selección de la réplica de Debian](../../imagenes/instalacion-debian/servReplicaDebian.png)

*Figura 5. Selección del servidor de réplica para descargar paquetes.*

Una réplica permite acceder a los paquetes de software disponibles para Debian.

También aparece la configuración de un proxy HTTP. Dejamos este campo vacío, ya que nuestro laboratorio no utiliza un servidor proxy.

!!! info "¿Qué es APT?"

    APT (Advanced Package Tool) es el sistema de gestión de paquetes utilizado habitualmente en Debian.

    Permite instalar, actualizar y eliminar software, gestionando también las dependencias necesarias.

    Aprenderemos a utilizar sus comandos en las prácticas de administración del sistema.

## 7. Selección de programas

Una vez configurados los repositorios, el instalador permite seleccionar diferentes grupos de programas.

Para el laboratorio de Migration elegimos las siguientes opciones:

| Opción | Componente |
|---|---|
| 1 | Entorno de escritorio Debian |
| 2 | GNOME |
| 11 | SSH server |
| 12 | Utilidades estándar del sistema |

![Selección de programas durante la instalación](../../imagenes/instalacion-debian/seleccProgramasInst.png)

*Figura 6. Selección de los componentes que se instalarán en Debian.*

El entorno **GNOME** proporciona una interfaz gráfica desde la que podremos utilizar aplicaciones y administrar determinadas opciones del sistema.

Por otra parte, el servidor **SSH** permitirá realizar conexiones remotas seguras cuando abordemos la administración de equipos a través de la red.

Las utilidades estándar incorporan herramientas habituales para el funcionamiento y la administración básica de Debian.

## 8. Instalación del gestor de arranque GRUB

Después de instalar los componentes seleccionados, Debian solicita configurar el gestor de arranque.

Para ello utilizamos **GRUB (GRand Unified Bootloader)**.

GRUB permite iniciar el sistema operativo instalado, cargando los componentes necesarios durante el arranque.

En nuestro laboratorio confirmamos su instalación y seleccionamos como destino el disco virtual completo:

`/dev/sda`

![Selección del dispositivo para instalar GRUB](../../imagenes/instalacion-debian/instalacionGrub.png)

*Figura 7. Instalación de GRUB en el disco virtual de Debian.*

Al utilizar el disco completo como destino en esta instalación en modo BIOS, permitimos que la máquina virtual arranque Debian desde su propio almacenamiento.

## 9. Finalización de la instalación

Una vez instalado GRUB, Debian completa la configuración del sistema y muestra un mensaje indicando que la instalación ha finalizado.

![Finalización de la instalación de Debian](../../imagenes/instalacion-debian/finalizacionInstalacion.png)

*Figura 8. Confirmación de que la instalación se ha completado.*

Seleccionamos la opción para continuar y reiniciar la máquina virtual.

Tras el reinicio, Debian arranca desde el disco virtual y muestra la pantalla de inicio de sesión, donde podemos acceder con el usuario `migration`.

La aparición del entorno gráfico confirma que el sistema ha arrancado, aunque todavía debemos realizar algunas comprobaciones para verificar el funcionamiento de los componentes instalados.

Estas comprobaciones se desarrollan en el siguiente apartado:

[Continuar con las comprobaciones y la puesta a punto](comprobaciones.md)