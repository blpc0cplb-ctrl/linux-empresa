# Redes y DHCP

Antes de configurar servicios de red es imprescindible comprobar cómo están nombradas las interfaces, qué direcciones IP tienen asignadas y si existe conectividad hacia el destino esperado.

## Comprobación básica de red

Desde la terminal podemos inspeccionar las interfaces activas, la tabla de rutas y la respuesta de otros equipos en la red.

```bash
# Mostrar interfaces y direcciones IP asignadas
ip a

# Ver la ruta por defecto (puerta de enlace)
ip route

# Comprobar conectividad básica
ping -c 4 192.168.10.1
```

## Funcionamiento del servidor DHCP

El protocolo **DHCP** permite asignar automáticamente direcciones IP, máscara de subred, puerta de enlace y otros parámetros de red a los equipos cliente, evitando configuraciones manuales repetitivas y reduciendo errores de duplicidad de IP.

En una red interna de pruebas (por ejemplo, `192.168.10.0/24`), el servidor suele tener una IP estática definida dentro del rango de la red y entrega direcciones dinámicas dentro de un margen reservado para clientes.

```text
# Ejemplo orientativo de ámbito en /etc/dhcp/dhcpd.conf
subnet 192.168.10.0 netmask 255.255.255.0 {
    range 192.168.10.11 192.168.10.45;
    option routers 192.168.10.1;
    option subnet-mask 255.255.255.0;
}
```

!!! warning "Control de la interfaz de escucha"
    Si el equipo tiene más de una interfaz de red, asegúrate de indicar en la configuración del servicio DHCP la interfaz de la red interna para no interferir con otras redes.

## Verificación del servicio

Tras guardar la configuración y reiniciar el servicio, conviene comprobar que el demonio sigue activo y no registra errores:

```bash
sudo systemctl status isc-dhcp-server
sudo journalctl -u isc-dhcp-server -n 15 --no-pager
```