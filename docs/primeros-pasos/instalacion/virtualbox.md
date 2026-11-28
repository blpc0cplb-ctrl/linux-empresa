
# Preparación de la máquina virtual en VirtualBox

Antes de instalar Debian, es necesario preparar el entorno donde se ejecutará el sistema operativo.

Para ello utilizaremos **Oracle VirtualBox**, una herramienta de virtualización que permite crear máquinas virtuales y ejecutar otros sistemas operativos dentro de nuestro equipo habitual.

En el laboratorio de **Migration**, utilizaremos una máquina virtual con Debian para realizar las prácticas sin necesidad de instalar Linux directamente sobre el equipo físico de trabajo.

## 1. Preparación de la imagen de instalación

El primer paso consiste en obtener una imagen ISO de Debian desde su [página oficial](https://www.debian.org/distrib/).

En nuestro laboratorio se ha utilizado el siguiente archivo:

`debian-13.7.0-amd64-netinst.iso`

Esta imagen corresponde a Debian 13 (Trixie), para sistemas de 64 bits, y utiliza el instalador de red (*netinst*).

La imagen *netinst* contiene los componentes básicos para iniciar la instalación, mientras que otros paquetes pueden descargarse desde los repositorios de Debian mediante una conexión a Internet.

!!! info "¿Qué es una imagen ISO?"

    Es un archivo que contiene una copia de un medio de instalación. VirtualBox permite utilizarlo como una unidad óptica virtual desde la que arrancar e instalar el sistema operativo.

## 2. Creación de la máquina virtual

Abrimos Oracle VirtualBox y seleccionamos la opción **Nueva** para comenzar la creación de una máquina virtual.

Introducimos los siguientes datos:

| Parámetro | Configuración |
|---|---|
| Nombre | `Debian-LinuxEmpresa-Migration` |
| Sistema operativo | Linux |
| Distribución | Debian de 64 bits |
| Imagen ISO | `debian-13.7.0-amd64-netinst.iso` |

También seleccionamos la ubicación donde se almacenarán los archivos de la máquina virtual.

Durante la creación, desactivamos la opción de **instalación desatendida (Unattended Installation)**.

De esta manera, podremos realizar manualmente el proceso de instalación de Debian, configurando el idioma, los usuarios, las particiones y los componentes que necesitamos.

!!! tip "Instalación manual y desatendida"

    La instalación manual permite al usuario decidir los parámetros del sistema durante el proceso.

    En una instalación desatendida, gran parte de estas decisiones se establece previamente para que el instalador pueda ejecutarse con menos intervención.

    Para este laboratorio utilizaremos la instalación manual, ya que nos permitirá conocer las principales fases del procedimiento.

## 3. Asignación de recursos de hardware

Una vez definida la máquina virtual, configuramos los recursos que utilizará.

En nuestro laboratorio hemos asignado:

| Recurso | Configuración |
|---|---|
| Memoria RAM | 4096 MB |
| Procesadores virtuales | 2 |

![Configuración de memoria y procesadores en VirtualBox](../../imagenes/instalacion-debian/VirtualHardware.png)

*Figura 1. Asignación de memoria RAM y procesadores virtuales.*

La memoria RAM permite que el sistema operativo y sus aplicaciones dispongan de espacio de trabajo durante su ejecución.

Por su parte, los procesadores virtuales representan la capacidad de procesamiento que VirtualBox asigna a la máquina.

La configuración elegida resulta adecuada para comenzar a trabajar con Debian y el entorno de escritorio GNOME en nuestro laboratorio.

!!! warning "Asignación de recursos"

    Los recursos destinados a la máquina virtual también son utilizados por el equipo anfitrión mientras está funcionando.

    Por ello, es importante asignar una cantidad de memoria y procesadores adecuada, sin comprometer el rendimiento del sistema principal.

## 4. Configuración del disco virtual

A continuación, creamos el disco en el que se instalará Debian.

Hemos utilizado un disco virtual con una capacidad configurada de aproximadamente **40,9 GiB**, equivalente a unos 43,9 GB.

![Configuración del disco virtual en VirtualBox](../../imagenes/instalacion-debian/VirtualHardDisk.png)

*Figura 2. Creación y configuración del disco virtual.*

El disco se configura con asignación dinámica, de manera que el archivo que lo representa puede aumentar de tamaño conforme se almacenen datos, hasta alcanzar la capacidad máxima establecida.

Esto permite aprovechar mejor el espacio disponible en el equipo anfitrión.

!!! info "¿Qué diferencia hay entre un disco dinámico y uno de tamaño fijo?"

    Un disco de asignación dinámica aumenta el espacio que ocupa físicamente conforme se utiliza.

    En cambio, un disco de tamaño fijo reserva desde su creación el espacio configurado.

    En ambos casos, el sistema operativo invitado utiliza un disco virtual con la capacidad que se le ha asignado.

## 5. Configuración del adaptador de red

Antes de iniciar la instalación, accedemos a la configuración de la máquina virtual y seleccionamos el apartado **Red**.

En nuestro laboratorio utilizaremos el modo **NAT (Network Address Translation)**.

![Configuración del adaptador de red NAT](../../imagenes/instalacion-debian/VMConfigRed.png)

*Figura 3. Configuración del adaptador de red en modo NAT.*

El modo NAT permite que la máquina virtual utilice la conexión del equipo anfitrión para comunicarse con redes externas, sin necesitar una dirección propia dentro de la red física local.

Esta configuración resulta adecuada para nuestra instalación, ya que necesitaremos descargar paquetes desde los repositorios de Debian.

Posteriormente, también nos permitirá comprobar la conectividad del sistema mediante comandos de Linux.

!!! note "Acceso remoto a la máquina virtual"

    Aunque NAT permite establecer conexiones hacia el exterior, las conexiones iniciadas desde otros equipos hacia la máquina virtual requieren una configuración adicional.

    Más adelante estudiaremos alternativas como el reenvío de puertos o el uso de otros adaptadores de red para realizar prácticas de administración remota mediante SSH.

## 6. Inicio de la instalación

Una vez configurados los recursos, el disco y la red, comprobamos que la imagen ISO de Debian está asociada a la unidad óptica virtual.

Después, iniciamos la máquina desde VirtualBox.

Si todo está configurado correctamente, aparecerá el menú de instalación de Debian, desde el que podremos comenzar el proceso.

En nuestro laboratorio seleccionaremos la opción **Graphical install** para iniciar el instalador.

El procedimiento completo se desarrolla en el siguiente apartado:

[Continuar con la instalación de Debian](debian.md)