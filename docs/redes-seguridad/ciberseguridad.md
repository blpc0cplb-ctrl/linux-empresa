# Ciberseguridad

Una migración a Linux mejora la base de seguridad si se acompaña de buenas prácticas de administración: mantener el sistema actualizado, reducir los servicios expuestos y aplicar control de acceso.

## Cortafuegos y control de tráfico

Limitar el tráfico entrante únicamente a lo necesario reduce la superficie de exposición del equipo frente a conexiones no autorizadas. En sistemas Debian/Ubuntu, `ufw` ofrece una forma sencilla de gestionar reglas básicas de cortafuegos.

```bash
# Ver el estado actual del cortafuegos
sudo ufw status verbose

# Permitir acceso SSH y activar UFW
sudo ufw allow ssh
sudo ufw enable
```

## Buenas prácticas en el puesto y el servidor

- **Actualizaciones periódicas:** aplicar parches de seguridad con regularidad evita mantener vulnerabilidades corregidas en paquetes del sistema.
- **Principio de mínimo privilegio:** usar cuentas normales para el trabajo diario y reservar `sudo` para tareas administrativas concretas.
- **Acceso remoto cuidado:** proteger el acceso por `SSH` mediante contraseñas robustas o autenticación por clave y evitar exponer servicios innecesarios.
- **Copias de seguridad:** mantener copias periódicas de los datos críticos y probar su restauración de vez en cuando.

??? note "Comprobación de puertos y conexiones"
    Para ver qué puertos están a la escucha en el equipo y qué procesos los utilizan, puedes emplear `ss -tulnp` en la terminal.