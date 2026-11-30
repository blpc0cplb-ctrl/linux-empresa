
# Comprobaciones y puesta a punto de Debian

Una vez finalizada la instalación de Debian, es importante realizar una serie de comprobaciones para verificar que el sistema funciona correctamente y dispone de los componentes necesarios para comenzar a trabajar.

En este apartado revisaremos la configuración de nuestro laboratorio de **Migration**, utilizando principalmente comandos de terminal y algunas herramientas de VirtualBox.

También realizaremos las primeras tareas de mantenimiento y crearemos un punto de recuperación antes de continuar con las prácticas.

## 1. Primer inicio de sesión

Después de completar la instalación y reiniciar la máquina virtual, Debian muestra la pantalla de inicio de sesión.

Accedemos utilizando la cuenta `migration` y la contraseña establecida durante la instalación.

Una vez autenticados, se inicia el entorno de escritorio **GNOME**, desde el que podemos acceder a las aplicaciones, los archivos y las herramientas de configuración del sistema.

![Escritorio inicial de Debian](../../imagenes/instalacion-debian/escritorioInicialDebian.png)

*Figura 1. Entorno de escritorio GNOME tras iniciar sesión en Debian.*

Para realizar las siguientes comprobaciones utilizaremos la terminal.

Podemos abrirla desde el menú de aplicaciones de GNOME, buscando **Terminal**.

## 2. Identificación del sistema

Antes de comenzar a administrar un equipo, conviene identificar el usuario con el que estamos trabajando, el nombre de la máquina y la versión del sistema operativo.

Para ello ejecutamos los siguientes comandos:

```bash
whoami
hostname
cat /etc/os-release
pwd
```

![Comprobaciones iniciales del sistema](../../imagenes/comprobaciones-iniciales/comandosIniciales.png)

*Figura 2. Identificación del usuario, equipo, sistema operativo y directorio de trabajo.*

Los resultados obtenidos se resumen en la siguiente tabla:

| Comando | Función | Resultado |
|---|---|---|
| `whoami` | Muestra el usuario actual. | `migration` |
| `hostname` | Muestra el nombre del equipo. | `mkdocs` |
| `cat /etc/os-release` | Consulta información sobre la distribución instalada. | Debian GNU/Linux 13 (Trixie) |
| `pwd` | Muestra la ruta del directorio de trabajo actual. | `/home/migration` |

En el archivo `/etc/os-release` también observamos el valor `DEBIAN_VERSION_FULL=13.8`.

Aunque utilizamos una imagen ISO de Debian 13.7, el sistema instalado se identifica como Debian 13.8. Durante la instalación se configuraron repositorios de red, desde los que pudieron obtenerse paquetes actualizados.

!!! info "¿Qué representa el indicador de la terminal?"

    En nuestro laboratorio aparece el siguiente indicador:

    `migration@mkdocs:~$`

    Sus elementos representan:

    - `migration`: usuario que ha iniciado sesión.
    - `mkdocs`: nombre del equipo.
    - `~`: directorio personal del usuario.
    - `$`: indicador habitual de una sesión de usuario sin privilegios de superusuario.

    Esta información resulta útil para identificar el contexto en el que ejecutamos los comandos.

## 3. Comprobación de los permisos administrativos

En Linux, los usuarios pueden pertenecer a distintos grupos que permiten organizar y controlar determinados permisos.

Durante la instalación configuramos la cuenta `migration` para utilizarla como usuario habitual y realizar tareas administrativas mediante `sudo`.

### 3.1. Consultar los grupos del usuario

Ejecutamos:

```bash
id -nG
```

Este comando muestra los nombres de los grupos a los que pertenece el usuario actual.

![Grupos del usuario migration](../../imagenes/comprobaciones-iniciales/comprobarGruposUsuario.png)

*Figura 3. Consulta de los grupos del usuario migration.*

Entre los grupos obtenidos aparece `sudo`, lo que indica que nuestro usuario pertenece al grupo que habitualmente permite ejecutar operaciones administrativas en Debian.

### 3.2. Validar el uso de sudo

Para comprobar que podemos utilizar `sudo`, ejecutamos:

```bash
sudo -v
```

El sistema solicita la contraseña del usuario `migration`.

Después de introducirla correctamente, el comando finaliza sin mostrar errores.

Esto confirma que el usuario puede validar sus credenciales para realizar tareas administrativas mediante `sudo`.

!!! info "Diferencia entre root y sudo"

    `root` es la cuenta de superusuario de Linux y dispone de privilegios administrativos completos.

    Por su parte, `sudo` permite a un usuario autorizado ejecutar comandos con privilegios elevados.

    De esta manera, podemos realizar las tareas cotidianas con permisos normales y utilizar privilegios administrativos únicamente cuando sean necesarios.

## 4. Comprobación de la configuración de red

Para consultar las interfaces de red y sus direcciones IP ejecutamos:

```bash
ip -br address
```

La opción `-br` muestra la información de forma abreviada, facilitando su lectura.

![Configuración inicial de red de Debian](../../imagenes/comprobaciones-iniciales/configRedInicial.png)

*Figura 4. Consulta de las interfaces de red y sus direcciones IP.*

En nuestro laboratorio observamos las siguientes interfaces:

| Interfaz | Estado | Dirección IPv4 | Función |
|---|---|---|---|
| `lo` | UNKNOWN | `127.0.0.1/8` | Interfaz de bucle local (*loopback*). |
| `enp0s3` | UP | `10.0.2.15/24` | Adaptador de red virtual conectado mediante NAT. |

La interfaz `lo` permite que el sistema se comunique consigo mismo.

La interfaz `enp0s3` corresponde al adaptador virtual que Debian detectó durante la instalación. Su estado `UP` indica que se encuentra activada.

La dirección `10.0.2.15/24` es coherente con la configuración NAT utilizada en VirtualBox.

También aparecen direcciones IPv6, que se estudiarán posteriormente al abordar la configuración de redes.

!!! note "Dirección IP y conectividad"

    Que una interfaz disponga de dirección IP no garantiza por sí solo que exista conexión a Internet.

    Para comprobar la comunicación con redes externas realizaremos una prueba adicional.

## 5. Comprobación de la conectividad

Para verificar la comunicación con un servidor externo ejecutamos:

```bash
ping -c 4 deb.debian.org
```

El comando `ping` envía solicitudes ICMP a un destino y permite comprobar si recibe respuestas.

La opción `-c 4` limita el envío a cuatro solicitudes.

![Comprobación de conectividad mediante ping](../../imagenes/comprobaciones-iniciales/comprobacionConexInternet.png)

*Figura 5. Prueba de conectividad con un servidor de Debian.*

En nuestro laboratorio obtuvimos los siguientes resultados:

| Parámetro | Resultado |
|---|---|
| Servidor consultado | `deb.debian.org` |
| Dirección IPv4 resuelta | `151.101.134.132` |
| Paquetes transmitidos | 4 |
| Paquetes recibidos | 4 |
| Pérdida de paquetes | 0 % |
| Tiempo medio de respuesta | 17,741 ms |

El resultado confirma que Debian pudo resolver el nombre del servidor mediante DNS y comunicarse con él a través de la red.

La ausencia de pérdidas durante esta prueba indica que las cuatro solicitudes enviadas recibieron respuesta.

!!! tip "Interpretación de ping"

    Una respuesta correcta permite comprobar la conectividad con un destino que acepta solicitudes ICMP.

    Sin embargo, algunos servidores bloquean este tipo de tráfico. Por ello, la ausencia de respuesta no significa necesariamente que no exista conexión a Internet.

## 6. Comprobación del servidor SSH

Durante la instalación seleccionamos el componente **SSH server**, destinado a permitir conexiones remotas seguras.

Antes de utilizarlo, comprobamos que el servicio está instalado y funcionando.

### 6.1. Consultar el estado del servicio

Ejecutamos:

```bash
systemctl is-active ssh
```

El resultado obtenido es:

```text
active
```

Esto indica que el servicio SSH se encuentra actualmente en ejecución.

### 6.2. Comprobar el inicio automático

A continuación ejecutamos:

```bash
systemctl is-enabled ssh
```

Obtenemos:

```text
enabled
```

Este resultado indica que el servicio está habilitado para iniciarse automáticamente durante el arranque del sistema.

![Estado e inicio automático del servidor SSH](../../imagenes/comprobaciones-iniciales/estado&inicioSSH.png)

*Figura 6. Comprobación del estado y del inicio automático del servicio SSH.*

Es importante diferenciar ambos conceptos:

| Estado | Significado |
|---|---|
| `active` | El servicio está ejecutándose actualmente. |
| `enabled` | El servicio está habilitado para iniciarse automáticamente. |

!!! note "Conexiones remotas mediante SSH"

    Estas comprobaciones confirman el estado del servicio, pero todavía no hemos realizado una conexión remota desde otro equipo.

    Como nuestra máquina virtual utiliza NAT, para establecer determinadas conexiones entrantes será necesario configurar un mecanismo de acceso adecuado, como el reenvío de puertos.

    Este procedimiento se abordará más adelante, al estudiar la administración remota de sistemas.

## 7. Creación de una instantánea inicial

Una vez comprobado el funcionamiento del sistema, resulta conveniente conservar un punto de recuperación antes de modificar su configuración.

Para ello utilizamos la función **Instantáneas (Snapshots)** de Oracle VirtualBox.

En primer lugar, apagamos Debian correctamente mediante:

```bash
sudo poweroff
```

Después, desde el administrador de VirtualBox, seleccionamos la máquina virtual y accedemos al apartado **Instantáneas**.

Creamos una instantánea con el siguiente nombre:

`Debian13_InstalacionInicial`

Esta instantánea conserva el estado inicial del laboratorio, con Debian instalado, el escritorio GNOME y los servicios y configuraciones comprobados.

![Instantánea inicial de Debian en VirtualBox](../../imagenes/comprobaciones-iniciales/comprobacionSnapshotInstInicial.png)

*Figura 7. Instantánea inicial de Debian creada en VirtualBox.*

La instantánea se realizó antes de ejecutar los comandos de actualización del sistema.

De esta manera, podremos regresar a ese estado si alguna práctica posterior provoca cambios no deseados.

!!! warning "Las instantáneas no sustituyen a las copias de seguridad"

    Una instantánea permite recuperar un estado anterior de la máquina virtual, pero depende de los archivos que forman parte de ella.

    Por tanto, no constituye una copia de seguridad independiente y no protege completamente frente a la pérdida de los archivos de la máquina virtual.

## 8. Actualización inicial del sistema

Una vez creada la instantánea, iniciamos nuevamente Debian y accedemos con el usuario `migration`.

A continuación, comprobamos que el sistema dispone de las actualizaciones ofrecidas por los repositorios configurados.

### 8.1. Actualizar la información de los paquetes

Ejecutamos:

```bash
sudo apt update
```

Este comando consulta los repositorios y actualiza la información local sobre los paquetes y sus versiones disponibles.

No instala directamente las nuevas versiones de los programas.

![Actualización de la información de paquetes](../../imagenes/comprobaciones-iniciales/actualizacionDebian.png)

*Figura 8. Comprobación de los repositorios mediante apt update.*

En nuestro laboratorio se consultaron los repositorios de Debian 13 correspondientes a:

| Repositorio | Función |
|---|---|
| `trixie` | Paquetes de la distribución estable. |
| `trixie-security` | Actualizaciones de seguridad. |
| `trixie-updates` | Determinadas actualizaciones para la distribución estable. |

El resultado mostró:

`Todos los paquetes están actualizados.`

Esto indica que, según la información de APT, no existían actualizaciones pendientes.

### 8.2. Consultar los paquetes actualizables

Para comprobar qué paquetes disponen de una versión más reciente ejecutamos:

```bash
apt list --upgradable
```

En nuestro caso, el comando no mostró paquetes pendientes de actualización.

### 8.3. Aplicar las actualizaciones disponibles

Por último, ejecutamos:

```bash
sudo apt upgrade
```

Este comando permite actualizar los paquetes instalados según la información disponible en los repositorios y las reglas de actualización de APT.

![Comprobación final de actualizaciones](../../imagenes/comprobaciones-iniciales/actualizacionPaquetes.png)

*Figura 9. Resultado de la comprobación y actualización de paquetes.*

El resultado obtenido fue:

```text
Upgrading: 0, Installing: 0, Removing: 0, Not Upgrading: 0
```

Esto indica que no fue necesario actualizar, instalar ni eliminar ningún paquete durante esta operación.

Por tanto, el sistema se encontraba actualizado según los repositorios configurados en ese momento.

!!! tip "Actualizaciones en entornos empresariales"

    Mantener actualizados los sistemas ayuda a corregir errores y vulnerabilidades de seguridad.

    Sin embargo, en equipos que proporcionan servicios a una organización, conviene planificar las actualizaciones y valorar su impacto sobre la disponibilidad y el funcionamiento de las aplicaciones.

## 9. Resultado de las comprobaciones

Las pruebas realizadas permiten confirmar que Debian se ha instalado correctamente y dispone de un entorno funcional para continuar con las actividades de aprendizaje.

Se han verificado el usuario y el nombre del equipo, la versión del sistema operativo, los permisos administrativos, la configuración de red, la conectividad externa y el funcionamiento del servidor SSH.

También se ha creado una instantánea inicial y se ha comprobado el estado de las actualizaciones mediante APT.

Con estas verificaciones completadas, el laboratorio de **Migration** queda preparado para comenzar a trabajar con la terminal y realizar operaciones de administración de archivos y directorios.

[Continuar con los primeros pasos en la terminal](../terminal/index.md)