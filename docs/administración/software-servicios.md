# Software y servicios

En un entorno empresarial Linux, administrar bien el software y los servicios en segundo plano garantiza que el sistema esté actualizado, tenga las herramientas necesarias instaladas y mantenga activos los demonios críticos sin interrupciones.

## Gestión de paquetes con APT

En distribuciones basadas en Debian, `apt` permite actualizar la lista de paquetes, aplicar mejoras de seguridad e instalar o retirar programas desde la terminal.

```bash
# Actualizar la lista de paquetes disponibles
sudo apt update

# Instalar un paquete concreto
sudo apt install nombre-paquete

# Eliminar un paquete que ya no se utiliza
sudo apt remove nombre-paquete
```

En el trabajo diario y al preparar equipos para la empresa, también conviene conocer cómo aplicar actualizaciones, limpiar paquetes huérfanos y buscar software o comprobar qué está instalado:

```bash
# Actualizar los paquetes instalados a sus versiones disponibles
sudo apt upgrade

# Buscar paquetes en los repositorios o ver detalles de uno concreto
apt search nombre-paquete
apt show nombre-paquete

# Eliminar dependencias que ya no son necesarias y limpiar caché descargada
sudo apt autoremove
sudo apt clean
```

| Comando `apt` | Función principal | Cuándo utilizarlo |
| :--- | :--- | :--- |
| `sudo apt update` | Sincroniza el índice local con los repositorios| Antes de instalar o actualizar software |
| `sudo apt upgrade` | Actualiza los paquetes instalados | Mantenimiento periódico o parches de seguridad |
| `sudo apt install <paquete>` | Descarga e instala un programa y sus dependencias | Al desplegar herramientas o servicios |
| `sudo apt remove <paquete>` | Desinstala el paquete conservando configuraciones | Al retirar software que ya no se usa |
| `sudo apt autoremove` | Borra dependencias residuales no requeridas | Tras desinstalar paquetes o limpiar el sistema |

??? note "Diferencia entre `apt remove` y `apt purge`"
    `sudo apt remove <paquete>` elimina los archivos del programa pero mantiene los archivos de configuración en `/etc` por si vuelves a instalarlo; `sudo apt purge <paquete>` borra también esos archivos de configuración.

## Control de servicios con `systemd`

La mayoría de distribuciones Linux actuales utilizan `systemd` para iniciar y gestionar servicios (como servidores web, servicios de red o demonios del sistema).

```bash
# Consultar el estado de un servicio
systemctl status ssh

# Reiniciar o iniciar un servicio tras modificar su configuración
sudo systemctl restart ssh
```

Además de consultar el estado y reiniciar, en la administración de servicios es habitual detenerlos, habilitarlos o deshabilitarlos en el arranque del sistema, y listar las unidades activas o con fallo:

```bash
# Iniciar, detener o recargar la configuración de un servicio sin cortarlo (si lo soporta)
sudo systemctl start nombre-servicio
sudo systemctl stop nombre-servicio
sudo systemctl reload nombre-servicio

# Habilitar o deshabilitar el inicio automático del servicio al arrancar el equipo
sudo systemctl enable nombre-servicio
sudo systemctl disable nombre-servicio

# Listar servicios activos o detectar unidades que han fallado
systemctl list-units --type=service --state=running
systemctl --failed
```

## Consulta de registros con `journalctl`

Para revisar eventos recientes del sistema o de un servicio concreto sin depender de archivos antiguos que pueden no estar presentes en todas las instalaciones, se utiliza `journalctl`.

```bash
# Ver las últimas 10 líneas del registro sin paginador interactivo
journalctl -n 10 --no-pager

# Consultar registros recientes de un servicio concreto
sudo journalctl -u ssh -n 15 --no-pager
```

Para localizar incidencias con mayor rapidez durante pruebas de red o arranque de servicios, puedes filtrar por franja horaria, nivel de gravedad o seguimiento en tiempo real:

```bash
# Seguir los registros en tiempo real (salir con Ctrl + C)
sudo journalctl -u nombre-servicio -f

# Mostrar mensajes desde el arranque actual o de hoy
journalctl -b --no-pager
journalctl --since today --no-pager

# Filtrar mensajes de error o superiores (err, crit, alert, emerg)
journalctl -p err -n 25 --no-pager
```

!!! tip "Revisión rápida tras un fallo"
    Si un servicio no arranca, revisa primero `systemctl status <nombreservicio>` y después `sudo journalctl -u <nombreservicio> -n 20 --no-pager` para ver el mensaje exacto del error.

## Procesos en ejecución y consumo del sistema

Cuando un programa o servicio consume demasiada memoria o CPU o queda bloqueado, conviene identificar su identificador de proceso (`PID`) antes de actuar sobre él:

```bash
# Listar procesos activos y buscar por nombre
ps aux | grep nombre-proceso

# Observar procesos y consumo de CPU/RAM en tiempo real (salir con q)
top

# Finalizar un proceso por su PID o por nombre si no responde
sudo kill PID
sudo pkill nombre-proceso
```