# Usuarios, grupos y permisos

En un entorno empresarial, controlar quién accede a cada equipo, a qué grupos pertenece y qué operaciones puede realizar sobre los ficheros del sistema resulta esencial para mantener la seguridad y el orden tras migrar desde Windows.

## Cuentas locales en Linux

Cada usuario registrado en el sistema dispone de un identificador numérico único (`UID`), un grupo principal (`GID`), un directorio personal (`/home/usuario`) y un intérprete de comandos (*shell*).

| Tipo de cuenta | Rango de `UID` habitual | Función en el sistema |
| :--- | :--- | :--- |
| **`root` (Superusuario)** | `0` | Control total sobre el sistema; su uso directo se restringe a tareas críticas. |
| **Cuentas de sistema** | `1` – `999` | Ejecutan servicios y demonios en segundo plano (`www-data`, `sshd`, `openldap`). |
| **Usuarios estándar** | `1000` en adelante | Cuentas creadas para los empleados y administradores de la empresa. |

La información de las cuentas y contraseñas cifradas se almacena en tres ficheros clave:

* `/etc/passwd`: datos básicos de cada cuenta (`usuario:x:UID:GID:comentario:home:shell`).
* `/etc/shadow`: contraseñas cifradas y políticas de caducidad (solo legible por `root`).
* `/etc/group`: listado de grupos locales y miembros secundarios asociados.

```bash
# Consultar UID, GID y grupos del usuario actual
id

# Crear un usuario local con carpeta personal y shell Bash
sudo useradd -m -s /bin/bash -c "Pedro Sanchez" pedro.sanchez

# Asignar o cambiar la contraseña de la cuenta
sudo passwd pedro.sanchez

# Bloquear temporalmente o eliminar una cuenta. Con -r se borrará su carpeta /home, eliminando la cuenta de usuario.
sudo usermod -L pedro.sanchez
sudo userdel -r pedro.sanchez
```

## Gestión de grupos y privilegios con `sudo`

Los grupos permiten asignar permisos a departamentos completos sin configurar usuario por usuario. En lugar de iniciar sesión como `root`, los administradores delegan tareas mediante `sudo`, quedando cada acción registrada en los *logs* del sistema (`/var/log/auth.log`).

```bash
# Crear grupos departamentales
sudo groupadd contabilidad
sudo groupadd soporte_it

# Añadir un usuario a grupos secundarios sin quitarle los que ya tenía (-aG)
sudo usermod -aG contabilidad,sudo pedro.sanchez

# Consultar los grupos a los que pertenece un usuario
groups pedro.sanchez

# Eliminar un grupo que ya no se utilice
sudo groupdel contabilidad
```

??? note "Configuración segura de privilegios administrativos (`visudo`)"
    Para editar las reglas de `sudo` sin riesgo de dejar el archivo con errores de sintaxis, se utiliza siempre `sudo visudo`. Permite autorizar a un grupo entero (por ejemplo `%soporte_it ALL=(ALL:ALL) ALL`) o limitar a un usuario para que solo ejecute comandos concretos (como reiniciar servicios de red).

## Permisos y propiedad de archivos

Cada archivo o directorio almacena permisos de lectura (`r`), escritura (`w`) y ejecución (`x`) divididos en tres ámbitos: propietario (`u`), grupo (`g`) y resto de usuarios (`o`).

Conviene recordar que podemos asignar permisos mediante letras (notación simbólica) o números (notación octal). Esto depende de la facilidad que suponga cada una de ellas para el usuario que los asigne.

| Permiso | Valor octal | Efecto en archivos | Efecto en directorios |
| :--- | :--- | :--- | :--- |
| Lectura (`r`) | `4` | Leer o mostrar el contenido | Listar los nombres de los elementos |
| Escritura (`w`) | `2` | Modificar o sobrescribir el archivo | Crear, renombrar o borrar elementos |
| Ejecución (`x`) | `1` | Ejecutar como programa o script | Entrar en la carpeta y acceder a sus rutas |

### Asignación octal y simbólica (`chmod` y `chown`)

```bash
# Asignar lectura/escritura al propietario, lectura al grupo y nada al resto
chmod 640 informe_rrhh.txt

# Permitir acceso total al propietario y lectura/ejecución al grupo en una carpeta
chmod 750 /srv/proyectos

# Notación simbólica: añadir ejecución al propietario y quitar lectura a otros
chmod u+x,o-r copia_seguridad.sh

# Cambiar propietario y grupo de un recurso (con -R se aplica recursivamente)
sudo chown administrador:contabilidad /srv/proyectos
sudo chown -R pedro.sanchez:soporte_it /srv/proyectos/documentacion
```

### Permisos especiales y máscara por defecto (`umask`)

En carpetas compartidas por varios empleados resulta habitual combinar el permiso **SGID** con el **Sticky Bit** para proteger los documentos:

| Permiso especial | Octal | Efecto práctico en directorios compartidos |
| :--- | :--- | :--- |
| **SUID** (`u+s`) | `4000` | Ejecuta un binario con los privilegios del propietario del archivo (por ejemplo, `passwd`). |
| **SGID** (`g+s`) | `2000` | Todo archivo nuevo creado dentro de la carpeta hereda automáticamente el grupo del directorio. |
| **Sticky Bit** (`+t`) | `1000` | Impide que un usuario borre o renombre archivos de otros compañeros aunque tenga permiso `w` en la carpeta. |

```bash
# Configurar una carpeta departamental colaborativa (SGID + Sticky Bit = 3770)
sudo mkdir -p /srv/compartido/contabilidad
sudo chown root:contabilidad /srv/compartido/contabilidad
sudo chmod 3770 /srv/compartido/contabilidad

# Consultar la máscara de permisos por defecto al crear nuevos ficheros
umask
```

??? note "Diagnóstico rápido cuando falla el acceso a un recurso"
    Si un usuario no puede entrar en una carpeta o guardar un fichero dentro de ella, revisa `ls -ld ruta_carpeta` y `ls -la ruta_archivo`. En directorios, la falta de `x` impide atravesar la ruta aunque exista `r`, y la falta de `w` impide crear o eliminar archivos dentro.