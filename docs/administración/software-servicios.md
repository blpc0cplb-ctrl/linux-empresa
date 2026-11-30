# Software y servicios

Administrar un equipo Linux en la empresa implica mantener los paquetes al día, controlar los servicios en ejecución y revisar los registros cuando algo no responde como se espera.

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

## Control de servicios con `systemd`

La mayoría de distribuciones Linux actuales utilizan `systemd` para iniciar y gestionar servicios (como servidores web, servicios de red o demonios del sistema).

```bash
# Consultar el estado de un servicio
systemctl status ssh

# Reiniciar o iniciar un servicio tras modificar su configuración
sudo systemctl restart ssh
```

## Consulta de registros con `journalctl`

Para revisar eventos recientes del sistema o de un servicio concreto sin depender de archivos antiguos que pueden no estar presentes en todas las instalaciones, se utiliza `journalctl`.

```bash
# Ver las últimas 10 líneas del registro sin paginador interactivo
journalctl -n 10 --no-pager

# Consultar registros recientes de un servicio concreto
sudo journalctl -u ssh -n 15 --no-pager
```

!!! tip "Revisión rápida tras un fallo"
    Si un servicio no arranca, revisa primero `systemctl status <servicio>` y después `sudo journalctl -u <servicio> -n 20 --no-pager` para ver el mensaje exacto del error.