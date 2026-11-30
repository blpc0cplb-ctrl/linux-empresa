# Usuarios, permisos y OpenLDAP

En un entorno empresarial, controlar quién accede a los equipos, qué permisos tiene sobre cada recurso y cómo se gestionan las identidades de forma centralizada resulta clave para mantener el orden y la seguridad tras migrar desde Windows.

## Usuarios y grupos locales

En un sistema Linux cada cuenta dispone de un identificador único de usuario (`UID`) y pertenece a un grupo principal y, opcionalmente, a grupos secundarios identificados por su `GID`. El usuario `root` tiene privilegios completos sobre el sistema, por lo que en el trabajo diario se emplean cuentas estándar y se elevan privilegios de forma puntual con `sudo`.

    # Ver el UID, GID y grupos del usuario actual
    id

    # Consultar los usuarios registrados en el sistema local
    cat /etc/passwd | cut -d: -f1

    # Crear un usuario local y añadirlo a un grupo de trabajo
    sudo useradd -m -s /bin/bash pedro.sanchez
    sudo usermod -aG sudo pedro.sanchez

## Permisos y propiedad de archivos

Cada archivo o directorio almacena permisos de lectura (`r`), escritura (`w`) y ejecución (`x`) divididos en tres ámbitos: propietario (`u`), grupo (`g`) y resto de usuarios (`o`).

Conviene recordar que podremos asignar permisos mediante letras o números. Esto depende de la facilidad que suponga cada una de ellas para el usuario que los asigne. 

| Permiso | Valor octal | Efecto en archivos | Efecto en directorios |
| --- | --- | --- | --- |
| Lectura (`r`) | `4` | Leer o mostrar el contenido | Listar los nombres de los elementos |
| Escritura (`w`) | `2` | Modificar o sobrescribir el archivo | Crear, renombrar o borrar elementos |
| Ejecución (`x`) | `1` | Ejecutar como programa o script | Entrar en la carpeta y acceder a sus rutas |

    # Asignar lectura/escritura al propietario, lectura al grupo y nada al resto
    chmod 640 informe_rrhh.txt

    # Permitir lectura y ejecución a un directorio de proyecto para el grupo
    chmod 750 /srv/proyectos

    # Cambiar propietario y grupo de un recurso
    sudo chown administrador:contabilidad /srv/proyectos

??? note "Diagnóstico rápido cuando falla el acceso a un recurso"
    Si un usuario no puede entrar en una carpeta o guardar un fichero dentro de ella, revisa `ls -ld ruta_carpeta` y `ls -la ruta_archivo`. En directorios, la falta de `x` impide atravesar la ruta aunque exista `r`, y la falta de `w` impide crear o eliminar archivos dentro.

## Cómo funciona OpenLDAP en una empresa

Cuando la organización cuenta con decenas de equipos y empleados, gestionar cuentas de forma local en cada máquina provoca duplicidades, desincronizaciones y olvidos al dar de baja un usuario. **OpenLDAP** es una implementación libre del protocolo *Lightweight Directory Access Protocol* que permite centralizar información estructurada de usuarios, grupos y atributos en un directorio en red.

En una migración desde Windows hacia Linux, OpenLDAP cumple una función análoga a la de un directorio centralizado de identidades:

- **Estructura jerárquica en árbol (DIT):** los datos se organizan en entradas con un *Distinguished Name* (`DN`), partiendo de un dominio base como `dc=empresa,dc=local` y dividiéndose en unidades organizativas (`ou=usuarios`, `ou=grupos`).
- **Autenticación y resolución de identidad:** los equipos cliente Linux consultan al servidor LDAP para verificar credenciales de acceso y obtener datos como el `UID`, `GID`, directorio `home` y *shell* asignado a cada empleado.
- **Separación entre autenticación y autorización:** LDAP centraliza la identidad de la cuenta y su pertenencia a grupos, mientras que los permisos locales (`chmod` / `chown`) o los servicios compartidos siguen aplicando el control sobre los recursos.

!!! info "Arquitectura de autenticación con OpenLDAP"
    ```text
    [Estaciones Linux de empleados]
            │
            ├── Consulta identidad y grupos (LDAP / SSSD o nslcd)
            ▼
    [Servidor OpenLDAP (dc=empresa,dc=local)]
            ├── ou=usuarios  (uid=mlopez, uid=jruiz...)
            └── ou=grupos    (cn=administracion, cn=ventas...)
    ```

## Configuración de OpenLDAP en el servidor

En un entorno Debian/Ubuntu de laboratorio o empresa, el despliegue básico del servidor de directorio se apoya en los paquetes `slapd` (el demonio del servidor LDAP) y `ldap-utils` (herramientas de consulta y administración desde consola).

### 1. Instalación de paquetes y configuración inicial

    # Actualizar índices e instalar el servidor OpenLDAP y utilidades CLI
    sudo apt update
    sudo apt install -y slapd ldap-utils

    # Reconfigurar los parámetros base (nombre DNS del dominio, organización y clave del administrador)
    sudo dpkg-reconfigure slapd

Durante el asistente de `slapd` se define el nombre de dominio (por ejemplo, `empresa.local`, que genera la base `dc=empresa,dc=local`), el nombre de la organización y la contraseña administrativa para la cuenta `cn=admin,dc=empresa,dc=local`.

### 2. Creación de la estructura base (Unidades Organizativas)

Una vez activo el servicio, se cargan las ramas principales mediante un archivo en formato `LDIF` (`base.ldif`), por ejemplo para separar usuarios y grupos:

    dn: ou=usuarios,dc=empresa,dc=local
    objectClass: organizationalUnit
    ou: usuarios

    dn: ou=grupos,dc=empresa,dc=local
    objectClass: organizationalUnit
    ou: grupos

Para aplicar el archivo y verificar las entradas creadas:

    # Añadir la estructura base al directorio LDAP
    ldapadd -x -D "cn=admin,dc=empresa,dc=local" -W -f base.ldif

    # Comprobar que las entradas se han registrado correctamente
    ldapsearch -x -b "dc=empresa,dc=local" "(objectClass=*)" dn

## Integración de clientes Linux con el directorio

Para que los equipos cliente de los empleados puedan consultar el directorio centralizado, se instala el soporte de cliente LDAP y se configura la resolución de nombres y cuentas de usuario en el sistema:

    # Instalar utilidades cliente y módulos de integración en el equipo cliente
    sudo apt install -y ldap-utils libnss-ldapd libpam-ldapd

    # Comprobar conectividad y consulta de lectura contra el servidor LDAP
    ldapsearch -x -H ldap://192.168.10.2 -b "dc=empresa,dc=local"

Tras configurar el servidor LDAP y los archivos de integración del cliente (`/etc/nslcd.conf` y `/etc/nsswitch.conf`), el sistema puede consultar usuarios remotos de forma similar a las cuentas locales:

    # Verificar si el sistema resuelve un usuario definido en el directorio
    getent passwd usuario_ldap

!!! warning "Seguridad en el transporte de credenciales"
    En un entorno de pruebas aislado (`192.168.10.0/24`) se puede validar primero la comunicación básica, pero en una red empresarial real conviene cifrar el tráfico LDAP mediante TLS (`ldaps://` o `StartTLS`) para evitar que credenciales o atributos viajen en texto claro.