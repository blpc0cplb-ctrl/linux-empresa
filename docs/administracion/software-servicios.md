# Software y servicios

La administración del software y de los servicios del sistema constituye una tarea fundamental para mantener los equipos de una empresa actualizados, seguros y operativos.

Linux proporciona diferentes herramientas que permiten instalar aplicaciones, gestionar actualizaciones, controlar servicios en segundo plano y consultar información sobre el funcionamiento del sistema.

En Debian utilizaremos principalmente `apt`, `systemctl` y `journalctl`.

## Gestión de paquetes con APT

En las distribuciones basadas en Debian, APT (Advanced Package Tool) permite gestionar el software instalado en el sistema mediante paquetes.

Un paquete contiene los archivos necesarios para instalar una aplicación o componente del sistema, junto con información sobre su versión y sus dependencias.

Las dependencias son otros paquetes que una aplicación necesita para funcionar correctamente.

### Repositorios de software

Los repositorios son fuentes de software desde las que el sistema puede obtener paquetes y actualizaciones.

APT consulta los repositorios configurados, localiza los paquetes solicitados y gestiona las dependencias necesarias durante su instalación.

```mermaid
flowchart LR
    A["Usuario o administrador"] --> B["APT"]
    B --> C["Repositorios"]
    C --> D["Paquetes y dependencias"]
    D --> E["Sistema Debian"]
```

!!! tip "Instalación segura de software"

    Siempre que sea posible, se recomienda instalar aplicaciones desde los repositorios oficiales o desde fuentes autorizadas por la organización.

    Descargar programas de procedencia desconocida puede comprometer la seguridad del equipo.

### Actualización del sistema

Antes de instalar o actualizar aplicaciones, es recomendable actualizar el índice local de paquetes disponibles.

```bash
sudo apt update
```

Este comando consulta los repositorios y actualiza la información sobre las versiones disponibles, pero no instala las actualizaciones.

Para actualizar los paquetes instalados utilizamos:

```bash
sudo apt upgrade
```

| Comando | Función |
| :--- | :--- |
| `apt update` | Actualiza la información local sobre los paquetes disponibles. |
| `apt upgrade` | Instala las actualizaciones disponibles de los paquetes instalados, dentro de las condiciones de esta operación. |

```mermaid
flowchart TD
    A["apt update"] --> B["Consulta de los repositorios"]
    B --> C["Actualización del índice local"]
    C --> D["apt upgrade"]
    D --> E["Actualización de los paquetes instalados"]
```

!!! note "Actualizaciones en la empresa"

    En los equipos que proporcionan servicios críticos, las actualizaciones deben planificarse teniendo en cuenta sus posibles efectos sobre la disponibilidad del sistema.

### Búsqueda e instalación de aplicaciones

Podemos buscar aplicaciones y consultar sus características antes de instalarlas.

```bash
apt search nombre-paquete
apt show nombre-paquete
```

Por ejemplo, para buscar información sobre el reproductor multimedia VLC:

```bash
apt search vlc
apt show vlc
```

Su instalación se realizaría mediante:

```bash
sudo apt install vlc
```

APT se encarga de descargar el paquete e instalar las dependencias necesarias.

También podemos consultar los paquetes instalados:

```bash
apt list --installed
```

### Eliminación de paquetes

Cuando una aplicación deja de ser necesaria, podemos desinstalarla mediante:

```bash
sudo apt remove nombre-paquete
```

Si también queremos eliminar los archivos de configuración del sistema gestionados por ese paquete, podemos utilizar:

```bash
sudo apt purge nombre-paquete
```

Existen otras operaciones destinadas al mantenimiento del software instalado.

| Comando | Función |
| :--- | :--- |
| `sudo apt remove paquete` | Desinstala el paquete, conservando normalmente sus archivos de configuración. |
| `sudo apt purge paquete` | Desinstala el paquete y elimina sus archivos de configuración gestionados por el sistema de paquetes. |
| `sudo apt autoremove` | Elimina dependencias instaladas automáticamente que ya no son necesarias. |
| `sudo apt clean` | Elimina los paquetes descargados almacenados en la caché local de APT. |

!!! warning "Eliminación de software"

    Antes de confirmar una desinstalación, especialmente mediante `autoremove`, es recomendable revisar la lista de paquetes que serán eliminados.

    La operación `purge` no elimina necesariamente los documentos y las preferencias personales almacenadas en el directorio del usuario.

## Administración de servicios con systemd

Un servicio es un componente del sistema que proporciona una determinada funcionalidad, habitualmente mediante procesos que se ejecutan en segundo plano.

Por ejemplo, un servidor web, un servidor SSH o un servicio de impresión pueden funcionar sin necesidad de que el usuario mantenga abierta una aplicación gráfica.

Debian utiliza `systemd` como sistema de inicio y gestión de servicios.

La herramienta `systemctl` permite consultar y controlar las unidades administradas por `systemd`.

### Consulta del estado de un servicio

Tomando como ejemplo el servicio SSH, podemos consultar su estado mediante:

```bash
systemctl status ssh
```

Este comando permite obtener información sobre:

- El estado actual del servicio.
- Su configuración de inicio automático.
- El identificador de su proceso principal, cuando está disponible.
- Algunos de los últimos mensajes registrados.

Entre los estados que podemos encontrar destacan:

| Estado | Significado |
| :--- | :--- |
| `active` | La unidad se encuentra activa. |
| `inactive` | La unidad no se encuentra activa. |
| `failed` | Se ha producido un fallo en su funcionamiento. |

!!! info "Disponibilidad de los servicios"

    Los ejemplos con SSH requieren que el servidor OpenSSH esté instalado en el equipo.

    No todos los servicios mencionados en esta guía tienen que estar presentes en una instalación básica de Debian.

### Inicio, parada y reinicio

Los administradores pueden controlar el funcionamiento de los servicios mediante los siguientes comandos:

| Comando | Función |
| :--- | :--- |
| `sudo systemctl start servicio` | Inicia el servicio. |
| `sudo systemctl stop servicio` | Detiene el servicio. |
| `sudo systemctl restart servicio` | Reinicia el servicio. |
| `sudo systemctl reload servicio` | Solicita la recarga de su configuración, si el servicio admite esta operación. |
| `systemctl status servicio` | Consulta su estado. |

Por ejemplo, después de modificar y validar la configuración de SSH, podría ser necesario reiniciar el servicio:

```bash
sudo systemctl restart ssh
```

!!! warning "Disponibilidad de los servicios"

    Detener o reiniciar un servicio puede interrumpir temporalmente el acceso de los empleados a los recursos que proporciona.

    En una empresa, estas operaciones deben realizarse de forma controlada y teniendo en cuenta los usuarios afectados.

### Inicio automático de los servicios

Además de controlar su funcionamiento actual, podemos configurar si un servicio debe iniciarse automáticamente al arrancar el sistema.

```bash
sudo systemctl enable ssh
sudo systemctl disable ssh
```

Es importante distinguir entre el estado actual de un servicio y su configuración de inicio.

| Operación | Efecto |
| :--- | :--- |
| `start` | Inicia el servicio en ese momento. |
| `stop` | Detiene el servicio en ese momento. |
| `enable` | Configura su activación automática cuando corresponda durante el arranque. |
| `disable` | Retira esa configuración de activación automática. |

Por tanto, habilitar un servicio mediante `enable` no implica necesariamente iniciarlo inmediatamente.

Para realizar ambas operaciones conjuntamente podemos utilizar:

```bash
sudo systemctl enable --now ssh
```

### Consulta de servicios activos y unidades con errores

Para obtener una visión general de los servicios en ejecución:

```bash
systemctl list-units --type=service --state=running
```

Para localizar unidades que han presentado fallos:

```bash
systemctl --failed
```

Estas consultas resultan especialmente útiles durante el mantenimiento y diagnóstico de equipos empresariales.

## Consulta de registros mediante journalctl

Los registros del sistema, también denominados logs, contienen información sobre eventos, errores y actividades relacionadas con el funcionamiento del equipo.

En sistemas que utilizan `systemd`, el comando `journalctl` permite consultar los registros recopilados por `systemd-journald`.

### Consulta de eventos recientes

Para mostrar las últimas diez entradas del registro accesibles al usuario:

```bash
journalctl -n 10 --no-pager
```

| Opción | Función |
| :--- | :--- |
| `-n 10` | Limita la consulta a las diez últimas entradas. |
| `--no-pager` | Muestra la salida directamente, sin utilizar un paginador interactivo. |

Para acceder a determinados registros del sistema pueden ser necesarios privilegios adicionales.

### Registros de un servicio concreto

Podemos limitar la consulta a los eventos asociados a una unidad determinada.

```bash
sudo journalctl -u ssh -n 15 --no-pager
```

La opción `-u` permite seleccionar la unidad cuyos registros queremos consultar.

### Filtrado y seguimiento de registros

| Comando | Función |
| :--- | :--- |
| `journalctl -b` | Consulta los registros del arranque actual. |
| `journalctl --since today` | Muestra los eventos registrados desde el comienzo del día. |
| `journalctl -p err` | Filtra mensajes de error y de gravedad superior. |
| `sudo journalctl -u ssh -f` | Sigue en tiempo real los registros del servicio SSH. |

Para abandonar el seguimiento en tiempo real podemos utilizar `Ctrl + C`.

### Diagnóstico de incidencias

La combinación de `systemctl` y `journalctl` permite identificar problemas relacionados con los servicios del sistema.

Por ejemplo, si un servicio no funciona correctamente, primero podemos consultar su estado y después revisar los registros asociados.

```bash
systemctl status ssh
sudo journalctl -u ssh -n 20 --no-pager
```

```mermaid
flowchart TD
    A["Incidencia en un servicio"] --> B["Consultar estado con systemctl"]
    B --> C["Revisar registros con journalctl"]
    C --> D["Identificar la posible causa"]
    D --> E["Aplicar la corrección necesaria"]
    E --> F["Verificar el funcionamiento"]
```

!!! tip "Resolución de incidencias"

    Reiniciar un servicio sin investigar previamente el problema puede ocultar temporalmente sus síntomas sin resolver la causa que los ha provocado.

## Procesos en ejecución y consumo de recursos

Un proceso es una instancia de un programa que se encuentra en ejecución.

Linux asigna a cada proceso un identificador numérico denominado PID (Process Identifier), que permite localizarlo y realizar determinadas operaciones sobre él.

### Consulta de procesos

Para obtener información sobre los procesos del sistema podemos utilizar:

```bash
ps aux
```

También podemos buscar procesos relacionados con un nombre determinado:

```bash
ps aux | grep nombre-proceso
```

Otra alternativa es utilizar:

```bash
pgrep -a nombre-proceso
```

Para observar en tiempo real el consumo de recursos del sistema:

```bash
top
```

Esta herramienta muestra información sobre la utilización de la CPU, la memoria y los procesos en ejecución.

Podemos salir de `top` pulsando la tecla `q`.

### Finalización de procesos

Cuando un programa deja de responder, podemos solicitar la finalización de su proceso mediante:

```bash
kill PID
```

Por ejemplo, si el proceso que queremos finalizar tiene el identificador 2500:

```bash
kill 2500
```

También existe la posibilidad de enviar una señal a los procesos que coincidan con un nombre:

```bash
pkill nombre-proceso
```

Por defecto, estos comandos envían una señal de terminación (`SIGTERM`), permitiendo que el proceso pueda finalizar de forma ordenada si responde adecuadamente a ella.

Un usuario ordinario puede actuar sobre sus propios procesos, mientras que para gestionar procesos de otros usuarios pueden ser necesarios privilegios administrativos.

!!! warning "Finalización de procesos"

    Antes de finalizar un proceso, debemos identificarlo correctamente y comprobar su función.

    No es recomendable terminar procesos del sistema sin conocer las consecuencias, ya que podrían verse afectados otros programas o servicios.

    Cuando se trate de un servicio gestionado mediante systemd, es preferible administrarlo con `systemctl`.

## Equivalencias entre Windows y Linux

Los administradores procedentes de Windows pueden encontrar herramientas que realizan funciones semejantes en Linux.

| Tarea | Herramienta habitual en Windows | Herramienta en Linux |
| :--- | :--- | :--- |
| Instalación de software | Microsoft Store, winget o instaladores | APT |
| Actualizaciones | Windows Update | APT para los paquetes gestionados por el sistema |
| Gestión de servicios | Consola de servicios (`services.msc`) | `systemctl` |
| Consulta de eventos | Visor de eventos | `journalctl` |
| Gestión de procesos | Administrador de tareas | `ps`, `top`, `pgrep` |
| Finalización de procesos | Administrador de tareas o taskkill | `kill`, `pkill` |

Aunque estas herramientas no son completamente equivalentes, conocer sus funciones facilita la adaptación de los administradores al nuevo entorno.

## Buenas prácticas empresariales

- Instalar aplicaciones desde fuentes de confianza.
- Mantener actualizado el sistema operativo y sus aplicaciones.
- Revisar las dependencias antes de eliminar paquetes.
- Mantener activos únicamente los servicios necesarios.
- Consultar los registros antes de intervenir ante una incidencia.
- Planificar las operaciones que puedan afectar a la disponibilidad.
- Documentar los cambios realizados sobre el sistema.

## Documentación de consulta

Linux proporciona manuales que permiten consultar las opciones y el funcionamiento de las herramientas estudiadas.

```bash
man apt
man systemctl
man journalctl
man ps
man kill
```

También podemos consultar las siguientes referencias:

- [Documentación oficial de Debian](https://www.debian.org/doc/)
- [Manuales de Debian](https://manpages.debian.org/)
- [Documentación de systemd](https://www.freedesktop.org/software/systemd/man/)

[Continuar con la autenticación centralizada mediante OpenLDAP](openldap.md)