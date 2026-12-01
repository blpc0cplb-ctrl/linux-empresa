# Ciberseguridad y mantenimiento del sistema

Una migración a Linux mejora la base de seguridad si se acompaña de buenas prácticas de administración: mantener el sistema actualizado, reducir los servicios expuestos, aplicar control de acceso y disponer de procedimientos claros de supervisión y respaldo.

## Cortafuegos y control de tráfico

Limitar el tráfico entrante únicamente a lo necesario reduce la superficie de exposición del equipo frente a conexiones no autorizadas. En sistemas Debian/Ubuntu, `ufw` (*Uncomplicated Firewall*) ofrece una forma sencilla de gestionar reglas básicas de cortafuegos sobre `netfilter`.

```bash
# Establecer la política por defecto: bloquear entradas y permitir salidas
sudo ufw default deny incoming
sudo ufw default allow outgoing

# Permitir acceso SSH (y otros servicios necesarios como DNS o HTTP/HTTPS)
sudo ufw allow ssh
sudo ufw allow 53/udp
sudo ufw allow 53/tcp

# Activar el cortafuegos y revisar las reglas numeradas
sudo ufw enable
sudo ufw status verbose
```

??? note "Comprobación de puertos y conexiones activas"
    Para ver qué puertos están a la escucha en el equipo y qué procesos los utilizan, puedes emplear `ss -tulnp` en la terminal. Si detectas un servicio innecesario escuchando hacia el exterior (`0.0.0.0` o `::`), conviene detenerlo o restringirlo a `127.0.0.1`.

## Endurecimiento básico del acceso remoto (SSH)

Dado que **SSH** suele ser la principal vía de administración remota en servidores Linux de empresa, conviene reforzar su configuración en `/etc/ssh/sshd_config` para evitar ataques de fuerza bruta o accesos privilegiados directos:

| Directiva en `/etc/ssh/sshd_config` | Valor recomendado | Efecto en la seguridad |
| :--- | :--- | :--- |
| `PermitRootLogin` | `no` | Impide iniciar sesión directamente como `root`; obliga a entrar con usuario estándar y usar `sudo`. |
| `PasswordAuthentication` | `no` *(tras configurar claves)* | Exige autenticación mediante par de claves criptográficas (Ed25519/RSA) en lugar de contraseña. |
| `MaxAuthTries` | `3` | Limita el número de intentos fallidos por conexión antes de cerrarla. |
| `AllowUsers` | `alberto admin_it` | Restringe el acceso remoto únicamente a las cuentas autorizadas explícitamente. |

```bash
# Validar la sintaxis de SSH antes de reiniciar el servicio para no perder acceso
sudo sshd -t
sudo systemctl restart ssh
```

Adicionalmente, herramientas como **Fail2ban** supervisan los registros de autenticación (`/var/log/auth.log`) y bloquean temporalmente mediante el cortafuegos las direcciones IP que acumulan múltiples intentos fallidos de acceso.

## Malware, troyanos y amenazas en Linux

Durante mucho tiempo se ha extendido la idea de que Linux es «inmune» a los virus o al *malware*. En la práctica, su arquitectura multiusuario, la separación de privilegios y el uso de repositorios oficiales reducen de forma notable la propagación automática de amenazas, pero **no eliminan el riesgo**, especialmente en entornos empresariales con usuarios, correos, descargas externas, servicios expuestos o integraciones de red.

### Tipos de amenazas habituales en entornos Linux

| Amenaza / Concepto | Cómo actúa o se presenta | Riesgo habitual en una empresa |
| :--- | :--- | :--- |
| **Troyano (*Trojan horse*)** | Programa o *script* aparentemente legítimo (una utilidad, instalador o archivo descargado) que oculta una acción maliciosa al ejecutarse. | Apertura de puertas traseras (*backdoors*), robo de credenciales o ejecución de órdenes remotas si se lanza con privilegios. |
| ***Ransomware*** | Cifra archivos críticos o datos compartidos para exigir un rescate, o busca interrumpir servicios clave de la organización. | Pérdida de disponibilidad de documentos o carpetas compartidas si no existen copias de seguridad aisladas. |
| ***Rootkit*** | Conjunto de herramientas o módulos que intentan ocultarse en el sistema para mantener acceso persistente sin ser detectados. | Compromiso profundo del equipo o del servidor si logra instalarse con permisos elevados. |
| ***Adware* / *Spyware* / *Cryptominers*** | Software no deseado o procesos ocultos que consumen recursos o recopilan información; los mineros de criptomonedas son frecuentes en servidores mal configurados. | Caída de rendimiento, saturación de CPU/RAM o sobrecoste energético y de infraestructura. |
| ***Scripts* y macros maliciosos** | Órdenes en Bash, Python o archivos recibidos por correo/web que abusan de permisos débiles o configuraciones inseguras. | Escalada de privilegios local, descarga de cargas útiles adicionales o movimiento lateral en la red. |

### Cómo suelen entrar y propagarse en una organización

En un entorno de empresa (y más aún durante transiciones o convivencias con otros sistemas y redes internas), las vías de entrada más frecuentes no suelen ser un fallo espontáneo del núcleo, sino errores operativos o de uso:

* **Descargas desde fuentes no oficiales o ejecutables/scripts dudosos:** ejecutar instaladores o comandos copiados de sitios poco fiables sin revisar su procedencia.
* **Credenciales débiles o reutilizadas:** accesos por SSH o servicios internos expuestos con contraseñas sencillas o sin protección frente a intentos repetidos.
* **Servicios desactualizados o mal configurados:** aplicaciones o demonios con vulnerabilidades conocidas que no han recibido parches.
* **Permisos excesivos o carpetas compartidas sin control:** ficheros o directorios modificables por más usuarios de los necesarios, o unidades compartidas accesibles desde equipos comprometidos.

### Prevención, detección y respuesta básica

Para reducir la probabilidad de infección y reaccionar a tiempo si algo parece comportarse de forma extraña:

1. **Instalar software desde fuentes fiables:** priorizar siempre los repositorios oficiales de la distribución y comprobar la integridad y procedencia de cualquier paquete o repositorio externo.
2. **Desconfiar de comandos o scripts de origen dudoso:** nunca ejecutes órdenes con `sudo` ni descargues y lances *scripts* directamente en la terminal sin leer antes qué hacen.
3. **Vigilar procesos, conexiones y registros:** revisar periódicamente qué procesos consumen recursos, qué puertos están abiertos y qué aparece en los *logs* del sistema.
4. **Apoyarse en análisis antivirus/antimalware cuando proceda:** en servidores de correo, pasarelas o equipos que intercambian archivos con sistemas Windows o usuarios externos, herramientas como **ClamAV** ayudan a detectar firmas conocidas de *malware* o archivos maliciosos.

```bash
# Revisar procesos activos ordenados por consumo de CPU o memoria
ps aux --sort=-%cpu | head -n 15

# Comprobar conexiones de red y puertos en escucha
ss -tulnp

# Revisar intentos de acceso o eventos relevantes en los registros del sistema
sudo journalctl -n 40 --no-pager

# Ejemplo de análisis bajo demanda con ClamAV (si está instalado)
# sudo freshclam
# sudo clamscan -r /srv/compartido
```

??? note "Qué hacer si sospechas que un equipo o un archivo está comprometido"
    Si notas un comportamiento anómalo (procesos desconocidos, tráfico de red inesperado, archivos alterados o alertas en los registros), aísla el equipo de la red si es necesario, evita ejecutar más comandos de origen dudoso, conserva las evidencias o registros clave y apóyate en tus copias de seguridad limpias para restaurar el servicio con garantías.

## Monitorización de procesos y servicios

Mantener la disponibilidad y detectar comportamientos anómalos (como un proceso bloqueado o un consumo excesivo de CPU/RAM) forma parte del mantenimiento preventivo diario:

```bash
# Listar procesos activos y filtrar por nombre
ps aux | grep sshd

# Supervisar en tiempo real el uso de CPU, memoria y carga del sistema
top

# Comprobar el estado de un servicio del sistema o ver los que han fallado
sudo systemctl status ufw
systemctl --failed

# Consultar los registros (logs) recientes de seguridad o de un servicio concreto
sudo journalctl -u ssh -n 20 --no-pager
```

## Copias de seguridad y recuperación

Ninguna medida de seguridad sustituye a una política fiable de respaldos. En entornos empresariales se suele aplicar la **regla 3-2-1** (3 copias de los datos, en 2 soportes distintos, con al menos 1 fuera del equipo o ubicación principal).

```bash
# Crear una copia comprimida de los ficheros de configuración (/etc) con fecha
sudo tar -czvf /var/backups/etc-$(date +%F).tar.gz /etc

# Sincronizar de forma incremental una carpeta de datos hacia otro directorio o servidor
rsync -avz --delete /srv/proyectos/ /mnt/respaldo/proyectos/
```

Para automatizar estas tareas sin intervención manual, se programan mediante `cron` (`sudo crontab -e`):

```text
# Ejecutar copia de seguridad de /srv/proyectos todos los días a las 02:30
30 2 * * * rsync -avz /srv/proyectos/ /mnt/respaldo/proyectos/ >> /var/log/backup.log 2>&1
```

## Buenas prácticas en el puesto y el servidor

* **Actualizaciones periódicas:** aplicar parches de seguridad con regularidad (`sudo apt update && sudo apt upgrade`) evita mantener vulnerabilidades conocidas en paquetes del sistema, pudiendo automatizarse en servidores mediante `unattended-upgrades`.
* **Principio de mínimo privilegio:** usar cuentas normales para el trabajo diario y reservar `sudo` para tareas administrativas concretas.
* **Acceso remoto cuidado:** proteger el acceso por `SSH` mediante autenticación por clave, deshabilitar el acceso directo de `root` y evitar exponer servicios innecesarios.
* **Copias de seguridad verificadas:** mantener copias periódicas de los datos críticos (`/etc`, `/home`, `/srv`) y probar su restauración periódicamente para confirmar que son íntegras.