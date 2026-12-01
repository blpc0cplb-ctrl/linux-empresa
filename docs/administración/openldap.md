# Autenticación centralizada con OpenLDAP

Cuando una organización cuenta con decenas de equipos y empleados, gestionar cuentas de forma local en cada máquina provoca duplicidades, desincronizaciones y olvidos al dar de baja un usuario. **OpenLDAP** es una implementación libre del protocolo *Lightweight Directory Access Protocol* que permite centralizar información estructurada de usuarios, grupos y atributos en un directorio en red.

## Cómo funciona OpenLDAP en una empresa

En una migración desde Windows hacia Linux, OpenLDAP cumple una función análoga a la de un directorio centralizado de identidades:

* **Estructura jerárquica en árbol (DIT):** los datos se organizan en entradas con un *Distinguished Name* (`DN`), partiendo de un dominio base como `dc=empresa,dc=local` y dividiéndose en unidades organizativas (`ou=usuarios`, `ou=grupos`).
* **Autenticación y resolución de identidad:** los equipos cliente Linux consultan al servidor LDAP para verificar credenciales de acceso y obtener datos como el `UID`, `GID`, directorio `home` y *shell* asignado a cada empleado.
* **Separación entre autenticación y autorización:** LDAP centraliza la identidad de la cuenta y su pertenencia a grupos, mientras que los permisos locales (`chmod` / `chown`) o los servicios compartidos siguen aplicando el control sobre los recursos.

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

### Clases de objeto y atributos más habituales

| Elemento LDAP | Función en el directorio | Ejemplo |
| :--- | :--- | :--- |
| **`dc`** (*Domain Component*) | Define la raíz del dominio de la organización | `dc=empresa,dc=local` |
| **`ou`** (*Organizational Unit*) | Agrupa entradas por categorías o departamentos | `ou=usuarios`, `ou=grupos` |
| **`posixAccount` / `uid`** | Identifica una cuenta Linux con `uidNumber`, `gidNumber` y `homeDirectory` | `uid=mlopez,ou=usuarios,dc=empresa,dc=local` |
| **`posixGroup` / `cn`** | Define un grupo POSIX reconocible por los clientes Linux | `cn=administracion,ou=grupos,dc=empresa,dc=local` |

## Configuración de OpenLDAP en el servidor

En un entorno Debian/Ubuntu de laboratorio o empresa, el despliegue básico del servidor de directorio se apoya en los paquetes `slapd` (el demonio del servidor LDAP) y `ldap-utils` (herramientas de consulta y administración desde consola).

### 1. Instalación de paquetes y configuración inicial

```bash
# Actualizar índices e instalar el servidor OpenLDAP y utilidades CLI
sudo apt update
sudo apt install -y slapd ldap-utils

# Reconfigurar los parámetros base (nombre DNS del dominio, organización y clave del administrador)
sudo dpkg-reconfigure slapd
```

Durante el asistente de `slapd` se define el nombre de dominio (por ejemplo, `empresa.local`, que genera la base `dc=empresa,dc=local`), el nombre de la organización y la contraseña administrativa para la cuenta `cn=admin,dc=empresa,dc=local`.

### 2. Creación de la estructura base (Unidades Organizativas)

Una vez activo el servicio, se cargan las ramas principales mediante un archivo en formato `LDIF` (`base.ldif`) para separar usuarios y grupos:

```ldif
dn: ou=usuarios,dc=empresa,dc=local
objectClass: organizationalUnit
ou: usuarios

dn: ou=grupos,dc=empresa,dc=local
objectClass: organizationalUnit
ou: grupos
```

Para aplicar el archivo y verificar las entradas creadas:

```bash
# Añadir la estructura base al directorio LDAP
ldapadd -x -D "cn=admin,dc=empresa,dc=local" -W -f base.ldif

# Comprobar que las entradas se han registrado correctamente
ldapsearch -x -b "dc=empresa,dc=local" "(objectClass=*)" dn
```

### 3. Alta de grupos y usuarios corporativos (`LDIF`)

Para que los equipos cliente Linux reconozcan las cuentas como usuarios válidos del sistema, cada entrada incorpora las clases `inetOrgPerson` y `posixAccount`. Primero se genera la contraseña cifrada con `slappasswd` y se define el archivo `usuarios.ldif`:

```ldif
dn: cn=administracion,ou=grupos,dc=empresa,dc=local
objectClass: posixGroup
cn: administracion
gidNumber: 5001

dn: uid=mlopez,ou=usuarios,dc=empresa,dc=local
objectClass: inetOrgPerson
objectClass: posixAccount
objectClass: shadowAccount
cn: Marta Lopez
sn: Lopez
uid: mlopez
uidNumber: 10001
gidNumber: 5001
homeDirectory: /home/mlopez
loginShell: /bin/bash
userPassword: {SSHA}clave_generada_con_slappasswd
```

```bash
# Generar hash de contraseña seguro para el fichero LDIF
slappasswd

# Cargar el grupo y el usuario en el directorio
ldapadd -x -D "cn=admin,dc=empresa,dc=local" -W -f usuarios.ldif

# Eliminar una entrada concreta si se da de baja un empleado
ldapdelete -x -D "cn=admin,dc=empresa,dc=local" -W "uid=mlopez,ou=usuarios,dc=empresa,dc=local"
```

## Integración de clientes Linux con el directorio

Para que los equipos cliente de los empleados puedan consultar el directorio centralizado, se instala el soporte de cliente LDAP y se configura la resolución de nombres y cuentas de usuario en el sistema:

```bash
# Instalar utilidades cliente y módulos de integración en el equipo cliente
sudo apt install -y ldap-utils libnss-ldapd libpam-ldapd

# Comprobar conectividad y consulta de lectura contra el servidor LDAP
ldapsearch -x -H ldap://192.168.10.2 -b "dc=empresa,dc=local"
```

Durante la instalación de `libnss-ldapd` se indica la URI del servidor (`ldap://192.168.10.2`), la base de búsqueda (`dc=empresa,dc=local`) y se marcan los servicios `passwd`, `group` y `shadow` para que `/etc/nsswitch.conf` resuelva tanto cuentas locales como del directorio:

```bash
# Verificar si el sistema resuelve un usuario y un grupo definidos en OpenLDAP
getent passwd mlopez
getent group administracion
```

??? tip "Creación automática del directorio personal al primer inicio de sesión"
    En los equipos cliente se puede activar el módulo `pam_mkhomedir.so` ejecutando `sudo pam-auth-update` y marcando *Create home directory on login*. De este modo, cuando un empleado inicie sesión por primera vez en cualquier ordenador de la empresa, su carpeta `/home/usuario` se creará automáticamente.

!!! warning "Seguridad en el transporte de credenciales"
    En un entorno de pruebas aislado (`192.168.10.0/24`) se puede validar primero la comunicación básica, pero en una red empresarial real conviene cifrar el tráfico LDAP mediante TLS (`ldaps://` o `StartTLS`) para evitar que credenciales o atributos viajen en texto claro.